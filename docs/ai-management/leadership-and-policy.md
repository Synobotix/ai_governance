# Leadership and AI Policy

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

**Clauses covered**: ISO 42001 §5.1 · §5.2 · §5.3

---

## 5.1 Leadership and commitment

| Commitment | Responsible | Evidence |
|---|---|---|
| Approval of the AI policy | AIMS Manager (`skills` repository maintainer) | This document, once reviewed and approved (status moved from Draft to Approved) |
| Allocation of AIMS resources | AIMS Manager | [support.md §7.1](support.md) |
| Annual management review | AIMS Manager | Review register, [performance-and-improvement.md §9.3](performance-and-improvement.md) |
| Communication of AI objectives | AIMS Manager | [ai-objectives.md](ai-objectives.md) |

---

## 5.2 AI Policy

### AI policy statement

> _The organization that maintains and uses this repository's Claude Code skills framework
> commits to designing and operating these AI agents responsibly, under explicit human
> control, preserving the governance gates (preflight, review, release) as non-negotiable
> conditions before any structural decision, and continually improving its AIMS._

### Guiding principles

| Principle | Description |
|---|---|
| Transparency | The AI system's decisions are explainable to the relevant stakeholders. |
| Fairness | The AI system does not produce unjustified discrimination. |
| Security | Risks related to the AI system are identified, assessed, and controlled. |
| Privacy | Processing of personal data complies with applicable requirements. |
| Accountability | Roles and responsibilities for each AI system are explicitly defined. |
| Continual improvement | AIMS performance and compliance are reviewed regularly. |

### Dissemination and accessibility

The policy is versioned with the rest of the `skills/` repository (`docs/ai-management/`) and
is therefore accessible to any team that clones or instantiates the repository. It is
referenced from [index.md](index.md) and must be brought to the attention of any team before
they activate the skills in autonomous mode (without gate supervision) on a project.

---

## 5.3 Roles, responsibilities, and authorities

| Role | AIMS responsibilities | Holder |
|---|---|---|
| AIMS Manager | Drive AIMS implementation and review | `skills` repository maintainer (to be named by the organization) |
| AI System Owner | Responsible for the intended use and risk monitoring of the skills framework | `skills` repository maintainer |
| AI Development Team | Apply the technical controls defined in Annex A | Skill contributors |
| Compliance Officer | Verify alignment with applicable legal and regulatory requirements | To be designated by the organization instantiating this repository for a given project |
| User Representative | Escalate incidents and usage feedback | Engineering teams using the skills in production |

See also: [stakeholders.md](../overview/stakeholders.md)
