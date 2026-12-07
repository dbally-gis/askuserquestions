# Feynman gaps — evidence summary (generated 2026-12-06)

Data: `data/feynman_gaps.json`. The records run from 2026-10-11 to 2026-12-06, about eight weeks.

## Totals

- 912 raw "Feynman gap:" lines. Six rule-template lines were dropped before counting.
- 812 unique gaps from 63 projects, after exact-text dedupe that folds in copies from forked projects.
- 2 vacuous gaps: they restate what was checked without naming anything unverified.
- 155 gaps traced forward, as a stratified random sample with seed 20261206.
- Where the session entry names an agent: Codex 444, Claude 137, unknown 231.

## Counts by category (all 812 unique gaps)

| Category | Count | Share |
|---|---:|---:|
| Physical device or hardware | 356 | 44% |
| Real people's response | 139 | 17% |
| Third-party or platform state | 110 | 14% |
| Narrow or indirect self-check | 102 | 13% |
| Owner's own verdict | 33 | 4% |
| Source or data truth | 23 | 3% |
| No independent review | 17 | 2% |
| Scale, duration or future runs | 16 | 2% |
| Other platform or screen | 14 | 2% |
| Vacuous | 2 | <1% |

Across all categories, 404 of the 812 gaps (50%) mention physical hardware, a real phone or watch, or the wrist somewhere in the text.

## Outcomes (traced sample, n = 155)

| Outcome | Count | Sample % | Category-weighted % |
|---|---:|---:|---:|
| closed_verified | 18 | 12% | ~11% |
| became_problem | 11 | 7% | ~7% |
| superseded | 7 | 5% | ~5% |
| still_open | 119 | 77% | ~77% |

When a gap did resolve, it resolved fast. The median time to an outcome was 1 day, and the longest was 10 days. No gap older than about a week and a half was closed later.

### By category (traced)

| Category | n | Verified | Problem | Superseded | Open |
|---|---:|---:|---:|---:|---:|
| Physical device | 57 | 3 | 1 | 0 | 53 |
| Real people's response | 22 | 0 | 4 | 5 | 13 |
| Platform state | 18 | 8 | 1 | 0 | 9 |
| Narrow self-check | 16 | 2 | 0 | 0 | 14 |
| Owner's verdict | 8 | 2 | 2 | 1 | 3 |
| Source/data truth | 8 | 0 | 2 | 0 | 6 |
| Independent review | 8 | 0 | 0 | 0 | 8 |
| Scale/duration | 8 | 2 | 0 | 0 | 6 |
| Other platform | 8 | 0 | 1 | 1 | 6 |
| Vacuous | 2 | 1 | 0 | 0 | 1 |

## Three most surprising findings

1. **Physical-device gaps are logged and then restated; they almost never close.** Of 57 sampled, 3 (5%) were later explicitly closed. Later entries in the same logs mostly repeat "not tried on a physical device". The device check is the one the agent can't do, and in most cases nobody wrote down that it was done later.
2. **Gaps about human response never closed as verified, but they did fail.** None of the 22 sampled gaps was confirmed by a recorded playtest. Four turned into problems: a road that was too hard, catch slots that overflowed, a confusing first session, and narration the owner rejected. Five more went away because the feature was shelved. Gaps that depend on the owner's judgement or on source data had the highest problem rate: 2 of 8 each.
3. **Platform gaps are the ones that get closed.** 8 of 18 were verified, usually within a day or two (an Apple upload accepted, a deploy fingerprint matching, a new item imported by a sync). Outside systems report their own state, so the next session records it. People and devices don't.

Also notable: only 2 of 812 gaps were vacuous. The rule produced real, specific statements, not filler.

## Honest limits

- "still_open" means nothing was written down. It does not mean nothing happened: device tests or playtests the owner did without logging them are invisible here.
- The eight-week window is short, and the most recent gaps have had only days to resolve.
- The sample over-weights small categories (at least 8 each). Overall rates are also given weighted by category size.
- Each gap has one primary category, but many name several things. A "closed" gap may still have other clauses open.
- Three projects (t9-words, chroma-run-ios, relic-rack-v3) hold over half of the gaps.
- Dedupe catches identical text only. Near-identical restatements are counted separately, which inflates the physical-device share.
- Model readers did the categories, paraphrases and traces. Every non-open outcome was reviewed by hand, and 3 were downgraded as too loose. Four Steam-package closures rest on a later rebuild, not on an inspection of the package.
- Projects with personal subject matter (finance, tax, career, grades, health) were excluded.
