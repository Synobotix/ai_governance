# AI Governance: ISO 42001

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

Overview of the AI Management System (AIMS) conforming to ISO/IEC 42001:2023.

---

## Scope of this section

ISO/IEC 42001:2023 is the first international management-system standard specifically dedicated to AI. It defines the requirements for establishing, implementing, maintaining, and continually improving an AIMS within an organization.

This section documents the AIMS implementation for the AI system covered by this repository:
the Claude Code skills framework (`skills/`), a set of orchestrated LLM agents
(`triage` → `planner` → `preflight` → `coder` → `qa` → `review` → `doc` → `release`, with
`governance`, `security`, `architect-security`, `adr`, `conflict`, `skeptic`, `worktree` as
cross-cutting skills, and domain extensions for CAD/robotics/PCB via `cad-skill`,
`gazebo-skill`, `kicad-skill`) that assists engineering change delivery under explicit human
control. It is organized according to the standard's clauses.

> Documents in this section sometimes link to documents in other sections (`overview/`,
> `safety-compliance/`, `requirements/`, `verification/`, `project/`, `meta/`) that do not yet
> exist in this instantiation of the repository. These links are kept as the expected format
> (per the convention already used in
> [architecture/system-architecture.md](../architecture/system-architecture.md) and
> [operations/troubleshooting.md](../operations/troubleshooting.md)) rather than removed.

## Clause → Document Mapping

| ISO 42001 Clause | Title | Document |
|---|---|---|
| 4 | Context of the organization | [context-and-scope.md](context-and-scope.md) |
| 5 | Leadership and AI policy | [leadership-and-policy.md](leadership-and-policy.md) |
| 6.1 | Risk and impact assessment | [risk-and-impact.md](risk-and-impact.md) |
| 6.2 | AI objectives | [ai-objectives.md](ai-objectives.md) |
| 7 | Support (resources, competence, communication) | [support.md](support.md) |
| 8 | Operations and AI system lifecycle | [ai-lifecycle.md](ai-lifecycle.md) |
| 8.6 | AI supplier management | [supplier-management.md](supplier-management.md) |
| 9 + 10 | Performance evaluation and improvement | [performance-and-improvement.md](performance-and-improvement.md) |
| Annex A | Reference controls | [controls.md](controls.md) |

## Key concepts

**AIMS** (AI Management System): a structured system of policies, processes, and controls for developing and using AI responsibly.

**AI system**: any system that, from defined objectives, produces outputs (predictions, recommendations, decisions) influencing real or virtual environments.

**Intended use / foreseeable misuse**: the standard requires explicitly documenting both what the system is designed for and reasonably foreseeable deviant uses.

**AI impact**: consequences for individuals, groups, and society, positive or negative, direct or indirect.

## Relationship to other sections

- AI risks → complements [hazard-analysis.md](../safety-compliance/hazard-analysis.md)
- AI security → complements [security.md](../safety-compliance/security.md)
- AI system requirements → traced in [system-requirements.md](../requirements/system-requirements.md)
- AI architecture decisions → traced in [architecture/decisions/](../architecture/decisions/ADR-0001-template.md)
