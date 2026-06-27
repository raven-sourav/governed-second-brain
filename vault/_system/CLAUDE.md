Admin / system folder. Health dashboards, scan scripts, specs, and parsers. Not canon, not content. Admin-only.

## Files

- `frontmatter.md` — the frontmatter schema every note follows.
- `obsidian-syntax.md` — wikilink / embed / callout conventions.
- `queue/QUEUE-SPEC.md` — the needs-attention queue (the human-routing layer).
- `ai-usage/RECEIPT-SPEC.md` — what an agent logs when it finishes a task.
- `health-scan.sh` — the scan script. Run from the vault root. Outputs current metrics + integrity sentinels (flags sync-revert damage).
- `dashboard/` — the snapshot -> JSON build scripts for the static dashboard.

## Rules

- This folder is tooling, not knowledge. Canon lives in `Context/` and `Intelligence/`.
- Run the scan after any substantial editing session and before relying on the dashboard.
- No live query layer in this vault, so the dashboard is static. Keep the `scan:` date current when you refresh.
