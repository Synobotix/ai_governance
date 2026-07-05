# TODO.bash-audit-log

# Current Task

- [ ] T-005: Decide with the maintainer whether/when to apply the T-003
      handoff (`.claude/settings.json` `PostToolUse` + `.githooks/pre-commit`
      addition, drafted in DECISIONS.bash-audit-log.md), resolve the
      sensitive-content/git-tracking trade-off for
      `.governance/audit/bash-commands.jsonl`, and decide whether/how to
      merge `feature/bash-audit-log` into `main`.

# Backlog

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

- [x] T-003: `.claude/settings.json` `PostToolUse` addition and
      `.githooks/pre-commit` addition drafted (not applied — Article 3) in
      DECISIONS.bash-audit-log.md's "Maintainer Handoff" section, written
      during initial scaffolding. | commit: 1e7cc9d

- [x] T-004: Appended ADR (`2026-07-05T20:35:20Z-adr-0007`) and
      governance_verdict (`2026-07-05T20:35:28Z-governance_verdict-0008`);
      `ledger_verify.py --mode pre-commit` confirms 8 entries, chain intact.
      | commit: ad4b1d8
