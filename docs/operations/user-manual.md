# User Manual

| Version | Date       | Author | Status |
|---------|------------|--------|--------|
| 0.2     | 2026-07-04 | TBD    | Draft  |

## About this manual

This document is addressed to: **developers/engineers using Claude Code with the skills in
this repository**.

---

## Tutorials: Getting started

### Quick start

1. Make this repository's `skills/` directory available to Claude Code (project-level or
   user-level skills directory).
2. Start a task in Claude Code and describe what you want to do in plain language, or invoke a
   skill explicitly with `/<skill-name>` (e.g. `/triage`, `/governance`).
3. Claude Code matches your request against each skill's `description` frontmatter field and
   loads the best match. At the end of this step, you should see Claude follow the loaded
   skill's instructions rather than improvising.

### First use: running the change pipeline

1. Describe a change you want made. `triage` classifies it and decides the execution flow.
2. `planner` turns the classified request into a `STATE.<slug>.md` contract.
3. `preflight` gates the move into implementation; `coder` implements; `qa` verifies against
   the contract; `review` checks merge readiness; `doc` updates documentation; `release` is the
   final merge/release gate.

---

## How-To: Common tasks

### How to create a new skill

Use [`skill-creator`](../../skills/skill-creator/SKILL.md): it walks through capturing
intent, drafting the `SKILL.md`, writing test prompts, and evaluating trigger accuracy, rather
than hand-writing a skill from scratch.

### How to tell which skill will trigger

There is no dispatch table to consult: triggering is based on how well your request matches
each skill's `description` field. If you're unsure, either invoke the skill explicitly
(`/<skill-name>`) or check `skills/<name>/SKILL.md`'s frontmatter. If two skills' descriptions
overlap, see [troubleshooting.md](troubleshooting.md#wrong-skill-triggers).

### How to resolve a blocked change

If the `governance` skill blocks a change, it reports the invariant impacted and the required
corrective action. See [runbook.md](runbook.md) for the incident procedure if the block looks
unwarranted.

---

## Reference

### Skill categories in this repository

| Category | Skills | Purpose |
|---|---|---|
| Change pipeline | `triage`, `planner`, `preflight`, `coder`, `qa`, `review`, `doc`, `release` | End-to-end flow for an engineering change |
| Cross-cutting | `governance`, `security`, `architect-security`, `adr`, `conflict`, `skeptic`, `worktree` | Guard rails and cross-skill coordination |
| Domain extensions | `cad-skill`, `cad-modeler`, `cad-autopilot`, `gazebo-skill`, `verify-simulation`, `test-robot-behavior`, `create-scenario`, `kicad-skill` | CAD, robotics simulation, PCB design |
| Support | `skill-creator`, `init-context`, `launch-session`, `iterative-loop`, `thought-partner`, `writer`, `grammar-check`, `avoid-ai-writing`, `resources`, `nlspec` | Meta-tooling and writing support |

---

## Explanation: Understanding the system

### Why triggering is description-based, not command-based

Claude Code does not run a fixed dispatcher against these skills; each skill's `description`
frontmatter is matched against the user's request. This means a skill's discoverability is
only as good as its description; see [`skill-creator`](../../skills/skill-creator/SKILL.md)'s
description-optimization step for how this is tuned.

## Reference

- Troubleshooting: [troubleshooting.md](troubleshooting.md)
- Runbook: [runbook.md](runbook.md)
