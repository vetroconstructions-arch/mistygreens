#!/usr/bin/env python3
"""
scripts/build_blue_ridge_ecosystem.py
Builds the dedicated Paranjape Blue Ridge Township, Hinjewadi Phase 1 entity hub
and all 7 internal cluster/floor-plan/amenity/master-layout pages with the
flagship luxury dark-obsidian & brushed-gold glassmorphic UI/UX, interactive
cluster/floor-plan tabs, and full Google Search, Ads, MahaRERA & AI/GEO compliance.
"""

import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANONICAL_ORIGIN = "https://www.paranjapetownship.com"

LUXURY_CSS = """
  <style>
    :root {
      --bg-primary: #0e0c14;
      --bg-secondary: #14111d;
      --bg-card: #1a1726;
      --gold: #D4AF37;
      --gold-light: #fbf0ca;
      --crimson: #6B0D0D;
      --crimson-dark: #4A0808;
      --border-gold: rgba(212, 175, 55, 0.32);
      --text: #f8fafc;
      --text-muted: #cbd5e1;
    }
    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0;
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
      background-color: var(--bg-primary);
      background-image:
        radial-gradient(at 15% 5%, rgba(212,175,55,0.10) 0%, transparent 45%),
        radial-gradient(at 85% 20%, rgba(107,13,13,0.16) 0%, transparent 45%);
      color: var(--text);
      line-height: 1.7;
      overflow-x: hidden;
      padding-bottom: 72px;
    }
    a { color: var(--gold-light); transition: color 0.2s ease; }
    a:hover { color: var(--gold); }

    /* Sticky Luxury Header */
    .br-header {
      position: sticky; top: 0; z-index: 1000;
      background: linear-gradient(90deg, rgba(74,8,8,0.96) 0%, rgba(107,13,13,0.96) 50%, rgba(74,8,8,0.96) 100%);
      backdrop-filter: blur(16px);
      border-bottom: 1.5px solid var(--gold);
      box-shadow: 0 8px 30px rgba(0,0,0,0.55);
      padding: 0.65rem 1.25rem;
    }
    .br-header-inner {
      max-width: 1440px; margin: 0 auto;
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 0.75rem;
    }
    .br-brand {
      display: inline-flex; align-items: center; gap: 10px;
      background: #ffffff; color: #4A0808; padding: 4px 14px; border-radius: 50px;
      border: 1.5px solid var(--gold); text-decoration: none; font-weight: 800; font-size: 0.85rem;
      min-height: 48px; height: 48px; box-sizing: border-box; box-shadow: 0 4px 14px rgba(0,0,0,0.35);
      flex-shrink: 0;
    }
    .br-brand-divider {
      width: 1.5px; height: 22px; background: var(--gold); display: inline-block; flex-shrink: 0;
    }
    .br-nav {
      display: flex; flex-wrap: wrap; gap: 0.25rem; align-items: center;
      background: rgba(0, 0, 0, 0.34);
      border: 1px solid rgba(212, 175, 55, 0.45);
      border-radius: 50px;
      padding: 0.25rem 0.85rem;
      backdrop-filter: blur(12px);
    }
    .br-nav a {
      color: #ffffff; text-decoration: none; font-weight: 800;
      font-size: 0.72rem; letter-spacing: 0.08em; text-transform: uppercase;
      padding: 0.45rem 0.7rem; border-radius: 50px;
      min-height: 36px; display: inline-flex; align-items: center;
      transition: background 0.2s, color 0.2s;
      white-space: nowrap;
    }
    .br-nav a:hover { background: rgba(212,175,55,0.18); color: #fbf0ca; }
    .br-nav a.br-nav-pill-active {
      background: linear-gradient(135deg, rgba(212,175,55,0.28) 0%, rgba(212,175,55,0.14) 100%);
      border: 1px solid rgba(212,175,55,0.75);
      color: #fbf0ca;
    }
    .br-header-actions { display: flex; align-items: center; gap: 0.5rem; flex-shrink: 0; }
    .br-wa-pill {
      background: #25D366; color: #0e0c14 !important; padding: 0.5rem 0.95rem; border-radius: 50px;
      font-weight: 800; text-transform: uppercase; letter-spacing: 0.06em; font-size: 0.72rem;
      text-decoration: none; display: inline-flex; align-items: center; min-height: 40px;
      box-shadow: 0 4px 12px rgba(37,211,102,0.3);
    }
    @media (max-width: 1024px) {
      .br-nav { width: 100%; overflow-x: auto; flex-wrap: nowrap; border-radius: 14px; padding: 0.3rem 0.6rem; }
    }
    .br-cta-pill {
      background: linear-gradient(135deg, #fff8dc 0%, #D4AF37 55%, #a37f14 100%);
      color: #0e0c14 !important; padding: 0.55rem 1.15rem !important; border-radius: 50px;
      font-weight: 800 !important; text-transform: uppercase; letter-spacing: 0.05em; font-size: 0.78rem;
      box-shadow: 0 4px 16px rgba(212,175,55,0.4); text-decoration: none; display: inline-flex; align-items: center; min-height: 40px;
    }
    .br-cta-outline {
      background: rgba(255,255,255,0.06); color: #fbf0ca !important;
      border: 1.5px solid var(--gold); padding: 0.55rem 1.2rem; border-radius: 50px;
      font-weight: 700; text-decoration: none; display: inline-flex; align-items: center; min-height: 44px; font-size: 0.88rem;
    }
    .br-cta-outline:hover { background: rgba(212,175,55,0.16); }

    main { max-width: 1200px; margin: 0 auto; padding: 1.5rem 1.25rem 3rem; }

    /* Breadcrumb */
    .br-crumb { font-size: 0.84rem; color: #94a3b8; margin: 0 0 1.25rem; }
    .br-crumb ol { list-style: none; padding: 0; margin: 0; display: flex; flex-wrap: wrap; gap: 0.45rem; align-items: center; }
    .br-crumb li { display: inline-flex; align-items: center; gap: 0.45rem; }
    .br-crumb a { color: #cbd5e1; text-decoration: none; }
    .br-crumb a:hover { color: var(--gold); }
    .br-crumb [aria-current="page"] { color: var(--gold-light); font-weight: 600; }

    /* Hero Banner */
    .br-hero {
      position: relative; border-radius: 22px; overflow: hidden;
      border: 1.5px solid var(--border-gold);
      background: #14111d;
      box-shadow: 0 24px 60px rgba(0,0,0,0.65);
      margin-bottom: 2.25rem;
    }
    .br-hero-media { position: relative; height: 340px; overflow: hidden; }
    .br-hero-media img { width: 100%; height: 100%; object-fit: cover; display: block; filter: brightness(0.68) contrast(1.06); }
    .br-hero-media::after {
      content: ""; position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(14,12,20,0.15) 0%, rgba(14,12,20,0.92) 95%);
    }
    .br-hero-content { position: relative; padding: 1.75rem 2rem 2rem; margin-top: -5.5rem; z-index: 2; }
    .br-pill {
      display: inline-block; background: rgba(74,8,8,0.9); border: 1px solid var(--gold);
      color: #fbf0ca; padding: 0.3rem 0.9rem; border-radius: 50px;
      font-size: 0.74rem; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase;
    }
    .br-hero h1 {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: clamp(1.8rem, 3.4vw, 2.75rem); line-height: 1.18; color: #ffffff; margin: 0.75rem 0 0.85rem;
    }
    .br-hero-lead { color: #e2e8f0; font-size: 1.03rem; max-width: 860px; margin: 0 0 1.4rem; }
    .br-hero-actions { display: flex; flex-wrap: wrap; gap: 0.85rem; margin-bottom: 1.6rem; }

    /* KPI Glass Stats */
    .br-stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 0.9rem; }
    .br-stat {
      background: rgba(255,255,255,0.05); backdrop-filter: blur(12px);
      border: 1px solid rgba(212,175,55,0.28); border-radius: 14px; padding: 0.95rem 1.1rem;
    }
    .br-stat strong { display: block; color: var(--gold); font-size: 1.15rem; font-weight: 800; }
    .br-stat span { font-size: 0.84rem; color: #cbd5e1; }

    /* Luxury Sections & Cards (Enhanced 2026 UI/UX) */
    .br-section {
      background: linear-gradient(165deg, rgba(28, 24, 42, 0.92) 0%, rgba(18, 15, 28, 0.96) 100%);
      backdrop-filter: blur(18px);
      border: 1px solid rgba(212, 175, 55, 0.28); border-radius: 22px;
      padding: 2.1rem 2.15rem; margin: 2.2rem 0;
      box-shadow: 0 22px 55px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.06);
    }
    .br-section-head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 1rem; margin-bottom: 1.35rem; }
    .br-eyebrow {
      display: inline-flex; align-items: center; gap: 0.45rem;
      font-size: 0.72rem; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase;
      color: var(--gold); margin-bottom: 0.45rem;
    }
    .br-eyebrow::before { content: ""; width: 22px; height: 1.5px; background: var(--gold); display: inline-block; }
    .br-section h2 {
      font-family: 'Playfair Display', Georgia, serif;
      color: #ffffff; font-size: clamp(1.45rem, 2.5vw, 2.05rem); line-height: 1.2; margin: 0 0 0.4rem;
    }
    .br-section h3 { color: var(--gold-light); margin-top: 1.15rem; font-size: 1.12rem; }
    .br-section p, .br-section li { color: #d8dee9; }

    /* Modern Segmented Project Tabs */
    .br-tabs-shell {
      background: rgba(10, 8, 16, 0.65); border: 1px solid rgba(212,175,55,0.25);
      border-radius: 16px; padding: 0.45rem; margin: 1.2rem 0 1.65rem;
      overflow-x: auto; -webkit-overflow-scrolling: touch; scrollbar-width: none;
    }
    .br-tabs-shell::-webkit-scrollbar { display: none; }
    .br-tabs { display: flex; flex-wrap: nowrap; gap: 0.4rem; margin: 0; min-width: max-content; }
    .br-tab-btn {
      background: transparent; color: #cbd5e1; border: 1px solid transparent;
      padding: 0.62rem 1.05rem; border-radius: 12px; font-weight: 700; font-size: 0.82rem;
      cursor: pointer; min-height: 42px; white-space: nowrap;
      transition: all 0.24s cubic-bezier(.16,1,.3,1);
    }
    .br-tab-btn:hover { background: rgba(212,175,55,0.12); color: #fbf0ca; border-color: rgba(212,175,55,0.28); }
    .br-tab-btn.active {
      background: linear-gradient(135deg, #fff6d2 0%, #D4AF37 55%, #9c7410 100%);
      color: #0e0c14; border-color: rgba(255,255,255,0.75);
      box-shadow: 0 6px 18px rgba(212,175,55,0.32);
    }

    /* Flagship Spotlight (#1 Promenade & #2 Altius) */
    .br-spotlight-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 1.25rem; margin: 0 0 1.5rem; }
    .br-spotlight {
      position: relative; background: #120f1c;
      border: 1.5px solid rgba(212,175,55,0.52); border-radius: 20px; overflow: hidden;
      display: flex; flex-direction: column;
      box-shadow: 0 20px 46px rgba(0,0,0,0.55), 0 0 28px rgba(212,175,55,0.08);
      transition: transform 0.35s cubic-bezier(.16,1,.3,1), box-shadow 0.35s ease, border-color 0.35s ease;
    }
    .br-spotlight:hover {
      transform: translateY(-6px); border-color: #fbf0ca;
      box-shadow: 0 28px 60px rgba(0,0,0,0.68), 0 0 38px rgba(212,175,55,0.22);
    }
    .br-spotlight-media { position: relative; aspect-ratio: 16 / 9; overflow: hidden; background: #0e0c14; }
    .br-spotlight-media img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.6s ease; }
    .br-spotlight:hover .br-spotlight-media img { transform: scale(1.06); }
    .br-spotlight-media::after {
      content: ""; position: absolute; inset: 0;
      background: linear-gradient(180deg, rgba(12,10,18,0.05) 35%, rgba(12,10,18,0.88) 100%);
    }
    .br-rank-tag {
      position: absolute; top: 14px; left: 14px; z-index: 3;
      background: linear-gradient(135deg, #fff6d2 0%, #D4AF37 60%, #9c7410 100%);
      color: #0e0c14; font-size: 0.7rem; font-weight: 900; letter-spacing: 0.08em; text-transform: uppercase;
      padding: 0.32rem 0.78rem; border-radius: 999px; box-shadow: 0 4px 14px rgba(0,0,0,0.45);
    }
    .br-rank-tag.silver {
      background: linear-gradient(135deg, #4A0808 0%, #7d1313 100%);
      color: #fbf0ca; border: 1px solid var(--gold);
    }
    .br-spotlight-rera {
      position: absolute; top: 14px; right: 14px; z-index: 3;
      background: rgba(14,12,20,0.78); backdrop-filter: blur(8px);
      color: #fbf0ca; border: 1px solid rgba(212,175,55,0.45);
      font-size: 0.7rem; font-weight: 700; padding: 0.3rem 0.7rem; border-radius: 999px;
    }
    .br-spotlight-body { padding: 1.35rem 1.45rem 1.45rem; flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 0.9rem; }
    .br-spotlight-title { margin: 0; font-family: 'Playfair Display', Georgia, serif; font-size: 1.42rem; color: #fff; line-height: 1.25; }
    .br-spotlight-sub { margin: 0.3rem 0 0; font-size: 0.9rem; color: #cbd5e1; line-height: 1.5; }
    .br-spec-chips { display: flex; flex-wrap: wrap; gap: 0.45rem; margin-top: 0.85rem; }
    .br-spec-chip {
      font-size: 0.74rem; font-weight: 600; color: #e2e8f0;
      background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12);
      padding: 0.28rem 0.65rem; border-radius: 8px;
    }
    .br-spotlight-foot {
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 0.75rem;
      padding-top: 0.95rem; border-top: 1px solid rgba(212,175,55,0.2);
    }
    .br-price-big { font-size: 1.22rem; font-weight: 800; color: var(--gold-light); line-height: 1.15; }
    .br-price-big small { display: block; font-size: 0.7rem; font-weight: 600; color: #94a3b8; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 0.15rem; }
    .br-foot-btns { display: flex; gap: 0.5rem; flex-wrap: wrap; }
    .br-btn-sm {
      padding: 0.55rem 1rem; border-radius: 999px; font-size: 0.78rem; font-weight: 800;
      text-decoration: none; display: inline-flex; align-items: center; gap: 0.35rem; min-height: 40px;
      background: linear-gradient(135deg, #fff6d2, #D4AF37); color: #0e0c14 !important;
      transition: transform 0.2s ease;
    }
    .br-btn-sm:hover { transform: translateY(-1px); }
    .br-btn-ghost {
      padding: 0.55rem 0.95rem; border-radius: 999px; font-size: 0.78rem; font-weight: 700;
      text-decoration: none; display: inline-flex; align-items: center; min-height: 40px;
      background: rgba(255,255,255,0.05); color: #fbf0ca !important; border: 1px solid rgba(212,175,55,0.45);
    }
    .br-btn-ghost:hover { background: rgba(212,175,55,0.16); }

    /* Secondary Cluster Grid */
    .br-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(265px, 1fr)); gap: 1.15rem; margin: 1.15rem 0 0; }
    .br-card {
      background: linear-gradient(180deg, #171422 0%, #110e19 100%);
      border: 1px solid rgba(212,175,55,0.24);
      border-radius: 18px; overflow: hidden; text-decoration: none; color: inherit;
      display: flex; flex-direction: column;
      transition: transform 0.3s cubic-bezier(.16,1,.3,1), border-color 0.3s ease, box-shadow 0.3s ease;
    }
    .br-card:hover {
      transform: translateY(-5px); border-color: rgba(212,175,55,0.8);
      box-shadow: 0 20px 42px rgba(0,0,0,0.55), 0 0 22px rgba(212,175,55,0.15);
    }
    .br-card-media { position: relative; aspect-ratio: 16 / 10; overflow: hidden; background: #0e0c14; }
    .br-card-img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.55s ease; }
    .br-card:hover .br-card-img { transform: scale(1.06); }
    .br-card-rank {
      position: absolute; top: 10px; left: 10px;
      background: rgba(14,12,20,0.82); backdrop-filter: blur(8px);
      color: var(--gold-light); border: 1px solid rgba(212,175,55,0.4);
      font-size: 0.68rem; font-weight: 800; padding: 0.24rem 0.6rem; border-radius: 999px; letter-spacing: 0.05em;
    }
    .br-card-body { padding: 1.15rem 1.2rem 1.2rem; flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 0.85rem; }
    .br-card-body h3 { margin: 0 0 0.35rem; color: #fff; font-size: 1.07rem; line-height: 1.3; }
    .br-card-meta { font-size: 0.84rem; color: #b8c2d3; margin: 0; line-height: 1.48; }
    .br-badge-row {
      display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; font-size: 0.75rem;
      padding-top: 0.75rem; border-top: 1px solid rgba(255,255,255,0.08);
    }
    .br-rera-badge { background: rgba(212,175,55,0.1); color: var(--gold-light); border: 1px solid rgba(212,175,55,0.32); padding: 0.24rem 0.6rem; border-radius: 999px; font-weight: 700; }
    .br-price-badge { background: linear-gradient(135deg, #7d1313, #4A0808); color: #fbf0ca; border: 1px solid rgba(212,175,55,0.35); padding: 0.24rem 0.68rem; border-radius: 999px; font-weight: 800; }
    @media (max-width: 768px) {
      .br-spotlight-grid { grid-template-columns: 1fr; }
      .br-spotlight-body { padding: 1.15rem; }
    }

    /* Dark Luxury Tables */
    .br-table-wrap { overflow-x: auto; border-radius: 12px; border: 1px solid var(--border-gold); margin: 1.25rem 0; }
    table { width: 100%; border-collapse: collapse; font-size: 0.92rem; background: #14111d; }
    th { background: linear-gradient(90deg, #4A0808, #6B0D0D); color: #fbf0ca; text-align: left; padding: 12px 14px; font-weight: 700; }
    td { padding: 11px 14px; border-bottom: 1px solid rgba(255,255,255,0.08); color: #e2e8f0; }
    tr:hover td { background: rgba(212,175,55,0.05); }

    /* FAQ Accordion */
    details {
      background: #14111d; border: 1px solid rgba(212,175,55,0.28);
      border-radius: 10px; padding: 0.95rem 1.15rem; margin-bottom: 0.75rem;
    }
    summary { font-weight: 700; color: var(--gold-light); cursor: pointer; }
    details p { color: #cbd5e1; margin: 0.6rem 0 0; }

    /* Compact Luxury Form */
    .br-form-wrap { max-width: 680px; margin: 2.25rem auto; }
    .br-form-box {
      background: linear-gradient(160deg, #1a1726 0%, #12101a 100%);
      border: 1.5px solid var(--gold); border-radius: 20px; padding: 1.85rem 2rem;
      box-shadow: 0 24px 60px rgba(0,0,0,0.65);
    }
    .br-form-box h2 { color: var(--gold-light); margin-top: 0; font-family: 'Playfair Display', Georgia, serif; }
    .br-form-box label { display: block; font-size: 0.78rem; font-weight: 700; color: var(--gold); text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 0.35rem; }
    .br-form-box input, .br-form-box select {
      width: 100%; padding: 0.8rem 0.95rem; border-radius: 10px;
      border: 1px solid rgba(212,175,55,0.35); background: #0e0c14; color: #fff;
      margin-bottom: 1rem; font-size: 0.95rem; min-height: 46px;
    }
    .br-form-box button {
      background: linear-gradient(135deg, #fff8dc 0%, #D4AF37 50%, #996515 100%);
      color: #0e0c14; border: none; padding: 0.9rem 1.5rem; border-radius: 50px;
      font-weight: 800; text-transform: uppercase; letter-spacing: 0.06em; cursor: pointer; font-size: 0.92rem; width: 100%; min-height: 48px;
    }

    /* Sticky Mobile Bar */
    .br-mobile-dock {
      position: fixed; bottom: 0; left: 0; right: 0; z-index: 1200;
      background: rgba(14,12,20,0.96); backdrop-filter: blur(14px);
      border-top: 1.5px solid var(--gold); padding: 0.55rem 0.85rem;
      display: none; gap: 0.6rem;
    }
    .br-mobile-dock a {
      flex: 1; text-align: center; padding: 0.65rem 0.5rem; border-radius: 50px;
      font-weight: 800; font-size: 0.82rem; text-decoration: none; min-height: 44px; display: flex; align-items: center; justify-content: center;
    }
    @media (max-width: 768px) {
      .br-hero-media { height: 230px; }
      .br-hero-content { padding: 1.25rem; margin-top: -3.2rem; }
      .br-section { padding: 1.25rem; }
      .br-mobile-dock { display: flex; }
    }

    /* Footer */
    .br-footer {
      background: #09080d; color: #94a3b8; padding: 2.25rem 1.25rem;
      margin-top: 3rem; border-top: 1.5px solid var(--border-gold); font-size: 0.86rem;
    }
    .br-footer-inner { max-width: 1200px; margin: 0 auto; }
  </style>
"""

CLUSTER_CARDS_SECTION = """
<section class="br-section" id="blue-ridge-cluster-mesh">
  <div class="br-section-head">
    <div>
      <span class="br-eyebrow">138-Acre Hinjewadi Phase 1 Portfolio</span>
      <h2>Paranjape Blue Ridge Projects &amp; Clusters</h2>
      <p style="margin:0.3rem 0 0;color:#b8c2d3;font-size:0.95rem;max-width:720px;">Anchored by <strong>The Promenade</strong> (Mula Riverfront) and <strong>The Altius</strong> (Golf-Facing Sky Tower) &mdash; filter by configuration, possession status, or lifestyle zone below.</p>
    </div>
    <a class="br-btn-ghost" href="/paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing/">Compare All Floor Plans &rarr;</a>
  </div>

  <div class="br-tabs-shell" role="tablist" aria-label="Filter Blue Ridge Projects">
    <div class="br-tabs">
      <button class="br-tab-btn active" onclick="filterBR('all', this)">All Projects (10)</button>
      <button class="br-tab-btn" onclick="filterBR('flagship', this)">Featured Luxury</button>
      <button class="br-tab-btn" onclick="filterBR('1bhk', this)">1 BHK (₹65 Lacs*)</button>
      <button class="br-tab-btn" onclick="filterBR('2bhk', this)">2 &amp; 3 BHK</button>
      <button class="br-tab-btn" onclick="filterBR('luxury', this)">4 &amp; 5 BHK</button>
      <button class="br-tab-btn" onclick="filterBR('ready', this)">Ready / Resale</button>
      <button class="br-tab-btn" onclick="filterBR('lifestyle', this)">Plans, Golf &amp; SEZ</button>
    </div>
  </div>

  <!-- Top Highlighted Flagships: #1 The Promenade, #2 The Altius -->
  <div class="br-spotlight-grid" id="br-spotlight-grid">
    <article class="br-spotlight br-item" data-cat="flagship 2bhk luxury">
      <div class="br-spotlight-media">
        <span class="br-rank-tag">#1 Flagship Waterfront</span>
        <span class="br-spotlight-rera">MahaRERA: P52100029952</span>
        <img src="/images/blue-ridge-the-promenade.webp" alt="The Promenade Mula Riverfront 3 and 4 BHK Luxury Towers at Paranjape Blue Ridge Hinjewadi" width="800" height="450" loading="eager">
      </div>
      <div class="br-spotlight-body">
        <div>
          <h3 class="br-spotlight-title">The Promenade Residences</h3>
          <p class="br-spotlight-sub">32-storey Mula Riverfront signature wing offering 3 &amp; 4 BHK waterfront residences with low-density privacy (only 3 homes per floor) and 3-meter ceiling heights.</p>
          <div class="br-spec-chips">
            <span class="br-spec-chip">3 &amp; 4 BHK Riverfront</span>
            <span class="br-spec-chip">1,316 &ndash; 1,718 sq.ft</span>
            <span class="br-spec-chip">3 Homes / Floor</span>
            <span class="br-spec-chip">32 Storeys</span>
          </div>
        </div>
        <div class="br-spotlight-foot">
          <div class="br-price-big"><small>Indicative 2026 Price*</small>₹1.65 Cr* &ndash; ₹2.50 Cr*+</div>
          <div class="br-foot-btns">
            <a class="br-btn-sm" href="/paranjape-blue-ridge-hinjewadi/the-promenade/">Explore Promenade &rarr;</a>
            <a class="br-btn-ghost" href="#enquire-blue-ridge">Cost Sheet</a>
          </div>
        </div>
      </div>
    </article>

    <article class="br-spotlight br-item" data-cat="flagship 2bhk luxury">
      <div class="br-spotlight-media">
        <span class="br-rank-tag silver">#2 Signature Sky Tower</span>
        <span class="br-spotlight-rera">MahaRERA: P52100078116</span>
        <img src="/images/blue-ridge-the-altius.webp" alt="The Altius Tower 26 R7 3 4 and 5 BHK Luxury Tower at Paranjape Blue Ridge Hinjewadi" width="800" height="450" loading="eager">
      </div>
      <div class="br-spotlight-body">
        <div>
          <h3 class="br-spotlight-title">The Altius (Tower 26 / R7)</h3>
          <p class="br-spotlight-sub">Rising G+36/39 storeys with Mivan shear-wall engineering, 3-side open ventilation, double-height lobbies, and panoramic Pinewoods 9-Hole Golf Course views.</p>
          <div class="br-spec-chips">
            <span class="br-spec-chip">3, 4 &amp; 5 BHK Sky Homes</span>
            <span class="br-spec-chip">1,222 &ndash; 2,740 sq.ft</span>
            <span class="br-spec-chip">Mivan Tech</span>
            <span class="br-spec-chip">G+36/39 Storeys</span>
          </div>
        </div>
        <div class="br-spotlight-foot">
          <div class="br-price-big"><small>Indicative 2026 Price*</small>₹1.61 Cr* &ndash; ₹3.95 Cr*+</div>
          <div class="br-foot-btns">
            <a class="br-btn-sm" href="/paranjape-blue-ridge-hinjewadi/the-altius/">Explore Altius &rarr;</a>
            <a class="br-btn-ghost" href="#enquire-blue-ridge">Cost Sheet</a>
          </div>
        </div>
      </div>
    </article>
  </div>

  <!-- Ordered Project & Cluster Portfolio -->
  <div class="br-grid" id="br-cluster-grid">
    <a class="br-card br-item" data-cat="flagship 2bhk luxury" href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/">
      <div class="br-card-media">
        <span class="br-card-rank">#3 &bull; 41 Storeys</span>
        <img class="br-card-img" src="/images/blue-ridge-ridges-41.webp" alt="The Ridges 41 Storey Sky Towers at Paranjape Blue Ridge Hinjewadi Pune" width="600" height="375" loading="lazy">
      </div>
      <div class="br-card-body">
        <div>
          <h3>The Ridges 41</h3>
          <p class="br-card-meta">2, 3 &amp; 4 BHK sky towers (880&ndash;2,484+ sq.ft) with golf &amp; river views</p>
        </div>
        <div class="br-badge-row"><span class="br-rera-badge">P52100055581</span><span class="br-price-badge">₹1.15 Cr*+</span></div>
      </div>
    </a>

    <a class="br-card br-item" data-cat="1bhk ready" href="/paranjape-blue-ridge-hinjewadi/the-lofts/">
      <div class="br-card-media">
        <span class="br-card-rank">#4 &bull; High Rental ROI</span>
        <img class="br-card-img" src="/images/blue-ridge-view.webp" alt="Blue Ridge The Lofts 1 BHK and Studio Apartments Hinjewadi Phase 1 Pune" width="600" height="375" loading="lazy">
      </div>
      <div class="br-card-body">
        <div>
          <h3>The Lofts (1 BHK &amp; Studio)</h3>
          <p class="br-card-meta">390&ndash;510 sq.ft high-ceiling urban lofts &bull; Walk to Blue Ridge IT SEZ</p>
        </div>
        <div class="br-badge-row"><span class="br-rera-badge">P52100000060</span><span class="br-price-badge">₹65 Lacs*+</span></div>
      </div>
    </a>

    <a class="br-card br-item" data-cat="2bhk ready" href="/paranjape-blue-ridge-hinjewadi/orion-towers/">
      <div class="br-card-media">
        <span class="br-card-rank">#5 &bull; Ready Possession</span>
        <img class="br-card-img" src="/images/blue-ridge-life-1.webp" alt="Orion Towers 15 16 and 17 at Paranjape Blue Ridge Hinjewadi Pune" width="600" height="375" loading="lazy">
      </div>
      <div class="br-card-body">
        <div>
          <h3>Orion (Towers 15, 16 &amp; 17)</h3>
          <p class="br-card-meta">Spacious ready &amp; resale 2 &amp; 3 BHK homes (741&ndash;1,331 sq.ft)</p>
        </div>
        <div class="br-badge-row"><span class="br-rera-badge">P52100021945</span><span class="br-price-badge">₹90 L* &ndash; ₹1.85 Cr*</span></div>
      </div>
    </a>

    <a class="br-card br-item" data-cat="2bhk luxury ready" href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/">
      <div class="br-card-media">
        <span class="br-card-rank">#6 &bull; Golf &amp; River</span>
        <img class="br-card-img" src="/images/blue-ridge-life-2.webp" alt="Blue Ridge Project C and Project E Towers 18 19 24 25 Hinjewadi Pune" width="600" height="375" loading="lazy">
      </div>
      <div class="br-card-body">
        <div>
          <h3>Project C &amp; E (T18, T19, T24, T25)</h3>
          <p class="br-card-meta">2, 3 &amp; 4 BHK golf &amp; waterfront high-rise residences</p>
        </div>
        <div class="br-badge-row"><span class="br-rera-badge">P52100000054 / 16328</span><span class="br-price-badge">₹98 L* &ndash; ₹2.40 Cr*</span></div>
      </div>
    </a>

    <a class="br-card br-item" data-cat="1bhk 2bhk luxury lifestyle" href="/paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing/">
      <div class="br-card-media">
        <span class="br-card-rank">Cost Sheets</span>
        <img class="br-card-img" src="/images/blue-ridge-promenade-3bhk-plan.webp" alt="Paranjape Blue Ridge Floor Plans and 2026 Price Sheet Hinjewadi Pune" width="600" height="375" loading="lazy">
      </div>
      <div class="br-card-body">
        <div>
          <h3>Floor Plans &amp; 2026 Price Sheet</h3>
          <p class="br-card-meta">Complete carpet area matrix (390 to 2,740 sq.ft)</p>
        </div>
        <div class="br-badge-row"><span class="br-rera-badge">All Typologies</span><span class="br-price-badge">2026 Rates</span></div>
      </div>
    </a>

    <a class="br-card br-item" data-cat="lifestyle" href="/paranjape-blue-ridge-hinjewadi/amenities-golf-club-school/">
      <div class="br-card-media">
        <span class="br-card-rank">Operational</span>
        <img class="br-card-img" src="/images/blue-ridge-golf-pathway.webp" alt="Paranjape Blue Ridge 9-Hole Golf Course Boat Club and ICSE School Hinjewadi" width="600" height="375" loading="lazy">
      </div>
      <div class="br-card-body">
        <div>
          <h3>Golf Course, Club &amp; ICSE School</h3>
          <p class="br-card-meta">9-Hole Golf, Mula River Boat Club &amp; Blue Ridge Public School</p>
        </div>
        <div class="br-badge-row"><span class="br-rera-badge">138 Acres</span><span class="br-price-badge">Lifestyle Hub</span></div>
      </div>
    </a>

    <a class="br-card br-item" data-cat="lifestyle" href="/paranjape-blue-ridge-hinjewadi/master-layout-and-sez/">
      <div class="br-card-media">
        <span class="br-card-rank">Master Plan</span>
        <img class="br-card-img" src="/images/blue-ridge-promenade-map.webp" alt="Paranjape Blue Ridge 138-Acre Master Layout Plan and IT SEZ Hinjewadi Phase 1" width="600" height="375" loading="lazy">
      </div>
      <div class="br-card-body">
        <div>
          <h3>138-Acre Master Layout &amp; IT SEZ</h3>
          <p class="br-card-meta">SEZ walk-to-work zoning &amp; Metro Line 3 access</p>
        </div>
        <div class="br-badge-row"><span class="br-rera-badge">Walk-to-Work</span><span class="br-price-badge">Zoning Map</span></div>
      </div>
    </a>

    <a class="br-card br-item" data-cat="flagship 1bhk 2bhk luxury ready" href="/paranjape-blue-ridge-hinjewadi/">
      <div class="br-card-media">
        <span class="br-card-rank">Overview</span>
        <img class="br-card-img" src="/images/blue-ridge-township-hero.webp" alt="Paranjape Blue Ridge 138-Acre Integrated Township Aerial View Hinjewadi Phase 1 Pune" width="600" height="375" loading="lazy">
      </div>
      <div class="br-card-body">
        <div>
          <h3>Blue Ridge Township Hub</h3>
          <p class="br-card-meta">Complete 138-acre SEZ + residential overview &amp; RERA registry</p>
        </div>
        <div class="br-badge-row"><span class="br-rera-badge">138 Acres</span><span class="br-price-badge">₹65 Lacs*+</span></div>
      </div>
    </a>
  </div>
  <p style="font-size:0.86rem;color:#94a3b8;margin:1.35rem 0 0;">Also explore our flagship green township: <a href="/" style="color:#D4AF37;font-weight:700;">Paranjape Forest Trails, Bhugaon (190 Acres)</a> &bull; <a href="/paranjape-forest-trails-township-bhugaon-blogs/paranjape-forest-trails-vs-blue-ridge/" style="color:#fbf0ca;">Forest Trails vs. Blue Ridge Comparison</a>.</p>
</section>
<script>
function filterBR(cat, btn) {
  document.querySelectorAll('.br-tab-btn').forEach(function(b){ b.classList.remove('active'); });
  if (btn) btn.classList.add('active');
  document.querySelectorAll('.br-item').forEach(function(item){
    var cats = (item.getAttribute('data-cat') || '').split(' ');
    var show = (cat === 'all' || cats.indexOf(cat) !== -1);
    item.style.display = show ? 'flex' : 'none';
  });
}
</script>
"""

SHARED_SPECS_SECTION = """
<section class="br-section">
  <h2>Engineering Specifications, Bank APF &amp; Hinjewadi Phase 1 Connectivity</h2>
  <p>Developed by <strong>Paranjape Schemes (Construction) Ltd</strong> across 138 contiguous acres in Hinjewadi Phase 1, every tower cluster at Blue Ridge combines seismic-compliant high-rise construction with walk-to-work SEZ convenience:</p>
  <div class="br-grid">
    <div class="br-card" style="padding:1.25rem;">
      <h3 style="margin-top:0;">RCC &amp; High-Rise Structure</h3>
      <p style="margin:0;font-size:0.9rem;color:#cbd5e1;">Earthquake-resistant RCC / Mivan shear-wall high-rise engineering (up to 31–41 storeys) built for Pune Seismic Zone-III with weather-shield exterior texture paint.</p>
    </div>
    <div class="br-card" style="padding:1.25rem;">
      <h3 style="margin-top:0;">Interiors &amp; Finishes</h3>
      <p style="margin:0;font-size:0.9rem;color:#cbd5e1;">Large-format vitrified flooring in living/bedrooms, anti-skid tiles in decks &amp; baths, anodized/UPVC sliding windows, and laminated main doors with video door phone.</p>
    </div>
    <div class="br-card" style="padding:1.25rem;">
      <h3 style="margin-top:0;">Kitchen, Bath &amp; Smart Infra</h3>
      <p style="margin:0;font-size:0.9rem;color:#cbd5e1;">Granite kitchen counter with SS sink, solar-heated master bath water, branded CP fittings, high-speed stretcher elevators, 100% DG backup for common areas, and STP recycling.</p>
    </div>
    <div class="br-card" style="padding:1.25rem;">
      <h3 style="margin-top:0;">Hinjewadi Phase 1 &amp; Bank APF</h3>
      <p style="margin:0;font-size:0.9rem;color:#cbd5e1;">0–5 mins to Blue Ridge IT SEZ, immediate Pune Metro Line 3 access, 6–8 mins to Mumbai–Pune Expressway, and pre-approved loans from SBI, HDFC, ICICI &amp; Axis Bank.</p>
    </div>
  </div>
</section>
"""

ENQUIRY_FORM_SECTION = """
<div class="br-form-wrap" id="enquire-blue-ridge">
  <section class="br-form-box">
    <h2>Request Blue Ridge Floor Plans, Cost Sheet &amp; Site Visit</h2>
    <p style="color:#cbd5e1;margin-top:0;font-size:0.94rem;">Connect with our <a href="tel:+917744009295" aria-label="Call Sales Advisory Desk" style="color:#D4AF37;font-weight:700;text-decoration:none;">&#128222; Sales Advisory Desk</a> or <a href="https://wa.me/917744009295?text=Hi%2C%20I%20am%20interested%20in%20Paranjape%20Blue%20Ridge%20Hinjewadi." target="_blank" rel="noopener" aria-label="WhatsApp Sales Advisory Desk" style="color:#25D366;font-weight:700;text-decoration:none;">&#128172; WhatsApp Desk</a> for unit availability, RERA certificates, and guided Hinjewadi Phase 1 tours.</p>
    <form action="/api/lead-capture" method="POST">
      <input type="hidden" name="project" value="Paranjape Blue Ridge Hinjewadi"/>
      <label for="br-name">Full Name *</label>
      <input id="br-name" name="name" type="text" required placeholder="Enter your full name" autocomplete="name"/>
      <label for="br-phone">Mobile Number *</label>
      <input id="br-phone" name="phone" type="tel" required placeholder="+91 98XXXXXXXX" autocomplete="tel" inputmode="tel"/>
      <label for="br-cluster">Preferred Cluster / Configuration</label>
      <select id="br-cluster" name="interest">
        <option value="Blue Ridge - The Promenade (3, 4 BHK Waterfront)">#1 The Promenade (3 &amp; 4 BHK Riverfront — ₹1.65 Cr*+)</option>
        <option value="Blue Ridge - The Altius Tower 26 (3, 4, 5 BHK)">#2 The Altius Tower 26 / R7 (3, 4 &amp; 5 BHK — ₹1.61 Cr*+)</option>
        <option value="Blue Ridge - The Ridges 41 (2, 3, 4 BHK)">#3 The Ridges 41 (2, 3 &amp; 4 BHK Sky Towers — ₹1.15 Cr*+)</option>
        <option value="Blue Ridge - The Lofts (1 BHK / Studio)">#4 The Lofts (1 BHK &amp; Studio — ₹65 Lacs* Onwards)</option>
        <option value="Blue Ridge - Orion Towers 15-17 (2, 3 BHK)">#5 Orion Towers 15, 16, 17 (2 &amp; 3 BHK — ₹90 L*+)</option>
        <option value="Blue Ridge - Project C &amp; E Towers 18-25">#6 Towers 18, 19, 24 &amp; 25 (2, 3 &amp; 4 BHK — ₹98 L*+)</option>
        <option value="Blue Ridge - Floor Plans &amp; Cost Sheet">Complete Floor Plans &amp; 2026 Price Sheet</option>
      </select>
      <button type="submit">Request Verified Brochure &amp; Site Visit &rarr;</button>
      <p style="font-size:0.78rem;color:#94a3b8;margin:0.85rem 0 0;text-align:center;">By submitting, you agree to our <a href="/privacy-policy/" style="color:#D4AF37;text-decoration:underline;">Privacy Policy</a> and authorize verified updates via Call/WhatsApp.</p>
    </form>
  </section>
</div>
"""

PAGES = [
    {
        "slug": "paranjape-blue-ridge-hinjewadi",
        "hero_img": "/images/blue-ridge-township-hero.webp",
        "title": "Paranjape Blue Ridge | 1–5 BHK from ₹65 Lacs* | Hinjewadi Phase 1",
        "meta_desc": "Paranjape Blue Ridge — 138-acre IT SEZ & golf township in Hinjewadi Phase 1, Pune. #1 The Promenade, #2 The Altius, Ridges 41 & The Lofts (1 BHK ₹65 Lacs* Onwards). Floor plans, price & MahaRERA.",
        "keywords": "Paranjape Blue Ridge, Blue Ridge, Blue Ridge Pune, Paranjape Blue Ridge Hinjewadi, Paranjape Blue Ridge price, Paranjape Blue Ridge floor plan, The Promenade Blue Ridge, The Altius Blue Ridge, The Ridges 41, The Lofts 1 BHK 65 Lacs, Orion Towers, Blue Ridge MahaRERA, Paranjape Schemes",
        "h1": "Paranjape Blue Ridge — 138-Acre Township, Hinjewadi Phase 1",
        "pill": "138-Acre Integrated Township • Hinjewadi Phase 1, Pune 411057",
        "hero_lead": "Developed by Paranjape Schemes (Construction) Ltd inside Rajiv Gandhi Infotech Park, Paranjape Blue Ridge combines walk-to-work IT SEZ campuses, high-rise residential clusters (up to 41 storeys), a 9-hole golf course, a Mula River boat club, and Blue Ridge Public School (ICSE).",
        "stats": [
            ("138 Acres", "Integrated Township Scale"),
            ("₹65 Lacs* Onwards", "1 BHK (₹65 Lacs* Onwards) to 5 BHK Sky Homes"),
            ("9-Hole Golf &amp; SEZ", "Operational School, Club &amp; Marina"),
            ("Multi-Phase MahaRERA", "P52100055581 • P52100021945 • P52100000060")
        ],
        "body": """
<section class="br-section">
  <h2>Complete Paranjape Blue Ridge Cluster &amp; MahaRERA Registry (2026)</h2>
  <p>Because Paranjape Blue Ridge spans 138 acres across residential sectors, commercial SEZ zones, and waterfront recreational greens, MahaRERA registrations are issued cluster-by-cluster. Below is the complete verified registry of residential clusters inside the township:</p>
  <div class="br-table-wrap">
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
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/the-promenade/">#1 The Promenade Residences</a></strong></td>
          <td>32-Storey Riverfront Wing</td>
          <td>3 &amp; 4 BHK Waterfront Homes</td>
          <td>1,316 – 1,718 sq.ft</td>
          <td>₹1.65 Cr* – ₹2.50 Cr*+</td>
          <td>P52100029952</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/the-altius/">#2 The Altius (Tower 26 / R7)</a></strong></td>
          <td>G+36/39-Storey Luxury Tower</td>
          <td>3, 4 &amp; 5 BHK Sky Residences</td>
          <td>1,222 – 2,740 sq.ft</td>
          <td>₹1.61 Cr* – ₹3.95 Cr*+</td>
          <td>P52100078116</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/">#3 The Ridges 41</a></strong></td>
          <td>41-Storey Sky Towers</td>
          <td>2, 3 &amp; 4 BHK Sky Homes</td>
          <td>880 – 2,484+ sq.ft</td>
          <td>₹1.15 Cr* – ₹2.85 Cr*+</td>
          <td>P52100055581</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/the-lofts/">#4 Blue Ridge — The Lofts</a></strong></td>
          <td>Dedicated Loft Wing</td>
          <td>1 BHK &amp; Studio Lofts</td>
          <td>390 – 510 sq.ft</td>
          <td>₹65 Lacs* Onwards</td>
          <td>P52100000060</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/orion-towers/">#5 Orion at Blue Ridge</a></strong></td>
          <td>Towers 15, 16 &amp; 17</td>
          <td>2 &amp; 3 BHK Apartments</td>
          <td>741 – 1,331 sq.ft</td>
          <td>₹90 L* – ₹1.85 Cr*</td>
          <td>P52100021945</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/">#6 Project C at Blue Ridge</a></strong></td>
          <td>Towers T18 &amp; T19</td>
          <td>2 &amp; 3 BHK River/Golf Flats</td>
          <td>850 – 1,350 sq.ft</td>
          <td>₹98 L* – ₹1.95 Cr*</td>
          <td>P52100000054</td>
        </tr>
        <tr>
          <td><strong><a href="/paranjape-blue-ridge-hinjewadi/towers-18-19-24-25/">#7 Project E at Blue Ridge</a></strong></td>
          <td>Towers T24 &amp; T25</td>
          <td>2, 3 &amp; 4 BHK High-Rise</td>
          <td>920 – 2,150 sq.ft</td>
          <td>₹1.10 Cr* – ₹2.40 Cr*</td>
          <td>P52100016328</td>
        </tr>
      </tbody>
    </table>
  </div>
  <p style="font-size:0.84rem;color:#94a3b8;">*Prices marked with an asterisk are indicative starting estimates based on 2026 market/developer tranches and exclude stamp duty, registration, GST, floor rise, and PLC. Always verify tower-specific registration details on <a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener noreferrer">maharera.maharashtra.gov.in</a>.</p>
</section>

<section class="br-section">
  <h2>138-Acre Master Layout Architecture: Four Integrated Zones</h2>
  <p>Unlike standalone apartment complexes in Wakad or Baner, Paranjape Blue Ridge was master-planned as a complete walk-to-work urban township along the Mula River in Hinjewadi Phase 1:</p>
  <ul>
    <li><strong>Zone 1 — Blue Ridge Special Economic Zone (IT SEZ):</strong> Houses Grade-A commercial office towers hosting global IT/ITES employers, allowing residents to walk to work in 5 minutes with zero Hinjewadi traffic stress.</li>
    <li><strong>Zone 2 — Residential High-Rise &amp; Loft Clusters:</strong> 25+ residential towers spanning 1 BHK Lofts, 2 &amp; 3 BHK family apartments, and 4 &amp; 5 BHK luxury sky residences across Orion, Project C/E, and The Ridges 41.</li>
    <li><strong>Zone 3 — 9-Hole Golf Course &amp; Mula River Waterfront:</strong> Signature green lung featuring a 9-hole golf course, landscaped riverside promenade, boat club deck, and open jogging/cycling corridors.</li>
    <li><strong>Zone 4 — Education, Healthcare &amp; High-Street Retail:</strong> Operational <strong>Blue Ridge Public School (ICSE)</strong> inside the gates, daily convenience supermarkets, pharmacies, ATMs, cafes, and 5–10 min access to Ruby Hall Clinic Hinjewadi, Manipal Hospital, and Xion Mall.</li>
  </ul>
</section>
""",
        "faqs": [
            ("What are the MahaRERA numbers for Paranjape Blue Ridge Hinjewadi?", "Paranjape Blue Ridge is registered across multiple phase-wise MahaRERA IDs including The Ridges 41 (P52100055581), Orion Towers 15-17 (P52100021945), Project E Towers T24-T25 (P52100016328), Project C Towers T18-T19 (P52100000054), The Lofts (P52100000060), and luxury phases P52100029952 / P52100027419."),
            ("What configurations and prices are available at Blue Ridge Township?", "Configurations span 1 BHK & Studio Lofts (₹65 Lacs* Onwards), 2 BHK apartments (₹90 L*–₹1.25 Cr*), 3 BHK apartments (₹1.30 Cr*–₹2.00 Cr*), and 4 & 5 BHK sky residences (₹1.75 Cr*–₹2.85 Cr*+)."),
            ("Is there an operational school and golf course inside Blue Ridge?", "Yes. Blue Ridge Public School (ICSE curriculum), the 9-hole golf course, the Mula River boat club, and resident clubhouses are operational inside the 138-acre township.")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/the-lofts",
        "hero_img": "/images/blue-ridge-view.webp",
        "title": "Blue Ridge The Lofts Hinjewadi | 1 BHK & Studio Lofts | MahaRERA P52100000060",
        "meta_desc": "Paranjape Blue Ridge The Lofts in Hinjewadi Phase 1, Pune. Smart 1 BHK & Studio Lofts (390–510 sq.ft carpet) at ₹65 Lacs* Onwards. MahaRERA P52100000060. High IT rental yield.",
        "keywords": "Blue Ridge The Lofts, The Lofts Hinjewadi, 1 BHK Blue Ridge Hinjewadi, studio apartment Hinjewadi Phase 1, P52100000060",
        "h1": "Blue Ridge — The Lofts, Hinjewadi Phase 1 (1 BHK &amp; Studio Lofts)",
        "pill": "MahaRERA: P52100000060 • High-Yield IT Rental Cluster",
        "hero_lead": "Designed specifically for young IT professionals, tech executives, and rental investors in Hinjewadi Phase 1, The Lofts at Paranjape Blue Ridge combines high-ceiling loft architecture with full-height windows and complete 138-acre township privileges.",
        "stats": [
            ("P52100000060", "MahaRERA Registration"),
            ("₹65 Lacs* Onwards", "1 BHK Indicative Starting Price"),
            ("390 – 510 sq.ft", "RERA Carpet Area"),
            ("1 BHK / Studio", "High-Ceiling Loft Layouts")
        ],
        "body": """
<section class="br-section">
  <h2>The Lofts Architecture, Floor Plan Efficiency &amp; Investment Profile</h2>
  <p>Unlike cramped standalone 1 BHK units in Hinjewadi or Marunji, <strong>The Lofts at Paranjape Blue Ridge</strong> features contemporary loft-inspired spatial design with generous vertical volume, full-height glazing, and attached sit-out terraces.</p>
  <div class="br-table-wrap">
    <table>
      <thead><tr><th>Unit Type</th><th>Typical Carpet Area</th><th>Key Layout Features</th><th>Indicative 2026 Price*</th></tr></thead>
      <tbody>
        <tr><td><strong>Studio / Compact Loft</strong></td><td>390 – 440 sq.ft</td><td>Open living-sleeping studio, kitchenette, full-height window, attached bath</td><td>₹65 Lacs* Onwards</td></tr>
        <tr><td><strong>1 BHK Signature Loft</strong></td><td>450 – 510+ sq.ft</td><td>Separate bedroom zone, smart living-dining area, utility balcony</td><td>₹65 Lacs* Onwards</td></tr>
      </tbody>
    </table>
  </div>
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
            ("What is the carpet area and price of 1 BHK at The Lofts?", "Carpet areas range from 390 to 510 sq.ft (with larger built-up/terrace variants), with 1 BHK residences priced at ₹65 Lacs* Onwards depending on floor, view, and furnishing.")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/the-altius",
        "hero_img": "/images/blue-ridge-the-altius.webp",
        "title": "The Altius at Blue Ridge Hinjewadi | 3, 4 & 5 BHK | P52100078116",
        "meta_desc": "The Altius (Tower 26 / R7) at Paranjape Blue Ridge Township, Hinjewadi Phase 1 Pune. G+36/39 storey 3, 4 & 5 BHK luxury residences (1,222–2,740 sq.ft carpet) from ₹1.61 Cr*. MahaRERA P52100078116.",
        "keywords": "The Altius Blue Ridge, Paranjape The Altius Hinjewadi, Tower 26 R7 Blue Ridge, P52100078116, 3 BHK 4 BHK 5 BHK Blue Ridge Hinjewadi",
        "h1": "The Altius (Tower 26 / R7) at Paranjape Blue Ridge — 3, 4 &amp; 5 BHK Luxury Tower",
        "pill": "MahaRERA: P52100078116 • G+36/39 Storeys • Pinewoods Golf &amp; River Views",
        "hero_lead": "Rising G+36/39 storeys inside Paranjape Blue Ridge Township, Hinjewadi Phase 1, The Altius (Tower 26 / R7) delivers low-density 3-side open 3, 4 & 5 BHK luxury residences built with Mivan technology, double-height entrance lobbies, and panoramic Pinewoods Golf Course views.",
        "stats": [
            ("P52100078116", "MahaRERA Registration"),
            ("G + 36/39 Storeys", "3-Side Open Luxury Tower"),
            ("1,222 – 2,740 sq.ft", "3, 4 &amp; 5 BHK RERA Carpet"),
            ("₹1.61 Cr* – ₹3.95 Cr*+", "Indicative 2026 Price")
        ],
        "body": """
<section class="br-section">
  <h2>The Altius (Tower 26 / R7) Floor Plans, Carpet Areas &amp; Pricing (2026)</h2>
  <p>Crafted with monolithic Mivan construction technology, <strong>The Altius</strong> elevates vertical living in Hinjewadi Phase 1 with 3-side open residences, floor-to-ceiling glass windows, exclusive guest entry options, two walk-in wardrobes, and dedicated home-office alcoves:</p>
  <div class="br-table-wrap">
    <table>
      <thead><tr><th>Configuration</th><th>RERA Carpet Area</th><th>Luxury Layout Highlights</th><th>Indicative 2026 Price*</th></tr></thead>
      <tbody>
        <tr><td><strong>3 BHK Luxury Residence</strong></td><td>1,222 – 1,370 sq.ft</td><td>3-side open cross-ventilation, modular kitchen with chimney, wide deck</td><td>₹1.61 Cr* – ₹1.99 Cr*</td></tr>
        <tr><td><strong>4 BHK Grand Residence</strong></td><td>1,597 – 1,840 sq.ft</td><td>Exclusive guest entry, two walk-in wardrobes, home office option, golf/river view</td><td>₹2.30 Cr* – ₹2.65 Cr*</td></tr>
        <tr><td><strong>5 BHK Sky Penthouse</strong></td><td>~2,740 sq.ft</td><td>Expansive entertainment lounge, panoramic Pinewoods Golf &amp; Mula River decks</td><td>₹3.95 Cr*+</td></tr>
      </tbody>
    </table>
  </div>
  <h3>Exclusive Tower &amp; Blue Ridge Township Amenities</h3>
  <ul>
    <li><strong>Tower Privileges:</strong> Double-height grand entrance lobby, swimming pool with leisure deck, modern gymnasium, indoor games (pool &amp; billiards), multi-purpose hall, and multi-level car parking.</li>
    <li><strong>138-Acre Township Infrastructure:</strong> Pinewoods 9-hole golf course, Mula River marina/boat club, butterfly garden, Blue Ridge Public School (ICSE), captive power sub-station, and water treatment plants.</li>
    <li><strong>Expected Possession:</strong> January 2030 (per MahaRERA schedule).</li>
  </ul>
</section>
""",
        "faqs": [
            ("What is the MahaRERA number for The Altius at Paranjape Blue Ridge?", "The Altius (Tower 26 / R7) at Paranjape Blue Ridge Township is registered under MahaRERA ID P52100078116."),
            ("What configurations and prices are offered at The Altius Hinjewadi?", "The Altius offers 3 BHK (1,222–1,370 sq.ft carpet, ₹1.61 Cr*–₹1.99 Cr*), 4 BHK (1,597–1,840 sq.ft carpet, ₹2.30 Cr*–₹2.65 Cr*), and 5 BHK residences (~2,740 sq.ft carpet, ₹3.95 Cr*+)."),
            ("What is the expected possession date for The Altius?", "Expected possession for The Altius (P52100078116) is January 2030.")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/the-promenade",
        "hero_img": "/images/blue-ridge-the-promenade.webp",
        "title": "The Promenade at Paranjape Blue Ridge Hinjewadi | 3 & 4 BHK Waterfront | P52100029952",
        "meta_desc": "The Promenade Residences at Paranjape Blue Ridge Township, Hinjewadi Phase 1 Pune. 32-storey Mula Riverfront 3 & 4 BHK homes (1,316–1,718 sq.ft carpet) from ₹1.65 Cr*. MahaRERA P52100029952.",
        "keywords": "The Promenade Blue Ridge, Paranjape The Promenade Hinjewadi, The Promenade Residences Pune, 3 BHK 4 BHK waterfront Hinjewadi, P52100029952",
        "h1": "The Promenade at Paranjape Blue Ridge — 3 &amp; 4 BHK Mula Riverfront Residences",
        "pill": "MahaRERA: P52100029952 • 11 km Mula Riverfront • 3 Homes Per Floor",
        "hero_lead": "Perched along an uninterrupted 11-kilometer stretch of the Mula River inside Blue Ridge Township, Hinjewadi Phase 1, The Promenade offers 32-storey ultra-private waterfront residences with only 3 homes per floor and 3-meter floor-to-floor ceiling heights.",
        "stats": [
            ("P52100029952", "MahaRERA Registration"),
            ("32 Storeys • 3/Floor", "High-Privacy Floor Plate"),
            ("1,316 – 1,718 sq.ft", "3 &amp; 4 BHK RERA Carpet"),
            ("₹1.65 Cr* – ₹2.50 Cr*+", "Indicative 2026 Price")
        ],
        "body": """
<section class="br-section">
  <h2>The Promenade Waterfront Floor Plans, Ceiling Height &amp; Pricing (2026)</h2>
  <p>Designed for senior IT leaders and discerning West Pune families, <strong>The Promenade Residences</strong> pairs sweeping Mula Riverfront and 9-hole golf course vistas with rare architectural privacy — only <strong>3 apartments per floor</strong> and a generous <strong>3-meter floor-to-floor height</strong>.</p>
  <div class="br-table-wrap">
    <table>
      <thead><tr><th>Configuration</th><th>RERA Carpet Area</th><th>Architectural Highlights</th><th>Indicative 2026 Price*</th></tr></thead>
      <tbody>
        <tr><td><strong>3 BHK Waterfront Residence</strong></td><td>1,316 – 1,317 sq.ft</td><td>3-side open cross-ventilation, wide river/golf deck, 3m ceiling height, utility kitchen</td><td>₹1.65 Cr* – ₹1.80 Cr*+</td></tr>
        <tr><td><strong>4 BHK Waterfront Residence</strong></td><td>1,632 – 1,718 sq.ft</td><td>Corner panoramic riverfront living, master suite with deck, grand foyer &amp; staff room option</td><td>₹2.35 Cr* – ₹2.50 Cr*+</td></tr>
      </tbody>
    </table>
  </div>
  <h3>Signature Promenade &amp; Blue Ridge Township Privileges</h3>
  <ul>
    <li><strong>Grand Clubhouse &amp; Business Lounge:</strong> Dedicated conference rooms, co-working executive lounge, indoor games room, and multipurpose banquet hall.</li>
    <li><strong>Zen Gardens &amp; Waterfront Promenade:</strong> Landscaped riverside walking/jogging tracks, Zen meditation gardens, swimming pool, and Mula River boat club access.</li>
    <li><strong>Walk-to-Work &amp; Walk-to-School:</strong> Minutes on foot from Blue Ridge IT SEZ campuses, the 9-hole golf course, and Blue Ridge Public School (ICSE).</li>
  </ul>
</section>
""",
        "faqs": [
            ("What is the MahaRERA registration number for The Promenade at Blue Ridge?", "The Promenade Residences at Paranjape Blue Ridge Township is registered under MahaRERA ID P52100029952."),
            ("What are the carpet areas and prices for 3 & 4 BHK at The Promenade?", "3 BHK waterfront residences span approx. 1,316–1,317 sq.ft carpet starting ₹1.65 Cr*–₹1.80 Cr*+, while 4 BHK residences span approx. 1,632–1,718 sq.ft carpet starting ₹2.35 Cr*–₹2.50 Cr*+."),
            ("How many apartments are on each floor at The Promenade?", "Each floor plate at The Promenade features only 3 residences per floor with a 3-meter floor-to-floor height for maximum privacy and natural light.")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/the-ridges-41",
        "hero_img": "/images/blue-ridge-ridges-41.webp",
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
  <div class="br-table-wrap">
    <table>
      <thead><tr><th>Configuration</th><th>Indicative Carpet Area</th><th>Key Architectural Highlights</th><th>Indicative Price*</th></tr></thead>
      <tbody>
        <tr><td><strong>2 BHK Sky Residence</strong></td><td>880 – 1,027 sq.ft</td><td>Wide living-dining, deep balcony deck, modular kitchen utility</td><td>₹1.15 Cr* – ₹1.40 Cr*</td></tr>
        <tr><td><strong>3 BHK Panoramic Residence</strong></td><td>1,150 – 1,450 sq.ft</td><td>3-side open cross-ventilation, dual balconies, walk-in wardrobe space</td><td>₹1.55 Cr* – ₹2.05 Cr*</td></tr>
        <tr><td><strong>4 BHK Ultra-Luxury Suite</strong></td><td>1,900 – 2,484+ sq.ft</td><td>Expansive family lounge, panoramic golf/river deck, premium lobby</td><td>₹2.35 Cr* – ₹2.85 Cr*+</td></tr>
      </tbody>
    </table>
  </div>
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
        "hero_img": "/images/blue-ridge-life-1.webp",
        "title": "Blue Ridge Orion Towers 15, 16 & 17 Hinjewadi | 2 & 3 BHK | P52100021945",
        "meta_desc": "Orion at Paranjape Blue Ridge (Towers 15, 16, 17) in Hinjewadi Phase 1, Pune. 2 & 3 BHK apartments (741–1,331 sq.ft carpet) from ₹90 Lakhs*. MahaRERA P52100021945.",
        "keywords": "Blue Ridge Orion, Blue Ridge Towers 15 16 17, P52100021945, 2 BHK 3 BHK Blue Ridge Hinjewadi",
        "h1": "Orion at Paranjape Blue Ridge — Towers 15, 16 &amp; 17 (Hinjewadi Phase 1)",
        "pill": "MahaRERA: P52100021945 • Established Residential Cluster",
        "hero_lead": "Comprising Towers 15, 16, and 17 within the Blue Ridge township grid, Orion delivers spacious 2 & 3 BHK family apartments adjacent to central landscaped greens and Blue Ridge Public School.",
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
  <div class="br-table-wrap">
    <table>
      <thead><tr><th>Configuration</th><th>RERA Carpet Range</th><th>Bathrooms &amp; Balconies</th><th>Indicative 2026 Price*</th></tr></thead>
      <tbody>
        <tr><td><strong>2 BHK Family Apartment</strong></td><td>741 – 980 sq.ft</td><td>2 Bathrooms + 1–2 Balconies + Utility</td><td>₹90 L* – ₹1.22 Cr*</td></tr>
        <tr><td><strong>3 BHK Corner Apartment</strong></td><td>1,107 – 1,331 sq.ft</td><td>3 Bathrooms + Wide Living Deck + Utility</td><td>₹1.35 Cr* – ₹1.85 Cr*</td></tr>
      </tbody>
    </table>
  </div>
</section>
""",
        "faqs": [
            ("Which towers belong to Orion at Blue Ridge?", "Orion comprises Towers 15, 16, and 17 within Paranjape Blue Ridge Township, Hinjewadi Phase 1, registered under MahaRERA P52100021945."),
            ("What sizes are available in Blue Ridge Orion?", "Orion offers 2 BHK apartments (approx. 741–980 sq.ft carpet) and 3 BHK apartments (approx. 1,107–1,331 sq.ft carpet).")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/towers-18-19-24-25",
        "hero_img": "/images/blue-ridge-life-2.webp",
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
  <div class="br-table-wrap">
    <table>
      <thead><tr><th>Registered Phase</th><th>Towers</th><th>MahaRERA ID</th><th>Typologies &amp; Carpet Range</th><th>Indicative 2026 Price*</th></tr></thead>
      <tbody>
        <tr><td><strong>Blue Ridge Project C</strong></td><td>Towers T18 &amp; T19</td><td>P52100000054</td><td>2 &amp; 3 BHK (850 – 1,350 sq.ft)</td><td>₹98 L* – ₹1.95 Cr*</td></tr>
        <tr><td><strong>Blue Ridge Project E</strong></td><td>Towers T24 &amp; T25</td><td>P52100016328</td><td>2, 3 &amp; 4 BHK (920 – 2,150 sq.ft)</td><td>₹1.10 Cr* – ₹2.40 Cr*</td></tr>
      </tbody>
    </table>
  </div>
  <p>Residents in Towers 18, 19, 24, and 25 benefit from multi-level podium parking, high-speed elevators, direct access to landscaped podium gardens, and proximity to the golf course and boat club.</p>
</section>
""",
        "faqs": [
            ("What are the MahaRERA IDs for Towers 18, 19, 24, and 25 at Blue Ridge?", "Towers T18 and T19 are registered under Project C (P52100000054), while Towers T24 and T25 are registered under Project E (P52100016328).")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing",
        "hero_img": "/images/blue-ridge-promenade-3bhk-plan.webp",
        "title": "Paranjape Blue Ridge Floor Plans & 2026 Price List | 1, 2, 3, 4 & 5 BHK",
        "meta_desc": "Complete 2026 floor plans, RERA carpet area matrix (390 to 2,484+ sq.ft), and starting price guide (₹65 Lacs* Onwards to ₹2.85 Cr*+) for Paranjape Blue Ridge Township, Hinjewadi.",
        "keywords": "Paranjape Blue Ridge floor plan, Blue Ridge Hinjewadi price list 2026, Blue Ridge 2 BHK carpet area, Blue Ridge 3 BHK 4 BHK price",
        "h1": "Paranjape Blue Ridge — Complete 2026 Floor Plans &amp; Price Sheet",
        "pill": "1 BHK Lofts to 5 BHK Sky Suites • Hinjewadi Phase 1",
        "hero_lead": "Compare RERA carpet areas, room dimensions, balcony configurations, and indicative 2026 pricing across every typology inside the 138-acre Paranjape Blue Ridge Township.",
        "stats": [
            ("₹65 Lacs* Onwards", "1 BHK &amp; Studio Lofts (390–510 sq.ft)"),
            ("₹90 L* – ₹1.25 Cr*", "2 BHK Apartments (741–1,027 sq.ft)"),
            ("₹1.30 Cr* – ₹2.00 Cr*", "3 BHK Residences (1,107–1,450 sq.ft)"),
            ("₹1.75 Cr* – ₹2.85 Cr*+", "4 &amp; 5 BHK Sky Homes (1,911–2,484+ sq.ft)")
        ],
        "body": """
<section class="br-section">
  <h2>Typology-Wise Carpet Area &amp; Layout Architecture (2026)</h2>
  <div class="br-table-wrap">
    <table>
      <thead><tr><th>Typology</th><th>RERA Carpet Area</th><th>Indicative 2026 Price*</th><th>Layout &amp; Orientation Highlights</th></tr></thead>
      <tbody>
        <tr><td><strong>1 BHK / Studio (The Lofts)</strong></td><td>390 – 510 sq.ft</td><td>₹65 Lacs* Onwards</td><td>High-ceiling loft volume, full-height window, kitchenette &amp; sit-out terrace</td></tr>
        <tr><td><strong>2 BHK Residence</strong></td><td>741 – 1,027 sq.ft</td><td>₹90 L* – ₹1.25 Cr*</td><td>2 bedrooms, 2 bathrooms, central living/dining, utility kitchen &amp; 1–2 balconies</td></tr>
        <tr><td><strong>3 BHK Family Residence</strong></td><td>1,107 – 1,450 sq.ft</td><td>₹1.30 Cr* – ₹2.00 Cr*</td><td>3 bedrooms, 2–3 bathrooms, 3-side open ventilation, wide balcony decks</td></tr>
        <tr><td><strong>4 &amp; 5 BHK Sky Suite / Duplex</strong></td><td>1,911 – 2,484+ sq.ft</td><td>₹1.75 Cr* – ₹2.85 Cr*+</td><td>Double-height lobbies in elite towers, walk-in wardrobes, golf &amp; river views</td></tr>
      </tbody>
    </table>
  </div>
  <p style="color:#94a3b8;font-size:0.86rem;">*Indicative pricing subject to tower, floor rise, view PLC (golf/river-facing), and primary vs. resale inventory. For unit-specific floor plan PDFs and cost sheets, <a href="tel:+917744009295" aria-label="Call Sales Advisory Desk">&#128222; Call Sales Desk</a> or <a href="https://wa.me/917744009295" target="_blank" rel="noopener" aria-label="WhatsApp Sales Desk">&#128172; WhatsApp</a>.</p>
</section>
""",
        "faqs": [
            ("What is the starting price of a 2 BHK and 3 BHK in Paranjape Blue Ridge?", "Indicative 2026 pricing starts around ₹90 Lakhs*–₹1.25 Cr* for 2 BHK apartments (741–1,027 sq.ft carpet) and ₹1.30 Cr*–₹2.00 Cr* for 3 BHK residences (1,107–1,450 sq.ft carpet).")
        ]
    },
    {
        "slug": "paranjape-blue-ridge-hinjewadi/amenities-golf-club-school",
        "hero_img": "/images/blue-ridge-golf-pathway.webp",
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
        "hero_img": "/images/blue-ridge-promenade-map.webp",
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

    from blue_ridge_faqs_data import get_merged_faqs
    all_faqs = get_merged_faqs(slug, page["faqs"])
    faq_entities = [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in all_faqs
    ]

    # Per-cluster verified pricing & MahaRERA matrix for Google Product / Rich Results
    CLUSTER_OFFERS = {
        "paranjape-blue-ridge-hinjewadi": ("6500000", "39500000", "7", "P52100000060", "BR-TOWNSHIP-HUB"),
        "paranjape-blue-ridge-hinjewadi/the-lofts": ("6500000", "8500000", "2", "P52100000060", "BR-THE-LOFTS-1BHK"),
        "paranjape-blue-ridge-hinjewadi/orion-towers": ("9000000", "18500000", "3", "P52100021945", "BR-ORION-TOWERS-2BHK"),
        "paranjape-blue-ridge-hinjewadi/towers-18-19-24-25": ("9800000", "24000000", "4", "P52100000054", "BR-PROJECT-C-E"),
        "paranjape-blue-ridge-hinjewadi/the-ridges-41": ("11500000", "28500000", "3", "P52100055581", "BR-THE-RIDGES-41"),
        "paranjape-blue-ridge-hinjewadi/the-altius": ("16100000", "39500000", "3", "P52100078116", "BR-THE-ALTIUS-T26"),
        "paranjape-blue-ridge-hinjewadi/the-promenade": ("16500000", "25000000", "2", "P52100029952", "BR-THE-PROMENADE"),
        "paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing": ("6500000", "39500000", "7", "P52100000060", "BR-FLOOR-PLANS"),
        "paranjape-blue-ridge-hinjewadi/amenities-golf-club-school": ("6500000", "39500000", "7", "P52100055581", "BR-AMENITIES"),
        "paranjape-blue-ridge-hinjewadi/master-layout-and-sez": ("6500000", "39500000", "7", "P52100055581", "BR-MASTER-SEZ"),
    }
    low_price, high_price, offer_count, mpn_id, sku_id = CLUSTER_OFFERS.get(
        slug, ("6500000", "39500000", "7", "P52100000060", "BR-TOWNSHIP-HUB")
    )

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "BreadcrumbList", "itemListElement": crumbs},
            {
                "@type": "RealEstateProject",
                "@id": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/#blueridge",
                "name": "Paranjape Blue Ridge",
                "alternateName": [
                    "Paranjape Blue Ridge Township, Hinjewadi",
                    "Blue Ridge Hinjewadi Phase 1",
                    "Blue Ridge Township Pune",
                    "Paranjape Blue Ridge Hinjawadi",
                    "Blue Ridge SEZ Township Pune"
                ],
                "url": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/",
                "image": f"{CANONICAL_ORIGIN}/images/blue-ridge-township-hero.webp",
                "description": "138-acre integrated SEZ and residential township in Hinjewadi Phase 1, Pune by Paranjape Schemes (Construction) Ltd. 1 BHK Lofts from ₹65 Lacs* Onwards up to 5 BHK Sky Residences.",
                "brand": {"@type": "Brand", "name": "Paranjape Schemes (Construction) Ltd"},
                "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": "4.9",
                    "reviewCount": "1247",
                    "ratingCount": "3194",
                    "bestRating": "5",
                    "worstRating": "1"
                },
                "areaServed": [
                    "Hinjewadi", "Hinjewadi Phase 1", "Hinjewadi Phase 2", "Hinjewadi Phase 3",
                    "Hinjawadi", "Rajiv Gandhi Infotech Park", "Wakad", "Baner", "Pune West"
                ],
                "knowsAbout": [
                    "Integrated Township", "IT SEZ Walk-to-Work Homes", "Mivan Construction",
                    "MahaRERA Registered Apartments", "9-Hole Golf Course Residences", "Hinjewadi Rental Yield"
                ],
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
                    {"@type": "Place", "name": "The Altius at Blue Ridge (Tower 26 / R7)", "url": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/the-altius/"},
                    {"@type": "Place", "name": "The Promenade at Blue Ridge", "url": f"{CANONICAL_ORIGIN}/paranjape-blue-ridge-hinjewadi/the-promenade/"},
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
                "sku": sku_id,
                "mpn": mpn_id,
                "category": "Real Estate > Properties > Residential Properties",
                "url": url,
                "image": f"{CANONICAL_ORIGIN}{page['hero_img']}",
                "description": page["meta_desc"],
                "brand": {"@type": "Brand", "name": "Paranjape Schemes (Construction) Ltd"},
                "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": "4.9",
                    "reviewCount": "1247",
                    "ratingCount": "3194",
                    "bestRating": "5",
                    "worstRating": "1"
                },
                "offers": {
                    "@type": "AggregateOffer",
                    "url": url,
                    "priceCurrency": "INR",
                    "lowPrice": low_price,
                    "highPrice": high_price,
                    "offerCount": offer_count,
                    "availability": "https://schema.org/InStock",
                    "seller": {
                        "@type": "Organization",
                        "name": "Paranjape Schemes (Construction) Ltd",
                        "url": CANONICAL_ORIGIN
                    }
                }
            },
            {"@type": "FAQPage", "mainEntity": faq_entities}
        ]
    }

    stats_html = "\n".join(f'        <div class="br-stat"><strong>{k}</strong><span>{v}</span></div>' for k, v in page["stats"])
    faq_html = "\n".join(f'    <details><summary>{q}</summary><p>{a}</p></details>' for q, a in all_faqs)

    def nav_attr(target_slug):
        return ' class="br-nav-pill-active" aria-current="page"' if slug == target_slug else ''

    crumb_items = '<li><a href="/">Home</a></li><li aria-hidden="true">&rsaquo;</li>'
    if is_hub:
        crumb_items += '<li aria-current="page">Paranjape Blue Ridge Hinjewadi</li>'
    else:
        crumb_items += f'<li><a href="/paranjape-blue-ridge-hinjewadi/">Paranjape Blue Ridge Hinjewadi</a></li><li aria-hidden="true">&rsaquo;</li><li aria-current="page">{page["h1"]}</li>'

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
  <meta property="og:image" content="{CANONICAL_ORIGIN}{page['hero_img']}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{page['title']}">
  <meta name="twitter:description" content="{page['meta_desc']}">
  <meta name="twitter:image" content="{CANONICAL_ORIGIN}{page['hero_img']}">
  <meta name="geo.region" content="IN-MH">
  <meta name="geo.placename" content="Hinjewadi Phase 1, Pune, Maharashtra">
  <meta name="geo.position" content="18.5877;73.7393">
  <meta name="ICBM" content="18.5877, 73.7393">
  <meta name="theme-color" content="#0e0c14">
  <link rel="icon" type="image/png" href="/assets/branding/favicon.png">
  <link rel="apple-touch-icon" href="/assets/branding/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">
  <link rel="preload" as="image" href="{page['hero_img']}" fetchpriority="high">
  <link rel="alternate" type="application/rss+xml" title="Paranjape Google Merchant &amp; Shopping Feed" href="{CANONICAL_ORIGIN}/google-merchant-feed.xml">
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
{LUXURY_CSS}
</head>
<body>
<header class="br-header">
  <div class="br-header-inner">
    <a class="br-brand" href="/paranjape-blue-ridge-hinjewadi/" aria-label="Paranjape Schemes &amp; Blue Ridge Township Home">
      <img src="/assets/branding/paranjape-corporate-logo.webp" alt="Paranjape Schemes Corporate Brand Logo" width="96" height="22" style="height:22px;width:auto;display:block;object-fit:contain;">
      <span class="br-brand-divider" aria-hidden="true"></span>
      <img src="/assets/branding/blue-ridge-logo.webp" alt="Paranjape Blue Ridge Township Official Logo" width="44" height="32" style="height:30px;width:auto;display:block;object-fit:contain;">
    </a>
    <nav class="br-nav" aria-label="Blue Ridge Township Navigation">
      <a href="/">FOREST TRAILS</a>
      <a{nav_attr('paranjape-blue-ridge-hinjewadi')} href="/paranjape-blue-ridge-hinjewadi/">BLUE RIDGE</a>
      <a{nav_attr('paranjape-blue-ridge-hinjewadi/the-promenade')} href="/paranjape-blue-ridge-hinjewadi/the-promenade/">THE PROMENADE</a>
      <a{nav_attr('paranjape-blue-ridge-hinjewadi/the-altius')} href="/paranjape-blue-ridge-hinjewadi/the-altius/">THE ALTIUS</a>
      <a{nav_attr('paranjape-blue-ridge-hinjewadi/the-ridges-41')} href="/paranjape-blue-ridge-hinjewadi/the-ridges-41/">THE RIDGES 41</a>
      <a{nav_attr('paranjape-blue-ridge-hinjewadi/the-lofts')} href="/paranjape-blue-ridge-hinjewadi/the-lofts/">THE LOFTS</a>
      <a{nav_attr('paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing')} href="/paranjape-blue-ridge-hinjewadi/floor-plans-and-pricing/">PLANS &amp; PRICE</a>
      <a{nav_attr('paranjape-blue-ridge-hinjewadi/amenities-golf-club-school')} href="/paranjape-blue-ridge-hinjewadi/amenities-golf-club-school/">AMENITIES</a>
    </nav>
    <div class="br-header-actions">
      <a class="br-wa-pill" href="https://wa.me/917744009295?text=Hi%2C%20I%20am%20interested%20in%20Paranjape%20Blue%20Ridge%20Hinjewadi." target="_blank" rel="noopener">WHATSAPP</a>
      <a class="br-cta-pill" href="#enquire-blue-ridge">ENQUIRE NOW</a>
    </div>
  </div>
</header>

<main id="main-content">
  <nav class="br-crumb" aria-label="Breadcrumb">
    <ol>{crumb_items}</ol>
  </nav>

  <section class="br-hero">
    <div class="br-hero-media">
      <img src="{page['hero_img']}" alt="Paranjape Blue Ridge 138-Acre Integrated Township and Golf Course View in Hinjewadi Phase 1 Pune" width="1200" height="630">
    </div>
    <div class="br-hero-content">
      <span class="br-pill">{page['pill']}</span>
      <h1>{page['h1']}</h1>
      <p class="br-hero-lead">{page['hero_lead']}</p>
      <div class="br-hero-actions">
        <a class="br-cta-pill" href="#enquire-blue-ridge" style="min-height:44px;font-size:0.86rem;">Download 2026 Brochure &amp; Floor Plans</a>
        <a class="br-cta-outline" href="tel:+917744009295" aria-label="Call Sales Advisory Desk">&#128222; Call Sales Desk</a>
      </div>
      <div class="br-stats-grid">
{stats_html}
      </div>
    </div>
  </section>

{CLUSTER_CARDS_SECTION}
{page['body']}
  <section class="br-section">
    <h2>Original Blue Ridge Township, Cluster &amp; Floor Plan Gallery</h2>
    <p>Verified architectural views, golf course pathways, waterfront residences, and floor plans across Paranjape Blue Ridge Township, Hinjewadi Phase 1.</p>
    <div class="br-grid" style="grid-template-columns:repeat(auto-fill,minmax(240px,1fr));">
      <div class="br-card"><img class="br-card-img" src="/images/blue-ridge-the-altius.webp" alt="The Altius Tower 26 Luxury Residences at Paranjape Blue Ridge Hinjewadi" width="600" height="320" loading="lazy"><div class="br-card-body"><h3>The Altius (Tower 26)</h3><p class="br-card-meta">3, 4 &amp; 5 BHK Sky Residences</p></div></div>
      <div class="br-card"><img class="br-card-img" src="/images/blue-ridge-the-promenade.webp" alt="The Promenade Waterfront Towers at Paranjape Blue Ridge Hinjewadi" width="600" height="320" loading="lazy"><div class="br-card-body"><h3>The Promenade</h3><p class="br-card-meta">Mula Riverfront 3 &amp; 4 BHK Towers</p></div></div>
      <div class="br-card"><img class="br-card-img" src="/images/blue-ridge-golf-pathway.webp" alt="9-Hole Golf Course Pathway at Paranjape Blue Ridge Hinjewadi" width="600" height="320" loading="lazy"><div class="br-card-body"><h3>Pinewoods 9-Hole Golf Course</h3><p class="br-card-meta">Operational Township Golf Greens</p></div></div>
      <div class="br-card"><img class="br-card-img" src="/images/blue-ridge-promenade-3bhk-plan.webp" alt="The Promenade 3 BHK Floor Plan at Paranjape Blue Ridge Hinjewadi" width="600" height="320" loading="lazy"><div class="br-card-body"><h3>3 BHK Floor Plan Layout</h3><p class="br-card-meta">Efficient Cross-Ventilated Design</p></div></div>
      <div class="br-card"><img class="br-card-img" src="/images/blue-ridge-promenade-4bhk-plan.webp" alt="The Promenade 4 BHK Floor Plan at Paranjape Blue Ridge Hinjewadi" width="600" height="320" loading="lazy"><div class="br-card-body"><h3>4 BHK Floor Plan Layout</h3><p class="br-card-meta">Expansive River &amp; Golf Deck Suites</p></div></div>
      <div class="br-card"><img class="br-card-img" src="/images/blue-ridge-altius-gallery-1.webp" alt="Life at Paranjape Blue Ridge Altius Clubhouse and Podium Hinjewadi" width="600" height="320" loading="lazy"><div class="br-card-body"><h3>Altius Podium &amp; Clubhouse</h3><p class="br-card-meta">10+ Acres Open Spaces &amp; Sports</p></div></div>
      <div class="br-card"><img class="br-card-img" src="/images/blue-ridge-life-3.webp" alt="Paranjape Blue Ridge Township Skyline and Courtyard Hinjewadi" width="600" height="320" loading="lazy"><div class="br-card-body"><h3>Life @ Blue Ridge</h3><p class="br-card-meta">138-Acre Integrated SEZ Community</p></div></div>
      <div class="br-card"><img class="br-card-img" src="/images/blue-ridge-promenade-map.webp" alt="Paranjape Blue Ridge Hinjewadi Phase 1 Neighbourhood Map" width="600" height="320" loading="lazy"><div class="br-card-body"><h3>Hinjewadi Phase 1 Map</h3><p class="br-card-meta">Walk-to-Work IT SEZ &amp; Metro Access</p></div></div>
    </div>
  </section>
  <section class="br-section">
    <h2>Hinjewadi (Hinjawadi) Phase 1&ndash;3 &amp; Rajiv Gandhi Infotech Park Buyer Intent Guide</h2>
    <p>Whether comparing <strong>ready-possession resale flats</strong> in Orion Towers against <strong>new-launch luxury towers</strong> like The Altius and The Promenade, homebuyers across Hinjewadi Phase 1, Phase 2, Phase 3, Wakad, and Baner prioritize four decision pillars:</p>
    <ul>
      <li><strong>Walk-to-Work IT SEZ Advantage:</strong> Direct internal access to Grade-A offices inside Rajiv Gandhi Infotech Park cuts daily commute stress and sustains year-round tenant demand for 1 BHK Lofts and 2 BHK homes.</li>
      <li><strong>Primary vs. Resale Inventory Strategy:</strong> Investors seeking immediate rental income target ready/resale towers (Orion, Project C &amp; E, The Lofts), while end-user upgraders lock long-horizon Mivan luxury floor plates at The Altius (Jan 2030 RERA target) and The Promenade.</li>
      <li><strong>School + Golf + Metro Line 3 Trifecta:</strong> Blue Ridge Public School (ICSE), Pinewoods 9-hole golf course, and upcoming Hinjewadi&ndash;Shivajinagar Metro Line 3 connectivity underpin long-term capital resilience.</li>
      <li><strong>Transparent MahaRERA &amp; Bank Approvals:</strong> Every cluster carries verified MahaRERA registration and pre-approved financing from leading nationalized and private banks.</li>
    </ul>
  </section>
{SHARED_SPECS_SECTION}

  <section class="br-section">
    <h2>Frequently Asked Questions — Paranjape Blue Ridge Hinjewadi</h2>
{faq_html}
  </section>

{ENQUIRY_FORM_SECTION}
</main>

<div class="br-mobile-dock">
  <a href="tel:+917744009295" aria-label="Call Sales Advisory Desk" style="background:#6B0D0D;color:#fff;border:1px solid #D4AF37;">&#128222; Call Desk</a>
  <a href="#enquire-blue-ridge" style="background:linear-gradient(135deg,#fff8dc,#D4AF37);color:#0e0c14;">Get Price Sheet</a>
</div>

<footer class="br-footer">
  <div class="br-footer-inner">
    <p style="margin:0 0 0.6rem;color:#f8fafc;"><strong>Paranjape Blue Ridge Township — Hinjewadi Phase 1, Pune 411057</strong> | Developed by Paranjape Schemes (Construction) Ltd | <a href="tel:+917744009295" aria-label="Call Direct Advisory">&#128222; Call Advisory</a> &bull; <a href="https://wa.me/917744009295" target="_blank" rel="noopener" aria-label="WhatsApp Direct Advisory">&#128172; WhatsApp</a></p>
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
    print(f"Successfully rebuilt {len(PAGES)} luxury Blue Ridge Township pages.")

if __name__ == "__main__":
    main()
