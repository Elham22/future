#!/usr/bin/env python3
"""Validate the front matter of every file in _ideas/.

Run locally with:   python3 scripts/validate_ideas.py
Exits non-zero and prints every problem it finds, so one CI run tells a
contributor everything they need to fix.
"""

from __future__ import annotations

import datetime as dt
import pathlib
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required:  pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
IDEAS = ROOT / "_ideas"
CONFIG = ROOT / "_config.yml"

REQUIRED = ["title", "summary", "levels", "status", "group",
            "supervisors", "added", "last_reviewed"]
OPTIONAL = ["tags", "student", "links", "layout", "permalink", "redirect_from"]

SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
SUMMARY_MAX_WORDS = 45

problems: list[str] = []


def fail(path: pathlib.Path, message: str) -> None:
    problems.append(f"{path.relative_to(ROOT)}: {message}")


def load_config() -> dict:
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    return {
        "levels": {entry["id"] for entry in cfg.get("levels", [])},
        "statuses": {entry["id"] for entry in cfg.get("statuses", [])},
        "groups": {entry["id"] for entry in cfg.get("groups", [])},
    }


def check_date(path: pathlib.Path, field: str, value) -> dt.date | None:
    if isinstance(value, dt.datetime):
        value = value.date()
    if not isinstance(value, dt.date):
        fail(path, f"`{field}` must be a date as YYYY-MM-DD, got {value!r}")
        return None
    if value > dt.date.today():
        fail(path, f"`{field}` is in the future ({value})")
    return value


def check(path: pathlib.Path, cfg: dict) -> None:
    text = path.read_text(encoding="utf-8")
    match = FRONT_MATTER_RE.match(text)
    if not match:
        fail(path, "no YAML front matter -- the file must start with a `---` line")
        return

    try:
        meta = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as exc:
        fail(path, f"front matter is not valid YAML: {exc}")
        return

    if not SLUG_RE.match(path.stem):
        fail(path, "file name must be lowercase-with-hyphens, e.g. `path-diversity.md`")

    body = text[match.end():].strip()
    if len(body) < 200:
        fail(path, "body is nearly empty -- describe the project, not just its title")

    for field in REQUIRED:
        if field not in meta or meta[field] in (None, "", []):
            fail(path, f"missing required field `{field}`")

    for field in meta:
        if field not in REQUIRED + OPTIONAL:
            fail(path, f"unknown field `{field}` (typo? add it to scripts/validate_ideas.py)")

    summary = meta.get("summary")
    if isinstance(summary, str) and len(summary.split()) > SUMMARY_MAX_WORDS:
        fail(path, f"`summary` is {len(summary.split())} words, keep it under {SUMMARY_MAX_WORDS}")

    levels = meta.get("levels")
    if isinstance(levels, str):
        fail(path, "`levels` must be a list, e.g. `levels: [msc, semester]`")
    elif isinstance(levels, list):
        for level in levels:
            if level not in cfg["levels"]:
                fail(path, f"unknown level `{level}` -- valid: {', '.join(sorted(cfg['levels']))}")

    status = meta.get("status")
    if status is not None and status not in cfg["statuses"]:
        fail(path, f"unknown status `{status}` -- valid: {', '.join(sorted(cfg['statuses']))}")

    group = meta.get("group")
    if group is not None and group not in cfg["groups"]:
        fail(path, f"unknown group `{group}` -- add it to `groups` in _config.yml first")

    supervisors = meta.get("supervisors")
    if isinstance(supervisors, list):
        for entry in supervisors:
            if not isinstance(entry, dict) or not entry.get("name"):
                fail(path, "every entry under `supervisors` needs at least a `name`")
            elif entry.get("email") and "@" not in str(entry["email"]):
                fail(path, f"`{entry['email']}` does not look like an email address")
    elif supervisors is not None:
        fail(path, "`supervisors` must be a list of `- name:` / `email:` entries")

    added = check_date(path, "added", meta.get("added"))
    reviewed = check_date(path, "last_reviewed", meta.get("last_reviewed"))
    if added and reviewed and reviewed < added:
        fail(path, "`last_reviewed` is earlier than `added`")

    if status in ("taken", "completed") and not meta.get("student"):
        fail(path, f"status is `{status}` but no `student` is given")

    links = meta.get("links")
    if isinstance(links, list):
        for link in links:
            if not isinstance(link, dict) or not link.get("url"):
                fail(path, "every entry under `links` needs a `url` (and ideally a `title`)")


def main() -> int:
    if not IDEAS.is_dir():
        sys.exit("_ideas/ not found -- run this from the repository root")

    cfg = load_config()
    files = sorted(IDEAS.glob("*.md"))
    if not files:
        sys.exit("_ideas/ contains no .md files")

    for path in files:
        check(path, cfg)

    if problems:
        print(f"\n{len(problems)} problem(s) found in {len(files)} idea file(s):\n")
        for problem in problems:
            print(f"  - {problem}")
        print("\nSee CONTRIBUTING.md for the field reference.\n")
        return 1

    print(f"All {len(files)} idea files are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
