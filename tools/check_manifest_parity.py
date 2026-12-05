#!/usr/bin/env python3
"""Check that VSRC plugin clients use one version and a portable MCP command.

This is a local, dependency-free source check. It never launches VSRC or
connects to a user device; successful output is not an actual-fire receipt.
"""

import json
import sys
from pathlib import Path


FILES = (
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    "gemini-extension.json",
    "mcp.json",
    ".mcp.json",
    "opencode/opencode.json",
)

VERSION_FIELDS = (
    ("plugin.json", ("version",)),
    (".claude-plugin/plugin.json", ("version",)),
    (".claude-plugin/marketplace.json", ("plugins", 0, "version")),
    (".claude-plugin/marketplace.json", ("metadata", "version")),
    ("gemini-extension.json", ("version",)),
)

COMMAND_FIELDS = (
    ("mcp.json", ("mcpServers", "vsrc", "command"), "vsrc-mcp"),
    (".mcp.json", ("mcpServers", "vsrc", "command"), "vsrc-mcp"),
    ("gemini-extension.json", ("mcpServers", "vsrc", "command"), "vsrc-mcp"),
    ("opencode/opencode.json", ("mcp", "vsrc", "command"), ["vsrc-mcp"]),
)


class MissingField(Exception):
    pass


def _get(obj, keys):
    for key in keys:
        try:
            obj = obj[key]
        except (KeyError, IndexError, TypeError) as error:
            raise MissingField(".".join(map(str, keys))) from error
    return obj


def validate_manifests(root: Path) -> list[str]:
    """Return ordered, actionable source errors; an empty list means consistency."""
    root = Path(root)
    errors = []
    docs = {}
    for rel in FILES:
        path = root / rel
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            errors.append(f"{rel}: missing JSON manifest")
            continue
        except (UnicodeError, json.JSONDecodeError) as error:
            errors.append(f"{rel}: invalid JSON ({type(error).__name__})")
            continue
        if not isinstance(data, dict):
            errors.append(f"{rel}: root JSON must be an object")
            continue
        docs[rel] = data

    primary = docs.get("plugin.json")
    version = primary.get("version") if primary is not None else None
    if primary is not None:
        if primary.get("name") != "vsrc":
            errors.append("plugin.json: name must be vsrc")
        if not isinstance(version, str) or not version.strip():
            errors.append("plugin.json: version must be a non-empty string")
            version = None

    for rel, keys in VERSION_FIELDS:
        doc = docs.get(rel)
        if doc is None or version is None:
            continue
        try:
            actual = _get(doc, keys)
        except MissingField:
            errors.append(f"{rel}: version field {'.'.join(map(str, keys))} missing")
            continue
        if actual != version:
            errors.append(f"{rel}: version {actual!r} differs from plugin.json {version!r}")

    for rel, keys, expected in COMMAND_FIELDS:
        doc = docs.get(rel)
        if doc is None:
            continue
        try:
            actual = _get(doc, keys)
        except MissingField:
            errors.append(f"{rel}: MCP command field missing")
            continue
        if actual != expected:
            errors.append(
                f"{rel}: MCP command {actual!r} is not portable; "
                f"expected {expected!r} (installer-provided PATH lookup)"
            )

    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = validate_manifests(root)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        print(f"VSRC manifest parity FAILED: {len(errors)} issue(s)", file=sys.stderr)
        return 1
    print("VSRC manifest parity OK (source only; runtime not verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
