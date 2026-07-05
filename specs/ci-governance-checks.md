# NLSpec: CI Governance Checks

## 1. Overview and Goals

Job story: this repo's mechanical governance layer (`scripts/governance/*.py`)
only runs today via a Claude-Code-local `PreToolUse` hook and local
`.githooks/*` — both are, by the constitution's own Article 6 disclosure,
running under the same trust boundary as the agent they're meant to
constrain (same Unix user, no sandbox). A CI job running on a server the
agent doesn't control is one of the concrete steps Article 6 names as
actually closing that gap (alongside removing passwordless `sudo`,
sandboxing, and signed commits with branch protection — the rest of that
list is the maintainer's action outside any Claude Code session, unchanged
by this feature).

Goal: a GitHub Actions workflow that independently re-verifies the ledger's
integrity and the constitution mirror on every push and pull request
targeting `main`.

Non-goals:
- Wiring `check_preflight.py --mode ci`. Its branch/worktree checks
  (`check_branch_worktree`, via `is_linked_worktree` — `.git` is a file only
  for a *linked* worktree; every CI checkout is a primary checkout, so
  `.git` is always a directory there) assume a local developer working in a
  dedicated worktree. Every CI run would fail that check regardless of
  whether anything is actually wrong, training the maintainer to ignore CI
  failures — the opposite of what a CI gate is for. Fixing `check_preflight.py`
  to have a CI-appropriate branch/worktree policy is a separate feature, not
  bundled into this one.
- Branch protection configuration itself (requiring this workflow to pass
  before merge) — that's a repository-settings action on whichever remote
  host is used (GitHub/GitLab), the maintainer's action outside this spec's
  file-based scope, done once a remote exists.
- This sandbox currently has no remote configured (`git remote -v` is
  empty). This workflow file is prepared and ready; it will not actually
  execute anywhere until the maintainer pushes to a real GitHub remote.

## 2. Interfaces and Contracts

### `scripts/governance/ledger_verify.py` — new `--ref` option

Independent of `--mode`: an explicit git ref to anchor against, bypassing
`--mode`'s `HEAD`/`@{upstream}` selection entirely. Needed because neither
ambient ref carries the right meaning in a CI runner: `HEAD` in a fresh CI
checkout equals the working tree by construction (the anchor check would be
a trivial no-op), and `@{upstream}` tracking isn't reliably configured on a
CI checkout of a specific ref. `--ref` and `--mode` are mutually exclusive;
passing both is a usage error (`argparse` mutually exclusive group).
`--ref <anything>` skips the pre-push-specific "no upstream configured"
fail-closed check entirely (that check only applies to `--mode pre-push`'s
own ref-resolution path) — an explicit `--ref` is by definition already
resolved by the caller.

### `.github/workflows/governance.yml` (new — not a protected path)

Triggers: `push` to `main`, `pull_request` targeting `main`.

```yaml
name: governance
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - run: python3 scripts/governance/verify_constitution.py
      - run: python3 scripts/governance/ledger_verify.py
      - run: python3 scripts/governance/audit_verify.py
      - name: Anchor ledger against PR base (pull_request only)
        if: github.event_name == 'pull_request'
        run: |
          git fetch origin "${{ github.base_ref }}" --depth=1
          python3 scripts/governance/ledger_verify.py --ref "origin/${{ github.base_ref }}"
```

The base-branch anchor step only runs for `pull_request` events, where
`github.base_ref` (the PR's target branch) is meaningful; a `push` event
(post-merge on `main`) has no comparably meaningful "other" ref to anchor
against within this workflow's scope, and is covered by the plain
chain-only `ledger_verify.py` call that always runs.

## 3. Validation

- `ledger_verify.py --ref HEAD` (using the always-valid `HEAD` ref as a
  stand-in for testing `--ref` without a real remote) behaves like
  `--mode pre-commit` for an intact chain, and like it for a
  simulated-tampering case.
- `ledger_verify.py --mode pre-commit --ref HEAD` (both flags) is rejected
  as a usage error.
- The workflow YAML parses as valid YAML (checked locally; cannot execute
  it end-to-end without a real GitHub remote — disclosed, not glossed over).

## 4. Definition of Done

- [ ] T-001: `--ref` added to `ledger_verify.py`, manually verified.
- [ ] T-002: `.github/workflows/governance.yml` written, YAML-validated
      locally.
- [ ] T-003: ADR + governance_verdict appended, explicitly recording why
      `check_preflight.py --mode ci` was not used.
