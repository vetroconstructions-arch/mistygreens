#!/usr/bin/env python3
"""
scripts/harden_1bhk_pune_hinjewadi.py
Hardens all 1 BHK, Hinjewadi, and Pune-wide entry landing pages with:
  1. Unified comparison matrix for Blue Ridge The Lofts (Hinjewadi Phase 1,
     ₹65 Lacs* Onwards, MahaRERA P52100000060) and Forest Trails Everglades II
     (Bhugaon / near Bavdhan & Kothrud, ₹48.50 Lacs* Onwards, MahaRERA P52100033852).
  2. Valid ItemList + ApartmentComplex JSON-LD schema (id="pune-1bhk-authority-ld").
Idempotent: safe to re-run at any time.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TARGET_SLUGS = [
    "1-bhk-flats-near-bavdhan",
    "1-bhk-flats-near-hinjewadi",
    "1-bhk-flats-near-kothrud",
    "1bhk-near-aundh",
    "1bhk-near-baner",
    "1bhk-near-bavdhan",
    "1bhk-near-hinjewadi",
    "1bhk-near-karve-nagar",
    "1bhk-near-pashan",
    "1bhk-near-paud-road",
    "1bhk-near-shivaji-nagar",
    "1bhk-near-wakad",
    "1bhk-near-warje",
    "flats-in-hinjewadi",
    "flats-under-50-lakhs-pune-west",
    "property-in-hinjewadi-pune",
    "property-near-hinjewadi-it-park",
    "hinjewadi-it-hub-property-investment-2026",
    "pune-real-estate-2026",
    "property-rates-pune-2026",
    "paranjape-blue-ridge-hinjewadi/the-lofts",
]

SECTION_HTML = """
<section id="pune-1bhk-market-matrix" style="max-width:1100px;margin:2rem auto;padding:1.75rem 1.4rem;background:linear-gradient(145deg,#13111c 0%,#1a1625 100%);border:1.5px solid rgba(212,175,55,0.45);border-radius:18px;color:#f5f3f0;font-family:'Plus Jakarta Sans',system-ui,-apple-system,sans-serif;box-sizing:border-box;">
  <h2 style="margin:0 0 0.65rem;color:#fbf0ca;font-size:clamp(1.25rem,2.4vw,1.7rem);line-height:1.3;">1 BHK Flats in Hinjewadi &amp; Pune &mdash; 2026 Verified Township Comparison</h2>
  <p style="margin:0 0 1.2rem;color:#cbd5e1;font-size:0.95rem;line-height:1.6;">Compare the two flagship <strong>1 BHK residential enclaves by Paranjape Schemes</strong> across Pune&rsquo;s highest-demand micro-markets &mdash; Hinjewadi Phase 1 (IT SEZ) and Bhugaon / Bavdhan&ndash;Kothrud corridor (Pune West).</p>
  <div style="overflow-x:auto;-webkit-overflow-scrolling:touch;margin:0 0 1.2rem;">
    <table style="width:100%;border-collapse:collapse;min-width:620px;font-size:0.9rem;color:#e2e8f0;">
      <thead>
        <tr style="background:rgba(212,175,55,0.14);color:#fbf0ca;text-align:left;">
          <th style="padding:11px 12px;border-bottom:1px solid rgba(212,175,55,0.35);">Project / Township</th>
          <th style="padding:11px 12px;border-bottom:1px solid rgba(212,175,55,0.35);">Location</th>
          <th style="padding:11px 12px;border-bottom:1px solid rgba(212,175,55,0.35);">Configuration</th>
          <th style="padding:11px 12px;border-bottom:1px solid rgba(212,175,55,0.35);">Indicative Price*</th>
          <th style="padding:11px 12px;border-bottom:1px solid rgba(212,175,55,0.35);">MahaRERA</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);"><a href="/paranjape-blue-ridge-hinjewadi/the-lofts/" style="color:#D4AF37;font-weight:700;text-decoration:underline;">Blue Ridge &mdash; The Lofts</a></td>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);">Hinjewadi Phase 1 (IT SEZ)</td>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);">1 BHK &amp; Studio Lofts (390&ndash;510 sq.ft)</td>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);color:#fbf0ca;font-weight:800;">₹65 Lacs* Onwards</td>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);">P52100000060</td>
        </tr>
        <tr>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);"><a href="/paranjape-forest-trails-township-bhugaon-everglades/" style="color:#D4AF37;font-weight:700;text-decoration:underline;">Forest Trails &mdash; Everglades II</a></td>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);">Bhugaon (7 min Chandani Chowk)</td>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);">1 &amp; 2 BHK Eco-Township Flats</td>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);color:#fbf0ca;font-weight:800;">₹48.50 Lacs* Onwards</td>
          <td style="padding:11px 12px;border-bottom:1px solid rgba(255,255,255,0.1);">P52100033852</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:0.9rem;margin:0 0 1.1rem;">
    <div style="background:rgba(255,255,255,0.04);border:1px solid rgba(212,175,55,0.28);border-radius:12px;padding:0.95rem 1rem;">
      <strong style="color:#fbf0ca;display:block;margin-bottom:0.3rem;">Why 1 BHK in Hinjewadi (Blue Ridge)?</strong>
      <span style="color:#cbd5e1;font-size:0.86rem;line-height:1.55;">Walk-to-work inside Rajiv Gandhi Infotech Park Phase 1, 9-hole golf course, ICSE school, Metro Line 3 access, and year-round corporate IT rental demand (3.8%&ndash;4.8%* indicative yield).</span>
    </div>
    <div style="background:rgba(255,255,255,0.04);border:1px solid rgba(212,175,55,0.28);border-radius:12px;padding:0.95rem 1rem;">
      <strong style="color:#fbf0ca;display:block;margin-bottom:0.3rem;">Why 1 BHK in Bhugaon (Forest Trails)?</strong>
      <span style="color:#cbd5e1;font-size:0.86rem;line-height:1.55;">Lower entry ticket (₹48.50 Lacs* Onwards) inside a 190-acre Sahyadri forest township with 30,000+ trees, The Cliff Club, Equestrian Academy, and rapid access to Bavdhan, Kothrud &amp; Paud Road.</span>
    </div>
  </div>
  <div style="display:flex;flex-wrap:wrap;gap:0.65rem;align-items:center;font-size:0.86rem;">
    <a href="/paranjape-blue-ridge-hinjewadi/the-lofts/" style="padding:0.65rem 1.05rem;background:linear-gradient(135deg,#fff8dc,#D4AF37);color:#0e0c14;font-weight:800;border-radius:999px;text-decoration:none;display:inline-flex;align-items:center;min-height:44px;">Blue Ridge 1 BHK (₹65 Lacs*)</a>
    <a href="/paranjape-forest-trails-township-bhugaon-everglades/" style="padding:0.65rem 1.05rem;background:rgba(212,175,55,0.12);color:#fbf0ca;border:1px solid #D4AF37;font-weight:700;border-radius:999px;text-decoration:none;display:inline-flex;align-items:center;min-height:44px;">Forest Trails 1 BHK (₹48.50 L*)</a>
    <a href="/paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing/" style="padding:0.65rem 1rem;color:#D4AF37;font-weight:700;text-decoration:underline;display:inline-flex;align-items:center;min-height:44px;">Blue Ridge Floor Plans</a>
    <a href="tel:+917744009295" style="padding:0.65rem 1rem;color:#ffffff;font-weight:700;text-decoration:none;display:inline-flex;align-items:center;min-height:44px;">&#128222; Call Sales Desk</a>
    <a href="https://wa.me/917744009295" target="_blank" rel="noopener" style="padding:0.65rem 1rem;color:#25D366;font-weight:700;text-decoration:none;display:inline-flex;align-items:center;min-height:44px;">&#128172; WhatsApp</a>
  </div>
  <p style="margin:0.85rem 0 0;font-size:0.78rem;color:#94a3b8;line-height:1.5;">*All prices marked with an asterisk are indicative starting prices and exclude stamp duty (6% male / 5% sole female in 2026), registration, GST, floor rise, and PLC. Verify exact phase details at <a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener noreferrer" style="color:#cbd5e1;">maharera.maharashtra.gov.in</a>.</p>
</section>
"""

JSONLD = json.dumps({
    "@context": "https://schema.org",
    "@type": "ItemList",
    "name": "1 BHK Flats in Hinjewadi & Pune — Paranjape Townships (2026)",
    "description": "Verified comparison of 1 BHK apartments in Hinjewadi Phase 1 (Blue Ridge The Lofts, ₹65 Lacs* Onwards, P52100000060) and Bhugaon, Pune West (Forest Trails Everglades II, ₹48.50 Lacs* Onwards, P52100033852).",
    "numberOfItems": 2,
    "itemListElement": [
        {
            "@type": "ListItem",
            "position": 1,
            "item": {
                "@type": "ApartmentComplex",
                "name": "Paranjape Blue Ridge — The Lofts (1 BHK & Studio)",
                "url": "https://www.paranjapetownship.com/paranjape-blue-ridge-hinjewadi/the-lofts/",
                "address": {
                    "@type": "PostalAddress",
                    "addressLocality": "Hinjewadi Phase 1, Pune",
                    "addressRegion": "Maharashtra",
                    "postalCode": "411057",
                    "addressCountry": "IN"
                },
                "identifier": "MahaRERA: P52100000060",
                "priceRange": "₹65 Lacs* Onwards"
            }
        },
        {
            "@type": "ListItem",
            "position": 2,
            "item": {
                "@type": "ApartmentComplex",
                "name": "Paranjape Forest Trails — Everglades II (1 & 2 BHK)",
                "url": "https://www.paranjapetownship.com/paranjape-forest-trails-township-bhugaon-everglades/",
                "address": {
                    "@type": "PostalAddress",
                    "addressLocality": "Bhugaon, Pune West",
                    "addressRegion": "Maharashtra",
                    "postalCode": "412115",
                    "addressCountry": "IN"
                },
                "identifier": "MahaRERA: P52100033852",
                "priceRange": "₹48.50 Lacs* Onwards"
            }
        }
    ]
}, ensure_ascii=False)

LD_TAG = f'<script type="application/ld+json" id="pune-1bhk-authority-ld">{JSONLD}</script>'


def main():
    updated = 0
    skipped = 0
    missing = []
    for slug in TARGET_SLUGS:
        path = os.path.join(BASE_DIR, slug, "index.html")
        if not os.path.exists(path):
            missing.append(slug)
            continue
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()
        changed = False
        if 'id="pune-1bhk-market-matrix"' not in html:
            if "</main>" in html:
                html = html.replace("</main>", SECTION_HTML + "\n</main>", 1)
                changed = True
            elif "</body>" in html:
                html = html.replace("</body>", SECTION_HTML + "\n</body>", 1)
                changed = True
        if 'id="pune-1bhk-authority-ld"' not in html and "</head>" in html:
            html = html.replace("</head>", LD_TAG + "\n</head>", 1)
            changed = True
        if changed:
            with open(path, "w", encoding="utf-8") as f:
                f.write(html)
            updated += 1
        else:
            skipped += 1
    print(f"Updated: {updated}, Skipped: {skipped}, Missing: {missing}")


if __name__ == "__main__":
    main()
