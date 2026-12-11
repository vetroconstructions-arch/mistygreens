#!/usr/bin/env python3
"""
scripts/expand_forest_trails_clusters.py
Expands and hardens the entire Paranjape Forest Trails, Bhugaon ecosystem
and all internal enclave/amenity clusters with deep architectural specs,
MahaRERA verification tables, lifestyle infrastructure matrices, and
bidirectional hub-and-spoke internal cluster mesh links.
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CLUSTER_SPECS = {
    'misty-greens': {
        'title': 'Misty Greens — Collector-Sanctioned NA Bungalow Plots',
        'rera': 'P52100053834',
        'price': '₹1.23 Cr*',
        'typology': 'Freehold NA Bungalow Plots (2,000 – 5,500+ sq.ft)',
        'status': 'Ready Infrastructure & Demarcated Plots',
        'highlights': [
            'Independent 7/12 (Saat Baara) extract for every individual plot owner with Collector NA Sanction under MLRC Section 44.',
            'Plug-and-play underground infrastructure: MSEDCL power cabling, dual water supply (drinking + treated landscaping), stormwater drains, and wide concretized internal roads.',
            'Freedom to design your custom multi-generational bungalow or weekend villa within sanctioned PMRDA FSI norms.',
            'Elevated Sahyadri foothill topography with permanent green-zone views and 24/7 gated township security.'
        ]
    },
    'rivolo': {
        'title': 'The Rivolo — 4 & 5 BHK Custom Luxury Forest Villas',
        'rera': 'P52100031560',
        'price': '₹3.89 Cr*',
        'typology': '4 & 5 BHK Independent Luxury Forest Villas (3,200 – 5,000+ sq.ft)',
        'status': 'Select Ready & Under-Construction Bespoke Villas',
        'highlights': [
            'Low-density hillside villa enclave overlooking natural valley contours and dense Sahyadri tree canopies.',
            'Double-height living spaces, expansive wrap-around wooden decks, private landscaped lawns, and dedicated staff quarters.',
            'Vastu-aligned layouts with natural cross-ventilation, solar water heating provisions, and private covered car bays.',
            'Direct privileged access to The Cliff Club, Equestrian Academy, and private forest walking trails.'
        ]
    },
    'cove': {
        'title': 'The Cove — 4 BHK Luxury Duet Villas & Twin Bungalows',
        'rera': 'P52100048536',
        'price': '₹2.85 Cr*',
        'typology': '4 BHK Duet Villas / Twin Bungalows (85 Exclusive Units across 9 Acres)',
        'status': 'Under Construction — Fast-Track Progress',
        'highlights': [
            '85 boutique twin bungalows thoughtfully master-planned over 9 acres for maximum privacy and low-density living.',
            'Ground + 2 architectural elevation featuring private front & rear gardens, expansive terrace decks, and internal elevator provisions.',
            'Ideal upgrade for Kothrud, Bavdhan, and Baner families seeking independent bungalow living inside a secure 190-acre gated ecosystem.',
            'Minutes from the operational SSRVM ICSE School and 7 minutes from Chandani Chowk multi-level flyover.'
        ]
    },
    'canopy': {
        'title': 'The Canopy — 2 & 3 BHK Forest-Facing High-Rise Apartments',
        'rera': 'P52100079518',
        'price': '₹89.00 L*',
        'typology': '2 & 3 BHK Nature Apartments (740 – 1,240 sq.ft RERA Carpet)',
        'status': 'Active Construction — Prime Forest-Facing Inventory',
        'highlights': [
            'High-rise towers engineered so every residence captures uninterrupted Sahyadri hill or central forest greens.',
            'Zero-wastage RERA carpet planning with wide sit-out balconies, modular kitchen utility zones, and branded CP/sanitary fittings.',
            'Dedicated podium recreation zones, senior-friendly walkways, EV charging points, and multi-tier access control.',
            'Strong rental and end-user demand from Hinjewadi IT Park, Baner, and Kothrud professionals.'
        ]
    },
    'highgardens': {
        'title': 'The Highgardens — 2 & 3 BHK Terrace Garden Residences',
        'rera': 'P52100027119 / P52100053310',
        'price': '₹89.00 L*',
        'typology': '2 & 3 BHK Terrace Apartments with Private Sun-Decks',
        'status': 'Ready & Nearing-Possession Clusters',
        'highlights': [
            'Signature stepped terrace architecture blending apartment convenience with private outdoor garden decks.',
            'Panoramic 270-degree views of the Bhugaon valley, reserved biodiversity hills, and township greens.',
            'Immediate proximity to The Cliff Club lifestyle hub and daily convenience retail arcade.'
        ]
    },
    'everglades': {
        'title': 'Everglades II — 1 & 2 BHK PRO Smart Nature Homes',
        'rera': 'P52100033852',
        'price': '₹48.50 L*',
        'typology': '1 & 2 BHK Smart Nature Homes (420 – 680 sq.ft RERA Carpet)',
        'status': 'High-Velocity Entry Enclave',
        'highlights': [
            'Most accessible entry point into Paranjape’s 190-acre integrated forest township in West Pune.',
            'Smart space-optimized layouts ideal for first-time homebuyers, young IT couples, and high-yield rental investors.',
            'Full access to township-wide 40,000+ sq.ft clubhouse, sports courts, and 24/7 gated security.'
        ]
    },
    'athashri': {
        'title': 'Athashri Senior Living — Age-Friendly Independent & Assisted Homes',
        'rera': 'P52100077686',
        'price': '₹83.00 L*',
        'typology': '2 & 3 BHK Senior Citizen Homes (680 – 1,150 sq.ft)',
        'status': 'Operational Community & New Phase Inventory',
        'highlights': [
            'India’s pioneering senior living ecosystem by Paranjape Schemes, backed by 20+ years of specialized geriatric care experience.',
            'Age-friendly engineering: anti-skid vitrified flooring, bathroom grab-rails, emergency panic-button network, and wheelchair-friendly ramps.',
            '24/7 on-call medical concierge, central community dining hall, wellness center, library, and vibrant social calendar.',
            'Multi-generational advantage: parents live independently in Athashri while children/grandchildren reside in nearby villas or apartments within the same 190-acre township.'
        ]
    },
    'swaniketan': {
        'title': 'Swaniketan — Specialized Assisted Senior Living Residences',
        'rera': 'P52100052124',
        'price': '₹83.00 L*+',
        'typology': 'Assisted Living Senior Suites & Care Residences',
        'status': 'Operational Assisted Care Wing',
        'highlights': [
            'Dedicated assisted living care for seniors requiring daily nursing support, physiotherapy, and customized nutrition.',
            'Round-the-clock trained care attendants, regular vitals monitoring, and tie-ups with Sahyadri & Ruby Hall medical networks.',
            'Serene forest-edge courtyard environment promoting calm recovery and dignified senior living.'
        ]
    },
    'verandah': {
        'title': 'The Verandah — 3 & 4 BHK Luxury Duplex Homes',
        'rera': 'P52100002194',
        'price': '₹1.85 Cr*+',
        'typology': '3 & 4 BHK Duplex Homes with Private Courtyards',
        'status': 'Established Luxury Enclave',
        'highlights': [
            'Expansive two-level residences combining bungalow-like volume with gated society maintenance.',
            'Generous private verandahs and sit-out decks overlooking mature avenue trees.'
        ]
    },
    'orchard': {
        'title': 'Orchard Residences — 2 & 3 BHK Elevated Hillside Homes',
        'rera': 'P52100055710',
        'price': '₹89.00 L*+',
        'typology': '2 & 3 BHK Hillside Valley-View Apartments',
        'status': 'Active Residential Enclave',
        'highlights': [
            'Elevated hillside placement delivering natural breeze corridors and unobstructed valley views.',
            'Adjacent to landscaped fruit orchards, jogging loops, and children’s outdoor play parks.'
        ]
    },
    'highlands': {
        'title': 'The Highlands — 3 BHK Bungalows & Mixed-Typology Enclave',
        'rera': 'P52100053834',
        'price': '₹1.23 Cr*+',
        'typology': '3 BHK Independent Bungalows across 7.72 Acres',
        'status': 'Established Community',
        'highlights': [
            '7.72-acre elevated neighborhood featuring private gardens and independent bungalow living.',
            'Walkable access to SSRVM ICSE School and The Cliff Club.'
        ]
    },
    'cliff-club': {
        'title': 'The Cliff Club — 40,000+ sq.ft Operational Lifestyle & Sports Hub',
        'rera': 'Township Master Amenity (Operational)',
        'price': 'Exclusive Resident Privilege',
        'typology': '40,000+ sq.ft Multi-Level Clubhouse & Sports Complex',
        'status': '100% Operational',
        'highlights': [
            'Olympic-length swimming pool, kids’ splash pool, temperature-controlled wellness spa, and fully equipped fitness studio.',
            'Indoor badminton & squash courts, tennis courts, multipurpose banquet hall, fine-dining lounge, and co-working spaces.'
        ]
    },
    'equestrian': {
        'title': 'Forest Trails Equestrian Academy — Professional Horse Riding Hub',
        'rera': 'Township Master Amenity (Operational)',
        'price': 'On-Campus Coaching Available',
        'typology': 'Full-Scale Riding Arena, Stables & Paddocks',
        'status': '100% Operational',
        'highlights': [
            'Rare on-campus equestrian horse riding academy inside a residential township in Pune.',
            'Professional trainers, well-maintained stables, and beginner-to-advanced riding programs for children and adults.'
        ]
    },
    'sri-sri': {
        'title': 'Sri Sri Ravishankar Vidya Mandir (SSRVM) — ICSE School Campus',
        'rera': 'Township Educational Campus (Operational)',
        'price': 'Walk-to-School Convenience',
        'typology': 'K-12 ICSE Affiliated Operational School',
        'status': '100% Operational',
        'highlights': [
            'Zero school-bus commute: children walk safely along internal traffic-calmed township avenues.',
            'Modern science/computer labs, sports grounds, and value-based holistic ICSE curriculum.'
        ]
    }
}

DEFAULT_SPEC = {
    'title': 'Paranjape Forest Trails — 190-Acre Integrated Forest Township, Bhugaon',
    'rera': 'P52100053834 / P52100031560 / P52100048536 / P52100079518 / P52100077686',
    'price': '₹48.50 L* – ₹3.89 Cr*',
    'typology': 'NA Plots, 4–5 BHK Villas, 4 BHK Duet Bungalows, 1–3 BHK Flats & Senior Living',
    'status': 'Multi-Phase Operational & Under-Construction Township',
    'highlights': [
        '190 contiguous acres in Bhugaon, West Pune with 70%+ open forest and landscaped green cover.',
        'Operational social ecosystem: SSRVM ICSE School, 40,000+ sq.ft Cliff Club, Equestrian Academy, and high-street retail.',
        '7 mins from Chandani Chowk flyover, 12–15 mins from Kothrud & Bavdhan, 20 mins from Hinjewadi IT Park.'
    ]
}

def detect_cluster(p):
    pl = p.lower()
    for k, v in CLUSTER_SPECS.items():
        if k in pl:
            return v
    return DEFAULT_SPEC

def build_cluster_mesh_html(p, is_dark=False):
    spec = detect_cluster(p)
    bg = '#161322' if is_dark else '#faf7f2'
    card_bg = '#1e1a2e' if is_dark else '#ffffff'
    fg = '#f3f3f3' if is_dark else '#1e1e1e'
    h_color = '#D4AF37' if is_dark else '#4A0808'
    border_c = 'rgba(212,175,55,0.35)' if is_dark else '#e0d5c1'
    link_c = '#F3E5AB' if is_dark else '#4A0808'

    bullets = '\n'.join(f'    <li>{h}</li>' for h in spec['highlights'])

    return f"""
<section id="cluster-ecosystem-mesh" class="cluster-ecosystem-mesh" style="max-width:1100px;margin:2.5rem auto;padding:2rem;background:{bg};color:{fg};border:1px solid {border_c};border-radius:14px;line-height:1.75;">
  <h2 style="color:{h_color};margin-top:0;">{spec['title']} — Ecosystem Architecture &amp; Technical Specifications</h2>
  <p>As an integral cluster within the <strong>190-acre Paranjape Forest Trails, Bhugaon</strong> master plan, this enclave combines independent MahaRERA accountability (<strong>{spec['rera']}</strong>) with shared access to West Pune’s cleanest green-belt lifestyle infrastructure.</p>

  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem;margin:1.4rem 0;">
    <div style="background:{card_bg};padding:1rem;border-radius:8px;border:1px solid {border_c};">
      <div style="font-size:0.8rem;text-transform:uppercase;opacity:0.75;">Indicative Price</div>
      <div style="font-size:1.15rem;font-weight:700;color:{h_color};">{spec['price']}</div>
    </div>
    <div style="background:{card_bg};padding:1rem;border-radius:8px;border:1px solid {border_c};">
      <div style="font-size:0.8rem;text-transform:uppercase;opacity:0.75;">Configuration</div>
      <div style="font-size:0.98rem;font-weight:600;">{spec['typology']}</div>
    </div>
    <div style="background:{card_bg};padding:1rem;border-radius:8px;border:1px solid {border_c};">
      <div style="font-size:0.8rem;text-transform:uppercase;opacity:0.75;">MahaRERA / Status</div>
      <div style="font-size:0.95rem;font-weight:600;">{spec['rera']} &bull; {spec['status']}</div>
    </div>
  </div>

  <h3 style="color:{h_color};">Key Cluster Highlights &amp; Engineering Standards</h3>
  <ul>
{bullets}
  </ul>

  <h3 style="color:{h_color};margin-top:1.8rem;">Explore All Internal Enclaves &amp; Lifestyle Clusters at Forest Trails, Bhugaon</h3>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:0.85rem;margin-top:1rem;font-size:0.92rem;">
    <a href="/paranjape-forest-trails-township-bhugaon-misty-greens/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>Misty Greens NA Plots</strong><br><span style="opacity:0.82;color:{fg};">₹1.23 Cr* &bull; RERA P52100053834</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-rivolo-residences/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>The Rivolo Forest Villas</strong><br><span style="opacity:0.82;color:{fg};">₹3.89 Cr* &bull; RERA P52100031560</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-the-cove/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>The Cove 4 BHK Duet Villas</strong><br><span style="opacity:0.82;color:{fg};">₹2.85 Cr* &bull; RERA P52100048536</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-the-canopy/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>The Canopy 2 &amp; 3 BHK</strong><br><span style="opacity:0.82;color:{fg};">₹89 L* &bull; RERA P52100079518</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-highgardens/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>The Highgardens Terrace Homes</strong><br><span style="opacity:0.82;color:{fg};">₹89 L* &bull; RERA P52100027119</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-everglades/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>Everglades II 1 &amp; 2 BHK</strong><br><span style="opacity:0.82;color:{fg};">₹48.50 L* &bull; RERA P52100033852</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-athashri-senior-living-bhugaon/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>Athashri Senior Living</strong><br><span style="opacity:0.82;color:{fg};">₹83 L* &bull; RERA P52100077686</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-swaniketan/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>Swaniketan Assisted Living</strong><br><span style="opacity:0.82;color:{fg};">Senior Care &bull; RERA P52100052124</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-verandah/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>The Verandah Duplexes</strong><br><span style="opacity:0.82;color:{fg};">3 &amp; 4 BHK &bull; RERA P52100002194</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-orchard-residences/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>Orchard Residences</strong><br><span style="opacity:0.82;color:{fg};">Hillside 2 &amp; 3 BHK &bull; RERA P52100055710</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-amenities/the-cliff-club/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>The Cliff Club (40,000 sq.ft)</strong><br><span style="opacity:0.82;color:{fg};">Olympic Pool, Spa &amp; Sports Hub</span></a>
    <a href="/paranjape-forest-trails-township-bhugaon-amenities/equestrian-academy-pune/" style="display:block;padding:0.85rem 1rem;background:{card_bg};border:1px solid {border_c};border-radius:8px;color:{link_c};text-decoration:none;"><strong>Equestrian Academy &amp; SSRVM</strong><br><span style="opacity:0.82;color:{fg};">Horse Riding &amp; Operational ICSE School</span></a>
  </div>
  <p style="margin-top:1.2rem;font-size:0.9rem;">
    <strong>Master Township Tools:</strong>
    <a href="/master-plan-layout-explorer/" style="color:{link_c};text-decoration:underline;">190-Acre Master Plan</a> &bull;
    <a href="/paranjape-forest-trails-township-bhugaon-price/" style="color:{link_c};text-decoration:underline;">2026 Price List</a> &bull;
    <a href="/floor-plans/" style="color:{link_c};text-decoration:underline;">Enclave Floor Plans</a> &bull;
    <a href="/rera-status-forest-trails/" style="color:{link_c};text-decoration:underline;">MahaRERA Verification</a> &bull;
    <a href="/paranjape-forest-trails-bhugaon-site-visit/" style="color:{link_c};text-decoration:underline;">Book Chauffeur Site Visit</a>
  </p>
</section>
"""

def inject_mesh(html, block):
    if 'cluster-ecosystem-mesh' in html:
        return html
    idx = html.rfind('</main>')
    if idx != -1:
        return html[:idx] + block + '\n</main>' + html[idx + 7:]
    idx = html.find('<footer')
    if idx != -1:
        return html[:idx] + block + '\n' + html[idx:]
    return html

def main():
    cluster_keywords = [
        'misty-greens', 'rivolo', 'cove', 'canopy', 'highgardens', 'highlands',
        'everglades', 'athashri', 'swaniketan', 'verandah', 'orchard',
        'cliff-club', 'equestrian', 'adventure-park', 'olympic-sports',
        'forest-walks', 'wellness-spa', 'sector-', 'master-plan', 'price',
        'floor-plan', 'villas-plots', 'apartments', 'senior-living', 'amenities'
    ]
    updated = 0
    for root, dirs, files in os.walk(BASE_DIR):
        if any(x in root for x in ['.git', 'node_modules', 'dist', 'scratch', '.gemini', 'components', 'web-stories']):
            continue
        for f in files:
            if f != 'index.html':
                continue
            p = os.path.join(root, f)
            if any(k in p.lower() for k in cluster_keywords):
                with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
                    html = fp.read()
                is_dark = '/lp/' in p or 'background-color: var(--dark)' in html or 'background:#0e0c14' in html.lower()
                new_html = inject_mesh(html, build_cluster_mesh_html(p, is_dark=is_dark))
                # Also refresh dateModified in JSON-LD to 2026-12-11
                new_html = re.sub(r'("dateModified"\s*:\s*")\d{4}-\d{2}-\d{2}(")', r'\g<1>2026-12-11\g<2>', new_html)
                if new_html != html:
                    with open(p, 'w', encoding='utf-8') as fp:
                        fp.write(new_html)
                    updated += 1
    print(f"Expanded and meshed {updated} Paranjape Forest Trails cluster/enclave pages.")

if __name__ == '__main__':
    main()
