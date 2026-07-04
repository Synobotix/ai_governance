# AIMS Context and Scope

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

**Clauses covered**: ISO 42001 §4.1 · §4.2 · §4.3 · §4.4

---

## 4.1 Understanding the organization and its context

### Internal factors

| Factor | Description | Impact on the AIMS |
|---|---|---|
| Heterogeneous AI maturity of user teams | Teams that instantiate this repository (`skills/`) have varying levels of experience with LLM agents in an engineering loop (triage → planner → preflight → coder → qa → review → doc → release). | Requires explicit human gates (preflight, review, release) and a clear policy rather than implicit trust in the AI system. |
| Dependency on a single model provider | The system relies on Anthropic's Claude models to execute all skills. | See [supplier-management.md](supplier-management.md): continuity risk and behavior-drift risk to be handled as supplier management. |
| Built-in constitutional safeguard | The `governance` skill (`.claude/_constitution.md`) already blocks certain drifts (ADR bypass, broken contracts, silently modified invariants) ahead of the AIMS being formalized. | Part of the Annex A controls (§A.2, A.3) has a pre-existing technical mechanism to document rather than create from scratch; see [controls.md](controls.md). |

### External factors

| Factor | Description | Impact on the AIMS |
|---|---|---|
| Emerging AI regulation | Depending on the sector/country of the project instantiating this repository, the EU AI Act or equivalent frameworks may apply to the final system produced with the help of these skills. | The AIMS must remain traceable so the using organization can demonstrate due diligence, without prejudging the regulatory status of the target project. |
| Rapid evolution of LLM model capabilities | The behaviors and limits of the underlying models (Claude) evolve between versions. | Risk assessments and controls (§6.1, Annex A) must be reassessed on every underlying model version change, not only on a fixed schedule. |

---

## 4.2 Stakeholders and their expectations

| Stakeholder | Interests / expectations | Applicable requirements |
|---|---|---|
| End users (developers/engineers using the skills) | Reliability of the gates (preflight/review/release), no loss of human control over structural decisions | Up-to-date documentation, ADR/STATE.<slug>.md traceability |
| Regulatory authorities | Compliance of the final system produced, depending on the sector/country of the target project (e.g. EU AI Act if applicable) | AI decision traceability, documented impact assessment |
| Underlying AI model provider (Anthropic) | Use in accordance with the model's terms of service | See [supplier-management.md](supplier-management.md) |
| Development team (skill contributors) | Clarity of roles/responsibilities, applicable technical controls (Annex A) | Training, code review of the skills themselves |

---

## 4.3 AIMS Scope

### Included in scope

- **Claude Code skills framework** (`skills/`): orchestrated LLM agents for end-to-end
  engineering change delivery: `triage`, `planner`, `preflight`, `coder`, `qa`, `review`,
  `doc`, `release`, and the cross-cutting skills `governance`, `security`,
  `architect-security`, `adr`, `conflict`, `skeptic`, `worktree`. Intended use: assist
  engineering teams under explicit human control (preflight/review/release gates), with no
  autonomous final decision.
- **Domain extensions**: `cad-skill`/`cad-modeler`/`cad-autopilot` (CAD),
  `gazebo-skill`/`verify-simulation`/`test-robot-behavior`/`create-scenario` (robotics
  simulation), `kicad-skill` (PCB design).

### Excluded from scope

| Excluded element | Justification |
|---|---|
| The final AI systems produced by the teams that instantiate this repository for a given project | These systems have their own AIMS/scope to be documented by the using organization; this repository governs the AI tooling that helps build them, not the systems themselves. |
| The choice and training of the underlying foundation model (Claude) | Outside this repository's control; treated as a risk/supplier relationship, see [supplier-management.md](supplier-management.md). |

**Scope statement**:
> _The AIMS applies to this repository's Claude Code skills framework, in the context of its
> use by software/hardware engineering teams, for the activities of developing, maintaining,
> and operating these skills, excluding the final AI systems that these teams build with
> their help._

---

## 4.4 AI Management System

The AIMS is established, implemented, and improved through the processes already present in
this repository's change lifecycle: `triage` classifies a request, `planner` produces a
STATE.<slug>.md contract, `preflight`/`review`/`release` constitute the human gates that
maintain operational control, and `governance`/`adr` prevent silent drift of invariants. The
AIMS therefore relies on mechanisms that are already operating rather than on a separate
management process; see [ai-lifecycle.md](ai-lifecycle.md) for details.

The AIMS is documented according to the following structure:

| Component | Reference |
|---|---|
| AI Policy | [leadership-and-policy.md](leadership-and-policy.md) |
| Risk and impact assessment | [risk-and-impact.md](risk-and-impact.md) |
| AI system lifecycle | [ai-lifecycle.md](ai-lifecycle.md) |
| Controls | [controls.md](controls.md) |
| Performance review | [performance-and-improvement.md](performance-and-improvement.md) |
