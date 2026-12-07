
## 2026-12-07 — Deployed with a failing browser check
- Error: /sharpen/ release deployed while 10 of 20 browser checks failed (31 px horizontal overflow at 390 px on every page: the header nav grew to four links).
- Cause: the QA script's output was piped into an awk counter in the same command as push + deploy, so its non-zero exit was discarded and nothing gated the deploy.
- Fix: header wraps under 560 px (style.css); redeployed 5a461be within minutes; clean at 320/360/390/1440.
- Rule: run QA as its own step and read the result before pushing; never chain deploy after a QA command whose exit status is piped away. When adding a nav link, check 320 px.
