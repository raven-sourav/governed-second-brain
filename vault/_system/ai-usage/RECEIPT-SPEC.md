---
type: system
tags: [ai-usage, receipt, instrumentation]
updated: YYYY-MM-DD
---
# Run Receipt Spec

The single source of truth for what an agent logs when it finishes a task. One JSON line per run, appended to the synced vault. This is the instrumentation that makes the AI-usage report and the agent self-improvement loop possible. It works for agents in the shared vault AND for local copies, because the receipt is written to the synced vault path.

## Where it goes

`_system/ai-usage/raw/<user>/runs.jsonl` (append one line per run).

## Schema (one JSON object per line)

| Field | Who fills it | Notes |
|---|---|---|
| `run_id` | agent | unique, e.g. `r-20260612-091441-307` |
| `ts_end` | agent | ISO UTC, when the terminal step ran |
| `user` | config | slug from your usage config |
| `agent` | agent | which agent ran |
| `skill` | agent | e.g. `messaging`, `copy`, `audit` |
| `task` | agent | short free-text description |
| `type` | agent | `email-campaign`, `landing-page`, `social`, `brief`, `audit`, etc. |
| `project` | agent or null | campaign slug, or null |
| `status` | agent | `produced` (reached terminal + artifact) or `escalated` (flagged to human) |
| `validator` | agent or null | the band/score, e.g. `ship-ready 9.1`; null if not validated |
| `rounds` | agent | revision rounds before the terminal step |
| `tokens` | best effort / null | usually null; enrich later from session logs |
| `artifact` | agent | path or URL of the produced deliverable |

`status` means the agent reached its terminal step. It does NOT mean accepted, shipped, or good. Those are separate signals (a campaign ledger + connectors), never the agent's claim.

## The append (the agent runs this at its terminal step)

```bash
cat >> "$VAULT/_system/ai-usage/raw/$USER/runs.jsonl" <<JSON
{"run_id":"r-$(date +%Y%m%d-%H%M%S)-$RANDOM","ts_end":"$(date -u +%FT%TZ)","user":"$USER","agent":"example","skill":"copy","task":"Q3 nurture emails","type":"email-campaign","project":null,"status":"produced","validator":"ship-ready 9.1","rounds":2,"tokens":null,"artifact":"Drafts/nurture-emails.md"}
JSON
```

Keep it one line of valid JSON. The report tolerates missing optional fields.

## What is NOT in scope

- `tokens`/cost precision: enriched later from session logs.
- `shipped` / `outcome`: never on the receipt. They come from the campaign ledger + real connectors. **Agents grade their work, never their outcomes.**
