# AI Risk and Impact Assessment

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.3     | 2026-07-05 | TBD    | Draft  |

**Clauses covered**: ISO 42001 §6.1.2 (risks) · §6.1.4 (impacts) · Annexes C and D

---

## 6.1.2 AI Risk Assessment

<!--
The AI risk assessment is distinct from project risk management (risk-register.md) and from
the HARA (hazard-analysis.md). It specifically covers risks tied to the AI system's
properties: bias, robustness, explainability, model drift, etc.
-->

**AI system assessed**: this repository's Claude Code skills framework (`skills/`), a set of
orchestrated LLM agents (`triage` → `planner` → `preflight` → `coder` → `qa` → `review` →
`doc` → `release`, with `governance`, `security`, `architect-security`, `adr`, `conflict`,
`skeptic`, `worktree` as cross-cutting skills, and domain extensions `cad-skill`,
`gazebo-skill`, `kicad-skill`).

### Assessment process

1. Identify risks specific to the AI system (see categories below)
2. Estimate the likelihood and severity of each risk
3. Determine treatments (Annex A controls)
4. Validate acceptability of the residual risk

### AI risk categories

| Category | Examples | Applicable controls (Annex A) |
|---|---|---|
| Bias and fairness | Discrimination on protected attributes | A.6.1.2, A.6.1.5 |
| Robustness | Sensitivity to adversarial inputs, distribution drift | A.6.2.5, A.9.3 |
| Explainability | Decisions not interpretable by affected parties | A.6.2.3 |
| Confidentiality | Training-data leakage, model inversion | A.8.4 |
| Reliability | Hallucinations, systematic errors, silent failures | A.9.3, A.9.4 |
| Supplier dependency | Unavailability of a third-party model, change of terms | A.10.1 |
| Foreseeable misuse | Use of the system for unintended purposes | A.6.1.3 |

### AI risk register

| ID | Risk | Likelihood | Severity | Criticality | Treatment | Control(s) | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| AI-R-001 | Hallucination / incorrect code generation not caught by the `coder` skill | Medium | High | High | Mitigate | `qa`, `review`, `preflight` gate | AI Development Team | Open |
| AI-R-002 | Bypass of governance gates — both the judgment layer (`governance`/`adr` skills, prose-only) and the mechanical layer (`check_preflight.py`, the `PreToolUse` hook, `.githooks/*`) | Medium–High | High | High | Mitigate (partial) | Mechanical, where it exists: `check_preflight.py` via the Claude `PreToolUse` hook (covers `Write`/`Edit`/`MultiEdit` only) + `.githooks/pre-commit`/`pre-push` (run independent of Claude Code's own config, per `.opencode/_constitution.md` Article 6). **Not closed** by any of this: writes routed through the `Bash` tool skip both layers entirely, including disabling the hook itself; `git commit --no-verify` skips `pre-commit` with no trace; this repo's agent runs as the same Unix user as the maintainer with passwordless `sudo`, so OS permissions enforce nothing (Article 6, disclosed, not mitigated). The `governance` skill's "Blocking Conditions" are prose judgment applied by an LLM, not an independent control — citing them as a mitigation for this risk was the previous version's error. | AIMS Manager | Open, residual |
| AI-R-003 | Silent scope/contract drift during implementation | Medium | Medium | Medium | Mitigate | `planner` (frozen STATE.<slug>.md contract), `review` (atomicity and scope check) | AI System Owner | Open |
| AI-R-004 | Qualified security decision made by an LLM skill without final human review | Low | High | Medium | Mitigate | `security`, `architect-security`, mandatory human gate before merge (`release`) | Compliance Officer | Open |
| AI-R-005 | Dependency on a single model provider (Anthropic/Claude), undetected unavailability or behavior change | Medium | High | High | Mitigate | See [supplier-management.md](supplier-management.md) | AIMS Manager | Open |
| AI-R-006 | Malicious external content (files read, tool results, web pages) influencing a skill's behavior (prompt injection) | Medium | Medium | Medium | Mitigate (partially) | Human validation at the gates; no automated prompt-injection detection tool exists today, so residual risk is not fully addressed | AI Development Team | Open, residual |
| AI-R-007 | Contradictory decisions between skills blocking execution | Low | Low | Low | Mitigate | `conflict` skill | AI System Owner | Open |

---

## 6.1.4 AI Impact Assessment

<!--
The impact assessment (AI Impact Assessment) is distinct from the risk assessment: it covers
consequences for individuals, groups, and society, not only risks to the organization.
Reference: Annex D of the standard.
-->

### Assessment scope

**AI system assessed**: this repository's Claude Code skills framework (`skills/`).

**Intended use**:
> _The system is designed to assist software/hardware engineering teams in delivering changes
> (triage → plan → implementation → QA → review → documentation → release), used by
> developers and engineers under explicit human control, with mandatory gates (preflight,
> review, release) and traceability via ADRs and STATE.<slug>.md. The system does not make
> autonomous final decisions._

**Foreseeable misuse**:
> _It is reasonably foreseeable that the system could be used to: run the gates without human
> supervision (preflight/review/release bypass); push code generated by the `coder` skill to
> production without review; bypass the `governance`/`security` skills for sensitive changes;
> delegate a security or "constitutional" decision to a skill without final human
> validation._

### Potentially affected parties

| Affected group | Type of potential impact | Positive / Negative | Probability | Severity |
|---|---|---|---|---|
| Direct users (developers/engineers using the skills) | Faster execution; risk of unreviewed code/decisions if gates are bypassed | Both | Medium | Medium |
| Third parties affected by the decisions (end users of software/systems produced with the skills' help) | Undetected defects introduced by insufficiently verified generated code | Negative | Low | Variable depending on the target project |
| Vulnerable groups | No direct impact identified: this system does not process personal data or make automated individual decisions | None identified at this stage | N/A | N/A |
| Society / environment | No direct societal impact identified: internal engineering tooling, not a system deployed to an end-user public | None identified at this stage | N/A | N/A |

### Decision and treatment

| Identified impact | Decision (accept / mitigate / avoid) | Measure adopted |
|---|---|---|
| Unreviewed code/decisions if human gates are bypassed | Mitigate | Mandatory `preflight`/`review`/`release` gates + `governance` safeguard (see AI-R-002) |
| Undetected defects propagated to end users of target projects | Mitigate | `qa` before `review`, explicit verification requirement per target project |

### Approval

| Role | Name | Date | Signature |
|---|---|---|---|
| AIMS Manager | | | |
| Compliance Officer | | | |

---

## Relationship to other assessments

| Document | Scope | Link |
|---|---|---|
| HARA | Physical hazards, SIL/PL | [hazard-analysis.md](../safety-compliance/hazard-analysis.md) |
| FMEA | Component failure modes | [fmea.md](../safety-compliance/fmea.md) |
| STRIDE threat model | Intentional attacks | [security.md](../safety-compliance/security.md) |
| Project risk register | Schedule/budget risks | [risk-register.md](../project/risk-register.md) |
