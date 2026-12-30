#!/usr/bin/env python3
"""
scripts/run_master_hardening_pipeline.py
Deterministic, idempotent master build & verification pipeline for
Paranjape Forest Trails (Bhugaon), Paranjape Blue Ridge (Hinjewadi Phase 1),
and the full Paranjape Schemes (PSCL) ecosystem.

Usage:
    python3 scripts/run_master_hardening_pipeline.py
    npm run harden
"""

import glob
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STAGES = [
    ("1. Build Blue Ridge Ecosystem (10 pages, #1 Promenade, #2 Altius)", ["python3", "scripts/build_blue_ridge_ecosystem.py"]),
    ("2. Build Blue Ridge Intent Hubs (6 pages + mesh + sitemap + IndexNow)", ["python3", "scripts/build_blue_ridge_intent_hubs.py"]),
    ("3. Harden 1 BHK Hinjewadi & Pune (21 pages, ₹65 Lacs* / ₹48.50 Lacs*)", ["python3", "scripts/harden_1bhk_pune_hinjewadi.py"]),
    ("4. Build Master Plans & Floor Plans Explorer (28 verified plans)", ["python3", "scripts/build_master_plans_hub.py"]),
    ("5. Harden PSCL Portfolio Ecosystem (12 hubs + Organization/ItemList)", ["python3", "scripts/harden_pscl_portfolio_ecosystem.py"]),
    ("6. Generate Google Merchant / Products / Shopping Feeds (34 items)", ["python3", "scripts/generate_google_merchant_feed.py"]),
    ("7. Harden Sitemap Priorities & News Sitemap", ["python3", "scripts/harden_sitemap_priorities.py"]),
    ("8. Rebuild Site Search Index (search-index.json)", ["node", "scripts/generate-search-index.js"]),
]


def run_stage(label, cmd):
    print(f"\n==> {label}")
    res = subprocess.run(cmd, cwd=BASE_DIR)
    if res.returncode != 0:
        print(f"FAILED: {label} (exit {res.returncode})")
        sys.exit(res.returncode)


def verify_all():
    print("\n==> 8. Running Final Verification Gate")

    # A. XML validation
    xml_files = sorted(glob.glob(os.path.join(BASE_DIR, "*.xml")))
    for f in xml_files:
        ET.parse(f)
    print(f"  [OK] {len(xml_files)} XML sitemaps/feeds valid")

    # B. JSON manifest validation
    json_manifests = [
        "_routes.json", "manifest.json", "ai-facts.json", "ai-manifest.json",
        "openapi.json", "feed.json", "indexnow_payload.json", ".well-known/ai-plugin.json"
    ]
    checked_json = 0
    for fn in json_manifests:
        p = os.path.join(BASE_DIR, fn)
        if os.path.exists(p):
            json.load(open(p, encoding="utf-8"))
            checked_json += 1
    print(f"  [OK] {checked_json} JSON manifests valid")

    # C. Full HTML SEO + JSON-LD + image + gtag gate
    errors = []
    html_count = 0
    for dp, _, fns in os.walk(BASE_DIR):
        if any(x in dp for x in [".git", "node_modules", "dist", ".astro", ".venv", "scratch", "components"]):
            continue
        for f in fns:
            if not f.endswith(".html") or f.startswith("google"):
                continue
            html_count += 1
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, BASE_DIR)
            h = open(p, "r", encoding="utf-8", errors="ignore").read()
            if h.count("googletagmanager.com/gtag/js") > 1:
                errors.append(f"dup_gtag: {rel}")
            if not re.search(r"<title[^>]*>.*?</title>", h, re.S | re.I):
                errors.append(f"no_title: {rel}")
            if not re.search(r"<link[^>]+rel=[\"']canonical[\"']", h, re.I):
                errors.append(f"no_canonical: {rel}")
            if not re.search(r"<h1\b", h, re.I):
                errors.append(f"no_h1: {rel}")
            for m in re.finditer(r"<script[^>]+type=[\"']application/ld\+json[\"'][^>]*>(.*?)</script>", h, re.S | re.I):
                raw = m.group(1).strip()
                if raw:
                    try:
                        json.loads(raw)
                    except Exception as e:
                        errors.append(f"bad_jsonld: {rel} ({e})")
            for im in re.findall(r"<img[^>]+src=[\"'](/(?:images|assets)/[^\"'?#]+)", h, re.I):
                if not os.path.exists(os.path.join(BASE_DIR, im.lstrip("/"))):
                    errors.append(f"missing_img: {rel} -> {im}")

    if errors:
        print(f"  [FAIL] {len(errors)} HTML/asset errors found:")
        for e in errors[:20]:
            print("   ", e)
        sys.exit(1)
    print(f"  [OK] {html_count} HTML pages passed title, canonical, h1, gtag, JSON-LD & image checks")

    # D. JS syntax check on middleware & sw.js
    esbuild = os.path.join(BASE_DIR, "node_modules", ".bin", "esbuild")
    if os.path.exists(esbuild):
        res = subprocess.run(
            [esbuild, "functions/_middleware.js", "--bundle=false", "--format=esm", "--log-level=warning"],
            cwd=BASE_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True,
        )
        if res.returncode != 0 or res.stderr.strip():
            print("  [FAIL] middleware esbuild check:", res.stderr)
            sys.exit(1)
        print("  [OK] functions/_middleware.js passed esbuild with 0 warnings")

    res_sw = subprocess.run(["node", "--check", "sw.js"], cwd=BASE_DIR)
    if res_sw.returncode != 0:
        sys.exit(res_sw.returncode)
    print("  [OK] sw.js syntax valid")

    print("\nMASTER HARDENING PIPELINE PASSED 100%.")


def main():
    for label, cmd in STAGES:
        run_stage(label, cmd)
    verify_all()


if __name__ == "__main__":
    main()
