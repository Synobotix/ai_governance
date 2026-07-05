# TODO.ci-governance-checks

# Current Task

- [ ] T-003: Append ADR + governance_verdict to the ledger.

# Backlog
- [ ] T-003: Append ADR + governance_verdict to the ledger.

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
