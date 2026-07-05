# TODO.bash-audit-log

# Current Task

- [ ] T-002: Implement `audit_verify.py` (chain-only tamper detection).

# Backlog
- [ ] T-003: Draft the `.claude/settings.json` `PostToolUse` addition and
      `.githooks/pre-commit` addition for the maintainer (Article 3
      protected paths — not applied by this session).
- [ ] T-004: Append ADR + governance_verdict to the ledger.

# Done

- [x] T-001: Implemented `audit_log.py`. Manually verified against 4
      scenarios: valid Bash payload (1 entry appended, correctly chained),
      malformed non-JSON stdin (no entry, no crash), empty stdin (no entry,
      no crash), second valid payload (chain continues correctly). Fixed a
      bug found by my own tests mid-implementation: malformed/empty input
      was appending null entries before the `payload is None` guard was
      added. | commit: a91933b
