# STATE.hidden-archive-dir

## Mission
Rename `archive/` to `.archive/` for consistency with this repo's existing
convention of hiding infrastructure/tooling directories (`.governance/`,
`.opencode/`, `.claude/`) rather than putting them in plain sight at root —
raised by the user right after `feature-archival` merged.

## Feature type
bug fix (naming/UX correction to a feature that just merged)

## Change level
L1 — pure rename, no behavior change, no schema change.

## Acceptance criteria
- `archive/` no longer exists; `.archive/<slug>/{STATE,TODO,DECISIONS}.md`
  and `.archive/index.jsonl` hold the same content.
- `archive_feature.py`'s default path constant updated; a fresh archival
  run lands in `.archive/`, verified manually.
- `skills/worktree/SKILL.md`'s Cleanup section reference updated.
- `specs/feature-archival.md` and `DECISIONS.feature-archival.md` are NOT
  rewritten — they're historical record of what was decided/built at the
  time; only forward-looking references (the script, the skill) change.

## Allowed areas
- `archive/**` -> `.archive/**` (git mv)
- `scripts/governance/archive_feature.py`
- `skills/worktree/SKILL.md`
- `STATE.hidden-archive-dir.md`, `TODO.hidden-archive-dir.md`,
  `DECISIONS.hidden-archive-dir.md`

## Forbidden areas
- `specs/feature-archival.md`, `archive/feature-archival/DECISIONS.md` (once
  moved) — historical record, not rewritten to match after the fact
- Everything else untouched by `feature-archival` remains untouched here

## Blast radius
localized — a directory rename plus two reference updates.

## Execution plan
1. `git mv archive .archive` (or per-file, if `git mv` on a directory
   doesn't cleanly detect renames for already-empty-content files).
2. Update `archive_feature.py`'s path constant.
3. Update `skills/worktree/SKILL.md`.
4. Manually verify a fresh archival run lands in `.archive/`.

## Required gates
- `$architect`: not triggered — pure rename, no contract change (the
  script's CLI shape is unchanged, only its internal default path).
- `$security`: not triggered.
- `$adr`: not required — this is a correction to feature-archival's own
  ADR-recorded decision, not a new durable decision; noted in this
  feature's DECISIONS log instead of a new ledger entry.
- `$doc`: satisfied by updating `skills/worktree/SKILL.md`.

## Public contract impact
None — `archive/index.jsonl`'s path field values will read `.archive/<slug>/`
going forward for new entries; existing archived entries' `path` field
values (already written as `archive/<slug>/`) are historical and not
rewritten (see Forbidden areas).

## Drift / escalation
None anticipated — this is a small, mechanical rename.
