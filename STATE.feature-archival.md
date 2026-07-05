# STATE.feature-archival

## Mission
Stop the repo root from accumulating `STATE.<slug>.md`/`TODO.<slug>.md`/
`DECISIONS.<slug>.md` files forever — confirmed live at 15 files after 5
features in one session. Add `scripts/governance/archive_feature.py` to
move a completed feature's three files into `archive/<slug>/` and append a
queryable summary line to `archive/index.jsonl`, then actually archive the
5 features already done this session. A database (SQL or NoSQL) was
considered and rejected: consolidating into one shared store breaks this
repo's worktree-isolation model, where parallel features never conflict
today because they touch different files.

## Feature type
structural change (new, additive housekeeping mechanism; no existing
governance script's behavior changes)

## Change level
L1 — local, low-risk. Purely additive tooling plus a documentation update
and a one-time file-organization pass; no contract, schema, or existing
script behavior changes.

## Acceptance criteria
- `archive_feature.py --slug <slug>` moves the three files to
  `archive/<slug>/{STATE,TODO,DECISIONS}.md`, appends one line to
  `archive/index.jsonl`.
- Re-running for an already-archived slug is refused, not silently
  overwritten.
- A slug with only some of the three files present archives the ones that
  exist without crashing.
- A nonexistent slug is refused with a clear message.
- `skills/worktree/SKILL.md`'s Cleanup section names this script.
- The 5 already-completed features from this session are archived; the
  root's `STATE.*.md`/`TODO.*.md`/`DECISIONS.*.md` count for those slugs
  drops to 0.
- An ADR + governance_verdict pair is appended to the ledger.

## Allowed areas
- `scripts/governance/archive_feature.py` (new)
- `skills/worktree/SKILL.md` (Cleanup section only)
- `archive/**` (new directory, created by this feature)
- `STATE.*.md`, `TODO.*.md`, `DECISIONS.*.md` at root — only the 5 slugs
  from already-merged, completed features this session (governance-bootstrap,
  governance-hardening-v2, governance-hardening-v3, bash-audit-log,
  ci-governance-checks); moved, not edited in place
- `specs/feature-archival.md`, `STATE.feature-archival.md`,
  `TODO.feature-archival.md`, `DECISIONS.feature-archival.md`
- `.governance/ledger/decisions.jsonl` (via `ledger_append.py` only)

## Forbidden areas
- `.claude/settings.json`, `.githooks/**`, rest of `.governance/**`
  (Article 3 — not touched by this feature at all)
- `scripts/governance/check_preflight.py`, `ledger_verify.py`,
  `ledger_append.py`, `audit_log.py`, `audit_verify.py` — not modified;
  this feature's script is standalone, no existing script depends on
  archival ever happening
- This feature's own `STATE.feature-archival.md`/`TODO.feature-archival.md`/
  `DECISIONS.feature-archival.md` — archived by a *future* feature once
  this one is done, not archived by itself
- `.claude/rules/*.md` — out of scope, separate planned review

## Blast radius
localized — one new script, one new directory, a documentation-section
edit, and moving (not editing the content of) 15 existing files.

## Execution plan
1. T-001: Implement `archive_feature.py`.
2. T-002: Update `skills/worktree/SKILL.md`.
3. T-003: Archive the 5 completed features.
4. T-004: Append ADR + governance_verdict.

## Required gates
- `$architect`: triggered (new governance-adjacent mechanism). Satisfied:
  purely additive, no existing script's contract or behavior changes,
  explicitly does not introduce a shared-state file that could conflict
  across parallel worktrees (the stated reason a DB was rejected).
- `$security`: not triggered — no protected path touched, no secret or
  trust-boundary surface involved.
- `$adr`: triggered (durable decision: archive+index over a database, and
  why). Satisfied by T-004.
- `$doc`: satisfied by T-002 (the skill that already specified this
  behavior, vaguely, now points at the concrete implementation).

## Public contract impact
None — new script with no existing caller; `archive/` is a new directory
with no prior meaning to any existing check.

## Drift / escalation
If archiving one of the 5 real features reveals STATE/TODO/DECISIONS
content that doesn't parse cleanly for the index's best-effort fields,
that is expected and handled (fields default to null) — not a reason to
stop. If it reveals a file is *missing* for one of the 5 slugs (shouldn't
happen, but unverified until T-003 runs), STOP and investigate why before
archiving the remaining files for that slug.
