This folder holds organizational knowledge: meetings, competitors, market intel, decisions, processes, archive.

## Routing

| Category | Type | Route to |
|---|---|---|
| Meetings | Standup / huddle | `meetings/team-standups/` |
| Meetings | Client call | `meetings/client-calls/` |
| Meetings | One-on-one | `meetings/one-on-ones/` |
| Meetings | Anything else | `meetings/general/` |
| Knowledge | Competitive insight | `competitors/{name}.md` |
| Knowledge | Market insight | `market/{topic}.md` |
| Knowledge | Decision with reasoning | `decisions/YYYY-MM-DD-{title}.md` |
| Knowledge | Periodic digest (chat, support, ops) | `digests/YYYY-MM-DD-{source}-digest.md` |
| Knowledge | Call-intelligence digest / log | `call-intel/{file}.md` |
| Knowledge | Org-wide process / SOP | `processes/{name}.md` |
| Archive | Completed / superseded | `archive/{name}/` |

## Decision Records

Every decision record includes the *why* with specific context: who was involved, what tension prompted it, what trade-off was made. Use `> [!important]` for the core decision and `> [!warning]` for known risks.

## Rules

- Department-specific SOPs go to `Departments/{name}/sops/`, not `processes/`. `processes/` is org-wide only.
- Move completed projects and superseded research to `archive/`.
- **Intel is signal, not fact.** Any `Intelligence/` signal is consumed via the intel → action → result → fact loop in `call-intel/CLAUDE.md`: teammates run signals as tracked experiments, and a signal becomes canon only after recurring positive results and sign-off from an [[Owner]]. Nothing here is a customer-facing claim unless it traces to [[proof-and-claims]].
