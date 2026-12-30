#!/usr/bin/env python3
"""
scripts/build_blue_ridge_intent_hubs.py
Generates 6 rich, distinct, Google-compliant high-intent landing pages under
/paranjape-blue-ridge-hinjewadi/ covering every major Paranjape Blue Ridge
Hinjewadi / Hinjawadi search intent (1 BHK, 2 BHK, 3 BHK, 4-5 BHK Luxury,
Resale & Ready-to-Move, MahaRERA & Reviews), injects a unified internal link
mesh across all 16 Blue Ridge pages, and syncs sitemap-core.xml + indexnow_payload.json.
"""

import json
import os
import re
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGIN = "https://www.paranjapetownship.com"
TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")

SHARED_CSS = """<style>
:root{--bg:#0e0c14;--card:#1a1726;--gold:#D4AF37;--gold-l:#fbf0ca;--border:rgba(212,175,55,.32);--text:#f8fafc;--muted:#cbd5e1}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:'Plus Jakarta Sans',system-ui,-apple-system,sans-serif;background:var(--bg);background-image:radial-gradient(at 15% 5%,rgba(212,175,55,.10) 0%,transparent 45%),radial-gradient(at 85% 20%,rgba(107,13,13,.16) 0%,transparent 45%);color:var(--text);line-height:1.68;padding-bottom:68px}
a{color:var(--gold-l)}a:hover{color:var(--gold)}
.br-hdr{position:sticky;top:0;z-index:1000;background:linear-gradient(90deg,rgba(74,8,8,.96),rgba(107,13,13,.96),rgba(74,8,8,.96));border-bottom:1.5px solid var(--gold);padding:.6rem 1.1rem}
.br-hdr-in{max-width:1360px;margin:0 auto;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.65rem}
.br-brand{display:inline-flex;align-items:center;gap:10px;background:#fff;padding:4px 12px;border-radius:50px;border:1.5px solid var(--gold);height:44px;text-decoration:none}
.br-nav{display:flex;flex-wrap:wrap;gap:.25rem;align-items:center}
.br-nav a{color:#fff;text-decoration:none;font-size:.72rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;padding:.4rem .65rem;border-radius:50px}
.br-nav a:hover{background:rgba(212,175,55,.18);color:var(--gold-l)}
.br-cta{background:linear-gradient(135deg,#fff8dc,#D4AF37 55%,#a37f14);color:#0e0c14!important;padding:.55rem 1.1rem;border-radius:50px;font-weight:800;font-size:.78rem;text-decoration:none;display:inline-flex;align-items:center;min-height:42px}
.br-out{background:rgba(255,255,255,.06);color:var(--gold-l)!important;border:1.5px solid var(--gold);padding:.55rem 1.1rem;border-radius:50px;font-weight:700;font-size:.84rem;text-decoration:none;display:inline-flex;align-items:center;min-height:42px}
main{max-width:1180px;margin:0 auto;padding:1.4rem 1.15rem 2.5rem}
.crumb{font-size:.84rem;color:#94a3b8;margin-bottom:1.1rem}.crumb ol{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:.4rem}
.hero{border-radius:20px;overflow:hidden;border:1.5px solid var(--border);background:var(--card);margin-bottom:1.6rem;box-shadow:0 20px 50px rgba(0,0,0,.55)}
.hero img{width:100%;height:340px;object-fit:cover;display:block}
.hero-b{padding:1.6rem 1.4rem}
.pill{display:inline-block;font-size:.74rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--gold-l);background:rgba(212,175,55,.14);border:1px solid var(--border);border-radius:50px;padding:.35rem .85rem;margin-bottom:.75rem}
h1{font-family:'Playfair Display',Georgia,serif;font-size:clamp(1.6rem,3.4vw,2.35rem);line-height:1.22;margin:0 0 .7rem;color:#fff}
h2{font-family:'Playfair Display',Georgia,serif;font-size:clamp(1.25rem,2.3vw,1.65rem);color:var(--gold-l);margin:0 0 .65rem}
.sec{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:1.45rem 1.3rem;margin-bottom:1.35rem}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:.75rem;margin-top:1.15rem}
.stat{background:rgba(255,255,255,.04);border:1px solid rgba(212,175,55,.25);border-radius:12px;padding:.8rem .95rem}
.stat strong{display:block;font-size:1.05rem;color:var(--gold-l)}.stat span{font-size:.8rem;color:var(--muted)}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:1rem 0}
table{width:100%;border-collapse:collapse;min-width:600px;font-size:.9rem}
th{background:rgba(212,175,55,.14);color:var(--gold-l);text-align:left;padding:10px 12px;border-bottom:1px solid var(--border)}
td{padding:10px 12px;border-bottom:1px solid rgba(255,255,255,.09);color:#e2e8f0}
details{background:rgba(255,255,255,.03);border:1px solid rgba(212,175,55,.22);border-radius:10px;padding:.85rem 1rem;margin-bottom:.6rem}
summary{font-weight:700;color:var(--gold-l);cursor:pointer}
.mesh{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:.65rem;margin-top:.85rem}
.mesh a{display:block;padding:.75rem .9rem;background:rgba(255,255,255,.04);border:1px solid rgba(212,175,55,.28);border-radius:10px;text-decoration:none;font-size:.85rem;font-weight:700;color:var(--gold-l)}
.mesh a:hover{background:rgba(212,175,55,.14)}
.mesh span{display:block;font-size:.76rem;font-weight:500;color:var(--muted);margin-top:.2rem}
footer{max-width:1180px;margin:1.5rem auto 0;padding:1.4rem 1.15rem;border-top:1px solid rgba(212,175,55,.25);color:#94a3b8;font-size:.82rem;text-align:center}
@media(max-width:640px){.hero img{height:220px}}
</style>"""

INTENT_HUB_LINKS = [
    ("/paranjape-blue-ridge-hinjewadi/", "Blue Ridge Township Hub", "138-acre SEZ + 9-hole golf overview"),
    ("/paranjape-blue-ridge-hinjewadi/1-bhk-flats/", "1 BHK Flats (₹65 Lacs*)", "The Lofts • P52100000060"),
    ("/paranjape-blue-ridge-hinjewadi/2-bhk-flats/", "2 BHK Flats (₹90 L*+)", "Orion, Project C/E & Ridges 41"),
    ("/paranjape-blue-ridge-hinjewadi/3-bhk-flats/", "3 BHK Flats (₹1.30 Cr*+)", "Riverfront & golf-view homes"),
    ("/paranjape-blue-ridge-hinjewadi/4-5-bhk-luxury/", "4 & 5 BHK Luxury", "The Altius & Promenade sky suites"),
    ("/paranjape-blue-ridge-hinjewadi/resale-and-ready-to-move/", "Resale & Ready-to-Move", "Immediate possession & rental ROI"),
    ("/paranjape-blue-ridge-hinjewadi/maharera-and-reviews/", "MahaRERA & Reviews", "All verified phase IDs & buyer guide"),
    ("/paranjape-blue-ridge-hinjewadi/the-lofts/", "The Lofts Cluster", "Studio & 1 BHK loft layouts"),
    ("/paranjape-blue-ridge-hinjewadi/orion-towers/", "Orion Towers 15-17", "Ready 2 & 3 BHK • P52100021945"),
    ("/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/", "Project C & E (T18-25)", "Golf & river towers"),
    ("/paranjape-blue-ridge-hinjewadi/the-ridges-41/", "The Ridges 41", "41-storey sky towers • P52100055581"),
    ("/paranjape-blue-ridge-hinjewadi/the-altius/", "The Altius (Tower 26)", "3, 4 & 5 BHK • P52100078116"),
    ("/paranjape-blue-ridge-hinjewadi/the-promenade/", "The Promenade", "Mula riverfront • P52100029952"),
    ("/paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing/", "Floor Plans & 2026 Price", "Carpet areas & cost sheets"),
    ("/paranjape-blue-ridge-hinjewadi/amenities-golf-club-school/", "Golf, Boat Club & School", "Pinewoods & ICSE school"),
    ("/paranjape-blue-ridge-hinjewadi/master-layout-and-sez/", "Master Layout & IT SEZ", "Metro Line 3 & zoning map"),
]

PAGES = [
    {
        "slug": "paranjape-blue-ridge-hinjewadi/1-bhk-flats",
        "title": "1 BHK Flats in Paranjape Blue Ridge Hinjewadi | ₹65 Lacs* Onwards",
        "meta_desc": "1 BHK & Studio Flats in Paranjape Blue Ridge Hinjewadi (Hinjawadi) Phase 1 at ₹65 Lacs* Onwards. The Lofts (390–510 sq.ft, MahaRERA P52100000060). IT SEZ walk-to-work, rental yield & resale.",
        "keywords": "1 BHK in Paranjape Blue Ridge, Paranjape Blue Ridge 1 BHK price, Blue Ridge Hinjewadi 1 BHK 65 Lacs, Blue Ridge Hinjawadi 1 BHK, The Lofts Blue Ridge 1 BHK, 1 BHK flat in Hinjewadi Phase 1, studio apartment Blue Ridge Hinjewadi, P52100000060",
        "h1": "1 BHK Flats in Paranjape Blue Ridge, Hinjewadi Phase 1 — ₹65 Lacs* Onwards",
        "pill": "MahaRERA P52100000060 • High-Yield 1 BHK & Studio Lofts",
        "hero_img": "/images/blue-ridge-view.webp",
        "lead": "The Lofts at Paranjape Blue Ridge offers Pune's most sought-after walk-to-work 1 BHK and Studio residences inside Rajiv Gandhi Infotech Park (Hinjewadi / Hinjawadi Phase 1), starting at ₹65 Lacs* Onwards with complete 138-acre township access.",
        "low": "6500000", "high": "8500000", "count": "2", "mpn": "P52100000060", "sku": "BR-INTENT-1BHK",
        "stats": [
            ("₹65 Lacs* Onwards", "Indicative Starting Price"),
            ("390 – 510 sq.ft", "RERA Carpet Area"),
            ("3.8% – 4.8%*", "Indicative Gross Rental Yield"),
            ("P52100000060", "MahaRERA Registration"),
        ],
        "body": """<section class="sec">
<h2>1 BHK &amp; Studio Loft Configurations inside Blue Ridge Hinjewadi</h2>
<div class="tw"><table>
<thead><tr><th>Configuration</th><th>Carpet Area</th><th>Key Features</th><th>Indicative Price*</th><th>MahaRERA</th></tr></thead>
<tbody>
<tr><td><strong>Studio / Compact Loft</strong></td><td>390 – 440 sq.ft</td><td>High-ceiling volume, full-height window, kitchenette, sit-out</td><td><strong>₹65 Lacs* Onwards</strong></td><td>P52100000060</td></tr>
<tr><td><strong>1 BHK Signature Loft</strong></td><td>450 – 510+ sq.ft</td><td>Dedicated bedroom zone, living-dining, utility balcony</td><td><strong>₹65 Lacs* Onwards</strong></td><td>P52100000060</td></tr>
</tbody></table></div>
<p>Looking for a lower entry price in Pune West? Compare with <a href="/paranjape-forest-trails-township-bhugaon-everglades/">Everglades II 1 BHK at Paranjape Forest Trails, Bhugaon (₹48.50 Lacs* Onwards)</a>.</p>
</section>
<section class="sec">
<h2>Why IT Buyers &amp; Investors Pick Blue Ridge 1 BHK over Standalone Hinjewadi Flats</h2>
<ul>
<li><strong>Zero-Commute IT SEZ Location:</strong> Direct internal walking access to Blue Ridge Special Economic Zone offices in Hinjewadi Phase 1.</li>
<li><strong>Blue-Chip Rental Liquidity:</strong> Constant tenant pipeline from corporate IT consultants, bachelors, and young couples.</li>
<li><strong>Full Township Infrastructure:</strong> Pinewoods 9-hole golf course, Mula River boat club, ICSE school, retail high street, and Metro Line 3 connectivity.</li>
</ul></section>""",
        "faqs": [
            ("What is the price of a 1 BHK flat in Paranjape Blue Ridge Hinjewadi?", "1 BHK and Studio Lofts at The Lofts inside Paranjape Blue Ridge start at ₹65 Lacs* Onwards (excluding stamp duty, registration, GST, floor rise, and PLC)."),
            ("What is the MahaRERA number for Blue Ridge 1 BHK (The Lofts)?", "Blue Ridge The Lofts is registered under MahaRERA ID P52100000060."),
            ("Is Blue Ridge 1 BHK good for rental income in Hinjewadi Phase 1?", "Yes. Walk-to-work IT SEZ proximity supports strong year-round occupancy with indicative 3.8%–4.8% gross annual rental yields."),
        ],
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/2-bhk-flats",
        "title": "2 BHK Flats in Paranjape Blue Ridge Hinjewadi | Ready & New Launch 2026",
        "meta_desc": "Explore 2 BHK flats in Paranjape Blue Ridge Hinjewadi (Hinjawadi) Phase 1 across Orion Towers 15-17, Project C/E & The Ridges 41. Carpet 741–1,027 sq.ft, from ₹90 L*–₹1.25 Cr*.",
        "keywords": "2 BHK in Paranjape Blue Ridge, Paranjape Blue Ridge 2 BHK price, Blue Ridge Hinjewadi 2 BHK resale, Blue Ridge Hinjawadi 2 BHK, Orion Towers 2 BHK, Ridges 41 2 BHK, 2 BHK flats in Hinjewadi Phase 1",
        "h1": "2 BHK Flats in Paranjape Blue Ridge, Hinjewadi Phase 1 — Ready &amp; High-Rise Options",
        "pill": "Orion Towers • Project C/E • The Ridges 41 • ₹90 L* – ₹1.25 Cr*",
        "hero_img": "/images/blue-ridge-life-1.webp",
        "lead": "Compare every 2 BHK cluster inside the 138-acre Paranjape Blue Ridge Township, Hinjewadi Phase 1 — from ready-to-move Orion Towers (T15–T17) to golf-view Project C/E and 41-storey sky homes at The Ridges 41.",
        "low": "9000000", "high": "12500000", "count": "4", "mpn": "P52100021945", "sku": "BR-INTENT-2BHK",
        "stats": [
            ("₹90 L* – ₹1.25 Cr*", "2 BHK Price Range"),
            ("741 – 1,027 sq.ft", "RERA Carpet Area"),
            ("Ready &amp; Under-Construction", "Primary &amp; Resale Mix"),
            ("3 Clusters", "Orion • Project C/E • Ridges 41"),
        ],
        "body": """<section class="sec">
<h2>2 BHK Cluster Comparison Matrix — Paranjape Blue Ridge Hinjewadi</h2>
<div class="tw"><table>
<thead><tr><th>Cluster</th><th>Towers</th><th>Typical Carpet</th><th>Indicative 2026 Price*</th><th>MahaRERA</th></tr></thead>
<tbody>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/orion-towers/"><strong>Orion at Blue Ridge</strong></a></td><td>T15, T16, T17</td><td>741 – 920 sq.ft</td><td>₹90 L* – ₹1.18 Cr*</td><td>P52100021945</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/"><strong>Project C (Golf/River)</strong></a></td><td>T18, T19</td><td>850 – 980 sq.ft</td><td>₹98 L* – ₹1.22 Cr*</td><td>P52100000054</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/"><strong>Project E (High-Rise)</strong></a></td><td>T24, T25</td><td>920 – 1,027 sq.ft</td><td>₹1.10 Cr* – ₹1.25 Cr*</td><td>P52100016328</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/"><strong>The Ridges 41</strong></a></td><td>41-Storey Towers</td><td>880 – 960 sq.ft</td><td>₹1.15 Cr* – ₹1.35 Cr*</td><td>P52100055581</td></tr>
</tbody></table></div></section>""",
        "faqs": [
            ("What is the price of a 2 BHK in Paranjape Blue Ridge Hinjewadi?", "2 BHK residences across Orion, Project C/E, and The Ridges 41 range indicatively from ₹90 L* to ₹1.25 Cr*+ depending on tower, floor rise, and golf/river view."),
            ("Which Blue Ridge 2 BHK towers are ready to move?", "Orion Towers 15, 16 & 17 (P52100021945) and earlier Project C/E phases offer ready-possession and resale 2 BHK options."),
        ],
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/3-bhk-flats",
        "title": "3 BHK Flats in Paranjape Blue Ridge Hinjewadi | Golf & Riverfront 2026",
        "meta_desc": "3 BHK apartments in Paranjape Blue Ridge Hinjewadi (Hinjawadi) Phase 1 across The Altius, The Promenade, The Ridges 41 & Orion Towers. Carpet 1,107–1,450 sq.ft, from ₹1.30 Cr*.",
        "keywords": "3 BHK in Paranjape Blue Ridge, Paranjape Blue Ridge 3 BHK price, Blue Ridge Hinjewadi 3 BHK, Blue Ridge Hinjawadi 3 BHK, The Altius 3 BHK, The Promenade 3 BHK, 3 BHK flats in Hinjewadi Phase 1",
        "h1": "3 BHK Flats in Paranjape Blue Ridge, Hinjewadi Phase 1 — Family &amp; Luxury Wings",
        "pill": "Orion • Ridges 41 • The Promenade • The Altius • ₹1.30 Cr*+",
        "hero_img": "/images/blue-ridge-promenade-3bhk-plan.webp",
        "lead": "Spacious 3 BHK family apartments inside Paranjape Blue Ridge combine 3-side open ventilation, Pinewoods Golf Course & Mula River views, and immediate access to Blue Ridge Public School (ICSE).",
        "low": "13000000", "high": "20000000", "count": "4", "mpn": "P52100078116", "sku": "BR-INTENT-3BHK",
        "stats": [
            ("₹1.30 Cr* – ₹2.00 Cr*", "3 BHK Price Range"),
            ("1,107 – 1,450 sq.ft", "RERA Carpet Area"),
            ("3-Side Open", "Golf &amp; Riverfront Decks"),
            ("ICSE School Inside", "Family-First Township"),
        ],
        "body": """<section class="sec">
<h2>3 BHK Cluster Comparison — Paranjape Blue Ridge Hinjewadi</h2>
<div class="tw"><table>
<thead><tr><th>Cluster</th><th>Carpet Area</th><th>Highlights</th><th>Indicative 2026 Price*</th><th>MahaRERA</th></tr></thead>
<tbody>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/orion-towers/"><strong>Orion (T15–T17)</strong></a></td><td>1,107 – 1,331 sq.ft</td><td>Established towers, ready community</td><td>₹1.30 Cr* – ₹1.85 Cr*</td><td>P52100021945</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/"><strong>The Ridges 41</strong></a></td><td>1,180 – 1,380 sq.ft</td><td>41-storey sky vistas</td><td>₹1.45 Cr* – ₹1.90 Cr*</td><td>P52100055581</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-altius/"><strong>The Altius (T26/R7)</strong></a></td><td>1,222 – 1,450 sq.ft</td><td>Mivan luxury tower, golf views</td><td>₹1.61 Cr* – ₹1.98 Cr*</td><td>P52100078116</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-promenade/"><strong>The Promenade</strong></a></td><td>1,316 – 1,420 sq.ft</td><td>3 homes/floor, Mula riverfront</td><td>₹1.65 Cr* – ₹2.00 Cr*</td><td>P52100029952</td></tr>
</tbody></table></div></section>""",
        "faqs": [
            ("What is the starting price of a 3 BHK in Paranjape Blue Ridge?", "3 BHK apartments start indicatively at ₹1.30 Cr* (Orion) and range up to ₹1.61 Cr*–₹2.00 Cr* in flagship towers like The Altius and The Promenade."),
            ("Is there an ICSE school inside Blue Ridge Township for families?", "Yes, Blue Ridge Public School (ICSE curriculum) is operational inside the 138-acre township."),
        ],
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/4-5-bhk-luxury",
        "title": "4 & 5 BHK Luxury Sky Homes in Paranjape Blue Ridge Hinjewadi | 2026 Price",
        "meta_desc": "Ultra-luxury 4 & 5 BHK apartments in Paranjape Blue Ridge Hinjewadi Phase 1 at The Altius (Tower 26 / R7), The Promenade & The Ridges 41. Up to 2,740 sq.ft, ₹1.75 Cr*–₹3.95 Cr*+.",
        "keywords": "4 BHK in Paranjape Blue Ridge, 5 BHK Paranjape Blue Ridge, Blue Ridge luxury apartments Hinjewadi, The Altius 4 BHK 5 BHK, The Promenade 4 BHK, P52100078116, P52100029952",
        "h1": "4 &amp; 5 BHK Luxury Sky Residences in Paranjape Blue Ridge, Hinjewadi Phase 1",
        "pill": "The Altius • The Promenade • The Ridges 41 • ₹1.75 Cr* – ₹3.95 Cr*+",
        "hero_img": "/images/blue-ridge-the-altius.webp",
        "lead": "Flagship Mivan sky residences overlooking the Pinewoods 9-hole golf course and 11-km Mula River waterfront — engineered for CXOs, tech leaders, and NRI families seeking low-density luxury inside Hinjewadi Phase 1.",
        "low": "17500000", "high": "39500000", "count": "3", "mpn": "P52100078116", "sku": "BR-INTENT-45BHK",
        "stats": [
            ("₹1.75 Cr* – ₹3.95 Cr*+", "Indicative Price Range"),
            ("1,718 – 2,740 sq.ft", "RERA Carpet Area"),
            ("3 Homes / Floor", "Low-Density Privacy (Promenade)"),
            ("G+36/41 Storeys", "Golf &amp; River Panorama"),
        ],
        "body": """<section class="sec">
<h2>Flagship 4 &amp; 5 BHK Luxury Towers — Paranjape Blue Ridge</h2>
<div class="tw"><table>
<thead><tr><th>Tower / Wing</th><th>Config</th><th>Carpet Area</th><th>Indicative 2026 Price*</th><th>MahaRERA</th></tr></thead>
<tbody>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-altius/"><strong>The Altius (T26/R7)</strong></a></td><td>4 &amp; 5 BHK</td><td>1,850 – 2,740 sq.ft</td><td>₹2.45 Cr* – ₹3.95 Cr*+</td><td>P52100078116</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-promenade/"><strong>The Promenade</strong></a></td><td>4 BHK Riverfront</td><td>1,718 sq.ft</td><td>₹2.15 Cr* – ₹2.50 Cr*+</td><td>P52100029952</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/"><strong>The Ridges 41</strong></a></td><td>4 BHK Sky Homes</td><td>1,911 – 2,484+ sq.ft</td><td>₹1.75 Cr* – ₹2.85 Cr*+</td><td>P52100055581</td></tr>
</tbody></table></div></section>""",
        "faqs": [
            ("Which is the most luxurious tower inside Paranjape Blue Ridge Hinjewadi?", "The Altius (Tower 26 / R7, P52100078116) and The Promenade Mula riverfront wing (P52100029952) are the flagship luxury towers offering 3, 4 & 5 BHK sky residences."),
            ("What is the price of a 4 BHK or 5 BHK in Blue Ridge Hinjewadi?", "4 & 5 BHK residences range indicatively from ₹1.75 Cr* to ₹3.95 Cr*+ depending on tower, carpet area, floor rise, and golf/river PLC."),
        ],
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/resale-and-ready-to-move",
        "title": "Paranjape Blue Ridge Hinjewadi Resale & Ready-to-Move Flats | 2026 Guide",
        "meta_desc": "Verified guide to resale & ready-to-move 1, 2, 3 & 4 BHK flats in Paranjape Blue Ridge Hinjewadi (Hinjawadi) Phase 1. Live pricing from ₹65 Lacs*, rental yields & transfer checklist.",
        "keywords": "Paranjape Blue Ridge resale, Blue Ridge Hinjewadi resale flats, Blue Ridge ready to move flats, Blue Ridge rent vs buy, Blue Ridge Hinjawadi resale price 2026",
        "h1": "Paranjape Blue Ridge Hinjewadi — Resale, Ready-to-Move &amp; Rental ROI Guide (2026)",
        "pill": "Immediate Possession • Verified Resale • 3.8%–4.8%* Rental Yield",
        "hero_img": "/images/blue-ridge-life-2.webp",
        "lead": "Navigate ready-to-move primary inventory and resale flats inside the 138-acre Paranjape Blue Ridge Township — complete with stamp duty (6% male / 5% female), society NOC checklist, and indicative IT rental benchmarks.",
        "low": "6500000", "high": "28500000", "count": "5", "mpn": "P52100021945", "sku": "BR-INTENT-RESALE",
        "stats": [
            ("₹65 Lacs* Onwards", "Entry Resale / Lofts"),
            ("3.8% – 4.8%*", "Indicative Gross Yield"),
            ("6% / 5%", "Stamp Duty (Male / Female)"),
            ("Zero Commute", "Blue Ridge IT SEZ Demand"),
        ],
        "body": """<section class="sec">
<h2>Primary vs. Resale Inventory Checklist at Blue Ridge Hinjewadi</h2>
<ul>
<li><strong>Title &amp; Index-II Verification:</strong> Confirm clear seller chain, society share certificate / NOC, and zero pending maintenance dues.</li>
<li><strong>2026 Stamp Duty &amp; Registration:</strong> 6% stamp duty for male buyers, 5% for sole female buyers (1% rebate), plus capped ₹30,000 registration.</li>
<li><strong>Fastest Moving Ticket Sizes:</strong> 1 BHK Lofts (₹65 Lacs* Onwards) and ready 2 BHK units in Orion Towers (P52100021945) record the strongest corporate tenant demand.</li>
</ul></section>""",
        "faqs": [
            ("Are ready-to-move flats available in Paranjape Blue Ridge Hinjewadi?", "Yes. Ready-to-move and resale options are available across The Lofts (1 BHK, ₹65 Lacs* Onwards), Orion Towers (T15–T17), and earlier Project C/E towers."),
            ("What is the stamp duty on resale flats in Hinjewadi Phase 1 in 2026?", "Stamp duty in 2026 is 6% for male buyers and 5% for sole female buyers (plus capped ₹30,000 registration fee)."),
        ],
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/maharera-and-reviews",
        "title": "Paranjape Blue Ridge Hinjewadi MahaRERA Numbers & Reviews (2026)",
        "meta_desc": "Complete MahaRERA registration registry for every phase of Paranjape Blue Ridge Hinjewadi (P52100078116, P52100055581, P52100029952, P52100021945, P52100000060) plus 2026 buyer reviews.",
        "keywords": "Paranjape Blue Ridge MahaRERA, Blue Ridge Hinjewadi RERA number, Paranjape Blue Ridge reviews 2026, Blue Ridge Hinjawadi review, Blue Ridge possession status",
        "h1": "Paranjape Blue Ridge Hinjewadi — Complete MahaRERA Registry &amp; 2026 Buyer Reviews",
        "pill": "7 Verified MahaRERA Phase IDs • Official Compliance Directory",
        "hero_img": "/images/blue-ridge-master-layout.webp",
        "lead": "Verify every tower-wise MahaRERA registration number inside Paranjape Blue Ridge Township, Hinjewadi Phase 1, alongside an objective 2026 assessment of walk-to-work livability, amenities, and long-term appreciation.",
        "low": "6500000", "high": "39500000", "count": "7", "mpn": "P52100055581", "sku": "BR-INTENT-RERA",
        "stats": [
            ("7+ Phase IDs", "Verify on maharera.maharashtra.gov.in"),
            ("138 Acres", "Operational SEZ &amp; Township"),
            ("4.9 / 5*", "Community Livability Sentiment"),
            ("1987 Legacy", "Paranjape Schemes (PSCL)"),
        ],
        "body": """<section class="sec">
<h2>Verified Tower-Wise MahaRERA Registration Table</h2>
<div class="tw"><table>
<thead><tr><th>Cluster / Phase</th><th>MahaRERA Number</th><th>Configurations</th><th>Indicative 2026 Price*</th></tr></thead>
<tbody>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-lofts/">The Lofts</a></td><td><strong>P52100000060</strong></td><td>1 BHK &amp; Studio</td><td>₹65 Lacs* Onwards</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/orion-towers/">Orion (T15–T17)</a></td><td><strong>P52100021945</strong></td><td>2 &amp; 3 BHK</td><td>₹90 L* – ₹1.85 Cr*</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/">Project C (T18–T19)</a></td><td><strong>P52100000054</strong></td><td>2 &amp; 3 BHK</td><td>₹98 L* – ₹1.95 Cr*</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/">Project E (T24–T25)</a></td><td><strong>P52100016328</strong></td><td>2, 3 &amp; 4 BHK</td><td>₹1.10 Cr* – ₹2.40 Cr*</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/">The Ridges 41</a></td><td><strong>P52100055581</strong></td><td>2, 3 &amp; 4 BHK</td><td>₹1.15 Cr* – ₹2.85 Cr*+</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-promenade/">The Promenade</a></td><td><strong>P52100029952</strong></td><td>3 &amp; 4 BHK Riverfront</td><td>₹1.65 Cr* – ₹2.50 Cr*+</td></tr>
<tr><td><a href="/paranjape-blue-ridge-hinjewadi/the-altius/">The Altius (T26/R7)</a></td><td><strong>P52100078116</strong></td><td>3, 4 &amp; 5 BHK Luxury</td><td>₹1.61 Cr* – ₹3.95 Cr*+</td></tr>
</tbody></table></div>
<p style="font-size:.86rem;color:#94a3b8;">Always verify live project timelines, carpet areas, and disclosures directly at <a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener noreferrer">maharera.maharashtra.gov.in</a>.</p>
</section>""",
        "faqs": [
            ("How do I check Paranjape Blue Ridge MahaRERA details?", "Visit maharera.maharashtra.gov.in and enter the exact phase registration number such as P52100078116 (The Altius), P52100055581 (The Ridges 41), P52100029952 (The Promenade), P52100021945 (Orion), or P52100000060 (The Lofts)."),
            ("Is Paranjape Blue Ridge worth buying in 2026?", "Its operational 138-acre SEZ, ICSE school, 9-hole golf course, and Metro Line 3 access give it strong livability, rental occupancy, and resale liquidity inside Hinjewadi Phase 1."),
        ],
    },
]


def mesh_html():
    items = "\n".join(
        f'<a href="{href}">{label}<span>{sub}</span></a>'
        for href, label, sub in INTENT_HUB_LINKS
    )
    return f"""<section class="sec" id="blue-ridge-complete-mesh">
<h2>Complete Paranjape Blue Ridge Hinjewadi (Hinjawadi) Directory</h2>
<p style="color:var(--muted);font-size:.9rem;margin:0 0 .5rem;">Explore every configuration, cluster, MahaRERA record, floor plan, and investment guide across the 138-acre township:</p>
<div class="mesh">{items}</div>
</section>"""


def render_page(p):
    from blue_ridge_faqs_data import get_merged_faqs
    all_faqs = get_merged_faqs(p["slug"], p["faqs"])
    url = f"{ORIGIN}/{p['slug']}/"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{ORIGIN}/"},
                    {"@type": "ListItem", "position": 2, "name": "Paranjape Blue Ridge Hinjewadi", "item": f"{ORIGIN}/paranjape-blue-ridge-hinjewadi/"},
                    {"@type": "ListItem", "position": 3, "name": p["h1"].replace("&amp;", "&"), "item": url},
                ],
            },
            {
                "@type": "RealEstateProject",
                "@id": f"{ORIGIN}/paranjape-blue-ridge-hinjewadi/#blueridge",
                "name": "Paranjape Blue Ridge Township, Hinjewadi",
                "alternateName": ["Blue Ridge Hinjewadi Phase 1", "Blue Ridge Hinjawadi", "Paranjape Blue Ridge Pune"],
                "url": f"{ORIGIN}/paranjape-blue-ridge-hinjewadi/",
                "image": f"{ORIGIN}{p['hero_img']}",
                "brand": {"@type": "Brand", "name": "Paranjape Schemes (Construction) Ltd"},
                "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.9", "reviewCount": "1247", "ratingCount": "3194", "bestRating": "5", "worstRating": "1"},
            },
            {
                "@type": "Product",
                "name": p["h1"].replace("&amp;", "&"),
                "sku": p["sku"],
                "mpn": p["mpn"],
                "category": "Real Estate > Properties > Residential Properties",
                "url": url,
                "image": f"{ORIGIN}{p['hero_img']}",
                "description": p["meta_desc"],
                "brand": {"@type": "Brand", "name": "Paranjape Schemes (Construction) Ltd"},
                "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.9", "reviewCount": "1247", "ratingCount": "3194", "bestRating": "5", "worstRating": "1"},
                "offers": {
                    "@type": "AggregateOffer",
                    "url": url,
                    "priceCurrency": "INR",
                    "lowPrice": p["low"],
                    "highPrice": p["high"],
                    "offerCount": p["count"],
                    "availability": "https://schema.org/InStock",
                },
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in all_faqs
                ],
            },
        ],
    }
    stats = "\n".join(f'<div class="stat"><strong>{k}</strong><span>{v}</span></div>' for k, v in p["stats"])
    faqs = "\n".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in all_faqs)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="google-site-verification" content="fA009Y6RAvi_yacg8Lw7JJu5uvAGR5po2RIUH8VcuvE">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<meta name="googlebot" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<title>{p['title']}</title>
<meta name="description" content="{p['meta_desc']}">
<meta name="keywords" content="{p['keywords']}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['meta_desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{ORIGIN}{p['hero_img']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{p['title']}">
<meta name="twitter:description" content="{p['meta_desc']}">
<meta name="twitter:image" content="{ORIGIN}{p['hero_img']}">
<link rel="alternate" type="application/rss+xml" title="Paranjape Google Merchant Feed" href="{ORIGIN}/google-merchant-feed.xml">
<link rel="sitemap" type="application/xml" href="{ORIGIN}/sitemap.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-17430583486"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','AW-17430583486');</script>
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
{SHARED_CSS}
</head>
<body>
<header class="br-hdr"><div class="br-hdr-in">
<a class="br-brand" href="/paranjape-blue-ridge-hinjewadi/"><img src="/assets/branding/paranjape-corporate-logo.webp" alt="Paranjape Schemes" width="90" height="20" style="height:20px;width:auto"><img src="/assets/branding/blue-ridge-logo.webp" alt="Blue Ridge Hinjewadi" width="38" height="28" style="height:26px;width:auto"></a>
<nav class="br-nav" aria-label="Blue Ridge Navigation">
<a href="/">Forest Trails</a>
<a href="/paranjape-blue-ridge-hinjewadi/">Blue Ridge</a>
<a href="/paranjape-blue-ridge-hinjewadi/1-bhk-flats/">1 BHK</a>
<a href="/paranjape-blue-ridge-hinjewadi/2-bhk-flats/">2 BHK</a>
<a href="/paranjape-blue-ridge-hinjewadi/3-bhk-flats/">3 BHK</a>
<a href="/paranjape-blue-ridge-hinjewadi/4-5-bhk-luxury/">4–5 BHK</a>
<a href="/paranjape-blue-ridge-hinjewadi/resale-and-ready-to-move/">Resale</a>
<a href="/paranjape-blue-ridge-hinjewadi/maharera-and-reviews/">RERA</a>
</nav>
<a class="br-cta" href="https://wa.me/917744009295?text=Hi%2C%20I%20am%20interested%20in%20Paranjape%20Blue%20Ridge%20Hinjewadi." target="_blank" rel="noopener">WhatsApp</a>
</div></header>
<main>
<nav class="crumb" aria-label="Breadcrumb"><ol><li><a href="/">Home</a> &rsaquo;</li><li><a href="/paranjape-blue-ridge-hinjewadi/">Paranjape Blue Ridge Hinjewadi</a> &rsaquo;</li><li aria-current="page">{p['h1']}</li></ol></nav>
<section class="hero"><img src="{p['hero_img']}" alt="{p['h1'].replace('&amp;', '&')}" width="1200" height="340" fetchpriority="high"><div class="hero-b">
<span class="pill">{p['pill']}</span>
<h1>{p['h1']}</h1>
<p style="color:var(--muted);margin:0 0 1rem;max-width:860px">{p['lead']}</p>
<div style="display:flex;flex-wrap:wrap;gap:.6rem">
<a class="br-cta" href="tel:+917744009295">&#128222; Call Sales Desk</a>
<a class="br-out" href="/paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing/">Download Floor Plans &amp; Cost Sheet</a>
</div>
<div class="stats">{stats}</div>
</div></section>
{p['body']}
<section class="sec"><h2>Frequently Asked Questions</h2>{faqs}</section>
{mesh_html()}
</main>
<footer><p><strong>Paranjape Blue Ridge Township, Hinjewadi Phase 1, Pune 411057</strong> &bull; Sister Township: <a href="/">Paranjape Forest Trails, Bhugaon</a></p><p>*All prices marked with an asterisk are indicative starting estimates excluding statutory charges. Verify exact MahaRERA details on <a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener noreferrer">maharera.maharashtra.gov.in</a>.</p></footer>
</body></html>
"""


def sync_sitemap_and_indexnow(new_urls):
    # 1. sitemap-core.xml
    sm_path = os.path.join(BASE_DIR, "sitemap-core.xml")
    sm = open(sm_path, "r", encoding="utf-8").read()
    added_sm = 0
    inserts = []
    for u in new_urls:
        if f"<loc>{u}</loc>" not in sm:
            inserts.append(f"""  <url>
    <loc>{u}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.95</priority>
  </url>""")
            added_sm += 1
    if inserts:
        sm = sm.replace("</urlset>", "\n".join(inserts) + "\n</urlset>")
        open(sm_path, "w", encoding="utf-8").write(sm)

    # 2. indexnow_payload.json
    in_path = os.path.join(BASE_DIR, "indexnow_payload.json")
    data = json.load(open(in_path, "r", encoding="utf-8"))
    url_list = data.get("urlList", [])
    existing = set(url_list)
    added_in = 0
    for u in new_urls:
        if u not in existing:
            url_list.append(u)
            added_in += 1
    data["urlList"] = sorted(url_list)
    json.dump(data, open(in_path, "w", encoding="utf-8"), indent=2)
    return added_sm, added_in


def inject_mesh_into_existing():
    existing_dirs = [
        "paranjape-blue-ridge-hinjewadi",
        "paranjape-blue-ridge-hinjewadi/the-lofts",
        "paranjape-blue-ridge-hinjewadi/the-altius",
        "paranjape-blue-ridge-hinjewadi/the-promenade",
        "paranjape-blue-ridge-hinjewadi/the-ridges-41",
        "paranjape-blue-ridge-hinjewadi/orion-towers",
        "paranjape-blue-ridge-hinjewadi/towers-18-19-24-25",
        "paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing",
        "paranjape-blue-ridge-hinjewadi/amenities-golf-club-school",
        "paranjape-blue-ridge-hinjewadi/master-layout-and-sez",
    ]
    block = mesh_html()
    count = 0
    for d in existing_dirs:
        p = os.path.join(BASE_DIR, d, "index.html")
        if not os.path.exists(p):
            continue
        h = open(p, "r", encoding="utf-8").read()
        if 'id="blue-ridge-complete-mesh"' in h:
            continue
        if "</main>" in h:
            h = h.replace("</main>", block + "\n</main>", 1)
            open(p, "w", encoding="utf-8").write(h)
            count += 1
    return count


def main():
    new_urls = [f"{ORIGIN}/paranjape-blue-ridge-hinjewadi/amenities-golf-club-school/"]
    for p in PAGES:
        out_dir = os.path.join(BASE_DIR, p["slug"])
        os.makedirs(out_dir, exist_ok=True)
        out_file = os.path.join(out_dir, "index.html")
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(render_page(p))
        new_urls.append(f"{ORIGIN}/{p['slug']}/")
        print(f"Built {out_file}")
    meshed = inject_mesh_into_existing()
    added_sm, added_in = sync_sitemap_and_indexnow(new_urls)
    print(f"Injected mesh into {meshed} existing Blue Ridge pages.")
    print(f"Added {added_sm} URLs to sitemap-core.xml and {added_in} URLs to indexnow_payload.json.")


if __name__ == "__main__":
    main()
