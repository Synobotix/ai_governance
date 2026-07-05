# TODO.feature-archival

# Current Task

- [ ] T-002: Update `skills/worktree/SKILL.md`'s Cleanup section.

# Backlog
- [ ] T-003: Archive the 5 already-completed features from this session.
- [ ] T-004: Append ADR + governance_verdict to the ledger.

# Done

- [x] T-001: Implemented `archive_feature.py`. Manually verified: normal
      archival with correct field extraction (mission/feature_type/change_level),
      re-archiving after files already moved (refused, no target left),
      re-archiving with root files present but archive dir already existing
      (refused for the correct reason), nonexistent slug (refused), partial
      set (only STATE present, archived without crash). Test fixtures
      cleaned up, git status confirmed clean. | commit: 8ae53ce
