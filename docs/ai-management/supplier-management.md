# AI Supplier Management

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

**Clauses covered**: ISO 42001 §8.6 · Annex A §10

---

## Scope

This section covers all third-party suppliers whose AI components are integrated into the
systems covered by the AIMS: pre-trained models, inference APIs, MLOps platforms, training
data providers.

For this repository, a single AI supplier is identified: Anthropic, provider of the Claude
model underlying all skills. No third-party MLOps platform or training-data provider is
used; this repository does not train a model, it orchestrates calls to the Claude API.

---

## AI supplier inventory

| ID | Supplier | Component / Service | Role in the system | Criticality | Data location |
|---|---|---|---|---|---|
| SUP-AI-001 | Anthropic | Claude inference API | Underlying model for all skills (`triage`, `planner`, `coder`, `qa`, `review`, `doc`, `release`, `governance`, `security`, etc.) | High | Per Anthropic's data-handling policy (outside this repository's direct control) |

---

## Selection and evaluation criteria

| Criterion | Minimum requirement | Verification |
|---|---|---|
| AI policy / ethics | Published policy consistent with ours | Documentary review |
| Model transparency | Model card available (architecture, data, evaluated biases) | Model card review |
| Data security | Encryption in transit and at rest, certifications (SOC 2, ISO 27001…) | Supplier questionnaire |
| Availability and SLA | SLA ≥ [X]%, defined RTO/RPO | Service contract |
| Regulatory compliance | GDPR, AI Act if applicable | Attestation |
| Service continuity | Documented continuity plan | Documentary review |

---

## Contractual control

Clauses to include in contracts with critical AI suppliers (Anthropic being, to date, the
only critical AI supplier identified, see inventory above):

- [ ] Right to audit or access to third-party audit reports
- [ ] Mandatory notification in the event of a security incident affecting the AI service
- [ ] Commitment to maintaining the supplier's AI/ethics policy
- [ ] Exit conditions and data portability
- [ ] Restrictions on the use of data submitted for inference
- [ ] Commitment to preserving model characteristics (no silent modification)

---

## Monitoring and reassessment

| Activity | Frequency | Owner |
|---|---|---|
| Review of supplier model cards and documentation | Annual or on major update | AIMS Manager |
| Supplier compliance questionnaire | Annual | Compliance Officer |
| Third-party model performance and drift testing | Monthly (monitoring) | AI Development Team |
| Contract review | On renewal | AIMS Manager |

---

## Supplier risk management

Risks related to AI suppliers are recorded in the AI risk register:
[risk-and-impact.md](risk-and-impact.md).

Typical risks to assess:

| Risk | Potential impact | Mitigation |
|---|---|---|
| Unavailability of the third-party API / model | AI service outage | Local fallback or alternative supplier |
| Silent model change | Undetected behavior drift | Automated regression tests |
| Leakage of data sent for inference | GDPR / confidentiality violation | Anonymization, encryption, DPA contract |
| Supplier shutdown | Long-term loss of service | Documented exit strategy |
