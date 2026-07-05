# TODO.governance-hardening-v2

# Current Task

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

- [x] T-003: Added an `Enforcement` column (Mechanical/Prose (advisory)/Human/
      Mixed/n/a) to every row of `controls.md`'s Annex A table, derived from
      what each row already cited (no new claims, only categorization).
      Downgraded A.9.4 (Human oversight) from `Applicable` to `Partially
      applicable` and corrected its Implementation text. Corrected A.2.1 to
      stop citing `.claude/_constitution.md` as canonical without qualifying
      it as the mirror. Rewrote AI-R-002 in `risk-and-impact.md`: Likelihood
      Low -> Medium-High, names the Bash-bypass / `--no-verify` /
      passwordless-sudo gaps as open and unmitigated instead of citing the
      `governance` skill's prose as a control. | commit: d21604f

- [x] T-004: Added a new Doc trigger clause to `AGENTS.md` ("Documentation
      Rule"): a new artifact that a separate, pre-existing document makes
      claims about now explicitly requires `$doc`, distinct from the existing
      trigger (the changing system's own visible behavior). | commit: d35d797

- [x] T-005: Appended ADR (`2026-07-05T17:43:28Z-adr-0003`) and
      governance_verdict (`2026-07-05T17:43:53Z-governance_verdict-0004`) to
      the ledger via `ledger_append.py`; `ledger_verify.py --mode pre-commit`
      confirms all 4 entries chain-intact. Note: the ADR entry incorrectly
      passed `--supersedes` against ADR-0001 — logged as an uncorrectable
      (append-only) metadata error in DECISIONS, does not affect chain
      integrity. | commit: cfec758
