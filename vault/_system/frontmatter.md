---
type: reference
tags: [frontmatter, schema, conventions]
updated: YYYY-MM-DD
---

# Frontmatter Schema

Every vault note opens with YAML frontmatter.

## Template

```yaml
---
type: meeting
date: 2026-01-21
project: Project-Alpha
department: PMM
status: completed
tags: [tag1, tag2]
---
```

## Standard fields

| Field | Required | Notes |
|---|---|---|
| `type` | Yes | One of: `meeting`, `decision`, `context`, `note`, `daily`, `task`, `skill`, `project`, `competitor`, `reference` |
| `date` | Yes | ISO format `YYYY-MM-DD` |
| `status` | Yes | One of: `active`, `completed`, `in-review`, `draft`, `archived` |
| `tags` | Yes (2+) | Specific tags, not generic. |
| `project` | When applicable | Wikilink target if part of a project |
| `department` | When applicable | The function this note relates to |
| `priority` | Optional | `high`, `medium`, `low` |
| `updated` | Optional | For reference files that get refreshed |

## Most-missed fields

`project:` and `department:` are commonly skipped. Always include them when relevant. The reporting agents key off these for filtering.
