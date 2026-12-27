#!/usr/bin/env python3
"""
scripts/optimize_site_speed.py
Eliminates render-blocking scripts, #loader splash delays, GPU-heavy fixed
backgrounds/excessive blur, and adds content-visibility:auto for fast FCP/LCP/INP.
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PERF_CSS = """<style id="perf-paint-opt">
body{background-attachment:scroll!important}
#loader{display:none!important;pointer-events:none!important}
section:not(.hero-section):not(.br-hero),footer{content-visibility:auto;contain-intrinsic-size:auto 550px}
</style>"""

def optimize_html(html, p):
    orig = html

    # 1. Defer render-blocking GSAP, ScrollTrigger, SweetAlert2, and script.min.js
    def add_defer(m):
        tag = m.group(0)
        if re.search(r'\b(defer|async)\b', tag, re.I):
            return tag
        return tag[:-1] + ' defer>'

    html = re.sub(
        r'<script\b[^>]*\bsrc=["\'][^"\']*(?:gsap|ScrollTrigger|sweetalert2|script\.min\.js|exit-intent-concierge\.js|search-manager\.js)[^"\']*["\'][^>]*>',
        add_defer,
        html,
        flags=re.I
    )

    # 2. Remove background-attachment:fixed and tone down heavy blur(28px)/blur(24px) to blur(8px)
    html = html.replace('background-attachment:fixed', 'background-attachment:scroll')
    html = html.replace('background-attachment: fixed', 'background-attachment: scroll')
    html = html.replace('blur(28px)', 'blur(8px)').replace('blur(24px)', 'blur(8px)')

    # 3. Ensure #loader never blocks FCP/LCP and below-the-fold sections use content-visibility:auto
    if 'id="perf-paint-opt"' not in html and '</head>' in html:
        html = html.replace('</head>', PERF_CSS + '\n</head>', 1)

    return html if html != orig else None

def main():
    updated = 0
    for root, dirs, files in os.walk(BASE_DIR):
        if any(x in root for x in ['.git', 'node_modules', 'dist', 'scratch', '.gemini', 'components', 'scripts', 'web-stories']):
            continue
        for f in files:
            if not f.endswith('.html') or f.startswith('google'):
                continue
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                html = fp.read()
            new_html = optimize_html(html, p)
            if new_html is not None:
                with open(p, 'w', encoding='utf-8') as fp:
                    fp.write(new_html)
                updated += 1
    print(f"Optimized loading & paint performance across {updated} HTML files.")

if __name__ == '__main__':
    main()
