"""Read TOML on Python 3.9+ without an external installation."""

import sys

if sys.version_info >= (3, 11):
    from tomllib import TOMLDecodeError, load, loads
else:
    from pathlib import Path

    # Use our own regular package, even when this tool directory was later
    # than another package directory on the import search path.
    _TOOL_ROOT = str(Path(__file__).resolve().parent)
    if _TOOL_ROOT in sys.path:
        sys.path.remove(_TOOL_ROOT)
    sys.path.insert(0, _TOOL_ROOT)
    from _vendor.tomli import TOMLDecodeError, load, loads

__all__ = ("TOMLDecodeError", "load", "loads")
