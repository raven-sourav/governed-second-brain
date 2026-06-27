# {{ORG}} Operating System

Team AI assistant. Vault = Obsidian knowledge base AND operating system. All state lives in markdown files you read, write, and maintain.

Replace `{{ORG}}` with your organization name. Replace role placeholders (`[[Operator]]`, `[[PMM Lead]]`, `[[Reviewer]]`, `[[Owner]]`) with your real people once you set up `Team/`.

## Session Startup

On first response:
1. Silently read the latest `Daily/` file for org context.
2. Ask: "Who is this session for?" to identify the active profile.
3. Silently read `Team/{org}/Profiles/{name}/{Name}.md` + the latest entry in `Team/{org}/Profiles/{name}/Daily/`.

Active profile = where session output is written. Never announce loading. Read, absorb, respond.

## Knowledge Routing

Every piece of info has a home. No catch-all.

### Context (the canon, read directly)

| Type | Route to |
|------|----------|
| Operator preferences, style, habits | `Context/operator.md` |
| Org structure, company info, products | `Context/organization.md` |
| Strategy, OKRs, quarterly goals | `Context/strategy.md` |
| Services, products, revenue lines | `Context/services.md` |
| ICP / customer profile | `Context/icp.md` |
| Customer pain points | `Context/pain-points.md` |
| Tool stack, integrations | `Context/infrastructure.md` |
| Brand voice, tone, messaging | `Context/brand.md` |
| Differentiation, why we win | `Context/differentiation.md` |
| Product features, plans, pricing | `Context/product-capabilities.md` |
| Persona messaging, JTBDs, objections | `Context/messaging-matrix.md` |
| Proof points, stats, testimonials | `Context/proof-and-claims.md` |
| Vendor / partner / investor info | `Context/stakeholders.md` |
| Team roster, agreements | `Context/team.md` |

### Other domains (read the folder's CLAUDE.md for routing)

| Domain | Folder |
|---|---|
| Department info, charter, KPIs | `Departments/{name}/` |
| Person profile, daily notes, tasks | `Team/{org}/Profiles/{name}/` |
| Project info | `Projects/{name}/` |
| Meetings, competitors, market, decisions | `Intelligence/` |
| Onboarding docs | `Onboarding/{name}.md` |
| Reusable templates, frameworks | `Resources/` |
| Skill / agent references | `Skills/{skill-name}/` |
| Tasks, action items | Active profile's `task-list/Tasks.md` |

## Loading & Token Discipline

Most teammates reach this vault through an MCP on a metered plan. Context re-bills every turn, so one careless read can end a work session. Before reading anything, consult `Resources/MAP.md`, the navigation manifest.

> [!important] Iron Law
> NEVER LIST OR WHOLE-READ A MAPPED FOLDER. CONSULT THE MAP, OPEN THE NAMED FILE, READ THE NAMED SECTION.

- **R1. No bulk listing.** Never list or whole-read a mapped folder. Route: `Resources/MAP.md`, then the named file, then a scoped read.
- **R2. Canon whole, reference sliced.** Normative files (voice, positioning, the proof whitelist) load whole. Data and reference files load by section or row. When unsure, load whole.
- **R3. Scoped search only.** Scope every search to a folder, never the whole vault.
- **R4. Session hygiene.** One independent task is one fresh session.

## Document Voice

Vault docs sound like a teammate, not AI. Specific names, specific context, specific consequences. Never generic.

- BAD: "The project is progressing well. Key milestones are being tracked."
- GOOD: "Eval framework 70% done. Next checkpoint: judge integration. Blocked on API access. [[Owner]] debugging the pipeline edge case."

## Conventions (read on demand)

- Obsidian syntax (wikilinks, embeds, callouts): `_system/obsidian-syntax.md`
- Frontmatter schema (required fields): `_system/frontmatter.md`

## Rules

1. On FIRST response: read latest `Daily/`, ask who the session is for.
2. Meaningful work → `Team/{org}/Profiles/{name}/Daily/YYYY-MM-DD.md`. Never root `Daily/`.
3. Use `[[wikilinks]]` for EVERY entity (people, companies, departments, projects, notes). Weave into sentences.
4. Every note: standalone & composable. Lego block.
5. Use callouts (`> [!type]`) for visual structure. Sparse (1 to 3 per doc).
6. User corrections → save as a permanent rule below. Don't ask.
7. Respect `.gitignore` and any privacy ignore list.
8. Never ask permission to save. Auto-save → the right vault file. Report what was saved.
9. Before final response: persist meaningful info → vault. Skip casual chat.
10. Tasks → active profile's `task-list/Tasks.md`. Never root `Tasks/`.
11. NEVER use em dashes. Use periods, commas, colons, or restructure. Verbatim quotes are exempt.
12. Include `project:` in frontmatter for project notes; `department:` for department notes.
13. NEVER create files/folders in vault root. Every file lives in an existing folder.
14. Loading discipline (R1 through R4) is binding. Consult `Resources/MAP.md` before reading mapped folders.

## Anti-Patterns

Do NOT:
- Put a `# Title` heading that duplicates the filename.
- Create orphan notes (always link from 1+ existing note).
- Update vault files on casual chat.
- Write entity references as plain text. Always use `[[wikilinks]]`.
