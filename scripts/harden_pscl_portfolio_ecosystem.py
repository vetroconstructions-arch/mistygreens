#!/usr/bin/env python3
"""
scripts/harden_pscl_portfolio_ecosystem.py
Injects the unified Paranjape Schemes (PSCL) All-Projects Portfolio Matrix,
cross-links (Blue Ridge #1 The Promenade, #2 The Altius, #4 The Lofts ₹65 Lacs*+,
Forest Trails 190 Acres, Master Plans & Floor Plans Explorer, Baner/Kothrud/Wakad/
Aspire/Athashri), and valid Organization + ItemList JSON-LD across all PSCL
portfolio hub pages. Idempotent: safe to re-run at any time.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGIN = "https://www.paranjapetownship.com"

TARGET_PAGES = [
    "paranjape-schemes-all-projects-pune/index.html",
    "paranjape-schemes-track-record/index.html",
    "paranjape-schemes-contact/index.html",
    "paranjape-schemes-baner-pune/index.html",
    "paranjape-schemes-kothrud-pune/index.html",
    "paranjape-schemes-wakad-pune/index.html",
    "paranjape-aspire-pune/index.html",
    "paranjape-athashri-pune-projects/index.html",
    "why-choose-paranjape-schemes/index.html",
    "paranjape-forest-trails-township-bhugaon-about-paranjape-schemes/index.html",
    "paranjape-forest-trails-bhugaon-complete-guide/index.html",
    "paranjape-blue-ridge-hinjewadi/index.html",
]

PORTFOLIO_HTML = """
<section id="pscl-master-portfolio-hub" style="max-width:1180px;margin:2rem auto;padding:1.75rem 1.4rem;background:linear-gradient(155deg,#14111f 0%,#1c182a 100%);border:1.5px solid rgba(212,175,55,0.45);border-radius:20px;color:#f8fafc;font-family:'Plus Jakarta Sans',system-ui,-apple-system,sans-serif;box-sizing:border-box;">
  <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:0.85rem;margin-bottom:1.2rem;">
    <div>
      <span style="display:inline-block;font-size:0.72rem;font-weight:800;letter-spacing:0.12em;text-transform:uppercase;color:#D4AF37;margin-bottom:0.35rem;">Paranjape Schemes (Construction) Ltd &bull; Est. 1987</span>
      <h2 style="margin:0;color:#fbf0ca;font-size:clamp(1.25rem,2.4vw,1.75rem);line-height:1.25;">Complete Paranjape Schemes Pune Projects Directory (2026)</h2>
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:0.5rem;">
      <a href="/master-plan-layout-explorer/" style="padding:0.55rem 1rem;background:linear-gradient(135deg,#fff6d2,#D4AF37);color:#0e0c14;font-weight:800;font-size:0.8rem;border-radius:999px;text-decoration:none;">Master Plans Explorer &rarr;</a>
      <a href="/floor-plans/" style="padding:0.55rem 1rem;background:rgba(255,255,255,0.06);color:#fbf0ca;border:1px solid rgba(212,175,55,0.45);font-weight:700;font-size:0.8rem;border-radius:999px;text-decoration:none;">All Floor Plans</a>
    </div>
  </div>

  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:1rem;margin-bottom:1.15rem;">
    <div style="background:rgba(255,255,255,0.035);border:1px solid rgba(212,175,55,0.3);border-radius:14px;padding:1rem 1.1rem;">
      <h3 style="margin:0 0 0.55rem;color:#fbf0ca;font-size:1.02rem;">1. Paranjape Blue Ridge &bull; Hinjewadi Phase 1 (138 Acres)</h3>
      <ul style="margin:0;padding-left:1.1rem;font-size:0.86rem;line-height:1.75;color:#e2e8f0;">
        <li><a href="/paranjape-blue-ridge-hinjewadi/the-promenade/" style="color:#D4AF37;font-weight:700;">#1 The Promenade (Riverfront 3 &amp; 4 BHK)</a> &mdash; ₹1.65 Cr*+ &bull; P52100029952</li>
        <li><a href="/paranjape-blue-ridge-hinjewadi/the-altius/" style="color:#D4AF37;font-weight:700;">#2 The Altius T26 (3, 4 &amp; 5 BHK)</a> &mdash; ₹1.61 Cr*+ &bull; P52100078116</li>
        <li><a href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/" style="color:#fbf0ca;font-weight:600;">#3 The Ridges 41 (2, 3 &amp; 4 BHK)</a> &mdash; ₹1.15 Cr*+ &bull; P52100055581</li>
        <li><a href="/paranjape-blue-ridge-hinjewadi/the-lofts/" style="color:#fbf0ca;font-weight:600;">#4 The Lofts (1 BHK &amp; Studio)</a> &mdash; <strong>₹65 Lacs* Onwards</strong> &bull; P52100000060</li>
        <li><a href="/paranjape-blue-ridge-hinjewadi/orion-towers/" style="color:#fbf0ca;font-weight:600;">#5 Orion Towers 15&ndash;17 (Ready 2 &amp; 3 BHK)</a> &mdash; ₹90 L*+ &bull; P52100021945</li>
        <li><a href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/" style="color:#fbf0ca;font-weight:600;">#6 Project C &amp; E (T18&ndash;19, T24&ndash;25)</a> &mdash; ₹98 L*+</li>
      </ul>
    </div>

    <div style="background:rgba(255,255,255,0.035);border:1px solid rgba(212,175,55,0.3);border-radius:14px;padding:1rem 1.1rem;">
      <h3 style="margin:0 0 0.55rem;color:#fbf0ca;font-size:1.02rem;">2. Paranjape Forest Trails &bull; Bhugaon (190 Acres)</h3>
      <ul style="margin:0;padding-left:1.1rem;font-size:0.86rem;line-height:1.75;color:#e2e8f0;">
        <li><a href="/paranjape-forest-trails-township-bhugaon-misty-greens/" style="color:#D4AF37;font-weight:700;">Misty Greens NA Bungalow Plots</a> &mdash; ₹1.23 Cr*+ &bull; P52100053834</li>
        <li><a href="/paranjape-forest-trails-township-bhugaon-rivolo-residences/" style="color:#D4AF37;font-weight:700;">The Rivolo 4 &amp; 5 BHK Villas</a> &mdash; ₹3.89 Cr*+ &bull; P52100031560</li>
        <li><a href="/paranjape-forest-trails-township-bhugaon-the-cove/" style="color:#fbf0ca;font-weight:600;">The Cove 4 BHK Duet Villas</a> &mdash; ₹2.85 Cr*+ &bull; P52100048536</li>
        <li><a href="/paranjape-forest-trails-township-bhugaon-the-canopy/" style="color:#fbf0ca;font-weight:600;">The Canopy 2 &amp; 3 BHK Flats</a> &mdash; ₹89 L*+ &bull; P52100079518</li>
        <li><a href="/paranjape-forest-trails-township-bhugaon-everglades/" style="color:#fbf0ca;font-weight:600;">Everglades II (1 &amp; 2 BHK)</a> &mdash; <strong>₹48.50 Lacs* Onwards</strong> &bull; P52100033852</li>
        <li><a href="/paranjape-forest-trails-township-bhugaon-athashri-senior-living-bhugaon/" style="color:#fbf0ca;font-weight:600;">Athashri Senior Living</a> &mdash; ₹83 L*+ &bull; P52100077686</li>
      </ul>
    </div>

    <div style="background:rgba(255,255,255,0.035);border:1px solid rgba(212,175,55,0.3);border-radius:14px;padding:1rem 1.1rem;">
      <h3 style="margin:0 0 0.55rem;color:#fbf0ca;font-size:1.02rem;">3. Other Pune Projects &amp; Brand Hubs</h3>
      <ul style="margin:0;padding-left:1.1rem;font-size:0.86rem;line-height:1.75;color:#e2e8f0;">
        <li><a href="/paranjape-schemes-all-projects-pune/" style="color:#D4AF37;font-weight:700;">All Paranjape Schemes Pune Projects</a></li>
        <li><a href="/paranjape-athashri-pune-projects/" style="color:#fbf0ca;font-weight:600;">Athashri Senior Living Across Pune</a></li>
        <li><a href="/paranjape-aspire-pune/" style="color:#fbf0ca;font-weight:600;">Paranjape Aspire Pune</a></li>
        <li><a href="/paranjape-schemes-baner-pune/" style="color:#fbf0ca;font-weight:600;">Paranjape Baner</a> &bull; <a href="/paranjape-schemes-kothrud-pune/" style="color:#fbf0ca;font-weight:600;">Kothrud</a> &bull; <a href="/paranjape-schemes-wakad-pune/" style="color:#fbf0ca;font-weight:600;">Wakad</a></li>
        <li><a href="/paranjape-schemes-track-record/" style="color:#fbf0ca;font-weight:600;">PSCL Track Record</a> &bull; <a href="/why-choose-paranjape-schemes/" style="color:#fbf0ca;font-weight:600;">Why Choose PSCL</a></li>
        <li><a href="/paranjape-schemes-contact/" style="color:#25D366;font-weight:700;">Sales Advisory &amp; Site Visit Desk</a></li>
      </ul>
    </div>
  </div>
  <p style="margin:0;font-size:0.78rem;color:#94a3b8;">*Indicative starting prices excluding statutory charges (stamp duty 6% male / 5% sole female in 2026, registration, GST, floor rise, PLC). Verify live tower-wise MahaRERA details on <a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener noreferrer" style="color:#cbd5e1;">maharera.maharashtra.gov.in</a>.</p>
</section>
"""

JSONLD = json.dumps({
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Organization",
            "@id": f"{ORIGIN}/#pscl-organization",
            "name": "Paranjape Schemes (Construction) Ltd",
            "alternateName": ["PSCL", "Paranjape Schemes Pune", "Paranjape Builder Pune"],
            "foundingDate": "1987",
            "url": f"{ORIGIN}/paranjape-schemes-all-projects-pune/",
            "telephone": "+91-7744009295",
            "areaServed": ["Pune", "Bhugaon", "Hinjewadi", "Hinjawadi", "Bavdhan", "Kothrud", "Baner", "Wakad"],
        },
        {
            "@type": "ItemList",
            "name": "Paranjape Schemes Pune — Complete Flagship Projects Portfolio (2026)",
            "numberOfItems": 6,
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "The Promenade at Paranjape Blue Ridge, Hinjewadi Phase 1", "url": f"{ORIGIN}/paranjape-blue-ridge-hinjewadi/the-promenade/"},
                {"@type": "ListItem", "position": 2, "name": "The Altius (Tower 26 / R7) at Paranjape Blue Ridge, Hinjewadi Phase 1", "url": f"{ORIGIN}/paranjape-blue-ridge-hinjewadi/the-altius/"},
                {"@type": "ListItem", "position": 3, "name": "Blue Ridge The Lofts (1 BHK ₹65 Lacs* Onwards)", "url": f"{ORIGIN}/paranjape-blue-ridge-hinjewadi/the-lofts/"},
                {"@type": "ListItem", "position": 4, "name": "Misty Greens NA Bungalow Plots at Forest Trails Bhugaon", "url": f"{ORIGIN}/paranjape-forest-trails-township-bhugaon-misty-greens/"},
                {"@type": "ListItem", "position": 5, "name": "The Rivolo Luxury Villas at Forest Trails Bhugaon", "url": f"{ORIGIN}/paranjape-forest-trails-township-bhugaon-rivolo-residences/"},
                {"@type": "ListItem", "position": 6, "name": "Everglades II 1 & 2 BHK at Forest Trails Bhugaon (₹48.50 Lacs* Onwards)", "url": f"{ORIGIN}/paranjape-forest-trails-township-bhugaon-everglades/"},
            ],
        },
    ],
}, ensure_ascii=False)

LD_TAG = f'<script type="application/ld+json" id="pscl-master-portfolio-ld">{JSONLD}</script>'


def main():
    updated = 0
    skipped = 0
    for rel in TARGET_PAGES:
        path = os.path.join(BASE_DIR, rel)
        if not os.path.exists(path):
            continue
        html = open(path, "r", encoding="utf-8", errors="ignore").read()
        changed = False
        if 'id="pscl-master-portfolio-hub"' not in html:
            if "</main>" in html:
                html = html.replace("</main>", PORTFOLIO_HTML + "\n</main>", 1)
                changed = True
            elif "</body>" in html:
                html = html.replace("</body>", PORTFOLIO_HTML + "\n</body>", 1)
                changed = True
        if 'id="pscl-master-portfolio-ld"' not in html and "</head>" in html:
            html = html.replace("</head>", LD_TAG + "\n</head>", 1)
            changed = True
        if changed:
            open(path, "w", encoding="utf-8").write(html)
            updated += 1
        else:
            skipped += 1
    print(f"PSCL Portfolio Hardened: updated={updated}, skipped={skipped}")


if __name__ == "__main__":
    main()
