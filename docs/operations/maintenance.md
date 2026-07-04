# Maintenance

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

This repository is a library of Claude Code skills (`SKILL.md` files under `skills/*/`). There
is no build system, no running service, and no hardware component to maintain: maintenance
here means keeping the skill definitions themselves accurate, discoverable, and free of stale
references.

## Skill maintenance

### Maintenance schedule

| Frequency | Action                                                                  | Owner              |
|-----------|--------------------------------------------------------------------------|--------------------|
| Per change | Verify the edited `SKILL.md` still has a valid, specific `description` (Claude Code matches skills by this field; a vague or stale description causes mistriggering or non-triggering) | Skill author |
| Quarterly | Review all `skills/*/SKILL.md` for descriptions that no longer reflect the skill's current behavior | Maintainer |
| Quarterly | Check cross-references between skills (e.g. `preflight` → `coder`, `governance` → `.claude/_constitution.md`) still point to files/skills that exist | Maintainer |
| As needed | Add a new skill: use [`skill-creator`](../../skills/skill-creator/SKILL.md) rather than hand-rolling a `SKILL.md` from scratch | Skill author |
| As needed | Deprecate a skill: remove its directory under `skills/`, then grep the rest of `docs/` and other `SKILL.md` files for references to it and update or remove them | Maintainer |

### Backup

This repository is versioned with git; there is no persistence layer, database, or generated
state to back up beyond the repository's own commit history. Cloning/mirroring the git remote
is the only "backup" mechanism that applies here.

### Update procedure

```sh
# 1. Edit or add a SKILL.md under skills/<name>/
# 2. Sanity-check the skill on a few representative prompts (see skill-creator's eval flow)
# 3. Open a PR; see deployment.md for the readiness checklist
```

## Reference

- Runbook: [runbook.md](runbook.md)
- Deployment: [deployment.md](deployment.md)
- Skill creation/evaluation: [skill-creator/SKILL.md](../../skills/skill-creator/SKILL.md)
