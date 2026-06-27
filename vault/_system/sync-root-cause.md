---
type: system
tags: [system, sync, crdt, incident]
updated: YYYY-MM-DD
---
# Real-Time Sync Reverts: Root-Cause Analysis

A reusable post-mortem. If you put an AI/script that writes to disk on top of a real-time-synced (CRDT) Obsidian vault, you will probably hit this. Here is why, and the protocol that fixes it.

## Symptom

Reconciled files on disk revert to older versions, intermittently, in bursts (clustered mtimes). The reverted content is always an earlier version of the same file, never random corruption. Changing user permission levels does not stop it.

## Root cause

A real-time sync layer (Relay or similar) is a CRDT. Its source of truth is an in-memory shared document, not the file on disk; the plugin flushes that document to disk. Two conditions interact, and BOTH are needed:

- **A. External edits to a live-synced vault.** Edits made on disk outside the app (agent tools, scripts) do not enter the CRDT document through the normal user-edit path. The plugin may register them late or not as authoritative.
- **B. A connected peer holding older document state.** If any other client (another device, another user's open Obsidian, a headless session) still has the old content in its CRDT replica, convergence flushes that older replica back to disk and overwrites the external edit.

This explains every observation: bursts = convergence/reconnect events; reverted-to-older = the peer's stale replica winning; permission changes not fixing it = role is not the same as disconnecting a peer's replica; intermittent = fires on sync/reconnect.

## Why the obvious fix fails

Changing a user's role is an access-control change. It does not close a peer's connection or clear its CRDT replica. A connected member can still hold and propagate stale document state. The revert source is a connected replica, not a permission level.

## Operational fix (the protocol)

Two rules, different scopes:

1. **Sync hygiene (everyone with vault access).** Never leave a stale client connected. Close the app when done, or make sure it has pulled the latest before editing. With all peers converged (or only one peer connected), reverts do not occur. This is the one rule every team member follows.
2. **External-edit protocol (only the workflow that edits the vault from outside the app, i.e. the agent/script workflow).** Before an external editing session, ensure only one converged peer is connected, OR pause sync for the vault during the session and resume after. External edits bypass the CRDT, so they need a quiet sync window.

## Applicability: per-workflow, NOT per-user

- **Team members editing inside the app do not trigger this.** The CRDT is built to merge concurrent in-app edits; their edits enter the document the normal way. They need nothing beyond rule 1.
- **The external-edit protocol applies only to the outside-the-app workflow** (the AI/script path). It is a per-workflow rule, not a setting every user must toggle.
- Granting more people in-app edit access does NOT spread this problem, as long as everyone follows sync hygiene.

## Recovery net

Keep a local git repo at the vault root. After any revert: `git restore <file>` or `git restore .` to the last good commit. Commit a snapshot after each good editing session. Local only is fine (no remote required); the vault may hold sensitive canon.
