# NLSpec: Bash Command Audit Log

## 1. Overview and Goals

Job story: `.opencode/_constitution.md` Article 6 discloses that the
`PreToolUse` hook cannot cover writes routed through the `Bash` tool, and
that this is a deliberate non-fix (a command-string heuristic would be
beatable and trade honest disclosure for false confidence — see
`specs/governance-hardening-v2.md`). This does not mean nothing more can be
done: **prevention** and **forensic visibility** are different properties.
This spec adds the second, without pretending to deliver the first.

Goal: every `Bash` tool call made during a Claude Code session in this
repository is appended to a tamper-evident (chain-hashed, same pattern as
the decision ledger) audit log, via a `PostToolUse` hook. This does not
block anything and does not require the agent's cooperation to fire — it
runs whether or not the command being logged was itself legitimate.

Non-goals:
- This does not prevent a Bash-routed governance bypass. An agent (or a
  human) with `Bash` access could, in principle, disable this hook (edit
  `.claude/settings.json`) or delete the audit log itself before or after
  running a harmful command. What changes: doing so now requires an
  additional, separate action, and everything logged *before* that action
  remains as evidence. This is explicitly a detection improvement, not a
  prevention mechanism — do not oversell it as more.
- This log is **not** git-anchored the way `.governance/ledger/decisions.jsonl`
  is (governance-hardening-v2). Anchoring would require wiring
  `.githooks/pre-commit`/`pre-push` the same way, which is in scope here
  only for the internal-chain check (`audit_verify.py`), not a git-history
  anchor — see §9 for why this scope line was drawn here.
- Command *content* may include paths, flags, or literal secrets a user
  typed inline. This log is git-tracked by default in this spec (for real
  tamper-evidence — an untracked file has none). The maintainer should be
  aware of this before ever making this repository public, and may choose
  to `.gitignore` the audit log file instead, accepting the loss of git-level
  tamper-evidence as a deliberate trade-off. This spec does not decide that
  trade-off; it is disclosed here for the maintainer to decide (see
  `DECISIONS.bash-audit-log.md`).

## 2. Domain Model

- **Audit entry**: one JSON object, one line, appended to
  `.governance/audit/bash-commands.jsonl`. Fields: `timestamp` (ISO8601 UTC),
  `command` (the exact string passed to the `Bash` tool), `description`
  (the tool call's own `description` field, if present), `cwd` (if the hook
  payload provides it), `prev_hash`, `entry_hash`. Same hash-chain
  construction as `scripts/governance/ledger_append.py`
  (`sha256(str(prev_hash) + canonical_json(entry_without_hash))`), but a
  **separate** file and chain — this is command history, not a governance
  decision, and mixing the two would violate the ledger's own
  `type`-constrained schema (Article 4).

## 3. Interfaces and Contracts

### `scripts/governance/audit_log.py`

No CLI arguments. Reads the `PostToolUse` hook's JSON payload from stdin. If
`tool_name` is not `"Bash"`, or `tool_input.command` is absent, exits `0`
silently (not every tool call is Bash; not logging non-Bash calls here is
intentional — `Write`/`Edit`/`MultiEdit` are already covered by the
`PreToolUse` hook and the decision ledger where relevant). Otherwise appends
one entry and exits `0`. **Never exits non-zero and never raises** — a
failure to log must never break the calling session; on any internal error
it prints a one-line warning to stderr and still exits `0`.

### `scripts/governance/audit_verify.py`

No arguments. Recomputes the hash chain over
`.governance/audit/bash-commands.jsonl`, chain-only (no git anchor — see
Non-goals). Exit `0` if intact or the file doesn't exist yet, exit `1` with
the first broken entry's index otherwise. Mirrors
`scripts/governance/ledger_verify.py`'s `verify()` function structurally,
against a distinct file and without the `--mode` git-anchor flag.

### `.claude/settings.json` (maintainer-applied — Article 3 protected path)

Add a `PostToolUse` entry alongside the existing `PreToolUse` one:

```json
"PostToolUse": [
  {
    "matcher": "Bash",
    "hooks": [
      { "type": "command", "command": "python3 scripts/governance/audit_log.py" }
    ]
  }
]
```

### `.githooks/pre-commit` (maintainer-applied — Article 3 protected path)

Add `python3 "$repo_root/scripts/governance/audit_verify.py"` alongside the
existing three calls, so a commit that includes a tampered audit log is
caught the same way a tampered decision ledger already is.

## 4. Validation

- Simulate a `PostToolUse` payload for a `Bash` call (`{"tool_name": "Bash",
  "tool_input": {"command": "..."}}`) piped to `audit_log.py`: an entry is
  appended, `audit_verify.py` reports the chain intact.
- Simulate a non-Bash payload (e.g. `tool_name: "Read"`): no entry appended.
- Simulate malformed/empty stdin: script exits `0`, no entry appended, no
  traceback.
- Tamper with an existing entry (flip one character) and confirm
  `audit_verify.py` reports `BLOCKED` at the correct index.

## 5. Definition of Done

- [ ] T-001: `audit_log.py` implemented, manually verified against the four
      scenarios in §4.
- [ ] T-002: `audit_verify.py` implemented, manually verified (tamper
      detection).
- [ ] T-003: `.claude/settings.json` `PostToolUse` addition and
      `.githooks/pre-commit` addition drafted for the maintainer (not
      applied — Article 3).
- [ ] T-004: ADR + governance_verdict appended to the ledger, explicitly
      naming this as a detection-only, non-preventive measure and flagging
      the sensitive-content trade-off for the maintainer's decision.
