#!/usr/bin/env python3
"""Explicitly resolve a machine-local token without changing Git or DNL files."""

from __future__ import annotations

import argparse
from pathlib import Path

from dnl_config import DnlConfigError, load_dnl_config
from local_paths import LocalPathError, resolve_local_path


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("token", help="An explicit local {@token} or {@token}/relative/path")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2],
                        help="The DNL repository holding dnl-config.toml and PATHS.json")
    args = parser.parse_args(argv)
    try:
        result = resolve_local_path(load_dnl_config(args.root.resolve()), args.token)
    except (DnlConfigError, LocalPathError) as exc:
        parser.error(str(exc))
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
