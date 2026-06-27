#!/usr/bin/env python3
"""
build-dashboard.py  -  Stage 2 of the dashboard build chain.

Reads the JSON snapshot from stage 1 and renders a single static HTML file.
No server, no live queries, no framework required. The dashboard is only as
fresh as the last snapshot.

Genericized template. Style it however you like; the point is that a static
file built from a committed JSON snapshot is enough.

Usage:  python3 _system/dashboard/build-dashboard.py  dashboard/data/company.json  >  dashboard/dist/index.html
"""

import json
import sys


def render(snapshot):
    counts = snapshot.get("counts", {})
    queue = snapshot.get("queue", {})
    fresh = snapshot.get("canon_freshness", [])

    rows = "".join(
        f"<tr><td>{c['file']}</td><td>{c['updated']}</td></tr>" for c in fresh
    )
    count_cards = "".join(
        f"<div class='card'><div class='n'>{v}</div><div class='l'>{k}</div></div>"
        for k, v in counts.items()
    )

    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>OS Dashboard</title>
<style>
  body {{ font-family: ui-sans-serif, system-ui, sans-serif; margin: 2rem; color: #1a1a1a; }}
  h1 {{ font-size: 1.4rem; }}
  .meta {{ color: #666; font-size: .85rem; }}
  .cards {{ display: flex; gap: 1rem; margin: 1.5rem 0; flex-wrap: wrap; }}
  .card {{ border: 1px solid #e3e3e3; border-radius: 8px; padding: 1rem 1.4rem; }}
  .card .n {{ font-size: 1.8rem; font-weight: 700; }}
  .card .l {{ color: #666; font-size: .8rem; text-transform: uppercase; }}
  table {{ border-collapse: collapse; }}
  td, th {{ border-bottom: 1px solid #eee; padding: .4rem .8rem; text-align: left; }}
</style></head>
<body>
  <h1>OS Dashboard</h1>
  <div class="meta">Snapshot generated: {snapshot.get('generated', 'unknown')}</div>
  <div class="cards">{count_cards}</div>
  <h2>Queue</h2>
  <div class="cards">
    <div class="card"><div class="n">{queue.get('open', 0)}</div><div class="l">open</div></div>
    <div class="card"><div class="n">{queue.get('overdue', 0)}</div><div class="l">overdue</div></div>
    <div class="card"><div class="n">{queue.get('awaiting_signoff', 0)}</div><div class="l">awaiting sign-off</div></div>
  </div>
  <h2>Canon freshness</h2>
  <table><thead><tr><th>File</th><th>Updated</th></tr></thead><tbody>{rows}</tbody></table>
</body></html>
"""


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "dashboard/data/company.json"
    with open(path, "r", encoding="utf-8") as fh:
        snapshot = json.load(fh)
    sys.stdout.write(render(snapshot))


if __name__ == "__main__":
    main()
