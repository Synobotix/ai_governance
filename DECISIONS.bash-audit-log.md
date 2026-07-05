# DECISIONS.bash-audit-log

This file is a mutable, feature-scoped scratchpad of decisions made while
implementing this feature. It is not the system of record for durable
decisions — those belong in the ADR-backed decision ledger
(`.governance/ledger/decisions.jsonl`, see `.opencode/_constitution.md`
Article 4). Use this file for local, feature-lifetime notes only.

## Log

- 2026-07-05 — Origin: after governance-hardening-v2/v3, the user asked what
  could still be done about the disclosed Bash-tool bypass, given a
  command-string heuristic was already rejected (beatable, false
  confidence). This feature answers "make it visible instead of silent,"
  a materially different, honestly-scoped goal — not a reversal of the
  earlier decision not to attempt prevention.

- 2026-07-05 — Did not verify the exact `PostToolUse` hook payload schema
  against live Claude Code documentation before implementing (no such
  reference was available in this session). Mitigated per STATE's design
  note: `audit_log.py` stores the entire raw parsed payload alongside
  best-effort extracted fields, so the feature has forensic value even if
  the guessed field names (`tool_input.command`, `cwd`) turn out wrong.
  Tool-type filtering (Bash vs. everything else) is delegated to the hook's
  own `matcher: "Bash"` config rather than in-script logic, removing one
  more assumption that could be wrong.

- 2026-07-05 — The audit log is a **separate file and hash chain** from
  `.governance/ledger/decisions.jsonl`, not merged into it. The ledger's
  schema is `type`-constrained to `adr`/`conflict_verdict`/`governance_verdict`
  (Article 4) — command history is a different kind of record entirely, and
  mixing them would blur the ledger's purpose (durable decisions) with a
  much higher-volume, lower-curation stream (every Bash call).

- 2026-07-05 — Chose **not** to git-anchor `audit_verify.py` against git
  history the way `ledger_verify.py` is (governance-hardening-v2). Reasons:
  (1) this log accumulates much faster than the decision ledger — anchoring
  every commit against a growing high-volume file adds real overhead for a
  detection-only mechanism, not a durable-decision one; (2) the maintainer
  has not yet decided whether to even commit this file at all (see next
  entry) — anchoring a file that might end up gitignored makes no sense.
  `audit_verify.py`'s chain-only check still catches naive
  truncation/tampering; sophisticated tampering already inherits the
  disclosed Article 6 limitation, same as the rest of this repo's mechanical
  layer.

## Trade-off flagged for the maintainer's decision (not decided by this feature)

**Should `.governance/audit/bash-commands.jsonl` be git-tracked or
gitignored?**

- **Git-tracked (this spec's default)**: real tamper-evidence (a deleted or
  truncated file is detectable/recoverable via git history), consistent with
  how the decision ledger works. Cost: commands may contain paths, flags, or
  literal secrets typed inline during a session; this becomes part of
  permanent git history the moment it's committed, which matters a lot if
  this repository is ever made public or shared outside its current
  environment.
- **Gitignored**: avoids the sensitive-content/history-bloat concern
  entirely. Cost: the log has almost no tamper-evidence left — an untracked
  file can be silently deleted or edited with no external trace at all
  (the internal hash chain only catches an incomplete/careless edit, not a
  deliberate wholesale replacement).

This feature ships with the file git-trackable (nothing in `.gitignore`
excludes it) but does **not** stage or commit it as part of this feature's
own commits — the maintainer's first real audit-log commit is their explicit
choice, made with the trade-off above in view, not a default this feature
imposes silently.

## Maintainer Handoff (T-003)

**1. `.claude/settings.json`** — add a `PostToolUse` block alongside the
existing `PreToolUse` one:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit|MultiEdit",
        "hooks": [
          { "type": "command", "command": "python3 scripts/governance/check_preflight.py --mode claude-pretool" }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "python3 scripts/governance/audit_log.py" }
        ]
      }
    ]
  }
}
```

**2. `.githooks/pre-commit`** — add one line so a commit that includes a
tampered audit log is caught the same way a tampered decision ledger already
is:

```diff
 python3 "$repo_root/scripts/governance/check_preflight.py" --mode pre-commit
 python3 "$repo_root/scripts/governance/ledger_verify.py" --mode pre-commit
+python3 "$repo_root/scripts/governance/audit_verify.py"
 python3 "$repo_root/scripts/governance/verify_constitution.py"
```

Decide the git-tracking trade-off above before your first commit that
touches `.governance/audit/bash-commands.jsonl`.
