#!/usr/bin/env python3
"""Verify dist/: links resolve, one h1 per page, templates expanded, and no private data shipped."""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'

PRIVATE_PATTERNS = {
    'email address': re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+'),
    'absolute local path': re.compile(r'/(Users|Volumes|private/tmp)/'),
    'secret-like token': re.compile(r'\b(sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b'),
}
FORBIDDEN_NAMES = {'.env', 'AGENTS.md', 'CLAUDE.md', 'SESSION.md', 'task.md'}


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []
        self.ids: set[str] = set()
        self.h1 = 0
        self.imgs_without_alt = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = dict(attrs)
        if d.get('id'):
            self.ids.add(d['id'])
        if tag == 'h1':
            self.h1 += 1
        if tag == 'img' and 'alt' not in d:
            self.imgs_without_alt += 1
        for key in ('href', 'src'):
            if d.get(key):
                self.refs.append(d[key])


def verify() -> list[str]:
    errors: list[str] = []
    if not DIST.is_dir():
        return ['dist/ missing: run execution/build_site.py']
    pages: dict[Path, Page] = {}
    for file in DIST.rglob('*.html'):
        text = file.read_text()
        page = Page()
        page.feed(text)
        pages[file] = page
        rel = file.relative_to(DIST)
        if '{{' in text:
            errors.append(f'{rel}: unexpanded template marker')
        if page.h1 != 1:
            errors.append(f'{rel}: expected one h1, found {page.h1}')
        if page.imgs_without_alt:
            errors.append(f'{rel}: {page.imgs_without_alt} img without alt')
    for file, page in pages.items():
        for ref in page.refs:
            parts = urlsplit(ref)
            if parts.scheme or parts.netloc or ref.startswith(('mailto:', 'tel:')):
                continue
            path = unquote(parts.path)
            target = file if not path else (DIST / path.lstrip('/') if path.startswith('/') else file.parent / path)
            if target.is_dir():
                target = target / 'index.html'
            if not target.is_file():
                errors.append(f'{file.relative_to(DIST)}: broken link {ref}')
            elif parts.fragment and target in pages and parts.fragment not in pages[target].ids:
                errors.append(f'{file.relative_to(DIST)}: missing fragment {ref}')
    for file in DIST.rglob('*'):
        if not file.is_file():
            continue
        rel = file.relative_to(DIST)
        if file.name in FORBIDDEN_NAMES or '.tmp' in rel.parts:
            errors.append(f'private scaffold shipped: {rel}')
        if file.suffix in {'.html', '.js', '.css', '.json', '.xml', '.txt', '.svg'}:
            text = file.read_text(errors='replace')
            for label, pattern in PRIVATE_PATTERNS.items():
                if m := pattern.search(text):
                    errors.append(f'{rel}: {label} ({m.group(0)[:40]})')
    data = json.loads((ROOT / 'data/verifier_findings.json').read_text())
    for e in data['events']:
        if not e.get('source') or not e.get('project'):
            errors.append(f'finding event without source: {e}')
    ids = {c['id'] for c in data['categories']}
    counted = {}
    for e in data['events']:
        for f in e.get('findings', []):
            if f['category'] not in ids:
                errors.append(f'unknown category {f["category"]}')
            counted[f['category']] = counted.get(f['category'], 0) + 1
    for c in data['categories']:
        if counted.get(c['id'], 0) != c['count']:
            errors.append(f'category {c["id"]}: count {c["count"]} != listed findings {counted.get(c["id"], 0)}')
    if sum(counted.values()) != data['totals']['findings_counted']:
        errors.append(f'totals.findings_counted {data["totals"]["findings_counted"]} != listed {sum(counted.values())}')
    return errors


if __name__ == '__main__':
    problems = verify()
    if problems:
        print('\n'.join(problems))
        sys.exit(1)
    print(f'PASS: {len(list(DIST.rglob("*.html")))} pages; links resolve; no private data patterns; dataset counts consistent.')
