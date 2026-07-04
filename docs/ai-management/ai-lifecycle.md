# AI System Lifecycle

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

**Clauses covered**: ISO 42001 §8.1 · §8.2 · §8.3 · §8.4 · §8.5 · Annex E

---

## Lifecycle overview

The lifecycle of an AI system covers every phase of its existence, from design to
retirement. ISO 42001 requires that appropriate controls be applied at each phase.

```
Design → Development → Verification → Deployment → Operation → Retirement
```

For this repository's Claude Code skills framework, these phases map respectively to: Design
= `triage` + `planner`; Development = `coder` (under `preflight`); Verification = `qa`;
Deployment/Operation = `review` + `release` + `doc`, then day-to-day use of the skills by
teams; Retirement = deprecation of a skill (removal of the directory under `skills/`, update
of references that mention it). For the robotics domain extensions, Verification
specifically includes `verify-simulation` (the Gazebo session itself is trustworthy) before
`test-robot-behavior` (the controller's behavior is tested).

---

## 8.1 Operational planning and control

| Process | Description | Owner | Reference |
|---|---|---|---|
| AI requirements review | Verify that a skill's requirements incorporate responsible-AI criteria (human gates, traceability) | AI System Owner | [sw-requirements.md](../requirements/sw-requirements.md) |
| Design review | Validate a skill's design choices (e.g. `governance` blocking conditions) against AI risks | AI Development Team | [sw-architecture.md](../architecture/sw-architecture.md) |
| Skill validation | Assess a skill's robustness and behavior before integration (no proprietary trained "model": the skills orchestrate the Claude API, not a self-hosted model) | AI Development Team | [verification-plan.md](../verification/verification-plan.md) |
| Production monitoring | Monitor gate bypasses, incidents, skill failures | AIMS Manager | [runbook.md](../operations/runbook.md) |

---

## 8.2 AI risk assessment (operational)

Reference: [risk-and-impact.md](risk-and-impact.md)

The risk assessment is performed:
- Before developing a new AI system
- When the system or its data change significantly
- On a defined periodicity (see [performance-and-improvement.md](performance-and-improvement.md))

---

## 8.3 AI impact assessment (operational)

Reference: [risk-and-impact.md](risk-and-impact.md)

The impact assessment is performed:
- Before initial deployment
- When the scope of use is extended
- When incidents affect individuals or groups

---

## 8.4 Lifecycle: detail by phase

### Phase 1: Design

| Activity | Exit criterion | Artifact |
|---|---|---|
| Definition of intended use and foreseeable misuse | Documented and approved | [risk-and-impact.md §intended use](risk-and-impact.md) |
| Initial risk assessment | Risk register created | [risk-and-impact.md](risk-and-impact.md) |
| Initial impact assessment | Impact report created | [risk-and-impact.md](risk-and-impact.md) |
| Definition of performance objectives | Metrics and thresholds defined | [ai-objectives.md](ai-objectives.md) |
| Selection of training data | Not applicable: the skills orchestrate the Claude model via Anthropic's API; no model training or fine-tuning is performed in this repository | N/A |

### Phase 2: Development

| Activity | Exit criterion | Artifact |
|---|---|---|
| Skill development | Skill instructions (SKILL.md) versioned in `skills/`, reviewed via PR | Repository git history |
| Bias assessment | Not directly applicable: no automated individual decision is made about people; bias risk is limited to code/architecture suggestions, not formally measured at this stage | N/A |
| Robustness testing | Adversarial tests executed | [verification-plan.md](../verification/verification-plan.md) |
| Explainability | Traceability of changes via ADRs and STATE.<slug>.md; the `doc` skill documents any change in behavior, config, CLI, API, or architecture | [doc/SKILL.md](../../skills/doc/SKILL.md) |
| Security review | AI security review completed by the `security`/`architect-security` skills | [security.md](../safety-compliance/security.md) |

### Phase 3: Verification and validation

| Activity | Exit criterion | Artifact |
|---|---|---|
| Performance validation | Skill verified by `qa` against the STATE.<slug>.md contract | [coverage.md](../verification/coverage.md) |
| Fairness validation | Not directly applicable (see Phase 2: no automated individual decision) | N/A |
| Load and robustness testing | For robotics domain extensions: `verify-simulation` validates the session before any behavior test | [verify-simulation SKILL.md](../../skills/verify-simulation/SKILL.md) |
| Final review before deployment | GO/NO-GO documented by the `review` skill, mandatory human gate before `release` | [review/SKILL.md](../../skills/review/SKILL.md) |

### Phase 4: Deployment

| Activity | Exit criterion | Artifact |
|---|---|---|
| Controlled rollout (canary / shadow) | Not applicable in the infrastructure sense: a skill is "deployed" by merging into `skills/` and becomes immediately available to teams invoking Claude Code | [deployment.md](../operations/deployment.md) |
| Monitoring activation | Alerts and operational dashboards | [runbook.md](../operations/runbook.md) |
| Stakeholder communication | User teams informed of the new/updated skill (changelog, docs) | [doc/SKILL.md](../../skills/doc/SKILL.md) |

### Phase 5: Operation

| Activity | Exit criterion | Artifact |
|---|---|---|
| Performance monitoring | Monthly drift report | [performance-and-improvement.md](performance-and-improvement.md) |
| AI incident management | Incidents tracked and handled | [performance-and-improvement.md](performance-and-improvement.md) |
| Periodic risk reassessment | Register updated | [risk-and-impact.md](risk-and-impact.md) |
| Skill update | SKILL.md change reviewed and merged through the same triage → planner → coder → qa → review cycle; no "retraining" since the underlying model (Claude) is provided and updated by Anthropic, outside this repository's scope | Repository git history |

### Phase 6: Retirement

| Activity | Exit criterion | Artifact |
|---|---|---|
| Retirement plan | Impact of the skill's retirement on user teams assessed | N/A |
| Communication | User teams notified of the deprecation | [doc/SKILL.md](../../skills/doc/SKILL.md) |
| Archiving | Skill directory removed under `skills/`; history preserved in git | Repository git history |
| Post-retirement review | Lessons learned documented | N/A |

---

## 8.5 Intended use and foreseeable misuse

<!--
ISO 42001 requires explicit documentation of intended use and reasonably foreseeable misuse.
-->

**Intended use**:
> _The system is designed to assist software/hardware engineering teams in delivering changes
> (triage → plan → implementation → QA → review → documentation → release), in the context of
> engineering projects using Claude Code, by developers and engineers operating under explicit
> human control (mandatory preflight, review, release gates)._

**Target user populations**:
- Software/hardware developers and engineers using Claude Code with these skills
- CAD, robotics (Gazebo simulation), and PCB design (KiCad) engineering teams for the domain extensions

**Normal conditions of use**:
- A human operator remains present and validates the gates (`preflight`, `review`, `release`) before any merge/deployment
- The target repository has a contract structure (STATE.<slug>.md, ADRs) compatible with the `triage` → `planner` → `coder` flow

**Foreseeable misuse**:

| Misuse | Consequence | Mitigation measure |
|---|---|---|
| Running the gates without human supervision (preflight/review/release bypass) | Unreviewed code or decisions pushed to production | `governance` skill Blocking Conditions; gates designed as mandatory (see AI-R-002) |
| Code generated by `coder` pushed directly without going through `qa`/`review` | Undetected defects propagated | `preflight` → `coder` → `qa` → `review` → `release` chain |
| Bypassing `governance`/`security` for sensitive changes | Contract drift, silently modified invariant, unqualified security risk | `governance` Blocking Conditions; mandatory review by `security`/`architect-security` |
| Delegating a security or "constitutional" decision to a skill without final human validation | Unqualified decision enacted without human control | `governance` never self-resolves a constitutional ambiguity ("Absolute Prohibitions" of the skill); human gate before merge |
