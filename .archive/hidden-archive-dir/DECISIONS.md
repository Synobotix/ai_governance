# DECISIONS.hidden-archive-dir

This file is a mutable, feature-scoped scratchpad of decisions made while
implementing this feature. It is not the system of record for durable
decisions — those belong in the ADR-backed decision ledger
(`.governance/ledger/decisions.jsonl`, see `.opencode/_constitution.md`
Article 4). Use this file for local, feature-lifetime notes only.

## Log

- 2026-07-05 — Origin: user asked, right after `feature-archival` merged,
  whether `archive/` should be hidden (`.archive/`) to match this repo's
  existing convention (`.governance/`, `.opencode/`, `.claude/` are all
  dot-prefixed). Agreed — no counter-argument: unlike source code the user
  actively edits, archived STATE/TODO/DECISIONS are occasionally-read
  historical records, same category as `.governance/ledger/` (already
  hidden and still human-readable on demand via `cat`/an editor's
  show-hidden toggle).
- 2026-07-05 — Not filing a new ADR for this: it's a correction to
  `feature-archival`'s own recent decision, not a new durable governance
  decision in its own right. Noted here instead.
- 2026-07-05 — Not rewriting `specs/feature-archival.md` or the already-
  archived `DECISIONS.feature-archival.md`: they're the historical record
  of what was actually decided and built at the time (`archive/`, not
  `.archive/`) — rewriting history to match a later correction would erase
  the trail of why the correction happened at all.
