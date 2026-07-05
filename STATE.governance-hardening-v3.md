# STATE.governance-hardening-v3

## Mission
Fix a critical bug introduced by governance-hardening-v2's own merge (deleting
`.governance/ledger/decisions.jsonl` entirely bypasses the git-anchor
protection just added — reproduced live: `PASS` after `rm`), and close three
structural gaps found in the same follow-up audit: the repeated
`git commit --no-verify` habit for legitimate direct-on-`main` maintainer
actions (used 3 times, confirmed via `git reflog`), the manually-recomputed
`template-manifest.json` hash (3 failed attempts this session before a
correct manual edit), and the missing `.githooks/pre-merge-commit` hook
(confirmed live: the hardening-v2 merge commit ran zero hook checks at all).

## Feature type
structural change (hardens existing governance mechanism; fixes a bug in code
merged in the immediately preceding feature)

## Change level
L2 — behavioral hardening of existing contract surfaces
(`ledger_verify.py`'s exit conditions, `check_preflight.py`'s check set). No
schema break, no new dependency, no deployed runtime affected. T-001 is
security-relevant (closes an actual exploitable gap) but is a narrowing fix,
not a new trust boundary.

## Acceptance criteria
- `ledger_verify.py --mode pre-commit` (and `--mode pre-push`, with upstream
  configured) blocks when the ledger file is missing but existed at the
  anchor ref with entries. The true bootstrap case (never existed at the
  anchor ref either) still passes.
- `check_preflight.py --mode pre-commit` on `main` passes without
  `--no-verify` when every staged file is one of
  `.opencode/_constitution.md`, `.claude/_constitution.md`,
  `.claude/settings.json`, or under `.githooks/`/`.governance/` — and still
  blocks when any staged file is outside that set.
- The same carve-out does **not** apply to `claude-pretool`/
  `claude-posttool` modes under any staged-file condition — an agent's own
  tool calls remain fully blocked on `main`.
- `check_immutable_templates` no longer reads
  `.governance/compliance/template-manifest.json`; it compares each
  immutable template's on-disk content against `git show HEAD:<path>`,
  skipping paths explicitly allowed to differ for the current commit.
- `.githooks/pre-merge-commit` is drafted (not applied) for the maintainer,
  permitting merges to `main` while still running `ledger_verify.py` and
  `verify_constitution.py`.
- An ADR + governance_verdict pair is appended to the ledger.

## Allowed areas
- `scripts/governance/ledger_verify.py`
- `scripts/governance/check_preflight.py`
- `specs/governance-hardening-v3.md`,
  `STATE.governance-hardening-v3.md`, `TODO.governance-hardening-v3.md`,
  `DECISIONS.governance-hardening-v3.md`
- `.governance/ledger/decisions.jsonl` (via `ledger_append.py` only)

## Forbidden areas
- `.opencode/_constitution.md`, `.claude/_constitution.md` (Article 7 —
  human maintainer only)
- `.githooks/**`, `.claude/settings.json`, rest of `.governance/**` (Article
  3 — this session drafts `.githooks/pre-merge-commit`'s content in
  DECISIONS for the maintainer, does not create the file itself)
- `.governance/compliance/template-manifest.json` — becomes unused by this
  change but is not deleted (protected path; maintainer's call)
- `.claude/settings.local.json` — raised as a discussion point to the
  maintainer, not touched by this feature (their local tool-permission
  config, not a repo governance mechanism)
- Any fix for the `Bash`-tool bypass beyond what governance-hardening-v2
  already disclosed in Article 6 — unchanged non-goal
- `.claude/rules/*.md` — out of scope, separate planned review

## Blast radius
localized — two files in `scripts/governance/`, both additive/corrective
(no existing passing case starts failing; the manifest-based check is
replaced by an equivalent-or-stronger git-anchored one, not removed without
replacement).

## Execution plan
1. T-001: Fix `ledger_verify.py`'s deletion bypass (`_resolve_ref_or_exit`
   refactor, checked before the "file missing" early return).
2. T-003: Replace `check_immutable_templates`'s manifest lookup with a
   git-anchored comparison, taking an `allow_diff_for` parameter (implemented
   before T-002 since T-002's carve-out depends on this parameter existing).
3. T-002: Add `is_maintainer_only_path` / `changed_files_for_mode` /
   `is_maintainer_only_main_commit`, wire the carve-out into
   `check_branch_worktree` and `check_immutable_templates` via `run_checks`.
4. T-004: Draft `.githooks/pre-merge-commit` in
   `DECISIONS.governance-hardening-v3.md` for the maintainer.
5. T-005: Append ADR + governance_verdict via `ledger_append.py`.

## Required gates
- `$architect`: triggered (AGENTS.override.md: changes to
  `check_preflight.py`'s check set and ledger verification logic). Satisfied
  by explicit reasoning: T-001 only narrows an existing pass condition
  (closes a gap, doesn't touch previously-correct behavior). T-002/T-003
  together preserve every case that currently correctly blocks or passes on
  feature branches; the only new pass condition (`main` + exact-allowlist
  staged files) is scoped to git-level hooks only, never to Claude Code's own
  `PreToolUse` hook, and does not expand what `Bash` + `--no-verify` already
  permits today (see DECISIONS log for the full reasoning — this is the one
  judgment call in this feature worth a maintainer's independent read, not a
  free pass).
- `$security`: triggered (touches the mechanism that gates protected-path
  commits). Satisfied by the same reasoning as `$architect` above, plus:
  T-001 is a strict tightening (removes a pass case, adds no new one).
- `$adr`: triggered (durable decision: narrowing the main-commit carve-out
  to git-level hooks only, and the git-anchor-over-manifest redesign).
  Satisfied by T-005.
- `$doc`: not required — no user/operator-visible behavior changes beyond
  what `specs/governance-hardening-v3.md` itself documents; no ISO
  AIMS-doc claims are affected by this pass.

## Public contract impact
- `ledger_verify.py`'s `--mode` flag semantics are strictly narrowed (fewer
  cases now PASS; none of the previously-BLOCKED cases change). No CLI flag
  shape change.
- `check_preflight.py`'s CLI contract (`--mode`, `--json`, exit codes)
  unchanged. Its pass/block *decision* for `main`-branch git-hook
  invocations changes for the narrow allowlisted case only.
- `.governance/compliance/template-manifest.json` stops being read; this is
  an internal implementation change, not a contract this repo declared
  public (it was never listed in AGENTS.override.md's Public Contracts
  section — only `check_preflight.py`'s CLI and the ledger entry schema are).

## Drift / escalation
If implementing the carve-out reveals a path that should be maintainer-only
but isn't in Article 3's list (discovered mid-implementation), STOP and
return to planning — silently widening `is_maintainer_only_path` beyond what
Article 3 already names would be inventing a new policy, not implementing
this spec. If the git-anchored immutable-template check produces a false
positive on a case not covered by `allow_diff_for` (e.g. a legitimate
feature-branch scenario nobody anticipated), STOP rather than broadening
`allow_diff_for` reactively.
