# DECISIONS.ci-governance-checks

This file is a mutable, feature-scoped scratchpad of decisions made while
implementing this feature. It is not the system of record for durable
decisions — those belong in the ADR-backed decision ledger
(`.governance/ledger/decisions.jsonl`, see `.opencode/_constitution.md`
Article 4). Use this file for local, feature-lifetime notes only.

## Log

- 2026-07-05 — Mid-feature: `git commit` started failing with a GPG
  pinentry error (`Inappropriate ioctl for device`) — the maintainer had
  configured `commit.gpgsign=true` between the previous feature and this
  one, and this Bash environment has no TTY for the passphrase prompt.
  Flagged directly to the user, including the concern that if the signing
  key lives on this same machine, signing doesn't actually close the
  Article 6 guardian-problem gap it's meant to (the agent could sign too,
  if the passphrase were ever cached). User explicitly authorized
  `--no-gpg-sign` for this session's remaining commits. Commits in this
  feature after this note use `--no-gpg-sign` with explicit authorization,
  per the standing rule to never bypass signing without being asked.

- 2026-07-05 — Verified `.github/workflows/governance.yml` parses as valid
  YAML via PyYAML. Noted, not fixed: PyYAML decodes the unquoted `on:` key
  as boolean `True` (a well-known YAML 1.1 quirk) rather than the string
  `"on"`. This is benign for GitHub Actions specifically — every real-world
  workflow file uses this exact unquoted syntax, and GitHub's own workflow
  parser handles it correctly as the trigger key. Not changed to `"on":`
  (quoted) since that would be non-standard relative to every published
  GitHub Actions example.

- 2026-07-05 — Origin: the user asked to wire CI as one of the concrete
  steps toward closing the guardian problem (Article 6), after two rounds
  of `/octo:brainstorm` hardening passes on the local mechanical layer.

- 2026-07-05 — Deliberately did NOT wire `check_preflight.py --mode ci`.
  `check_branch_worktree` calls `lib.is_linked_worktree(root)`, which checks
  whether `.git` is a file (linked worktree) or directory (primary
  checkout). Every CI checkout (via `actions/checkout` or equivalent) is a
  primary checkout — `.git` is always a directory there — so this check
  would report "not running inside a dedicated worktree" on literally every
  CI run, regardless of whether anything is actually wrong. Wiring a check
  that always fails for reasons unrelated to the actual question trains the
  maintainer to ignore CI failures, which is a governance anti-pattern this
  whole hardening effort has been fighting (see governance-hardening-v2's
  finding about "detection that isn't honest about what it detects").
  Redesigning `check_preflight.py` for a CI-appropriate branch/worktree
  policy is real, separate scope — not bundled into "wire CI" opportunistically.

- 2026-07-05 — Added `--ref` to `ledger_verify.py` as independent of
  `--mode`, rather than adding a third `--mode ci` value. Reasoning: `--mode`
  encodes "which ambient ref means what" (HEAD for pre-commit, @{upstream}
  for pre-push) — a CI runner has neither ambient ref reliably meaning the
  right thing (HEAD in a fresh checkout trivially equals the working tree;
  @{upstream} tracking isn't reliably configured on a CI checkout of a
  specific ref/PR). An explicit `--ref` sidesteps guessing at what CI's
  ambient state means and lets the workflow pass exactly the ref that
  matters (the PR's base branch).

- 2026-07-05 — This feature cannot be end-to-end tested: this sandbox has no
  remote configured (`git remote -v` is empty). The workflow YAML is
  written and locally validated for syntax, but has never actually run on a
  GitHub Actions runner. Disclosed explicitly rather than claimed as
  "working CI" — it will only be proven once the maintainer pushes to a
  real remote and either triggers it or reports back that it ran (or
  didn't).
