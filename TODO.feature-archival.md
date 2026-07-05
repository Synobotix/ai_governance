# TODO.feature-archival

# Current Task

- [ ] T-005: Decide with the maintainer whether/how to merge
      `feature/feature-archival` into `main`.

# Backlog

# Done

- [x] T-001: Implemented `archive_feature.py`. Manually verified: normal
      archival with correct field extraction (mission/feature_type/change_level),
      re-archiving after files already moved (refused, no target left),
      re-archiving with root files present but archive dir already existing
      (refused for the correct reason), nonexistent slug (refused), partial
      set (only STATE present, archived without crash). Test fixtures
      cleaned up, git status confirmed clean. | commit: 8ae53ce

- [x] T-002: Updated `skills/worktree/SKILL.md`'s Cleanup section to name
      `archive_feature.py` concretely and to say "every merged feature,"
      not "if required" (the vague wording that let 15 files accumulate
      unarchived). | commit: 01b6ca5

- [x] T-003: Archived the 5 already-completed features (governance-bootstrap,
      governance-hardening-v2, governance-hardening-v3, bash-audit-log,
      ci-governance-checks) into `archive/<slug>/`, with 5 summary lines in
      `archive/index.jsonl`. Root confirmed to have zero `STATE.*.md`/
      `TODO.*.md`/`DECISIONS.*.md` files left besides this feature's own
      (15 -> 3, i.e. 0 for completed features). | commit: 6b1916f

- [x] T-004: Appended ADR (`2026-07-05T21:52:40Z-adr-0011`) and
      governance_verdict (`2026-07-05T21:52:47Z-governance_verdict-0012`);
      `ledger_verify.py` confirms 12 entries, chain intact. | commit: 1987655
