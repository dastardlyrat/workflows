from __future__ import annotations

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PUBLIC_ROOTS = (ROOT / "README.md", ROOT / "docs", ROOT / "templates", ROOT / "examples")
REJECTED_NAMES = re.compile(r"\b(song|spell|recipe|orchestra|conductor|caster|chef)\b", re.IGNORECASE)
STACK_IDS = {f"SWSTACK-{number:03d}" for number in range(1, 20)}


def public_markdown_files() -> list[Path]:
    files: list[Path] = []
    for root in PUBLIC_ROOTS:
        if root.is_file():
            files.append(root)
        else:
            files.extend(root.rglob("*.md"))
    return sorted(files)


class ProjectLanguageTests(unittest.TestCase):
    def test_public_documents_use_software_native_names(self) -> None:
        failures: list[str] = []
        for path in public_markdown_files():
            match = REJECTED_NAMES.search(path.read_text(encoding="utf-8"))
            if match:
                failures.append(f"{path.relative_to(ROOT)}: {match.group(0)}")
        self.assertEqual([], failures)

    def test_reference_and_crosswalk_templates_cover_all_elements(self) -> None:
        reference = (ROOT / "templates" / "REFERENCE_STACK.md").read_text(encoding="utf-8")
        crosswalk = (ROOT / "templates" / "EQUIVALENCE_CROSSWALK.md").read_text(encoding="utf-8")
        for identifier in STACK_IDS:
            self.assertIn(identifier, reference)
            self.assertIn(identifier, crosswalk)


if __name__ == "__main__":
    unittest.main()
