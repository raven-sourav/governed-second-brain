# Specs

The portable specs that govern the vault. These are the reusable, copy-pasteable pieces of the system. The working copies live inside the vault skeleton at `vault/_system/`; they are indexed here so you can read them as standalone documents.

| Spec | Location | What it defines |
|---|---|---|
| Frontmatter schema | [`../vault/_system/frontmatter.md`](../vault/_system/frontmatter.md) | The YAML every note opens with. |
| Obsidian syntax | [`../vault/_system/obsidian-syntax.md`](../vault/_system/obsidian-syntax.md) | Wikilink / callout / embed conventions. |
| Queue spec | [`../vault/_system/queue/QUEUE-SPEC.md`](../vault/_system/queue/QUEUE-SPEC.md) | The needs-attention human-routing layer. |
| Run receipt spec | [`../vault/_system/ai-usage/RECEIPT-SPEC.md`](../vault/_system/ai-usage/RECEIPT-SPEC.md) | What an agent logs at its terminal step. Feeds the self-improvement loop. |
| Sync root-cause | [`../vault/_system/sync-root-cause.md`](../vault/_system/sync-root-cause.md) | The CRDT external-edit revert problem and the two-tier protocol that fixes it. Read before wiring an agent to a synced vault. |

These five are the load-bearing specs. Everything else in the kit is structure and templates around them.
