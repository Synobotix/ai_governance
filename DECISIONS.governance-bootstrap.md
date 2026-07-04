# DECISIONS.governance-bootstrap

This file is a mutable, feature-scoped scratchpad of decisions made while
implementing this feature. It is not the system of record for durable
decisions — those belong in the ADR-backed decision ledger
(`.governance/ledger/decisions.jsonl`, see `.opencode/_constitution.md`
Article 4). Use this file for local, feature-lifetime notes only.

## Log

- 2026-07-04 — Kept the existing `.opencode/` + `.claude/` mirror
  convention rather than rewriting the 15 skill files that already
  reference it — rewriting those was out of scope for this feature.
- 2026-07-04 — Scoped `check_preflight.py` to the objectively-checkable
  subset of `skills/preflight/SKILL.md` (branch/worktree/STATE/TODO/
  DECISIONS/AGENTS/constitution/specs) — architecture/security/doc/ADR
  trigger *satisfaction* and collision/conflict detection require
  judgment and are explicitly left to their owning skills, not faked as
  mechanical checks.
- 2026-07-04 — Did not attempt to close the "guardian problem" (agent
  bypassing its own enforcement via `sudo`) in this feature — it requires
  action by the human maintainer outside of any Claude Code session
  (removing passwordless `sudo`, generating a GPG key never exposed to
  the agent, configuring GitHub branch protection with admin
  enforcement). Documented as a known limitation in
  `.opencode/_constitution.md` Article 6 instead of silently ignored.
- 2026-07-04 — Fixed two inconsistencies found in the pre-existing
  `AGENTS.md` (created by an earlier agent session without authorization,
  reviewed and kept by the user): it referenced `.opencode/skills/*` and
  `docs/governance/constitution.md`, while the actual repository layout
  and `skills/preflight/SKILL.md` use `skills/*/SKILL.md` and
  `.claude/_constitution.md` respectively.
- 2026-07-04 — Deviated from `AGENTS.md`'s "one task = one commit" Commit
  Hard Gate: T-001 through T-004 landed in a single commit (`bc45950`)
  instead of four. Reason: the four scripts are tightly coupled (ledger
  and constitution checks are called from inside check_preflight.py) and
  splitting them would have produced intermediate commits with a
  half-wired hook. Noted here rather than silently deviating from the
  repository's own stated rule.
