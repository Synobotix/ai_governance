# TODO.governance-bootstrap

# Current Task

- [ ] T-001: Implement `scripts/governance/check_preflight.py` covering every
      check listed in `specs/governance-mvp.md` §5, plus `.claude/settings.json`
      wiring it into `PreToolUse` for `Write|Edit|MultiEdit`.

# Backlog

- [ ] T-002: Implement `.governance/ledger/` + `ledger_append.py` + `ledger_verify.py`.
- [ ] T-003: Implement `verify_constitution.py` + `.githooks/pre-commit` + `pre-push`,
      set `core.hooksPath`.
- [ ] T-004: Append the first ledger entry (ADR: policy-as-code over policy-as-prompt)
      via `ledger_append.py`, dogfooding the mechanism it documents.
- [ ] T-005: Manual end-to-end test of the Definition of Done in
      `specs/governance-mvp.md` §10.

# Done
