#!/usr/bin/env python3
"""Verify the Bash-command audit log's hash chain.

Chain-only (no git-history anchor, unlike scripts/governance/ledger_verify.py
-- see DECISIONS.bash-audit-log.md for why: this log accumulates far faster
than the decision ledger, and the maintainer has not committed to
git-tracking it at all). Exits non-zero if any entry was altered, reordered,
or removed after being written. See specs/bash-audit-log.md.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402
from audit_log import AUDIT_PATH_REL, entry_hash, read_entries  # noqa: E402


def verify(entries):
    prev_hash = None
    for i, entry in enumerate(entries):
        stored_hash = entry.get("entry_hash")
        without_hash = {k: v for k, v in entry.items() if k != "entry_hash"}
        if without_hash.get("prev_hash") != prev_hash:
            return i, "prev_hash does not match the previous entry's hash"
        expected = entry_hash(prev_hash, without_hash)
        if expected != stored_hash:
            return i, "entry_hash mismatch -- entry was altered after being written"
        prev_hash = stored_hash
    return None


def main():
    root = lib.repo_root()
    audit_path = root / AUDIT_PATH_REL

    if not audit_path.exists():
        print("PASS: audit log does not exist yet (0 entries)")
        sys.exit(0)

    entries = read_entries(audit_path)
    failure = verify(entries)

    if failure is not None:
        index, reason = failure
        print(f"BLOCKED: entry {index}: {reason}", file=sys.stderr)
        sys.exit(1)

    print(f"PASS: audit log verified, {len(entries)} entries, chain intact")
    sys.exit(0)


if __name__ == "__main__":
    main()
