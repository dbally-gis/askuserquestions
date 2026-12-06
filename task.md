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
- 2026-12-06: built, verified, committed locally. Publishing blocked pending repo-visibility decision (see knowledge/SESSION.md).
