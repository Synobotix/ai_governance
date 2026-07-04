#!/usr/bin/env python3
"""Verify the append-only decision ledger's hash chain.

Exits non-zero if any entry was altered, reordered, or removed after
being written. See .opencode/_constitution.md Article 4 and
specs/governance-mvp.md.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402
from ledger_append import LEDGER_PATH_REL, entry_hash, read_entries  # noqa: E402


def verify(entries):
    prev_hash = None
    for i, entry in enumerate(entries):
        stored_hash = entry.get("entry_hash")
        without_hash = {k: v for k, v in entry.items() if k != "entry_hash"}
        if without_hash.get("prev_hash") != prev_hash:
            return i, entry.get("id"), "prev_hash does not match the previous entry's hash"
        expected = entry_hash(prev_hash, without_hash)
        if expected != stored_hash:
            return i, entry.get("id"), "entry_hash mismatch — entry was altered after being written"
        prev_hash = stored_hash
    return None


def main():
    root = lib.repo_root()
    ledger_path = root / LEDGER_PATH_REL

    if not ledger_path.exists():
        print("PASS: ledger does not exist yet (0 entries)")
        sys.exit(0)

    entries = read_entries(ledger_path)
    failure = verify(entries)

    if failure is not None:
        index, entry_id, reason = failure
        print(f"BLOCKED: entry {index} ({entry_id}): {reason}", file=sys.stderr)
        sys.exit(1)

    print(f"PASS: ledger verified, {len(entries)} entries, chain intact")
    sys.exit(0)


if __name__ == "__main__":
    main()
