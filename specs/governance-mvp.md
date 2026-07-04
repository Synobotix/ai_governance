# NLSpec: Governance MVP — Mechanical Preflight, Decision Ledger, Compliance Hash

## Table of Contents

1. Overview and Goals
2. Domain Model and Glossary
3. Interfaces and Contracts
4. Data Flow / Execution Model
5. Validation / Linting Rules
6. Failure Modes and Error Taxonomy
7. Observability
8. Security & Trust Boundaries
9. Extensibility Rules
10. Definition of Done

## 1. Overview and Goals

Job story: when a Claude Code agent session is about to write or edit a
file in this repository, the repository itself — not the agent's own
judgment — should be able to refuse the operation if a set of objectively
checkable governance preconditions are not met, and should durably record
governance-relevant decisions in a form that cannot be silently altered
after the fact.

Goals:
- Replace prose-only enforcement (`skills/preflight/SKILL.md` read and
  self-applied by an LLM) with a script that runs mechanically and blocks
  via a Claude Code `PreToolUse` hook.
- Give ADRs, `$conflict` verdicts, and `$governance` verdicts a single,
  append-only system of record.
- Detect drift between the declared constitution source
  (`.opencode/_constitution.md`) and its mirror (`.claude/_constitution.md`).

Non-goals (explicitly out of scope for this spec):
- Judgment-based checks (collision risk, architecture/security trigger
  *satisfaction*, conflict resolution) remain the responsibility of their
  respective skills. This spec does not attempt to automate judgment.
- Closing the "guardian problem" (agent able to bypass its own
  enforcement via `sudo` or by editing `.claude/settings.json`) is out of
  scope — see `.opencode/_constitution.md` Article 6. This spec only
  implements the mechanical floor that exists today.
- No CI is being configured in this pass; only local git hooks.

## 2. Domain Model and Glossary

- **Protected path**: a path listed in `AGENTS.override.md`'s Forbidden
  Areas that no agent session may write to (`.claude/settings.json`,
  `.githooks/**`, `.governance/**`, `.git/**`, `.env*`).
- **Ledger entry**: one JSON object, one line, appended to
  `.governance/ledger/decisions.jsonl`, never edited after being written.
- **Mirror drift**: `.opencode/_constitution.md` and
  `.claude/_constitution.md` no longer being byte-identical.
- **Slug**: the feature identifier used in `STATE.<slug>.md`,
  `TODO.<slug>.md`, `DECISIONS.<slug>.md`, and `feature/<slug>` /
  `fix/<slug>` / `refactor/<slug>` branch names.

## 3. Interfaces and Contracts

### `scripts/governance/check_preflight.py`

```text
check_preflight.py --mode {pre-commit,pre-push,ci,claude-pretool,claude-posttool} [--json]
```

- Exit code `0`: all mechanically-checkable preconditions pass.
- Exit code `1`: at least one precondition fails; stderr lists each
  failing check with the exact fix (matching
  `skills/preflight/SKILL.md`'s "Blocking Rules" table).
- `--json`: machine-readable report on stdout instead of the human text
  on stderr; exit code semantics unchanged.
- `claude-pretool` mode additionally reads the hook's JSON payload from
  stdin (per Claude Code's `PreToolUse` hook contract) to restrict
  protected-path checks to the specific `tool_input.file_path` being
  written, rather than scanning the whole tree.

### `.claude/settings.json` hook wiring

`hooks.PreToolUse` entry matching `Write|Edit|MultiEdit`, invoking
`check_preflight.py --mode claude-pretool`. A non-zero exit blocks the
tool call; stderr is surfaced to the agent as the block reason.

### `scripts/governance/ledger_append.py`

```text
ledger_append.py --type {adr,conflict_verdict,governance_verdict} --slug <slug> --status <status> --decision "<text>" [--supersedes <id>]
```

Appends one line to `.governance/ledger/decisions.jsonl`:

```json
{"id": "<iso8601>-<type>-<seq>", "type": "<type>", "slug": "<slug>", "status": "<status>", "decision": "<text>", "supersedes": [], "prev_hash": "<sha256 or null for first entry>", "entry_hash": "<sha256 of this entry minus entry_hash>"}
```

### `scripts/governance/ledger_verify.py`

No arguments. Recomputes the hash chain over
`.governance/ledger/decisions.jsonl` and exits non-zero if any
`prev_hash`/`entry_hash` does not match, or if line count decreased
since the last known-good state recorded in
`.governance/ledger/.verify-cache` (best-effort; not a substitute for
Article 3's protected-path rule, which is the real backstop against
direct edits).

### `scripts/governance/verify_constitution.py`

No arguments. Exit `0` if `.opencode/_constitution.md` and
`.claude/_constitution.md` are byte-identical; exit `1` with a diff
summary otherwise.

## 4. Data Flow / Execution Model

```text
Claude Code Write/Edit/MultiEdit tool call
  -> PreToolUse hook fires
  -> check_preflight.py --mode claude-pretool (reads hook JSON from stdin)
       -> protected-path check (Article 3 paths)
       -> branch/worktree safety check
       -> STATE/TODO/DECISIONS presence + shape check
       -> AGENTS.md / AGENTS.override.md placeholder check
       -> constitution presence + verify_constitution.py
       -> specs/ non-empty check
  -> exit 0: tool call proceeds
  -> exit != 0: tool call blocked, stderr shown to agent

git commit
  -> .githooks/pre-commit -> check_preflight.py --mode pre-commit
                           -> ledger_verify.py

git push
  -> .githooks/pre-push -> check_preflight.py --mode pre-push
```

Ledger entries are appended by skills (`$adr`, `$conflict`,
`$governance`) invoking `ledger_append.py` directly as part of producing
their verdict — not automatically inferred from file writes.

## 5. Validation / Linting Rules

`check_preflight.py` MUST implement, at minimum, the mechanically
checkable subset of `skills/preflight/SKILL.md`'s "Blocking Rules (Hard)"
table:

- Branch is not `main`/`master`/`develop`/`trunk`.
- Currently inside a dedicated worktree (`.git` is a file, not a
  directory — the on-disk signal that distinguishes a linked worktree
  from the primary checkout).
- Branch name matches `feature/<slug>` / `fix/<slug>` / `refactor/<slug>`.
- `STATE.<slug>.md` exists and its slug matches the branch slug.
- `AGENTS.md` and `AGENTS.override.md` exist and contain no unresolved
  placeholder markers (`<!-- FILL -->` and equivalents).
- `.opencode/_constitution.md` and `.claude/_constitution.md` both exist
  and are identical (delegates to `verify_constitution.py`).
- `specs/` exists and contains at least one file.
- `TODO.<slug>.md` exists with exactly one item under `# Current Task`.
- `DECISIONS.<slug>.md` exists.
- None of the four immutable `.opencode/_*.md` templates are missing.

Explicitly NOT implemented mechanically (left to the owning skill):
architecture/security/doc/ADR trigger satisfaction, parallel collision
detection, inter-skill conflict resolution, STATE semantic freshness
beyond slug/branch matching.

## 6. Failure Modes and Error Taxonomy

| Failure | Detection | Response |
| --- | --- | --- |
| Agent attempts to write a protected path | `claude-pretool` check | Block (exit 2 from hook), stderr names the path and Article 3 |
| Ledger line edited/removed | `ledger_verify.py` hash chain mismatch | `pre-commit` blocks the commit |
| Constitution mirror diverges | `verify_constitution.py` | `claude-pretool` and `pre-commit` both block until mirror is restored |
| STATE/TODO/DECISIONS missing or malformed | `check_preflight.py` | Block, fix message matches `skills/preflight/SKILL.md`'s routing table |
| Hook itself misconfigured or missing from `.claude/settings.json` | not detectable from inside the hook (it never runs) | `.githooks/pre-commit` is the backstop; see Security & Trust Boundaries |

## 7. Observability

`check_preflight.py --json` output is the single structured report format;
no separate logging subsystem is introduced. Ledger entries themselves
are the audit trail for durable decisions — no additional telemetry is
in scope for this MVP.

## 8. Security & Trust Boundaries

This is the load-bearing section: see `.opencode/_constitution.md`
Article 6. In the current environment (no sandbox, passwordless `sudo`,
same Unix account for agent and maintainer), the `PreToolUse` hook and
`.githooks/pre-commit` are both, in principle, bypassable by an agent
that chooses to ignore this specification. They are implemented anyway
because:

1. They catch accidental drift (the overwhelmingly common case) with
   certainty.
2. They are the honest mechanical floor available today, clearly
   documented as such rather than oversold.
3. They are the prerequisite for a real backstop (OS permissions on a
   separate account, signed commits, branch protection with admin
   enforcement) that the maintainer can add later without redesigning
   this spec.

## 9. Extensibility Rules

- New ledger entry `type` values may be added without a schema version
  bump as long as the base shape (`id`, `type`, `slug`, `status`,
  `decision`, `supersedes`, `prev_hash`, `entry_hash`) is unchanged.
- New `check_preflight.py` checks may be added; removing or weakening an
  existing check is an Architecture Trigger per `AGENTS.override.md`.
- A future CI backstop may call the same scripts with `--mode ci`;
  no script changes are anticipated to support that.

## 10. Definition of Done

- [ ] `check_preflight.py` exists, implements every check in section 5,
      and exits non-zero with a specific message for each failing case.
- [ ] `.claude/settings.json` wires `check_preflight.py --mode
      claude-pretool` into `PreToolUse` for `Write|Edit|MultiEdit`.
- [ ] `.githooks/pre-commit` and `.githooks/pre-push` exist and call
      `check_preflight.py` with the matching `--mode`; `core.hooksPath`
      is set to `.githooks` in this repository's local git config.
- [ ] `.governance/ledger/decisions.jsonl` exists (may be empty) with
      `ledger_append.py` and `ledger_verify.py` operating on it as
      specified.
- [ ] `verify_constitution.py` correctly detects both the identical case
      (exit 0) and an injected mismatch (exit 1), demonstrated by a
      manual test during implementation.
- [ ] A manual end-to-end test: attempting to `Write` to
      `.claude/settings.json` from within a Claude Code session is
      blocked with a message citing Article 3, in this same worktree.
