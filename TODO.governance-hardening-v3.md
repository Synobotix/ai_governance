# TODO.governance-hardening-v3

# Current Task

- [ ] T-003: Replace `template-manifest.json` with a git-anchored comparison
      in `check_immutable_templates` (implemented before T-002, which depends
      on its `allow_diff_for` parameter).

# Backlog

- [ ] T-002: Add the main-commit carve-out (`is_maintainer_only_path`,
      `changed_files_for_mode`, `is_maintainer_only_main_commit`) to
      `check_preflight.py`, wired into both `check_branch_worktree` and
      `check_immutable_templates`.
- [ ] T-004: Draft `.githooks/pre-merge-commit` for the maintainer (Article 3
      protected path — not applied by this session).
- [ ] T-005: Append ADR + governance_verdict to the ledger.

# Done

- [x] T-001: Fixed `ledger_verify.py`'s ledger-deletion bypass via
      `_resolve_ref_or_exit` refactor — the git-anchor ref is now checked
      even when the ledger file is missing. Manually verified against 4
      scenarios: deletion-after-existing (BLOCKED, was PASS before the fix),
      intact ledger (PASS), true bootstrap with no `--mode` (PASS, unchanged),
      truncation-not-deletion (still BLOCKED as before). | commit: e106662
