"""Deterministic non-network test coverage with local ephemeral IPC."""

import base64
import errno
import io
import json
import os
from pathlib import Path
import socket
import struct
import tempfile
import threading
import unittest

from multipipe import Packet, ValidationError, decode, encode, FileSpool, Endpoint, Receiver, send_one, default_factory, Router, Route, StateVector, DeliveryState, TrustState, EpistemicState, HashJournal
from multipipe.spool import Collision, IntegrityError, NotReady, SpoolError, MAX_ENTRIES
from multipipe.ipc import PipeConfigurationError
from multipipe.stdio import read_frame, write_frame
from multipipe.ledger import JournalError
from multipipe.cli import main as cli_main
from contextlib import redirect_stdout, redirect_stderr


class WireTests(unittest.TestCase):
    def setUp(self):
        self.packet = Packet.create("Peer_A", "Peer_B", b"\x00\xffboundary")

    def test_binary_round_trip(self):
        self.assertEqual(decode(encode(self.packet)), self.packet)

    def test_tamper_detected(self):
        body = json.loads(encode(self.packet))
        body["payload_b64"] = base64.b64encode(b"dishonest").decode()
        with self.assertRaises(ValidationError):
            decode(json.dumps(body).encode())

    def test_unknown_fields_fail_closed(self):
        body = json.loads(encode(self.packet))
        body["authority"] = "auto-approve"
        with self.assertRaises(ValidationError):
            decode(json.dumps(body).encode())

    def test_payload_limit(self):
        packet = Packet.create("Peer_A", "Peer_B", b"x" * 65537)
        with self.assertRaises(ValidationError):
            encode(packet)

    def test_identity_is_hint_not_name(self):
        with self.assertRaises(ValidationError):
            encode(Packet.create("../../evil", "Peer_B", b"x"))

    def test_no_json_bool_length(self):
        body = json.loads(encode(self.packet))
        body["length"] = True
        with self.assertRaises(ValidationError):
            decode(json.dumps(body).encode())

    def test_wire_over_limit(self):
        with self.assertRaises(ValidationError):
            decode(b"x" * 100001)

    def test_duplicate_json_key_fails_closed(self):
        encoded = encode(self.packet)
        with self.assertRaises(ValidationError):
            decode(encoded.replace(b'"kind":"opaque",', b'"kind":"opaque","kind":"mutate",'))


class SpoolTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.spool = FileSpool(Path(self.temp.name), "peer_a-submission", create=True)
        self.packet = Packet.create("Peer_A", "Peer_B", b"hello")

    def tearDown(self):
        self.temp.cleanup()

    def test_publish_and_verify_without_consumption(self):
        self.spool.publish(self.packet)
        self.assertEqual(self.spool.read(self.packet.packet_id), self.packet)
        self.assertEqual(self.spool.scan(), [{"packet_id": self.packet.packet_id, "state": "verified_not_admitted"}])
        self.assertEqual(self.spool.read(self.packet.packet_id), self.packet)

    def test_replay_collides_without_overwrite(self):
        self.spool.publish(self.packet)
        with self.assertRaises(Collision):
            self.spool.publish(self.packet)
        self.assertEqual(self.spool.read(self.packet.packet_id), self.packet)

    def test_orphan_payload_is_not_ready(self):
        (self.spool.path / f"{self.packet.packet_id}.payload.json").write_bytes(encode(self.packet))
        with self.assertRaises(NotReady):
            self.spool.read(self.packet.packet_id)
        self.assertEqual(self.spool.scan()[0]["state"], "incomplete")

    def test_marker_without_payload_is_not_ready(self):
        (self.spool.path / f"{self.packet.packet_id}.ready.json").write_text("{}")
        with self.assertRaises(NotReady):
            self.spool.read(self.packet.packet_id)

    def test_payload_tamper_is_quarantinable(self):
        self.spool.publish(self.packet)
        path = self.spool.path / f"{self.packet.packet_id}.payload.json"
        path.write_bytes(path.read_bytes() + b"x")
        # Changing encoded data without recomputing marker invalidates marker.
        with self.assertRaises(IntegrityError):
            self.spool.read(self.packet.packet_id)
        self.assertEqual(self.spool.scan()[0]["state"], "quarantinable")

    def test_ready_tamper_is_quarantinable(self):
        self.spool.publish(self.packet)
        path = self.spool.path / f"{self.packet.packet_id}.ready.json"
        body = json.loads(path.read_text())
        body["sha256"] = "0" * 64
        path.write_text(json.dumps(body))
        with self.assertRaises(IntegrityError):
            self.spool.read(self.packet.packet_id)

    def test_preexisting_marker_prevents_write(self):
        path = self.spool.path / f"{self.packet.packet_id}.ready.json"
        path.write_bytes(b"precious")
        with self.assertRaises(Collision):
            self.spool.publish(self.packet)
        self.assertEqual(path.read_bytes(), b"precious")

    def test_invalid_lane_rejected(self):
        for lane in ("../escape", "..", "a/b", ""):
            with self.subTest(lane=lane), self.assertRaises(SpoolError):
                FileSpool(self.temp.name, lane)

    def test_path_traversal_rejected(self):
        with self.assertRaises(ValidationError):
            self.spool.read("../../escape")

    @unittest.skipUnless(hasattr(os, "symlink"), "symlink unavailable")
    def test_symlink_lane_refused(self):
        other = Path(self.temp.name) / "elsewhere"
        other.mkdir()
        link = Path(self.temp.name) / "linked"
        link.symlink_to(other, target_is_directory=True)
        with self.assertRaises(SpoolError):
            FileSpool(self.temp.name, "linked")

    @unittest.skipUnless(hasattr(os, "symlink"), "symlink unavailable")
    def test_symlink_payload_refused(self):
        self.spool.publish(self.packet)
        path = self.spool.path / f"{self.packet.packet_id}.payload.json"
        path.unlink()
        path.symlink_to(self.spool.path / f"{self.packet.packet_id}.ready.json")
        with self.assertRaises(IntegrityError):
            self.spool.read(self.packet.packet_id)

    def test_immediate_entry_limit(self):
        for x in range(MAX_ENTRIES + 1):
            (self.spool.path / f"unrelated{x}").touch()
        with self.assertRaises(SpoolError):
            self.spool.scan()

    def test_no_implicit_directory_creation(self):
        missing = FileSpool(Path(self.temp.name) / "missing", "recipient")
        with self.assertRaises(SpoolError):
            missing.publish(self.packet)
        self.assertFalse(missing.path.exists())

    def test_foreign_legacy_lane_never_initialized(self):
        foreign = Path(self.temp.name) / "legacy"
        foreign.mkdir()
        (foreign / "readme.txt").write_text("foreign legacy spool lane")
        with self.assertRaises(SpoolError):
            FileSpool(self.temp.name, "legacy", create=True)
        self.assertEqual((foreign / "readme.txt").read_text(), "foreign legacy spool lane")


class StreamTests(unittest.TestCase):
    def test_stdio_round_trip(self):
        packet = Packet.create("a", "b", b"stream")
        buffer = io.BytesIO()
        write_frame(buffer, packet)
        buffer.seek(0)
        self.assertEqual(read_frame(buffer), packet)

    def test_stdio_truncation(self):
        buffer = io.BytesIO(struct.pack(">I", 10) + b"three")
        with self.assertRaises(EOFError):
            read_frame(buffer)

    def test_stdio_oversize(self):
        buffer = io.BytesIO(struct.pack(">I", 100001))
        with self.assertRaises(ValidationError):
            read_frame(buffer)


class IPCTests(unittest.TestCase):
    KEY = b"test-key-is-long-but-not-production-32"

    def test_loopback_only(self):
        for host in ("0.0.0.0", "192.0.2.1", "localhost"):
            with self.subTest(host=host), self.assertRaises(PipeConfigurationError):
                Endpoint("AF_INET", (host, 4242), self.KEY).validate()

    def test_requires_key(self):
        with self.assertRaises(PipeConfigurationError):
            Endpoint("AF_INET", ("127.0.0.1", 4242), b"short").validate()

    def test_named_pipe_guarded_off_windows(self):
        if os.name != "nt":
            with self.assertRaises(PipeConfigurationError):
                Endpoint("AF_PIPE", "\\\\.\\pipe\\peer_test", self.KEY).validate()

    def _run_one(self, endpoint):
        packet = Packet.create("Peer_A", "Peer_B", b"local-ipc")
        received = []
        with Receiver(endpoint) as receiver:
            active = Endpoint(endpoint.family, receiver.address, self.KEY)
            thread = threading.Thread(target=lambda: received.append(receiver.receive_one()), daemon=True)
            thread.start()
            send_one(active, packet)
            thread.join(timeout=5)
            self.assertFalse(thread.is_alive(), "local receiver hung")
            self.assertEqual(received, [packet])

    def test_authenticated_local_tcp(self):
        self._run_one(Endpoint("AF_INET", ("127.0.0.1", 0), self.KEY))

    @unittest.skipIf(os.name == "nt", "Unix domain socket coverage on POSIX")
    def test_authenticated_unix_socket(self):
        with tempfile.TemporaryDirectory() as directory:
            try:
                self._run_one(Endpoint("AF_UNIX", str(Path(directory) / "ipc.sock"), self.KEY))
            except PermissionError as ex:
                if ex.errno != errno.EPERM:
                    raise
                self.skipTest("host sandbox forbids AF_UNIX socket creation (EPERM)")


class FactoryTests(unittest.TestCase):
    def test_registry_and_factory(self):
        factory = default_factory()
        self.assertEqual(factory.names(), ("ipc_endpoint", "ipc_receiver", "spool"))
        with tempfile.TemporaryDirectory() as directory:
            self.assertIsInstance(factory.build("spool", root=directory, lane="queue", create=True), FileSpool)
        with self.assertRaises(KeyError):
            factory.build("unknown")
        with self.assertRaises(ValueError):
            factory.register("spool", FileSpool)


class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.router = Router()
        self.packet = Packet.create("Peer_A", "Peer_B", b"route")

    def test_explicit_selection_and_separate_state_axes(self):
        calls = []
        self.router.register(Route("file", "spool", lambda p: calls.append("file"), "mounted-folder"))
        self.router.register(Route("stream", "stdio", lambda p: calls.append("stream"), "child-stdio"))
        self.assertEqual(len(self.router.inventory()), 2)
        result = self.router.submit_once("file", self.packet)
        self.assertEqual(calls, ["file"])
        self.assertEqual(result.state, DeliveryState.LOCAL_PUBLISHED)
        state = StateVector(delivery=result.state)
        self.assertEqual(state.trust, TrustState.UNVERIFIED)
        self.assertEqual(state.epistemic, EpistemicState.UNASSESSED)

    def test_exception_never_auto_retries_other_pipe(self):
        calls = []

        def uncertain(_):
            calls.append("first")
            raise BrokenPipeError("maybe received")

        self.router.register(Route("first", "ipc", uncertain, "local"))
        self.router.register(Route("second", "stdio", lambda p: calls.append("second"), "local"))
        result = self.router.submit_once("first", self.packet)
        self.assertEqual(result.state, DeliveryState.DELIVERY_UNKNOWN)
        self.assertEqual(calls, ["first"])

    def test_unsupported_route_rejected(self):
        with self.assertRaises(ValueError):
            self.router.register(Route("bad", "http", lambda p: None, "external"))


class JournalTests(unittest.TestCase):
    def test_hash_chain_and_tamper_detection(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "trace.jsonl"
            ledger = HashJournal(path)
            self.assertEqual(ledger.verify()[0], 0)
            ledger.append(kind="hypothesis", subject="H-1", detail={"status": "provisional"})
            ledger.append(kind="null_lesson", subject="N-1", detail={"observed": "no evidence"})
            self.assertEqual(ledger.verify()[0], 2)
            path.write_bytes(path.read_bytes().replace(b"provisional", b"established_"))
            with self.assertRaises(JournalError):
                ledger.verify()


class CLITests(unittest.TestCase):
    def test_dry_run_and_explicit_stage(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "data.bin"
            source.write_bytes(b"content")
            with redirect_stdout(io.StringIO()) as output:
                self.assertEqual(cli_main(["dry-run", "--file", str(source)]), 0)
            self.assertEqual(json.loads(output.getvalue())["state"], "assessed_only_no_publication")
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                cli_main(["stage", "--file", str(source), "--root", directory, "--lane", "to_peer_b", "--origin", "Peer_A", "--destination", "Peer_B"])
            self.assertFalse((Path(directory) / "to_peer_b").exists())
            with redirect_stdout(io.StringIO()) as output:
                self.assertEqual(cli_main(["stage", "--file", str(source), "--root", directory, "--lane", "to_peer_b", "--origin", "Peer_A", "--destination", "Peer_B", "--confirm-stage"]), 0)
            packet_id = json.loads(output.getvalue())["packet_id"]
            with redirect_stdout(io.StringIO()) as output:
                self.assertEqual(cli_main(["inspect", "--root", directory, "--lane", "to_peer_b", "--id", packet_id]), 0)
            self.assertEqual(json.loads(output.getvalue())["state"], "verified_not_admitted")


if __name__ == "__main__":
    unittest.main()
