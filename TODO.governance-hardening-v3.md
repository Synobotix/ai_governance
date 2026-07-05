# TODO.governance-hardening-v3

# Current Task

- [ ] T-006: Decide with the maintainer whether to apply the T-004 handoff
      (`.githooks/pre-merge-commit`, drafted in
      DECISIONS.governance-hardening-v3.md) and whether/how to merge
      `feature/governance-hardening-v3` into `main`.

# Backlog

# Done

- [x] T-005: Appended ADR (`2026-07-05T20:01:57Z-adr-0005`) and
      governance_verdict (`2026-07-05T20:02:06Z-governance_verdict-0006`);
      `ledger_verify.py --mode pre-commit` confirms 6 entries, chain intact.
      `--supersedes` correctly omitted this time (lesson learned from
      hardening-v2's ADR-0003 metadata error). | commit: e39b945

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

- [x] T-002: Added `is_maintainer_only_path` (exactly Article 3's protected
      set), `changed_files_for_mode`, and `is_maintainer_only_main_commit`;
      wired into `check_branch_worktree` (branch exception) and
      `check_immutable_templates`'s `allow_diff_for` (via `run_checks`).
      Manually verified on the primary checkout (main): staging both
      constitution files together now PASSes without `--no-verify`; staging
      constitution + an unrelated file still BLOCKs; the identical staged
      state via `--mode claude-pretool` still BLOCKs (carve-out confirmed
      scoped to git hooks only, never to a Claude Code session's own tool
      calls). | commit: fa143b5

- [x] T-004: `.githooks/pre-merge-commit` drafted (not applied — Article 3
      protected path) in DECISIONS.governance-hardening-v3.md's "Maintainer
      Handoff" section, written during initial scaffolding. Permits merges
      to `main` without gating on branch identity, while still running
      `ledger_verify.py` and `verify_constitution.py`. | commit: 043f72a
