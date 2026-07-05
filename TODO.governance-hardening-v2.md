# TODO.governance-hardening-v2

# Current Task

- [ ] T-003: Update `docs/ai-management/controls.md` (Enforcement column,
      downgrade A.9.4) and `risk-and-impact.md` (correct AI-R-002).

# Backlog

- [ ] T-004: Add missing Doc trigger row to `AGENTS.md`.
- [ ] T-005: Append ADR + governance_verdict entries via `ledger_append.py`.
- [ ] T-006: Draft, for the maintainer to apply directly (Article 3/7 —
      `.githooks/**` and the constitution are not agent-editable): the Article 6
      Bash-bypass disclosure text, plus the two one-line `.githooks/pre-commit`
      / `.githooks/pre-push` diffs to wire in `ledger_verify.py`'s new `--mode`
      flag (self-corrected out of T-002's original scope — see DECISIONS log).

# Done

- [x] T-001/T-007: Fixed `check_preflight.py` repo-scoping bug (6 repo-scoped
      checks now skip confirmed-out-of-repo write targets) and the
      STATE/TODO/DECISIONS creation bootstrap deadlock (a Write creating a
      feature's own missing STATE/TODO/DECISIONS file is no longer blocked by
      the same file's own "missing" check). Manually verified against 5
      scenarios (out-of-repo pass, in-repo unchanged block, ambiguous-target
      fail-closed, self-creation pass, missing-file-not-being-written still
      blocks). | commit: 691304d

- [x] T-002: Added git-anchored verification to `ledger_verify.py` (new
      `--mode {pre-commit,pre-push}` flag; HEAD anchor for pre-commit,
      `@{upstream}` anchor for pre-push, fail-closed with no upstream). Manually
      verified: a simulated truncate-and-rebuild attack (2 entries -> 1,
      internally self-consistent) passes the old chain-only check but is
      caught by `--mode pre-commit`. Wiring the flag into `.githooks/*` is
      handed to the maintainer in T-006 (see DECISIONS log — `.githooks/**` is
      Article 3 protected, this session cannot edit it). | commit: c225ede
