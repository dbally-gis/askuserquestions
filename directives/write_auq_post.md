# Directive: Write an askuserquestions.com post

## Goal
Publish a piece that adds ~10% to what a reader who builds with AI agents already knows, using first-hand evidence from the workshop. (Daniel, 2026-12-06: "something that can add like 10% to people's knowledge … not just regurgitating what others are doing.")

## Inputs
- Workshop record, read-only under `/Users/danielbally/Git`: `*/knowledge/SESSION.md` and `archive/`, `FAILURES/*/context.md`, `ERRORS.md`, `REFLECTIONS.jsonl`, Feynman-gap close-out lines, `knowledge/domain/agent-capability-map.md`, `goals.md`.
- Skills: `sharpen` (headline question), `workshop-writing-pipeline` (spine + draft packet), `article-writing` (voice, banned patterns), `dataviz` (any chart).

## The standard
Each item is pass/fail.

1. **New.** The headline finding is not something a reader following AI news already knows. Test: state it in one sentence; if it is advice anyone would give ("review your agent's code"), it fails. A measured shape passes ("a quarter of reviewer findings are the builder misreporting its own work").
2. **From the record.** Every claim traces to a workshop file (project + path) or to a dataset in `data/` whose rows do.
3. **Question headline.** The title is a question a reader actually has, upgraded with `sharpen` (sharper, deeper or bolder). It matches the site's dialog motif: chip + question.
4. **Spine.** The draft states tension, artifact, evidence, turn, takeaway. The **turn** (the surprise) is named; no turn → it's a report, not a post.
5. **Artifact first.** The piece opens on a concrete record (a quote, a number, a failure), and the pattern comes after it.
6. **Denominators and biases.** Every number has its denominator. The page has a "Method and limits" section that says what the data cannot support (e.g. model comparisons from unevenly logged workflows).
7. **Testable by the reader.** At least one of: a filterable ledger, an interactive model/simulator, a reproducible prompt/contract, or a "check one yourself" sample linked to its source.
8. **One practice.** It ends with one thing a reader can do differently on Monday. No recap.
9. **Independently verified.** Before publishing, a fresh agent (not the author) checks every claim against the source files and samples ≥25 dataset rows; findings are fixed or explicitly declined with a reason. Record the verdict in `knowledge/SESSION.md`.
10. **Public-safe.** Paraphrased; no private people's names, emails, local paths or personal-project content (finance, career, health, grades). `verify_site.py` passes.
11. **No padding.** None of the `article-writing` banned patterns; every section adds something new.
12. **No Globe & Atlas cross-links** (workshop rule 2026-11-21) unless Daniel says otherwise.

## Procedure
1. Pick the question; run `sharpen` on it. Write the one-sentence finding and test it against item 1.
2. Mine or reuse data into `data/<slug>.json` (with `method`, `caveats`, and a `source` on every row). Delegate broad sweeps to a background agent with strict public-safety rules.
3. Coordinator spot-checks the dataset: counts reconcile, privacy scan, ≥5 specific claims checked against sources.
4. Draft the spine, then the page: `site/<slug>/index.html` with `{{HEAD}}`, `{{HEADER}}`, `{{FOOTER}}`; prose in `content/<slug>-*.html`; generation in `execution/build_site.py`. Add the post to the home dialog's option list.
5. Build, `verify_site.py`, browser QA at 390/1440 in light and dark (no overflow, no console errors).
6. Independent verification (item 9). Fix, rebuild, re-check.
7. Daniel approves; commit, push; deploy on Render; check the live page.

## Edge cases
- A finding that doesn't survive verification: drop it or say plainly that it's weaker, rather than softening the wording to hide the problem.
- Data dominated by a few projects: say so with the share (e.g. "ten projects supply 77% of events").
- Visual, motion or sound claims: the owner's look-and-feel verdict is the evidence; tests are not.

## Learnings
### 2026-12-06 — /caught/ (first post)
- Self-check passed items 1–5, 7 and 8; items 6 and 9 were added after Daniel asked what makes a good post. The independent review was run after the page was built, not before: run it before the domain goes live next time.
- A 1,236-item ledger rendered in full made a 113,000 px page; page it (30 at a time) with JS while keeping the full list for no-JS readers.

### 2026-12-07 — /gaps/ (second post)
- Forward-tracing outcomes is where model readers go wrong: the first trace failed review (wrong opening anecdote, 10 "problems" that were 6 incidents, closures that rested on uninspected rebuilds) and moved the headline from 81% to 69% once redone. For trace-style data: trace only items old enough to have an answer (here 14 days), count incidents not lines, read Goal/Verdict/feedback lines where human checks are recorded, and have the tracer re-search a sample of its own "no answer" calls.
- Never put a dataset paraphrase in quotation marks. Quote only verbatim source text; the first draft opened on a paraphrase in quotes.
- Keep prose numbers as data markers (`{{...}}` filled by build_site.py); two rounds of corrections moved every figure and no hand-typed number went stale.
- Mark unreviewed datasets `"status": "draft"`; the build leaves them out unless `AUQ_DRAFTS=1`, so a deploy of something else can't publish them.
