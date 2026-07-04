# AGENTS.override.md

> Project-specific configuration for this repository. Read together with
> `AGENTS.md` (organization-level defaults and routing) and
> `.opencode/_constitution.md` (supreme law). This file fills the
> project-specific sections that `AGENTS.md` delegates here: Identity,
> Architecture Triggers, Security Triggers, System Invariants, Forbidden
> Areas, Runtime Contract, Public Contracts.

## Identity

This repository is a collection of Claude Code skills (`skills/*/SKILL.md`)
that together form an AI governance system for Claude agents: it defines
how agents plan, gate, implement, review, and record decisions, with the
goal of making governance mechanically enforced rather than merely
documented in prompts. It also carries unrelated hardware-design skill
content (`skills/cad-*`, `skills/kicad-*`, `gazebo-skill/`) inherited from
this repo's prior scope — those are out of scope for the governance work
and are not touched by it.

- Primary users: a single maintainer working with Claude Code, no other
  AI CLI is part of the governed workflow (see
  `.opencode/_constitution.md` Article 0).
- No production runtime, no deployed service: this repository's "product"
  is its own governance process and the skill/script files that implement
  it.

## Architecture Triggers (project-specific, in addition to AGENTS.md)

- Any change to `skills/preflight/SKILL.md`, `skills/governance/SKILL.md`,
  `skills/conflict/SKILL.md`, or `skills/adr/SKILL.md` (the skills that
  define enforcement semantics) requires `$architect`.
- Any change to the ledger schema (`.governance/ledger/decisions.jsonl`
  entry shape) or to `scripts/governance/check_preflight.py`'s check set
  requires `$architect`.

## Security Triggers (project-specific, in addition to AGENTS.md)

- Any change touching `sudo` configuration, `.githooks/*`, or
  `.claude/settings.json`'s `hooks` key requires `$security`.
- Any change to `scripts/governance/verify_constitution.py` or the
  compliance manifest requires `$security` (this is the mechanism meant
  to detect governance drift; a bug here is a security regression).

## System Invariants (project-specific, in addition to AGENTS.md)

| ID | Invariant |
| --- | --- |
| I-04 | `.governance/ledger/decisions.jsonl` is append-only; no line is ever edited or deleted once written |
| I-05 | `.opencode/_constitution.md` and `.claude/_constitution.md` are byte-identical at all times |
| I-06 | No Claude Code agent session edits its own enforcement config (see Forbidden Areas below and Article 3/6 of the constitution) |

## Forbidden Areas (project-specific, in addition to AGENTS.md)

No agent session may create, edit, or delete:

- `.claude/settings.json`
- `.githooks/**`
- `.governance/**`
- `.git/**` (direct file edits; ordinary git commands through the CLI are fine)
- any `.env` file or other credential/secret material

These are enforced today as a policy commitment only (see
`.opencode/_constitution.md` Article 6 — the guardian problem is not
fully closed in this environment: passwordless `sudo` and no sandbox
separation mean nothing stops an agent that ignores this rule). Closing
that gap is the maintainer's responsibility, outside of any agent
session.

## Runtime Contract

- Execution agent: Claude Code (Sonnet 5 at the time of writing), no
  sandboxed or separate-user execution — the agent runs as the same Unix
  account as the maintainer, with passwordless `sudo` available.
- No CI is currently configured for this repository; `.githooks/pre-commit`
  and `pre-push` (once installed via `git config core.hooksPath
  .githooks`) are the only automated checks that run today.
- Scripts under `scripts/governance/` require Python 3 (stdlib only, no
  third-party dependencies) so they run without an install step.

## Public Contracts

The following are the stable, externally-relied-upon surfaces of this
repository's governance system. Changes to any of them are a contract
change per `AGENTS.md`'s Architecture Triggers ("Public API or CLI
contract changes") and require `$architect` + `$doc`:

- `scripts/governance/check_preflight.py` CLI: `--mode
  {pre-commit,pre-push,ci,claude-pretool,claude-posttool}` and `--json`
  flags, and its exit code contract (0 = pass, non-zero = block).
- `.governance/ledger/decisions.jsonl` entry schema (see
  `.opencode/_constitution.md` Article 4).
- `.claude/settings.json` hook wiring (matcher patterns and commands
  under `hooks.PreToolUse`).
- SKILL.md frontmatter shape (`name`, `description`) that Claude Code's
  skill loader depends on for every skill under `skills/*/`.
