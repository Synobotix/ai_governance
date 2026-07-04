#!/usr/bin/env python3
"""Append-only decision ledger writer.

See specs/governance-mvp.md and .opencode/_constitution.md Article 4.
Never edit or remove a line after it is written -- use ledger_verify.py
to detect tampering. This script is the only sanctioned way to write to
.governance/ledger/decisions.jsonl; direct edits are forbidden by
constitution Article 3 and caught by ledger_verify.py's hash chain.
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

LEDGER_PATH_REL = Path(".governance/ledger/decisions.jsonl")
VALID_TYPES = ("adr", "conflict_verdict", "governance_verdict")


def read_entries(ledger_path):
    if not ledger_path.exists():
        return []
    entries = []
    for line in ledger_path.read_text().splitlines():
        line = line.strip()
        if line:
            entries.append(json.loads(line))
    return entries


def entry_hash(prev_hash, entry_without_hash):
    canonical = json.dumps(entry_without_hash, sort_keys=True, separators=(",", ":"))
    return lib.sha256_bytes((str(prev_hash) + canonical).encode("utf-8"))


def append_entry(root, entry_type, slug, status, decision, supersedes):
    ledger_path = root / LEDGER_PATH_REL
    ledger_path.parent.mkdir(parents=True, exist_ok=True)

    entries = read_entries(ledger_path)
    prev_hash = entries[-1]["entry_hash"] if entries else None
    seq = len(entries) + 1

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    entry = {
        "id": f"{now}-{entry_type}-{seq:04d}",
        "type": entry_type,
        "slug": slug,
        "status": status,
        "decision": decision,
        "supersedes": supersedes,
        "prev_hash": prev_hash,
    }
    entry["entry_hash"] = entry_hash(prev_hash, entry)

    with ledger_path.open("a") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")

    return entry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--type", required=True, choices=VALID_TYPES)
    parser.add_argument("--slug", required=True)
    parser.add_argument("--status", required=True)
    parser.add_argument("--decision", required=True)
    parser.add_argument("--supersedes", action="append", default=[])
    args = parser.parse_args()

    root = lib.repo_root()
    entry = append_entry(root, args.type, args.slug, args.status, args.decision, args.supersedes)
    print(json.dumps(entry, indent=2))


if __name__ == "__main__":
    main()
