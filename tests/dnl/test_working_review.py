"""Exercise the published vocabularies and scanner boundaries, not reviewer judgment."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = ROOT / "scripts/dnl"
sys.path.insert(0, str(TOOLS))

from dnl_config import load_dnl_config
from dnl_util_core.commands.link import should_process_markdown
from yaml_header import parse_dnl_header


def table_values(path: str, heading: str) -> set[str]:
    section = (ROOT / path).read_text(encoding="utf-8").split(heading, 1)[1]
    return set(re.findall(r"^\| `([^`]+)` \|", section.split("\n## ", 1)[0], re.M))


class WorkingReviewTest(unittest.TestCase):
    def test_lifecycle_vocabulary_stays_separate_from_document_trust(self) -> None:
        states = table_values("DNL-system/workflow/working-authoring-rule.md", "## `DNL Status`")
        self.assertEqual(states, {"not-ready", "ready", "promoting", "promoted", "closed-no-change"})
        self.assertEqual(states, table_values("working/README.md", "## DNL Status values"))
        decisions = table_values("DNL-system/workflow/working-to-dnl.md", "## Review one claim")
        self.assertEqual(decisions, {"PROMOTE", "COVERED", "OBSOLETE", "NO-VALUE", "HOLD"})
        for value in states | decisions:
            with self.subTest(status=value):
                header = parse_dnl_header(f'---\nname: "Guide"\nstatus: "{value}"\ntags: ["demo"]\n---\n')
                self.assertTrue(any("status must be" in error for error in header.errors))

    def test_manual_exercise_has_one_changed_source_line_and_one_missing_input(self) -> None:
        # Protect the inputs without publishing a reviewer answer key.
        directory = ROOT / "tests/dnl/fixtures/working-review"
        snapshots = []
        for name in ("A.txt", "B.txt"):
            source = (directory / name).read_text(encoding="utf-8").splitlines()[1:]
            snapshots.append(source)
        before, after = snapshots
        self.assertEqual(len(before), len(after))
        self.assertEqual(sum(a != b for a, b in zip(before, after)), 1)
        self.assertFalse((directory / "C.txt").exists())

    def test_old_and_new_working_sources_stay_out_of_canonical_qa(self) -> None:
        config = load_dnl_config(ROOT)
        manual = ".agents/automations/working-review/README.md"
        fixture = "tests/dnl/fixtures/working-review/README.md"
        files = {
            manual: (ROOT / manual).read_bytes(),
            fixture: (ROOT / fixture).read_bytes(),
            "working/legacy/README.md": b"# Legacy\n- DNL Status: promoted\n",
            "working/done/README.md": b"# Done\n- Type: domain-work\n- DNL Status: closed-no-change\n",
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "dnl-config.toml").write_bytes((ROOT / "dnl-config.toml").read_bytes())
            for path, data in files.items():
                self.assertFalse(should_process_markdown(path, config))
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_bytes(data)
            guide = root / "DNL-system/guide.md"
            guide.parent.mkdir()
            guide.write_text('---\nname: "Guide"\nstatus: "draft"\ntags: ["demo"]\n---\n', encoding="utf-8")
            result = subprocess.check_output(
                [sys.executable, str(TOOLS / "qa.py"), "--profile", "full", "--fail-on", "all", "--json-summary"],
                cwd=root, text=True,
            )
            self.assertEqual(json.loads(result)["files_checked"], 1)
            for path, data in files.items():
                self.assertEqual((root / path).read_bytes(), data)
            self.assertEqual(parse_dnl_header(guide.read_text(encoding="utf-8")).status, "draft")
