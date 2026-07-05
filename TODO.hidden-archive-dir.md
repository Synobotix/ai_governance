# TODO.hidden-archive-dir

# Current Task

- [ ] T-002: Decide with the maintainer whether/how to merge
      `fix/hidden-archive-dir` into `main`.

# Backlog

# Done

- [x] T-001: Renamed `archive/` to `.archive/` (`git mv`, 100% renames
      preserved). Updated `archive_feature.py` (new `ARCHIVE_DIR_NAME`
      constant) and `skills/worktree/SKILL.md`. Manually verified: a fresh
      archival run lands correctly in `.archive/<slug>/` with the right
      `path` field in the index; fixture cleaned up afterward. | commit: a30bc26
