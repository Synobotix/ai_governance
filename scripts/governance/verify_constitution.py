#!/usr/bin/env python3
"""Verify that .claude/_constitution.md mirrors .opencode/_constitution.md
byte-for-byte. Exit 0 if identical, exit 1 with a diff summary otherwise.

See .opencode/_constitution.md and specs/governance-mvp.md.
"""
import difflib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402


def main():
    root = lib.repo_root()
    kind, message = lib.constitution_status(root)

    if kind == "ok":
        print(f"PASS: {message}")
        sys.exit(0)

    print(f"BLOCKED: {message}", file=sys.stderr)

    if kind == "drift":
        src = root / lib.CONSTITUTION_SOURCE_REL
        mirror = root / lib.CONSTITUTION_MIRROR_REL
        diff = difflib.unified_diff(
            src.read_text().splitlines(keepends=True),
            mirror.read_text().splitlines(keepends=True),
            fromfile=str(lib.CONSTITUTION_SOURCE_REL),
            tofile=str(lib.CONSTITUTION_MIRROR_REL),
        )
        sys.stderr.writelines(diff)

    sys.exit(1)


if __name__ == "__main__":
    main()
