# Friction: the hard parts of replicating this

This kit is honest about what makes replication non-trivial. Each item below is a real friction point from running the system, with how the kit addresses or flags it. Read this before you wire anything to a live, synced vault.

---

## 1. The CRDT external-edit race (read this first)

**The friction.** A real-time sync layer (Relay or similar) is usually a CRDT. Its source of truth is an in-memory shared document, not the file on disk. When an agent or script writes **straight to disk** (outside the app's own edit path), that edit may not enter the in-memory document. If any other peer holds stale state, convergence can silently overwrite your external edit, reverting files to an older version in bursts. Changing user permissions does NOT fix it; the revert comes from a connected stale replica, not a permission level.

**How the kit handles it.** [vault/_system/sync-root-cause.md](vault/_system/sync-root-cause.md) carries the full root-cause analysis and a two-tier protocol:
- **Sync hygiene (everyone):** never leave a stale client connected. Converge or close.
- **External-edit protocol (only the agent/script workflow):** pause sync during the external editing window, let edits land, then resume and let sync converge with the new version as latest.
- **git restore is the backstop**, always.

Normal human co-editing never triggers this. The risk lives entirely in the edit-from-outside-the-app path.

---

## 2. Metered context cost on a shared brain

**The friction.** Reached through a metered MCP, context re-bills every turn. One careless "read the whole folder" blows the window, costs real money, and ends a session. This is invisible until it bites a teammate mid-task.

**How the kit handles it.** Layer 3 (Loading). The navigation MAP (`vault/Resources/MAP.md`) plus the R1-R4 rules in `vault/CLAUDE.md` make loading a budget. The MAP is **hand-maintained** (no Dataview / live-query layer in plain Obsidian), so keep its scan date current.

---

## 3. Empty canon

**The friction.** Every file in `vault/Context/` ships **empty**, as a section skeleton. Until you fill your ICP, pain points, differentiation, product facts, messaging matrix, and approved-claims list, the agents have nothing to ground on and will produce generic or wrong output.

**How the kit handles it.** The skeletons name every required section so you know what to fill. Treat filling the canon as step zero, before you trust any agent output.

---

## 4. Hardcoded paths

**The friction.** A real vault accumulates absolute local paths (`~/Projects/...`), host names, and machine-specific assumptions that do not transfer.

**How the kit handles it.** All such paths are parameterized to `{{PLACEHOLDER}}` or made relative. Search the kit for `{{` to find everything you must set.

---

## 5. The static dashboard needs a manual build

**The friction.** There is no live query layer. The dashboard is a snapshot: a script reads the vault, emits JSON, and a static site renders it. It is only as fresh as your last build.

**How the kit handles it.** `dashboard/` ships the snapshot -> JSON -> static-build approach with sample empty data and a README. Wire it to a scheduled build or run it after each editing session.

---

## 6. MCP + sync + host setup is not one click

**The friction.** Standing up the MCP server, the sync layer, and any hosting is several wired components, not a single install. Interactively-authenticated MCP servers may also be absent in headless/cron runs.

**How the kit handles it.** Prerequisites are listed in the README. If you want a guided path, the Obsidian "os-mcp" / "os-setup" style skills (community) automate parts of this. The kit does not assume them.

---

## 7. The proprietary engines are intentionally excluded

**The friction.** A real deployment has domain-specific generation engines (messaging, copy) that are proprietary and confidential. They are NOT in this kit.

**How the kit handles it.** It ships the **scaffolding and governance** those engines plug into: narrow-agent design, named-artifact handoffs, the engine-evolution self-improvement loop, the run-receipt spec, and the governance loops. Bring your own engines; they inherit the laws.

---

## 8. No one-command bootstrap

**The friction.** Replication is a sequence: copy the vault, fill the canon, wire git + sync + MCP, maintain the MAP, schedule the Operator, stand up governance. There is no `npx create` that does it all.

**How the kit handles it.** The README's 10-step replication path is the closest thing to a script. Follow it in order. Completeness over shortcuts: finish one layer before adding the next.
