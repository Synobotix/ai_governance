# TODO.governance-hardening-v3

# Current Task

- [ ] T-002: Add the main-commit carve-out (`is_maintainer_only_path`,
      `changed_files_for_mode`, `is_maintainer_only_main_commit`) to
      `check_preflight.py`, wired into both `check_branch_worktree` and
      `check_immutable_templates`.

# Backlog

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

- [x] T-003: Replaced `template-manifest.json`'s manually-recomputed hash
      with a direct `git show HEAD:<path>` comparison in
      `check_immutable_templates` (byte-safe, no `text=True` decoding).
      Manually verified: normal case still PASS; a live tampering of
      `.opencode/_constitution.md` on this feature branch is now caught
      (bonus: also caught independently by the existing mirror-drift check).
      The manifest file is no longer read anywhere. | commit: 5f085b6
