#!/usr/bin/env python3
"""
scripts/build_blue_ridge_ecosystem.py
Builds the dedicated Paranjape Blue Ridge Township, Hinjewadi Phase 1 entity hub
and all 7 internal cluster/floor-plan/amenity/master-layout pages with full
Google Search, Google Ads, MahaRERA, and AI/GEO compliance.
"""

import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANONICAL_ORIGIN = "https://www.paranjapetownship.com"

SHARED_CSS = """
  <style>
    :root{--brand:#4A0808;--gold:#D4AF37;--bg:#faf7f2;--ink:#1a1a1a;--muted:#555}
    *{box-sizing:border-box}
    body{margin:0;font-family:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:var(--bg);color:var(--ink);line-height:1.75}
    a{color:var(--brand)}
    .br-header{position:sticky;top:0;z-index:1000;background:linear-gradient(90deg,#4A0808 0%,#6B0D0D 50%,#4A0808 100%);border-bottom:2px solid var(--gold);padding:0.75rem 1.25rem;color:#fff}
    .br-header-inner{max-width:1200px;margin:0 auto;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:0.75rem}
    .br-brand{display:inline-flex;align-items:center;gap:10px;background:#fff;color:#4A0808;padding:6px 14px;border-radius:50px;border:1.5px solid var(--gold);text-decoration:none;font-weight:800;font-size:0.95rem}
    .br-nav{display:flex;flex-wrap:wrap;gap:0.85rem;align-items:center;font-size:0.88rem}
    .br-nav a{color:#fbf0ca;text-decoration:none;font-weight:600}
    .br-nav a:hover{color:#fff;text-decoration:underline}
    .br-cta{background:var(--gold);color:#0e0c14!important;padding:0.45rem 0.95rem;border-radius:50px;font-weight:800!important}
    main{max-width:1120px;margin:0 auto;padding:2rem 1.25rem 3rem}
    .br-hero{background:linear-gradient(135deg,#181524 0%,#3a0909 100%);color:#fff;border:1.5px solid var(--gold);border-radius:16px;padding:2.2rem 2rem;margin-bottom:2rem}
    .br-hero h1{color:#fff;font-family:'Playfair Display',Georgia,serif;font-size:clamp(1.75rem,3.2vw,2.6rem);line-height:1.2;margin:0.4rem 0 0.85rem}
    .br-pill{display:inline-block;background:rgba(212,175,55,0.18);border:1px solid var(--gold);color:#fbf0ca;padding:0.25rem 0.8rem;border-radius:50px;font-size:0.78rem;font-weight:700;letter-spacing:0.04em;text-transform:uppercase}
    .br-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1rem;margin:1.5rem 0}
    .br-card{background:#fff;border:1px solid #e2d9c5;border-radius:12px;padding:1.15rem 1.25rem;box-shadow:0 4px 14px rgba(0,0,0,0.04)}
    .br-card h3{margin-top:0;color:var(--brand);font-size:1.08rem}
    .br-stat{background:rgba(255,255,255,0.08);border:1px solid rgba(212,175,55,0.35);border-radius:10px;padding:0.85rem 1rem}
    .br-stat strong{display:block;color:var(--gold);font-size:1.15rem}
    table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #e2d9c5;margin:1.25rem 0;font-size:0.93rem}
    th{background:#4A0808;color:#fff;text-align:left;padding:11px 13px}
    td{padding:10px 13px;border-bottom:1px solid #eee}
    tr:nth-child(even) td{background:#fcf9f4}
    .br-section{background:#fff;border:1px solid #e2d9c5;border-radius:14px;padding:1.65rem 1.8rem;margin:1.75rem 0}
    .br-section h2{color:var(--brand);margin-top:0;font-family:'Playfair Display',Georgia,serif}
    .br-form-box{background:#181524;color:#fff;border:1.5px solid var(--gold);border-radius:14px;padding:1.75rem;margin:2rem 0}
    .br-form-box input,.br-form-box select{width:100%;padding:0.75rem 0.9rem;border-radius:8px;border:1px solid rgba(212,175,55,0.4);background:#231f33;color:#fff;margin-bottom:0.85rem;font-size:0.95rem}
    .br-form-box button{background:linear-gradient(135deg,#fff8dc 0%,#d4af37 50%,#996515 100%);color:#0e0c14;border:none;padding:0.85rem 1.5rem;border-radius:50px;font-weight:800;cursor:pointer;font-size:0.95rem;width:100%}
    .br-footer{background:#12101a;color:#cbd5e1;padding:2.2rem 1.25rem;margin-top:3rem;border-top:2px solid var(--gold);font-size:0.88rem}
    .br-footer-inner{max-width:1120px;margin:0 auto}
    .br-footer a{color:#fbf0ca;text-decoration:none}
    details{border:1px solid #e2d9c5;border-radius:8px;padding:0.85rem 1rem;margin-bottom:0.75rem;background:#fff}
    summary{font-weight:700;color:var(--brand);cursor:pointer}
  </style>
"""

CLUSTER_NAV_CARDS = """
<section class="br-section" id="blue-ridge-cluster-mesh">
  <h2>Paranjape Blue Ridge Township — Complete Internal Clusters &amp; Guides</h2>
  <p>Explore every registered phase, residential cluster, floor plan, amenity zone, and master layout inside the <strong>138-acre Paranjape Blue Ridge Township, Hinjewadi Phase 1</strong>:</p>
  <div class="br-grid">
    <a class="br-card" href="/paranjape-blue-ridge-hinjewadi/" style="text-decoration:none;color:inherit;">
      <h3>Blue Ridge Township Hub</h3>
      <p style="margin:0;font-size:0.9rem;color:#444;">138-Acre SEZ + Residential Master Overview, RERA Matrix &amp; Pricing (₹48 L* – ₹2.85 Cr*+).</p>
    </a>
    <a class="br-card" href="/paranjape-blue-ridge-hinjewadi/the-lofts/" style="text-decoration:none;color:inherit;">
      <h3>The Lofts (1 BHK &amp; Studio)</h3>
      <p style="margin:0;font-size:0.9rem;color:#444;">Compact 390–510 sq.ft high-ceiling lofts | ₹48 L* – ₹75 L* | MahaRERA: P52100000060.</p>
    </a>
    <a class="br-card" href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/" style="text-decoration:none;color:inherit;">
      <h3>The Ridges 41 (41-Storey Towers)</h3>
      <p style="margin:0;font-size:0.9rem;color:#444;">High-rise 2, 3 &amp; 4 BHK sky residences | ₹1.15 Cr* – ₹2.85 Cr*+ | MahaRERA: P52100055581.</p>
    </a>
    <a class="br-card" href="/paranjape-blue-ridge-hinjewadi/orion-towers/" style="text-decoration:none;color:inherit;">
      <h3>Orion (Towers 15, 16 &amp; 17)</h3>
      <p style="margin:0;font-size:0.9rem;color:#444;">Spacious 2 &amp; 3 BHK golf &amp; river-view apartments | ₹90 L* – ₹1.85 Cr* | MahaRERA: P52100021945.</p>
    </a>
    <a class="br-card" href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/" style="text-decoration:none;color:inherit;">
      <h3>Project C &amp; E (T18, T19, T24, T25)</h3>
      <p style="margin:0;font-size:0.9rem;color:#444;">2, 3 &amp; 4 BHK luxury towers | MahaRERA: P52100000054 &amp; P52100016328.</p>
    </a>
    <a class="br-card" href="/paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing/" style="text-decoration:none;color:inherit;">
      <h3>Floor Plans &amp; 2026 Price Sheet</h3>
      <p style="margin:0;font-size:0.9rem;color:#444;">Detailed RERA carpet areas (390 to 2,484+ sq.ft), layout specs &amp; cost breakdown.</p>
    </a>
    <a class="br-card" href="/paranjape-blue-ridge-hinjewadi/amenities-golf-club-school/" style="text-decoration:none;color:inherit;">
      <h3>Golf Course, Club &amp; ICSE School</h3>
      <p style="margin:0;font-size:0.9rem;color:#444;">9-Hole Golf Course, Mula River Boat Club, Clubhouse &amp; Blue Ridge Public School.</p>
    </a>
    <a class="br-card" href="/paranjape-blue-ridge-hinjewadi/master-layout-and-sez/" style="text-decoration:none;color:inherit;">
      <h3>138-Acre Master Layout &amp; IT SEZ</h3>
      <p style="margin:0;font-size:0.9rem;color:#444;">Zoning map, SEZ walk-to-work ecosystem, Hinjewadi Metro Line 3 &amp; Phase 1 access.</p>
    </a>
  </div>
  <p style="font-size:0.9rem;margin-bottom:0;">Comparing West Pune’s top two Paranjape mega-townships? Explore <a href="/paranjape-forest-trails-township-bhugaon-blogs/paranjape-forest-trails-vs-blue-ridge/">Paranjape Forest Trails (Bhugaon) vs. Paranjape Blue Ridge (Hinjewadi)</a> or visit the <a href="/">190-Acre Paranjape Forest Trails Portal</a>.</p>
</section>
"""

SHARED_SPECS_SECTION = """
<section class="br-section">
  <h2>Engineering Specifications &amp; Structural Standards Across Blue Ridge</h2>
  <p>Developed by <strong>Paranjape Schemes (Construction) Ltd</strong> across 138 contiguous acres in Hinjewadi Phase 1, every residential cluster at Blue Ridge adheres to high-rise seismic-compliant engineering and modern urban finishing standards:</p>
  <div class="br-grid">
    <div class="br-card">
      <h3>Structure &amp; Masonry</h3>
      <p style="margin:0;font-size:0.92rem;">Earthquake-resistant RCC / Mivan shear-wall high-rise construction (up to 31–41 storeys) engineered for Zone-III Pune seismic standards with weather-shield exterior acrylic texture paint.</p>
    </div>
    <div class="br-card">
      <h3>Flooring &amp; Finishes</h3>
      <p style="margin:0;font-size:0.92rem;">Large-format vitrified tiles across living, dining, and bedrooms; anti-skid ceramic flooring in balconies, dry utilities, and bathrooms; engineered wooden-finish laminated main entrance doors.</p>
    </div>
    <div class="br-card">
      <h3>Kitchen &amp; Bath Fittings</h3>
      <p style="margin:0;font-size:0.92rem;">Granite kitchen platform with stainless steel sink, dado tiling, water purifier &amp; exhaust provision, solar-heated water connection in master bath, and branded concealed CP &amp; sanitaryware.</p>
    </div>
    <div class="br-card">
      <h3>Safety, Power &amp; Smart Infra</h3>
      <p style="margin:0;font-size:0.92rem;">Video door phone &amp; intercom network, 24/7 CCTV perimeter security, high-speed stretcher &amp; passenger elevators, 100% DG backup for lifts/common areas, STP water recycling, and rainwater harvesting.</p>
    </div>
  </div>
  <h3 style="color:var(--brand);margin-top:1.4rem;">Hinjewadi Phase 1 Connectivity, Bank APF &amp; 2026 Buyer Checklist</h3>
  <p>Residents inside Paranjape Blue Ridge enjoy direct walk-to-work proximity to Blue Ridge IT SEZ campuses and rapid access to Pune Metro Line 3 (Hinjewadi–Shivajinagar), Mumbai–Pune Expressway (6–8 mins), Phoenix Mall of the Millennium (10 mins), and Manipal / Ruby Hall Clinic hospitals. Major scheduled banks including SBI, HDFC, ICICI, and Axis Bank provide fast-track home loan processing for MahaRERA-registered towers across the township.</p>
</section>
"""

ENQUIRY_FORM_SECTION = """
<section class="br-form-box" id="enquire-blue-ridge">
  <h2 style="color:#D4AF37;margin-top:0;">Request Paranjape Blue Ridge Floor Plans, Cost Sheet &amp; Site Visit</h2>
  <p style="color:#e2e8f0;margin-top:0;">Connect with the Authorized Sales Advisory Desk (+91 7744009295) for primary/resale availability, RERA verification, and guided Hinjewadi Phase 1 tours.</p>
  <form action="/api/lead-capture" method="POST">
    <input type="hidden" name="project" value="Paranjape Blue Ridge Hinjewadi"/>
    <label for="br-name" style="display:block;font-size:0.82rem;color:#fbf0ca;margin-bottom:0.25rem;">Full Name *</label>
    <input id="br-name" name="name" type="text" required placeholder="Enter your full name" autocomplete="name"/>
    <label for="br-phone" style="display:block;font-size:0.82rem;color:#fbf0ca;margin-bottom:0.25rem;">Mobile Number *</label>
    <input id="br-phone" name="phone" type="tel" required placeholder="+91 98XXXXXXXX" autocomplete="tel" inputmode="tel"/>
    <label for="br-cluster" style="display:block;font-size:0.82rem;color:#fbf0ca;margin-bottom:0.25rem;">Preferred Cluster / Configuration</label>
    <select id="br-cluster" name="interest">
      <option value="Blue Ridge - The Ridges 41 (2, 3, 4 BHK)">The Ridges 41 (2, 3 &amp; 4 BHK Sky Towers)</option>
      <option value="Blue Ridge - The Lofts (1 BHK / Studio)">The Lofts (1 BHK &amp; Studio Lofts)</option>
      <option value="Blue Ridge - Orion Towers 15-17 (2, 3 BHK)">Orion Towers 15, 16, 17 (2 &amp; 3 BHK)</option>
      <option value="Blue Ridge - Project C &amp; E Towers 18-25">Towers 18, 19, 24 &amp; 25 (2, 3 &amp; 4 BHK)</option>
      <option value="Blue Ridge - Floor Plans &amp; Cost Sheet">Complete Floor Plans &amp; 2026 Price Sheet</option>
    </select>
    <button type="submit">Request Verified Brochure &amp; Site Visit →</button>
    <p style="font-size:0.78rem;color:#cbd5e1;margin:0.75rem 0 0;">By submitting, you agree to our <a href="/privacy-policy/" style="color:#D4AF37;text-decoration:underline;">Privacy Policy</a> and authorize verified property updates via Call/WhatsApp. Direct Helpline: <a href="tel:+917744009295" style="color:#D4AF37;font-weight:700;">+91 7744009295</a>.</p>
  </form>
</section>
"""

PAGES = [
    {
        "slug": "paranjape-blue-ridge-hinjewadi",
        "title": "Paranjape Blue Ridge Township Hinjewadi Phase 1 | Clusters, Master Plan & 2026 Price",
        "meta_desc": "Paranjape Blue Ridge Township, Hinjewadi Phase 1 Pune (138 Acres). Explore The Lofts, The Ridges 41, Orion Towers, 9-Hole Golf Course, ICSE School, Floor Plans, MahaRERA & 2026 Prices.",
        "keywords": "Paranjape Blue Ridge, Blue Ridge Hinjewadi Phase 1, Blue Ridge Township Pune, The Ridges 41 Blue Ridge, The Lofts Blue Ridge, Orion Towers Blue Ridge, Blue Ridge 2 BHK 3 BHK 4 BHK price 2026, Blue Ridge MahaRERA, Paranjape Schemes Hinjewadi",
        "h1": "Paranjape Blue Ridge Township, Hinjewadi Phase 1 — 138-Acre SEZ &amp; Residential Ecosystem",
        "pill": "138-Acre Integrated Township • Hinjewadi Phase 1, Pune 411057",
        "hero_lead": "Developed by Paranjape Schemes (Construction) Ltd inside Rajiv Gandhi Infotech Park, Paranjape Blue Ridge combines walk-to-work IT SEZ campuses, high-rise residential clusters (up to 41 storeys), a 9-hole golf course, a Mula River boat club, and Blue Ridge Public School (ICSE).",
        "stats": [
            ("138 Acres", "Integrated Township Scale"),
            ("₹48 L* – ₹2.85 Cr*+", "1 BHK Lofts to 4/5 BHK Sky Homes"),
            ("9-Hole Golf &amp; SEZ", "Operational School, Club &amp; Marina"),
            ("Multi-Phase MahaRERA", "P52100055581 • P52100021945 • P52100000060")
        ],
        "body": """
<section class="br-section">
  <h2>Complete Paranjape Blue Ridge Cluster &amp; MahaRERA Registry (2026)</h2>
  <p>Because Paranjape Blue Ridge spans 138 acres across residential sectors, commercial SEZ zones, and waterfront recreational greens, MahaRERA registrations are issued cluster-by-cluster. Below is the complete verified registry of residential clusters inside the township:</p>
  <div style="overflow-x:auto;">
    <table>
      <thead>
        <tr>
          <th>Cluster / Phase Name</th>
          <th>Towers / Zone</th>
          <th>Configurations</th>
          <th>RERA Carpet Range</th>
          <th>Indicative 2026 Price*</th>
          <th>MahaRERA Registration</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/the-lofts/">Blue Ridge — The Lofts</a></strong></td>
          <td>Dedicated Loft Wing</td>
          <td>1 BHK &amp; Studio Lofts</td>
          <td>390 – 510 sq.ft</td>
          <td>₹48 L* – ₹75 L*</td>
          <td>P52100000060</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/orion-towers/">Orion at Blue Ridge</a></strong></td>
          <td>Towers 15, 16 &amp; 17</td>
          <td>2 &amp; 3 BHK Apartments</td>
          <td>741 – 1,331 sq.ft</td>
          <td>₹90 L* – ₹1.85 Cr*</td>
          <td>P52100021945</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/">Project C at Blue Ridge</a></strong></td>
          <td>Towers T18 &amp; T19</td>
          <td>2 &amp; 3 BHK River/Golf Flats</td>
          <td>850 – 1,350 sq.ft</td>
          <td>₹98 L* – ₹1.95 Cr*</td>
          <td>P52100000054</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/">Project E at Blue Ridge</a></strong></td>
          <td>Towers T24 &amp; T25</td>
          <td>2, 3 &amp; 4 BHK High-Rise</td>
          <td>920 – 2,150 sq.ft</td>
          <td>₹1.10 Cr* – ₹2.40 Cr*</td>
          <td>P52100016328</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/">The Ridges 41</a></strong></td>
          <td>41-Storey Sky Towers</td>
          <td>2, 3 &amp; 4 BHK Sky Homes</td>
          <td>880 – 2,484+ sq.ft</td>
          <td>₹1.15 Cr* – ₹2.85 Cr*+</td>
          <td>P52100055581</td>
        </tr>
        <tr>
          <td><strong>Luxury Waterfront Phases</strong></td>
          <td>Select Golf/River Towers</td>
          <td>3, 4 &amp; 5 BHK Sky Suites</td>
          <td>1,911 – 2,484+ sq.ft</td>
          <td>₹1.75 Cr* – ₹2.85 Cr*+</td>
          <td>P52100029952 / P52100027419</td>
        </tr>
      </tbody>
    </table>
  </div>
  <p style="font-size:0.84rem;color:#666;">*Prices marked with an asterisk are indicative starting estimates based on 2026 market/developer tranches and exclude stamp duty, registration, GST, floor rise, and PLC. Always verify tower-specific registration details on <a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener noreferrer">maharera.maharashtra.gov.in</a>.</p>
</section>

<section class="br-section">
  <h2>138-Acre Master Layout Architecture: Four Integrated Zones</h2>
  <p>Unlike standalone apartment complexes in Wakad or Baner, Paranjape Blue Ridge was master-planned as a complete walk-to-work urban township along the Mula River in Hinjewadi Phase 1:</p>
  <ul>
    <li><strong>Zone 1 — Blue Ridge Special Economic Zone (IT SEZ):</strong> Houses Grade-A commercial office towers hosting global IT/ITES employers (Accenture, Cognizant, Persistent, Cisco ecosystem), allowing residents to walk to work in 5 minutes with zero Hinjewadi traffic stress.</li>
    <li><strong>Zone 2 — Residential High-Rise &amp; Loft Clusters:</strong> 25+ residential towers spanning 1 BHK Lofts, 2 &amp; 3 BHK family apartments, and 4 &amp; 5 BHK luxury sky residences across Orion, Project C/E, and The Ridges 41.</li>
    <li><strong>Zone 3 — 9-Hole Golf Course &amp; Mula River Waterfront:</strong> Signature green lung featuring a 9-hole golf course, landscaped riverside promenade, boat club deck, and open jogging/cycling corridors.</li>
    <li><strong>Zone 4 — Education, Healthcare &amp; High-Street Retail:</strong> Operational <strong>Blue Ridge Public School (ICSE)</strong> inside the gates, daily convenience supermarkets, pharmacies, ATMs, cafes, and quick 5–10 minute connectivity to Ruby Hall Clinic Hinjewadi, Manipal Hospital, and Xion Mall.</li>
  </ul>
</section>

<section class="br-section">
  <h2>Hinjewadi Phase 1 Connectivity &amp; 2026 Rental Yield Advantage</h2>
  <p>Because Blue Ridge sits inside Hinjewadi Phase 1 alongside an operational IT SEZ and ICSE school, it commands Pune West’s strongest corporate rental occupancy (typically 3.8%–4.8% gross annual rental yield on 1 &amp; 2 BHK units, indicative and market-dependent):</p>
  <ul>
    <li><strong>Hinjewadi Phase 1 IT Campuses:</strong> 0 – 5 mins (Walkable / Internal Shuttle)</li>
    <li><strong>Pune Metro Line 3 (Hinjewadi – Shivajinagar):</strong> Immediate corridor access to Phase 1 stations</li>
    <li><strong>Mumbai–Pune Expressway &amp; Wakad Bridge:</strong> 6 – 8 mins</li>
    <li><strong>Phoenix Mall of the Millennium (Wakad):</strong> 10 mins | <strong>Baner High Street:</strong> 12–15 mins</li>
    <li><strong>Paranjape Forest Trails, Bhugaon (Sister Township):</strong> 20–25 mins via NH-48 / Chandani Chowk</li>
  </ul>
</section>
""",
        "faqs": [
            ("What are the MahaRERA numbers for Paranjape Blue Ridge Hinjewadi?", "Paranjape Blue Ridge is registered across multiple phase-wise MahaRERA IDs including The Ridges 41 (P52100055581), Orion Towers 15-17 (P52100021945), Project E Towers T24-T25 (P52100016328), Project C Towers T18-T19 (P52100000054), The Lofts (P52100000060), and luxury phases P52100029952 / P52100027419."),
            ("What configurations and prices are available at Blue Ridge Township?", "Configurations span 1 BHK & Studio Lofts (₹48 L*–₹75 L*), 2 BHK apartments (₹90 L*–₹1.25 Cr*), 3 BHK apartments (₹1.30 Cr*–₹2.00 Cr*), and 4 & 5 BHK sky residences (₹1.75 Cr*–₹2.85 Cr*+)."),
            ("Is there an operational school and golf course inside Blue Ridge?", "Yes. Blue Ridge Public School (ICSE curriculum), the 9-hole golf course, the Mula River boat club, and resident clubhouses are operational inside the 138-acre township.")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/the-lofts",
        "title": "Blue Ridge The Lofts Hinjewadi | 1 BHK & Studio Lofts | MahaRERA P52100000060",
        "meta_desc": "Paranjape Blue Ridge The Lofts in Hinjewadi Phase 1, Pune. Smart 1 BHK & Studio Lofts (390–510 sq.ft carpet) from ₹48 Lakhs*. MahaRERA P52100000060. High IT rental yield.",
        "keywords": "Blue Ridge The Lofts, The Lofts Hinjewadi, 1 BHK Blue Ridge Hinjewadi, studio apartment Hinjewadi Phase 1, P52100000060",
        "h1": "Blue Ridge — The Lofts, Hinjewadi Phase 1 (1 BHK &amp; Studio Lofts)",
        "pill": "MahaRERA: P52100000060 • High-Yield IT Rental Cluster",
        "hero_lead": "Designed specifically for young IT professionals, tech executives, and rental investors in Hinjewadi Phase 1, The Lofts at Paranjape Blue Ridge combines high-ceiling loft architecture with full-height windows and complete 138-acre township privileges.",
        "stats": [
            ("P52100000060", "MahaRERA Registration"),
            ("₹48 L* – ₹75 L*", "Indicative Price Range"),
            ("390 – 510 sq.ft", "RERA Carpet Area"),
            ("1 BHK / Studio", "High-Ceiling Loft Layouts")
        ],
        "body": """
<section class="br-section">
  <h2>The Lofts Architecture, Floor Plan Efficiency &amp; Investment Profile</h2>
  <p>Unlike cramped standalone 1 BHK units in Hinjewadi or Marunji, <strong>The Lofts at Paranjape Blue Ridge</strong> features contemporary loft-inspired spatial design with generous vertical volume, full-height glazing, and attached sit-out terraces.</p>
  <table>
    <thead><tr><th>Unit Type</th><th>Typical Carpet Area</th><th>Key Layout Features</th><th>Indicative 2026 Price*</th></tr></thead>
    <tbody>
      <tr><td><strong>Studio / Compact Loft</strong></td><td>390 – 440 sq.ft</td><td>Open living-sleeping studio, kitchenette, full-height window, attached bath</td><td>₹48 L* – ₹58 L*</td></tr>
      <tr><td><strong>1 BHK Signature Loft</strong></td><td>450 – 510+ sq.ft</td><td>Separate bedroom zone, smart living-dining area, utility balcony</td><td>₹58 L* – ₹75 L*</td></tr>
    </tbody>
  </table>
  <h3>Why IT Investors Target The Lofts inside Blue Ridge</h3>
  <ul>
    <li><strong>Zero-Commute Tenant Pool:</strong> Located within walking distance of Blue Ridge SEZ IT campuses and Hinjewadi Phase 1 corporate parks.</li>
    <li><strong>Township Security &amp; Lifestyle:</strong> Tenants enjoy gated security, clubhouse gyms, swimming pool, and retail convenience — commanding stronger occupancy than standalone buildings.</li>
    <li><strong>Alternative Entry Option in West Pune:</strong> Looking for a 1 BHK near Bavdhan &amp; Chandani Chowk instead of Hinjewadi? Compare with <a href="/paranjape-forest-trails-township-bhugaon-everglades/">Everglades II at Paranjape Forest Trails (from ₹48.50 L*)</a>.</li>
  </ul>
</section>
""",
        "faqs": [
            ("What is the MahaRERA number for Blue Ridge The Lofts?", "Blue Ridge The Lofts is registered under MahaRERA ID P52100000060."),
            ("What is the carpet area and price of 1 BHK at The Lofts?", "Carpet areas range from 390 to 510 sq.ft (with larger built-up/terrace variants), priced indicatively between ₹48 Lakhs* and ₹75 Lakhs* depending on floor and furnishing.")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/the-ridges-41",
        "title": "The Ridges 41 at Paranjape Blue Ridge Hinjewadi | 41-Storey Towers | P52100055581",
        "meta_desc": "The Ridges 41 at Paranjape Blue Ridge Hinjewadi Phase 1 — Iconic 41-storey towers offering 2, 3 & 4 BHK sky residences from ₹1.15 Cr*+. MahaRERA P52100055581.",
        "keywords": "The Ridges 41 Blue Ridge, Paranjape The Ridges 41 Hinjewadi, P52100055581, 41 storey tower Hinjewadi, 3 BHK 4 BHK Blue Ridge",
        "h1": "The Ridges 41 at Paranjape Blue Ridge — 41-Storey Sky Residences",
        "pill": "MahaRERA: P52100055581 • New High-Rise Expansion",
        "hero_lead": "Rising 41 storeys above the 138-acre Blue Ridge Township in Hinjewadi Phase 1, The Ridges 41 represents the newest vertical luxury expansion, offering panoramic golf course and Mula River vistas alongside elevated podium amenities.",
        "stats": [
            ("P52100055581", "MahaRERA Registration"),
            ("41 Storeys", "Iconic High-Rise Elevation"),
            ("2, 3 &amp; 4 BHK", "Sky Residences &amp; Decks"),
            ("₹1.15 Cr* – ₹2.85 Cr*+", "Indicative 2026 Price")
        ],
        "body": """
<section class="br-section">
  <h2>The Ridges 41 Floor Plans, Sky Views &amp; Configurations</h2>
  <p><strong>The Ridges 41</strong> introduces next-generation high-rise living inside an already mature, 138-acre operational township. Higher floors enjoy unobstructed views across the 9-hole golf course, Mula River corridor, and Sahyadri skyline.</p>
  <table>
    <thead><tr><th>Configuration</th><th>Indicative Carpet Area</th><th>Key Architectural Highlights</th><th>Indicative Price*</th></tr></thead>
    <tbody>
      <tr><td><strong>2 BHK Sky Residence</strong></td><td>880 – 1,027 sq.ft</td><td>Wide living-dining, deep balcony deck, modular kitchen utility</td><td>₹1.15 Cr* – ₹1.40 Cr*</td></tr>
      <tr><td><strong>3 BHK Panoramic Residence</strong></td><td>1,150 – 1,450 sq.ft</td><td>3-side open cross-ventilation, dual balconies, walk-in wardrobe space</td><td>₹1.55 Cr* – ₹2.05 Cr*</td></tr>
      <tr><td><strong>4 BHK Ultra-Luxury Suite</strong></td><td>1,900 – 2,484+ sq.ft</td><td>Expansive family lounge, panoramic golf/river deck, premium lobby</td><td>₹2.35 Cr* – ₹2.85 Cr*+</td></tr>
    </tbody>
  </table>
  <p>Because The Ridges 41 sits inside Blue Ridge, homeowners receive day-one access to the operational <strong>Blue Ridge Public School (ICSE)</strong>, SEZ commercial hub, golf greens, and waterfront club.</p>
</section>
""",
        "faqs": [
            ("What is the MahaRERA number for The Ridges 41 at Blue Ridge?", "The Ridges 41 is registered under MahaRERA ID P52100055581."),
            ("How tall are the towers at The Ridges 41?", "The Ridges 41 features 41-storey high-rise residential towers offering 2, 3, and 4 BHK sky residences inside Hinjewadi Phase 1.")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/orion-towers",
        "title": "Blue Ridge Orion Towers 15, 16 & 17 Hinjewadi | 2 & 3 BHK | P52100021945",
        "meta_desc": "Orion at Paranjape Blue Ridge (Towers 15, 16, 17) in Hinjewadi Phase 1, Pune. 2 & 3 BHK apartments (741–1,331 sq.ft carpet) from ₹90 Lakhs*. MahaRERA P52100021945.",
        "keywords": "Blue Ridge Orion, Blue Ridge Towers 15 16 17, P52100021945, 2 BHK 3 BHK Blue Ridge Hinjewadi",
        "h1": "Orion at Paranjape Blue Ridge — Towers 15, 16 &amp; 17 (Hinjewadi Phase 1)",
        "pill": "MahaRERA: P52100021945 • Established Residential Cluster",
        "hero_lead": "Comprising Towers 15, 16, and 17 within the Blue Ridge township grid (developed via Nova Developers Pvt Ltd in the Blue Ridge ecosystem), Orion delivers spacious 2 & 3 BHK family apartments adjacent to central landscaped greens.",
        "stats": [
            ("P52100021945", "MahaRERA Registration"),
            ("Towers 15, 16 &amp; 17", "High-Rise Residential Wing"),
            ("741 – 1,331 sq.ft", "2 &amp; 3 BHK Carpet Range"),
            ("₹90 L* – ₹1.85 Cr*", "Indicative Market Value")
        ],
        "body": """
<section class="br-section">
  <h2>Orion (Towers 15, 16 &amp; 17) Specifications &amp; Unit Breakdown</h2>
  <p>Towers 15, 16, and 17 form one of the most sought-after family residential pockets inside Paranjape Blue Ridge, prized for balanced carpet sizes, bright natural daylight, and immediate walkability to the township school and clubhouse.</p>
  <table>
    <thead><tr><th>Configuration</th><th>RERA Carpet Range</th><th>Bathrooms &amp; Balconies</th><th>Indicative 2026 Price*</th></tr></thead>
    <tbody>
      <tr><td><strong>2 BHK Family Apartment</strong></td><td>741 – 980 sq.ft</td><td>2 Bathrooms + 1–2 Balconies + Utility</td><td>₹90 L* – ₹1.22 Cr*</td></tr>
      <tr><td><strong>3 BHK Corner Apartment</strong></td><td>1,107 – 1,331 sq.ft</td><td>3 Bathrooms + Wide Living Deck + Utility</td><td>₹1.35 Cr* – ₹1.85 Cr*</td></tr>
    </tbody>
  </table>
</section>
""",
        "faqs": [
            ("Which towers belong to Orion at Blue Ridge?", "Orion comprises Towers 15, 16, and 17 within Paranjape Blue Ridge Township, Hinjewadi Phase 1, registered under MahaRERA P52100021945."),
            ("What sizes are available in Blue Ridge Orion?", "Orion offers 2 BHK apartments (approx. 741–980 sq.ft carpet) and 3 BHK apartments (approx. 1,107–1,331 sq.ft carpet).")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/towers-18-19-24-25",
        "title": "Blue Ridge Project C & E (Towers 18, 19, 24, 25) | P52100000054 & P52100016328",
        "meta_desc": "Explore Project C (Towers T18, T19 - P52100000054) and Project E (Towers T24, T25 - P52100016328) at Paranjape Blue Ridge Hinjewadi Phase 1. 2, 3 & 4 BHK golf-view residences.",
        "keywords": "Blue Ridge Project C, Blue Ridge Project E, Blue Ridge Tower 18 19 24 25, P52100000054, P52100016328",
        "h1": "Blue Ridge Project C &amp; Project E — Towers T18, T19, T24 &amp; T25",
        "pill": "MahaRERA: P52100000054 (Project C) • P52100016328 (Project E)",
        "hero_lead": "Project C (Towers T18 & T19) and Project E (Towers T24 & T25) anchor the mid-to-luxury high-rise residential spine of Paranjape Blue Ridge, offering 2, 3, and 4 BHK apartments with golf-course and riverfront orientations.",
        "stats": [
            ("P52100000054", "Project C (Towers T18 &amp; T19)"),
            ("P52100016328", "Project E (Towers T24 &amp; T25)"),
            ("2, 3 &amp; 4 BHK", "850 – 2,150 sq.ft Carpet"),
            ("₹98 L* – ₹2.40 Cr*", "Indicative 2026 Value")
        ],
        "body": """
<section class="br-section">
  <h2>Tower-Wise Breakdown: Project C (T18–T19) &amp; Project E (T24–T25)</h2>
  <table>
    <thead><tr><th>Registered Phase</th><th>Towers</th><th>MahaRERA ID</th><th>Typologies &amp; Carpet Range</th><th>Indicative 2026 Price*</th></tr></thead>
    <tbody>
      <tr><td><strong>Blue Ridge Project C</strong></td><td>Towers T18 &amp; T19</td><td>P52100000054</td><td>2 &amp; 3 BHK (850 – 1,350 sq.ft)</td><td>₹98 L* – ₹1.95 Cr*</td></tr>
      <tr><td><strong>Blue Ridge Project E</strong></td><td>Towers T24 &amp; T25</td><td>P52100016328</td><td>2, 3 &amp; 4 BHK (920 – 2,150 sq.ft)</td><td>₹1.10 Cr* – ₹2.40 Cr*</td></tr>
    </tbody>
  </table>
  <p>Residents in Towers 18, 19, 24, and 25 benefit from multi-level podium parking, high-speed elevators, direct access to landscaped podium gardens, and proximity to the golf course and boat club.</p>
</section>
""",
        "faqs": [
            ("What are the MahaRERA IDs for Towers 18, 19, 24, and 25 at Blue Ridge?", "Towers T18 and T19 are registered under Project C (P52100000054), while Towers T24 and T25 are registered under Project E (P52100016328).")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing",
        "title": "Paranjape Blue Ridge Floor Plans & 2026 Price List | 1, 2, 3, 4 & 5 BHK",
        "meta_desc": "Complete 2026 floor plans, RERA carpet area matrix (390 to 2,484+ sq.ft), and starting price guide (₹48 L* to ₹2.85 Cr*+) for Paranjape Blue Ridge Township, Hinjewadi.",
        "keywords": "Paranjape Blue Ridge floor plan, Blue Ridge Hinjewadi price list 2026, Blue Ridge 2 BHK carpet area, Blue Ridge 3 BHK 4 BHK price",
        "h1": "Paranjape Blue Ridge — Complete 2026 Floor Plans &amp; Price Sheet",
        "pill": "1 BHK Lofts to 5 BHK Sky Suites • Hinjewadi Phase 1",
        "hero_lead": "Compare RERA carpet areas, room dimensions, balcony configurations, and indicative 2026 pricing across every typology inside the 138-acre Paranjape Blue Ridge Township.",
        "stats": [
            ("₹48 L* – ₹75 L*", "1 BHK &amp; Studio Lofts (390–510 sq.ft)"),
            ("₹90 L* – ₹1.25 Cr*", "2 BHK Apartments (741–1,027 sq.ft)"),
            ("₹1.30 Cr* – ₹2.00 Cr*", "3 BHK Residences (1,107–1,450 sq.ft)"),
            ("₹1.75 Cr* – ₹2.85 Cr*+", "4 &amp; 5 BHK Sky Homes (1,911–2,484+ sq.ft)")
        ],
        "body": """
<section class="br-section">
  <h2>Typology-Wise Carpet Area &amp; Layout Architecture (2026)</h2>
  <table>
    <thead><tr><th>Typology</th><th>RERA Carpet Area</th><th>Indicative 2026 Price*</th><th>Layout &amp; Orientation Highlights</th></tr></thead>
    <tbody>
      <tr><td><strong>1 BHK / Studio (The Lofts)</strong></td><td>390 – 510 sq.ft</td><td>₹48 L* – ₹75 L*</td><td>High-ceiling loft volume, full-height window, kitchenette &amp; sit-out terrace</td></tr>
      <tr><td><strong>2 BHK Residence</strong></td><td>741 – 1,027 sq.ft</td><td>₹90 L* – ₹1.25 Cr*</td><td>2 bedrooms, 2 bathrooms, central living/dining, utility kitchen &amp; 1–2 balconies</td></tr>
      <tr><td><strong>3 BHK Family Residence</strong></td><td>1,107 – 1,450 sq.ft</td><td>₹1.30 Cr* – ₹2.00 Cr*</td><td>3 bedrooms, 2–3 bathrooms, 3-side open ventilation, wide balcony decks</td></tr>
      <tr><td><strong>4 &amp; 5 BHK Sky Suite / Duplex</strong></td><td>1,911 – 2,484+ sq.ft</td><td>₹1.75 Cr* – ₹2.85 Cr*+</td><td>Double-height lobbies in elite towers, walk-in wardrobes, golf &amp; river views</td></tr>
    </tbody>
  </table>
  <p>*Indicative pricing subject to tower, floor rise, view PLC (golf/river-facing), and primary vs. resale inventory. For unit-specific floor plan PDFs and cost sheets, call <a href="tel:+917744009295">+91 7744009295</a>.</p>
</section>
""",
        "faqs": [
            ("What is the starting price of a 2 BHK and 3 BHK in Paranjape Blue Ridge?", "Indicative 2026 pricing starts around ₹90 Lakhs*–₹1.25 Cr* for 2 BHK apartments (741–1,027 sq.ft carpet) and ₹1.30 Cr*–₹2.00 Cr* for 3 BHK residences (1,107–1,450 sq.ft carpet).")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/amenities-golf-club-school",
        "title": "Blue Ridge Hinjewadi Amenities | 9-Hole Golf Course, Boat Club & ICSE School",
        "meta_desc": "Explore Paranjape Blue Ridge's operational lifestyle ecosystem in Hinjewadi Phase 1: 9-Hole Golf Course, Mula River Boat Club, Swimming Pools, Tennis Courts & Blue Ridge Public School (ICSE).",
        "keywords": "Blue Ridge Golf Course Hinjewadi, Blue Ridge Public School ICSE, Blue Ridge Boat Club, Paranjape Blue Ridge amenities",
        "h1": "Paranjape Blue Ridge Amenities — 9-Hole Golf Course, Boat Club &amp; ICSE School",
        "pill": "Operational 138-Acre Lifestyle &amp; Education Hub",
        "hero_lead": "Beyond residential towers, Paranjape Blue Ridge delivers one of Pune’s richest operational township amenity portfolios—anchored by a 9-hole golf course, riverside boat club, multi-sport courts, and an on-campus ICSE school.",
        "stats": [
            ("9-Hole Golf Course", "Lush Signature Greens"),
            ("Blue Ridge Public School", "Operational ICSE Campus"),
            ("Mula River Boat Club", "Waterfront Promenade &amp; Deck"),
            ("Clubhouses &amp; Sports", "Pools, Gym, Tennis &amp; Squash")
        ],
        "body": """
<section class="br-section">
  <h2>Complete Operational Amenity Matrix at Blue Ridge</h2>
  <ul>
    <li><strong>9-Hole Golf Course &amp; Putting Greens:</strong> Rare in-township golf course offering serene morning views and active recreation steps from your tower lobby.</li>
    <li><strong>Blue Ridge Public School (ICSE):</strong> Walk-to-school K-12 campus inside the gated township, eliminating daily highway bus commutes for families.</li>
    <li><strong>Clubhouses &amp; Aquatic Zone:</strong> Expansive resident clubhouses, main swimming pool, kids' splash pool, steam/sauna, multipurpose banquet hall, and indoor games lounge.</li>
    <li><strong>Outdoor Sports &amp; Waterfront:</strong> Floodlit tennis &amp; basketball courts, badminton, cricket practice nets, riverside jogging/cycling tracks, and the Mula River boat club promenade.</li>
  </ul>
</section>
""",
        "faqs": [
            ("Is Blue Ridge Public School inside Paranjape Blue Ridge Township?", "Yes. Blue Ridge Public School (ICSE affiliated) operates directly inside the 138-acre Blue Ridge Township in Hinjewadi Phase 1.")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/master-layout-and-sez",
        "title": "Paranjape Blue Ridge 138-Acre Master Layout Plan & IT SEZ | Hinjewadi Phase 1",
        "meta_desc": "Detailed 138-acre Master Layout Plan of Paranjape Blue Ridge, Hinjewadi Phase 1. Explore residential tower zoning, Blue Ridge IT SEZ, golf course, school, and Pune Metro Line 3 access.",
        "keywords": "Paranjape Blue Ridge master plan, Blue Ridge layout plan Hinjewadi, Blue Ridge SEZ IT Park, Hinjewadi Phase 1 township map",
        "h1": "Paranjape Blue Ridge 138-Acre Master Layout Plan &amp; IT SEZ Ecosystem",
        "pill": "Master-Planned Walk-to-Work Urban Blueprint • Hinjewadi Phase 1",
        "hero_lead": "Understand how Paranjape Schemes engineered 138 acres along the Mula River into a self-contained walk-to-work ecosystem—separating high-rise residential privacy from the bustling Blue Ridge IT SEZ commercial zone.",
        "stats": [
            ("138 Contiguous Acres", "Master-Planned Zoning"),
            ("Blue Ridge IT SEZ", "Grade-A Corporate Campuses"),
            ("Mula Riverfront Edge", "Green Buffer &amp; Golf Belt"),
            ("Metro Line 3 Corridor", "Hinjewadi – Shivajinagar Link")
        ],
        "body": """
<section class="br-section">
  <h2>Master Plan Zoning &amp; Traffic-Separated Circulation</h2>
  <p>The Blue Ridge master layout separates commercial SEZ commuter traffic from internal residential avenues while preserving the northern Mula Riverfront edge for the 9-hole golf course and landscaped parks:</p>
  <ul>
    <li><strong>Commercial &amp; IT SEZ Spine:</strong> Positioned near the main Hinjewadi Phase 1 arterial entry for seamless corporate commute and visitor parking.</li>
    <li><strong>Central Residential Clusters:</strong> Towers T1–T25, The Lofts, Orion, Project C/E, and The Ridges 41 sit around internal podium greens with multi-tier security gates.</li>
    <li><strong>Green &amp; Waterfront Belt:</strong> The 9-hole golf course and boat club occupy the scenic riverfront perimeter, ensuring permanent open views for golf-facing towers.</li>
    <li><strong>Civic &amp; Educational Core:</strong> Blue Ridge Public School (ICSE), retail plaza, and medical/convenience outlets sit centrally for safe pedestrian access.</li>
  </ul>
</section>
""",
        "faqs": [
            ("What is the total land area of Paranjape Blue Ridge master plan?", "Paranjape Blue Ridge spans approximately 138 contiguous acres in Hinjewadi Phase 1, Pune, integrating residential towers, an IT SEZ, a 9-hole golf course, and an ICSE school.")
        ]
    }
]

def build_page(page):
    slug = page["slug"]
    url = f"{CANONICAL_ORIGIN}/{slug}/"
    is_hub = (slug == "paranjape-blue-ridge-hinjewadi")

    crumbs = [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{CANONICAL_ORIGIN}/"},
        {"@type": "ListItem", "position": 2, "name": "Paranjape Blue Ridge Hinjewadi", "item": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/"}
    ]
    if not is_hub:
        crumbs.append({"@type": "ListItem", "position": 3, "name": page["h1"].replace("&amp;", "&"), "item": url})

    faq_entities = [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}
        }
        for q, a in page["faqs"]
    ]

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "BreadcrumbList", "itemListElement": crumbs},
            {
                "@type": "RealEstateProject",
                "@id": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/#blueridge",
                "name": "Paranjape Blue Ridge Township, Hinjewadi",
                "url": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/",
                "description": "138-acre integrated SEZ and residential township in Hinjewadi Phase 1, Pune by Paranjape Schemes (Construction) Ltd featuring 1 BHK Lofts, 2–5 BHK apartments, 9-hole golf course, boat club, and Blue Ridge Public School.",
                "brand": {"@type": "Brand", "name": "Paranjape Schemes (Construction) Ltd"},
                "address": {
                    "@type": "PostalAddress",
                    "streetAddress": "Rajiv Gandhi Infotech Park, Hinjewadi Phase 1",
                    "addressLocality": "Pune",
                    "addressRegion": "MH",
                    "postalCode": "411057",
                    "addressCountry": "IN"
                },
                "geo": {"@type": "GeoCoordinates", "latitude": 18.5877, "longitude": 73.7393},
                "containsPlace": [
                    {"@type": "Place", "name": "Blue Ridge The Lofts", "url": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/the-lofts/"},
                    {"@type": "Place", "name": "The Ridges 41 at Blue Ridge", "url": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/the-ridges-41/"},
                    {"@type": "Place", "name": "Orion Towers 15-17 at Blue Ridge", "url": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/orion-towers/"},
                    {"@type": "Place", "name": "Blue Ridge Project C & E (T18, T19, T24, T25)", "url": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/"},
                    {"@type": "Place", "name": "Blue Ridge 9-Hole Golf Course & Boat Club", "url": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/amenities-golf-club-school/"}
                ]
            },
            {
                "@type": "Product",
                "name": page["h1"].replace("&amp;", "&"),
                "description": page["meta_desc"],
                "brand": {"@type": "Brand", "name": "Paranjape Schemes (Construction) Ltd"},
                "offers": {
                    "@type": "AggregateOffer",
                    "priceCurrency": "INR",
                    "lowPrice": "4800000",
                    "highPrice": "28500000",
                    "offerCount": "6",
                    "availability": "https://schema.org/InStock"
                }
            },
            {"@type": "FAQPage", "mainEntity": faq_entities}
        ]
    }

    stats_html = "\n".join(
        f'      <div class="br-stat"><strong>{k}</strong><span>{v}</span></div>'
        for k, v in page["stats"]
    )
    faq_html = "\n".join(
        f'  <details><summary>{q}</summary><p style="margin:0.5rem 0 0;">{a}</p></details>'
        for q, a in page["faqs"]
    )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="google-site-verification" content="fA009Y6RAvi_yacg8Lw7JJu5uvAGR5po2RIUH8VcuvE">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
  <meta name="googlebot" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
  <meta name="bingbot" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
  <title>{page['title']}</title>
  <meta name="description" content="{page['meta_desc']}">
  <meta name="keywords" content="{page['keywords']}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Paranjape Forest Trails">
  <meta name="application-name" content="Paranjape Forest Trails">
  <meta property="og:title" content="{page['title']}">
  <meta property="og:description" content="{page['meta_desc']}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{CANONICAL_ORIGIN}/images/hero-township.webp">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{page['title']}">
  <meta name="twitter:description" content="{page['meta_desc']}">
  <meta name="twitter:image" content="{CANONICAL_ORIGIN}/images/hero-township.webp">
  <meta name="geo.region" content="IN-MH">
  <meta name="geo.placename" content="Hinjewadi Phase 1, Pune, Maharashtra">
  <meta name="geo.position" content="18.5877;73.7393">
  <meta name="ICBM" content="18.5877, 73.7393">
  <meta name="theme-color" content="#4A0808">
  <link rel="icon" type="image/png" href="/assets/branding/favicon.png">
  <link rel="apple-touch-icon" href="/assets/branding/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
  <link rel="preload" as="style" href="/style.min.css?v=2026.08.24.10">
  <link rel="stylesheet" href="/style.min.css?v=2026.08.24.10">
  <link rel="alternate" type="application/rss+xml" title="Paranjape Forest Trails RSS Feed" href="{CANONICAL_ORIGIN}/rss.xml">
  <link rel="alternate" type="application/feed+json" title="Paranjape Forest Trails JSON Feed" href="{CANONICAL_ORIGIN}/feed.json">
  <link rel="sitemap" type="application/xml" title="Paranjape Forest Trails Master Sitemap" href="{CANONICAL_ORIGIN}/sitemap.xml">
  <link rel="alternate" type="text/markdown" title="Paranjape Forest Trails LLMs Grounding" href="{CANONICAL_ORIGIN}/llms.txt">
  <link rel="alternate" type="application/json" title="Paranjape Forest Trails AI Fact Sheet" href="{CANONICAL_ORIGIN}/ai-facts.json">
  <link rel="service-desc" type="application/json" title="Paranjape Forest Trails OpenAPI 3.1" href="{CANONICAL_ORIGIN}/openapi.json">
  <link rel="alternate" type="application/json" title="Paranjape Forest Trails A2A Agent" href="{CANONICAL_ORIGIN}/.well-known/agent.json">
  <script async src="https://www.googletagmanager.com/gtag/js?id=AW-17430583486"></script>
  <script>
    window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
    gtag('consent','default',{{'ad_storage':'granted','analytics_storage':'granted','ad_user_data':'granted','ad_personalization':'granted','wait_for_update':500}});
    gtag('js',new Date());gtag('config','AW-17430583486');
  </script>
  <script type="application/ld+json">
{json.dumps(schema, indent=2, ensure_ascii=False)}
  </script>
{SHARED_CSS}
</head>
<body>
<header class="br-header">
  <div class="br-header-inner">
    <a class="br-brand" href="/paranjape-blue-ridge-hinjewadi/">
      <img src="/assets/branding/paranjape-corporate-logo.webp" alt="Paranjape Schemes Corporate Brand Logo - Premier Real Estate Developer in Pune with 35+ Year Legacy" width="90" height="24" style="height:22px;width:auto;">
      <span>Blue Ridge • Hinjewadi</span>
    </a>
    <nav class="br-nav" aria-label="Blue Ridge Township Navigation">
      <a href="/">Forest Trails Hub</a>
      <a href="/paranjape-blue-ridge-hinjewadi/">Blue Ridge Hub</a>
      <a href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/">The Ridges 41</a>
      <a href="/paranjape-blue-ridge-hinjewadi/the-lofts/">The Lofts</a>
      <a href="/paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing/">Floor Plans &amp; Price</a>
      <a href="/paranjape-blue-ridge-hinjewadi/amenities-golf-club-school/">Golf &amp; Amenities</a>
      <a class="br-cta" href="#enquire-blue-ridge">Enquire Now</a>
    </nav>
  </div>
</header>

<main id="main-content">
  <p style="font-size:0.86rem;color:#555;margin-top:0;"><a href="/">Home</a> &rsaquo; <a href="/paranjape-blue-ridge-hinjewadi/">Paranjape Blue Ridge Hinjewadi</a>{'' if is_hub else ' &rsaquo; ' + page['h1']}</p>

  <section class="br-hero">
    <span class="br-pill">{page['pill']}</span>
    <h1>{page['h1']}</h1>
    <p style="color:#e2e8f0;font-size:1.03rem;max-width:860px;margin:0 0 1.25rem;">{page['hero_lead']}</p>
    <div style="margin-bottom:1.25rem;">
      <img src="/images/hero-township.webp" alt="Paranjape Blue Ridge 138-Acre Integrated Township and Golf Course View in Hinjewadi Phase 1 Pune" width="1200" height="630" style="width:100%;max-height:360px;object-fit:cover;border-radius:10px;border:1px solid rgba(212,175,55,0.4);">
    </div>
    <div class="br-grid" style="margin:0;">
{stats_html}
    </div>
  </section>

{page['body']}
{SHARED_SPECS_SECTION}
{CLUSTER_NAV_CARDS}

  <section class="br-section">
    <h2>Frequently Asked Questions — Paranjape Blue Ridge Hinjewadi</h2>
{faq_html}
  </section>

{ENQUIRY_FORM_SECTION}
</main>

<footer class="br-footer">
  <div class="br-footer-inner">
    <p style="margin:0 0 0.6rem;"><strong>Paranjape Blue Ridge Township — Hinjewadi Phase 1, Pune 411057</strong> | Developed by Paranjape Schemes (Construction) Ltd | Direct Advisory: <a href="tel:+917744009295">+91 7744009295</a></p>
    <p style="margin:0 0 0.6rem;">MahaRERA Registrations: P52100055581 (The Ridges 41), P52100021945 (Orion T15–T17), P52100000054 (Project C T18–T19), P52100016328 (Project E T24–T25), P52100000060 (The Lofts), P52100029952, P52100027419. Verify on <a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener noreferrer">maharera.maharashtra.gov.in</a>. Authorized Channel Partner Reg: A031262401295.</p>
    <p style="margin:0;">*Disclaimer: All prices marked with * are indicative starting figures subject to unit availability, floor rise, PLC, and statutory taxes. &bull; <a href="/privacy-policy/">Privacy Policy</a> &bull; <a href="/terms-of-use/">Terms of Use</a> &bull; <a href="/">Paranjape Forest Trails Bhugaon</a></p>
  </div>
</footer>
</body>
</html>
"""
    out_dir = os.path.join(BASE_DIR, slug)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "index.html")
    with open(out_path, "w", encoding="utf-8") as fp:
        fp.write(html)
    print(f"Built {out_path}")

def main():
    for page in PAGES:
        build_page(page)
    print(f"Successfully built {len(PAGES)} Paranjape Blue Ridge Township pages.")

if __name__ == "__main__":
    main()
