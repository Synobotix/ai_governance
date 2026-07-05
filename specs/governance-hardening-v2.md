# NLSpec: Governance Hardening v2 — Scoping Fix, Ledger Anchoring, ISO Doc Sync

## 1. Overview and Goals

Job story: a `/octo:brainstorm` session (2026-07-05) audited the governance-bootstrap
feature (`specs/governance-mvp.md`) for blind spots, cross-checked findings across
three independent LLM passes (Codex, OpenCode, Claude), and verified each finding
against the actual source. Four findings survived verification and are worth fixing
now; a fifth (the Bash-tool bypass) was deliberately *not* fixed with a heuristic,
because the heuristic would be beatable and would trade honest disclosure for false
confidence — see `DECISIONS.governance-hardening-v2.md` for the reasoning. A sixth
issue (a bootstrap deadlock in `check_preflight.py` itself) was discovered live
while starting this feature and is fixed alongside the first.

Goals:
- Fix `check_preflight.py` so its six repo-scoped checks don't fire on writes to
  files outside this repository (discovered live: a scratchpad write to `/tmp/...`
  was blocked purely because the current branch was `main`).
- Fix the same script's inability to bootstrap a new feature's own
  STATE/TODO/DECISIONS files (it blocks the Write that would create them).
- Make the decision ledger's tamper-evidence anchored against git history, not just
  internally self-consistent, so a truncate-and-rebuild attack is detectable.
- Bring `.githooks/pre-push` to parity with `.githooks/pre-commit` (it currently
  skips `ledger_verify.py` and `verify_constitution.py`).
- Sync `docs/ai-management/controls.md` and `risk-and-impact.md` (the pre-existing
  ISO/IEC 42001 AIMS documentation) with what the mechanical layer actually
  enforces, since they were written before `scripts/governance/*` existed and were
  never reconciled with it.
- Close the AGENTS.md Doc-trigger gap that let that drift happen undetected: there
  was no trigger clause for "a new artifact was added that a separate, pre-existing
  document now makes claims about."

Non-goals (explicitly out of scope for this spec):
- Fixing the Bash-tool bypass itself. Analysis concluded that a command-string
  heuristic is beatable by trivial evasions (relative paths, runtime-constructed
  strings, base64, symlinks) and would make the constitution's Article 6
  disclosure *less* honest, not more protected. The correct fix is stronger
  disclosure language in Article 6 — drafted here, applied by the human maintainer
  per Article 7 (agents cannot edit the constitution).
- Closing the guardian problem (same-user passwordless sudo) — unchanged from
  `specs/governance-mvp.md`'s non-goals; still the maintainer's responsibility
  outside any agent session.
- `.claude/rules/*.md` — explicitly out of scope, a separate planned review.

## 2. Interfaces and Contracts

### `scripts/governance/check_preflight.py`

`run_checks(root, target_file=None)` gains a repo-membership pre-check: if
`target_file` resolves (after symlink/`..` resolution) strictly outside `root`, the
six repo-scoped checks (`check_branch_worktree`, `check_agents_md`,
`check_constitution`, `check_specs`, `check_immutable_templates`,
`check_state_todo_decisions`) are skipped; `check_protected_path` is unaffected (it
already has this behavior). An unresolvable/`None` target keeps today's behavior
(fully gated) — a deliberate fail-closed choice for the ambiguous case.

Separately, `check_state_todo_decisions` gains a carve-out: if `target_file`'s
resolved path exactly equals `STATE.<slug>.md`, `TODO.<slug>.md`, or
`DECISIONS.<slug>.md` for the branch's own slug, and that file does not yet exist,
the specific "missing" error for *that* file is suppressed (the Write creating it
is the intended unblocking action) — the other two files' existence is still
checked normally, and TODO's "exactly one current task" shape check still applies
once TODO exists.

CLI contract (`--mode`, `--json`, exit codes) is unchanged.

### `scripts/governance/ledger_verify.py`

Adds `verify_against_git(root, ledger_path, ref)`: fetches
`git show <ref>:.governance/ledger/decisions.jsonl`, and requires the working-tree
ledger to be a strict superset (identical prefix, only new trailing lines) of that
content. Runs *alongside* the existing hash-chain check, not instead of it.

- `--mode pre-commit`: anchor ref is `HEAD`.
- `--mode pre-push`: anchor ref is `@{upstream}`. Using `HEAD` here would miss a
  chain of local commits where an earlier one appends a legitimate entry and a
  later one truncates — `HEAD` *is* the tampered state at that point. If no
  upstream is configured, fail closed with an explicit message; do not skip.
- If the ledger path did not exist at the anchor ref (bootstrapping — first commit
  that introduces the ledger), skip the git-anchor check and fall through to
  chain-only verification.
- No exception for rebase/amend: Article 4 already states the ledger is append-only
  with no edits or removals by anyone, including the maintainer. A bad entry is
  corrected by appending a superseding entry (the existing `supersedes` field), not
  by rewriting history.

`ledger_verify.py` gains an optional `--mode {pre-commit,pre-push}` flag to select
the anchor ref; omitting it preserves today's chain-only behavior for any other
caller.

### `.githooks/pre-push`

Adds `ledger_verify.py --mode pre-push` and `verify_constitution.py` after the
existing `check_preflight.py --mode pre-push` call, matching `.githooks/pre-commit`.

### `docs/ai-management/controls.md`

Adds an `Enforcement` column (`Mechanical` / `Prose (advisory)` / `Human` / `Mixed`)
to the Annex A table. Control A.9.4 (Human oversight) status changes from
`Applicable` to `Partially applicable`, matching what `check_preflight.py` actually
verifies vs. what remains prose-only judgment. A.2.1's Implementation column stops
citing `.claude/_constitution.md` as canonical without qualifying it as the mirror
(Article 7 names `.opencode/_constitution.md` as the amended source).

### `docs/ai-management/risk-and-impact.md`

AI-R-002 (governance bypass) rating and mitigation text are rewritten to cite
Article 6 directly and name the still-open gaps (Bash-routed writes, `git commit
--no-verify`, same-user passwordless sudo) instead of citing the `governance`
skill's prose blocking conditions as a mitigating control.

### `AGENTS.md`

Adds one new row to the Doc trigger definitions: a new artifact is added that
invalidates or is mischaracterized by a *separate, pre-existing* document (as
opposed to the existing trigger, which only covers the changing system's own
visible behavior).

## 3. Validation

- Manual repro of the scoping bug (Write to a path outside repo root while on
  `main`) must no longer block, after T-001.
- Manual repro of the STATE/TODO/DECISIONS bootstrap deadlock (Write to a
  not-yet-existing `STATE.<new-slug>.md`) must no longer block, after T-001/T-007.
- Manual repro of the ledger truncate-and-rebuild attack must be caught by
  `ledger_verify.py --mode pre-push` after T-002, and `.githooks/pre-push` must
  actually invoke it.
- `docs/ai-management/controls.md` and `risk-and-impact.md` must not reference
  `.claude/_constitution.md` as canonical without qualification, and AI-R-002 must
  name the currently-open gaps explicitly, after T-003.

## 4. Definition of Done

- [ ] T-001/T-007: `check_preflight.py` scoping fix + bootstrap-deadlock fix
      implemented and manually verified.
- [ ] T-002: `ledger_verify.py` git-anchor check implemented; `.githooks/pre-push`
      updated; manually verified against a simulated truncation.
- [ ] T-003: `controls.md` + `risk-and-impact.md` updated.
- [ ] T-004: `AGENTS.md` Doc trigger clause added.
- [ ] T-005: ADR + governance_verdict ledger entries appended.
- [ ] T-006: Article 6 disclosure text drafted for the human maintainer (not
      applied — constitution files are not agent-editable per Article 7).
