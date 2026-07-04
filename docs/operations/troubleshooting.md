# Troubleshooting

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

Diagnostic guide for this skills repository. Structure: symptom → diagnosis → resolution.
There is no build system or running service in this repository, so entries below cover skill
triggering and governance behavior, not build/runtime failures.

## Problem index

| Symptom                                            | Section                              |
|-----------------------------------------------------|---------------------------------------|
| A skill does not trigger when it should             | [→](#skill-does-not-trigger)          |
| The wrong skill triggers                             | [→](#wrong-skill-triggers)            |
| `governance` blocks a change unexpectedly            | [→](#governance-blocks-unexpectedly)  |
| Two skills produce contradictory outputs             | [→](#contradictory-skill-outputs)     |

---

## Skill does not trigger

**Symptoms**: You describe a task that should map to an existing skill, but Claude does not
load it and improvises instead.

**Diagnosis**: Read the skill's `description` frontmatter in `skills/<name>/SKILL.md` and
compare it against the exact wording of your request: triggering is a match against this
field, not a fixed command table.

**Resolution**: Either invoke the skill explicitly (`/<skill-name>`), or improve the
description's trigger phrasing using [`skill-creator`](../../skills/skill-creator/SKILL.md)'s
description-optimization step.

---

## Wrong skill triggers

**Symptoms**: A different skill than the one you intended loads for your request.

**Diagnosis**: Compare the `description` fields of the two skills; overlapping trigger
language is the usual cause.

**Resolution**: Invoke the intended skill explicitly with `/<skill-name>` as a workaround, then
narrow the overlapping descriptions so they no longer compete (see `skill-creator`).

---

## `governance` blocks unexpectedly

**Symptoms**: The `governance` skill reports a BLOCK for a change that looks legitimate.

**Diagnosis**: `governance`'s canonical source is `.claude/_constitution.md`. This file does
not exist in this repository today; per `governance`'s own instructions, its absence should
itself trigger a BLOCK asking for it to be created from `.opencode/_constitution.md` (which
also does not exist here). If you see a BLOCK unrelated to a real invariant, check whether the
constitution file is actually present before treating the block as a false positive.

**Resolution**: Create/restore `.claude/_constitution.md` if missing, or address the specific
invariant/ADR/contract issue `governance` reports. See [runbook.md](runbook.md) if the block
still looks wrong after checking this.

---

## Contradictory skill outputs

**Symptoms**: Two skills in the same flow (e.g. `security` and `architect`) reach opposite
conclusions and execution stalls.

**Diagnosis / Resolution**: This is exactly what the `conflict` skill is for: invoke it to
produce a deterministic resolution rather than picking a side manually.

---

## Reference

- Runbook: [runbook.md](runbook.md)
- User manual: [user-manual.md](user-manual.md)
- Skill creation/evaluation: [skill-creator/SKILL.md](../../skills/skill-creator/SKILL.md)
