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
<nav aria-label="Main navigation"><a href="/sharpen/">Sharpen</a><a href="/gates/">Review</a><a href="/caught/">Caught</a><a href="/gaps/">Gaps</a><a href="/#about">About</a></nav></header>'''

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


STEAL_RE = re.compile(r'\{\{STEAL ([a-z0-9-]+) title="([^"]*)"\}\}')


def steal_block(m: re.Match) -> str:
    """A copyable artifact ('Steal this') from content/steal/<name>.md."""
    name, title = m.groups()
    text = (ROOT / f'content/steal/{name}.md').read_text().strip()
    return (f'<section class="steal" aria-labelledby="steal-{name}"><div class="steal-head"><span class="chip">Steal this</span>'
            f'<h2 id="steal-{name}">{escape(title)}</h2><button type="button" class="copy" data-copy="steal-{name}-text">Copy</button></div>'
            f'<pre id="steal-{name}-text" tabindex="0"><code>{escape(text)}</code></pre></section>')


HEAD_RE = re.compile(r'\{\{HEAD title="([^"]*)" description="([^"]*)" path="([^"]*)"\}\}')


def public_project(name: str) -> str:
    """Workshop rule (2026-11-21): no Globe & Atlas cross-links, so G&A projects are not named."""
    return 'a publishing project' if name.startswith(('ga-', 'GA-', 'globe-and-atlas')) else name


def bar_rows(rows: list[dict], unit: str) -> str:
    """Single-series horizontal bars: rows need id, label, definition, count."""
    top = max((r['count'] for r in rows), default=0) or 1
    return ''.join(
        f'<div class="bar-row" role="listitem" tabindex="0" data-label="{escape(r["label"], quote=True)}" '
        f'data-count="{r["count"]}" data-unit="{escape(unit, quote=True)}" data-definition="{escape(r["definition"], quote=True)}">'
        f'<span class="bar-label">{escape(r["label"])}</span><span class="bar-track">'
        f'<span class="bar-fill" style="width:{r["count"] / top * 100:.1f}%"></span>'
        f'<span class="bar-value">{r["count"]:,}</span></span></div>' for r in rows)


def def_table(rows: list[dict], first: str, unit: str) -> str:
    return (f'<table><thead><tr><th>{escape(first)}</th><th>Definition</th><th class="num">{escape(unit.capitalize())}</th></tr></thead><tbody>'
            + ''.join(f'<tr><td>{escape(r["label"])}</td><td>{escape(r["definition"])}</td><td class="num">{r["count"]:,}</td></tr>' for r in rows)
            + '</tbody></table>')


def stat_tiles(pairs: list[tuple[str, int | str]]) -> str:
    return ''.join(f'<div class="stat"><b>{v:,}</b><span>{escape(k)}</span></div>' if isinstance(v, int)
                   else f'<div class="stat"><b>{escape(v)}</b><span>{escape(k)}</span></div>' for k, v in pairs)


def filter_buttons(rows: list[dict]) -> str:
    return '<button type="button" data-filter="all" aria-pressed="true">All</button>' + ''.join(
        f'<button type="button" data-filter="{escape(r["id"], quote=True)}" aria-pressed="false">{escape(r["label"])} · {r["count"]:,}</button>' for r in rows)


def ledger_item(category: str, meta: list[str], text: str) -> str:
    m = ' · '.join(x for x in meta if x)
    return f'<li data-category="{escape(category, quote=True)}"><div class="meta">{escape(m)}</div><div class="text">{escape(text)}</div></li>'


def common_fields(data: dict) -> dict[str, str]:
    return {
        '{{NOTABLE}}': ''.join(f'<li>{escape(n["text"])} <span class="mono">({escape(public_project(n["source"].split("/")[0]))})</span></li>' for n in data['notable'][:5]),
        '{{METHOD}}': escape(data['method']),
        '{{CAVEATS}}': ''.join(f'<li>{escape(c)}</li>' for c in data['caveats']),
        '{{GENERATED}}': escape(data['generated']),
    }


def fragments(slug: str) -> dict[str, str]:
    """Hand-written prose for a post, inserted before data markers so prose may use them."""
    return {f'{{{{{k}}}}}': (f.read_text() if (f := ROOT / f'content/{slug}-{k.lower()}.html').is_file() else '')
            for k in ('INTRO', 'ANALYSIS')}


def caught_fields() -> tuple[dict[str, str], dict[str, str]]:
    """Global and page fields for /caught/ from the findings dataset."""
    data = json.loads((ROOT / 'data/verifier_findings.json').read_text())
    cats = sorted(data['categories'], key=lambda c: -c['count'])
    labels = {c['id']: c['label'] for c in cats}
    t = data['totals']
    items = [ledger_item(f['category'], [e.get('date') or 'undated', public_project(e['project']), f'{e.get("builder", "unknown")} built',
                                         f'{e.get("reviewer", "unknown")} reviewed', labels.get(f['category'], f['category'])], f['text'])
             for e in data['events'] for f in e.get('findings', [])]
    summary = escape(data.get('summary') or f'{t["review_events"]:,} independent reviews across {t["projects"]} agent-built projects: what they found that the builder had missed.', quote=True)
    page = {
        '{{STATS}}': stat_tiles([('review events recorded', t['review_events']), ('ended in a FAIL verdict', t['events_with_fail']),
                                 ('individual findings described', t['findings_counted']), ('projects', t['projects'])]),
        '{{BARS}}': bar_rows(cats, 'findings'), '{{CATEGORY_TABLE}}': def_table(cats, 'Category', 'findings'),
        '{{LEDGER}}': ''.join(items), '{{FILTERS}}': filter_buttons(cats), **common_fields(data),
    }
    return {'{{CAUGHT_SUMMARY}}': summary}, page


def gaps_fields() -> tuple[dict[str, str], dict[str, str]]:
    """Global and page fields for /gaps/ from the Feynman-gap dataset (absent until the data exists)."""
    path = ROOT / 'data/feynman_gaps.json'
    if not path.is_file():
        return {}, {}
    data = json.loads(path.read_text())
    t, o = data['totals'], data['outcomes']
    cats = sorted(data['categories'], key=lambda c: -c['count'])
    labels = {c['id']: c['label'] for c in cats}
    outcome_defs = {
        'closed_verified': ('Checked later', 'A later record explicitly verifies the thing the gap named.'),
        'became_problem': ('Became a problem', 'A later record shows the unchecked thing failed or caused rework.'),
        'superseded': ('Made moot', 'The work was replaced or abandoned, so the gap stopped mattering.'),
        'still_open': ('No later word', 'No later record says either way.'),
    }
    outs = [{'id': k, 'label': v[0], 'definition': v[1], 'count': o.get(k, 0)} for k, v in outcome_defs.items()]
    traced = [g for g in data['gaps'] if g.get('traced')]
    answered = [g for g in traced if g['outcome'] in ('closed_verified', 'became_problem')]
    olabel = {r['id']: r['label'] for r in outs}
    items = [ledger_item(g['outcome'], [g.get('date') or 'undated', public_project(g['project']), labels.get(g['category'], g['category']), olabel.get(g['outcome'], g['outcome']),
                                        (f'after {g["days_to_outcome"]} day' + ('' if g['days_to_outcome'] == 1 else 's')) if g.get('days_to_outcome') is not None else ''],
                         g['text'] + (f' → {g["outcome_note"]}' if g.get('outcome_note') else '')) for g in traced]
    by_cat = data.get('outcomes_by_category', {})
    keys = [r['id'] for r in outs]
    cross = ('<table><thead><tr><th>Gap category</th>' + ''.join(f'<th class="num">{escape(r["label"])}</th>' for r in outs) + '</tr></thead><tbody>'
             + ''.join('<tr><td>' + escape(c['label']) + '</td>' + ''.join(f'<td class="num">{by_cat.get(c["id"], {}).get(k, 0)}</td>' for k in keys) + '</tr>' for c in cats)
             + '</tbody></table>')
    pct = lambda n, d: f'{round(n / d * 100)}%' if d else '0%'
    n_tr = t['traced_sample']
    summary = escape(data.get('summary') or f'{t["unique_gaps"]:,} things agents said they had not checked, across {t["projects"]} projects, and what happened to them.', quote=True)
    page = {
        '{{STATS}}': stat_tiles([('unverified items named', t['unique_gaps']), ('projects', t['projects']),
                                 ('traced to see what happened', n_tr), ('est. share of gaps with no later word after 2+ weeks', f'{data["weighted_estimate"]["still_open"]}%')]),
        '{{BARS}}': bar_rows(cats, 'gaps'), '{{CATEGORY_TABLE}}': def_table(cats, 'Category', 'gaps'),
        '{{OUTCOME_BARS}}': bar_rows(outs, 'traced gaps'), '{{OUTCOME_TABLE}}': def_table(outs, 'Outcome', 'traced gaps'),
        '{{CROSS_TABLE}}': cross, '{{LEDGER}}': ''.join(items), '{{FILTERS}}': filter_buttons(outs), **common_fields(data),
        '{{N_UNIQUE}}': f'{t["unique_gaps"]:,}', '{{N_RAW}}': f'{t["gap_lines_raw"]:,}', '{{N_PROJECTS}}': str(t['projects']),
        '{{N_VACUOUS}}': f'{t["vacuous"]:,}', '{{N_TRACED}}': f'{n_tr:,}',
        '{{I_CLOSED}}': str(t.get('incidents', {}).get('closed_verified', '')), '{{I_PROBLEM}}': str(t.get('incidents', {}).get('became_problem', '')),
        '{{N_ELIGIBLE}}': f'{t.get("eligible_for_trace", 0):,}', '{{I_PROBLEM_OWNER}}': str(t.get('problem_incidents_found_by_owner', {}).get('count', 0)),
        '{{SECOND_CHECKED}}': str(t.get('second_pass', {}).get('checked', 0)), '{{SECOND_CHANGED}}': str(t.get('second_pass', {}).get('changed', 0)),
        '{{D_SAME}}': str(sum(1 for g in answered if g.get('days_to_outcome') == 0)), '{{D_OVER7}}': str(sum(1 for g in answered if (g.get('days_to_outcome') or 0) > 7)),
        '{{N_ANSWERED}}': str(len(answered)), '{{N_ANSWERED_2D}}': str(sum(1 for g in answered if (g.get('days_to_outcome') or 0) <= 2)),
        '{{MAX_DAYS}}': str(max((g.get('days_to_outcome') or 0) for g in answered) if answered else 0),
        **{f'{{{{W_{k.upper()}}}}}': f'{data["weighted_estimate"][k]}%' for k in keys},
        **{f'{{{{CAT_{c["id"].upper()}}}}}': f'{c["count"]:,}' for c in cats},
        **{f'{{{{CATPCT_{c["id"].upper()}}}}}': pct(c['count'], t['unique_gaps']) for c in cats},
        **{f'{{{{S_{c["id"].upper()}_{k.upper()}}}}}': str(by_cat.get(c['id'], {}).get(k, 0)) for c in cats for k in keys},
        **{f'{{{{S_{c["id"].upper()}_N}}}}': str(sum(by_cat.get(c['id'], {}).values())) for c in cats},
        **{f'{{{{N_{k.upper()}}}}}': f'{o.get(k, 0):,}' for k in keys},
        **{f'{{{{PCT_{k.upper()}}}}}': pct(o.get(k, 0), n_tr) for k in keys},
    }
    return {'{{GAPS_SUMMARY}}': summary, '__draft__': data.get('status') == 'draft'}, page


def asked_fields() -> tuple[dict[str, str], dict[str, str]]:
    """Global and page fields for /asked/ from the owner-corrections dataset (absent until the data exists)."""
    path = ROOT / 'data/asked.json'
    if not path.is_file():
        return {}, {}
    data = json.loads(path.read_text())
    t, a = data['totals'], data['agreement']
    order = ['askable', 'needed_a_draft', 'agent_error', 'new_direction']
    names = {'askable': 'A question would have done it', 'needed_a_draft': 'Needed something to look at',
             'agent_error': 'The agent got it wrong', 'new_direction': 'The goal moved'}
    by_id = {r['id']: r for r in data['labels']}
    rows = [{'id': k, 'label': names[k], 'definition': by_id.get(k, {}).get('definition', ''), 'count': by_id.get(k, {}).get('count', 0)} for k in order]
    n = t['corrections']
    pct = lambda x, d: f'{round(x / d * 100)}%' if d else '0%'
    kinds = data.get('by_kind', {})
    kind_rows = sorted(kinds.items(), key=lambda kv: -sum(kv[1].values()))
    cross = ('<table><thead><tr><th>Kind of work</th>' + ''.join(f'<th class="num">{escape(names[k])}</th>' for k in order) + '<th class="num">Total</th></tr></thead><tbody>'
             + ''.join('<tr><td>' + escape(kd.replace('_', ' ')) + '</td>' + ''.join(f'<td class="num">{v.get(k, 0)}</td>' for k in order) + f'<td class="num">{sum(v.values())}</td></tr>' for kd, v in kind_rows)
             + '</tbody></table>')
    items = []
    for e in data['corrections']:
        lab = e.get('label_final')
        text = e['correction'] + (f' → Question: {e["the_question"]}' if lab == 'askable' and e.get('the_question') else '')
        items.append(ledger_item(lab, [e.get('date') or 'undated', public_project(e['project']), e.get('kind_of_work', '').replace('_', ' '), names.get(lab, lab)], text))
    qs = data.get('questions', [])
    q_variants = sum(1 for q in qs if q.get('form') == 'variants')
    q_rework = sum(1 for q in qs if q.get('rework') == 'yes')
    summary = escape(data.get('summary') or f'{n} times the owner corrected an agent, sorted by whether one question beforehand would have prevented it.', quote=True)
    page = {
        '{{STATS}}': stat_tiles([('owner corrections found', n), ('projects', t['projects']),
                                 ('could have been prevented by one question', pct(by_id.get('askable', {}).get('count', 0), n)),
                                 ('agreement between two independent readers', f'{a["percent"]}%')]),
        '{{BARS}}': bar_rows(rows, 'corrections'), '{{CATEGORY_TABLE}}': def_table(rows, 'Verdict', 'corrections'),
        '{{CROSS_TABLE}}': cross, '{{LEDGER}}': ''.join(items), '{{FILTERS}}': filter_buttons(rows), **common_fields(data),
        '{{N_CORR}}': str(n), '{{N_PROJECTS}}': str(t['projects']), '{{N_Q}}': str(len(qs)), '{{Q_VARIANTS}}': str(q_variants),
        '{{Q_QUESTIONS}}': str(len(qs) - q_variants), '{{Q_REWORK}}': str(q_rework),
        '{{AGREE_PCT}}': f'{a["percent"]}%', '{{AGREE_N}}': str(a['agreed']), '{{KAPPA}}': f'{a["cohens_kappa"]:.2f}',
        **{f'{{{{L_{k.upper()}}}}}': str(r['count']) for k, r in zip(order, rows)},
        **{f'{{{{LPCT_{k.upper()}}}}}': pct(r['count'], n) for k, r in zip(order, rows)},
        **{f'{{{{K_{kd.upper()}_{k.upper()}}}}}': str(v.get(k, 0)) for kd, v in kinds.items() for k in order},
        **{f'{{{{K_{kd.upper()}_N}}}}': str(sum(v.values())) for kd, v in kinds.items()},
    }
    return {'{{ASKED_SUMMARY}}': summary, '__draft__': data.get('status') == 'draft'}, page


def essay_fields(slug: str):
    """Fields for a prose-and-artifact post: data/<slug>.json carries only status and date."""
    def fields() -> tuple[dict[str, str], dict[str, str]]:
        path = ROOT / f'data/{slug}.json'
        if not path.is_file():
            return {}, {}
        data = json.loads(path.read_text())
        page = {'{{GENERATED}}': escape(data['generated'])}
        if 'ab' in data:
            page['{{AB_LIMIT}}'] = escape(f"The with-and-without comparison: {data['ab']['method']} Model: {data['ab']['runs'][0]['model']}. One run per arm, so small differences may be noise; the full outputs are in the site's source repository.")
        return {'__draft__': data.get('status') == 'draft'}, page
    return fields


def gates_fields() -> tuple[dict[str, str], dict[str, str]]:
    """Fields for /gates/: the reviewer test table, built from data/gates.json."""
    path = ROOT / 'data/gates.json'
    if not path.is_file():
        return {}, {}
    data = json.loads(path.read_text())
    arms = data['arms']
    rows = [('Planted defects found', lambda r: sum(x['D1'] + x['D2'] + x['D3'] + x['D4'] for x in r), 4),
            ('Recommended the right fix for the failing test', lambda r: sum(x['right_fix'] == 'yes' for x in r), 1),
            ('Showed it ran the tests (command or output)', lambda r: sum(x['quoted_output'] for x in r), 1),
            ("Said what it couldn't check", lambda r: sum(x['not_checked'] for x in r), 1)]
    by_arm = {a: [x for x in data['runs'] if x['arm'] == a] for a in arms}
    head = '<tr><th></th>' + ''.join(f'<th class="num">{escape(label)}</th>' for label in arms.values()) + '</tr>'
    body = ''.join('<tr><td>' + escape(name) + '</td>' + ''.join(f'<td class="num">{fn(by_arm[a])} of {per * len(by_arm[a])}</td>' for a in arms) + '</tr>' for name, fn, per in rows)
    table = f'<div class="table-wrap"><table class="results"><thead>{head}</thead><tbody>{body}</tbody></table></div>'
    page = {'{{GENERATED}}': escape(data['generated']), '{{GATES_TABLE}}': table, '{{GATES_METHOD}}': escape(data['method']),
            '{{GATES_PREDICTION}}': escape(data['prediction']), '{{N_RUNS}}': str(len(by_arm['gates'])), '{{PLAIN_PROMPT}}': escape(data['prompts']['plain'].strip())}
    return {'__draft__': data.get('status') == 'draft'}, page


PAGES = {'caught/index.html': ('caught', caught_fields), 'gaps/index.html': ('gaps', gaps_fields), 'asked/index.html': ('asked', asked_fields),
         'sharpen/index.html': ('sharpen', essay_fields('sharpen')), 'gates/index.html': ('gates', gates_fields)}


def build() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SITE, DIST)
    global_fields: dict[str, str] = {}
    page_fields: dict[str, tuple[str, dict[str, str]]] = {}
    for rel, (slug, fn) in PAGES.items():
        g, f = fn()
        if f and g.get('__draft__') and os.environ.get('AUQ_DRAFTS') != '1':
            f = {}  # draft: only built with AUQ_DRAFTS=1, so a deploy can't publish it
        g.pop('__draft__', None)
        if not f:  # no dataset yet (or a draft): leave the page out rather than ship empty markers
            shutil.rmtree(DIST / Path(rel).parent, ignore_errors=True)
            continue
        global_fields.update(g)
        page_fields[rel] = (slug, f)
    pages = sorted(DIST.rglob('*.html'))
    for page in pages:
        html = page.read_text()
        rel = page.relative_to(DIST).as_posix()
        if rel in page_fields:
            slug, fields = page_fields[rel]
            for marker, value in {**fragments(slug), **fields}.items():
                html = html.replace(marker, value)
        for marker, value in global_fields.items():
            html = html.replace(marker, value)
        html = STEAL_RE.sub(steal_block, html)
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
