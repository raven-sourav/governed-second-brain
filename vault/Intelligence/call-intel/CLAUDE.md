This folder holds call-intelligence digests: synthesized signal from prospect conversations. It is the raw-signal layer, not the claim layer.

## The Iron Law

```
CALL-INTEL IS SIGNAL, NOT FACT. NOTHING HERE IS A CLAIM UNTIL IT HAS EARNED IT THROUGH AN EXPERIMENT, A RECURRING POSITIVE RESULT, AND SIGN-OFF.
```

A digest tells you what buyers *said* and what *might* be true. It does not tell you what *is* true. Treat every figure as a hypothesis to test, not a number to quote.

## How to consume these digests (binds every reader)

| Excuse a reader might make | Reality |
|---|---|
| "The digest says <N>% match ICP, so that's our ICP-match rate." | Figures are transcript-proxy and directional. Not a validated metric. Do not quote as fact. |
| "A named company said X, great testimonial." | Named-company quotes are internal call signal, not public testimonials. Never put them in customer-facing work. |
| "The digest says CompetitorA is weak at X." | Competitor specifics here are a dated snapshot. `Intelligence/competitors/` and [[proof-and-claims]] are the citation of record and override any digest mention. |
| "It's an internal doc, I'll pull the number into the deck." | Any customer-facing number, quote, or competitor claim must trace to [[proof-and-claims]]. If it is not whitelisted there, it does not ship. |

**Precedence on conflict:** `proof-and-claims.md` > `differentiation.md` / `competitors/` canon > any digest. A digest never overrides governed canon.

## The intel → action → result → fact loop

This is the point of the layer: teammates run the signals as experiments in their own initiatives, document what happened, and the ones that keep working get promoted to canon. Five states, one hard gate.

```
SIGNAL  →  EXPERIMENT (running)  →  RESULT (concluded)  →  CANDIDATE-FACT  →  [SIGN-OFF GATE]  →  CANON
```

1. **Signal.** A claim or pattern in a digest you want to act on (a pain to lead with, a competitor wedge, a buyer-language phrase, a packaging hypothesis).
2. **Experiment.** Turn it into a tracked test inside your initiative (an LP variant, an ad angle, a sequence, a battlecard line). Open a record from `experiments/_TEMPLATE.md`; add a row to `experiments/_REGISTER.md`. Status: `running`.
3. **Result.** When it concludes, record the action taken and the measured outcome with dates and the metric. Status: `concluded`, result `positive | negative | mixed`. Negative and mixed results stay logged.
4. **Candidate-fact.** A signal that produced a positive result at least twice, independently (different campaign, audience, or owner) becomes a `candidate-fact`. One good result is luck; recurrence is evidence.
5. **Sign-off gate (hard rule).** A candidate-fact becomes canon only after an [[Owner]] signs off. Until then it lives in `experiments/` and is never written into `Context/` canon or [[proof-and-claims]] as ACTIVE. No self-promotion.

**Where a ratified fact lands:**
- A metric or proof point → [[proof-and-claims]] (enters PENDING, ACTIVE on sign-off), with the experiment record as its source.
- Positioning / pain / buyer language → `Context/differentiation.md`, `Context/messaging-matrix.md`, or `Context/pain-points.md`.
- A competitor fact → the `Intelligence/competitors/{name}.md` profile AND [[proof-and-claims]].
- Mark the experiment `ratified` and link the canon location it fed.

The same loop applies to any `Intelligence/` signal, not just call-intel. This folder owns the mechanism.

## Conventions

- Every digest carries a "Consumption guard" callout at the top.
- New digests get `type: note`, `status: active`, `date:`, `tags: [call-intel, ...]`, and a `source:` line.
- Dated snapshots are never edited to "update" competitor facts. File a fresh digest and let `competitors/` canon hold the current view.
