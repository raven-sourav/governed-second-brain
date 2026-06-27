# Dashboard

A static dashboard for the vault. There is no live query layer, so the dashboard is a **snapshot**: a script reads the vault, emits JSON, and a second script renders a single static HTML file. It is only as fresh as your last build. Wire it to a scheduled build or run it after each editing session.

## The build chain

```
vault  ->  build-snapshot.py  ->  company.json  ->  build-dashboard.py  ->  index.html
```

The two scripts live in the vault at `vault/_system/dashboard/`:

- [`build-snapshot.py`](../vault/_system/dashboard/build-snapshot.py) — reads vault structure and frontmatter (never raw canon content), writes a JSON snapshot.
- [`build-dashboard.py`](../vault/_system/dashboard/build-dashboard.py) — reads the snapshot, renders static HTML.

## Run it

```bash
mkdir -p dashboard/data dashboard/dist
python3 vault/_system/dashboard/build-snapshot.py  > dashboard/data/company.json
python3 vault/_system/dashboard/build-dashboard.py dashboard/data/company.json > dashboard/dist/index.html
```

A sample snapshot is in [`data/company.sample.json`](data/company.sample.json) so you can render the dashboard before your vault has real content.

## Deploy

Any static host works (the `dist/` output is a single self-contained HTML file). Commit the JSON snapshot, build on deploy. Keep real metrics out of a public repo: the snapshot reads structure and dates, not canon content, but review `company.json` before publishing it anywhere.
