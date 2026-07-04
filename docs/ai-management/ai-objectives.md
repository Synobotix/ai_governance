# AI Objectives

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

**Clauses covered**: ISO 42001 §6.2

---

## Requirements

AI objectives must:
- Be consistent with the AI policy
- Be measurable
- Take into account identified risks and impacts
- Be monitored, communicated, and updated

---

## AIMS Objectives

This AI system does not operate on demographic data (it produces/verifies engineering
artifacts), so OBJ-AI-01 is reinterpreted as a quality-fairness objective between the domains
covered (core software vs. CAD/robotics/PCB extensions) rather than as demographic bias.

| ID | Objective | Indicator | Target | Deadline | Owner | Status |
|---|---|---|---|---|---|---|
| OBJ-AI-01 | Reduce the reliability gap between domains covered by the skills (core software vs. CAD/`cad-*` vs. robotics/`gazebo-*` vs. PCB/`kicad-skill`) | % gap in QA success rate (`qa`/`review`) between domains | < X % (to be defined after initial measurements) | To be defined at the first management review | AIMS Manager | Not started |
| OBJ-AI-02 | Ensure full traceability of structural AI decisions | % of structural changes with an associated STATE.<slug>.md and ADR | 100 % | To be defined at the first management review | AI System Owner | Not started |
| OBJ-AI-03 | Maintain compliance with Annex A controls | % of "Applicable" controls satisfied at internal audit, see [controls.md](controls.md) | ≥ 90 % | Annual (see [performance-and-improvement.md §9.2](performance-and-improvement.md)) | AIMS Manager | Not started |
| OBJ-AI-04 | Train teams in responsible AI practices (preflight/review/release gates, AI policy) | % of relevant staff trained | 100 % | To be defined at the first management review | AIMS Manager | Not started |
| OBJ-AI-05 | Guarantee that no structural change bypasses the human gates (`preflight`/`review`/`release`) | % of structural changes passing all 3 gates with no documented bypass | 100 % | Continuous | AIMS Manager | Not started |

---

## Objective achievement plan

For each objective, document:

- **Actions**: what initiatives are launched to reach the objective
- **Resources**: human, technical, budgetary
- **Integration**: how the objective fits into existing processes

| Objective | Actions | Resources | Integration |
|---|---|---|---|
| OBJ-AI-01 | Instrument `qa`/`review` success rates per domain | Tracking of `qa`/`review` runs by skill type | Builds on existing gates, no new process |
| OBJ-AI-02 | Verify the presence of STATE.<slug>.md and an ADR for each structural change during `review` | `review` skill (already in place), `adr` skill | Control already built into the `triage → planner → … → release` flow |
| OBJ-AI-03 | Conduct the annual internal audit based on the statement of applicability | Internal auditor, [controls.md](controls.md) | Feeds the management review, [performance-and-improvement.md §9.3](performance-and-improvement.md) |
| OBJ-AI-04 | Disseminate the AI policy and train new teams before activating the skills on a project | Training material to be produced, [support.md §7.3](support.md) | Integrated into team onboarding |
| OBJ-AI-05 | Make the `governance` skill the checkpoint that logs every gate bypass | `governance` skill (already in place, blocking conditions) | Mechanism already in place, to be instrumented for indicator tracking |

---

## Monitoring

Objectives are reviewed at the management review. See [performance-and-improvement.md](performance-and-improvement.md).
