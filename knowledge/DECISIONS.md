# Decisions

## 2026-12-06 — Site shape
- Purpose: agent-craft lab (Daniel chose over notes-first and toy gallery).
- Launch content bar: "add ~10% to people's knowledge, not regurgitate". Chosen flagship: a dataset of independent-review findings mined from workshop knowledge files — evidence only this workshop has.
- Hosting: Render static, domain at Namecheap (same pattern as ZPL). Alternatives: Vercel (rejected for consistency with ZPL ops).
- Identity: own look built on the AskUserQuestion dialog (chip, question, numbered options, "(Recommended)").
- Build: Python templating from `site/` (ZPL pattern), not a JS framework: three pages don't justify one.

## 2026-12-07 — Project names that belong to Globe & Atlas
- Daniel: plain-text project names are fine even when the project pushes to the Globe & Atlas GitHub org (66 projects, incl. most Pebble watchfaces, gnss-field-instrument, airwaves, limn). The no-cross-linking rule (2026-11-21) is about links.
- Still hidden: names that say Globe & Atlas outright (`ga-*`, `GA-H3-SEMANTIC-CANVAS`, `globe-and-atlas`) — `public_project()` relabels them "a publishing project" and `verify_site.py` fails if one ships.
- Alternatives considered: hide all 66 G&A-org projects; hide all project names.

## 2026-12-07 — AUQ is about transferable techniques
- Daniel: posts must be "useful tips and tricks and skills … to the grander AI scene not just be a summary of the projects I'm doing."
- New format: technique first, a copyable "Steal this" artifact near the top, a real before/after, workshop evidence only as compact proof (directives/write_auq_post.md rewritten).
- Live posts /caught/ and /gaps/ keep their data and gain a "Steal this" box (reviewer prompt; close-out template). First new-format post: sharpening the question (from the sharpen skill).
- /asked/ (owner corrections) paused: mining run stopped before writing data.
