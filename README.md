# The Governed Second Brain

A replication kit for running a marketing team (or any knowledge team) on a shared, agent-operated second brain that humans and AI edit together, without the AI inventing facts.

> The story behind it, why each layer exists and what broke before it did, is in **[The Traction Point](https://thetractionpoint.substack.com/)**: *Build with Claude Code for PMMs #1.5 — The Governed Second Brain*.

This is not a note-taking template. It is an **operating system**: a plain-markdown vault that a dozen people and a handful of agents share, where state is written, routed, validated, and acted on. It ships the architecture, the routing model, the loading discipline, the agent design, and the governance loops. It does **not** ship anyone's proprietary content or copy/messaging engines. You bring those.

> A knowledge base is something you consult. An operating system is something you run.

---

## The model, in five layers

```
┌──────────────────────────────────────────────────────────┐
│ 5  GOVERNANCE   what's true, what ships    capture          │
│                                            automated,       │
│                                            canon gated      │
│ 4  AGENTS       who does the work          orchestrator +   │
│                                            narrow agents    │
│ 3  LOADING      what gets read, what       context          │
│                 it costs                   engineering,     │
│                                            for a team       │
│ 2  ROUTING      where every fact lives     federated,       │
│                                            grows at edges   │
│ 1  SUBSTRATE    what it's written on       markdown you own │
└──────────────────────────────────────────────────────────┘
```

Read it bottom-up. Each layer only works because the one beneath it holds. Full walkthrough in [ARCHITECTURE.md](ARCHITECTURE.md).

1. **Substrate** — plain markdown on disk, with Obsidian as the human editor, a real-time sync layer for multiplayer editing, git underneath as a silent recovery net, and an MCP server as the agents' way in. One set of files, edited by people and machines alike.
2. **Routing** — every fact has exactly one home, and routing is federated: each folder carries its own `CLAUDE.md` that owns its rules. You extend the system by adding a folder, never by editing a central config.
3. **Loading** — a navigation MAP sits above the content. Nothing gets whole-read. This keeps a shared, metered AI brain from blowing its context window on one careless read.
4. **Agents** — one orchestrator on a cadence, narrow single-job agents underneath. Anyone can add an agent (it is a markdown file). Agents coordinate through the vault, not through each other. Each improves from its own session logs, on a leash.
5. **Governance** — four loops, all on one law: **capture automated, canon gated.** Agents can write everything and decide nothing. A named human ratifies what becomes canon.

---

## What's in this repo

```
governed-second-brain/
  README.md            you are here
  ARCHITECTURE.md      the five layers in depth
  FRICTION.md          the hard parts of replicating this, and how the kit handles each
  LICENSE              MIT
  vault/               the Obsidian vault skeleton you copy and fill
    CLAUDE.md          the root operating instructions (genericized)
    Context/           your canon (empty section-skeleton templates)
    Intelligence/      meetings, competitors, decisions, the intel -> fact loop
    Departments/       one folder per function, each with its own routing
    Resources/         reusable frameworks, templates, the navigation MAP
    Skills/            agent + skill design (narrow agents, engine-evolution loop)
    _system/           admin tooling: health scan, queue spec, usage receipts, dashboard
    Daily/ Team/ Projects/ Onboarding/
  specs/               portable specs: frontmatter, queue, run-receipt, sync root-cause
  operator/            a generic cadence-agent (Operator) prompt template
  dashboard/           the snapshot -> JSON -> static dashboard build approach
```

Everything in `vault/` is a template. The canon files are empty on purpose. You fill them with your own ICP, positioning, and claims before the agents are useful.

---

## Prerequisites

- **[Obsidian](https://obsidian.md)** as the human editor (free).
- **A real-time sync layer** for multiplayer editing. This kit was built on a CRDT-based sync (Relay), but any real-time markdown sync works. Read [FRICTION.md](FRICTION.md) first: external (agent/script) edits race the CRDT and need a protocol.
- **git**, local, as the recovery net. No remote required; the vault holds sensitive canon. Commit a snapshot after each editing session.
- **An MCP server** that exposes the vault to your AI client (e.g. Claude). This is what lets agents read and write the same files your team edits.
- **An AI coding/agent client** (e.g. Claude Code) to run the agents and the Operator.

---

## How to replicate (the short version)

1. **Copy `vault/` to a new folder** and open it in Obsidian.
2. **Read `vault/CLAUDE.md`.** It is the source of truth for every convention: routing, frontmatter, loading discipline, voice, rules. Customize the org name and roles.
3. **Fill your canon.** Work through `vault/Context/` (icp, pain-points, differentiation, product-capabilities, messaging-matrix, proof-and-claims, brand). These are empty skeletons. Until they are filled, agents have nothing to ground on.
4. **Wire git.** `git init` inside the vault. Commit. This is your revert backstop.
5. **Wire sync + MCP.** Connect your sync layer and your MCP server. Read [FRICTION.md](FRICTION.md) and adopt the external-edit protocol before any agent writes to the vault.
6. **Maintain the MAP.** `vault/Resources/MAP.md` is the navigation manifest agents consult before reading. Keep it current; it is hand-maintained (no Dataview).
7. **Add the Operator.** Render `operator/operator-prompt-template.md` with your placeholders and schedule it. It maintains the vault on a cadence.
8. **Add your own agents.** Drop a markdown file into `vault/Skills/`. It inherits the substrate, the loading budget, and the governance loops automatically.
9. **Stand up governance.** Adopt the four loops in [ARCHITECTURE.md](ARCHITECTURE.md) (Layer 5). Nothing an agent produces becomes a customer-facing claim without a named human's sign-off.
10. **(Optional) Add the dashboard.** See `dashboard/` for the snapshot -> JSON -> static-site build approach.

---

## What this kit deliberately does NOT include

- Any real org's canon, claims, competitor intel, customer data, or metrics.
- Proprietary messaging/copy generation engines. The kit ships the **scaffolding and governance** that any such agent plugs into, not the engines themselves.
- A one-command bootstrap. Setup is several wired components. [FRICTION.md](FRICTION.md) is honest about that.

---

## License

MIT. See [LICENSE](LICENSE). Use it, fork it, run your team on it.
