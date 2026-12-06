#!/usr/bin/env python3
"""Build askuserquestions.com into dist/ from site/, content/ and data/.

Only files under site/ are published. Pages may use:
  {{HEAD title="..." description="..." path="/..."}}, {{HEADER}}, {{FOOTER}}
and /caught/ is filled from data/verifier_findings.json plus hand-written
fragments in content/caught-*.html.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
DIST = ROOT / 'dist'
ORIGIN = 'https://askuserquestions.com'
FONTS = ('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600'
         '&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;600&display=swap')

HEADER = '''<a class="skip" href="#main">Skip to content</a>
<header class="site-header wrap"><a class="brand" href="/" aria-label="Ask User Questions home"><span class="brand-mark" aria-hidden="true">?</span><span>askuserquestions</span></a>
<nav aria-label="Main navigation"><a href="/caught/">Caught</a><a href="/#about">About</a></nav></header>'''

FOOTER = '''<footer><div class="wrap"><span>askuserquestions.com · field notes from building with AI agents</span><span>Made by Daniel Bally · © 2026</span><a href="#top">Back to top ↑</a></div></footer>'''


def head(title: str, description: str, path: str) -> str:
    t, d, url = escape(title, quote=True), escape(description, quote=True), escape(ORIGIN + path, quote=True)
    return f'''<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{d}">
<link rel="canonical" href="{url}"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta name="theme-color" content="#eceee9" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#111314" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS.replace('&', '&amp;')}"><link rel="stylesheet" href="/style.css">'''


HEAD_RE = re.compile(r'\{\{HEAD title="([^"]*)" description="([^"]*)" path="([^"]*)"\}\}')


def caught_fields() -> dict[str, str]:
    """Render the /caught/ placeholders from the findings dataset."""
    data = json.loads((ROOT / 'data/verifier_findings.json').read_text())
    cats = sorted(data['categories'], key=lambda c: -c['count'])
    labels = {c['id']: c['label'] for c in cats}
    t = data['totals']
    top = max(c['count'] for c in cats) or 1
    bars = ''.join(
        f'<div class="bar-row" role="listitem" tabindex="0" data-label="{escape(c["label"], quote=True)}" '
        f'data-count="{c["count"]}" data-definition="{escape(c["definition"], quote=True)}">'
        f'<span class="bar-label">{escape(c["label"])}</span><span class="bar-track">'
        f'<span class="bar-fill" style="width:{c["count"] / top * 100:.1f}%"></span>'
        f'<span class="bar-value">{c["count"]}</span></span></div>' for c in cats)
    table = ('<table><thead><tr><th>Category</th><th>Definition</th><th class="num">Findings</th></tr></thead><tbody>'
             + ''.join(f'<tr><td>{escape(c["label"])}</td><td>{escape(c["definition"])}</td><td class="num">{c["count"]}</td></tr>' for c in cats)
             + '</tbody></table>')
    stats = ''.join(f'<div class="stat"><b>{v:,}</b><span>{escape(k)}</span></div>' for k, v in (
        ('review events recorded', t['review_events']),
        ('ended in a FAIL verdict', t['events_with_fail']),
        ('individual findings described', t['findings_counted']),
        ('projects', t['projects'])))
    items = []
    for e in data['events']:
        for f in e.get('findings', []):
            meta = ' · '.join(x for x in (e.get('date') or 'undated', e['project'], f'{e.get("builder", "unknown")} built', f'{e.get("reviewer", "unknown")} reviewed', labels.get(f['category'], f['category'])) if x)
            items.append(f'<li data-category="{escape(f["category"], quote=True)}"><div class="meta">{escape(meta)}</div><div class="text">{escape(f["text"])}</div></li>')
    filters = '<button type="button" data-filter="all" aria-pressed="true">All</button>' + ''.join(
        f'<button type="button" data-filter="{escape(c["id"], quote=True)}" aria-pressed="false">{escape(c["label"])} · {c["count"]}</button>' for c in cats)
    notable = ''.join(f'<li>{escape(n["text"])} <span class="mono">({escape(n["source"].split("/")[0])})</span></li>' for n in data['notable'][:5])
    fragments = {k: (ROOT / f'content/caught-{k.lower()}.html') for k in ('INTRO', 'ANALYSIS')}
    out = {
        '{{STATS}}': stats, '{{BARS}}': bars, '{{CATEGORY_TABLE}}': table, '{{LEDGER}}': ''.join(items),
        '{{FILTERS}}': filters, '{{NOTABLE}}': notable, '{{METHOD}}': escape(data['method']),
        '{{CAVEATS}}': ''.join(f'<li>{escape(c)}</li>' for c in data['caveats']),
        '{{GENERATED}}': escape(data['generated']),
        '{{CAUGHT_SUMMARY}}': escape(data.get('summary') or
            f'{t["review_events"]:,} independent reviews across {t["projects"]} agent-built projects: what they found that the builder had missed.', quote=True),
    }
    for key, file in fragments.items():
        out[f'{{{{{key}}}}}'] = file.read_text() if file.is_file() else ''
    return out


def build() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SITE, DIST)
    fields = caught_fields()
    pages = sorted(DIST.rglob('*.html'))
    for page in pages:
        html = page.read_text()
        for marker, value in fields.items():
            html = html.replace(marker, value)
        html = HEAD_RE.sub(lambda m: head(*m.groups()), html)
        html = html.replace('{{HEADER}}', HEADER).replace('{{FOOTER}}', FOOTER)
        page.write_text(html)
    urls = [p.relative_to(DIST).parent.as_posix() for p in pages if p.name == 'index.html']
    (DIST / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{ORIGIN}/{"" if u == "." else u + "/"}</loc></url>\n' for u in sorted(urls)) + '</urlset>\n')
    digest = hashlib.sha256()
    for f in sorted(DIST.rglob('*')):
        if f.is_file():
            digest.update(f.relative_to(DIST).as_posix().encode() + b'\0' + f.read_bytes() + b'\0')
    try:
        commit = os.environ.get('RENDER_GIT_COMMIT') or subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        commit = 'unknown'
    (DIST / 'deployment.json').write_text(json.dumps({'source_commit': commit, 'content_sha256': digest.hexdigest()}, sort_keys=True) + '\n')
    print(f'Built dist/ with {len(pages)} pages.')


if __name__ == '__main__':
    build()
