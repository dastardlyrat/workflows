from __future__ import annotations

import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "library-checkout"
TOOL = ROOT / "tools" / "validate_stack_package.py"
SPEC = importlib.util.spec_from_file_location("validate_stack_package", TOOL)
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class StackPackageValidatorTests(unittest.TestCase):
    def make_copy(self, destination: Path) -> Path:
        return Path(shutil.copytree(EXAMPLE, destination / "package"))

    def test_library_example_is_structurally_valid(self) -> None:
        result = VALIDATOR.validate_package(EXAMPLE)
        self.assertTrue(result["valid"], result["errors"])
        self.assertEqual(6, result["files_read"])
        self.assertEqual(19, result["required_elements"])

    def test_missing_required_file_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            package = self.make_copy(Path(directory))
            (package / "SYSTEM_INTENT.md").unlink()
            result = VALIDATOR.validate_package(package)
            self.assertFalse(result["valid"])
            self.assertIn("SYSTEM_INTENT.md: required file is missing", result["errors"])

    def test_unresolved_template_marker_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            package = self.make_copy(Path(directory))
            path = package / "SYSTEM_INTENT.md"
            path.write_text(path.read_text(encoding="utf-8") + "\n[REPLACE: unfinished]\n", encoding="utf-8")
            result = VALIDATOR.validate_package(package)
            self.assertFalse(result["valid"])
            self.assertIn("SYSTEM_INTENT.md: unresolved template marker remains", result["errors"])

    def test_missing_reference_requirement_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            package = self.make_copy(Path(directory))
            path = package / "REFERENCE_STACK.md"
            text = path.read_text(encoding="utf-8")
            text = text.replace("## SWSTACK-015 — Behavioral equivalence and determinism", "## Behavioral equivalence and determinism")
            path.write_text(text, encoding="utf-8")
            result = VALIDATOR.validate_package(package)
            self.assertFalse(result["valid"])
            self.assertIn("REFERENCE_STACK.md: missing requirement heading SWSTACK-015", result["errors"])

    def test_missing_assigned_view_element_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            package = self.make_copy(Path(directory))
            path = package / "COMPONENT_ORCHESTRATION.md"
            text = path.read_text(encoding="utf-8").replace("SWSTACK-008", "COMPONENT-EIGHT")
            path.write_text(text, encoding="utf-8")
            result = VALIDATOR.validate_package(package)
            self.assertFalse(result["valid"])
            self.assertIn(
                "COMPONENT_ORCHESTRATION.md: missing assigned element SWSTACK-008",
                result["errors"],
            )

    def test_duplicate_crosswalk_row_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            package = self.make_copy(Path(directory))
            path = package / "EQUIVALENCE_CROSSWALK.md"
            text = path.read_text(encoding="utf-8")
            duplicate = "| SWSTACK-019 | Duplicate | Constraint and Policy | none | review | resolved |\n"
            path.write_text(text + duplicate, encoding="utf-8")
            result = VALIDATOR.validate_package(package)
            self.assertFalse(result["valid"])
            self.assertIn(
                "EQUIVALENCE_CROSSWALK.md: duplicate crosswalk row SWSTACK-019",
                result["errors"],
            )

    def test_unknown_identifier_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            package = self.make_copy(Path(directory))
            path = package / "SYSTEM_INTENT.md"
            path.write_text(path.read_text(encoding="utf-8") + "\nSWSTACK-999\n", encoding="utf-8")
            result = VALIDATOR.validate_package(package)
            self.assertFalse(result["valid"])
            self.assertIn("SYSTEM_INTENT.md: unknown stack identifier SWSTACK-999", result["errors"])


if __name__ == "__main__":
    unittest.main()
