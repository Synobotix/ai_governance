# TODO.bash-audit-log

# Current Task

- [ ] T-003: Draft the `.claude/settings.json` `PostToolUse` addition and
      `.githooks/pre-commit` addition for the maintainer (Article 3
      protected paths — not applied by this session).

# Backlog

- [ ] T-004: Append ADR + governance_verdict to the ledger.

# Done

- [x] T-001: Implemented `audit_log.py`. Manually verified against 4
      scenarios: valid Bash payload (1 entry appended, correctly chained),
      malformed non-JSON stdin (no entry, no crash), empty stdin (no entry,
      no crash), second valid payload (chain continues correctly). Fixed a
      bug found by my own tests mid-implementation: malformed/empty input
      was appending null entries before the `payload is None` guard was
      added. | commit: a91933b

- [x] T-002: Implemented `audit_verify.py`. Manually verified: no file
      (PASS), intact 3-entry chain (PASS), single-character tamper to the
      middle entry (BLOCKED at the correct index). | commit: b46f64c
