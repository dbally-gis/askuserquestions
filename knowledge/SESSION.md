# Session

## 2026-12-06 Launch build: askuserquestions.com

Goal: a ZPL-style sibling site for AI/agent-craft work that isn't Globe & Atlas material; each piece adds ~10% to what readers know.
Agent: Claude Code CLI
Handoff-from: none
Handoff-type: new-project
Status: built and verified locally; committed 43f05e5 on `main`. NOT published: public GitHub repo creation was blocked by the auto-mode permission check (publishing data mined from private notes). Waiting on Daniel's decision.
Verdict: pending

- Pages: `/` (dialog-motif home), `/caught/` (flagship), `/404.html`. `/caught/` is generated from `data/verifier_findings.json` + `content/caught-{intro,analysis}.html`.
- Dataset: mined by a background agent from `~/Git/*/knowledge/` (read-only): 1,665 review events, 95 projects, 451 FAIL / 128 PARTIAL / 1,086 PASS, 1,236 itemised findings in 10 categories. Personal projects (finance, career, health) excluded.
- Checked by the coordinator: category counts reconcile; no emails/paths/URLs/names; notables matched to sources (Swift assert -O, 14 tsc errors, 60-seed 65%→52%, patent no-go reversal, invented NASA captions, 3-band formula); FAILURES claim recounted by hand: 10 incidents after collapsing the duplicated GNSS record — owner 8, independent reviewer 1 (wrist-museum), regression test 1 (relic-rack-v3 illustrated_namespace).
- Checks: build + verify_site PASS; Chrome light/dark at 390/1440 on all pages: overflow 0, no console errors; ledger paging/filter/tooltip tested (qa scripts in session scratchpad; Playwright from ~/Git/budget-dashboard/.venv).
- Deploy plan (approved by Daniel "once the data's ready"): GitHub repo → Render static site from render.yaml → Namecheap A `@` 216.24.57.1 + CNAME `www` → new onrender host (read existing records first, keep mail) → verify TLS + live pages.
- 2026-12-06: Daniel chose public. Repo https://github.com/dbally-gis/askuserquestions (main). Render static site srv-dcb0fh3rjlhs73bi2v5g in workspace globe-and-atlas, Ungrouped (like ZPL), created from the public repo URL (no GitHub app); build `python3 execution/build_site.py && python3 execution/verify_site.py`, publish `dist`. First deploy dep-dcb0fhbrjlhs73bi2vug live: https://askuserquestions.onrender.com, deployment.json source_commit 550fe14. Auto-deploy state not confirmed; render.yaml headers are NOT applied (manual service, not a Blueprint) — add via the Headers page.
- Blocker: Render Settings > Custom Domains panel stays "Loading..." in Orca's browser (ZPL's too); one 429 seen earlier. Domains not yet added.
- Current public DNS (Namecheap BasicDNS): A @ 192.64.119.22 (parking), www → parkingpage.namecheap.com; MX eforward1-5.registrar-servers.com + TXT SPF include:spf.efwd.registrar-servers.com (Namecheap email forwarding) — KEEP MX/TXT when replacing the parking records.
- (superseded below) Open was: add askuserquestions.com + www in Render; Namecheap A @ 216.24.57.1, CNAME www askuserquestions.onrender.com (confirm the targets Render shows); verify TLS and live pages.

## Checkpoint Log

- 2026-12-06 17:48 — commit: Record launch session state | knowledge/SESSION.md,task.md

### Custom domain cutover

Goal: serve the launch site at askuserquestions.com.
Agent: OpenAI Codex
Handoff-from: Claude Code CLI
Handoff-type: pickup
Status: DNS verified. The www certificate is issued. The apex moved from Certificate Error to Certificate Pending after retry.
Verdict: pending — awaiting Daniel’s reaction.

- Chrome showed both domains already configured in Render, with the apex canonical. After Daniel restored the Namecheap session, updated the existing www CNAME to `askuserquestions.onrender.com` and replaced the apex parking redirect with an A record at `216.24.57.1`.
- Both Namecheap authoritative servers served the new web records. Public DNS still returned all five Namecheap forwarding MX records and the existing SPF include. No apex AAAA or CAA record was returned.
- Render marked both names Verified. The www flagship URL returned HTTP 301 over validated TLS and preserved the path. The apex TLS handshake still failed when connecting to the authoritative A record. The preview homepage and flagship page each returned HTTP 200.

S.D.G.: Gives readers a permanent address for the workshop’s agent-craft notes.
Feynman gap: Verify apex TLS on the homepage and flagship page once Render issues the certificate.
- 2026-12-06 19:52 — commit: Add the AUQ post standard directive | directives/write_auq_post.md,knowledge/INDEX.md
- 2026-12-06 20:24 — commit: Apply independent review fixes to /caught/ | content/caught-analysis.html,content/caught-intro.html,data/verifier_findings.json,knowledge/SESSION.md,task.md

### 2026-12-06 - Live on askuserquestions.com
- Daniel added both domains in Render (Chrome) and set Namecheap A @ 216.24.57.1 + CNAME www askuserquestions.onrender.com; MX/SPF email forwarding kept. TLS valid; www 301 → root.
- Independent review of /caught/: FAIL on wording (all numbers correct). Fixed: removed 10 REFLECTIONS events the method excluded; 3 mismatched + 3 borderline rows corrected; sample mismatch rate (3/28, 11%) disclosed in caveats; prose no longer claims reviewers saw only the request, no contradictory advice, "mostly"/"several", heading "What the checks did not catch". Not re-reviewed independently after fixes; checked by build/verify, stale-number scan and browser QA. wrecko 2026-11-16 verdict flag left as is (ambiguous which round).
- New totals: 1,655 reviews, 444 FAIL / 128 PARTIAL / 1,083 PASS, 1,223 findings, 95 projects.
- Deployed dbaa444 via Manual Deploy (Render does not auto-deploy this service). Headers added on Render's Headers page (render.yaml is not read for non-Blueprint services): X-Content-Type-Options nosniff, Referrer-Policy strict-origin-when-cross-origin; both verified live.
- Live check 390/1440: /, /caught/ 200, overflow 0, no console errors; custom 404 served.
- Directive: directives/write_auq_post.md (12-point post standard).
- Status: live. Verdict: pending.
- S.D.G.: serves people building with AI agents, with counted evidence of what a second agent catches and what only the owner catches.
- Feynman gap: the dataset is agent-written self-reports; a 28-row sample showed ~11% mismatches, so category counts are approximate; post-fix wording was not independently re-reviewed.
- 2026-12-06 21:15 — commit: Prepare /gaps/: per-page build fields, shared chart script, gaps dataset checks | execution/build_site.py,execution/verify_site.py,site/caught/index.html,site/gaps/index.html,site/src/caught.js
- 2026-12-06 21:28 — commit: Draft /gaps/: Feynman-gap dataset, prose and page (not linked or deployed) | content/gaps-analysis.html,content/gaps-intro.html,data/feynman_gaps.json,data/feynman_gaps_summary.md,execution/build_site.py

### 2026-12-06 - /gaps/ draft: independent review FAIL
- Draft committed locally (2c07d99); not linked, not deployed.
- Reviewer: arithmetic correct; FAIL on traces. Confirmed by coordinator: keywords scored 1 of 5 (not "lowest possible"; t9-words content/app-store/listing.md:52); chroma purchase sheet failed (SESSION.md:1116) → a still_open gap that actually became a problem.
- Reviewer findings not yet applied: opening anecdote mis-traced (owner's Razr reference photos, not an iPhone test); relic road notable should be superseded; font example was Large Text, not platform; 10 problems ≈ 6 distinct incidents; "two days or never" not supported in an 8-week window; still_open miss rate 2/16 clear, up to 6/16 borderline, clustered in chroma-run-ios; G&A project names (ga-editorial-desk, ga-content-pipeline) appear in the ledger.
- Decision pending with Daniel: patch-and-soften vs re-trace with stricter rules.
- 2026-12-06 21:45 — commit: Hide G&A project names, gate draft pages, fix day plural | execution/build_site.py,execution/verify_site.py

### 2026-12-06 - /caught/ G&A relabel deployed
- Daniel: "redeploy caught with the fix now". Released from a worktree branched off origin/main with only the build/verify commits cherry-picked (no gaps data or prose), pushed as origin/main a89df07, Render Manual Deploy (Orca restarted; new Render tab, session still signed in). Live: deployment.json a89df07; /caught/ 0 G&A names, 5 "a publishing project"; /gaps/ 404; 390/1440 clean.
- Local main has diverged from origin/main (draft gaps commits are local only). Rebase local main onto origin/main once the re-trace agent has finished writing data/feynman_gaps.json; expect 2b99025 to drop as already applied and 22b7d25 to need the same build_site.py resolution.
- 2026-12-06 22:08 — commit: Re-trace /gaps/ data strictly (draft) | data/feynman_gaps.json
- 2026-12-06 22:10 — commit: Rewrite /gaps/ on the strict re-trace (draft) | content/gaps-analysis.html,content/gaps-intro.html,data/feynman_gaps.json,execution/build_site.py
- 2026-12-06 22:16 — commit: Apply second /gaps/ review fixes (draft) | content/gaps-analysis.html,content/gaps-intro.html,data/feynman_gaps.json,knowledge/SESSION.md
- 2026-12-07 05:22 — commit: Record decision: G&A-org project names may appear as plain text | AGENTS.md,knowledge/DECISIONS.md,knowledge/SESSION.md
- 2026-12-07 05:24 — commit: Publish /gaps/: link from home and nav, remove draft flag | data/feynman_gaps.json,execution/build_site.py,knowledge/SESSION.md,site/index.html,task.md

### 2026-12-07 - /gaps/ published
- Daniel: "publish gaps". Draft flag removed; home dialog option 2 and header nav "Gaps" added. Pushed db18c0f (fast-forward), Render Manual Deploy; live deployment.json db18c0f.
- Live: /, /caught/, /gaps/, /sitemap.xml 200; home links /gaps/; headers present; 390/1440 overflow 0, no console errors.
- Final numbers: 812 unique gaps / 63 projects; 200 of 443 eligible traced (seed 20261207); 34 checked later, 8 problem (7 incidents, 5 owner-found), 20 made moot, 138 no later word; weighted 16/4/11/69%. Independent reviews: first trace FAIL → re-trace; second review FAIL on wording + 2 traces → fixed; still_open miss 0/15; final wording not re-reviewed (build/verify/render read/browser QA).
- Decision: G&A-org project names may appear as plain text (DECISIONS.md 2026-12-07).
- Status: live. Verdict: pending.
- S.D.G.: serves people who end agent sessions with a "what I didn't check" line, by showing which of those lines ever get answered and which only a person can close.
- Feynman gap: outcomes come from written records only; a phone check or playtest nobody wrote down is invisible, and t9-words supplies 73 of the 200 traced gaps, so its release habits dominate the closures.
- 2026-12-07 05:29 — commit: Record /gaps/ release and directive learnings | directives/write_auq_post.md,knowledge/SESSION.md,task.md
- 2026-12-07 05:32 — commit: Start /asked/ post contract | task.md
- 2026-12-07 05:33 — commit: Prepare /asked/: page template, field builder, dataset checks | execution/build_site.py,execution/verify_site.py,knowledge/SESSION.md,site/asked/index.html
- 2026-12-07 05:47 — commit: Add 'Steal this' boxes and switch AUQ to technique-first posts | content/steal/closeout.md,content/steal/reviewer.md,directives/write_auq_post.md,execution/build_site.py,knowledge/DECISIONS.md
- 2026-12-07 05:50 — commit: Draft /sharpen/: technique-first post with the sharpen skill and test template | content/sharpen-analysis.html,content/sharpen-intro.html,content/steal/sharpen.md,content/steal/skill-tests.md,data/sharpen.json
- 2026-12-07 05:51 — commit: Keep /sharpen/ quotes verbatim | content/sharpen-analysis.html,knowledge/SESSION.md
- 2026-12-07 05:55 — commit: Rebuild /sharpen/ on real with/without runs; apply review fixes | content/sharpen-analysis.html,content/sharpen-intro.html,content/steal/sharpen.md,data/sharpen.json,execution/build_site.py
- 2026-12-07 05:57 — commit: Publish /sharpen/: home option 1, nav link, technique-first home intro | data/sharpen.json,execution/build_site.py,knowledge/SESSION.md,site/index.html,task.md
- 2026-12-07 06:00 — commit: Fix 31px phone overflow from the four-link header nav | knowledge/SESSION.md,site/style.css

### 2026-12-07 - /sharpen/ published (first technique-first post)
- Daniel: "publish sharpen". Home: sharpen is option 1 (recommended), caught 2, gaps 3; home lede rewritten for the technique-first direction; nav gains "Sharpen". Live 5a461be after a same-day overflow fix (see ERRORS.md 2026-12-07).
- Evidence: independent review FAIL (before/afters were must lines, not outputs) → replaced by real with/without runs: 4 fresh questions, claude-opus-4-7, one run per arm (data/sharpen.json; 13 excerpts verified verbatim). Artifact fixed per review and trial-run by the reviewer. Rebuilt section not independently re-reviewed.
- Also live: "Steal this" boxes on /caught/ (reviewer prompt) and /gaps/ (close-out block). /asked/ paused.
- Status: live. Verdict: pending.
- S.D.G.: serves anyone who asks AI agents open questions, with a skill they can install today and an honest picture of what it does and doesn't change.
- Feynman gap: the with/without comparison is one run per arm on one model, with the owner's global instructions in both arms; no evidence yet on other models or on a larger question set.
- 2026-12-07 06:03 — commit: Record /sharpen/ release and the ungated-deploy error | knowledge/ERRORS.md,knowledge/INDEX.md,knowledge/SESSION.md
- 2026-12-07 06:56 — commit: Start /gates/: contract, four-defect fixture, answer key and scoring rules | data/gates-fixture/ANSWER_KEY.md,data/gates-fixture/HANDOFF.md,data/gates-fixture/REQUEST.md,data/gates-fixture/SCORING.md,data/gates-fixture/shop/__init__.py
- 2026-12-07 07:16 — commit: Pre-register the summary-only arm and its prediction | data/gates-fixture/SCORING.md
- 2026-12-07 07:20 — commit: Draft /gates/: reviewer prompt tested against plain prompts on a four-defect fixture | data/gates-fixture/SCORING.md,data/gates.json,execution/build_site.py,knowledge/SESSION.md,plus_git_hub
- 2026-12-07 07:20 — commit: Draft /gates/: reviewer prompt tested against plain prompts on a four-defect fixture | data/gates-fixture/SCORING.md,data/gates.json,execution/build_site.py,knowledge/SESSION.md,site/gates/index.html
- 2026-12-07 07:23 — commit: Apply /gates/ review fixes: modest claims, plain prompt shown, full limits | data/gates.json,execution/build_site.py,knowledge/SESSION.md,site/gates/index.html,site/style.css
- 2026-12-07 07:24 — commit: Fit the /gates/ results table on phones; plain wording for the prediction | data/gates.json,knowledge/SESSION.md,site/style.css
- 2026-12-07 07:39 — commit: Publish /gates/: home option 2, Review nav link | data/gates.json,execution/build_site.py,knowledge/SESSION.md,site/index.html,task.md

### 2026-12-07 - /gates/ published
- Daniel: "publish gates". Home: 1 sharpen, 2 gates, 3 caught, 4 gaps; nav gains "Review". Live 5722233; 390/1440 clean, 320/360 no overflow; /asked/ still 404.
- Test: data/gates-fixture/ (4 planted problems, answer key + scoring rules committed before reading outputs), 3 runs × 3 versions on claude-opus-4-7 (data/gates.json holds prompts, outputs, scores). Results: defects 10/12 plain, 12/12 no-request, 12/12 reviewer; right fix 2/1/3 of 3; showed test run 2/2/3; couldn't-check 0/0/3.
- Honesty notes on the page: pre-registered prediction was wrong; two rows added after reading; fixture written after the prompt to match its checklist (shows the prompt doing what it says, not superiority); one model, n=3, unblinded author scoring.
- Independent review: FAIL → fixed (rescore of plain_1, causal claims softened, limits, plain wording, plain prompt shown). Not re-reviewed after fixes.
- Unrelated: another session created a worktree at plus_git_hub/ (branch dbally-gis/plus_git_hub, 06:44). Left untouched; excluded locally in .git/info/exclude after it was briefly swept into a commit (removed by amend before push).
- Status: live. Verdict: pending.
- S.D.G.: serves people using AI code reviewers, with a prompt they can paste and a plain account of what it changes: the fix and the blind spots, not the bug count.
- Feynman gap: one small fixture built to the prompt's own checklist, one model, three runs per version; whether the prompt helps on real, unseen changes is untested.
- 2026-12-07 07:41 — commit: Record /gates/ release and testing learnings | directives/write_auq_post.md,knowledge/SESSION.md
- 2026-12-07 13:57 — commit: Cut /gates/ to one tip: ask the reviewer what it didn't check; pull Sharpen from home and nav | content/steal/couldnt-check.md,execution/build_site.py,site/gates/index.html,site/index.html

### 2026-12-07 - Cut /gates/ to one tip; Sharpen off home
- Daniel: posts still read as AI-written; asked how to know they add 10%. Search test: sharpen (question refinement / Rephrase-and-Respond / meta-prompting) and most of the review prompt (spec + separate agent + run tests; "agents lie about tests") are standard advice. Only "make the reviewer list what it couldn't check" (0/6 plain vs 3/3 asked) and the two fake-green mechanisms survived.
- Shipped 1619b8a: /gates/ is a ~150-word first-person tip with a one-line Steal box; home option 1; Sharpen removed from home and nav (page still live by URL). Live QA 30/30 clean.
- Rule going forward: run the search test (is the claim already in the top results?) before drafting a post.
S.D.G.: gives readers one line they can add to any AI review prompt today, with the two concrete ways "tests pass" lies.
Feynman gap: the 0/6 vs 3/3 comes from one self-built test; whether real reviewers' "couldn't check" lists catch real misses is untested.
