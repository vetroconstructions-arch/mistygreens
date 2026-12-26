#!/usr/bin/env python3
"""
scripts/sanitize_code_padding_spelling.py
Sanitizes code, HTML5 validity, mobile table padding/overflow, duplicate IDs,
empty audio src="", and spelling/double-word issues across all HTML files.
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def wrap_bare_tables(html):
    # Wrap <table>...</table> that aren't already inside an overflow-x / table-wrap container
    out = []
    pos = 0
    for m in re.finditer(r'<table\b[^>]*>.*?</table>', html, flags=re.DOTALL | re.I):
        before = html[max(0, m.start() - 140):m.start()]
        if 'overflow-x' in before or 'table-wrap' in before:
            continue
        out.append(html[pos:m.start()])
        out.append('<div style="overflow-x:auto;-webkit-overflow-scrolling:touch;margin:1rem 0;">' + m.group(0) + '</div>')
        pos = m.end()
    if not out:
        return html
    out.append(html[pos:])
    return ''.join(out)

def dedupe_ids(html, id_name):
    # Keep the first id="id_name", rename subsequent occurrences to id="id_name-2", "-3", etc.
    count = 0
    def repl(m):
        nonlocal count
        count += 1
        if count == 1:
            return m.group(0)
        return f'id="{id_name}-{count}"'
    return re.sub(rf'\bid=["\']{re.escape(id_name)}["\']', repl, html)

def sanitize_file(html, p):
    orig = html

    # 1. Remove empty src="" on <audio id="sahyadri-ambient" loop src="" ...>
    html = re.sub(r'(<audio\b[^>]*?)\s+src=["\']\s*["\']', r'\1 preload="none"', html, flags=re.I)

    # 2. Fix p a { min-height: 48px !important; display: inline-flex !important ... } in index.html
    html = html.replace(
        'footer a,.footer-section a,p a{min-height:48px!important;display:inline-flex!important;align-items:center!important;padding:6px 4px!important}',
        'footer a,.footer-section a{min-height:44px!important;display:inline-flex!important;align-items:center!important;padding:4px!important}'
    )

    # 3. Fix double words in prose (outside tags/scripts)
    html = re.sub(r'\bthe\s+The\b', 'the', html)
    html = re.sub(r'\bBhugaon\s+Bhugaon\b', 'Bhugaon', html, flags=re.I)

    # 4. Wrap bare <table> elements in overflow-x:auto container for mobile padding/scroll
    html = wrap_bare_tables(html)

    # 5. Deduplicate known duplicate IDs from shared modal/form injections
    for dup_id in ('concierge-phone', 'wa-optin'):
        if len(re.findall(rf'\bid=["\']{re.escape(dup_id)}["\']', html)) > 1:
            html = dedupe_ids(html, dup_id)

    return html if html != orig else None

def main():
    updated = 0
    for root, dirs, files in os.walk(BASE_DIR):
        if any(x in root for x in ['.git', 'node_modules', 'dist', 'scratch', '.gemini', 'components', 'scripts']):
            continue
        for f in files:
            if not f.endswith('.html') or f.startswith('google'):
                continue
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                html = fp.read()
            new_html = sanitize_file(html, p)
            if new_html is not None:
                with open(p, 'w', encoding='utf-8') as fp:
                    fp.write(new_html)
                updated += 1
    print(f"Sanitized code, padding, and spelling across {updated} HTML files.")

if __name__ == '__main__':
    main()
