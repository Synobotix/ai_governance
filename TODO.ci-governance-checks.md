# TODO.ci-governance-checks

# Current Task

- [ ] T-002: Write `.github/workflows/governance.yml`.

# Backlog
- [ ] T-003: Append ADR + governance_verdict to the ledger.

# Done

- [x] T-001: Added `--ref` to `ledger_verify.py`, mutually exclusive with
      `--mode`. Manually verified: `--ref HEAD` PASSes on an intact chain;
      `--mode` + `--ref` together is rejected by argparse; `--ref HEAD`
      detects a simulated ledger deletion. | commit: e45516a
