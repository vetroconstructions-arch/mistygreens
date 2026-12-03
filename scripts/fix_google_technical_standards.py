#!/usr/bin/env python3
"""
scripts/fix_google_technical_standards.py
Fixes technical Google Web Standards & Search Essentials compliance across all HTML pages:
- Deduplicates gtag.js script tags and CSS preload tags
- Normalizes og:url and JSON-LD BreadcrumbList URLs to https://www.paranjapetownship.com/
- Fixes malformed price asterisks (*+*)
- Ensures rel="noopener noreferrer" on target="_blank" links
- Updates expired Event schema dates to upcoming dates (2026-12-13)
- Adds <main id="main-content"> landmark to non-story pages missing <main>
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GTAG_TAG = '<script async src="https://www.googletagmanager.com/gtag/js?id=AW-17430583486"></script>'
CSS_PRELOAD_RE = re.compile(r'<link[^>]+rel=["\']preload["\'][^>]+href=["\']/style\.min\.css[^"\']*["\'][^>]*>\s*', re.I)

def fix_html(html, filepath):
    orig = html

    # 1. Deduplicate gtag.js script
    if html.count(GTAG_TAG) > 1:
        first_idx = html.find(GTAG_TAG)
        before = html[:first_idx + len(GTAG_TAG)]
        after = html[first_idx + len(GTAG_TAG):].replace(GTAG_TAG + '\n', '').replace(GTAG_TAG, '')
        html = before + after

    # 2. Deduplicate CSS preload
    preloads = list(CSS_PRELOAD_RE.finditer(html))
    if len(preloads) > 1:
        # Keep first, remove subsequent
        parts = []
        last = 0
        for i, m in enumerate(preloads):
            if i == 0:
                continue
            parts.append(html[last:m.start()])
            last = m.end()
        parts.append(html[last:])
        html = ''.join(parts)

    # 3. Normalize non-www paranjapetownship.com in og:url and JSON-LD
    html = html.replace('content="https://paranjapetownship.com/', 'content="https://www.paranjapetownship.com/')
    html = html.replace('"https://paranjapetownship.com/', '"https://www.paranjapetownship.com/')

    # 4. Fix malformed price asterisks
    html = html.replace('*+*', '*+')
    html = html.replace('* +', '*+')

    # 5. Add rel="noopener noreferrer" to target="_blank" links missing noopener
    def fix_blank(m):
        tag = m.group(0)
        if 'noopener' in tag.lower():
            return tag
        if re.search(r'rel=["\']([^"\']*)["\']', tag, re.I):
            return re.sub(r'rel=(["\'])([^"\']*)\1', r'rel=\1\2 noopener noreferrer\1', tag, flags=re.I)
        return tag[:-1] + ' rel="noopener noreferrer">'
    html = re.sub(r'<a\b[^>]*target=["\']_blank["\'][^>]*>', fix_blank, html, flags=re.I)

    # 6. Update past Event schema dates (2020-01 to 2026-11) to upcoming Dec 2026 weekend
    if '"@type": "Event"' in html or '"@type":"Event"' in html:
        html = re.sub(
            r'("startDate"\s*:\s*")202[0-6]-(?:0[1-9]|1[01])-\d{2}(T[^"]*")',
            r'\g<1>2026-12-13\g<2>',
            html
        )
        html = re.sub(
            r'("endDate"\s*:\s*")202[0-6]-(?:0[1-9]|1[01])-\d{2}(T[^"]*")',
            r'\g<1>2026-12-13\g<2>',
            html
        )

    # 7. Add <main id="main-content"> if missing (skip web-stories, components, 404, google verification)
    is_story = '/web-stories/' in filepath
    if not is_story and not re.search(r'<main\b', html, re.I):
        # Insert <main id="main-content"> right after </header> (or after <body> if no </header>)
        header_end = html.find('</header>')
        if header_end != -1:
            insert_start = header_end + len('</header>')
        else:
            body_m = re.search(r'<body\b[^>]*>', html, re.I)
            insert_start = body_m.end() if body_m else -1

        # Find closing point before <footer
        footer_idx = html.find('<footer')
        if footer_idx == -1:
            footer_idx = html.rfind('</body>')

        if insert_start != -1 and footer_idx != -1 and insert_start < footer_idx:
            html = (
                html[:insert_start]
                + '\n<main id="main-content">\n'
                + html[insert_start:footer_idx]
                + '\n</main>\n'
                + html[footer_idx:]
            )

    return html if html != orig else None

def main():
    updated = 0
    for root, dirs, files in os.walk(BASE_DIR):
        if any(x in root for x in ['.git', 'node_modules', 'dist', 'scratch', '.gemini', 'components']):
            continue
        for f in files:
            if not f.endswith('.html'):
                continue
            if f.startswith('google') or f in ('404.html', 'thank-you.html') or '/thank-you/' in root:
                continue
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                html = fp.read()
            new_html = fix_html(html, p)
            if new_html is not None:
                with open(p, 'w', encoding='utf-8') as fp:
                    fp.write(new_html)
                updated += 1
    print(f"Updated {updated} HTML files for technical Google standards.")

if __name__ == '__main__':
    main()
