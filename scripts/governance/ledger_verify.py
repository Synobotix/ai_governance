#!/usr/bin/env python3
"""Verify the append-only decision ledger's hash chain.

Exits non-zero if any entry was altered, reordered, or removed after
being written. See .opencode/_constitution.md Article 4 and
specs/governance-mvp.md.

The hash chain alone only proves internal self-consistency: a ledger
truncated to zero entries and rebuilt from scratch is a perfectly valid
chain. --mode adds a git-history anchor so truncation/rewrite of
previously-committed entries is caught too (see
specs/governance-hardening-v2.md).
"""
import argparse
import subprocess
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


def _git_show(root, ref, rel_path):
    """Content of rel_path at ref, or None if the ref or path doesn't exist."""
    r = subprocess.run(
        ["git", "show", f"{ref}:{rel_path}"],
        cwd=root, capture_output=True, text=True,
    )
    if r.returncode != 0:
        return None
    return r.stdout


def _has_upstream(root):
    r = subprocess.run(
        ["git", "rev-parse", "--symbolic-full-name", "@{upstream}"],
        cwd=root, capture_output=True, text=True,
    )
    return r.returncode == 0


def verify_against_git(root, ledger_path, ref):
    """Require the working-tree ledger to be a strict append-only superset of
    its content at `ref`. Returns None on success (including the bootstrap
    case where the ledger didn't exist at `ref` yet), or an error string."""
    anchor_text = _git_show(root, ref, str(LEDGER_PATH_REL))
    if anchor_text is None:
        return None  # nothing to anchor against yet -- bootstrapping
    anchor_lines = [line for line in anchor_text.splitlines() if line.strip()]
    current_text = ledger_path.read_text() if ledger_path.exists() else ""
    current_lines = [line for line in current_text.splitlines() if line.strip()]
    if len(current_lines) < len(anchor_lines):
        return (
            f"ledger shrank relative to {ref}: {len(anchor_lines)} -> "
            f"{len(current_lines)} lines -- entries were removed after being committed"
        )
    for i, line in enumerate(anchor_lines):
        if current_lines[i] != line:
            return (
                f"ledger line {i} diverges from its committed value at {ref} -- "
                "history was rewritten, not appended to"
            )
    return None


def _resolve_ref_or_exit(mode, root):
    """Returns the git-anchor ref for `mode`, or None if no anchoring was
    requested. Exits(1) if pre-push mode has no resolvable upstream --
    fail closed, since silently skipping here would let local-only commits
    (including a full deletion of the ledger) go unverified before push."""
    if mode is None:
        return None
    if mode == "pre-push" and not _has_upstream(root):
        print(
            "BLOCKED: pre-push ledger check requires a configured upstream "
            "to anchor against ('git rev-parse @{upstream}' failed) -- "
            "cannot verify the ledger wasn't tampered with (including "
            "deletion) in local-only commits. Configure a remote tracking "
            "branch, or this push cannot be verified.",
            file=sys.stderr,
        )
        sys.exit(1)
    return "@{upstream}" if mode == "pre-push" else "HEAD"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--mode", choices=["pre-commit", "pre-push"], default=None,
        help="anchor verification against git history: HEAD for pre-commit, "
             "@{upstream} for pre-push. Omit for chain-only verification "
             "(no git-history anchor) -- preserves prior behavior for any "
             "other caller.",
    )
    group.add_argument(
        "--ref", default=None,
        help="anchor verification against this exact git ref, bypassing "
             "--mode's HEAD/@{upstream} selection entirely -- for CI use, "
             "where neither ambient ref reliably means the right thing "
             "(HEAD in a fresh checkout trivially equals the working tree; "
             "@{upstream} tracking isn't reliably configured on a checkout "
             "of a specific ref/PR). Mutually exclusive with --mode.",
    )
    args = parser.parse_args()

    root = lib.repo_root()
    ledger_path = root / LEDGER_PATH_REL
    ref = args.ref if args.ref is not None else _resolve_ref_or_exit(args.mode, root)

    if not ledger_path.exists():
        if ref is not None:
            # The anchor must be checked even when the file is absent --
            # otherwise deleting the ledger entirely (rm decisions.jsonl)
            # bypasses the git-anchor protection below by construction: a
            # missing file was previously always treated as "never existed".
            anchor_text = _git_show(root, ref, str(LEDGER_PATH_REL))
            if anchor_text is not None and any(
                line.strip() for line in anchor_text.splitlines()
            ):
                print(
                    f"BLOCKED: ledger file is missing but existed at {ref} "
                    "with entries -- it was deleted after being committed",
                    file=sys.stderr,
                )
                sys.exit(1)
        print("PASS: ledger does not exist yet (0 entries)")
        sys.exit(0)

    entries = read_entries(ledger_path)
    failure = verify(entries)

    if failure is not None:
        index, entry_id, reason = failure
        print(f"BLOCKED: entry {index} ({entry_id}): {reason}", file=sys.stderr)
        sys.exit(1)

    if ref is not None:
        git_failure = verify_against_git(root, ledger_path, ref)
        if git_failure is not None:
            print(f"BLOCKED: {git_failure}", file=sys.stderr)
            sys.exit(1)

    print(f"PASS: ledger verified, {len(entries)} entries, chain intact")
    sys.exit(0)


if __name__ == "__main__":
    main()
