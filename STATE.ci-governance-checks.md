# STATE.ci-governance-checks

## Mission
Add a GitHub Actions workflow that independently re-verifies the decision
ledger's integrity, the constitution mirror, and the Bash-audit log's
integrity on every push/PR targeting `main` — one of the concrete steps
`.opencode/_constitution.md` Article 6 names as actually closing the
guardian problem (a check running on infrastructure the agent doesn't
control), as opposed to the local-only `PreToolUse`/`.githooks/*` layer that
shares the agent's own trust boundary.

## Feature type
structural change (new, additive CI mechanism; no existing script's
behavior changes for any caller that doesn't pass the new `--ref` flag)

## Change level
L2 — new contract surface (`ledger_verify.py --ref`, a new workflow file).
No existing behavior changes, no deployed runtime affected. Cannot be
end-to-end tested (no remote configured in this sandbox) — disclosed as a
real limitation, not glossed over.

## Acceptance criteria
- `ledger_verify.py --ref <ref>` anchors against the given ref directly,
  bypassing `--mode`'s HEAD/@{upstream} selection; behaves equivalently to
  the existing anchor logic for both the intact and tampered cases when
  tested with `--ref HEAD` as a stand-in.
- `--mode` and `--ref` together is a rejected usage error.
- `.github/workflows/governance.yml` is valid YAML and correctly does not
  invoke `check_preflight.py --mode ci` (documented reason: its
  worktree/branch checks assume a local dedicated worktree, which no CI
  checkout ever is).
- An ADR + governance_verdict pair is appended to the ledger.

## Allowed areas
- `scripts/governance/ledger_verify.py` (add `--ref`, no removal of
  existing behavior)
- `.github/workflows/governance.yml` (new — not a protected path)
- `specs/ci-governance-checks.md`, `STATE.ci-governance-checks.md`,
  `TODO.ci-governance-checks.md`, `DECISIONS.ci-governance-checks.md`
- `.governance/ledger/decisions.jsonl` (via `ledger_append.py` only)

## Forbidden areas
- `scripts/governance/check_preflight.py` — not modified by this feature;
  its CI-mode redesign (if ever done) is separate scope, per the spec's
  Non-goals
- `.claude/settings.json`, `.githooks/**`, rest of `.governance/**`
  (Article 3 — not touched at all by this feature, nothing here requires
  maintainer-only-path edits)
- Actually configuring branch protection on a remote host — that's a
  repository-settings action outside this file-based feature's scope, and
  requires a remote to exist first (it doesn't, in this sandbox)
- `.claude/rules/*.md` — out of scope, separate planned review

## Blast radius
localized — one new optional CLI flag (default `None`, no behavior change
for existing callers) and one new file with no existing caller.

## Execution plan
1. T-001: Add `--ref` to `ledger_verify.py`.
2. T-002: Write `.github/workflows/governance.yml`.
3. T-003: Append ADR + governance_verdict.

## Required gates
- `$architect`: triggered (new governance mechanism, CLI contract addition
  to `ledger_verify.py`). Satisfied: additive-only flag, existing `--mode`
  behavior unchanged for every existing caller (`.githooks/pre-commit`,
  `.githooks/pre-push` neither pass `--ref`).
- `$security`: triggered (this is explicitly a security-relevant addition —
  independent re-verification infrastructure). Satisfied: the workflow only
  reads and verifies; it makes no repository-modifying calls. No secrets are
  introduced (nothing in the workflow requires a token beyond the default
  `actions/checkout` read access).
- `$adr`: triggered (durable decision: which checks CI runs, and the
  explicit choice not to force-fit `check_preflight.py --mode ci`).
  Satisfied by T-003.
- `$doc`: not required — this repo's own specs are the documentation for
  this mechanism; no external user/operator-facing doc claims this touches
  (unlike governance-hardening-v2's docs/ai-management/ finding).

## Public contract impact
- `ledger_verify.py` gains an additive `--ref` option. No existing behavior
  changes for calls that don't pass it.
- New file `.github/workflows/governance.yml` — not previously part of any
  declared public contract (AGENTS.override.md's Public Contracts section
  doesn't mention CI, since none existed before this feature).

## Drift / escalation
If wiring `--ref` reveals that `argparse`'s mutually-exclusive-group
handling doesn't cleanly compose with the existing `--mode` choices
(discovered mid-implementation), STOP and reconsider the CLI shape rather
than hacking around argparse. If the maintainer sets up a remote before
this merges and wants the workflow tested end-to-end as part of this
feature, that is new scope requiring a return to planning, not a silent
scope expansion.
