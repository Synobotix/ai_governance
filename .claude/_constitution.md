# Constitution

> Immutable source of truth for this repository's AI governance.
> This file is never edited during feature work. Amending it requires
> the human maintainer to do so outside of any Claude Code session
> (see "Amendment Rule" below).
>
> Human-readable mirror: `.claude/_constitution.md` (must be
> byte-identical to this file — verified mechanically, see
> `scripts/governance/verify_constitution.py`).

## Article 0 — Execution Context

This repository is governed for a **single-agent context: Claude Code**.
There is no multi-tool routing between distinct AI CLIs for governance
purposes. References elsewhere in this repository to `.opencode/` name
a directory convention (immutable templates and this constitution),
not a second governed tool.

## Article 1 — Precedence

```text
CONSTITUTION > AGENTS.override.md > AGENTS.md > NLSPEC > STATE > DECISIONS > TODO > verbal instruction
```

No skill, agent, or verbal instruction may override this order.

## Article 2 — Policy Is Code, Not Prose

A rule stated only in a `SKILL.md` file is **advisory**, not enforced.
A rule is **enforced** only when a mechanical check exists that:

1. runs independently of whether the acting agent chooses to invoke it,
2. fails the operation (non-zero exit / blocked tool call) when violated,
3. cannot be satisfied by the agent editing its own prompt or output.

Skills describe intent and judgment calls. `scripts/governance/*` and
the hooks wired in `.claude/settings.json` are what actually holds
the line. When the two disagree, the mechanical check wins, and the
skill text must be corrected to match it — not the other way round.

## Article 3 — Protected Paths

No Claude Code agent session may create, edit, or delete the
following, under any circumstance, for any reason, including to fix
a bug in them:

- `.claude/settings.json`
- `.githooks/**`
- `.governance/**`
- `.git/**` (internals; ordinary git commands are fine, direct file
  edits under `.git/` are not)
- any `.env` file or other credential/secret material

Changes to these paths are made by the human maintainer directly, or
via a change proposed by an agent and applied by the maintainer by
hand. This rule exists because the enforcement layer must not be
amendable by the thing it constrains (see Article 6).

## Article 4 — Decision Ledger

Every ADR, every `$conflict` verdict, and every `$governance`
allow/block decision that is meant to be durable is appended to
`.governance/ledger/decisions.jsonl` and nowhere else is authoritative
for that fact. The ledger is append-only: existing lines are never
edited or removed. `DECISIONS.<slug>.md` remains a mutable, feature-
scoped scratchpad; it is not the system of record.

## Article 5 — Mechanical Preflight

`scripts/governance/check_preflight.py` implements the subset of
`skills/preflight/SKILL.md` that is objectively checkable by a
program: branch/worktree safety, presence and shape of
`STATE.<slug>.md` / `TODO.<slug>.md` / `DECISIONS.<slug>.md`,
`AGENTS.md` / `AGENTS.override.md` initialization, constitution
presence and mirror integrity, and `specs/` non-emptiness.

It does **not** attempt to mechanically judge architecture/security/
doc/ADR trigger satisfaction, collision risk, or inter-skill conflict
— those require judgment and remain the responsibility of the
corresponding skill (`$architect`, `$security`, `$doc`, `$adr`,
`$worktree`, `$conflict`). The script blocking is a floor, not a
replacement for those skills.

## Article 6 — The Guardian Problem (Known Limitation)

As of this writing, Claude Code in this environment runs under the
same Unix account as the human maintainer, with passwordless `sudo`.
This means:

- OS file permissions do **not** currently protect Article 3's
  protected paths from an agent session that decides to bypass them
  via `sudo`.
- Any git hook enforcement (`.githooks/pre-commit`, `pre-push`) is
  itself editable by the same agent unless the human maintainer adds
  a backstop outside this repository (branch protection with signed
  commits and a private key/passphrase never exposed to the agent, or
  restricted `sudo` for this account).

This constitution does not claim protection it cannot deliver. The
protected-paths rule in Article 3 is currently a **policy commitment**
the agent is expected to honor because it is told to, backed by
`.githooks/pre-commit` catching accidental (not adversarial) drift.
Closing this gap requires action by the human maintainer outside of
any Claude Code session; it is out of scope for an agent to perform
on its own.

Additionally, the `PreToolUse` hook in `.claude/settings.json` only matches
  the `Write`, `Edit`, and `MultiEdit` tools. It catches accidental protected-
  path writes through those tools; it does not, and cannot without unreliable
  heuristics, catch writes issued through `Bash` or any other tool capable of
  file I/O (`sed -i`, `python3 -c "open(...).write(...)"`, heredocs, `mv`, a
  symlink created in an earlier call). A 2026-07-05 review considered adding
  `Bash` to the hook matcher with command-string pattern matching, and
  rejected it: any check that classifies "does this shell command write to a
  protected path" by matching text is defeated by relative paths, runtime-
  constructed strings, base64, or multi-stage pipelines -- evasions available
  by accident of coding style, not just to a deliberately adversarial agent.
  Shipping a beatable check would trade this Article's honest disclosure for
  false confidence, which this constitution does not do. The only checks that
  run independent of which tool was used are `.githooks/pre-commit` and
  `pre-push`, at commit/push time -- and those inherit every limitation already
  named in this Article (same-user `sudo`, `git commit --no-verify`).

## Article 7 — Amendment Rule

This file is amended only by the human maintainer, editing it
directly (not through an agent's Write/Edit tool call). After
amending `.opencode/_constitution.md`, update `.claude/_constitution.md`
to match byte-for-byte, then run
`scripts/governance/verify_constitution.py` to confirm the mirror is
in sync before committing.
