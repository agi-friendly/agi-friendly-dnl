from __future__ import annotations

import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL_ROOT = Path(__file__).resolve().parents[2] / "scripts" / "dnl"
sys.path.insert(0, str(TOOL_ROOT))
import toml_compat


class TomlCompatibilityTest(unittest.TestCase):
    def test_backend_and_read_semantics(self):
        expected = "tomllib." if sys.version_info >= (3, 11) else "_vendor.tomli."
        self.assertTrue(toml_compat.loads.__module__.startswith(expected))
        text = '[paths.external.sample]\nremote_url = "https://example.invalid/sample.git"\n'
        self.assertEqual(toml_compat.loads(text), toml_compat.load(io.BytesIO(text.encode("utf-8"))))
        with self.assertRaises(toml_compat.TOMLDecodeError):
            toml_compat.loads("x=1\nx=2")

    def test_unrelated_vendor_package_does_not_override_local_reader(self):
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "_vendor"
            fake.mkdir()
            (fake / "__init__.py").write_text(
                "raise RuntimeError('unrelated package must not load')\n", encoding="utf-8")
            code = """
import pathlib,sys
sys.path.extend([sys.argv[1], sys.argv[2]])
import toml_compat
assert toml_compat.loads("v = 1") == {"v":1}
if sys.version_info < (3,11):
    import _vendor
    assert pathlib.Path(_vendor.__file__).resolve() == pathlib.Path(sys.argv[2], "_vendor", "__init__.py").resolve()
else:
    assert "_vendor" not in sys.modules
"""
            result = subprocess.run(
                [sys.executable, "-I", "-B", "-c", code, tmp, str(TOOL_ROOT)],
                text=True, capture_output=True, check=False)
            self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
