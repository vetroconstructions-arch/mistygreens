#!/usr/bin/env python3
"""
Automated Security & Robustness Audit for Paranjape Township
Validates edge firewall rules, CSP directives, API CORS/validation, and Cloudflare config.
"""

import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def check_js_syntax():
    js_files = sorted(
        list((ROOT / "functions").rglob("*.js"))
    )
    for path in js_files:
        res = subprocess.run(["node", "--check", str(path)], capture_output=True, text=True)
        if res.returncode != 0:
            raise AssertionError(f"JS syntax error in {path}: {res.stderr}")
    return len(js_files)


def check_routes():
    routes = json.loads((ROOT / "_routes.json").read_text(encoding="utf-8"))
    excludes = routes.get("exclude", [])
    for forbidden in ["/scripts/*", "/.git/*", "/scratch/*", "/keys/*"]:
        if forbidden in excludes:
            raise AssertionError(f"_routes.json must not exclude {forbidden} from edge firewall")


def check_middleware_and_headers():
    mw = (ROOT / "functions" / "_middleware.js").read_text(encoding="utf-8")
    headers = (ROOT / "_headers").read_text(encoding="utf-8")

    required_csp_tokens = [
        "frame-ancestors 'self'",
        "form-action 'self'",
        "object-src 'none'",
        "base-uri 'self'",
        "upgrade-insecure-requests",
        "worker-src 'self'",
        "manifest-src 'self'",
    ]
    for token in required_csp_tokens:
        if token not in mw:
            raise AssertionError(f"Missing CSP token in _middleware.js: {token}")
        if token not in headers:
            raise AssertionError(f"Missing CSP token in _headers: {token}")

    if "default-src 'self' https:" in mw or "default-src 'self' https:" in headers:
        raise AssertionError("Overly permissive wildcard https: in default-src")

    for hdr in ["Origin-Agent-Cluster", "X-Permitted-Cross-Domain-Policies", "Strict-Transport-Security"]:
        if hdr not in mw or hdr not in headers:
            raise AssertionError(f"Missing security header {hdr}")


def check_apis():
    for api_name in ["enquiry.js", "lead-capture.js"]:
        text = (ROOT / "functions" / "api" / api_name).read_text(encoding="utf-8")
        if '"Access-Control-Allow-Origin": "*"' in text or "'Access-Control-Allow-Origin': '*'" in text:
            raise AssertionError(f"Wildcard CORS found in lead endpoint {api_name}")
        for fn in ["isTrustedOrigin", "validateLeadPayload", "checkIpBurstLimit", "checkDuplicateLead"]:
            if fn not in text:
                raise AssertionError(f"Missing {fn} in {api_name}")

    for pub_api in ["ai-answers.js", "inventory.js", "township-knowledge.js"]:
        text = (ROOT / "functions" / "api" / pub_api).read_text(encoding="utf-8")
        if "onRequestHead" not in text:
            raise AssertionError(f"Missing onRequestHead in {pub_api}")


def check_wrangler():
    wrangler = (ROOT / "wrangler.toml").read_text(encoding="utf-8")
    if "[observability.logs]" not in wrangler or "[observability.traces]" not in wrangler:
        raise AssertionError("Missing observability logs/traces in wrangler.toml")


def check_anti_spam_compliance():
    kw_meta_re = re.compile(r'<meta[^>]+name=["\']keywords["\'][^>]+content=["\']([^"\']*)["\']', re.I)
    script_re = re.compile(r"<script\b[^>]*>.*?</script>", re.I | re.S)
    ld_re = re.compile(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', re.I | re.S)
    tag_re = re.compile(r"<[^>]+>")
    checked = 0
    for html_path in ROOT.rglob("*.html"):
        if ".git" in html_path.parts or "node_modules" in html_path.parts:
            continue
        checked += 1
        txt = html_path.read_text(encoding="utf-8", errors="ignore")
        for m in kw_meta_re.finditer(txt):
            kw_val = m.group(1)
            if len(kw_val) > 500:
                raise AssertionError(f"Bloated meta keywords ({len(kw_val)} chars) in {html_path.relative_to(ROOT)}")
        visible = tag_re.sub(" ", script_re.sub(" ", txt))
        if "7744009295" in visible:
            raise AssertionError(f"Exposed visible phone number in {html_path.relative_to(ROOT)}")
        for lm in ld_re.finditer(txt):
            data = json.loads(lm.group(1).strip())
            nodes = data.get("@graph", [data]) if isinstance(data, dict) else (data if isinstance(data, list) else [])
            for node in nodes:
                if isinstance(node, dict) and node.get("@type") == "Product":
                    if "areaServed" in node or "knowsAbout" in node:
                        raise AssertionError(f"Invalid Product attribute in {html_path.relative_to(ROOT)}")
    return checked


def check_robots_and_sitemaps():
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    for required in ["Disallow: /scripts/", "Disallow: /.git/", "Disallow: /api/lead-capture", "Allow: /api/ai-answers", "Sitemap: https://www.paranjapetownship.com/sitemap.xml"]:
        if required not in robots:
            raise AssertionError(f"Missing directive in robots.txt: {required}")
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for sub in ["sitemap-core.xml", "sitemap-blogs.xml"]:
        if sub not in sitemap:
            raise AssertionError(f"Missing {sub} in sitemap.xml")


def main():
    js_count = check_js_syntax()
    check_routes()
    check_middleware_and_headers()
    check_apis()
    check_wrangler()
    check_robots_and_sitemaps()
    html_count = check_anti_spam_compliance()
    print(f"SECURITY & ANTI-SPAM AUDIT PASSED ({js_count} edge JS files, {html_count} HTML files, CSP, firewall, APIs, robots, sitemaps, Wrangler observability)")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"SECURITY AUDIT FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
