"""Operator CLI: observational by default; publication requires an explicit flag."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import platform

from .spool import FileSpool
from .wire import MAX_PAYLOAD, Packet


def _print(data: dict | list) -> None:
    print(json.dumps(data, indent=2, sort_keys=True))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Candidate multipipe operator utility")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("capabilities", help="report nominal platform adapter support, not live connectivity")
    for command in ("scan", "inspect", "dry-run", "stage"):
        sub = commands.add_parser(command)
        if command in ("scan", "inspect", "stage"):
            sub.add_argument("--root", required=True)
            sub.add_argument("--lane", required=True)
        if command == "inspect":
            sub.add_argument("--id", required=True)
        if command in ("dry-run", "stage"):
            sub.add_argument("--file", required=True)
        if command == "stage":
            sub.add_argument("--origin", required=True)
            sub.add_argument("--destination", required=True)
            sub.add_argument("--kind", default="opaque")
            sub.add_argument("--confirm-stage", action="store_true", help="required to write to isolated lane")
    args = parser.parse_args(argv)
    if args.command == "capabilities":
        _print({"os": platform.system(), "spool_local_or_mounted": "available_if_path_authorized", "stdio": "available_if_supervised", "AF_INET": "loopback_only", "AF_UNIX": "platform_eligible_not_probed" if os.name != "nt" else "disabled", "AF_PIPE": "platform_eligible_not_probed" if os.name == "nt" else "disabled", "ssh_sftp_smb_winrm_http_tls": "design_only_not_implemented"})
        return 0
    if args.command == "dry-run":
        raw = Path(args.file).read_bytes()
        if len(raw) > MAX_PAYLOAD:
            parser.error("input exceeds payload size cap")
        _print({"state": "assessed_only_no_publication", "length": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
        return 0
    if args.command == "stage":
        if not args.confirm_stage:
            parser.error("stage requires --confirm-stage")
        raw = Path(args.file).read_bytes()
        if len(raw) > MAX_PAYLOAD:
            parser.error("input exceeds payload size cap")
        packet = Packet.create(args.origin, args.destination, raw, args.kind)
        lane = FileSpool(args.root, args.lane, create=True)
        lane.publish(packet)
        _print({"packet_id": packet.packet_id, "state": "local_published_not_admitted", "length": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
        return 0
    lane = FileSpool(args.root, args.lane)
    if args.command == "scan":
        _print(lane.scan())
    elif args.command == "inspect":
        packet = lane.read(args.id)
        _print({"packet_id": packet.packet_id, "origin_hint": packet.origin_hint, "destination_hint": packet.destination_hint, "kind": packet.kind, "length": len(packet.payload), "sha256": hashlib.sha256(packet.payload).hexdigest(), "state": "verified_not_admitted"})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
