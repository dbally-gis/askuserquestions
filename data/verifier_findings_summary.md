# What the second agent caught: data summary

Generated 2026-12-06 from `verifier_findings.json`.

- 1,665 independent review events across 95 workshop projects
- 451 FAIL, 128 PARTIAL, 1,086 PASS, so about 35% of reviews sent work back or attached findings
- 1,236 itemised findings

## Top 5 patterns

| # | Category | Findings | What it looks like |
|---|---|---|---|
| 1 | Logic or state bug | 297 | Stale or lost state, races, wrong calculations. Example: every card fusion silently discarded the queued card. |
| 2 | UI layout break | 182 | Captions colliding with art, buttons overflowing in large-text mode, controls hidden under hardware edges. |
| 3 | Wording or factual error | 145 | Help text naming the wrong destination, a date off by one year, stale copy that contradicted the code. |
| 4 | Polish and feel | 131 | Audio crossfades that were not equal-power, legibility at 1-bit resolution, balance that gave one dominant strategy. |
| 5 | Input or edge case | 126 | Keyboard focus lost after a grid change, Enter acting on a face-down card, double-clicks reusing a counter. |

The categories that most bear on trust are smaller but sharp:

- **Claimed done, not done:** 116
- **Hollow or missing test:** 90
- **Overclaim beyond evidence:** 89
- **Regression from a fix:** 33
- **Leak or exploit:** 27

Taken together, 295 findings (24%) are about the builder's account of the work rather than the work itself: claimed done but not done, hollow tests, and overclaims.

## Three most surprising findings

1. **Tests that could not fail.** In one game, the tests compared each face against the very function that picked it, so a wrong world could never fail. One change needed four fresh verifier rounds to pass. In another project, a benchmark's checks used Swift `assert`, which optimized builds compile out, so they had never run.
2. **"Typecheck passes" was false.** Several hand-offs said the typecheck passed. A fresh reviewer ran the compiler and got 14 errors. In the same project, a headline 65% baseline turned out to be a 60-seed artifact; on held-out seeds it was about 52%.
3. **Invented facts attached to real evidence.** A satellite explainer attached fabricated place names and coordinates to real NASA photos. A prior-art report called a concept plausibly novel until an adversarial verifier found an issued patent covering its core feature, and the verdict flipped to no-go.

## Honest limits

- **Self-reported.** Every event comes from notes the agents wrote themselves, not from reviewer transcripts.
- **Concentrated.** Ten projects supply 77% of events, and relic-rack-v3 alone supplies 381. Many projects recorded no verifier at all.
- **Reviewer model mostly unrecorded.** Most events say only "fresh verifier", so the data cannot answer whether a different model catches more.
- **Builder pass rates are not comparable.** Codex-built work shows mostly PASS, but its workflow logged many routine release-check passes.
- **Stated counts exceed itemised ones.** 27 events state 119 more findings than they list. 24 non-PASS events itemise nothing.
- **Approximate categories.** Categories come from keyword rules over extraction tags, so borderline items could belong to a neighbouring category.
- **Wrong direction is a blind spot.** Of 10 recorded wrong-approach failures, the owner caught 8 and an independent reviewer caught 1. Verifiers check the contract, not whether the contract was the right one.
- **Reflections kept separate.** In REFLECTIONS.jsonl, 319 of 564 lines mention a separate review, but only 93 say it caught something specific. These lines are excluded from the event totals.
