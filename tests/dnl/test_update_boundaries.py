from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "dnl"))

from dnl_config import load_dnl_config
from dnl_util_core.commands.link import parse_document_links, should_process_markdown


class UpdateBoundariesTest(unittest.TestCase):
    def test_scanners_exclude_only_the_named_history_subtree(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            # A matching ancestor outside the checkout must not hide the repository.
            root = Path(tmp) / "working" / "workspace"
            root.mkdir(parents=True)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            (root / "dnl-config.toml").write_text(
                '[scan]\ninclude = ["system", "product"]\n'
                'exclude = ["working", "system/history"]\n'
                '[profiles]\nportal = ["system/history/old.md", "product/history/live.md"]\n',
                encoding="utf-8",
            )
            for name in (
                "system/history/old.md",
                "system/history/deeper/old.md",
                "product/working/old.md",
                "system/history-next/live.md",
                "product/history/live.md",
            ):
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(
                    '---\nname: "Sample"\nstatus: "draft"\ntags: ["demo"]\npaths: {}\n---\n',
                    encoding="utf-8",
                )

            def run(tool: str, *args: str) -> str:
                return subprocess.check_output(
                    [sys.executable, str(ROOT / "scripts" / "dnl" / tool), *args],
                    cwd=root,
                    text=True,
                )

            for kind in ("tag", "link"):
                run("dnl_util.py", kind, "index", "build")
                manifest = root / ".agents/skills/dnl-query" / f"{kind}-index/manifest.json"
                self.assertEqual(json.loads(manifest.read_text(encoding="utf-8"))["documents"], 2)
            self.assertCountEqual(
                run("query.py", "docs", "--tag", "demo", "--format", "paths").splitlines(),
                ["system/history-next/live.md", "product/history/live.md"],
            )
            for profile, count in (("full", 2), ("portal", 1)):
                summary = run("qa.py", "--profile", profile, "--json-summary")
                self.assertEqual(json.loads(summary)["files_checked"], count)
            self.assertIn("Scanned 2 Markdown files", run("lint.py", "--root", "."))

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
            "PATHS.json",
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
