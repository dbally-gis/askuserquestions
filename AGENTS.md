# Agent Instructions — askuserquestions.com

Sibling to Zero Page Labs (`~/Git/zero-page-labs`) for AI/agent-craft work that isn't Globe & Atlas material. Profile: `dashboard-static`, Render static site.

## Contract
1. Read `project.profile.json`, `task.md`, `knowledge/INDEX.md`.
2. Build: `python3 execution/build_site.py` → `dist/`. Verify: `python3 execution/verify_site.py` (fails on broken links, unexpanded templates, emails, local paths, token-like strings, dataset count mismatches).
3. Only `site/` is published. `data/` and `content/` feed the build; nothing else ships.

## Editorial bar
- Each piece adds ~10% to what readers know: first-hand workshop evidence, not a rehash.
- Every number traces to a record (project + file) and states its method and limits.
- Source notes are private: paraphrase, no emails, no names of private people, no local paths. Daniel reviews data before publication.
- Look: own identity (dialog motif, cool grey + highlighter yellow, Instrument Serif/Sans + JetBrains Mono). Not ZPL's paper/orange.
- No cross-linking with Globe & Atlas (workshop rule 2026-11-21) unless Daniel says otherwise. Plain-text names of projects in the G&A GitHub org are fine; names that say Globe & Atlas outright are relabelled (knowledge/DECISIONS.md 2026-12-07).
