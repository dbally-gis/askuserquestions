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
    'Globe & Atlas project name (no cross-links rule)': re.compile(r'\b(ga-[a-z]+-[a-z-]+|GA-H3-SEMANTIC-CANVAS|globe-and-atlas)\b'),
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
    errors.extend(verify_gaps())
    errors.extend(verify_asked())
    return errors


def verify_asked() -> list[str]:
    """Consistency checks for data/asked.json, when present."""
    path = ROOT / 'data/asked.json'
    if not path.is_file():
        return []
    errors: list[str] = []
    data = json.loads(path.read_text())
    labels = {'askable', 'needed_a_draft', 'agent_error', 'new_direction'}
    events = data['corrections']
    for e in events:
        if not e.get('source') or not e.get('project'):
            errors.append(f'asked: correction without source: {e.get("id")}')
        for k in ('label_a', 'label_b', 'label_final'):
            if e.get(k) not in labels:
                errors.append(f'asked: {e.get("id")} has invalid {k}')
        if e.get('label_final') == 'askable' and not e.get('the_question'):
            errors.append(f'asked: askable {e.get("id")} without the_question')
    for r in data['labels']:
        n = sum(1 for e in events if e.get('label_final') == r['id'])
        if n != r['count']:
            errors.append(f'asked: label {r["id"]} count {r["count"]} != listed {n}')
    if len(events) != data['totals']['corrections']:
        errors.append('asked: totals.corrections differs from listed')
    agreed = sum(1 for e in events if e.get('label_a') == e.get('label_b'))
    a = data['agreement']
    if a['n'] != len(events) or a['agreed'] != agreed or a['percent'] != round(agreed / len(events) * 100):
        errors.append(f'asked: agreement {a["agreed"]}/{a["n"]} ({a["percent"]}%) != recomputed {agreed}/{len(events)}')
    if len(data.get('questions', [])) != data['totals']['questions_asked']:
        errors.append('asked: totals.questions_asked differs from listed')
    return errors


def verify_gaps() -> list[str]:
    """Consistency checks for data/feynman_gaps.json, when present."""
    path = ROOT / 'data/feynman_gaps.json'
    if not path.is_file():
        return []
    errors: list[str] = []
    data = json.loads(path.read_text())
    gaps, t = data['gaps'], data['totals']
    cat_ids = {c['id'] for c in data['categories']}
    outcomes = {'closed_verified', 'became_problem', 'superseded', 'still_open'}
    for g in gaps:
        if not g.get('source') or not g.get('project'):
            errors.append(f'gap without source: {g.get("text", "")[:60]}')
        if g['category'] not in cat_ids:
            errors.append(f'gap with unknown category {g["category"]}')
        if g.get('traced') and g.get('outcome') not in outcomes:
            errors.append(f'traced gap without a valid outcome: {g.get("text", "")[:60]}')
        if g.get('outcome') in {'closed_verified', 'became_problem'} and not g.get('outcome_source'):
            errors.append(f'{g["outcome"]} gap without evidence source: {g.get("text", "")[:60]}')
    for c in data['categories']:
        n = sum(1 for g in gaps if g['category'] == c['id'])
        if n != c['count']:
            errors.append(f'gaps category {c["id"]}: count {c["count"]} != listed {n}')
    traced = [g for g in gaps if g.get('traced')]
    for k in outcomes:
        n = sum(1 for g in traced if g['outcome'] == k)
        if n != data['outcomes'].get(k, 0):
            errors.append(f'gaps outcome {k}: count {data["outcomes"].get(k, 0)} != listed {n}')
    if len(traced) != t['traced_sample']:
        errors.append(f'gaps traced_sample {t["traced_sample"]} != listed {len(traced)}')
    if len(gaps) != t['unique_gaps']:
        errors.append(f'gaps unique_gaps {t["unique_gaps"]} != listed {len(gaps)}')
    if sum(1 for g in gaps if g.get('vacuous')) != t['vacuous']:
        errors.append('gaps vacuous total differs from listed')
    return errors


if __name__ == '__main__':
    problems = verify()
    if problems:
        print('\n'.join(problems))
        sys.exit(1)
    print(f'PASS: {len(list(DIST.rglob("*.html")))} pages; links resolve; no private data patterns; dataset counts consistent.')
