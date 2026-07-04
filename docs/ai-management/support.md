# Support

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

**Clauses covered**: ISO 42001 §7.1 (resources) · §7.2 (competence) · §7.3 (awareness) · §7.4 (communication) · §7.5 (documented information)

---

## 7.1 Resources

The AI system covered by this AIMS neither trains nor hosts a model: the skills in the
`skills/` repository orchestrate calls to a third-party model (Claude, Anthropic) to execute
engineering tasks under human control (`preflight`/`review`/`release` gates). Resource needs
follow directly from this.

| Resource | Identified need | Current availability | Gap |
|---|---|---|---|
| Compute infrastructure | API access to the Claude model (Anthropic); no in-house GPU/training compute | API access available via Anthropic subscription/key | None (no in-house compute need) |
| Training data | Not applicable: no model is trained in this repository | Not applicable | Not applicable |
| Monitoring / MLOps tools | Tracking of skill runs, gates passed/blocked, ADRs produced | No dedicated tool: current tracking relies solely on gate artifacts (`STATE.<slug>.md`, ADRs, git history) | No dedicated application monitoring; tracking currently limited to gate artifacts |
| AI compliance budget | Human review time at the gates, API call cost | Not costed to date | To be defined by the organization instantiating this repository |
| Internal AI expertise | Understanding of how the skills work, of the constitution (`.claude/_constitution.md`), and of the gates | Held by the `skills` repository maintainer | To be strengthened if the team grows |

---

## 7.2 Competence

| Role | Required competencies | Acquisition method | Verification |
|---|---|---|---|
| Skill Contributor | `SKILL.md` structure, prompt engineering, understanding of the gates (`preflight`/`review`/`release`) and the constitution | Reading `.claude/_constitution.md` and existing `SKILL.md` files, internal mentoring | Code review / review by the `review` skill |
| AI Development Team | AI security practices (`security`/`architect-security` skills), ADR writing (`adr` skill) | Internal training | Code review |
| AIMS Manager | ISO 42001, AI risk management | External training | Internal audit |
| User Representative | Real-world skill usage, incident reporting | Awareness | Self-assessment |

---

## 7.3 Awareness

| Target audience | Content | Format | Frequency |
|---|---|---|---|
| All contributors | Constitution (`.claude/_constitution.md`), role of the `governance` skill, prohibition on bypassing gates | Onboarding + annual refresher | Annual |
| Technical teams | Annex A controls ([controls.md](controls.md)), handling `governance`/`conflict` blocks | Hands-on workshop | Semi-annual |
| Management | AIMS objectives ([ai-objectives.md](ai-objectives.md)), performance review | Management report | Quarterly |

---

## 7.4 Communication

| Topic | Recipients | Channel | Frequency | Owner |
|---|---|---|---|---|
| AI policy / constitution | All contributors | Repository (`.claude/_constitution.md`) + announcement | On update | AIMS Manager |
| `governance` skill blocks (ADR bypass, contract drift...) | AI Development Team | Skill output + review | Immediate | AIMS Manager |
| Internal audit results | Management + concerned teams | Report | After each audit | Compliance Officer |
| Objectives and performance | Management | Dashboard | Quarterly | AIMS Manager |

---

## 7.5 Documented information

### ISO 42001 mandatory documents

| Document | Location | Status |
|---|---|---|
| AI Policy | [leadership-and-policy.md](leadership-and-policy.md) | |
| AIMS Scope | [context-and-scope.md](context-and-scope.md) | |
| AI risk assessment | [risk-and-impact.md](risk-and-impact.md) | |
| AI impact assessment | [risk-and-impact.md](risk-and-impact.md) | |
| AI objectives | [ai-objectives.md](ai-objectives.md) | |
| AI system lifecycle | [ai-lifecycle.md](ai-lifecycle.md) | |
| Monitoring and measurement results | [performance-and-improvement.md](performance-and-improvement.md) | |
| Internal audit results | [performance-and-improvement.md](performance-and-improvement.md) | |
| Management review results | [performance-and-improvement.md](performance-and-improvement.md) | |
| Nonconformities and corrective actions | [performance-and-improvement.md](performance-and-improvement.md) | |

### Document control

Documented information follows the lifecycle defined in
[documentation-guide.md](../meta/documentation-guide.md): Draft → In Review → Approved →
Baselined.

> `documentation-guide.md` does not yet exist in this instantiation of the repository (the
> `meta/` directory has not been created); link kept as the expected format, cf. the note in
> [index.md](index.md).
