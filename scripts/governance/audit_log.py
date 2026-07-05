#!/usr/bin/env python3
"""Append-only, hash-chained audit log for Bash tool calls.

Written by a Claude Code PostToolUse hook (matcher "Bash" in
.claude/settings.json -- drafted for the maintainer, see
DECISIONS.bash-audit-log.md; this script does not filter by tool type
itself, it trusts the hook's own matcher).

This does NOT prevent the Bash-routed governance bypass disclosed in
.opencode/_constitution.md Article 6 -- an agent (or human) with Bash
access could disable this hook or delete this log the same way any other
protected path can be tampered with via Bash. What it changes: doing so now
takes a separate, additional action, and everything logged before that
action remains as evidence. Detection, not prevention -- see
specs/bash-audit-log.md.

This script must never raise and must never exit non-zero: a failure to
log must not break the session that triggered it.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

AUDIT_PATH_REL = Path(".governance/audit/bash-commands.jsonl")


def read_entries(path):
    if not path.exists():
        return []
    entries = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if line:
            entries.append(json.loads(line))
    return entries


def entry_hash(prev_hash, entry_without_hash):
    canonical = json.dumps(entry_without_hash, sort_keys=True, separators=(",", ":"))
    return lib.sha256_bytes((str(prev_hash) + canonical).encode("utf-8"))


def append_entry(root, command, description, cwd, raw_payload):
    audit_path = root / AUDIT_PATH_REL
    audit_path.parent.mkdir(parents=True, exist_ok=True)

    entries = read_entries(audit_path)
    prev_hash = entries[-1]["entry_hash"] if entries else None

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    entry = {
        "timestamp": now,
        "command": command,
        "description": description,
        "cwd": cwd,
        "raw_payload": raw_payload,
        "prev_hash": prev_hash,
    }
    entry["entry_hash"] = entry_hash(prev_hash, entry)

    with audit_path.open("a") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")

    return entry


def main():
    try:
        raw_text = sys.stdin.read()
        payload = json.loads(raw_text) if raw_text.strip() else None
    except (json.JSONDecodeError, ValueError):
        payload = None

    if payload is None:
        # Malformed or empty stdin -- nothing was actually received from the
        # hook, so there is nothing to log. Logging a null entry per failed
        # parse would just be noise on every non-JSON or empty invocation.
        sys.exit(0)

    command = None
    description = None
    cwd = None
    if isinstance(payload, dict):
        tool_input = payload.get("tool_input")
        if isinstance(tool_input, dict):
            command = tool_input.get("command")
            description = tool_input.get("description")
        cwd = payload.get("cwd")

    try:
        root = lib.repo_root()
        append_entry(root, command, description, cwd, payload)
    except Exception as e:  # noqa: BLE001 -- must never break the caller
        print(f"audit_log.py: failed to append entry: {e}", file=sys.stderr)

    sys.exit(0)


if __name__ == "__main__":
    main()
