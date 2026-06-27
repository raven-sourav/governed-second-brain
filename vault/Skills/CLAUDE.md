Agents and skills for the OS. An agent is a single markdown file (a system prompt, a tool list, its rules) in its own folder. Drop it in; it is discovered, and it inherits the substrate, the loading budget, and the governance loops automatically. You do not onboard an agent; you drop it in and it is already under the same laws as every other one.

## Design rules (the narrow-agent model)

- **One job, one failure mode per agent.** Focused agents beat general ones; long-running agents drift. Keep them narrow and short-lived.
- **Agents coordinate through the vault, not through each other.** Handoffs are named artifacts on disk (`brief -> spec -> draft -> review`), never a call between agents. The substrate is the integration.
- **Subagent isolation.** A subagent never inherits the parent's context. The orchestrator hands it exactly the files it needs and nothing else.
- **One folder per agent/skill**, folder name matches the slug (kebab-case).

## Engine-evolution (self-improvement, on a leash)

Each production agent carries a self-improvement loop fed by its own run receipts (see `_system/ai-usage/RECEIPT-SPEC.md`):

- `eval-harness.md` — a periodic calibration pass against a gold standard, with a `last-run:` stamp the health scan checks.
- `feedback-loop.md` — shipped-outcome capture (by channel, segment), rolled up periodically.
- `lessons.md` — append-only. New entries enter as `status: candidate`. The agent writes candidates from its own scorecards; a human ratifies which become operative.

The loop feeds itself; a human still ratifies. This is the governance law reaching into the agents: **capture automated, canon gated.**

## Writer skills (lightweight)

Lightweight, operator-customized reference skills (notes, strategy, examples), not full engines. Structure: `{skill}/notes.md`, `strategy.md`, `references/{topic}.md`. See `example-writer/` for the shape.

## Note

This kit ships the agent SCAFFOLDING, not proprietary generation engines. Bring your own messaging/copy engines; they plug into this design and inherit these rules.
