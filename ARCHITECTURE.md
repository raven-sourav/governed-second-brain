# Architecture: the five layers

The model is five layers. Each one is a designed component with a job, a rule it runs on, and a specific failure it kills. They are presented bottom-up, because each layer only works when the one beneath it holds.

```
5  GOVERNANCE   what's true, what ships     capture automated, canon gated
4  AGENTS       who does the work           orchestrator + narrow agents
3  LOADING      what gets read, what cost   context engineering, for a team
2  ROUTING      where every fact lives      federated, grows at the edges
1  SUBSTRATE    what it's written on        markdown you own
```

---

## Layer 1. Substrate: what it's all written on

**Decision.** Plain markdown files on disk, with four things stacked on them: Obsidian as the human editor, a real-time sync layer for multiplayer editing, git underneath as a silent recovery net, and an MCP server as the agents' way in. One set of files. Humans and agents edit the same bytes.

**Rule.** The substrate must be readable by a person, a script, and an agent without conversion. Markdown is the only format that is all three at once.

**Kills:** the human-versus-machine split, and vendor lock-in.

This is why it is not a hosted wiki or a code-forge. A code-forge (e.g. GitHub) nails plain text and history but its collaboration model is the pull request: branch, commit, review, merge. That is correct for software and wrong for a content team editing live. The day you ask a non-engineer to resolve a merge conflict is the day they go back to a doc editor. So you keep git, but buried, where nobody has to see it. You get plain-text ownership, real history, real-time human editing, and a clean machine interface, all at once.

**The known failure (read [vault/_system/sync-root-cause.md](vault/_system/sync-root-cause.md)).** A real-time sync layer is usually a CRDT, and its source of truth is an in-memory shared document, not the file on disk. Edits made from **outside** the app's own edit path (an agent or script writing straight to disk) do not enter that in-memory document. If any peer holds stale state, convergence can overwrite your external edit. The fix is a boundary, not a setting: external-edit workflows pause sync during their window; humans close stale clients; git is the backstop. Normal human co-editing never triggers this, which is why the system scales safely to a whole team.

---

## Layer 2. Routing: where every fact lives

**Decision.** Every fact has exactly one home, and routing is **federated**: each folder carries its own `CLAUDE.md` that owns its rules. There is no master config that grows without bound.

**Rule.** To add to the system, you add a folder and its routing doc. You never edit the center. The system grows at its edges.

**Kills:** catch-all rot, and structural drift as the vault scales.

A shared brain dies the day it grows an "everything else" folder, because that is where canon goes to get duplicated and drift. Federated routing means a tenth folder is as findable as the first, and a second contributor extends the system instead of fighting its structure. Two sub-rules carry the weight:

- **Reference, don't copy.** Shared assets have one home; everything else points at it. No second copy to drift.
- **Source-of-truth precedence.** `disk doc > decision record > context file > the agent's memory > the agent's recall`. Memory loses to canon, every time. Before an agent cites a number from memory, it re-reads the file. "The memory says X" is not "X is true now."

The root `CLAUDE.md` holds the top-level routing table; each subfolder's `CLAUDE.md` refines it. See `vault/CLAUDE.md` and the per-folder `CLAUDE.md` files.

---

## Layer 3. Loading: what gets read, and what it costs

**Decision.** A navigation MAP (`vault/Resources/MAP.md`) sits above the content. Nothing gets read without consulting it first.

**Rule.** Never list or whole-read a mapped folder. Consult the MAP, open the named file, read the named section. Scope every search to a folder.

**Kills:** context blowout on a shared, metered brain.

This is context engineering, but applied to a **team**, not to one chatbot. On a shared vault reached through a metered MCP, context re-bills every turn. One teammate saying "read the competitive folder for context" makes the agent inhale dozens of files, blow the window, and end the session. So loading is a budget, enforced by four rules (the "R-rules" in `vault/CLAUDE.md`):

- **R1. No bulk listing.** Route through the MAP, then the named file, then the section.
- **R2. Canon whole, reference sliced.** Normative files load in full; data files load by the row you need. When unsure, load whole.
- **R3. Scoped search only.** Every search is scoped to a folder, never the whole vault.
- **R4. Session hygiene.** One independent task is one fresh session.

The MAP is hand-maintained. Obsidian has no live query layer here, so keep its `scan:` date current.

---

## Layer 4. Agents: who does the work

**Decision.** One orchestrator on a schedule, narrow single-job agents underneath, and the layer is open: any team member can add an agent, agents coordinate through shared context instead of calling each other, and every agent improves from its own session logs.

**Rule.** One job and one failure mode per agent. Handoffs are inspectable files. No agent talks to another agent directly.

**Kills:** drift, runaway, unattributable output, and shadow AI.

Three properties make this work:

**A. An agent is a file, and it's born governed.** Adding an agent is not an integration project. It is a markdown file in a folder: a system prompt, its tool list, its rules. Because routing is federated (Layer 2), a teammate ships their own agent without touching the core. And it inherits the substrate, the loading budget, and the governance loops automatically, because those are properties of the vault, not the agent. You do not onboard an agent. You drop it in, and it is already under the same laws as every other one. That is the line between adding agents and accumulating shadow AI.

**B. Agents coordinate through shared context, not API calls. The vault is the bus.** They never message each other. They read and write the same files. A messaging agent writes a brief to disk; a copy agent reads that brief; a review agent reads the draft. The handoff is a named artifact (`brief -> spec -> draft -> review`), not a function call between services. There is no integration between agents because the substrate is the integration. This is also why subagent isolation works: a subagent never inherits the parent's context; the orchestrator hands it exactly the files it needs and nothing else. Narrow context in, inspectable artifact out.

**C. Agents improve from their own session logs, on a leash.** Every run drops a receipt (see [vault/_system/ai-usage/RECEIPT-SPEC.md](vault/_system/ai-usage/RECEIPT-SPEC.md)) to a shared path: skill, task, revision rounds, artifact, validation score. That receipt stream feeds a per-agent self-improvement loop: a periodic evaluation pass against a gold standard, a log of shipped outcomes, and an append-only lessons file the agent **writes to itself**. The agent proposes what it learned. It does not enact it. A human ratifies which lessons become operative. That is Layer 5's law reaching down: capture automated, canon gated.

**The orchestrator's five rules** (learned by breaking it):

1. The daily log is **state, not a changelog.** A no-op run writes zero bytes.
2. **Today's file is today only.** No dragging yesterday forward.
3. **The cadence is the error handling.** Hard budget per run; die mid-flight and the next run resumes; no retry loops.
4. **Never go silent.** Narrate every tool batch or the session times out with the report unwritten.
5. **Verify content, not existence.** "The file exists" is the most common lie an agent tells you.

See `operator/operator-prompt-template.md` for a full, placeholder-driven cadence-agent spec.

---

## Layer 5. Governance: what's true and what ships

**Decision.** Four loops sit above the agents, all on one law: **capture automated, canon gated.** The machine captures everything. It decides nothing.

**Rule.** Nothing an agent produces becomes canon, or a customer-facing claim, without passing a loop that ends in a named human.

**Kills:** the scariest failure of generative AI, a plausible number quietly laundering itself into a claim.

**The four loops:**

1. **Signal is not fact.** Intel runs `signal -> experiment -> result -> candidate-fact -> human sign-off -> canon`. A buyer quote or competitor move is a hypothesis, not a number to quote. It earns candidate status only after a positive result twice, independently (different campaign, audience, owner). One result is luck; recurrence is evidence. Canon only on sign-off. Negative results stay logged so nobody re-runs a dead end. (See `vault/Intelligence/call-intel/CLAUDE.md`.)

2. **The guardrail is a table, not a principle.** "Be rigorous" leaks. A rationalization table holds, because it bans the exact sentence someone is about to write:

   | The excuse | The reality |
   |---|---|
   | "The digest says <N>% match ICP, so that's our rate." | Directional proxy, not a metric. Don't quote. |
   | "A named customer said it, great testimonial." | Internal signal, not a public testimonial. Doesn't ship. |
   | "It's an internal doc, I'll pull the number into the deck." | Not on the approved-claims list. Doesn't ship. |

   The failure always shows up as a specific sentence, never an abstract lapse. Build the table from your own real leaks.

3. **Engines calibrate on a leash.** Each agent re-checks periodically against a gold standard and files candidate lessons automatically. A human decides which become operative.

4. **Agents grade their work, never their outcomes.** Every run writes a receipt whose status means "reached the terminal step," not accepted, shipped, or good. Those signals come from your campaign ledger and real connectors, somewhere the agent cannot reach.

Across all four sits a routing queue (see [vault/_system/queue/QUEUE-SPEC.md](vault/_system/queue/QUEUE-SPEC.md)): anything needing a person becomes an item with an auto-proposed assignee; status changes are proposed from evidence and confirmed by a human; silence never auto-closes anything.

**The agents can write everything and decide nothing.** That one line is why it is safe to hand them the source of truth.

---

## The meta-skill: how the rules themselves are written

The governance only holds because the rules are written to hold. The pattern, applied to every skill and spec in the vault:

- **One Iron Law per skill.** Exactly one bright-line rule, one sentence, no qualifiers. A skill with five "critical" rules has zero.
- **A rationalization table built from real failures**, not imagined ones. It catches the surface-form sentence the model actually emits.
- **A red-flags list of literal strings that mean STOP** ("should work now," "looks good," "probably fine").
- **Verbatim cite, never paraphrase.** When a skill applies a rule from a canonical doc, it quotes the line. The cited line is the contract. Paraphrase drifts.
