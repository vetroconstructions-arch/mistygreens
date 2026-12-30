#!/usr/bin/env python3
"""
scripts/build_master_plans_hub.py
Builds the buyer-centric, interactive Master Plans, Individual Cluster Layouts,
Floor Plans & Location Explorer covering BOTH Paranjape Blue Ridge (138 Acres,
Hinjewadi Phase 1 — #1 The Promenade, #2 The Altius, etc.) and Paranjape Forest
Trails (190 Acres, Bhugaon, Pune West).

Generates:
  - /master-plan-layout-explorer/index.html
  - /floor-plans/index.html (also fixes the previously truncated <title>)
Every image path is asserted to exist on disk before writing.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGIN = "https://www.paranjapetownship.com"

ITEMS = [
    # ─── BLUE RIDGE: MASTER PLAN & LOCATION ──────────────────────────────────
    {
        "township": "blueridge",
        "cat": "master",
        "rank": "Township Master",
        "title": "Paranjape Blue Ridge — 138-Acre Master Layout Plan",
        "subtitle": "IT SEZ, Residential Clusters, 9-Hole Golf Course & Mula Riverfront",
        "price": "₹65 Lacs* – ₹3.95 Cr*+",
        "rera": "Multi-Phase MahaRERA",
        "img": "/images/blue-ridge-master-layout.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/master-layout-and-sez/",
        "tags": "blue ridge master plan layout hinjewadi hinjawadi phase 1 sez 138 acre",
    },
    {
        "township": "blueridge",
        "cat": "location",
        "rank": "Location Map",
        "title": "Blue Ridge Hinjewadi Phase 1 — Neighbourhood & Metro Map",
        "subtitle": "Walk-to-work IT SEZ, Metro Line 3 & Mumbai–Pune Expressway access",
        "price": "Hinjewadi Phase 1",
        "rera": "PIN 411057",
        "img": "/images/blue-ridge-promenade-map.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/master-layout-and-sez/",
        "tags": "blue ridge location map hinjewadi hinjawadi metro line 3 promenade map",
    },
    # ─── BLUE RIDGE: #1 THE PROMENADE ────────────────────────────────────────
    {
        "township": "blueridge",
        "cat": "floor",
        "rank": "#1 Promenade • 3 BHK Plan",
        "title": "The Promenade — 3 BHK Waterfront Floor Plan",
        "subtitle": "1,316–1,420 sq.ft carpet • 3 homes per floor • 3m ceiling height",
        "price": "₹1.65 Cr* – ₹2.00 Cr*+",
        "rera": "P52100029952",
        "img": "/images/blue-ridge-promenade-3bhk-plan.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/the-promenade/",
        "tags": "blue ridge promenade 3 bhk floor plan waterfront riverfront hinjewadi",
    },
    {
        "township": "blueridge",
        "cat": "floor",
        "rank": "#1 Promenade • 4 BHK Plan",
        "title": "The Promenade — 4 BHK Waterfront Floor Plan",
        "subtitle": "1,718 sq.ft carpet • Corner riverfront decks • Low-density privacy",
        "price": "₹2.15 Cr* – ₹2.50 Cr*+",
        "rera": "P52100029952",
        "img": "/images/blue-ridge-promenade-4bhk-plan.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/the-promenade/",
        "tags": "blue ridge promenade 4 bhk floor plan waterfront luxury hinjewadi",
    },
    {
        "township": "blueridge",
        "cat": "amenity",
        "rank": "#1 Promenade • Amenities",
        "title": "The Promenade — Podium & Riverfront Lifestyle Layout",
        "subtitle": "Landscaped riverfront decks, pool & residents-only leisure zones",
        "price": "Podium & Deck",
        "rera": "P52100029952",
        "img": "/images/blue-ridge-promenade-amenities.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/the-promenade/",
        "tags": "blue ridge promenade amenities layout podium club hinjewadi",
    },
    # ─── BLUE RIDGE: #2 THE ALTIUS ───────────────────────────────────────────
    {
        "township": "blueridge",
        "cat": "cluster",
        "rank": "#2 The Altius • Tower 26",
        "title": "The Altius (Tower 26 / R7) — 3, 4 & 5 BHK Sky Tower",
        "subtitle": "G+36/39 storeys • Mivan tech • 3-side open golf-facing layouts",
        "price": "₹1.61 Cr* – ₹3.95 Cr*+",
        "rera": "P52100078116",
        "img": "/images/blue-ridge-the-altius.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/the-altius/",
        "tags": "blue ridge altius tower 26 r7 3 4 5 bhk layout hinjewadi",
    },
    {
        "township": "blueridge",
        "cat": "amenity",
        "rank": "#2 Altius • Podium",
        "title": "The Altius — Clubhouse, Podium & Open Greens Plan",
        "subtitle": "10+ acres open spaces, double-height lobbies & sports zones",
        "price": "Luxury Lifestyle",
        "rera": "P52100078116",
        "img": "/images/blue-ridge-altius-gallery-1.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/the-altius/",
        "tags": "blue ridge altius podium clubhouse amenities layout hinjewadi",
    },
    # ─── BLUE RIDGE: #3 RIDGES 41, #4 THE LOFTS, GOLF ────────────────────────
    {
        "township": "blueridge",
        "cat": "cluster",
        "rank": "#3 The Ridges 41",
        "title": "The Ridges 41 — 41-Storey Sky Towers Overview",
        "subtitle": "2, 3 & 4 BHK sky homes (880–2,484+ sq.ft) • Golf & river vistas",
        "price": "₹1.15 Cr* – ₹2.85 Cr*+",
        "rera": "P52100055581",
        "img": "/images/blue-ridge-ridges-41.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/the-ridges-41/",
        "tags": "blue ridge ridges 41 2 3 4 bhk tower layout hinjewadi",
    },
    {
        "township": "blueridge",
        "cat": "cluster",
        "rank": "#4 The Lofts • 1 BHK",
        "title": "The Lofts — 1 BHK & Studio Cluster Layout",
        "subtitle": "390–510 sq.ft high-ceiling urban lofts • High IT SEZ rental yield",
        "price": "₹65 Lacs* Onwards",
        "rera": "P52100000060",
        "img": "/images/blue-ridge-view.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/the-lofts/",
        "tags": "blue ridge the lofts 1 bhk 65 lacs studio hinjewadi rental",
    },
    {
        "township": "blueridge",
        "cat": "amenity",
        "rank": "Golf & School",
        "title": "Pinewoods 9-Hole Golf Course & ICSE School Corridor",
        "subtitle": "Operational golf greens, Mula River Boat Club & ICSE campus",
        "price": "Operational",
        "rera": "Blue Ridge Township",
        "img": "/images/blue-ridge-golf-pathway.webp",
        "href": "/paranjape-blue-ridge-hinjewadi/amenities-golf-club-school/",
        "tags": "blue ridge golf course boat club icse school amenities hinjewadi",
    },
    # ─── FOREST TRAILS: MASTER PLAN & LOCATION ───────────────────────────────
    {
        "township": "foresttrails",
        "cat": "master",
        "rank": "190-Acre Master",
        "title": "Paranjape Forest Trails — 190-Acre Master Plan",
        "subtitle": "Sahyadri eco-township zoning: plots, villas, flats & 30,000+ trees",
        "price": "₹48.50 Lacs* – ₹3.89 Cr*+",
        "rera": "Multi-Phase MahaRERA",
        "img": "/images/master-plan.webp",
        "href": "/paranjape-forest-trails-brochure-master-plan-pdf-download/",
        "tags": "forest trails master plan 190 acre bhugaon pune west layout",
    },
    {
        "township": "foresttrails",
        "cat": "location",
        "rank": "Aerial & Location",
        "title": "Forest Trails Bhugaon — Aerial Site & Connectivity View",
        "subtitle": "7 mins Chandani Chowk flyover • 12 mins Kothrud • PMRDA Ring Road",
        "price": "Bhugaon, Pune West",
        "rera": "PIN 412115",
        "img": "/images/township-aerial.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-location-proximity/",
        "tags": "forest trails location map aerial bhugaon chandani chowk kothrud bavdhan",
    },
    # ─── FOREST TRAILS: INDIVIDUAL CLUSTER LAYOUTS & FLOOR PLANS ─────────────
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "NA Plots Layout",
        "title": "Misty Greens — NA Bungalow Plots Master Layout",
        "subtitle": "PMRDA-sanctioned 1,930–3,500+ sq.ft freehold NA plots (7/12 clear)",
        "price": "₹1.23 Cr* Onwards",
        "rera": "P52100053834",
        "img": "/images/misty-greens-master-layout.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-misty-greens/",
        "tags": "misty greens na plots master layout bhugaon forest trails",
    },
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "Villas Layout",
        "title": "The Rivolo — Luxury Forest Villas Master Layout",
        "subtitle": "Independent 4 & 5 BHK hillside villas with private lawns",
        "price": "₹3.89 Cr* Onwards",
        "rera": "P52100031560",
        "img": "/images/rivolo-master-layout.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-rivolo-residences/",
        "tags": "the rivolo villas master layout bhugaon forest trails",
    },
    {
        "township": "foresttrails",
        "cat": "floor",
        "rank": "Villas Floor Plan",
        "title": "The Rivolo — 4 & 5 BHK Forest Villa Floor Plan",
        "subtitle": "3,200–4,100 sq.ft • Double-height living, sundeck & 2-car portico",
        "price": "₹3.89 Cr* Onwards",
        "rera": "P52100031560",
        "img": "/images/rivolo-floor-plan.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-rivolo-residences/",
        "tags": "the rivolo floor plan 4 bhk 5 bhk villa bhugaon",
    },
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "Duet Villas Layout",
        "title": "The Cove — 4 BHK Duet Villas Master Layout",
        "subtitle": "85 gated twin bungalows framed by Sahyadri woodland",
        "price": "₹2.85 Cr* Onwards",
        "rera": "P52100048536",
        "img": "/images/cove-master-layout.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-the-cove/",
        "tags": "the cove duet villas twin bungalow master layout bhugaon",
    },
    {
        "township": "foresttrails",
        "cat": "floor",
        "rank": "Duet Floor Plan",
        "title": "The Cove — 4 BHK Duet Villa Floor Plan",
        "subtitle": "Generous duplex layout with private garden & terrace lounge",
        "price": "₹2.85 Cr* Onwards",
        "rera": "P52100048536",
        "img": "/images/cove-floor-plan.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-the-cove/",
        "tags": "the cove floor plan 4 bhk duet villa bhugaon",
    },
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "Apartments Layout",
        "title": "The Canopy — 2 & 3 BHK Cluster Master Layout",
        "subtitle": "Forest-facing high-rise towers with podium gardens",
        "price": "₹89 L* Onwards",
        "rera": "P52100079518",
        "img": "/images/canopy-master-layout.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-the-canopy/",
        "tags": "the canopy 2 bhk 3 bhk master layout bhugaon forest trails",
    },
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "Highgardens Layout",
        "title": "The Highgardens — Apartments Master Layout",
        "subtitle": "2 & 3 BHK nature apartments overlooking terraced greens",
        "price": "Forest Trails Bhugaon",
        "rera": "MahaRERA Approved",
        "img": "/images/highgardens-master-layout.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-highgardens/",
        "tags": "highgardens master layout apartments bhugaon forest trails",
    },
    {
        "township": "foresttrails",
        "cat": "floor",
        "rank": "Highgardens Plan",
        "title": "The Highgardens — Apartment Floor Plan",
        "subtitle": "Cross-ventilated 2 & 3 BHK efficient floor plate",
        "price": "Forest Trails Bhugaon",
        "rera": "MahaRERA Approved",
        "img": "/images/highgardens-floor-plan.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-highgardens/",
        "tags": "highgardens floor plan 2 bhk 3 bhk bhugaon",
    },
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "1 & 2 BHK Layout",
        "title": "Everglades II — 1 & 2 BHK Master Layout",
        "subtitle": "Entry-ticket eco-township flats near Bavdhan & Chandani Chowk",
        "price": "₹48.50 Lacs* Onwards",
        "rera": "P52100033852",
        "img": "/images/everglades-master-layout.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-everglades/",
        "tags": "everglades 1 bhk 2 bhk 48.50 master layout bhugaon bavdhan",
    },
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "Senior Living",
        "title": "Athashri — Senior Living Master Layout",
        "subtitle": "24/7 medical concierge, senior-friendly design & community hall",
        "price": "₹83 L* Onwards",
        "rera": "P52100077686",
        "img": "/images/athashri-master.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-athashri-senior-living-bhugaon/",
        "tags": "athashri senior living retirement homes master layout bhugaon",
    },
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "Orchard Layout",
        "title": "Orchard Residences — Master Layout",
        "subtitle": "Boutique fruit-orchard themed low-rise residential enclave",
        "price": "Forest Trails Bhugaon",
        "rera": "MahaRERA Approved",
        "img": "/images/orchard-master.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-orchard-residences/",
        "tags": "orchard residences master layout bhugaon forest trails",
    },
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "Verandah Layout",
        "title": "The Verandah — Cluster Master Layout",
        "subtitle": "Spacious deck residences surrounded by landscaped trails",
        "price": "Forest Trails Bhugaon",
        "rera": "MahaRERA Approved",
        "img": "/images/verandah-master.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-verandah/",
        "tags": "verandah master layout apartments bhugaon forest trails",
    },
    {
        "township": "foresttrails",
        "cat": "cluster",
        "rank": "Swaniketan Layout",
        "title": "Swaniketan — Senior & Tranquil Cluster Layout",
        "subtitle": "Assisted living homes in a serene forest pocket",
        "price": "Forest Trails Bhugaon",
        "rera": "MahaRERA Approved",
        "img": "/images/swaniketan-master.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-swaniketan/",
        "tags": "swaniketan master layout senior living bhugaon",
    },
    # ─── FOREST TRAILS: AMENITY MASTER PLANS ─────────────────────────────────
    {
        "township": "foresttrails",
        "cat": "amenity",
        "rank": "Clubhouse Master",
        "title": "The Cliff Club — 40,000+ sq.ft Clubhouse Master Plan",
        "subtitle": "Olympic pool, spa, squash, fine dining & hilltop decks",
        "price": "Operational",
        "rera": "Township Amenity",
        "img": "/images/cliff-club-master.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-amenities/the-cliff-club/",
        "tags": "cliff club master plan clubhouse amenities bhugaon",
    },
    {
        "township": "foresttrails",
        "cat": "amenity",
        "rank": "Equestrian Master",
        "title": "Equestrian Academy — Riding Arena & Stables Layout",
        "subtitle": "International-grade horse stables, training paddock & trail rides",
        "price": "Operational",
        "rera": "Township Amenity",
        "img": "/images/equestrian-master.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-amenities/equestrian-academy-pune/",
        "tags": "equestrian horse riding master layout bhugaon",
    },
    {
        "township": "foresttrails",
        "cat": "amenity",
        "rank": "School Campus",
        "title": "Sri Sri Ravishankar Vidya Mandir (SSRVM) — ICSE Campus Plan",
        "subtitle": "Operational school inside the gated 190-acre township",
        "price": "Operational",
        "rera": "ICSE School",
        "img": "/images/school-master.webp",
        "href": "/paranjape-forest-trails-township-bhugaon-amenities/sri-sri-ravishankar-school/",
        "tags": "ssrvm icse school campus master layout bhugaon",
    },
]


def render_hub(slug, title, meta_desc, h1, lead, default_cat="all"):
    url = f"{ORIGIN}/{slug}/"
    # Validate all images on disk
    for it in ITEMS:
        disk = os.path.join(BASE_DIR, it["img"].lstrip("/"))
        assert os.path.exists(disk), f"Missing image on disk: {disk}"

    cards = []
    for i, it in enumerate(ITEMS):
        esc_title = it["title"].replace('"', "&quot;")
        esc_sub = it["subtitle"].replace('"', "&quot;")
        cards.append(f"""
<article class="mp-card" data-township="{it['township']}" data-cat="{it['cat']}" data-search="{it['tags']} {it['title'].lower()} {it['subtitle'].lower()} {it['rera'].lower()}">
  <button type="button" class="mp-img-btn" onclick="openLightbox({i})" aria-label="Zoom {esc_title}">
    <span class="mp-rank">{it['rank']}</span>
    <span class="mp-tw-badge {'br' if it['township']=='blueridge' else 'ft'}">{'Blue Ridge' if it['township']=='blueridge' else 'Forest Trails'}</span>
    <img src="{it['img']}" alt="{esc_title} — {esc_sub}" width="640" height="400" loading="{'eager' if i < 4 else 'lazy'}">
    <span class="mp-zoom-hint">&#128269; Tap to Zoom</span>
  </button>
  <div class="mp-body">
    <div>
      <h3>{it['title']}</h3>
      <p class="mp-sub">{it['subtitle']}</p>
    </div>
    <div class="mp-meta">
      <span class="mp-rera">{it['rera']}</span>
      <span class="mp-price">{it['price']}</span>
    </div>
    <div class="mp-actions">
      <button type="button" class="mp-btn-p" onclick="openLightbox({i})">View Plan</button>
      <a class="mp-btn-g" href="{it['href']}">Cluster Details &rarr;</a>
    </div>
  </div>
</article>""")

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{ORIGIN}/"},
                    {"@type": "ListItem", "position": 2, "name": h1, "item": url},
                ],
            },
            {
                "@type": "CollectionPage",
                "name": title,
                "description": meta_desc,
                "url": url,
                "about": [
                    {"@type": "Place", "name": "Paranjape Blue Ridge Township, Hinjewadi Phase 1"},
                    {"@type": "Place", "name": "Paranjape Forest Trails Township, Bhugaon"},
                ],
            },
            {
                "@type": "ImageGallery",
                "name": h1,
                "url": url,
                "associatedMedia": [
                    {
                        "@type": "ImageObject",
                        "name": it["title"],
                        "description": it["subtitle"],
                        "contentUrl": f"{ORIGIN}{it['img']}",
                    }
                    for it in ITEMS
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "Where can I view master plans and floor plans for both Paranjape Blue Ridge and Forest Trails?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "This unified explorer displays the 138-acre Blue Ridge Hinjewadi master plan (#1 The Promenade, #2 The Altius, The Ridges 41, The Lofts) and the 190-acre Forest Trails Bhugaon master plan alongside individual cluster layouts, floor plans, and location maps."
                        },
                    },
                    {
                        "@type": "Question",
                        "name": "What are the starting 1 BHK prices across both townships in 2026?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "1 BHK Lofts at Paranjape Blue Ridge (The Lofts, P52100000060) start at ₹65 Lacs* Onwards, while 1 & 2 BHK eco-township flats at Forest Trails Everglades II (P52100033852) start at ₹48.50 Lacs* Onwards."
                        },
                    },
                ],
            },
        ],
    }

    items_json = json.dumps(ITEMS, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="google-site-verification" content="fA009Y6RAvi_yacg8Lw7JJu5uvAGR5po2RIUH8VcuvE">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<meta name="googlebot" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<title>{title}</title>
<meta name="description" content="{meta_desc}">
<meta name="keywords" content="Paranjape master plan, Blue Ridge master layout, The Promenade floor plan, The Altius layout, Forest Trails master plan, Misty Greens layout, Rivolo floor plan, Cove floor plan, Bhugaon Hinjewadi location map">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{meta_desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{ORIGIN}/images/master-plan.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{meta_desc}">
<meta name="twitter:image" content="{ORIGIN}/images/master-plan.webp">
<link rel="alternate" type="application/rss+xml" title="Paranjape Google Merchant Feed" href="{ORIGIN}/google-merchant-feed.xml">
<link rel="sitemap" type="application/xml" href="{ORIGIN}/sitemap.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-17430583486"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','AW-17430583486');</script>
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
<style>
:root{{--bg:#0d0b14;--surface:#161322;--card:#1a1728;--gold:#D4AF37;--gold-l:#fbf0ca;--crimson:#6B0D0D;--border:rgba(212,175,55,.3);--text:#f8fafc;--muted:#b9c3d4}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;font-family:'Plus Jakarta Sans',system-ui,-apple-system,sans-serif;background:var(--bg);background-image:radial-gradient(at 12% 4%,rgba(212,175,55,.11) 0%,transparent 42%),radial-gradient(at 88% 18%,rgba(107,13,13,.18) 0%,transparent 45%);color:var(--text);line-height:1.6;padding-bottom:76px}}
a{{color:var(--gold-l)}}
.hdr{{position:sticky;top:0;z-index:1000;background:linear-gradient(90deg,rgba(74,8,8,.96),rgba(107,13,13,.96),rgba(74,8,8,.96));backdrop-filter:blur(14px);border-bottom:1.5px solid var(--gold);padding:.6rem 1.15rem}}
.hdr-in{{max-width:1400px;margin:0 auto;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.65rem}}
.brand{{display:inline-flex;align-items:center;gap:10px;background:#fff;padding:4px 12px;border-radius:50px;border:1.5px solid var(--gold);height:44px;text-decoration:none}}
.nav{{display:flex;flex-wrap:wrap;gap:.25rem;align-items:center}}
.nav a{{color:#fff;text-decoration:none;font-size:.72rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;padding:.4rem .7rem;border-radius:50px}}
.nav a:hover{{background:rgba(212,175,55,.2);color:var(--gold-l)}}
.cta{{background:linear-gradient(135deg,#fff6d2,#D4AF37 55%,#9c7410);color:#0d0b14!important;padding:.52rem 1.1rem;border-radius:50px;font-weight:800;font-size:.78rem;text-decoration:none;display:inline-flex;align-items:center;min-height:42px}}
main{{max-width:1380px;margin:0 auto;padding:1.5rem 1.15rem 2.5rem}}
.hero{{background:linear-gradient(160deg,rgba(28,24,44,.94),rgba(16,13,26,.96));border:1px solid var(--border);border-radius:22px;padding:2rem 2rem 1.75rem;margin-bottom:1.5rem;box-shadow:0 22px 52px rgba(0,0,0,.5)}}
.eyebrow{{display:inline-flex;align-items:center;gap:.45rem;font-size:.72rem;font-weight:800;letter-spacing:.13em;text-transform:uppercase;color:var(--gold);margin-bottom:.5rem}}
.eyebrow::before{{content:"";width:22px;height:1.5px;background:var(--gold);display:inline-block}}
h1{{font-family:'Playfair Display',Georgia,serif;font-size:clamp(1.7rem,3.3vw,2.6rem);line-height:1.18;margin:0 0 .65rem;color:#fff}}
.lead{{color:var(--muted);max-width:860px;margin:0 0 1.25rem;font-size:.98rem}}
.kpi-strip{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:.75rem}}
.kpi{{background:rgba(255,255,255,.04);border:1px solid rgba(212,175,55,.22);border-radius:14px;padding:.8rem 1rem}}
.kpi strong{{display:block;color:var(--gold-l);font-size:1.05rem}}.kpi span{{font-size:.78rem;color:var(--muted)}}
.controls{{position:sticky;top:66px;z-index:900;background:rgba(13,11,20,.92);backdrop-filter:blur(14px);border:1px solid var(--border);border-radius:18px;padding:.9rem 1rem;margin:0 0 1.5rem;box-shadow:0 14px 32px rgba(0,0,0,.45)}}
.ctrl-row{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.75rem}}
.seg{{display:flex;gap:.4rem;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}}.seg::-webkit-scrollbar{{display:none}}
.tab{{background:rgba(255,255,255,.05);color:#cbd5e1;border:1px solid rgba(255,255,255,.1);padding:.52rem .95rem;border-radius:11px;font-weight:700;font-size:.8rem;cursor:pointer;white-space:nowrap;min-height:40px;transition:all .2s}}
.tab:hover{{background:rgba(212,175,55,.14);color:var(--gold-l)}}
.tab.active{{background:linear-gradient(135deg,#fff6d2,#D4AF37 60%,#9c7410);color:#0d0b14;border-color:rgba(255,255,255,.7);box-shadow:0 5px 16px rgba(212,175,55,.28)}}
.search{{background:#0d0b14;border:1px solid var(--border);border-radius:11px;color:#fff;padding:.58rem .95rem;font-size:.86rem;min-width:240px;min-height:42px;outline:none}}
.search:focus{{border-color:var(--gold)}}
.sub-row{{margin-top:.7rem;padding-top:.7rem;border-top:1px solid rgba(255,255,255,.08);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.65rem}}
.count{{font-size:.8rem;color:var(--muted);font-weight:600}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:1.15rem}}
.mp-card{{background:linear-gradient(180deg,#1a1728,#120f1c);border:1px solid rgba(212,175,55,.24);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;transition:transform .28s,border-color .28s,box-shadow .28s}}
.mp-card:hover{{transform:translateY(-5px);border-color:rgba(212,175,55,.8);box-shadow:0 20px 42px rgba(0,0,0,.55),0 0 22px rgba(212,175,55,.14)}}
.mp-img-btn{{position:relative;display:block;width:100%;padding:0;border:none;background:#0a0812;cursor:zoom-in;aspect-ratio:16/10;overflow:hidden}}
.mp-img-btn img{{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s}}
.mp-card:hover .mp-img-btn img{{transform:scale(1.06)}}
.mp-rank,.mp-tw-badge,.mp-zoom-hint{{position:absolute;z-index:2;font-size:.68rem;font-weight:800;border-radius:999px;padding:.24rem .62rem;letter-spacing:.04em}}
.mp-rank{{top:10px;left:10px;background:rgba(13,11,20,.84);backdrop-filter:blur(8px);color:var(--gold-l);border:1px solid rgba(212,175,55,.45)}}
.mp-tw-badge{{top:10px;right:10px;color:#fff}}
.mp-tw-badge.br{{background:linear-gradient(135deg,#1d4ed8,#0f172a);border:1px solid rgba(147,197,253,.5)}}
.mp-tw-badge.ft{{background:linear-gradient(135deg,#047857,#064e3b);border:1px solid rgba(110,231,183,.5)}}
.mp-zoom-hint{{bottom:10px;right:10px;background:rgba(13,11,20,.78);color:#fff;border:1px solid rgba(255,255,255,.22)}}
.mp-body{{padding:1.1rem 1.15rem 1.15rem;display:flex;flex-direction:column;flex:1;justify-content:space-between;gap:.75rem}}
.mp-body h3{{margin:0 0 .28rem;font-size:1.04rem;color:#fff;line-height:1.3}}
.mp-sub{{margin:0;font-size:.82rem;color:var(--muted);line-height:1.45}}
.mp-meta{{display:flex;justify-content:space-between;align-items:center;gap:.5rem;font-size:.72rem;padding-top:.65rem;border-top:1px solid rgba(255,255,255,.08)}}
.mp-rera{{background:rgba(212,175,55,.1);color:var(--gold-l);border:1px solid rgba(212,175,55,.32);padding:.22rem .58rem;border-radius:999px;font-weight:700}}
.mp-price{{color:#fff;font-weight:800;font-size:.78rem}}
.mp-actions{{display:flex;gap:.5rem}}
.mp-btn-p{{flex:1;background:linear-gradient(135deg,#fff6d2,#D4AF37);color:#0d0b14;border:none;border-radius:999px;padding:.52rem .75rem;font-weight:800;font-size:.78rem;cursor:pointer;min-height:40px}}
.mp-btn-g{{flex:1;display:inline-flex;align-items:center;justify-content:center;background:rgba(255,255,255,.05);color:var(--gold-l);border:1px solid rgba(212,175,55,.4);border-radius:999px;padding:.52rem .75rem;font-weight:700;font-size:.78rem;text-decoration:none;min-height:40px}}
.mp-btn-g:hover{{background:rgba(212,175,55,.14)}}
.empty{{display:none;text-align:center;padding:2.5rem 1rem;background:var(--surface);border:1px solid var(--border);border-radius:16px;color:var(--muted)}}
/* Lightbox */
.lb{{position:fixed;inset:0;z-index:2000;background:rgba(6,5,10,.94);backdrop-filter:blur(10px);display:none;align-items:center;justify-content:center;padding:1rem}}
.lb.open{{display:flex}}
.lb-box{{background:#141120;border:1.5px solid var(--gold);border-radius:18px;max-width:1100px;width:100%;max-height:92vh;overflow:auto;padding:1.15rem}}
.lb-top{{display:flex;justify-content:space-between;align-items:center;gap:.75rem;margin-bottom:.75rem}}
.lb-top h3{{margin:0;color:var(--gold-l);font-size:1.12rem}}
.lb-close{{background:#4A0808;color:#fff;border:1px solid var(--gold);border-radius:999px;padding:.4rem .9rem;font-weight:800;cursor:pointer}}
.lb-img-wrap{{overflow:auto;border-radius:12px;background:#0a0812;border:1px solid rgba(255,255,255,.1);text-align:center}}
.lb-img-wrap img{{max-width:100%;max-height:62vh;object-fit:contain;cursor:zoom-in;transition:transform .25s ease}}
.lb-img-wrap img.zoomed{{max-width:none;width:170%;max-height:none;cursor:zoom-out}}
.lb-foot{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:.75rem;margin-top:.85rem}}
.dock{{position:fixed;bottom:0;left:0;right:0;z-index:1100;background:rgba(13,11,20,.96);backdrop-filter:blur(12px);border-top:1.5px solid var(--gold);padding:.5rem .85rem;display:none;gap:.6rem}}
.dock a{{flex:1;text-align:center;border-radius:999px;padding:.6rem;font-weight:800;font-size:.82rem;text-decoration:none;min-height:42px;display:flex;align-items:center;justify-content:center}}
footer{{max-width:1380px;margin:2rem auto 0;padding:1.4rem 1.15rem;border-top:1px solid var(--border);color:#94a3b8;font-size:.82rem;text-align:center}}
@media(max-width:768px){{.controls{{position:static}}.hero{{padding:1.3rem}}.dock{{display:flex}}}}
</style>
</head>
<body>
<header class="hdr"><div class="hdr-in">
<a class="brand" href="/"><img src="/assets/branding/paranjape-corporate-logo.webp" alt="Paranjape Schemes" width="90" height="20" style="height:20px;width:auto"><img src="/assets/branding/blue-ridge-logo.webp" alt="Blue Ridge" width="36" height="26" style="height:24px;width:auto"></a>
<nav class="nav" aria-label="Master Plans Navigation">
<a href="/">Forest Trails</a>
<a href="/paranjape-blue-ridge-hinjewadi/">Blue Ridge</a>
<a href="/master-plan-layout-explorer/">Master Plans</a>
<a href="/floor-plans/">Floor Plans</a>
<a href="/paranjape-blue-ridge-hinjewadi/the-promenade/">Promenade</a>
<a href="/paranjape-blue-ridge-hinjewadi/the-altius/">Altius</a>
</nav>
<a class="cta" href="https://wa.me/917744009295?text=Hi%2C%20please%20share%20HD%20Master%20Plan%20and%20Floor%20Plan%20PDFs." target="_blank" rel="noopener">Get HD PDFs</a>
</div></header>

<main>
<section class="hero">
<span class="eyebrow">Buyer-Centric Architectural Explorer &bull; 2026 Verified</span>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="kpi-strip">
<div class="kpi"><strong>{len(ITEMS)} Verified Plans</strong><span>Master plans, layouts, floor plans &amp; maps</span></div>
<div class="kpi"><strong>Blue Ridge (138 Acres)</strong><span>#1 Promenade &bull; #2 Altius &bull; 1 BHK ₹65 Lacs*+</span></div>
<div class="kpi"><strong>Forest Trails (190 Acres)</strong><span>Plots ₹1.23 Cr*+ &bull; 1 BHK ₹48.50 Lacs*+</span></div>
<div class="kpi"><strong>Stamp Duty (2026)</strong><span>6% Male &bull; 5% Sole Female Buyer</span></div>
</div>
</section>

<div class="controls">
<div class="ctrl-row">
<div class="seg" role="tablist" aria-label="Select Township">
<button type="button" class="tab active" data-tw="all" onclick="setTw('all',this)">All Townships ({len(ITEMS)})</button>
<button type="button" class="tab" data-tw="blueridge" onclick="setTw('blueridge',this)">Blue Ridge &bull; Hinjewadi (10)</button>
<button type="button" class="tab" data-tw="foresttrails" onclick="setTw('foresttrails',this)">Forest Trails &bull; Bhugaon (18)</button>
</div>
<input id="mp-search" class="search" type="search" placeholder="Search Promenade, Altius, Rivolo, 3 BHK..." oninput="applyFilters()" aria-label="Search master plans and floor plans">
</div>
<div class="sub-row">
<div class="seg" role="tablist" aria-label="Select Plan Category">
<button type="button" class="tab{' active' if default_cat=='all' else ''}" data-cat="all" onclick="setCat('all',this)">All Views</button>
<button type="button" class="tab{' active' if default_cat=='master' else ''}" data-cat="master" onclick="setCat('master',this)">Township Master Plans</button>
<button type="button" class="tab{' active' if default_cat=='cluster' else ''}" data-cat="cluster" onclick="setCat('cluster',this)">Cluster Layouts</button>
<button type="button" class="tab{' active' if default_cat=='floor' else ''}" data-cat="floor" onclick="setCat('floor',this)">Floor Plans</button>
<button type="button" class="tab{' active' if default_cat=='location' else ''}" data-cat="location" onclick="setCat('location',this)">Location &amp; Maps</button>
<button type="button" class="tab{' active' if default_cat=='amenity' else ''}" data-cat="amenity" onclick="setCat('amenity',this)">Club, Golf &amp; School</button>
</div>
<span class="count" id="mp-count">Showing {len(ITEMS)} plans</span>
</div>
</div>

<div class="grid" id="mp-grid">
{''.join(cards)}
</div>
<div class="empty" id="mp-empty">No plans matched your filter. Try clearing the search or switching township tabs.</div>
</main>

<div class="lb" id="mp-lb" onclick="if(event.target===this)closeLb()" role="dialog" aria-modal="true" aria-label="Plan Zoom Viewer">
<div class="lb-box">
<div class="lb-top"><h3 id="lb-title"></h3><button type="button" class="lb-close" onclick="closeLb()">Close &times;</button></div>
<div class="lb-img-wrap"><img id="lb-img" src="" alt="" onclick="this.classList.toggle('zoomed')"></div>
<div class="lb-foot">
<div><strong id="lb-price" style="color:#fbf0ca"></strong> <span id="lb-rera" style="color:#94a3b8;font-size:.82rem;margin-left:.5rem"></span></div>
<div style="display:flex;gap:.5rem;flex-wrap:wrap">
<a id="lb-wa" class="cta" href="https://wa.me/917744009295" target="_blank" rel="noopener">Request HD PDF on WhatsApp</a>
<a id="lb-link" class="mp-btn-g" style="flex:none;padding:.52rem 1rem" href="/">Open Cluster Page &rarr;</a>
</div>
</div>
</div>
</div>

<div class="dock">
<a href="tel:+917744009295" style="background:#4A0808;color:#fff;border:1px solid #D4AF37">&#128222; Call Desk</a>
<a href="https://wa.me/917744009295" target="_blank" rel="noopener" style="background:linear-gradient(135deg,#fff6d2,#D4AF37);color:#0d0b14">WhatsApp HD PDFs</a>
</div>

<footer>
<p><strong>Paranjape Blue Ridge (Hinjewadi Phase 1) &amp; Paranjape Forest Trails (Bhugaon, Pune West)</strong></p>
<p>*All prices marked with an asterisk are indicative starting estimates excluding statutory charges. Verify tower-wise MahaRERA details on <a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener noreferrer">maharera.maharashtra.gov.in</a>.</p>
</footer>

<script>
var MP_ITEMS={items_json};
var curTw='all',curCat='{default_cat}';
function setTw(tw,btn){{curTw=tw;document.querySelectorAll('[data-tw]').forEach(function(b){{b.classList.remove('active')}});if(btn)btn.classList.add('active');applyFilters();}}
function setCat(cat,btn){{curCat=cat;document.querySelectorAll('button[data-cat]').forEach(function(b){{b.classList.remove('active')}});if(btn)btn.classList.add('active');applyFilters();}}
function applyFilters(){{
  var q=(document.getElementById('mp-search').value||'').toLowerCase().trim();
  var shown=0;
  document.querySelectorAll('#mp-grid .mp-card').forEach(function(c){{
    var okTw=(curTw==='all'||c.getAttribute('data-township')===curTw);
    var okCat=(curCat==='all'||c.getAttribute('data-cat')===curCat);
    var okQ=(!q||(c.getAttribute('data-search')||'').indexOf(q)!==-1);
    var ok=okTw&&okCat&&okQ;
    c.style.display=ok?'flex':'none';
    if(ok)shown++;
  }});
  document.getElementById('mp-count').textContent='Showing '+shown+' of '+MP_ITEMS.length+' plans';
  document.getElementById('mp-empty').style.display=shown?'none':'block';
}}
function openLightbox(i){{
  var it=MP_ITEMS[i];if(!it)return;
  var img=document.getElementById('lb-img');
  img.classList.remove('zoomed');
  img.src=it.img;img.alt=it.title;
  document.getElementById('lb-title').textContent=it.title;
  document.getElementById('lb-price').textContent=it.price;
  document.getElementById('lb-rera').textContent='MahaRERA: '+it.rera;
  document.getElementById('lb-link').href=it.href;
  document.getElementById('lb-wa').href='https://wa.me/917744009295?text='+encodeURIComponent('Hi, please share HD PDF for: '+it.title+' ('+it.rera+')');
  document.getElementById('mp-lb').classList.add('open');
}}
function closeLb(){{document.getElementById('mp-lb').classList.remove('open');}}
document.addEventListener('keydown',function(e){{if(e.key==='Escape')closeLb();}});
applyFilters();
</script>
</body></html>
"""


def main():
    targets = [
        (
            "master-plan-layout-explorer",
            "Master Plans, Cluster Layouts, Floor Plans & Maps | Paranjape Blue Ridge & Forest Trails",
            "Interactive buyer-centric explorer for 28 verified master plans, cluster layouts, floor plans & location maps across Paranjape Blue Ridge (Hinjewadi Phase 1 — The Promenade, The Altius) and Forest Trails (Bhugaon).",
            "Township Master Plans, Cluster Layouts, Floor Plans & Location Explorer",
            "Compare every master plan, individual cluster layout, floor plan, and connectivity map across both flagship Paranjape townships — tap any plan to zoom full-screen or request HD PDFs.",
            "all",
        ),
        (
            "floor-plans",
            "Floor Plans & Cluster Layouts | Paranjape Blue Ridge & Forest Trails Pune",
            "Browse verified floor plans, carpet areas & layouts for The Promenade (3 & 4 BHK), The Altius, The Rivolo Villas, The Cove Duet Villas, Highgardens, Everglades & Misty Greens.",
            "Verified Floor Plans & Cluster Layouts — Blue Ridge & Forest Trails",
            "Filter by township, configuration, or plan type — tap any layout for full-screen zoom inspection, MahaRERA details, and indicative 2026 pricing.",
            "floor",
        ),
    ]
    for slug, title, desc, h1, lead, cat in targets:
        out_dir = os.path.join(BASE_DIR, slug)
        os.makedirs(out_dir, exist_ok=True)
        out_file = os.path.join(out_dir, "index.html")
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(render_hub(slug, title, desc, h1, lead, default_cat=cat))
        print(f"Built {out_file} ({len(ITEMS)} verified plans & maps)")


if __name__ == "__main__":
    main()
