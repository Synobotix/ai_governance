# Deployment

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

There is no infrastructure deployment in this repository; a skill becomes available the
moment its `SKILL.md` is merged into `skills/` and the directory is loaded by Claude Code
(project-level or user-level skills path). This document covers how a new or changed skill
goes from draft to available, not a server/binary release.

## `install.sh`

`install.sh` exists at the repository root but is currently an empty file (0 bytes): it is a
stub, not a working installer. Until it is implemented, making a skill available means
pointing Claude Code's skills path at (or copying) this repository's `skills/` directory
manually. Treat this as a known gap rather than an undocumented feature.

## Readiness checklist

Before merging a new or modified skill:

- [ ] `SKILL.md` frontmatter has a valid `name` and a specific, trigger-accurate `description`
- [ ] The skill has been exercised on a few representative prompts (see
      [`skill-creator`](../../skills/skill-creator/SKILL.md)'s eval flow) and triggers/behaves
      as intended
- [ ] Any cross-references to other skills or docs (e.g. `governance` → `.claude/_constitution.md`)
      point to files that actually exist, or the gap is explicitly noted
- [ ] Required gates for this change have run: see `preflight`/`review`/`release` if the
      change follows the full pipeline

## Making the change available

```sh
# 1. Merge the PR containing the new/updated skills/<name>/SKILL.md
# 2. No build/package step; the skill is available as soon as Claude Code reads skills/
```

## Rollback

```sh
# Revert the merge commit that introduced/changed the skill
git revert <commit>
# Or remove the skill's directory entirely if it should not exist at all
```

## Reference

- Runbook: [runbook.md](runbook.md)
- Maintenance: [maintenance.md](maintenance.md)
