#!/usr/bin/env python3
"""Archive a completed feature's STATE/TODO/DECISIONS files.

Moves STATE.<slug>.md, TODO.<slug>.md, DECISIONS.<slug>.md from the repo
root into .archive/<slug>/{STATE,TODO,DECISIONS}.md, and appends a
best-effort summary line to .archive/index.jsonl. See
specs/feature-archival.md. Hidden directory (dot-prefixed) for consistency
with .governance/, .opencode/, .claude/ -- see
DECISIONS.hidden-archive-dir.md.

Does not touch git -- the caller stages and commits the result, same as
every other governance script in this repo. Does not hash-chain the index
(see DECISIONS.feature-archival.md for why: it's a derived summary, not a
source of record, unlike the decision ledger).
"""
import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

FILES = ("STATE", "TODO", "DECISIONS")
ARCHIVE_DIR_NAME = ".archive"


def parse_sections(text):
    """Best-effort split of a STATE.md-style file into {## header: body}."""
    sections = {}
    parts = re.split(r"^## ", text, flags=re.MULTILINE)
    for part in parts[1:]:
        lines = part.split("\n", 1)
        name = lines[0].strip()
        body = lines[1].strip() if len(lines) > 1 else ""
        sections[name] = body
    return sections


def extract_summary(state_path):
    """Best-effort fields for the index entry. Never raises -- a STATE file
    that doesn't parse cleanly still gets archived, just with null fields."""
    if not state_path.exists():
        return {"feature_type": None, "change_level": None, "mission": None}

    try:
        sections = parse_sections(state_path.read_text())
    except Exception:  # noqa: BLE001 -- extraction is best-effort, never fatal
        return {"feature_type": None, "change_level": None, "mission": None}

    mission = sections.get("Mission") or None
    if mission:
        mission = mission.split("\n\n")[0].strip()
        if len(mission) > 400:
            mission = mission[:400].rstrip() + "..."

    feature_type = sections.get("Feature type") or None
    if feature_type:
        feature_type = feature_type.splitlines()[0].strip()

    change_level = sections.get("Change level") or None
    if change_level:
        m = re.search(r"\bL[123]\b", change_level)
        change_level = m.group(0) if m else change_level.splitlines()[0].strip()

    return {"feature_type": feature_type, "change_level": change_level, "mission": mission}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slug", required=True)
    args = parser.parse_args()
    slug = args.slug

    root = lib.repo_root()
    paths = {name: root / f"{name}.{slug}.md" for name in FILES}
    existing = {name: p for name, p in paths.items() if p.exists()}

    if not existing:
        print(
            f"BLOCKED: no STATE/TODO/DECISIONS.{slug}.md found at root -- "
            "nothing to archive",
            file=sys.stderr,
        )
        sys.exit(1)

    archive_dir = root / ARCHIVE_DIR_NAME / slug
    if archive_dir.exists():
        print(
            f"BLOCKED: {ARCHIVE_DIR_NAME}/{slug}/ already exists -- refusing "
            "to overwrite a previous archival",
            file=sys.stderr,
        )
        sys.exit(1)

    summary = extract_summary(paths["STATE"])

    archive_dir.mkdir(parents=True, exist_ok=True)
    for name, p in existing.items():
        p.rename(archive_dir / f"{name}.md")

    index_path = root / ARCHIVE_DIR_NAME / "index.jsonl"
    entry = {
        "slug": slug,
        "archived_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "feature_type": summary["feature_type"],
        "change_level": summary["change_level"],
        "mission": summary["mission"],
        "path": f"{ARCHIVE_DIR_NAME}/{slug}/",
    }
    with index_path.open("a") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")

    archived = ", ".join(sorted(existing.keys()))
    print(f"Archived {archived} for '{slug}' -> {ARCHIVE_DIR_NAME}/{slug}/")
    print(json.dumps(entry, indent=2))


if __name__ == "__main__":
    main()
