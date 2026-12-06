# askuserquestions.com

Field notes from building with AI agents: first-hand evidence from the workshop's own records.

```sh
python3 execution/build_site.py
python3 execution/verify_site.py
python3 -m http.server 4298 --bind 127.0.0.1 --directory dist
```
Plain HTML/CSS/JS, no package dependencies. Pages in `site/`; `/caught/` is generated from `data/verifier_findings.json` plus prose in `content/caught-*.html`. Hosting: Render static site (`render.yaml`).
