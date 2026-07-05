# TODO.ci-governance-checks

# Current Task

- [ ] T-004: Once a remote exists, confirm the workflow actually runs on
      GitHub Actions and reports the expected PASS/BLOCKED outcomes; decide
      with the maintainer whether/how to merge
      `feature/ci-governance-checks` into `main` now vs. after that
      confirmation.

# Backlog

# Done

- [x] T-001: Added `--ref` to `ledger_verify.py`, mutually exclusive with
      `--mode`. Manually verified: `--ref HEAD` PASSes on an intact chain;
      `--mode` + `--ref` together is rejected by argparse; `--ref HEAD`
      detects a simulated ledger deletion. | commit: e45516a

- [x] T-002: Wrote `.github/workflows/governance.yml` (push/PR on `main`;
      verify_constitution.py, ledger_verify.py chain-only, audit_verify.py,
      plus a PR-only ledger_verify.py --ref origin/<base_ref> step).
      YAML-validated locally with PyYAML. Cannot be executed end-to-end (no
      remote configured in this sandbox) — disclosed in DECISIONS, not
      claimed as tested. | commit: affb7e6

- [x] T-003: Appended ADR (`2026-07-05T21:09:29Z-adr-0009`) and
      governance_verdict (`2026-07-05T21:09:40Z-governance_verdict-0010`);
      `ledger_verify.py` confirms 10 entries, chain intact. | commit: ee548a9
