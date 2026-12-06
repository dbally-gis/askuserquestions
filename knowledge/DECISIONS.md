# Decisions

## 2026-12-06 — Site shape
- Purpose: agent-craft lab (Daniel chose over notes-first and toy gallery).
- Launch content bar: "add ~10% to people's knowledge, not regurgitate". Chosen flagship: a dataset of independent-review findings mined from workshop knowledge files — evidence only this workshop has.
- Hosting: Render static, domain at Namecheap (same pattern as ZPL). Alternatives: Vercel (rejected for consistency with ZPL ops).
- Identity: own look built on the AskUserQuestion dialog (chip, question, numbered options, "(Recommended)").
- Build: Python templating from `site/` (ZPL pattern), not a JS framework: three pages don't justify one.
