# DECISIONS.feature-archival

This file is a mutable, feature-scoped scratchpad of decisions made while
implementing this feature. It is not the system of record for durable
decisions — those belong in the ADR-backed decision ledger
(`.governance/ledger/decisions.jsonl`, see `.opencode/_constitution.md`
Article 4). Use this file for local, feature-lifetime notes only.

## Log

- 2026-07-05 — Origin: the user pointed out that 15 STATE/TODO/DECISIONS
  files had accumulated at root after 5 features in one session, and asked
  whether a SQLite (then a NoSQL) database would be more maintainable.
  Both were discussed and rejected in conversation before this feature
  started: a consolidated data store of any kind (relational or document)
  breaks `skills/worktree/SKILL.md`'s isolation model (`1 feature = 1
  worktree = 1 branch`) — two parallel features touching the same shared
  DB file would produce a merge conflict on every simultaneous completion,
  which never happens today because each feature's STATE/TODO/DECISIONS
  are separate files. Archive-on-completion + a plain JSONL index
  (same append-only spirit as the decision ledger) was agreed instead.

- 2026-07-05 — The archive index (`archive/index.jsonl`) is deliberately
  NOT hash-chained like the decision ledger. It's a derived summary for
  convenience querying, not a source of record — the full content is
  still sitting in `archive/<slug>/` and in git history either way, so
  tampering with the index doesn't hide anything a hash chain would need
  to protect. Adding chain machinery here would be process theater, not a
  real protection (contrast with the decision ledger, where the chain
  protects the *only* copy of a durable decision's record).

- 2026-07-05 — Did not wire an automated git hook (e.g. `post-merge`) to
  trigger archival. Reliably distinguishing "this merge landed a feature on
  `main`" from "this merge synced `main` back into a feature branch" (or
  any other merge direction) from inside a generic hook is a real design
  problem, not a small addition — left as a manual/agent-performed step,
  same trust model already established for `ledger_append.py` (nothing
  automatically detects when an ADR should be appended either).
