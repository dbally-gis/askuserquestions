# Task: askuserquestions.com — agent-craft lab

## Objective
A static site, sibling to Zero Page Labs, for the AI/agent-craft work that isn't Globe & Atlas material. Bar (Daniel, 2026-12-06): each piece should add ~10% to what a reader knows — first-hand evidence from the workshop, not a rehash of what others say.

## Decisions (2026-12-06)
- Purpose: agent-craft lab (interactive tools + write-ups of the workshop method).
- Hosting: domain owned (Namecheap); Render static site like ZPL.
- Look: its own identity, not ZPL's paper/orange.
- Launch flagship: "What the second agent caught" — counts and categories of findings independent verifiers made that builders missed, mined from workshop knowledge files.

## Acceptance Criteria
- [x] `python3 execution/build_site.py` writes `dist/`.
- [x] `python3 execution/verify_site.py` passes on `dist/`.
- [x] Home page states what the site is in one sentence.
- [x] Flagship page renders its findings from `data/verifier_findings.json`.
- [x] Every finding shown on the site has a source record (project + file) in the data.
- [x] No published page contains an email address.
- [x] No published page contains an absolute local path (`/Users/`, `/Volumes/`).
- [x] Pages have no horizontal overflow at 390 px.
- [x] Pages have no horizontal overflow at 1440 px.
- [x] Pages load with no console errors.
- [x] Data verified before publishing: counts reconcile, privacy scan clean, 6 notables + the FAILURES claim checked against sources. Daniel authorised setup "once the data's ready" (2026-12-06).
- [x] Render service, GitHub repo and DNS created only after Daniel's go-ahead (2026-12-06).

## Status
- 2026-12-06: the Render preview is live. Both custom domains passed Render DNS verification after the Namecheap cutover. The www certificate is issued. Render is provisioning the apex certificate.

## Custom domain verification
- [x] Namecheap authoritative DNS returns 216.24.57.1 for the apex A record.
- [x] Namecheap authoritative DNS returns askuserquestions.onrender.com for the www CNAME.
- [x] Public DNS still returns the five Namecheap forwarding MX records.
- [x] Public DNS still returns the Namecheap forwarding SPF record.
- [x] Render marks askuserquestions.com verified.
- [x] Render marks www.askuserquestions.com verified.
- [x] The apex homepage returns HTTP 200 with valid TLS.
- [x] The flagship page returns HTTP 200 with valid TLS.
- [x] The HTTPS www flagship URL redirects to the apex flagship URL.

---

# Task: "What happened to what the agent didn't check?" (/gaps/) — started 2026-12-06

Daniel: "start the feynman gap post". Standard: `directives/write_auq_post.md`.

## Spine (draft; turn pending data)
- Question (sharpened from "what do agents admit they didn't check?" → bolder): what happened to the things agents said they hadn't checked?
- Tension: every session ends with a Feynman-gap line; is it a working tool or a ritual?
- Artifact: a gap line that later became a problem (pending data).
- Evidence: 889 raw lines / 70 projects; categories for all unique gaps; forward trace of a stratified sample.
- Turn: pending — the outcome split.
- Takeaway: pending — one practice about gap lines.

## Acceptance Criteria
- [x] `data/feynman_gaps.json` exists with method, caveats and a source on every gap.
- [x] `verify_site.py` dataset checks pass for the gaps file.
- [x] Coordinator spot-checks ≥5 traced outcomes against their sources.
- [x] Coordinator privacy scan of the gaps dataset finds no emails, paths, URLs or private names.
- [x] The one-sentence finding passes the directive's "new" test.
- [x] Prose numbers come from data markers, not hand-typed figures.
- [x] /gaps/ has no horizontal overflow at 390 px.
- [x] /gaps/ has no horizontal overflow at 1440 px.
- [x] /gaps/ loads with no console errors in light mode.
- [x] /gaps/ loads with no console errors in dark mode.
- [x] An independent agent reviews the built page against sources before release.
- [x] Daniel approves before the page is linked from home and deployed.

---

# Task: "What should the agent have asked?" (/asked/) — started 2026-12-07

Daniel: "start the what should the agent have asked post". Standard: `directives/write_auq_post.md`.

## Spine (draft; turn pending data)
- Question (sharpened): when the owner corrected an agent, could a question before building have prevented it — or only a draft the owner could see?
- Tension: the site's own premise is that the agent should ask; does the record say so?
- Evidence: owner correction events from session logs, double-coded by two independent readers with agreement reported; recorded questions and what they settled.
- Turn / takeaway: pending data.

## Acceptance Criteria
- [ ] Feasibility: the mining pass finds ≥40 owner correction events with a source line each, or Daniel decides how to proceed.
- [ ] `data/asked.json` has method, caveats and a source on every event.
- [ ] Every event is classified by two independent readers, and agreement is reported on the page.
- [ ] Dataset starts with `"status": "draft"`.
- [ ] Coordinator spot-checks ≥8 events against sources.
- [ ] Only verbatim source text appears inside quotation marks.
- [ ] Prose numbers come from data markers.
- [ ] /asked/ passes verify, and browser QA at 390/1440 in light and dark.
- [ ] Independent review before release.
- [ ] Daniel approves before linking and deploying.

---

# Task: "What should you really be asking?" (/sharpen/) — published 2026-12-07
First post in the technique-first format (DECISIONS.md 2026-12-07). /asked/ paused (no data; page left out of builds).
- [x] Technique first, copyable skill near the top.
- [x] Real before/after: 4 fresh questions, same model, with and without (data/sharpen.json), excerpts verified verbatim.
- [x] Independent review run; findings fixed (artifact fidelity, light-form scope, limits, quotes).
- [x] verify_site and browser QA at 390/1440, light and dark.
- [x] Daniel approved ("publish sharpen").

---

# Task: reviewer that runs the gates (/gates/) — started 2026-12-07
Daniel: "start the reviewer that runs the gates post". Standard: directives/write_auq_post.md. Memory note 2026-12-07: short, plain, no workshop jargon; the skill/finding is the unit.
- [ ] Fixture with 4 planted defects and an answer key in data/gates-fixture/ (reproducible, stdlib only).
- [ ] Same model, same inputs, plain prompt vs gates prompt, 3 runs each; outputs saved.
- [ ] Each run scored against the answer key; scoring rules written down before reading outputs.
- [ ] Page is short: the prompt, the test result, 2–3 lines of workshop proof, limits.
- [ ] Independent review before release; Daniel approves before publishing.
