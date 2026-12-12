from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "dnl"))

from dnl_config import load_dnl_config
from dnl_util_core.commands.link import parse_document_links, should_process_markdown


class UpdateBoundariesTest(unittest.TestCase):
    def test_configured_scan_and_qa_inputs_exist(self) -> None:
        # The scanners can silently skip a removed or renamed knowledge root.
        config = load_dnl_config(ROOT)
        inputs = set(config.scan_include)
        inputs.update(config.profiles["portal"], config.profiles["links"])
        for name in sorted(inputs):
            with self.subTest(source=name):
                self.assertTrue((ROOT / name).exists(), name)

    def test_entry_and_system_routes_resolve_after_customization(self) -> None:
        # AGENTS.md is outside the default index. A fresh index can also
        # faithfully describe missing targets in docs/ or .repo-history/.
        config = load_dnl_config(ROOT)
        tracked = subprocess.check_output(
            ["git", "ls-files", "-z", "--", "DNL-system"], cwd=ROOT, text=True
        )
        sources = {"AGENTS.md", "DNL-system/README.md"}
        sources.update(
            name for name in tracked.split("\0") if name and should_process_markdown(name, config)
        )
        for name in sorted(sources):
            with self.subTest(source=name):
                links, _, missing, errors = parse_document_links(ROOT, ROOT / name, config)
                self.assertEqual(errors, [])
                self.assertEqual(missing, [])
                broken = [link["token"] for link in links if link.get("unresolvedReason")]
                self.assertEqual(broken, [])

    def test_local_context_and_runtime_outputs_stay_ignored(self) -> None:
        # Without --no-index a tracked file also fails this check.
        paths = [
            "PATHS.md",
            "CURRENT_USER_DEMO.md",
            ".agents/skills/dnl-query/tag-index/manifest.json",
            ".agents/skills/dnl-query/link-index/manifest.json",
            ".agents/skills/dnl-builder/reports/qa-report.md",
        ]
        if (ROOT / "CURRENT_WORKING").is_dir():
            paths.append("CURRENT_WORKING/demo.md")
        ignored = subprocess.run(
            ["git", "check-ignore", "--stdin"],
            cwd=ROOT,
            input="\n".join(paths) + "\n",
            text=True,
            capture_output=True,
        )
        self.assertIn(ignored.returncode, (0, 1), ignored.stderr)
        self.assertCountEqual(ignored.stdout.splitlines(), paths)


if __name__ == "__main__":
    unittest.main()
