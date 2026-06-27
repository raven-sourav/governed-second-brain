---
type: reference
tags: [obsidian, syntax, conventions]
---

# Obsidian Syntax Conventions

## Wikilinks

Use `[[Note Name]]` for every entity: people, companies, departments, projects, notes. Weave them into sentences, never as bulleted lists of bare links.

- GOOD: "[[PMM Lead]] is debugging the pipeline edge case that blocks [[Project-Alpha]]."
- BAD: "Related: [[PMM Lead]], [[Project-Alpha]], [[Pipeline]]"

## Callouts

Use sparingly (1 to 3 per doc) for visual structure:

```
> [!important] The core decision or non-negotiable.
> [!warning] A known risk or failure mode.
> [!note] A side note.
> [!tip] An opportunity.
```

## Embeds

`![[Note Name]]` embeds another note. `![[Note Name#Heading]]` embeds a section.

## House style

- No em dashes. Use periods, commas, colons, or restructure.
- No `# Title` heading that duplicates the filename.
- Every note links from at least one other note. No orphans.
