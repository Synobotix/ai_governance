#!/usr/bin/env python3
"""Mechanical subset of skills/preflight/SKILL.md.

Implements only the objectively checkable rules (branch/worktree safety,
STATE/TODO/DECISIONS presence and shape, AGENTS.md initialization,
constitution presence + mirror integrity, specs/ non-emptiness, immutable
template integrity). Judgment-based rules (architecture/security/doc/ADR
trigger satisfaction, collision detection, conflict resolution) are
intentionally NOT implemented here -- see specs/governance-mvp.md and
.opencode/_constitution.md Article 5.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

FORBIDDEN_BRANCHES = {"main", "master", "develop", "trunk"}
BRANCH_RE = re.compile(r"^(feature|fix|refactor)/(?P<slug>[a-z0-9._-]+)$")

PROTECTED_PATHS = (
    ".claude/settings.json",
    ".githooks/",
    ".governance/",
    ".git/",
)

IMMUTABLE_TEMPLATES = (
    ".opencode/_constitution.md",
    ".opencode/_STATE.md",
    ".opencode/_TODO.md",
    ".opencode/_DECISIONS.md",
)


def is_protected(rel_path: str) -> bool:
    if rel_path.startswith(".env"):
        return True
    for p in PROTECTED_PATHS:
        if rel_path == p.rstrip("/") or rel_path.startswith(p):
            return True
    return False


def check_protected_path(root, target_file):
    if not target_file:
        return []
    try:
        rel = str(Path(target_file).resolve().relative_to(root))
    except ValueError:
        return []  # outside the repo entirely; not this check's concern
    if is_protected(rel):
        return [
            f"protected path: {rel} (constitution Article 3) — "
            "no agent session may create/edit/delete this"
        ]
    return []


def target_in_repo(root, target_file):
    """True if target_file resolves inside root, False if confirmed to
    resolve outside it, None if target_file is missing/unresolvable
    (ambiguous -- callers must treat this as in-repo / fail-closed, not as
    a pass)."""
    if not target_file:
        return None
    try:
        resolved = Path(target_file).resolve()
    except OSError:
        return None
    try:
        resolved.relative_to(root)
    except ValueError:
        return False
    return True


def is_maintainer_only_path(rel_path: str) -> bool:
    """Exactly Article 3's protected-paths set, expressed once and reused:
    .opencode/_constitution.md, .claude/_constitution.md, .claude/settings.json,
    and anything under .githooks/ or .governance/ -- the paths only the human
    maintainer may edit directly. Used to grant a narrow main-commit
    exception, never to grant an agent write access (see
    is_maintainer_only_main_commit)."""
    if rel_path in (
        ".opencode/_constitution.md",
        ".claude/_constitution.md",
        ".claude/settings.json",
    ):
        return True
    return rel_path.startswith(".githooks/") or rel_path.startswith(".governance/")


def changed_files_for_mode(root, mode):
    """Files touched by the commit/push under evaluation. Returns None (not
    an empty list) if the signal can't be determined -- callers must never
    treat None as "no files changed"."""
    if mode == "pre-commit":
        cmd = ["git", "diff", "--cached", "--name-only"]
    elif mode == "pre-push":
        cmd = ["git", "diff", "--name-only", "@{upstream}...HEAD"]
    else:
        return None
    r = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    if r.returncode != 0:
        return None
    return [f for f in r.stdout.splitlines() if f.strip()]


def is_maintainer_only_main_commit(root, mode):
    """True only if every changed file for this exact commit/push is one of
    Article 3's maintainer-only paths. Empty or undetermined -> False; never
    grant the exception on ambiguity. Callers must additionally restrict this
    to mode in (pre-commit, pre-push) -- it must never apply to
    claude-pretool/claude-posttool, so a Claude Code session's own tool
    calls stay fully blocked on main regardless of what's staged (see
    DECISIONS.governance-hardening-v3.md for the full threat-model note)."""
    files = changed_files_for_mode(root, mode)
    if not files:
        return False
    return all(is_maintainer_only_path(f) for f in files)


def check_branch_worktree(root, mode=None):
    errors = []
    branch = lib.current_branch(root)
    if branch in FORBIDDEN_BRANCHES:
        if (
            mode in ("pre-commit", "pre-push")
            and branch == "main"
            and is_maintainer_only_main_commit(root, mode)
        ):
            return errors, None  # narrow exception: verified maintainer-only-path commit
        errors.append(
            f"branch is '{branch}' — implementation forbidden on "
            "main/master/develop/trunk -> $worktree"
        )
        return errors, None
    m = BRANCH_RE.match(branch)
    if not m:
        errors.append(
            f"branch '{branch}' does not match feature/<slug>, fix/<slug>, "
            "or refactor/<slug> -> $worktree"
        )
        return errors, None
    if not lib.is_linked_worktree(root):
        errors.append(
            "not running inside a dedicated worktree (primary checkout) -> $worktree"
        )
    return errors, m.group("slug")


def check_agents_md(root):
    errors = []
    for name in ("AGENTS.md", "AGENTS.override.md"):
        p = root / name
        if not p.exists():
            errors.append(f"{name} missing -> repository maintainer must initialize it")
            continue
        placeholders = lib.find_placeholders(p)
        if placeholders:
            errors.append(f"{name} contains unresolved placeholders: {', '.join(placeholders)}")
        if name == "AGENTS.override.md" and p.stat().st_size == 0:
            errors.append("AGENTS.override.md is empty -> $init-context")
    return errors


def check_constitution(root):
    kind, message = lib.constitution_status(root)
    routes = {
        "source_missing": "repository maintainer restores immutable source",
        "mirror_missing": "generate mirror from .opencode/_constitution.md",
        "drift": "regenerate .claude/_constitution.md from .opencode/_constitution.md",
    }
    if kind == "ok":
        return []
    return [f"{message} -> {routes[kind]}"]


def check_specs(root):
    d = root / "specs"
    if not d.is_dir() or not any(d.iterdir()):
        return ["specs/ directory missing or empty -> $init-context or add a spec before development"]
    return []


def check_immutable_templates(root, allow_diff_for=frozenset()):
    """Compares each immutable template's on-disk content against its last
    committed content at HEAD, instead of a manually-maintained hash file --
    the manifest required a manual recompute-and-paste after every legitimate
    change, which proved error-prone in practice (see
    DECISIONS.governance-hardening-v3.md). `allow_diff_for` skips paths that
    are expected to legitimately differ for the commit under evaluation (see
    is_maintainer_only_main_commit)."""
    errors = []
    for rel in IMMUTABLE_TEMPLATES:
        p = root / rel
        if not p.exists():
            errors.append(f"immutable template missing: {rel} -> repository maintainer / artifacts setup")
            continue
        if rel in allow_diff_for:
            continue
        r = subprocess.run(["git", "show", f"HEAD:{rel}"], cwd=root, capture_output=True)
        if r.returncode != 0:
            continue  # not committed at HEAD yet -- nothing to compare against (bootstrap case)
        if lib.sha256_bytes(r.stdout) != lib.sha256_file(p):
            errors.append(
                f"immutable template modified: {rel} (differs from the last commit "
                "on this branch) -> repository maintainer / artifacts setup, or "
                "commit the change through the proper channel"
            )
    return errors


def check_state_todo_decisions(root, slug, target_file=None):
    errors = []
    if slug is None:
        return errors  # branch check already failed; don't cascade confusing errors
    state = root / f"STATE.{slug}.md"
    todo = root / f"TODO.{slug}.md"
    decisions = root / f"DECISIONS.{slug}.md"

    target_resolved = None
    if target_file:
        try:
            target_resolved = Path(target_file).resolve()
        except OSError:
            target_resolved = None

    def being_created(path):
        # The Write/Edit call under evaluation IS the one creating this exact
        # file -- that's the unblocking action, not a violation. Without this,
        # a brand new feature can never create its own STATE/TODO/DECISIONS
        # via Write/Edit/MultiEdit at all (chicken-and-egg).
        return target_resolved is not None and not path.exists() and target_resolved == path.resolve()

    if not state.exists() and not being_created(state):
        errors.append(f"STATE.{slug}.md missing -> $planner")

    if not todo.exists() and not being_created(todo):
        errors.append(f"TODO.{slug}.md missing -> initialize from .opencode/_TODO.md")
    elif todo.exists():
        parts = todo.read_text().split("# Current Task", 1)
        if len(parts) < 2:
            errors.append(f"TODO.{slug}.md has no '# Current Task' section")
        else:
            body = parts[1].split("\n# ", 1)[0]
            items = [line for line in body.splitlines() if line.strip().startswith("- [")]
            if len(items) != 1:
                errors.append(
                    f"TODO.{slug}.md has {len(items)} current task(s), expected "
                    "exactly 1 -> fix TODO before coding"
                )

    if not decisions.exists() and not being_created(decisions):
        errors.append(f"DECISIONS.{slug}.md missing -> initialize from .opencode/_DECISIONS.md")

    return errors


def run_checks(root, target_file=None, mode=None):
    errors = []
    errors += check_protected_path(root, target_file)

    if target_in_repo(root, target_file) is False:
        # Confirmed outside this repository entirely -- none of the
        # repo-scoped governance checks below are this write's concern.
        # Without this, any Write/Edit/MultiEdit call anywhere on disk is
        # gated on this repo's own branch/STATE compliance, regardless of
        # what's actually being written (see DECISIONS.governance-hardening-v2.md).
        return errors

    maintainer_main_commit = (
        mode in ("pre-commit", "pre-push")
        and lib.current_branch(root) == "main"
        and is_maintainer_only_main_commit(root, mode)
    )

    branch_errors, slug = check_branch_worktree(root, mode)
    errors += branch_errors
    errors += check_agents_md(root)
    errors += check_constitution(root)
    errors += check_specs(root)
    allow_diff_for = (
        frozenset(t for t in IMMUTABLE_TEMPLATES if is_maintainer_only_path(t))
        if maintainer_main_commit else frozenset()
    )
    errors += check_immutable_templates(root, allow_diff_for=allow_diff_for)
    errors += check_state_todo_decisions(root, slug, target_file)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode", required=True,
        choices=["pre-commit", "pre-push", "ci", "claude-pretool", "claude-posttool"],
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    root = lib.repo_root()

    target_file = None
    if args.mode in ("claude-pretool", "claude-posttool"):
        try:
            payload = json.load(sys.stdin)
            target_file = payload.get("tool_input", {}).get("file_path")
        except (json.JSONDecodeError, ValueError):
            target_file = None

    errors = run_checks(root, target_file, mode=args.mode)
    status = "PASS" if not errors else "BLOCKED"

    if args.json:
        print(json.dumps({"status": status, "mode": args.mode, "errors": errors}))
    elif errors:
        print(f"BLOCKED ({args.mode}):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
    else:
        print(f"PASS ({args.mode})")

    if errors:
        sys.exit(2 if args.mode == "claude-pretool" else 1)
    sys.exit(0)


if __name__ == "__main__":
    main()
