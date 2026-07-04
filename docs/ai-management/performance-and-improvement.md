# Performance Evaluation and Improvement

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

**Clauses covered**: ISO 42001 §9.1 · §9.2 · §9.3 · §10.1 · §10.2

---

## 9.1 Monitoring, measurement, analysis, and evaluation

### AIMS performance indicators

This AI system does not train a model in production: there is therefore no "concept drift"
to track in the classic MLOps sense. The indicators retained cover the effectiveness of the
human gates and governance mechanisms that frame the skills' use.

| Indicator | Source | Frequency | Target | Owner |
|---|---|---|---|---|
| Rate of changes that passed `preflight`/`review`/`release` without bypass | Git history + `STATE.<slug>.md` | Monthly | 100% | AIMS Manager |
| Number of `governance` skill blocks (ADR bypass, contract drift, modified invariant) and their resolution | `governance` skill outputs | Monthly | To be defined | AIMS Manager |
| Rate of structural changes with an ADR actually produced before merge | ADR register | Monthly | 100% | AIMS Manager |
| Coverage of Annex A controls declared "Applicable" | [controls.md](controls.md) + internal audit | Annual | ≥ 90% | Compliance Officer |
| Open nonconformities | NC register (§10.1) | Monthly | 0 critical NC | AIMS Manager |
| Skill user satisfaction | Feedback from using engineering teams | Annual | To be defined | User Representative |

### Evaluation methods

| Method | Object | Frequency |
|---|---|---|
| Review of `governance` skill outputs | Blocks, contract drift, gate bypasses | Continuous |
| Review of `conflict`/`skeptic` incidents and blocks | Contradictions between skills, challenged assumptions | Monthly |
| Internal audit | Compliance with Annex A controls ([controls.md](controls.md)) | Annual |
| Management review | Overall AIMS effectiveness | Annual |

---

## 9.2 Internal audit

### Audit program

Auditors must not audit their own work: a contributor who produced or approved the audited
artifacts (ADR, control, gate) cannot audit that same area.

| Audited domain | Clause(s) | Frequency | Auditor |
|---|---|---|---|
| Policy and leadership (constitution, `governance` skill) | §5 | Annual | Compliance Officer |
| Risk and impact assessment | §6.1 | Annual | Compliance Officer |
| AI system lifecycle (preflight/review/release gates) | §8.4 | Annual | Compliance Officer |
| Annex A controls ([controls.md](controls.md)) | Annex A | Annual | Compliance Officer |
| Model supplier management (Anthropic) | §8.6 | Annual | Compliance Officer |
| Nonconformities and corrective actions | §10.1 | Semi-annual | Compliance Officer |

### Audit reports

| Date | Scope | Auditor | Result | Nonconformities | Reference |
|---|---|---|---|---|---|
| | | | | | |

---

## 9.3 Management review

Management (the `skills` repository maintainer and, where applicable, the organization
instantiating it) reviews the AIMS at planned intervals to ensure its adequacy, effectiveness,
and alignment with actual skill usage.

### Review inputs

- [ ] Status of actions from previous reviews
- [ ] Changes in external and internal context
- [ ] Internal audit results
- [ ] Indicator performance (§9.1)
- [ ] AI incidents and nonconformities
- [ ] Risk and impact assessment results
- [ ] Stakeholder feedback
- [ ] Improvement opportunities

### Review outputs

- [ ] Decisions on improvement opportunities
- [ ] Decisions on resource needs
- [ ] Update of AI objectives
- [ ] Possible revision of the AI policy

### Review register

| Date | Participants | Decisions | Actions | Owner | Deadline |
|---|---|---|---|---|---|
| | | | | | |

---

## 10.1 Nonconformities and corrective actions

A nonconformity is the failure to meet an AIMS requirement, for example a merge that
bypassed the `review`/`release` gate, or a structural change merged without an ADR despite the
expected `governance` skill block. It can be identified during an audit, an incident, or
routine monitoring.

### Handling process

1. **Identify** the nonconformity and its effects
2. **React**: contain the immediate effects if necessary
3. **Analyze causes**: root-cause investigation
4. **Define corrective actions**: actions aimed at eliminating the cause
5. **Implement** the corrective actions
6. **Verify the effectiveness** of the actions taken
7. **Update** the risks if necessary

### Nonconformity register

| ID | Date | Source | Description | Root cause | Corrective action | Owner | Deadline | Verification | Status |
|---|---|---|---|---|---|---|---|---|---|
| NC-AI-001 | | | | | | | | | |

---

## 10.2 Continual improvement

Continual improvement initiatives for the AIMS, beyond corrective actions (which address
identified nonconformities), for example adding a new automated bypass-detection control, or
extending the application monitoring noted as a gap in [support.md §7.1](support.md).

| Initiative | Objective | Source (audit / incident / review / …) | Owner | Status |
|---|---|---|---|---|
| | | | | |
