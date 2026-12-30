"""Strict, machine-local JSON bindings; logical DNL indexes stay independent."""

from __future__ import annotations

import json
import ntpath
import os
import re
from pathlib import Path

from repository_identity import IdentityError, verify_checkout

TOKEN = re.compile(r"[A-Za-z0-9_.-]+")
REFERENCE = re.compile(r"\{@([A-Za-z0-9_.-]+)\}([/\\].*)?")
PATH_FILENAME = "PATHS.json"


class LocalPathError(ValueError):
    pass


def absolute_binding_kind(value: str) -> str | None:
    """Recognize drive-root or POSIX syntax without filesystem probes."""
    # A Windows UNC/device namespace may start with either separator,
    # including a mixed leading pair. Never accept it as a POSIX root.
    if re.match(r"^[\\/]{2}", value):
        return None
    if re.match(r"^[A-Za-z]:[/\\]", value):
        return "windows" if ":" not in value[2:] else None
    return "posix" if value.startswith("/") else None


def native_binding_path(value: str, *, windows: bool) -> Path:
    """Reject incompatible path syntax before the caller checks the disk."""
    expected = "windows" if windows else "posix"
    if absolute_binding_kind(value) != expected:
        raise LocalPathError("Selected directory has the wrong OS path format")
    return Path(value)


def read_bindings(path_file: Path) -> dict[str, str | None]:
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise LocalPathError("Duplicate JSON binding key")
            result[key] = value
        return result
    if path_file.is_symlink() or not path_file.is_file():
        raise LocalPathError("No local PATHS.json file; configure an explicit path first")
    try:
        data = json.loads(path_file.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise LocalPathError("Cannot read PATHS.json as a UTF-8 JSON object") from exc
    if not isinstance(data, dict):
        raise LocalPathError("PATHS.json must contain one object")
    for key, value in data.items():
        if not TOKEN.fullmatch(key):
            raise LocalPathError("Invalid token name in PATHS.json")
        if value is None:
            continue
        if not isinstance(value, str) or not value or value != value.strip() or any(ord(c) < 32 for c in value):
            raise LocalPathError("Invalid path binding value")
        if absolute_binding_kind(value) is None or ".." in re.split(r"[/\\]+", value):
            raise LocalPathError("Binding must be an absolute directory path with no parent traversal or drive switch")
    return data


def resolve_local_path(config, expression: str) -> Path:
    match = REFERENCE.fullmatch(expression)
    if not match:
        raise LocalPathError("Use an explicit {@token} or {@token}/relative/path")
    token, suffix = match.groups()
    if token in config.internal_paths:
        raise LocalPathError("Internal DNL tokens belong to the shared config, not the local path map")
    bindings = read_bindings(config.root / PATH_FILENAME)
    if token not in bindings or bindings[token] is None:
        raise LocalPathError(f"No configured local binding for {{@{token}}}")
    path = native_binding_path(bindings[token], windows=os.name == "nt")
    if not path.is_absolute() or not path.is_dir():
        raise LocalPathError("Selected directory is missing or has the wrong OS path format")
    try:
        root = path.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise LocalPathError("Cannot verify the selected directory") from exc
    rule = config.external_paths.get(token)
    if rule and rule.remote_url is not None:
        try:
            verify_checkout(path, rule.remote_url)
        except IdentityError as exc:
            raise LocalPathError(str(exc)) from exc
    raw = (suffix or "").lstrip("/\\")
    if ntpath.splitdrive(raw)[0] or ":" in raw or any(ord(c) < 32 for c in raw):
        raise LocalPathError("Path suffix must not switch drives or use alternate streams")
    parts = [part for part in re.split(r"[/\\]+", raw) if part]
    if ".." in parts:
        raise LocalPathError("Path suffix must not traverse a parent directory")
    try:
        resolved = root.joinpath(*parts).resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise LocalPathError("Requested path does not exist or cannot be resolved") from exc
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise LocalPathError("Path suffix resolves outside the configured directory") from exc
    if not resolved.exists():
        raise LocalPathError("Requested path does not exist")
    return resolved
