# TODO.governance-bootstrap

# Current Task

- [ ] T-006: Decide with the maintainer whether to merge
      `feature/governance-bootstrap` into `main`, and whether to act on
      the three human-only steps in `.opencode/_constitution.md` Article 6
      (passwordless sudo, GPG signing, branch protection).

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
- [x] T-005: Manual end-to-end test of the Definition of Done — every check
      exercised directly (protected-path block/pass, placeholder false-positive
      fix, constitution drift, template tamper, ledger tamper, pre-commit hook
      firing for real). NOT verified: live Claude Code `PreToolUse` activation
      in this actual session (payload was simulated via stdin, not triggered by
      a real tool call) — see report to maintainer. | commit: f435773
