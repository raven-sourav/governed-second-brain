#!/usr/bin/env bash
# Health scan for the vault. Run from the vault root:  bash _system/health-scan.sh
# Outputs basic freshness metrics and integrity sentinels. No live query layer, so this is the refresh mechanism.
# Genericized template. Extend the checks to your own canon and governance.

set -euo pipefail
VAULT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$VAULT_ROOT"

echo "== Vault health scan =="
echo "root: $VAULT_ROOT"
echo

echo "-- Canon freshness (Context/) --"
# Flags canon files not touched in 30+ days. Fill in your own staleness policy.
find Context -name '*.md' -type f -mtime +30 2>/dev/null | sed 's/^/  STALE: /' || true
echo

echo "-- Orphan check (notes with no incoming wikilink) --"
# Lightweight heuristic: list notes whose basename never appears as [[name]] anywhere.
for f in $(find Context Intelligence Departments Resources -name '*.md' -type f 2>/dev/null); do
  base="$(basename "$f" .md)"
  if ! grep -rqF "[[$base" . --include='*.md' 2>/dev/null; then
    echo "  ORPHAN: $f"
  fi
done
echo

echo "-- Integrity sentinel (sync-revert canary) --"
# Place a sentinel line in a known file after each session; if it vanished, a revert ate it.
SENTINEL_FILE="_system/.sentinel"
if [ -f "$SENTINEL_FILE" ]; then
  echo "  sentinel present: $(cat "$SENTINEL_FILE")"
else
  echo "  NOTE: no sentinel file. Create _system/.sentinel after an editing session to detect reverts."
fi
echo

echo "-- Eval-harness staleness (Skills/*/engine-evolution) --"
grep -rl 'last-run:' Skills 2>/dev/null | while read -r f; do
  echo "  $f -> $(grep -m1 'last-run:' "$f")"
done || true
echo

echo "Scan complete. Update Resources/MAP.md scan date and any dashboard snapshot."
