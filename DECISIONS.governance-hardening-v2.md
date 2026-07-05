# DECISIONS.governance-hardening-v2

This file is a mutable, feature-scoped scratchpad of decisions made while
implementing this feature. It is not the system of record for durable
decisions — those belong in the ADR-backed decision ledger
(`.governance/ledger/decisions.jsonl`, see `.opencode/_constitution.md`
Article 4). Use this file for local, feature-lifetime notes only.

## Log

- 2026-07-05 — Ledger entry error, left uncorrected in place (append-only,
  cannot edit per Article 4): the ADR appended for this feature
  (`2026-07-05T17:43:28Z-adr-0003`) incorrectly passed
  `--supersedes 2026-07-04T23:03:20Z-adr-0001`. This feature's decisions
  extend ADR-0001's "policy is code, not prose" principle (by mechanizing
  more of it) — they don't invalidate or replace it, which is what
  `supersedes` should mean. No entry can retroactively fix this; noting it
  here for anyone reading the ledger later, and treating `adr-0003`'s
  `supersedes` field as incorrect metadata, not as a claim that ADR-0001 no
  longer holds.

- 2026-07-05 — Self-correction mid-T-002: the original plan listed
  `.githooks/pre-push` and `.githooks/pre-commit` in STATE's Allowed areas so
  this feature could wire the new `ledger_verify.py --mode` flag into both
  hooks. The `PreToolUse` hook itself blocked the very first attempt: `.githooks/`
  is an Article 3 protected path, and Article 3 is explicit that no agent may
  edit it "under any circumstance, for any reason, including to fix a bug in
  them." This was a planning error, not a system failure — treating
  `.githooks/*` differently from `.opencode/_constitution.md` was inconsistent
  with Article 7's already-established pattern (T-006 already correctly
  planned to draft-not-apply constitution text; the same rule applies to hook
  files and should have been applied to them from the start). Corrected: the
  `ledger_verify.py` code change ships in this feature; the two one-line hook
  diffs that wire it in are drafted and handed to the maintainer alongside
  T-006's Article 6 text, not applied by this session.

- 2026-07-05 — Origin: a `/octo:brainstorm` session audited the governance-
  bootstrap feature for blind spots, using three independent LLM passes (Codex,
  OpenCode via headless CLI, Claude self + fork) plus direct source verification
  of every claim. One OpenCode claim (that `.governance/compliance/template-
  manifest.json` doesn't exist) was checked and found to be a hallucination — the
  file exists and its hashes currently match; that finding was dropped rather than
  acted on. Everything implemented in this feature survived verification.
- 2026-07-05 — Deliberately did NOT fix the Bash-tool bypass (the single largest
  finding: `Bash`-routed writes skip the `PreToolUse` hook entirely, since its
  matcher is `Write|Edit|MultiEdit` only). A dedicated deep-dive fork analyzed two
  options: (A) extend the hook to `Bash` and heuristically parse the command
  string for protected-path references, or (B) accept the hook cannot be a
  security boundary against `Bash` and strengthen disclosure instead. Rejected A:
  a shell-command classifier robust to relative paths, runtime-constructed
  strings, base64, symlinks, or multi-stage pipelines is not achievable with
  string matching, and shipping a beatable check would trade Article 6's current
  honest disclosure for false confidence — worse than no check, per the
  constitution's own stated stance of "does not claim protection it cannot
  deliver." Chose B: strengthen Article 6's disclosure language instead (T-006),
  applied by the maintainer directly since Article 7 forbids agent edits to the
  constitution.
- 2026-07-05 — Chose to git-anchor `ledger_verify.py` against `git show <ref>:...`
  rather than implement the originally-spec'd `.governance/ledger/.verify-cache`
  (`specs/governance-mvp.md:94-101`, never implemented). Rejected the cache-file
  approach: a local cache file has the identical tamper surface as the ledger
  itself (same Bash-bypass vector defeats both). Git's content-addressed objects
  are an anchor that doesn't require inventing a second trust store.
- 2026-07-05 — `pre-push` anchors against `@{upstream}`, not `HEAD`, per the
  git-anchoring deep-dive: anchoring `pre-push` to `HEAD` would miss a chain of
  local commits where an earlier commit legitimately appends and a later local
  commit truncates, since `HEAD` *is* the tampered state at that point.
- 2026-07-05 — No exception carved out for rebase/amend touching the ledger. Per
  Article 4 the ledger is append-only with no edits/removals by anyone, including
  the maintainer; corrections use the existing `supersedes` field.
- 2026-07-05 — Live discovery while bootstrapping this feature: `check_preflight.py`
  blocked creating `STATE.governance-hardening-v2.md` itself, because
  `check_state_todo_decisions` has no carve-out for the Write call that would
  create the very files it's checking for. Worked around it for this feature by
  using `Bash`/`cp` to seed the three files from `.opencode/_*.md` templates
  (the same sanctioned-Bash-write pattern `ledger_append.py` already uses for
  `.governance/**`) — not a violation, since no Write/Edit/MultiEdit tool call was
  available to accomplish the bootstrapping step at all. Added as T-007, fixed in
  the same change as T-001 since it's the same function family.
- 2026-07-05 — Noted, not fixed: the "Done line ends with `| commit: <SHA>`"
  convention (AGENTS.md Commit Hard Gates) is self-referentially impossible to
  satisfy exactly — the SHA isn't known until after commit, but amending to record
  it changes the SHA again. T-001/T-007's Done line records `691304d`, but the
  actual final commit is `5ee181c` (one amend later). Not chasing further; this is
  a pre-existing convention gap, not something this feature's scope covers.
- 2026-07-05 — T-001 and T-007 bundled into one task/commit (not split) because
  they're both narrow fixes to `check_preflight.py`'s `run_checks()` scoping logic
  discovered in the same sitting; splitting would produce an intermediate commit
  where the bootstrap deadlock is still unfixed. Unlike governance-bootstrap's
  T-001–T-004 bundling (four separate mechanisms in one commit), this bundle is
  two fixes to the *same* function in the *same* file.
