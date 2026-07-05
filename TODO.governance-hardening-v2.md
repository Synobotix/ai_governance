# TODO.governance-hardening-v2

# Current Task

- [ ] T-002: Git-anchor `ledger_verify.py` (HEAD for pre-commit, @{upstream} for
      pre-push); update `.githooks/pre-push` to call `ledger_verify.py` and
      `verify_constitution.py`.

# Backlog

- [ ] T-003: Update `docs/ai-management/controls.md` (Enforcement column,
      downgrade A.9.4) and `risk-and-impact.md` (correct AI-R-002).
- [ ] T-004: Add missing Doc trigger row to `AGENTS.md`.
- [ ] T-005: Append ADR + governance_verdict entries via `ledger_append.py`.
- [ ] T-006: Draft Article 6 Bash-bypass disclosure text for the maintainer
      (not applied — constitution is not agent-editable per Article 7).

# Done

- [x] T-001/T-007: Fixed `check_preflight.py` repo-scoping bug (6 repo-scoped
      checks now skip confirmed-out-of-repo write targets) and the
      STATE/TODO/DECISIONS creation bootstrap deadlock (a Write creating a
      feature's own missing STATE/TODO/DECISIONS file is no longer blocked by
      the same file's own "missing" check). Manually verified against 5
      scenarios (out-of-repo pass, in-repo unchanged block, ambiguous-target
      fail-closed, self-creation pass, missing-file-not-being-written still
      blocks). | commit: 691304d
