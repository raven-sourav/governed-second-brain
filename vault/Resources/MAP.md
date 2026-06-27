---
type: reference
tags: [map, navigation, loading-discipline]
scan: YYYY-MM-DD
---
# Navigation MAP

The loading manifest. Consult this BEFORE reading any mapped folder. This is what keeps a shared, metered AI brain from blowing its context window on one careless read.

> [!important] Iron Law
> NEVER LIST OR WHOLE-READ A MAPPED FOLDER. CONSULT THIS MAP, OPEN THE NAMED FILE, READ THE NAMED SECTION.

Keep the `scan:` date current. This MAP is hand-maintained; plain Obsidian has no live query layer.

## Load rules

- **R1. No bulk listing.** Route through this MAP, then the named file, then a scoped read.
- **R2. Canon whole, reference sliced.** Normative files load whole; data files load by section/row. When unsure, load whole.
- **R3. Scoped search only.** Scope every search to a folder, never the whole vault.
- **R4. Session hygiene.** One independent task is one fresh session.

## Folder map

| Folder | Load how | Token note |
|---|---|---|
| `Context/` | Canon. Load the named file whole. | Each file is small and normative. |
| `Intelligence/competitors/` | One profile file at a time. | Never whole-read the folder. |
| `Intelligence/call-intel/` | Open the named digest; slice the section. | Logs are large. SLICE only. |
| `Departments/{name}/` | README whole; one SOP at a time. | |
| `Skills/{name}/` | Read the skill's own CLAUDE.md first. | Never bulk-read a skill folder. |
| `Resources/` | Frameworks/templates one file at a time. | |
| `_system/` | Admin only. Specs load whole; data slices. | Not canon, not content. |

Fill in real per-file pointers as your vault grows. The MAP is the cheapest insurance you have against context blowout.
