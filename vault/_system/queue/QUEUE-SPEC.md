---
type: system
tags: [queue, alerts, needs-attention]
updated: YYYY-MM-DD
---
# Queue Spec (needs-attention items)

The cross-cutting human-routing layer. Anything that needs a person (a sign-off, a review, an interesting finding, a stalled open loop) becomes one item here, with an assignee. An [[Owner]] owns the master queue and runs the cadence; each person has their own view (filter by assignee).

## Where items live

`_system/queue/items/<date>-<slug>.md`, one markdown note per item. The dashboard generator reads their frontmatter.

## Item frontmatter

```yaml
---
type: queue-item
qtype: signoff | review | finding | open-loop
title: short human title
assignee: <user-slug>
status: pending | in-progress | done | dropped
priority: normal | high
raised: YYYY-MM-DD
due: YYYY-MM-DD
source: e.g. "meeting 2026-05-26" / "agent run r-..." / "CI refresh"
link: vault path or URL to the thing to act on
---
One or two lines of context.
```

## How items get created (no manual chore)

- **Meetings / intake (ingest):** "Validate the X claim" becomes a `signoff`/`open-loop` item with the assignee proposed from the source text, auto.
- **Agent / CI findings:** a stale claim, a new competitor, a brief ready for review becomes a `finding`/`review` item.
- **Cadence:** the periodic check creates/refreshes items and proposes status changes.

The assignee is proposed from the source text; nobody assigns by hand.

## Lifecycle

`pending -> in-progress -> done` or `dropped`. The cadence proposes transitions from evidence (a linked file was edited, a campaign closed); a human confirms. **Silence never auto-closes; it flags stale and asks.** Done/dropped items drop off the active queue (kept for the resolution report).

## Cadence ownership

- **Periodic:** an [[Owner]] reviews the master queue, confirms progress, nudges owners.
- **Monthly:** resolution sweep, produces the follow-through report.
