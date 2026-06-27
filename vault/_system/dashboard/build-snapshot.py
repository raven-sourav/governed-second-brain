#!/usr/bin/env python3
"""
build-snapshot.py  -  Stage 1 of the dashboard build chain.

Reads the vault, extracts a few health/governance metrics, and writes a JSON
snapshot. There is no live query layer, so this snapshot IS the data the static
dashboard renders. Run it after an editing session or on a schedule.

Genericized template. Extend the extractors to your own canon. It deliberately
reads only STRUCTURE and FRONTMATTER, never publishes raw canon content.

Usage:  python3 _system/dashboard/build-snapshot.py  >  dashboard/data/company.json
"""

import json
import os
import re
import sys
from datetime import datetime, timezone

VAULT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

FRONTMATTER = re.compile(r"^---\n(.*?)\n---", re.DOTALL)


def read_frontmatter(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            text = fh.read(4000)
    except OSError:
        return {}
    m = FRONTMATTER.match(text)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip()
    return fm


def count_md(folder):
    root = os.path.join(VAULT_ROOT, folder)
    if not os.path.isdir(root):
        return 0
    return sum(1 for _, _, files in os.walk(root) for f in files if f.endswith(".md"))


def canon_freshness():
    """Per-file last-modified for the Context canon. Dates only, no content."""
    out = []
    ctx = os.path.join(VAULT_ROOT, "Context")
    if not os.path.isdir(ctx):
        return out
    for f in sorted(os.listdir(ctx)):
        if f.endswith(".md"):
            p = os.path.join(ctx, f)
            mtime = datetime.fromtimestamp(os.path.getmtime(p), tz=timezone.utc)
            out.append({"file": f, "updated": mtime.date().isoformat()})
    return out


def queue_summary():
    """Open / overdue / awaiting-signoff counts from queue item frontmatter."""
    items_dir = os.path.join(VAULT_ROOT, "_system", "queue", "items")
    summary = {"open": 0, "overdue": 0, "awaiting_signoff": 0}
    if not os.path.isdir(items_dir):
        return summary
    today = datetime.now(timezone.utc).date().isoformat()
    for f in os.listdir(items_dir):
        if not f.endswith(".md"):
            continue
        fm = read_frontmatter(os.path.join(items_dir, f))
        status = fm.get("status", "")
        if status in ("pending", "in-progress"):
            summary["open"] += 1
            if fm.get("due", "9999") < today:
                summary["overdue"] += 1
            if fm.get("qtype") == "signoff":
                summary["awaiting_signoff"] += 1
    return summary


def main():
    snapshot = {
        "generated": datetime.now(timezone.utc).isoformat(),
        "counts": {
            "context": count_md("Context"),
            "intelligence": count_md("Intelligence"),
            "departments": count_md("Departments"),
            "skills": count_md("Skills"),
        },
        "canon_freshness": canon_freshness(),
        "queue": queue_summary(),
    }
    json.dump(snapshot, sys.stdout, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
