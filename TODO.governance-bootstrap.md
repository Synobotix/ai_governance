# TODO.governance-bootstrap

# Current Task

- [ ] T-005: Manual end-to-end test of the Definition of Done in
      `specs/governance-mvp.md` §10, and honest reporting of what was and
      was not actually verified (in particular: live Claude Code
      `PreToolUse` activation vs. simulated stdin payload testing).

# Backlog

# Done

- [x] T-001: Implement `scripts/governance/check_preflight.py` + `.claude/settings.json`
      `PreToolUse` wiring. | commit: bc45950
- [x] T-002: Implement `.governance/ledger/` + `ledger_append.py` + `ledger_verify.py`.
      | commit: bc45950
- [x] T-003: Implement `verify_constitution.py` + `.githooks/pre-commit` + `pre-push`,
      set `core.hooksPath`. | commit: bc45950
- [x] T-004: Append the first ledger entry (ADR: policy-as-code over policy-as-prompt)
      via `ledger_append.py`. | commit: bc45950
