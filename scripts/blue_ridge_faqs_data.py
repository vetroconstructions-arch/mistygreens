"""
scripts/blue_ridge_faqs_data.py
Verified, cluster-specific additional FAQs for all 16 Paranjape Blue Ridge
Hinjewadi / Hinjawadi pages. Automatically merged into both visible <details>
accordions and valid FAQPage JSON-LD by build_blue_ridge_ecosystem.py and
build_blue_ridge_intent_hubs.py.
"""

COMMON_BUYER_FAQS = [
    (
        "What is the stamp duty and registration fee at Paranjape Blue Ridge in 2026?",
        "In 2026, Maharashtra stamp duty for residential properties in Hinjewadi Phase 1 is 6% for male buyers and 5% for sole female buyers (1% women's rebate), plus a capped ₹30,000 registration fee for properties above ₹30 Lakhs."
    ),
    (
        "Which banks offer home loans for Paranjape Blue Ridge Hinjewadi?",
        "Leading nationalized and private banks including SBI, HDFC, ICICI Bank, and Axis Bank provide pre-approved (APF) home loan financing for eligible primary and resale units inside Paranjape Blue Ridge."
    ),
    (
        "How is Metro Line 3 connectivity from Paranjape Blue Ridge Hinjewadi Phase 1?",
        "Paranjape Blue Ridge sits inside Hinjewadi Phase 1 with direct access to the Pune Metro Line 3 (Hinjewadi–Shivajinagar) corridor, connecting seamlessly to Balewadi, Baner, Aundh, and Shivajinagar."
    ),
]

EXTRA_CLUSTER_FAQS = {
    "paranjape-blue-ridge-hinjewadi": [
        (
            "Which are the flagship luxury projects inside Paranjape Blue Ridge Hinjewadi?",
            "The top two flagship luxury enclaves are #1 The Promenade (32-storey Mula Riverfront 3 & 4 BHK, MahaRERA P52100029952, ₹1.65 Cr*+) and #2 The Altius Tower 26 / R7 (G+36/39 storey 3, 4 & 5 BHK, MahaRERA P52100078116, ₹1.61 Cr*+), followed by The Ridges 41 (P52100055581)."
        ),
        (
            "What is the starting price of a 1 BHK flat in Paranjape Blue Ridge?",
            "1 BHK and Studio Lofts at The Lofts inside Paranjape Blue Ridge (MahaRERA P52100000060) start at ₹65 Lacs* Onwards, excluding statutory charges like stamp duty, registration, GST, floor rise, and PLC."
        ),
        (
            "How large is Paranjape Blue Ridge Township and where is it located?",
            "Paranjape Blue Ridge spans 138 contiguous acres inside Rajiv Gandhi Infotech Park, Hinjewadi (Hinjawadi) Phase 1, Pune 411057, along the Mula River."
        ),
        (
            "Can NRIs buy apartments in Paranjape Blue Ridge Hinjewadi?",
            "Yes. NRIs and OCIs can purchase residential units in Paranjape Blue Ridge under FEMA guidelines using NRE/NRO accounts, with full MahaRERA transparency and bank loan eligibility."
        ),
        (
            "How far is Paranjape Blue Ridge from Wakad, Baner, and the Mumbai–Pune Expressway?",
            "Blue Ridge is approximately 6–8 minutes from the Mumbai–Pune Expressway, 10 minutes from Wakad and Phoenix Mall of the Millennium, and 15 minutes from Baner."
        ),
        (
            "Who developed Paranjape Blue Ridge Township?",
            "Paranjape Blue Ridge is developed by Paranjape Schemes (Construction) Ltd (PSCL), established in 1987, which also built the 190-acre Paranjape Forest Trails township in Bhugaon."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/the-promenade": [
        (
            "What makes The Promenade the #1 waterfront cluster at Paranjape Blue Ridge?",
            "The Promenade is a 32-storey luxury wing overlooking an uninterrupted stretch of the Mula River with low-density privacy — only 3 apartments per floor and 3-meter floor-to-floor heights."
        ),
        (
            "What are the RERA carpet areas of 3 BHK and 4 BHK at The Promenade?",
            "The Promenade offers 3 BHK waterfront residences around 1,316–1,420 sq.ft carpet and 4 BHK corner riverfront residences around 1,718 sq.ft carpet (MahaRERA: P52100029952)."
        ),
        (
            "What is the indicative 2026 price of The Promenade Blue Ridge?",
            "Indicative 2026 starting prices at The Promenade range from ₹1.65 Cr* for 3 BHK residences up to ₹2.50 Cr*+ for 4 BHK waterfront homes, excluding statutory charges."
        ),
        (
            "Does The Promenade include private podium amenities and riverside decks?",
            "Yes. Residents enjoy dedicated podium leisure decks, swimming pool, landscaped riverfront seating, fitness facilities, plus full 138-acre Blue Ridge township amenities."
        ),
        (
            "How do I get The Promenade 3 BHK and 4 BHK floor plan PDFs?",
            "You can preview both floor plans in our interactive Master Plans & Floor Plans Explorer or request HD PDFs via Call/WhatsApp at +91 7744009295."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/the-altius": [
        (
            "What is the construction technology and height of The Altius (Tower 26 / R7)?",
            "The Altius rises G+36/39 storeys using earthquake-resistant Mivan shear-wall engineering, offering 3-side open ventilation and double-height entrance lobbies."
        ),
        (
            "What configurations and carpet areas are available at The Altius Blue Ridge?",
            "The Altius (MahaRERA P52100078116) offers 3, 4 & 5 BHK luxury sky residences spanning 1,222 to 2,740 sq.ft RERA carpet area."
        ),
        (
            "What is the starting price of The Altius at Paranjape Blue Ridge?",
            "Indicative 2026 prices at The Altius start at ₹1.61 Cr* for 3 BHK homes and range up to ₹3.95 Cr*+ for signature 4 & 5 BHK sky suites."
        ),
        (
            "Do apartments at The Altius overlook the Pinewoods 9-Hole Golf Course?",
            "Yes. The Altius is oriented to capture panoramic views of the Pinewoods 9-Hole Golf Course, Mula River valley, and 10+ acres of landscaped podium open spaces."
        ),
        (
            "Is The Altius suitable for CXOs and senior IT leaders in Hinjewadi?",
            "Yes. Its low-density luxury floor plates, Mivan finish quality, and walk-to-work IT SEZ proximity inside Phase 1 make it ideal for senior tech executives and upgrading families."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/the-ridges-41": [
        (
            "How tall is The Ridges 41 at Paranjape Blue Ridge Hinjewadi?",
            "The Ridges 41 comprises landmark 41-storey sky towers offering elevated views of the golf course, riverfront, and West Pune skyline (MahaRERA: P52100055581)."
        ),
        (
            "What is the price range for 2, 3 & 4 BHK at The Ridges 41?",
            "Indicative 2026 pricing starts at ₹1.15 Cr* and scales up to ₹2.85 Cr*+ depending on unit size (880–2,484+ sq.ft carpet), floor rise, and view PLC."
        ),
        (
            "How does The Ridges 41 compare with The Promenade and The Altius?",
            "The Ridges 41 offers the widest typology mix (2, 3 & 4 BHK) starting at ₹1.15 Cr*, whereas The Promenade (₹1.65 Cr*+) focuses on low-density riverfront 3 & 4 BHK and The Altius (₹1.61 Cr*+) focuses on 3, 4 & 5 BHK Mivan luxury."
        ),
        (
            "Does The Ridges 41 have high-speed elevators and seismic safety?",
            "Yes. It features high-speed passenger and stretcher elevators, Seismic Zone-III compliant high-rise engineering, and 100% DG backup for common services."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/the-lofts": [
        (
            "Are furnished 1 BHK lofts at Blue Ridge easy to rent out to IT professionals?",
            "Yes. Walk-to-work proximity to Blue Ridge SEZ offices keeps vacancy low and supports indicative 3.8%–4.8% gross annual rental yields for bachelors and young couples."
        ),
        (
            "How do Blue Ridge The Lofts (₹65 Lacs*) compare with Forest Trails Everglades II (₹48.50 Lacs*)?",
            "The Lofts in Hinjewadi Phase 1 optimizes for walk-to-work IT rental yield, while Everglades II in Bhugaon offers a lower entry ticket (₹48.50 Lacs* Onwards) inside a 190-acre Sahyadri forest township."
        ),
        (
            "Do 1 BHK owners at The Lofts get access to Blue Ridge township amenities?",
            "Yes. Residents enjoy gated security, clubhouse facilities, retail high street, convenience supermarkets, pharmacies, and township green spaces."
        ),
        (
            "What is the difference between a Studio Loft and a 1 BHK Signature Loft?",
            "Studio/Compact Lofts (390–440 sq.ft) feature an open-plan living-sleeping volume with kitchenette, while 1 BHK Signature Lofts (450–510+ sq.ft) provide a separate bedroom zone and utility balcony."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/orion-towers": [
        (
            "Which towers are included in Orion at Paranjape Blue Ridge?",
            "Orion at Blue Ridge comprises Towers 15, 16, and 17, registered under MahaRERA ID P52100021945."
        ),
        (
            "What are the 2 & 3 BHK carpet areas and indicative prices in Orion Towers?",
            "Orion offers spacious 2 & 3 BHK layouts spanning 741 to 1,331 sq.ft carpet area, priced indicatively from ₹90 L* to ₹1.85 Cr* depending on floor and resale/primary status."
        ),
        (
            "Is Orion at Blue Ridge good for families with school-going children?",
            "Yes. Its established community environment and walking access to Blue Ridge Public School (ICSE) inside the township make it one of the top family-friendly choices in Hinjewadi Phase 1."
        ),
        (
            "Are ready-to-move resale units available in Orion Towers 15–17?",
            "Yes. Orion Towers offers ready-possession and verified resale options with immediate occupancy or rental income potential."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/towers-18-19-24-25": [
        (
            "What are the MahaRERA numbers for Project C (T18–19) and Project E (T24–25)?",
            "Project C (Towers 18 & 19) is registered under MahaRERA P52100000054, and Project E (Towers 24 & 25) is registered under MahaRERA P52100016328."
        ),
        (
            "What configurations and sizes are available in Towers 18, 19, 24 & 25?",
            "Project C offers 2 & 3 BHK golf/river flats (850–1,350 sq.ft, ₹98 L*–₹1.95 Cr*), while Project E offers 2, 3 & 4 BHK high-rise residences (920–2,150 sq.ft, ₹1.10 Cr*–₹2.40 Cr*)."
        ),
        (
            "Are these towers golf-facing or river-facing?",
            "Select higher-floor units in Towers 18, 19, 24, and 25 enjoy views of the Pinewoods 9-Hole Golf Course and Mula River green belt."
        ),
        (
            "Should buyers pick Project C/E or newer launches like The Promenade and The Altius?",
            "Buyers seeking earlier possession and lower ticket entry (₹98 L*+) prefer Project C/E, while buyers targeting newest Mivan luxury specifications choose The Promenade or The Altius."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing": [
        (
            "What is the full 2026 price range across all Paranjape Blue Ridge clusters?",
            "Indicative 2026 prices span ₹65 Lacs* Onwards (The Lofts 1 BHK), ₹90 L*–₹1.25 Cr* (2 BHK), ₹1.30 Cr*–₹2.00 Cr* (3 BHK), and ₹1.61 Cr*–₹3.95 Cr*+ (4 & 5 BHK luxury towers)."
        ),
        (
            "Are floor rise, PLC, GST, and stamp duty included in indicative starting prices?",
            "No. Indicative prices marked with an asterisk (*) exclude floor rise, preferred location charges (PLC), GST (where applicable on under-construction units), stamp duty, and registration."
        ),
        (
            "Is GST applicable on ready-to-move flats at Blue Ridge Hinjewadi?",
            "No. Ready-to-move apartments with an Occupancy Certificate (OC) and resale units do not attract GST. Under-construction towers attract applicable GST per prevailing rules."
        ),
        (
            "Where can I visually compare floor plans for The Promenade, Altius, and Forest Trails?",
            "Visit our interactive Master Plans & Floor Plans Explorer (/master-plan-layout-explorer/) to zoom full-screen on 28 verified plans across both townships."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/amenities-golf-club-school": [
        (
            "Is the 9-hole Pinewoods Golf Course inside Blue Ridge operational?",
            "Yes. The Pinewoods 9-Hole Golf Course is operational and forms the signature green lung of the 138-acre Paranjape Blue Ridge Township."
        ),
        (
            "Which school operates inside Paranjape Blue Ridge Hinjewadi?",
            "Blue Ridge Public School, following the ICSE curriculum, operates inside the gated township campus — allowing children to walk or cycle to school safely."
        ),
        (
            "What healthcare and shopping hubs are closest to Blue Ridge?",
            "Ruby Hall Clinic Hinjewadi, Manipal Hospital, Xion Mall (5 mins), and Phoenix Mall of the Millennium (10 mins) are within quick driving distance."
        ),
        (
            "Does Blue Ridge have a Mula River waterfront and boat club?",
            "Yes. Residents benefit from landscaped riverside promenades and the Mula River Boat Club recreational zone inside the township."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/master-layout-and-sez": [
        (
            "How is the 138-acre Paranjape Blue Ridge master layout zoned?",
            "It is planned into four integrated zones: (1) Operational Blue Ridge IT SEZ, (2) Residential high-rise & loft clusters, (3) 9-hole golf course & Mula River waterfront, and (4) ICSE school, healthcare & high-street retail."
        ),
        (
            "Can residents literally walk to work from Blue Ridge to the IT SEZ?",
            "Yes. Commercial SEZ office towers sit inside the township perimeter, enabling a 0–5 minute walk to work without exiting onto Hinjewadi Phase 1 arterial traffic."
        ),
        (
            "Where can I view the full Blue Ridge master layout map in high resolution?",
            "Open the interactive Master Plans & Layout Explorer (/master-plan-layout-explorer/) and click the Blue Ridge 138-Acre Master Layout Plan to zoom full-screen."
        ),
        (
            "How does Hinjewadi Phase 1 compare with Phase 2 and Phase 3 for livability?",
            "Phase 1 offers the most mature social infrastructure, immediate Mumbai–Pune Expressway access, operational ICSE schooling, and shorter commutes than outer Phase 2/3 pockets."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/1-bhk-flats": [
        (
            "What is the exact carpet area of 1 BHK flats at Blue Ridge The Lofts?",
            "RERA carpet areas range from 390–440 sq.ft for Studio/Compact Lofts to 450–510+ sq.ft for 1 BHK Signature Lofts (MahaRERA P52100000060)."
        ),
        (
            "Who typically rents 1 BHK flats in Blue Ridge Hinjewadi?",
            "Demand is driven by IT consultants, software engineers, relocating tech couples, and corporate executives working inside Blue Ridge SEZ and Hinjewadi Phase 1."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/2-bhk-flats": [
        (
            "Which Blue Ridge cluster has the lowest 2 BHK entry price?",
            "Orion Towers 15–17 (P52100021945) starts indicatively at ₹90 L* for 2 BHK homes, followed by Project C T18–19 (₹98 L*+) and The Ridges 41 (₹1.15 Cr*+)."
        ),
        (
            "Are 2 BHK flats in Blue Ridge good for both self-use and rental yield?",
            "Yes. Families appreciate the operational ICSE school and gated security, while investors benefit from steady corporate tenant demand in Phase 1."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/3-bhk-flats": [
        (
            "Which 3 BHK tower in Blue Ridge offers the lowest density per floor?",
            "The Promenade (P52100029952) features only 3 apartments per floor with 3-meter ceiling heights and direct Mula Riverfront orientation."
        ),
        (
            "What is the difference between The Altius 3 BHK and Orion 3 BHK?",
            "The Altius (₹1.61 Cr*+) is a newer G+36/39 Mivan luxury tower overlooking the golf course, whereas Orion (₹1.30 Cr*+) offers established ready-community living."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/4-5-bhk-luxury": [
        (
            "Does Paranjape Blue Ridge offer 5 BHK apartments in Hinjewadi Phase 1?",
            "Yes. The Altius (Tower 26 / R7, P52100078116) offers ultra-luxury 4 & 5 BHK sky residences spanning up to 2,740 sq.ft RERA carpet area."
        ),
        (
            "Are covered multi-car parking spaces available with 4 & 5 BHK residences?",
            "Yes. Flagship 4 & 5 BHK towers include dedicated covered parking allocations per tower-specific allotment terms."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/resale-and-ready-to-move": [
        (
            "What documents should I verify before buying a resale flat in Blue Ridge?",
            "Verify the original Sale Deed chain, Index-II extract, society Share Certificate / NOC, pending maintenance clearance, and MahaRERA registration details."
        ),
        (
            "How fast do ready-to-move flats lease out in Hinjewadi Phase 1?",
            "Well-maintained 1 BHK Lofts and 2 BHK units inside Paranjape Blue Ridge enjoy strong quarterly corporate absorption due to the operational IT SEZ inside the gates."
        ),
    ],
    "paranjape-blue-ridge-hinjewadi/maharera-and-reviews": [
        (
            "Why does Paranjape Blue Ridge have multiple MahaRERA numbers?",
            "Because it is a 138-acre multi-phase township, each residential tower cluster (The Lofts, Orion, Project C, Project E, Ridges 41, Promenade, Altius) carries its own phase-specific MahaRERA registration."
        ),
        (
            "What do homebuyers review most positively about Blue Ridge Hinjewadi?",
            "Buyers consistently highlight walk-to-work SEZ convenience, the operational ICSE school, the 9-hole golf course, gated security, and strong resale liquidity."
        ),
    ],
}


def get_merged_faqs(slug, base_faqs):
    seen = {q.strip().lower() for q, _ in base_faqs}
    merged = list(base_faqs)
    for q, a in EXTRA_CLUSTER_FAQS.get(slug, []) + COMMON_BUYER_FAQS:
        key = q.strip().lower()
        if key not in seen:
            seen.add(key)
            merged.append((q, a))
    return merged
