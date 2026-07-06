# STATE.gitignore-worktrees

## Mission
Add `.claude/worktrees/` to `.gitignore` so a worktree can never again be
accidentally staged as an embedded git repository (gitlink) via a broad
`git add -A` — the exact mistake made and reverted during `feature-archival`.

## Feature type
bug fix (defense-in-depth for an already-reverted mistake)

## Change level
L1 — additive `.gitignore` entry, no behavior change, no schema change.

## Acceptance criteria
- `.claude/worktrees/` is listed in `.gitignore`.
- `git status` from `main` shows no worktree directories as untracked, even
  while a worktree exists under `.claude/worktrees/`.

## Allowed areas
- `.gitignore`
- `STATE.gitignore-worktrees.md`, `TODO.gitignore-worktrees.md`,
  `DECISIONS.gitignore-worktrees.md`

## Forbidden areas
- `.claude/rules/**`, `.claude/templates/**` — explicitly out of scope for
  this session, must not be touched or committed.
- Everything else.

## Blast radius
trivial — one new line in `.gitignore`.

## Execution plan
1. Add `.claude/worktrees/` to `.gitignore`.
2. Verify via `git status` that it's ignored.
3. Merge to `main`, archive this feature.

## Required gates
- `$architect`: not triggered.
- `$security`: not triggered.
- `$adr`: not required — mechanical safeguard, not a durable decision;
  noted in this feature's DECISIONS log instead.
- `$doc`: not required.

## Public contract impact
None.

## Drift / escalation
None anticipated.
