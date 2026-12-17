#!/usr/bin/env python3
"""List ideas that are still open but have not been reviewed in a while.

Prints Markdown on stdout, or nothing at all when everything is fresh --
the stale-sweep workflow only opens an issue when there is output.
"""

from __future__ import annotations

import datetime as dt
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
IDEAS = ROOT / "_ideas"
CONFIG = ROOT / "_config.yml"
FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def main() -> int:
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    months = int(cfg.get("stale_after_months", 12))
    cutoff = dt.date.today() - dt.timedelta(days=round(months * 30.44))

    stale = []
    for path in sorted(IDEAS.glob("*.md")):
        match = FRONT_MATTER_RE.match(path.read_text(encoding="utf-8"))
        if not match:
            continue
        meta = yaml.safe_load(match.group(1)) or {}
        if meta.get("status") != "open":
            continue
        reviewed = meta.get("last_reviewed")
        if isinstance(reviewed, dt.datetime):
            reviewed = reviewed.date()
        if isinstance(reviewed, dt.date) and reviewed < cutoff:
            stale.append((path.name, reviewed, meta.get("title", path.stem),
                          [s.get("name", "?") for s in meta.get("supervisors", [])]))

    if not stale:
        return 0

    print(f"The following {len(stale)} idea(s) are still listed as **open** but have "
          f"not been reviewed in over {months} months.\n")
    print("Please either bump `last_reviewed`, change `status`, or delete the file.\n")
    for name, reviewed, title, supervisors in sorted(stale, key=lambda row: row[1]):
        who = ", ".join(supervisors) or "unassigned"
        print(f"- [ ] [`{name}`](../blob/main/_ideas/{name}) &mdash; {title} "
              f"(last reviewed {reviewed}, {who})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
