# DECISIONS.governance-hardening-v3

This file is a mutable, feature-scoped scratchpad of decisions made while
implementing this feature. It is not the system of record for durable
decisions — those belong in the ADR-backed decision ledger
(`.governance/ledger/decisions.jsonl`, see `.opencode/_constitution.md`
Article 4). Use this file for local, feature-lifetime notes only.

## Log

- 2026-07-05 — Origin: a second `/octo:brainstorm` pass (4 independent
  sources: Codex — timed out, no final synthesis; Gemini/Qwen — environment
  failures, no output; OpenCode — full findings, verified; Claude self +
  fork) audited the governance-hardening-v2 merge itself. OpenCode's finding
  that deleting the ledger bypasses the git-anchor check was reproduced
  directly (`rm .governance/ledger/decisions.jsonl` → `PASS`) before being
  accepted. One Codex fragment (claiming `DECISIONS.governance-hardening-v2.md`
  was deleted) was checked and found false — the file is present on `main` —
  and was dropped rather than acted on.

- 2026-07-05 — The main-commit carve-out (T-002) is scoped to
  `is_maintainer_only_path`'s exact set — `.opencode/_constitution.md`,
  `.claude/_constitution.md`, `.claude/settings.json`, and anything under
  `.githooks/` or `.governance/` — deliberately identical to Article 3's own
  protected-paths list, expressed once and reused, rather than a new,
  independently-invented allowlist. This keeps the carve-out's scope
  traceable to an existing authority instead of adding a second policy
  surface to reason about.

- 2026-07-05 — Threat-model note on T-002, recorded explicitly because it's
  the one judgment call in this feature: the carve-out only fires for
  `mode in (pre-commit, pre-push)` — i.e. real git hooks, invoked on an
  actual `git commit`/`git push` regardless of who issues it. It does
  **not** apply to `claude-pretool`/`claude-posttool`, so a Claude Code
  session's own tool calls stay fully blocked on `main` no matter what's
  staged. Residual concern: an agent with `Bash` access could, in principle,
  modify a file under `.githooks/**` via `Bash`, stage only that file, and
  `git commit` on `main` without needing `--no-verify` at all once this
  carve-out exists. Accepted as not a net-new risk: that same agent could
  already achieve the identical outcome today via `git commit --no-verify`
  (Article 6 already discloses this is Bash-bypassable and not detectably
  different from a legitimate commit after the fact — neither `--no-verify`
  nor this carve-out leaves a distinguishing trace). This feature removes
  friction for the *legitimate* case; it does not close or reopen the
  Bash-bypass boundary, which remains exactly as disclosed in Article 6.

- 2026-07-05 — `check_immutable_templates`'s git-anchor redesign (T-003)
  compares raw bytes (`subprocess.run(..., capture_output=True)` without
  `text=True`) rather than decoded text, to avoid any newline/encoding
  translation causing a false mismatch against `lib.sha256_file`'s
  byte-level hash of the on-disk file.

- 2026-07-05 — `.governance/compliance/template-manifest.json` is left in
  place, unused, rather than deleted: `.governance/**` is an Article-3
  protected path this session cannot touch. Whether to remove the now-inert
  file is the maintainer's call.

## Maintainer Handoff (T-004)

`.githooks/pre-merge-commit` (new file — Article 3 protected path, not
created by this session):

```sh
#!/usr/bin/env sh
set -eu
repo_root="$(git rev-parse --show-toplevel)"
python3 "$repo_root/scripts/governance/ledger_verify.py" --mode pre-commit
python3 "$repo_root/scripts/governance/verify_constitution.py"
```

Make it executable (`chmod +x .githooks/pre-merge-commit`) after creating it.

**Why this closes the gap**: git runs `pre-merge-commit` instead of
`pre-commit` for merge commits, *if* `pre-merge-commit` exists. Right now it
doesn't, so git falls back to `pre-commit`, which blocks unconditionally on
`main` — meaning every future merge into `main` needs `--no-verify`, exactly
like the governance-hardening-v2 merge did (confirmed via `git reflog`: it
ran zero hook checks). This new hook deliberately does **not** call
`check_preflight.py` at all — merging into `main` is this repo's normal,
expected final workflow step, not a policy violation — but it still protects
the two things a merge could silently corrupt: the ledger's integrity and the
constitution mirror.
