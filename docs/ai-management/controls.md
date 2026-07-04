# Reference Controls: Annex A

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

**Reference**: ISO/IEC 42001:2023 Annex A

---

## Use of this document

Annex A of the standard lists the reference controls applicable to an AIMS. This document
serves as a statement of applicability: for each control, indicate whether it is applicable,
and if so, how it is implemented.

**Statuses**: `Applicable` · `Not applicable` · `Partially applicable`

---

## A.2: AI-related policies

| Ref. | Control | Status | Implementation | Justification for exclusion |
|---|---|---|---|---|
| A.2.1 | Policy on the use of AI | Applicable | `.claude/_constitution.md` (canonical source) + `governance` skill (enforces the policy) + [leadership-and-policy.md](leadership-and-policy.md) | |
| A.2.2 | Policy on AI resources | Applicable | [support.md](support.md) | |

## A.3: Internal accountability for AI

| Ref. | Control | Status | Implementation | Justification for exclusion |
|---|---|---|---|---|
| A.3.1 | AI roles and responsibilities | Applicable | [leadership-and-policy.md §5.3](leadership-and-policy.md) | |
| A.3.2 | Reporting of AI-related concerns | Applicable | `conflict` skill (resolves blocking contradictions between skills) and `skeptic` skill (challenges assumptions) + [performance-and-improvement.md §10.1](performance-and-improvement.md) | |

## A.4: Resources for AI systems

| Ref. | Control | Status | Implementation | Justification for exclusion |
|---|---|---|---|---|
| A.4.1 | AI resource management process | Applicable | [support.md §7.1](support.md) | |

## A.5: Assessing impact on AI stakeholders

| Ref. | Control | Status | Implementation | Justification for exclusion |
|---|---|---|---|---|
| A.5.1 | Assessment of impact on stakeholders | Applicable | [risk-and-impact.md §6.1.4](risk-and-impact.md) | |
| A.5.2 | Stakeholder feedback process | Applicable | [performance-and-improvement.md §9.1](performance-and-improvement.md) | |

## A.6: AI system lifecycle

| Ref. | Control | Status | Implementation | Justification for exclusion |
|---|---|---|---|---|
| A.6.1.1 | Design of AI systems | Applicable | `architect` skill (structural decisions) and `planner` skill (`STATE.<slug>.md`) + [ai-lifecycle.md §Phase 1](ai-lifecycle.md) | |
| A.6.1.2 | Data specification | Not applicable | | This repository does not train a model and does not process training data; it orchestrates calls to an already-trained third-party model |
| A.6.1.3 | Data-related risk assessment | Not applicable | | Same justification as A.6.1.2: no training-data pipeline in this repository |
| A.6.1.4 | Data quality management | Not applicable | | Same justification as A.6.1.2 |
| A.6.1.5 | Data protection | Partially applicable | Depends on the content processed in-session (source code, specifications of the using organization) | No dedicated data-protection control in the repository itself; handled at the instantiating organization's level |
| A.6.2.1 | Definition of AI system objectives | Applicable | [ai-objectives.md](ai-objectives.md) | |
| A.6.2.2 | Selection of tools and technologies | Applicable | Choice of the Claude model (Anthropic), see [supplier-management.md](supplier-management.md) | |
| A.6.2.3 | Explainability of the AI system | Partially applicable | Decision traceability via `STATE.<slug>.md`, ADRs, and the `doc` skill | The underlying model (Claude) remains a third-party black box, outside the repository's direct control; no explainability in the model-interpretability sense |
| A.6.2.4 | Security of the AI system | Applicable | `security` and `architect-security` skills | |
| A.6.2.5 | Robustness and reliability | Applicable | `qa` skill (verification against the `STATE.<slug>.md` contract) | |
| A.6.2.6 | Documentation of the AI system | Applicable | `doc` skill | |
| A.6.2.7 | Verification and validation | Applicable | `qa` and `review` skills; for the robotics domain, `verify-simulation` and `test-robot-behavior` skills | |
| A.6.2.8 | AI system retirement conditions | Partially applicable | [ai-lifecycle.md §Phase 6](ai-lifecycle.md) describes the general principle | No formal skill-deprecation procedure documented to date; a gap to be addressed under continual improvement |

## A.7: Data-related operations for AI systems

| Ref. | Control | Status | Implementation | Justification for exclusion |
|---|---|---|---|---|
| A.7.1 | Fair treatment of data | Not applicable | | No training data processed by this repository |
| A.7.2 | Data security | Partially applicable | Depends on the content processed in-session (code/specs of the using organization) | No dedicated control in the repository itself |
| A.7.3 | Confidentiality of personal data | Partially applicable | Same as A.7.2 | No dedicated control in the repository itself |
| A.7.4 | Access to data for AI | Not applicable | | No dataset of its own in this repository to control access to |

## A.8: Information security for AI systems

| Ref. | Control | Status | Implementation | Justification for exclusion |
|---|---|---|---|---|
| A.8.1 | AI security risk management | Applicable | [risk-and-impact.md](risk-and-impact.md) | |
| A.8.2 | Protection against adversarial attacks | Partially applicable | Prompt-injection risk identified in [risk-and-impact.md](risk-and-impact.md) (AI-R register) | No automated prompt-injection detection tool in the repository to date |
| A.8.3 | Security of AI pipelines | Not applicable | | No ML/MLOps pipeline in this repository |
| A.8.4 | Protection against data leakage (model inversion) | Not applicable | | No model trained or hosted by this repository; the risk is borne by the model supplier (see [supplier-management.md](supplier-management.md)) |

## A.9: Responsible behavior of AI systems

| Ref. | Control | Status | Implementation | Justification for exclusion |
|---|---|---|---|---|
| A.9.1 | Assessment of AI-related harms | Applicable | [risk-and-impact.md §6.1.4](risk-and-impact.md) | |
| A.9.2 | Bias assessment | Not applicable | | The system assists engineering tasks (code, CAD, simulation) and does not produce a decision or score affecting individuals in the discrimination sense; relevant only if the project instantiating this repository itself handles such decisions, outside this repository's scope |
| A.9.3 | Behavior monitoring and steering | Partially applicable | [performance-and-improvement.md §9.1](performance-and-improvement.md) | No dedicated automated application monitoring; tracking currently limited to gate artifacts (see the gap noted in [support.md §7.1](support.md)) |
| A.9.4 | Human oversight | Applicable | `preflight`/`review`/`release` gates, the central human-control mechanism of this system; every change must pass these gates before merge | |

## A.10: Relationships with AI system suppliers

| Ref. | Control | Status | Implementation | Justification for exclusion |
|---|---|---|---|---|
| A.10.1 | AI supplier management policy | Applicable | [supplier-management.md](supplier-management.md); primary supplier: Anthropic (Claude model) | |
| A.10.2 | Contracts and agreements with AI suppliers | Applicable | [supplier-management.md §contractual control](supplier-management.md) | |
| A.10.3 | Managing changes at AI suppliers | Applicable | [supplier-management.md §monitoring](supplier-management.md) | |
