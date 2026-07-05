# NLSpec: Governance Hardening v3 — Ledger Deletion Fix, Main Carve-Out, Git-Anchored Manifest

## 1. Overview and Goals

Job story: a second `/octo:brainstorm` pass audited the governance-hardening-v2
merge itself (four independent LLM/Claude passes) and found one critical bug
introduced by that merge, plus three structural gaps in the manual maintainer
workflow it left behind. This spec fixes all four.

Goals:
- **Critical**: `ledger_verify.py` currently exits `PASS: ledger does not exist
  yet (0 entries)` whenever the ledger file is absent, *before* checking
  whether it existed at the git anchor ref. Deleting the ledger entirely
  (`rm .governance/ledger/decisions.jsonl`) silently defeats the git-anchor
  protection added in governance-hardening-v2. Reproduced live: confirmed
  `PASS` after deletion, on the merged `main` code.
- Replace the repeated `git commit --no-verify` habit for legitimate direct-
  on-`main` maintainer actions (used 3 times in the hardening-v2 session,
  confirmed via `git reflog`) with a narrow, mechanical carve-out: a
  pre-commit/pre-push check permits a commit on `main` only when every staged
  (or pushed) file is one of the paths Article 3 already names as
  maintainer-only (`.opencode/_constitution.md`, `.claude/_constitution.md`,
  `.claude/settings.json`, anything under `.githooks/` or `.governance/`).
- Eliminate `.governance/compliance/template-manifest.json`'s manually-
  recomputed hash (proven error-prone this session: 3 failed attempts before
  a correct manual edit) by anchoring the immutable-template check against
  `git show HEAD:<path>` instead of a separately-maintained hash file.
- Close the `.githooks/pre-merge-commit` gap: git falls back to `pre-commit`
  for merge commits only when `pre-merge-commit` doesn't exist, and the
  fallback blocks on `main` with no exception, forcing `--no-verify` for
  every future merge (confirmed live: the governance-hardening-v2 merge
  commit ran zero hook checks). A dedicated `pre-merge-commit` hook that
  permits `main` but still verifies ledger + constitution integrity closes
  this without touching `check_preflight.py`'s general branch policy.

Non-goals (explicitly out of scope for this spec):
- Fixing the `Bash`-tool bypass — unchanged position from
  `specs/governance-hardening-v2.md`: a heuristic is worse than honest
  disclosure. The main-commit carve-out below does not expand what's already
  possible via `Bash` + `git commit --no-verify` today; it only removes the
  need for that flag in the one narrow, already-legitimate case, and is
  documented as such (see `DECISIONS.governance-hardening-v3.md`).
- `.claude/settings.local.json` permissions (`Bash(rm *)` etc.) — this is the
  maintainer's own local tool-permission configuration, not a governance
  mechanism of this repository; raised to the maintainer as a discussion
  point, not touched by this feature.
- Deleting `.governance/compliance/template-manifest.json` — it becomes
  unused by this change but `.governance/**` is an Article-3 protected path;
  removing it (if desired) is the maintainer's call, not this feature's.

## 2. Interfaces and Contracts

### `scripts/governance/ledger_verify.py`

`main()` is restructured so the git-anchor ref is resolved once, up front
(`_resolve_ref_or_exit`), and used in **both** branches of the
"does the ledger file exist" check — previously the anchor was only
consulted when the file existed. When the file is missing: if a ref was
resolved and the ledger existed at that ref with at least one non-empty
line, `BLOCKED` ("deleted after being committed"); otherwise (true bootstrap
case — never existed) `PASS: ledger does not exist yet`. No change to the
`--mode` flag's contract or exit-code semantics for any case that already
passed correctly.

### `scripts/governance/check_preflight.py`

- New `is_maintainer_only_path(rel_path)`: true iff `rel_path` is
  `.opencode/_constitution.md`, `.claude/_constitution.md`,
  `.claude/settings.json`, or starts with `.githooks/` or `.governance/` —
  exactly Article 3's protected-paths set, expressed once and reused.
- New `changed_files_for_mode(root, mode)`: for `pre-commit`, `git diff
  --cached --name-only`; for `pre-push`, `git diff --name-only
  @{upstream}...HEAD` (returns `None`, not an empty list, if git errors or no
  upstream — `None` must never be treated as "no files changed").
- New `is_maintainer_only_main_commit(root, mode)`: `True` only if
  `changed_files_for_mode` returns a **non-empty** list and every entry
  satisfies `is_maintainer_only_path`. Ambiguous or empty → `False`. Never
  grants the exception on uncertainty.
- `check_branch_worktree` gains this exception **only** when `mode in
  ("pre-commit", "pre-push")` and branch is `main` — never for
  `claude-pretool`/`claude-posttool`, so a Claude Code session's own tool
  calls remain fully blocked on `main` regardless of what's staged (an agent
  cannot use this carve-out through the `PreToolUse` hook; it only applies to
  the git-level hooks that fire on an actual `git commit`/`git push`,
  human-issued or not).
- `check_immutable_templates(root, allow_diff_for=frozenset())` replaces its
  manifest-file comparison with `git show HEAD:<rel>` (binary-safe, no
  `text=True` translation) compared against the on-disk file's hash. A path
  in `allow_diff_for` is skipped entirely — used only to exempt
  `.opencode/_constitution.md` for the exact commit that legitimately amends
  it. Bootstrap case (nothing committed at `HEAD` yet) is a silent skip, same
  as the old manifest's "no baseline recorded" skip.
- `run_checks` computes `is_maintainer_only_main_commit` once and threads it
  through to both `check_branch_worktree`'s exception and
  `check_immutable_templates`'s `allow_diff_for`.
- `.governance/compliance/template-manifest.json` is no longer read anywhere.
  The file is left in place (this feature cannot delete a `.governance/**`
  path); it becomes inert.

### `.githooks/pre-merge-commit` (new file, drafted for the maintainer)

```sh
#!/usr/bin/env sh
set -eu
repo_root="$(git rev-parse --show-toplevel)"
python3 "$repo_root/scripts/governance/ledger_verify.py" --mode pre-commit
python3 "$repo_root/scripts/governance/verify_constitution.py"
```

Deliberately does **not** call `check_preflight.py` at all — merges into
`main` are the expected final step of this repo's own workflow, not a policy
violation, so there is nothing to gate on branch identity here. It still
protects the two things a merge could silently corrupt: the ledger and the
constitution mirror.

## 3. Validation

- Reproduce the ledger-deletion bypass on the *unfixed* code (done, see
  Overview), confirm it's blocked after the fix.
- Simulate a `pre-commit`-mode commit staging only
  `.opencode/_constitution.md` + `.claude/_constitution.md` on `main`:
  must pass the branch check and the immutable-template check.
- Simulate the same staging a mix (allowlisted path + one unrelated file):
  must still block.
- Simulate `.githooks/pre-commit` tampering via `Bash` while on a feature
  branch (not `main`): the carve-out must not apply (only fires for
  `mode in (pre-commit, pre-push)` and `branch == main`; a `claude-pretool`
  check on a feature branch never reaches this code path).

## 4. Definition of Done

- [ ] T-001: `ledger_verify.py` blocks ledger deletion when the file existed
      at the anchor ref; bootstrap case (never existed) still passes.
- [ ] T-002/T-003: `check_preflight.py`'s main-commit carve-out and
      git-anchored immutable-template check implemented and manually
      verified against the scenarios in §3.
- [ ] T-004: `.githooks/pre-merge-commit` drafted for the maintainer (not
      applied — Article 3 protected path).
- [ ] T-005: ADR + governance_verdict appended to the ledger.
