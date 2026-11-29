from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
TOOL = PACKAGE / "tools" / "workspace_tool.py"
BUILDER = PACKAGE / "tools" / "build_package.py"


def run(*args, tool=TOOL):
    return subprocess.run([sys.executable, str(tool), *map(str, args)], text=True, capture_output=True)


class WorkspaceToolTests(unittest.TestCase):
    def test_init_manifest_matches_shipped_and_validates(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "p"
            self.assertEqual(run("init", root).returncode, 0)
            self.assertEqual(
                json.loads((root / "workspace/manifest.json").read_text()),
                json.loads((PACKAGE / "workspace/manifest.json").read_text()),
            )
            self.assertEqual(run("validate", root).returncode, 0)
            manifest = json.loads((root / "workspace/manifest.json").read_text())
            manifest["unexpected"] = True
            (root / "workspace/manifest.json").write_text(json.dumps(manifest))
            self.assertNotEqual(run("validate", root).returncode, 0)

    def test_todo_lifecycle_is_strict(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "p"
            run("init", root)
            self.assertNotEqual(run("todo-add", root, "--id", "BAD", "--task", "bad id").returncode, 0)
            self.assertEqual(run("todo-add", root, "--id", "T-002", "--task", "A | task\nline").returncode, 0)
            txt = (root / "workspace/TODO.md").read_text()
            self.assertLess(txt.index("| T-002 |"), txt.index("## Completed items"))
            self.assertIn("&#124;", txt)
            self.assertIn("<br>", txt)
            self.assertNotEqual(run("todo-update", root, "--id", "T-002", "--status", "DONE").returncode, 0)
            self.assertNotEqual(run("todo-update", root, "--id", "T-002", "--status", "BLOCKED").returncode, 0)
            self.assertNotEqual(run("todo-update", root, "--id", "T-002", "--status", "CANCELLED").returncode, 0)
            self.assertEqual(run("todo-update", root, "--id", "T-002", "--status", "BLOCKED", "--dependency", "missing input").returncode, 0)
            self.assertEqual(run("todo-update", root, "--id", "T-002", "--status", "DONE", "--evidence", "artifact sha256 abc", "--reason", "tested").returncode, 0)
            self.assertEqual(run("validate", root).returncode, 0)

            root2 = Path(td) / "manual"
            run("init", root2)
            todo = root2 / "workspace/TODO.md"
            manual = todo.read_text().replace("| T-001 | OPEN | NORMAL", "| T-001 | DONE | NORMAL").replace("| None | Pending |", "| None | manual evidence |", 1)
            manual = manual.replace("## Active items", "## Active items").replace("| T-001 | DONE | NORMAL | Replace the initial generic state with project-specific intent and tasks. | None | manual evidence |", "")
            marker = "|---|---|---|---|---|---|\n\n## Status history"
            manual = manual.replace(marker, "|---|---|---|---|---|---|\n| T-001 | DONE | NORMAL | Replace the initial generic state with project-specific intent and tasks. | None | manual evidence |\n\n## Status history", 1)
            todo.write_text(manual)
            self.assertNotEqual(run("validate", root2).returncode, 0)

    def test_checkpoint_is_derived_and_structural_input_is_inlined(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "p"
            run("init", root)
            self.assertNotEqual(run("checkpoint", root, "--objective", "x", "--completed", "fake").returncode, 0)
            self.assertEqual(run("checkpoint", root, "--objective", "Goal\n## injected", "--next-action", "Next\n## injected").returncode, 0)
            state = (root / "workspace/STATE.md").read_text()
            self.assertIn("Goal<br>## injected", state)
            self.assertIn("T-001 [OPEN]", state)

    def test_backup_verify_restore_and_custom_exclusion(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "p"
            run("init", root)
            custom = root / "snapshots"
            self.assertEqual(run("backup", root, "--backup-dir", custom).returncode, 0)
            b2 = run("backup", root, "--backup-dir", custom)
            self.assertEqual(b2.returncode, 0, b2.stderr)
            arc = Path(b2.stdout.splitlines()[0])
            self.assertEqual(run("verify", arc, "--require-sidecar").returncode, 0)
            with zipfile.ZipFile(arc) as zf:
                manifest = json.loads(zf.read("BACKUP_MANIFEST.json"))
                self.assertFalse(any(item["path"].startswith("snapshots/") for item in manifest["files"]))
            digest = hashlib.sha256(arc.read_bytes()).hexdigest()
            self.assertEqual(run("verify", arc, "--expected-sha256", digest).returncode, 0)
            self.assertNotEqual(run("verify", arc, "--expected-sha256", "0" * 64).returncode, 0)
            dest = Path(td) / "r"
            self.assertEqual(run("restore", arc, dest, "--require-sidecar", "--expected-sha256", digest).returncode, 0)
            self.assertEqual(run("validate", dest).returncode, 0)

    def test_backup_rejects_root_or_ancestor_destination(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            root = td / "p"
            run("init", root)
            self.assertNotEqual(run("backup", root, "--backup-dir", root).returncode, 0)
            self.assertNotEqual(run("backup", root, "--backup-dir", td).returncode, 0)

    def test_symlink_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            root = td / "p"
            run("init", root)
            outside = td / "secret"
            outside.write_text("secret")
            try:
                (root / "link").symlink_to(outside)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks unavailable")
            self.assertNotEqual(run("backup", root).returncode, 0)

    def test_verify_rejects_extra_traversal_collision_and_bad_sidecar(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            data = b"x"
            sha = hashlib.sha256(data).hexdigest()
            base = {
                "format": "generic-llm-workspace-backup",
                "version": "0.3.0",
                "created_utc": "2026-01-01T00:00:00+00:00",
                "source_name": "x",
            }
            extra = td / "extra.zip"
            m = {**base, "files": [{"path": "workspace/STATE.md", "size": 1, "sha256": sha}]}
            with zipfile.ZipFile(extra, "w") as zf:
                zf.writestr("workspace/STATE.md", data)
                zf.writestr("workspace/EXTRA", b"e")
                zf.writestr("BACKUP_MANIFEST.json", json.dumps(m))
            self.assertNotEqual(run("verify", extra).returncode, 0)

            trav = td / "trav.zip"
            mt = {**base, "files": [{"path": "../x", "size": 1, "sha256": sha}]}
            with zipfile.ZipFile(trav, "w") as zf:
                zf.writestr("../x", data)
                zf.writestr("BACKUP_MANIFEST.json", json.dumps(mt))
            self.assertNotEqual(run("verify", trav).returncode, 0)

            collision = td / "collision.zip"
            mc = {**base, "files": [
                {"path": "A.txt", "size": 1, "sha256": sha},
                {"path": "a.txt", "size": 1, "sha256": sha},
            ]}
            with zipfile.ZipFile(collision, "w") as zf:
                zf.writestr("A.txt", data)
                zf.writestr("a.txt", data)
                zf.writestr("BACKUP_MANIFEST.json", json.dumps(mc))
            self.assertNotEqual(run("verify", collision).returncode, 0)

            prefix = td / "prefix.zip"
            mp = {**base, "files": [
                {"path": "a", "size": 1, "sha256": sha},
                {"path": "a/b", "size": 1, "sha256": sha},
            ]}
            with zipfile.ZipFile(prefix, "w") as zf:
                zf.writestr("a", data)
                zf.writestr("a/b", data)
                zf.writestr("BACKUP_MANIFEST.json", json.dumps(mp))
            self.assertNotEqual(run("verify", prefix).returncode, 0)

            badname = td / "badname.zip"
            mb = {**base, "files": [{"path": "bad:name", "size": 1, "sha256": sha}]}
            with zipfile.ZipFile(badname, "w") as zf:
                zf.writestr("bad:name", data)
                zf.writestr("BACKUP_MANIFEST.json", json.dumps(mb))
            self.assertNotEqual(run("verify", badname).returncode, 0)

            root = td / "p"
            run("init", root)
            b = run("backup", root)
            arc = Path(b.stdout.splitlines()[0])
            side = arc.with_suffix(arc.suffix + ".sha256")
            side.write_text(hashlib.sha256(arc.read_bytes()).hexdigest() + "  wrong-name.zip\n")
            self.assertNotEqual(run("verify", arc).returncode, 0)

    def test_verify_resource_limit_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "p"
            run("init", root)
            b = run("backup", root)
            arc = Path(b.stdout.splitlines()[0])
            self.assertNotEqual(run("verify", arc, "--max-members", "1").returncode, 0)
            self.assertNotEqual(run("verify", arc, "--max-total-bytes", "10").returncode, 0)

    def test_restore_refuses_nonempty_and_cleans_failed_stage(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            root = td / "p"
            run("init", root)
            arc = Path(run("backup", root).stdout.splitlines()[0])
            nonempty = td / "nonempty"
            nonempty.mkdir()
            (nonempty / "keep").write_text("keep")
            self.assertNotEqual(run("restore", arc, nonempty).returncode, 0)
            self.assertEqual((nonempty / "keep").read_text(), "keep")
            bad = td / "badrestore"
            self.assertNotEqual(run("restore", arc, bad, "--expected-sha256", "0" * 64).returncode, 0)
            self.assertFalse(bad.exists())
            self.assertFalse(any(td.glob(".badrestore.restore-*")))

    def test_package_verify_detects_tamper_and_unlisted_file(self):
        with tempfile.TemporaryDirectory() as td:
            clean = Path(td) / "clean"
            shutil.copytree(PACKAGE, clean, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            self.assertEqual(run("package-verify", clean).returncode, 0)
        with tempfile.TemporaryDirectory() as td:
            copy = Path(td) / "pkg"
            shutil.copytree(PACKAGE, copy, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            (copy / "README.md").write_text((copy / "README.md").read_text() + "\ntamper\n")
            self.assertNotEqual(run("package-verify", copy).returncode, 0)
        with tempfile.TemporaryDirectory() as td:
            copy = Path(td) / "pkg"
            shutil.copytree(PACKAGE, copy, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            (copy / "UNLISTED.txt").write_text("x")
            self.assertNotEqual(run("package-verify", copy).returncode, 0)

    def test_deterministic_package_builder(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            clean = td / "clean"
            shutil.copytree(PACKAGE, clean, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            builder = clean / "tools" / "build_package.py"
            one = td / "one.zip"
            two = td / "two.zip"
            r1 = run(one, tool=builder)
            r2 = run(two, tool=builder)
            self.assertEqual(r1.returncode, 0, r1.stderr)
            self.assertEqual(r2.returncode, 0, r2.stderr)
            self.assertEqual(one.read_bytes(), two.read_bytes())

    def test_preserve_invalid_workspace_and_snapshot_self_verifies(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            root = td / "broken"
            run("init", root)
            (root / "workspace/manifest.json").write_text("{broken")
            self.assertNotEqual(run("backup", root).returncode, 0)
            result = run("preserve", root)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("verification: VALID", result.stdout)
            arc = Path(result.stdout.splitlines()[0])
            self.assertEqual(run("verify", arc, "--require-sidecar").returncode, 0)
            restored = td / "restored-broken"
            self.assertEqual(run("restore", arc, restored, "--require-sidecar").returncode, 0)
            self.assertTrue((restored / "workspace/manifest.json").exists())
            self.assertNotEqual(run("validate", restored).returncode, 0)

    def test_project_root_symlink_is_rejected_consistently(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            root = td / "real"
            run("init", root)
            link = td / "link"
            try:
                link.symlink_to(root, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks unavailable")
            self.assertNotEqual(run("validate", link).returncode, 0)
            self.assertNotEqual(run("journal", link, "--title", "x", "--objective", "x", "--authority", "x").returncode, 0)
            self.assertNotEqual(run("backup", link).returncode, 0)

    def test_hardlink_snapshot_input_rejected_when_supported(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            root = td / "p"
            run("init", root)
            source = root / "ordinary.txt"
            peer = root / "ordinary-peer.txt"
            source.write_text("x")
            try:
                peer.hardlink_to(source)
            except (OSError, NotImplementedError):
                self.skipTest("hardlinks unavailable")
            self.assertNotEqual(run("backup", root).returncode, 0)
            self.assertNotEqual(run("preserve", root).returncode, 0)


    def test_error_and_ai_error_logs_are_canonical_and_append_only(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "p"
            self.assertEqual(run("init", root).returncode, 0)
            e = run("error-log", root, "--title", "General failure", "--summary", "Operation failed",
                    "--observed", "nonzero result", "--evidence", "exit=2")
            self.assertEqual(e.returncode, 0, e.stderr)
            self.assertEqual(e.stdout.strip(), "E-001")
            ae = run("ai-error-log", root, "--title", "False completion", "--category", "FALSE_COMPLETION",
                     "--expected", "Report failure", "--observed", "Reported success",
                     "--error-ref", "E-001", "--evidence", "response transcript")
            self.assertEqual(ae.returncode, 0, ae.stderr)
            self.assertEqual(ae.stdout.strip(), "AE-001")
            self.assertIn("E-001", (root / "workspace/ERROR_LOG.md").read_text())
            self.assertIn("AE-001", (root / "workspace/AI_ERROR_LOG.md").read_text())
            self.assertEqual(run("validate", root).returncode, 0)


if __name__ == "__main__":
    unittest.main()
