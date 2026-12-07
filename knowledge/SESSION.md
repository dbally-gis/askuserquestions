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
- Open: add askuserquestions.com + www in Render; Namecheap A @ 216.24.57.1, CNAME www askuserquestions.onrender.com (confirm the targets Render shows); verify TLS and live pages.

## Checkpoint Log

- 2026-12-06 17:48 — commit: Record launch session state | knowledge/SESSION.md,task.md
