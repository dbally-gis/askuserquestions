# Directive: Write an askuserquestions.com post

## Goal
Publish a **technique** that someone doing AI work can use today, and that adds ~10% to what they already know. The workshop's records are the proof, never the subject. (Daniel, 2026-12-06: "add like 10% to people's knowledge … not just regurgitating what others are doing"; 2026-12-07: "useful tips and tricks and skills … to the grander AI scene not just be a summary of the projects I'm doing".)

## Inputs
- Techniques: Daniel's skills (`~/.claude/skills/*`, e.g. sharpen, review-loop, validation-contract, workshop-writing-pipeline) and workshop conventions (Feynman gap, ISC criteria, goals.md).
- Proof: workshop record, read-only under `/Users/danielbally/Git`, and existing datasets in `data/`.
- Writing skills: `article-writing` (voice, banned patterns), `dataviz` (any chart).

## The standard
Each item is pass/fail.

1. **Technique first.** The page opens on the technique and what it gets you, not on a project. Test: a reader who has never heard of these projects leaves with something they can use.
2. **Steal this.** A copyable artifact sits near the top: a prompt, a skill file, a checklist or a template, tool-agnostic (works in Claude Code, Codex, or a plain chat), with a copy button. No workshop paths or private names inside it.
3. **New.** The technique, or the specific way it's done, isn't standard advice. Test: state it in one sentence; if it's what everyone says ("review your agent's code"), it fails. A concrete method passes ("make the reviewer run the gates itself, given the request, not the summary").
4. **Before/after.** At least one real example of the technique changing an outcome, with the before and after shown.
5. **Proof, compact.** One short section of workshop evidence, every number with its denominator and every claim tracing to a record. It supports the technique; it doesn't replace it.
6. **Honest limits.** Say what isn't proven (e.g. "no controlled comparison; this is one workshop's record").
7. **Question headline.** The title is a question a reader actually has, in the site's dialog motif (chip + question).
8. **Independently verified.** Before publishing, a fresh agent checks every claim and quote against its source and tries the artifact on a fresh example; findings are fixed or declined with a reason. Record the verdict in `knowledge/SESSION.md`.
9. **Public-safe.** Paraphrased; no private people's names, emails, local paths or personal-project content. `verify_site.py` passes.
10. **No padding.** None of the `article-writing` banned patterns; every section adds something new.
11. **No Globe & Atlas cross-links** (workshop rule 2026-11-21); plain-text names of G&A-org projects are fine (DECISIONS.md 2026-12-07).

## Procedure
1. Choose the technique. Write the one-sentence version and test it against item 3.
2. Write the artifact first and try it on a fresh example; it's the product.
3. Find the before/after and the proof in the record (reuse `data/` where possible). Delegate a sweep only when the proof needs one.
4. Build the page: `site/<slug>/index.html` with `{{HEAD}}`, `{{HEADER}}`, `{{FOOTER}}`; prose in `content/<slug>-*.html`; the artifact via a `{{STEAL ...}}` block. Mark unreviewed data `"status": "draft"`.
5. Build, `verify_site.py`, browser QA at 390/1440 in light and dark.
6. Independent verification (item 8). Fix, rebuild, re-check.
7. Daniel approves; add to the home dialog; commit, push; deploy on Render; check the live page.

## Edge cases
- A finding that doesn't survive verification: drop it or say plainly that it's weaker, rather than softening the wording to hide the problem.
- Data dominated by a few projects: say so with the share (e.g. "ten projects supply 77% of events").
- Visual, motion or sound claims: the owner's look-and-feel verdict is the evidence; tests are not.

## Learnings
### 2026-12-07 — Format change
- After /caught/ and /gaps/, Daniel redirected AUQ from project-data posts to transferable techniques. Both live posts get a "Steal this" box; new posts follow the standard above. The paused /asked/ mining run (owner corrections, double-coded) was stopped before it wrote data; its page scaffold stays unused.

### 2026-12-06 — /caught/ (first post)
- Self-check passed items 1–5, 7 and 8; items 6 and 9 were added after Daniel asked what makes a good post. The independent review was run after the page was built, not before: run it before the domain goes live next time.
- A 1,236-item ledger rendered in full made a 113,000 px page; page it (30 at a time) with JS while keeping the full list for no-JS readers.

### 2026-12-07 — /gaps/ (second post)
- Forward-tracing outcomes is where model readers go wrong: the first trace failed review (wrong opening anecdote, 10 "problems" that were 6 incidents, closures that rested on uninspected rebuilds) and moved the headline from 81% to 69% once redone. For trace-style data: trace only items old enough to have an answer (here 14 days), count incidents not lines, read Goal/Verdict/feedback lines where human checks are recorded, and have the tracer re-search a sample of its own "no answer" calls.
- Never put a dataset paraphrase in quotation marks. Quote only verbatim source text; the first draft opened on a paraphrase in quotes.
- Keep prose numbers as data markers (`{{...}}` filled by build_site.py); two rounds of corrections moved every figure and no hand-typed number went stale.
- Mark unreviewed datasets `"status": "draft"`; the build leaves them out unless `AUQ_DRAFTS=1`, so a deploy of something else can't publish them.

### 2026-12-07 — /gates/ (testing a technique)
- Build the test before the artifact, or from an outside source, not from the artifact's own checklist; otherwise the test can only show the artifact doing what it says. If you can't, say so on the page.
- Give the compared versions identical inputs and vary one thing at a time. Adding a no-request version separated "what the reviewer is given" from "how it is asked".
- Commit scoring rules and any prediction before reading outputs, and disclose every row added afterwards. A wrong prediction stays on the page.
- Run QA as its own step and read its exit status before pushing (ERRORS.md 2026-12-07).

### 2026-12-07 - Search test before drafting
- Search the post's one-sentence claim first. If the top results already say it, cut it or keep only the part they don't. Sharpen and most of /gates/ failed this after shipping; /gates/ was cut to the one surviving tip.
- Write in first person, short. No bold-lead triple bullets; limits in one line, not a section longer than the finding.
