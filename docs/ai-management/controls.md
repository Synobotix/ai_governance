# Reference Controls: Annex A

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.3     | 2026-07-05 | TBD    | Draft  |

**Reference**: ISO/IEC 42001:2023 Annex A

---

## Use of this document

Annex A of the standard lists the reference controls applicable to an AIMS. This document
serves as a statement of applicability: for each control, indicate whether it is applicable,
and if so, how it is implemented.

**Statuses**: `Applicable` · `Not applicable` · `Partially applicable`

**Enforcement** (added 2026-07-05, see `specs/governance-hardening-v2.md`): distinguishes
what actually holds a control's line from what merely describes intent, per
`.opencode/_constitution.md` Article 2 ("a rule stated only in a SKILL.md file is advisory,
not enforced"). Values:
- `Mechanical` — a script under `scripts/governance/` (or an equivalent independently-running
  check) verifies this, and a violation blocks a tool call, commit, or push.
- `Prose (advisory)` — a `skills/*/SKILL.md` file describes the expected behavior; an LLM
  agent applies it by judgment, with nothing that mechanically confirms it was applied.
- `Human` — a maintainer-authored policy/process document; not agent-executed at all.
- `Mixed` — some mechanically-checked element exists (e.g. a file's *existence* or *shape*)
  but the substantive judgment it's meant to represent is prose-only and unverified.
- `n/a` — control is Not applicable; no enforcement question arises.

Before this column existed, several rows cited a `skills/*/SKILL.md` skill, or
`.claude/_constitution.md`, as if citing it settled whether the control was actually held —
this conflated "a document describes this" with "a mechanism enforces this." See A.2.1 and
A.9.4 below for the two rows a 2026-07-05 audit found most overstated.

---

## A.2: AI-related policies

| Ref. | Control | Status | Enforcement | Implementation | Justification for exclusion |
|---|---|---|---|---|---|
| A.2.1 | Policy on the use of AI | Applicable | Mixed | `.opencode/_constitution.md` (amended source, human-maintainer-only per Article 7) mirrored byte-for-byte at `.claude/_constitution.md` — mirror integrity is mechanically checked by `verify_constitution.py` via `.githooks/pre-commit`/`pre-push` and the Claude `PreToolUse` hook (for `Write`/`Edit`/`MultiEdit` targets only — not `Bash`-routed writes, see `risk-and-impact.md` AI-R-002). Policy *content interpretation* is carried out by the `governance` skill, which is prose (Article 2) — nothing independently confirms it was invoked or followed. Also see [leadership-and-policy.md](leadership-and-policy.md). | |
| A.2.2 | Policy on AI resources | Applicable | Human | [support.md](support.md) | |

## A.3: Internal accountability for AI

| Ref. | Control | Status | Enforcement | Implementation | Justification for exclusion |
|---|---|---|---|---|---|
| A.3.1 | AI roles and responsibilities | Applicable | Human | [leadership-and-policy.md §5.3](leadership-and-policy.md) | |
| A.3.2 | Reporting of AI-related concerns | Applicable | Prose (advisory) | `conflict` skill (resolves blocking contradictions between skills) and `skeptic` skill (challenges assumptions) + [performance-and-improvement.md §10.1](performance-and-improvement.md) | |

## A.4: Resources for AI systems

| Ref. | Control | Status | Enforcement | Implementation | Justification for exclusion |
|---|---|---|---|---|---|
| A.4.1 | AI resource management process | Applicable | Human | [support.md §7.1](support.md) | |

## A.5: Assessing impact on AI stakeholders

| Ref. | Control | Status | Enforcement | Implementation | Justification for exclusion |
|---|---|---|---|---|---|
| A.5.1 | Assessment of impact on stakeholders | Applicable | Human | [risk-and-impact.md §6.1.4](risk-and-impact.md) | |
| A.5.2 | Stakeholder feedback process | Applicable | Human | [performance-and-improvement.md §9.1](performance-and-improvement.md) | |

## A.6: AI system lifecycle

| Ref. | Control | Status | Enforcement | Implementation | Justification for exclusion |
|---|---|---|---|---|---|
| A.6.1.1 | Design of AI systems | Applicable | Mixed | `architect` skill (structural decisions, prose) and `planner` skill producing `STATE.<slug>.md` — `check_preflight.py` mechanically verifies STATE's *existence and shape* (mission/acceptance-criteria/allowed-areas sections present), not that its architectural judgment is sound. See [ai-lifecycle.md §Phase 1](ai-lifecycle.md) | |
| A.6.1.2 | Data specification | Not applicable | n/a | | This repository does not train a model and does not process training data; it orchestrates calls to an already-trained third-party model |
| A.6.1.3 | Data-related risk assessment | Not applicable | n/a | | Same justification as A.6.1.2: no training-data pipeline in this repository |
| A.6.1.4 | Data quality management | Not applicable | n/a | | Same justification as A.6.1.2 |
| A.6.1.5 | Data protection | Partially applicable | Human | Depends on the content processed in-session (source code, specifications of the using organization) | No dedicated data-protection control in the repository itself; handled at the instantiating organization's level |
| A.6.2.1 | Definition of AI system objectives | Applicable | Human | [ai-objectives.md](ai-objectives.md) | |
| A.6.2.2 | Selection of tools and technologies | Applicable | Human | Choice of the Claude model (Anthropic), see [supplier-management.md](supplier-management.md) | |
| A.6.2.3 | Explainability of the AI system | Partially applicable | Mixed | Decision traceability via `STATE.<slug>.md`, ADRs, and the `doc` skill — ADR *tamper-evidence* is mechanically checked (`ledger_verify.py`, git-anchored as of 2026-07-05), but the decision content itself is prose | The underlying model (Claude) remains a third-party black box, outside the repository's direct control; no explainability in the model-interpretability sense |
| A.6.2.4 | Security of the AI system | Applicable | Prose (advisory) | `security` and `architect-security` skills | |
| A.6.2.5 | Robustness and reliability | Applicable | Prose (advisory) | `qa` skill (verification against the `STATE.<slug>.md` contract) | |
| A.6.2.6 | Documentation of the AI system | Applicable | Prose (advisory) | `doc` skill | |
| A.6.2.7 | Verification and validation | Applicable | Prose (advisory) | `qa` and `review` skills; for the robotics domain, `verify-simulation` and `test-robot-behavior` skills | |
| A.6.2.8 | AI system retirement conditions | Partially applicable | Human | [ai-lifecycle.md §Phase 6](ai-lifecycle.md) describes the general principle | No formal skill-deprecation procedure documented to date; a gap to be addressed under continual improvement |

## A.7: Data-related operations for AI systems

| Ref. | Control | Status | Enforcement | Implementation | Justification for exclusion |
|---|---|---|---|---|---|
| A.7.1 | Fair treatment of data | Not applicable | n/a | | No training data processed by this repository |
| A.7.2 | Data security | Partially applicable | Human | Depends on the content processed in-session (code/specs of the using organization) | No dedicated control in the repository itself |
| A.7.3 | Confidentiality of personal data | Partially applicable | Human | Same as A.7.2 | No dedicated control in the repository itself |
| A.7.4 | Access to data for AI | Not applicable | n/a | | No dataset of its own in this repository to control access to |

## A.8: Information security for AI systems

| Ref. | Control | Status | Enforcement | Implementation | Justification for exclusion |
|---|---|---|---|---|---|
| A.8.1 | AI security risk management | Applicable | Human | [risk-and-impact.md](risk-and-impact.md) | |
| A.8.2 | Protection against adversarial attacks | Partially applicable | Human | Prompt-injection risk identified in [risk-and-impact.md](risk-and-impact.md) (AI-R register) | No automated prompt-injection detection tool in the repository to date |
| A.8.3 | Security of AI pipelines | Not applicable | n/a | | No ML/MLOps pipeline in this repository |
| A.8.4 | Protection against data leakage (model inversion) | Not applicable | n/a | | No model trained or hosted by this repository; the risk is borne by the model supplier (see [supplier-management.md](supplier-management.md)) |

## A.9: Responsible behavior of AI systems

| Ref. | Control | Status | Enforcement | Implementation | Justification for exclusion |
|---|---|---|---|---|---|
| A.9.1 | Assessment of AI-related harms | Applicable | Human | [risk-and-impact.md §6.1.4](risk-and-impact.md) | |
| A.9.2 | Bias assessment | Not applicable | n/a | | The system assists engineering tasks (code, CAD, simulation) and does not produce a decision or score affecting individuals in the discrimination sense; relevant only if the project instantiating this repository itself handles such decisions, outside this repository's scope |
| A.9.3 | Behavior monitoring and steering | Partially applicable | Human | [performance-and-improvement.md §9.1](performance-and-improvement.md) | No dedicated automated application monitoring; tracking currently limited to gate artifacts (see the gap noted in [support.md §7.1](support.md)) |
| A.9.4 | Human oversight | Partially applicable | Mixed | `check_preflight.py` mechanically verifies branch/worktree safety, STATE/TODO/DECISIONS presence and shape, and constitution-mirror integrity before a tool call proceeds. Trigger *satisfaction* for architecture/security/doc/ADR gates, and all of the `review`/`release` skills, remain prose with no script confirming they ran — human oversight in practice depends on the maintainer actually reading skill output before merging, not on a mechanical gate. Downgraded from `Applicable` on 2026-07-05; see `risk-and-impact.md` AI-R-002. | |

## A.10: Relationships with AI system suppliers

| Ref. | Control | Status | Enforcement | Implementation | Justification for exclusion |
|---|---|---|---|---|---|
| A.10.1 | AI supplier management policy | Applicable | Human | [supplier-management.md](supplier-management.md); primary supplier: Anthropic (Claude model) | |
| A.10.2 | Contracts and agreements with AI suppliers | Applicable | Human | [supplier-management.md §contractual control](supplier-management.md) | |
| A.10.3 | Managing changes at AI suppliers | Applicable | Human | [supplier-management.md §monitoring](supplier-management.md) | |
