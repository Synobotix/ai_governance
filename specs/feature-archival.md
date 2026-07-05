# NLSpec: Feature Archival

## 1. Overview and Goals

Job story: after 5 features in one session, the repo root accumulated 15
`STATE.<slug>.md`/`TODO.<slug>.md`/`DECISIONS.<slug>.md` files with no
cleanup — confirmed live (`ls STATE.*.md TODO.*.md DECISIONS.*.md | wc -l`
→ 15). `skills/worktree/SKILL.md`'s "Worktree Cleanup" section already says
to "Archive STATE/TODO/DECISIONS if audit trail is required" but nothing
ever implemented that step. A database (SQL or NoSQL) was considered and
rejected: consolidating per-feature data into a single shared store breaks
this repo's worktree isolation model (`1 feature = 1 worktree = 1 branch` —
`skills/worktree/SKILL.md`), where two parallel features never conflict
today because they touch different files; a shared DB file would produce a
merge conflict on every simultaneous feature completion. Text files stay;
they get moved out of root and archived once a feature is done, plus a
lightweight JSONL index for queryability, using the same append-only
pattern already established for the decision ledger.

Goals:
- `scripts/governance/archive_feature.py --slug <slug>` moves
  `STATE.<slug>.md`, `TODO.<slug>.md`, `DECISIONS.<slug>.md` from the repo
  root into `archive/<slug>/{STATE,TODO,DECISIONS}.md`, and appends one
  summary line to `archive/index.jsonl`.
- Update `skills/worktree/SKILL.md`'s Cleanup section to name this script
  concretely instead of a vague "archive if required."
- Actually archive the 5 features already completed this session.

Non-goals:
- No database, SQL or NoSQL (see Overview — rejected on worktree-isolation
  grounds, a repo-specific reason, not a generic DB objection).
- No automated git-hook trigger (e.g. `post-merge`) for this pass: reliably
  detecting "this merge was a feature landing on `main`, not a sync merge
  the other direction" from inside a generic hook is a real design problem
  on its own, not bundled into this feature. Archiving remains a deliberate,
  manual (or agent-performed) step after a merge, same trust model as
  `ledger_append.py`.
- `archive/index.jsonl` is NOT hash-chained like the decision ledger.
  Tampering with it doesn't hide anything the ledger or git history don't
  already fully disclose (it's a derived summary, not a source of record);
  the extra tamper-evidence machinery isn't justified here.

## 2. Domain Model

- **Archive entry** (index line): `slug`, `archived_at` (ISO8601 UTC),
  `feature_type`, `change_level`, `mission` (first paragraph of STATE's
  Mission section, best-effort extracted), `path` (`archive/<slug>/`).
  Best-effort fields default to `null` if extraction fails — this script
  must never refuse to archive just because STATE's prose doesn't parse
  cleanly.

## 3. Interfaces and Contracts

### `scripts/governance/archive_feature.py`

```text
archive_feature.py --slug <slug>
```

- Refuses (exit 1) if none of `STATE.<slug>.md`/`TODO.<slug>.md`/
  `DECISIONS.<slug>.md` exist at root — nothing to archive.
- Refuses (exit 1) if `archive/<slug>/` already exists — do not silently
  overwrite a previous archival.
- Moves whichever of the three files exist (tolerates partial sets) into
  `archive/<slug>/`, renamed to `STATE.md`/`TODO.md`/`DECISIONS.md`
  (the slug is already encoded in the directory name).
- Extracts `feature_type`, `change_level` (STATE's own labeled sections)
  and a `mission` excerpt via simple text splitting (mirrors the existing
  style of `check_state_todo_decisions`'s `"# Current Task"` splitting) —
  not a full markdown parser, best-effort only.
- Appends one line to `archive/index.jsonl`.
- Does not touch git (no `git mv`, no `git add`, no commit) — the caller
  stages and commits the result themselves, same as every other governance
  script in this repo.

## 4. Validation

- Archiving a real, existing feature's three files: files land at the
  correct new paths, index line appended with plausible extracted fields.
- Re-running for the same slug after archiving: refused (exit 1),
  archive not overwritten.
- Archiving a slug with only `STATE.<slug>.md` present (missing
  TODO/DECISIONS): partial archive succeeds, no crash.
- Archiving a nonexistent slug: refused (exit 1), clear message.

## 5. Definition of Done

- [ ] T-001: `archive_feature.py` implemented and manually verified against
      the four scenarios in §4.
- [ ] T-002: `skills/worktree/SKILL.md` updated.
- [ ] T-003: The 5 already-completed features from this session archived;
      root file count confirmed to drop from 15 to 0 (of this kind).
- [ ] T-004: ADR + governance_verdict appended.
