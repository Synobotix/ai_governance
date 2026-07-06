# DECISIONS.gitignore-worktrees

This file is a mutable, feature-scoped scratchpad of decisions made while
implementing this feature. It is not the system of record for durable
decisions — those belong in the ADR-backed decision ledger
(`.governance/ledger/decisions.jsonl`, see `.opencode/_constitution.md`
Article 4). Use this file for local, feature-lifetime notes only.

## Log

- 2026-07-06 — Origin: user approved adding `.claude/worktrees/` to
  `.gitignore` after I proposed it, following the `git add -A` incident
  during `feature-archival` where a worktree got accidentally staged as an
  embedded git repository (gitlink). This closes the hole structurally —
  a worktree directory can never again be picked up by a broad `add`.
- 2026-07-06 — Not filing a new ADR for this: it's a mechanical
  `.gitignore` safeguard, not a durable governance decision. Noted here
  instead.
