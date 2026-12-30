"""Check AGI-Friendly routes without opening source checkouts or local bindings."""

import subprocess
import sys
import unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "dnl"))

from dnl_config import load_dnl_config
from dnl_util_core.commands.link import parse_document_links, should_process_markdown
from qa import portal_doc


class WorkspaceNavigationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = load_dnl_config(ROOT)
        cls.workspace = Path(cls.config.internal_paths["DNL-agi-friendly"])
        cls.products = cls.workspace / "products"
        files = subprocess.check_output(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard",
             "--", cls.workspace.as_posix()], cwd=ROOT, text=True
        )
        cls.pages = {
            Path(name) for name in files.split("\0")
            if name and should_process_markdown(name, cls.config)
        }
        cls.routes = defaultdict(set)
        cls.sources = defaultdict(set)
        for page in cls.pages | {Path("AGENTS.md")}:
            links, _, missing, errors = parse_document_links(ROOT, ROOT / page, cls.config)
            if missing or errors:
                raise AssertionError((page, missing, errors))
            for link in links:
                if not link["usedInBody"]:
                    continue
                if link.get("unresolvedReason"):
                    raise AssertionError((page, link))
                if link["targetKind"] == "internal":
                    cls.routes[page].add(Path(link["targetPath"]))
                elif link["targetKind"] == "external":
                    cls.sources[page].add(link["targetVariable"])

    def test_reachable_from_entry(self):
        # A route through the starter example or working notes cannot rescue an orphan.
        reached = set()
        pending = [Path("AGENTS.md")]
        while pending:
            page = pending.pop()
            if page not in reached:
                reached.add(page)
                pending.extend(self.routes[page] & self.pages)
        self.assertIn(self.workspace / "README.md", reached)
        self.assertIn(self.products / "README.md", reached)
        self.assertFalse(self.pages - reached, sorted(self.pages - reached))

    def test_registered_portals(self):
        for page in self.pages:
            if page.name == "README.md":
                with self.subTest(portal=page):
                    self.assertTrue(portal_doc(
                        page.as_posix(), self.config.profiles["portal"], self.config.portal_readme_dirs
                    ))

    def test_product_and_project_ownership(self):
        for entry in self.pages:
            if entry.match("products/DNL-product-*/README.md"):
                with self.subTest(product=entry):
                    self.assertIn(entry, self.routes[self.products / "README.md"])
            if entry.match("products/DNL-product-*/projects/DNL-*/README.md"):
                with self.subTest(project=entry):
                    product = entry.parents[2]
                    token = entry.parent.name[len("DNL-"):]
                    self.assertIn(entry, self.routes[product / "README.md"])
                    self.assertEqual(
                        self.config.internal_paths[entry.parent.name], entry.parent.as_posix()
                    )
                    self.assertIn(token, self.config.external_paths)
                    self.assertIn(token, self.sources[entry])
                    self.assertIn(self.workspace / "contributing/README.md", self.routes[entry])

    def test_screen_and_verification_routes(self):
        for name in ("hankan", "super-git"):
            project = Path(self.config.internal_paths["DNL-" + name])
            for route in ("screen/navigation.md", "build-test/README.md"):
                with self.subTest(project=project, route=route):
                    self.assertIn(project / route, self.routes[project / "README.md"])
