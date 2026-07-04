# System Architecture

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

## 1. Context view (Context Diagram)

This repository (`skills/`) is a library of Claude Code *skills*: Markdown files
(`skills/*/SKILL.md`) with a YAML frontmatter (`name`, `description`, optionally `trigger`)
and natural-language instructions. There is no compiled artifact, no client/server split, and
no third-party system integrated directly by this repository. Claude Code (the host runtime,
external to this repo) discovers and loads these skills, and matches a user request against
each skill's `description` to decide which one to invoke.

```mermaid
C4Context
  title System context: Claude Code skills library
  Person(user, "Developer / Engineer", "Works inside a Claude Code session, invokes skills explicitly or implicitly")
  System(cc, "Claude Code", "Host runtime: discovers SKILL.md files, triggers a skill, executes its instructions with tool access")
  System(repo, "skills/ repository", "Library of SKILL.md instruction files; no executable code, no persisted state")
  System_Ext(claude, "Claude model (Anthropic)", "LLM backing Claude Code itself, not called directly by this repository")
  Rel(user, cc, "issues requests, approves/denies tool calls")
  Rel(cc, repo, "reads SKILL.md files, matches description to trigger a skill")
  Rel(cc, claude, "model inference for the session")
```

No other external system exists in this repository; none is invented here.

## 2. System decomposition (Block Diagram)

| Group | Role | Skills | Responsible team |
|---|---|---|---|
| Change-orchestration pipeline | Carries an engineering change from request to merge under explicit human gates | `triage`, `planner`, `preflight`, `coder`, `qa`, `review`, `doc`, `release` | Skill maintainers |
| Cross-cutting governance | Protects invariants, contracts, and structural decisions across the pipeline | `governance`, `security`, `architect-security`, `adr`, `conflict`, `skeptic`, `worktree` | Skill maintainers |
| Domain extensions | Adds domain-specific verification/authoring on top of the pipeline | `cad-skill`, `cad-modeler`, `cad-autopilot` (CAD); `gazebo-skill`, `verify-simulation`, `test-robot-behavior`, `create-scenario` (robotics simulation); `kicad-skill` (PCB design) | Skill maintainers |
| Authoring & meta support | Creates, tunes, and documents skills themselves | `skill-creator`, `init-context`, `launch-session`, `iterative-loop`, `thought-partner`, `writer`, `grammar-check`, `avoid-ai-writing`, `resources`, `review`, `nlspec` | Skill maintainers |

No SW/HW/Mixed distinction applies: every subsystem here is a set of Markdown instruction
files, not executable software or hardware.

## 3. Requirements allocation

No formal `SYS-*` requirements exist for this repository; requirements engineering in the
classic sense (allocated, traced IDs) has not been applied to a prompt/instruction library.
Table intentionally left empty rather than filled with fabricated IDs.

| SYS requirement | Allocated subsystem | Allocation note |
|-----------------|---------------------|-----------------|
| N/A | N/A | Not applicable, no SYS-* requirements exist for this repository |

## 4. Operating modes

Not applicable. Each skill is invoked independently, with no shared runtime state between
invocations beyond artifacts a skill explicitly writes (e.g. `STATE.<slug>.md`, ADRs). There
is no process to be Nominal/Degraded/Safe: a skill either is or isn't loaded/triggered for a
given request.

## 5. Major system interfaces

| Interface | Between | Type | Referenced ICD |
|-----------|-------------------|---------------|------------------------|
| IF-001 | Skill ↔ Claude Code | `SKILL.md` frontmatter contract (`name`, `description`, optional `trigger`) matched against the user request to decide which skill to load | This document; no separate ICD exists |
| IF-002 | Orchestration skills (`triage`→`planner`→`preflight`→`coder`→`qa`→`review`→`release`) | `STATE.<slug>.md` contract carrying scope, level, gates, and constraints for one change through the pipeline | Not yet formally specified; referenced by skill instructions (e.g. `skills/planner/SKILL.md`, `skills/preflight/SKILL.md`) |
| IF-003 | `governance` skill ↔ repository | `.claude/_constitution.md`, referenced by `skills/governance/SKILL.md` as the canonical governance source | **Gap**: this file does not exist in the repository today (only `.claude/settings.local.json` is present); `governance` itself accounts for this case ("If missing, BLOCK and instruct to create from `.opencode/_constitution.md`", which also does not exist yet) |

## 6. Architecture decisions (ADR)

`docs/architecture/decisions/` exists but is currently empty: no ADR has been produced for
this repository yet. The `adr` skill (`skills/adr/SKILL.md`) is the mechanism for recording
one when a durable structural, contract, or invariant-affecting decision is made. No example
ADR is fabricated here.

## Reference

- AI governance / AIMS: [../ai-management/index.md](../ai-management/index.md)
- Operations: [../operations/](../operations/)
