---
type: context
status: active
tags: [canon, proof, claims, governance]
updated: YYYY-MM-DD
---

# Proof and Claims

The whitelist of what may ship. This file is the citation of record. If a number, quote, stat, or competitor claim is not ACTIVE here, it does not go in customer-facing work. Canon beats every digest and every agent.

> [!important] The Iron Law
> NOTHING SHIPS AS A CLAIM UNLESS IT IS LISTED HERE AS ACTIVE.

## Claim lifecycle

```
PENDING  ->  [Owner sign-off]  ->  ACTIVE  ->  (RETIRED when stale)
```

A claim enters PENDING when an experiment produces a candidate-fact (see `Intelligence/call-intel/CLAUDE.md`). An [[Owner]] moves it to ACTIVE. Stale claims go RETIRED, never silently deleted.

## Active claims

| Claim | Number / quote | Source | Status | Owner | Last verified |
|---|---|---|---|---|---|
| <example> | <N>% / "<quote>" | <experiment or system of record> | ACTIVE | [[Owner]] | YYYY-MM-DD |

## Pending claims

| Claim | Candidate evidence | Experiment | Status |
|---|---|---|---|
| <example> | positive twice, independently | <experiment file> | PENDING |

## Competitive claims

Competitor facts ship only if they trace to a profile in `Intelligence/competitors/` AND are listed here. Dated digest mentions are not claims.

| Claim about | Statement | Source profile | Status |
|---|---|---|---|
| CompetitorA | <statement> | competitors/CompetitorA.md | ACTIVE / PENDING |
