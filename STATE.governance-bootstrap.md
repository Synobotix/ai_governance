# STATE.governance-bootstrap

## Mission
Bootstrap the minimum governance scaffolding this repository's own
`preflight` skill requires (constitution, AGENTS.md/override, specs/,
STATE/TODO/DECISIONS), then implement the three mechanical governance
mechanisms agreed in the governance-mvp brainstorm: a mechanical
preflight checker wired into a Claude Code `PreToolUse` hook, an
append-only decision ledger, and a constitution-mirror compliance hash.

## Feature type
Structural change (introduces new governance infrastructure; no existing
production code is modified).

## Change level
L2 — introduces new contract surfaces (hook wiring, ledger schema, script
CLI) but does not touch a deployed runtime; no `$security` trigger beyond
the one already self-declared in `AGENTS.override.md`.

## Acceptance criteria
- See `specs/governance-mvp.md` §10 Definition of Done — all items
  checked before this feature is considered complete.

## Allowed areas
- `.opencode/` (constitution + immutable templates — already created)
- `.claude/_constitution.md`, `.claude/settings.json`
- `.governance/**`
- `.githooks/**`
- `scripts/governance/**`
- `AGENTS.md`, `AGENTS.override.md` (already created/fixed)
- `specs/governance-mvp.md` (already created)
- `STATE.governance-bootstrap.md`, `TODO.governance-bootstrap.md`,
  `DECISIONS.governance-bootstrap.md`

## Forbidden areas
- Any `skills/*/SKILL.md` content (no skill prose is rewritten as part
  of this feature; the mechanical layer is additive, per
  `.opencode/_constitution.md` Article 2).
- `skills/cad-*`, `skills/kicad-*`, `gazebo-skill/` (unrelated scope).

## Blast radius
Localized — new files only, under paths not currently read by any
existing skill's logic (skills are prose read by an LLM, not executed;
adding scripts next to them changes nothing about how they're invoked
today). The one behavior change is that `.claude/settings.json` will, for
the first time, actually block certain tool calls.

## Execution plan
1. Bootstrap governance scaffolding (constitution, AGENTS.override.md,
   specs/, STATE/TODO/DECISIONS) — in progress, this file.
2. Implement `scripts/governance/check_preflight.py`.
3. Wire `.claude/settings.json` `PreToolUse` hook.
4. Implement `.governance/ledger/` + `ledger_append.py` + `ledger_verify.py`.
5. Implement `verify_constitution.py` + `.githooks/pre-commit` + `pre-push`
   + set `core.hooksPath`.
6. Manual end-to-end test per Definition of Done, then merge.

## Required gates
- `$architect`: not triggered — no module boundary or schema shared with
  existing skills is changed, only new, additive files.
- `$security`: self-triggered per `AGENTS.override.md` (hook/`sudo`/git-hook
  related changes) — satisfied by the explicit, documented limitation in
  `.opencode/_constitution.md` Article 6 rather than a separate security
  review pass, since the security question ("can this be bypassed") is
  the subject of the spec itself, not a residual risk being waived.
- `$doc`: not required — no user-visible/operator-visible behavior exists
  yet outside this repository itself.
- `$adr`: not required for the bootstrap scaffolding; an ADR entry will be
  appended to the ledger for the "policy-as-code over policy-as-prompt"
  decision once the ledger exists (dogfooding — see TODO).

## Public contract impact
Introduces the public contracts listed in `AGENTS.override.md` (CLI flags
of `check_preflight.py`, ledger entry schema, hook wiring shape). No
existing contract is changed.

## Drift / escalation
If implementing the hook reveals that `PreToolUse` cannot actually block
based on file path (Claude Code hook capability changes), or if the
mechanical checks turn out to require semantic judgment not expressible
as a deterministic script, STOP and return to `$planner` — this STATE's
premise (a purely mechanical floor is achievable) would be invalidated.
