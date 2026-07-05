# STATE.bash-audit-log

## Mission
Add a tamper-evident audit log of every `Bash` tool call made during a
Claude Code session in this repository, via a `PostToolUse` hook. This does
not prevent the already-disclosed Bash-routed governance bypass
(`.opencode/_constitution.md` Article 6) — it changes a silent bypass into
one that leaves a forensic trail, which is a materially different property
worth having even though it isn't prevention.

Design note settled before implementation (per this STATE's own
Drift/escalation clause, which required verifying the real hook payload
shape rather than guessing): this repo's existing `PreToolUse` handling in
`check_preflight.py` only reads `tool_input.file_path` and never checks a
`tool_name` field, so there's no confirmed precedent for exactly what a
`PostToolUse` payload contains for a `Bash` call. Rather than guess field
names and silently drop entries if wrong, `audit_log.py` stores the
**entire raw parsed payload** alongside best-effort extracted convenience
fields (`command`, `description`, `cwd`) — if the guessed field names are
wrong, forensic value is still preserved in the raw capture. Tool-type
filtering is left to the hook's own `matcher: "Bash"` in `.claude/settings.json`
(drafted for the maintainer), not to logic inside the script.

## Feature type
structural change (new, additive governance mechanism; no existing script
or check is modified)

## Change level
L2 — new contract surfaces (two new scripts, a new hook wiring, a new
git-tracked file) but no existing behavior changes and no deployed runtime
affected.

## Acceptance criteria
- `audit_log.py` appends a hash-chained entry for a simulated Bash
  `PostToolUse` payload, capturing both best-effort fields and the raw
  payload; never raises or exits non-zero regardless of input, including
  malformed/empty stdin.
- `audit_verify.py` detects a single-character tamper to any existing entry
  and reports the correct index; reports PASS on an intact or absent log.
- `.claude/settings.json` and `.githooks/pre-commit` diffs are drafted for
  the maintainer (not applied — Article 3 protected paths).
- An ADR + governance_verdict pair is appended to the ledger, explicitly
  scoping this as detection-only and flagging the sensitive-command-content
  trade-off for the maintainer's decision.

## Allowed areas
- `scripts/governance/audit_log.py` (new)
- `scripts/governance/audit_verify.py` (new)
- `specs/bash-audit-log.md`, `STATE.bash-audit-log.md`,
  `TODO.bash-audit-log.md`, `DECISIONS.bash-audit-log.md`
- `.governance/audit/bash-commands.jsonl` (via `audit_log.py` only, never
  direct edit — same sanctioned-Bash-write pattern already established for
  `ledger_append.py`)

## Forbidden areas
- `.claude/settings.json`, `.githooks/**` (Article 3 — drafted for the
  maintainer, not applied by this session)
- `.governance/ledger/decisions.jsonl` — this feature does not touch the
  decision ledger's schema or content; the audit log is a deliberately
  separate file and chain (see spec §2)
- Any change that would make `check_preflight.py` or `ledger_verify.py`
  depend on the audit log's presence — this must remain a purely additive,
  optional mechanism that fails safe (silently absent) if not wired
- `.claude/rules/*.md` — out of scope, separate planned review

## Blast radius
localized — two new files, no existing file modified except the two
maintainer-only hook wirings (drafted, not applied).

## Execution plan
1. T-001: Implement `audit_log.py`.
2. T-002: Implement `audit_verify.py`.
3. T-003: Draft the two maintainer-only diffs in DECISIONS.
4. T-004: Append ADR + governance_verdict.

## Required gates
- `$architect`: triggered (new governance mechanism). Satisfied: purely
  additive, no existing contract changed, explicitly designed to fail safe
  if never wired (both scripts are no-ops until the maintainer adds the
  hook/git-hook lines).
- `$security`: triggered (touches `.claude/settings.json`/`.githooks/*`
  wiring, even though only drafted). Satisfied: this feature only *adds*
  visibility, narrows nothing, and the sensitive-content trade-off is
  disclosed rather than silently decided.
- `$adr`: triggered (durable decision to log Bash commands, and the
  git-tracked-by-default choice for the audit file). Satisfied by T-004.
- `$doc`: not required — no user/operator-visible behavior changes outside
  this repository's own governance mechanism, which this spec itself
  documents.

## Public contract impact
None — both scripts are new, standalone CLIs with no existing caller.

## Drift / escalation
If the maintainer, once shown the sensitive-content trade-off, wants a
redacting/filtering layer before committing entries, that is new scope
requiring a return to planning, not a silent addition here. If the real
`PostToolUse` payload turns out to carry no usable signal at all (not even
capturable as raw JSON — e.g. hooks receive nothing on stdin for this event
type), STOP: this feature's premise would be invalidated, not just its
field-name guesses.
