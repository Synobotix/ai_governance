"""Shared helpers for scripts/governance/*.py. Stdlib only, no third-party deps."""
import hashlib
import re
import subprocess
from pathlib import Path


def repo_root(start=None):
    r = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        cwd=start, capture_output=True, text=True,
    )
    if r.returncode != 0:
        raise RuntimeError("not inside a git repository")
    return Path(r.stdout.strip())


def current_branch(root):
    r = subprocess.run(
        ["git", "rev-parse", "--abbrev-ref", "HEAD"],
        cwd=root, capture_output=True, text=True,
    )
    return r.stdout.strip()


def is_linked_worktree(root):
    """A linked worktree's .git is a file (gitdir pointer); the primary
    checkout's .git is a directory."""
    return (Path(root) / ".git").is_file()


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sha256_bytes(data: bytes):
    return hashlib.sha256(data).hexdigest()


PLACEHOLDER_MARKERS = ("<!-- FILL -->", "<!-- path -->", "<!-- I-NN -->")


def _strip_code_spans(text):
    """Remove fenced and inline code spans so that markers cited as
    documentation examples (e.g. a rule that lists `<!-- FILL -->` as a
    prohibited pattern) are not mistaken for actual unfilled slots."""
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    text = re.sub(r"`[^`\n]*`", "", text)
    return text


def find_placeholders(path):
    text = _strip_code_spans(Path(path).read_text())
    found = [m for m in PLACEHOLDER_MARKERS if m in text]
    if re.search(r"<FILL\b", text):
        found.append("<FILL ...>")
    return found


CONSTITUTION_SOURCE_REL = ".opencode/_constitution.md"
CONSTITUTION_MIRROR_REL = ".claude/_constitution.md"


def constitution_status(root):
    """Returns (kind, message). kind is one of:
    "ok", "source_missing", "mirror_missing", "drift"."""
    src = Path(root) / CONSTITUTION_SOURCE_REL
    mirror = Path(root) / CONSTITUTION_MIRROR_REL
    if not src.exists():
        return "source_missing", f"{CONSTITUTION_SOURCE_REL} missing"
    if not mirror.exists():
        return "mirror_missing", f"{CONSTITUTION_MIRROR_REL} missing"
    if sha256_file(src) != sha256_file(mirror):
        return "drift", (
            f"mirror drift: {CONSTITUTION_MIRROR_REL} does not match "
            f"{CONSTITUTION_SOURCE_REL} byte-for-byte"
        )
    return "ok", "constitution and mirror are byte-identical"
