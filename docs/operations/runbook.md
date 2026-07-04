# Runbook

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

This repository has no running service, so there is nothing to monitor at the infrastructure
level (no CPU/memory/disk metrics, no log aggregation, no data migrations). The operational
surface that actually needs a runbook is the skill pipeline itself: gate blocks, mistriggers,
and conflicting skill outputs.

## Escalation contacts

| Role | Contact | When to involve |
|---|---|---|
| Repository maintainer | TBD (to be designated by the organization) | Unexplained `governance` blocks, missing `.claude/_constitution.md`, structural questions |
| Skill author | TBD (per-skill, see git history / CODEOWNERS if defined) | A specific skill misbehaves or mistriggers |

## Incident management

### Classification

| Priority | Criterion                                                                  | Response |
|:--------:|------------------------------------------------------------------------------|:---------:|
| P1       | `governance` silently fails to block a change it should block (invariant/ADR bypass goes through) | Immediate |
| P2       | A skill blocks a legitimate change without a valid, policy-referenced reason, or two skills produce contradictory decisions that `conflict` does not resolve | Same day |
| P3       | A skill mistriggers or fails to trigger on a reasonable prompt (description mismatch) | Best effort |

### Incident procedure

1. Detect and classify (P1/P2/P3).
2. Diagnose: see [troubleshooting.md](troubleshooting.md).
3. Mitigate: for P1, treat the change as unreviewed and revert it (`git revert`) until the
   governance gap is understood; for P2/P3, work around by invoking the intended skill
   explicitly (`/<skill-name>`) while the description/logic issue is fixed.
4. Fix the root cause, usually a `SKILL.md` description or instruction, or a missing
   `.claude/_constitution.md`/policy artifact.
5. Verify: re-run the prompt that triggered the incident.
6. For P1 incidents, record what happened and the fix in a PR description or ADR; there is no
   separate incident log in this repository today.

## Reference

- Troubleshooting: [troubleshooting.md](troubleshooting.md)
- Maintenance: [maintenance.md](maintenance.md)
- Deployment / rollback: [deployment.md](deployment.md)
