"""
Problem Physics, Energy Market, EDSN, Dunkelflaute & Econometric Visual Plates
(`visual_problem_and_market_figures.py`).

Generates 11 publication-grade infographics, system architectures, and data charts:
  - `fig02_regional_grid_pocket_cutaway_infographic.svg`
  - `fig03_diurnal_duck_curve_and_ghost_gtv_chart.svg`
  - `fig04_4quadrant_pc6_lock_and_7operators.svg`
  - `fig06_dutch_energy_value_chain_architecture.svg`
  - `fig07_edsn_mffbas_allocatie20_spine.svg`
  - `fig08_nl_market_shares_and_132twh_mix.svg`
  - `fig12_provincial_deficits_and_ibn_cliff_2026_2035.svg`
  - `fig13_industrial_20clusters_domain_and_co2_bias.svg`
  - `fig14_iec60076_72h_dunkelflaute_thermal_curve.svg`
  - `fig15_post2027_saldering_vpp_herding_vs_droop.svg`
  - `fig16_heq_regimes_and_lorenz_gini_curves.svg`
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Dict, List, Tuple

from enexis_graph_topology_pipeline import (
    audit_industrial_clusters_triangulation,
    simulate_iec60076_dunkelflaute_aging,
)
from html_energy_market_assets import (
    CONTRACT_MODALITY_SHARE,
    GENERATION_MIX_2025,
    PRODUCER_FLEET_SHARE,
    SUPPLIER_MARKET_SHARE,
)
from visual_atlas_maps import DATA_DIR, FIGURES_DIR, esc, load_spatial_datasets, svg_document


def build_fig02_regional_grid_pocket_cutaway() -> str:
    """Figure 02: Illustrated Cross-Section of a Congested Dutch Regional Grid Pocket (mirroring 3D Twin)."""
    p: List[str] = []
    # Top flow chain: 4 physical voltage tiers
    tiers = [
        (28, "1. TenneT EHV / HS", "380 / 220 / 150 / 110 kV", "Upstream Lock: 115 / 119 Enexis stations sit behind TenneT Fase 2 met CM", "#991b1b", "#fef2f2"),
        (308, "2. HS/MS Verdeelstation", "119 Primary Substations", "N-1 Transformer + Switchgear Bays (12 stations have 'Tekort MS velden')", "#dc2626", "#fff1f2"),
        (588, "3. 10 / 20 kV MS Ring", "MS-T & MS-D XLPE Cables", "Operated radially via Netopeningen; feeds ~18k Grootverbruik (>3x80 A)", "#d97706", "#fffbeb"),
        (868, "4. MS/LS Wijkstation & 400 V", "54,200+ Trafo's • 2.99M Conn.", "207 V winter sag & >253 V summer PV trip; 430 deferred Buurtaanpak areas", "#1d4ed8", "#eff6ff"),
    ]
    for x, head, sub, note, col, bg in tiers:
        p.append(f'<rect x="{x}" y="96" width="264" height="196" rx="10" fill="{bg}" stroke="{col}" stroke-width="1.6"/>')
        p.append(f'<rect x="{x}" y="96" width="264" height="28" rx="9" fill="{col}"/>')
        p.append(f'<text x="{x + 12}" y="114" class="t-lbl" fill="#ffffff">{esc(head)}</text>')
        p.append(f'<text x="{x + 12}" y="142" class="t-xs f-mono" fill="{col}">{esc(sub)}</text>')
        p.append(f'<text x="{x + 12}" y="264" class="t-xs" fill="#334155">{esc(note[:44])}</text>')
        p.append(f'<text x="{x + 12}" y="278" class="t-xs" fill="#475569">{esc(note[44:])}</text>')

    # Illustrated vector icons inside the 4 tier boxes
    # Pylon in box 1
    p.append('<g stroke="#991b1b" stroke-width="2" fill="none"><path d="M140,242 L154,156 L166,156 L180,242 M132,176 L188,176 M136,198 L184,198 M145,198 L175,242 M175,198 L145,242"/></g>')
    # Transformer + GTV Ghost Cage in box 2
    p.append('<rect x="372" y="154" width="136" height="90" rx="6" fill="none" stroke="#f59e0b" stroke-width="2" stroke-dasharray="5,3"/>')
    p.append('<text x="440" y="168" text-anchor="middle" class="t-xs f-mono" fill="#b45309">105% Contracted GTV Cage</text>')
    p.append('<rect x="394" y="176" width="92" height="58" rx="5" fill="#dc2626" fill-opacity="0.16" stroke="#dc2626" stroke-width="2"/>')
    p.append('<circle cx="426" cy="205" r="14" fill="none" stroke="#dc2626" stroke-width="2.2"/><circle cx="450" cy="205" r="14" fill="none" stroke="#dc2626" stroke-width="2.2"/>')
    p.append('<text x="440" y="230" text-anchor="middle" class="t-xs f-mono" fill="#991b1b">64% Avg / 138% Peak</text>')
    # MS Ring + Netopening in box 3
    p.append('<ellipse cx="720" cy="198" rx="76" ry="34" fill="none" stroke="#d97706" stroke-width="3"/>')
    p.append('<rect x="708" y="225" width="24" height="14" rx="3" fill="#ffffff" stroke="#059669" stroke-width="2"/>')
    p.append('<text x="720" y="235" text-anchor="middle" class="t-xs f-mono" fill="#059669">NOP</text>')
    p.append('<text x="720" y="198" text-anchor="middle" class="t-xs f-mono" fill="#92400e">240Al XLPE Ring</text>')
    # LV street & houses in box 4
    p.append('<line x1="896" y1="208" x2="1104" y2="208" stroke="#1d4ed8" stroke-width="3.2"/>')
    for hx in (912, 968, 1024, 1076):
        p.append(f'<polygon points="{hx},194 {hx + 14},180 {hx + 28},194 {hx + 28},208 {hx},208" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.4"/>')
    p.append('<text x="1000" y="226" text-anchor="middle" class="t-xs f-mono" fill="#1e40af">207 V Winter Sag ↔ 253 V PV Trip</text>')

    # Bidirectional congestion arrows between tiers
    for ax in (292, 572, 852):
        p.append(f'<line x1="{ax}" y1="182" x2="{ax + 15}" y2="182" stroke="#dc2626" stroke-width="2.4" marker-end="url(#arr-red)"/>')
        p.append(f'<line x1="{ax + 15}" y1="206" x2="{ax}" y2="206" stroke="#d97706" stroke-width="2.4" marker-end="url(#arr-amber)"/>')

    # Bottom Section: 6 Queued & Impacted Stakeholder Archetypes
    p.append('<rect x="28" y="310" width="1104" height="316" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="335" class="t-kicker">HUMAN &amp; ECONOMIC IMPACT ACROSS THE QUEUE (11,128 GROOTVERBRUIK + &gt;200,000 KLEINVERBRUIK REQUESTS)</text>')
    p.append('<text x="46" y="355" class="t-h2">Six Real-World Stakeholder Groups Blocked or Constrained Inside a Fase 2 / Fase 3 Grid Pocket</text>')

    actors = [
        ("1. Housing & Construction", ">85k Homes Risk Delay", "#dc2626", "New residential districts need MS/LS wijkstations & temporary bouwaansluitingen; all-electric heat pumps raise simultaneous winter peak 3.5x."),
        ("2. Schools, Hospitals & Civic", "195 MW Priority Pool", "#059669", "Public clinics, schools, water boards & defense qualify for ACM Maatschappelijk Prioriteren (1 Oct 2024 framework), bypassing FIFO queues."),
        ("3. SME Industrial Estates", "Bedrijventerreinen Locked", "#1d4ed8", "Bakeries, cold-stores & metalworks (>3x80 A) hit hard GTV caps; solved via GTO group pooling (e.g., Pannenweg II: 1,600 kW -> 493 kW GTV)."),
        ("4. Heavy Industry & Process", "+9,640 MW Pipeline", "#7c3aed", "E-boilers, heat pumps & furnaces stalled by 2030-2035 TenneT IBN cliff; contributed to 2024-2026 closures alongside high EU energy prices."),
        ("5. E-Logistics & Zero-Emission", "ZE-Zones & Highway Hubs", "#d97706", "350-1,000 kW MCS e-truck plazas cannot secure firm MW; require Blokstroom night windows (00:00-06:00) + on-site BESS Charging Energy Hubs."),
        ("6. Solar, Wind & Prosumers", "98.6% Enexis Opwek Lock", "#0284c7", "Utility PV faces ZonBalans (<30% cap loses only 3-6% kWh); 1.24M PV homes face >253 V trips and 1 Jan 2027 salderingsregeling repeal."),
    ]
    for idx, (name, pill, col, desc) in enumerate(actors):
        cx = 44 + (idx % 3) * 362
        cy = 372 + (idx // 3) * 122
        p.append(f'<rect x="{cx}" y="{cy}" width="346" height="108" rx="8" fill="#ffffff" stroke="#e2e8f0"/>')
        p.append(f'<rect x="{cx}" y="{cy}" width="5" height="108" rx="2.5" fill="{col}"/>')
        p.append(f'<text x="{cx + 16}" y="{cy + 22}" class="t-lbl" fill="#0f172a">{esc(name)}</text>')
        p.append(f'<rect x="{cx + 210}" y="{cy + 9}" width="124" height="18" rx="9" fill="{col}" fill-opacity="0.12"/>')
        p.append(f'<text x="{cx + 272}" y="{cy + 21}" text-anchor="middle" class="t-xs f-mono" fill="{col}">{esc(pill)}</text>')
        for ln_i, chunk in enumerate([desc[0:56], desc[56:112], desc[112:]]):
            if chunk.strip():
                p.append(f'<text x="{cx + 16}" y="{cy + 44 + ln_i * 16}" class="t-xs" fill="#475569">{esc(chunk.strip())}</text>')

    return svg_document(
        1160,
        686,
        "Figure 02 • System Anatomy & Stakeholder Impact",
        "Physical Cross-Section of a Congested Dutch Grid Pocket & Six Blocked Stakeholder Groups",
        "Architectural companion to the 3D Digital Twin (grid_congestion_3d.html): cascading EHV/HS → MS → LS limits and GTV reservations",
        "Sources: Netbeheer Nederland, Enexis Jaarverslag & IP 2026-2035, ACM Prioriteringskader (Oct 2024) & LAN Landelijk Actieprogramma Netcongestie.",
        "\n    ".join(p),
    )


def build_fig03_diurnal_duck_curve_and_ghost_gtv() -> str:
    """Figure 03: 24-Hour Bidirectional Loading Curve & Contracted GTV Ghost-Capacity Paradox."""
    p: List[str] = []
    # Left panel: 24-hour curve (-140% reverse Opwek to +150% Afname)
    lx, ly, lw, lh = 28.0, 96.0, 684.0, 480.0
    p.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append(f'<text x="{lx + 18}" y="{ly + 24}" class="t-kicker">24-HOUR BIDIRECTIONAL TRANSFORMER &amp; FEEDER REGIMES</text>')
    p.append(f'<text x="{lx + 18}" y="{ly + 43}" class="t-h2">Pre-2018 One-Way Baseline vs. Summer Solar Tsunami &amp; Winter Dunkelflaute Peak</text>')

    gx, gy, gw, gh = lx + 58, ly + 68, lw - 84, lh - 112
    # Y-axis maps -150% (bottom? Let's put +150% Afname at top, 0% in middle, -150% Opwek at bottom!)
    def y_pct(val: float) -> float:
        return round(gy + gh * (150.0 - val) / 300.0, 1)

    def x_hr(hr: float) -> float:
        return round(gx + gw * (hr / 24.0), 1)

    # Shaded danger bands (> +100% Afname and < -100% Opwek)
    p.append(f'<rect x="{gx}" y="{y_pct(150)}" width="{gw}" height="{y_pct(100) - y_pct(150):.1f}" fill="#fee2e2" fill-opacity="0.65"/>')
    p.append(f'<rect x="{gx}" y="{y_pct(-100)}" width="{gw}" height="{y_pct(-150) - y_pct(-100):.1f}" fill="#fef3c7" fill-opacity="0.72"/>')
    # Night Blokstroom window (00:00 - 06:00)
    p.append(f'<rect x="{x_hr(0)}" y="{y_pct(100)}" width="{x_hr(6) - x_hr(0):.1f}" height="{y_pct(-100) - y_pct(100):.1f}" fill="#ecfdf5" fill-opacity="0.7"/>')
    p.append(f'<text x="{x_hr(3)}" y="{y_pct(84)}" text-anchor="middle" class="t-xs f-mono" fill="#047857">Blokstroom</text>')
    p.append(f'<text x="{x_hr(3)}" y="{y_pct(74)}" text-anchor="middle" class="t-xs f-mono" fill="#047857">00:00–06:00</text>')

    for tick in (-150, -100, -50, 0, 50, 100, 150):
        yt = y_pct(tick)
        st = "#dc2626" if abs(tick) == 100 else ("#475569" if tick == 0 else "#e2e8f0")
        da = ' stroke-dasharray="5,3"' if abs(tick) == 100 else ""
        p.append(f'<line x1="{gx}" y1="{yt}" x2="{gx + gw}" y2="{yt}" stroke="{st}" stroke-width="{1.4 if abs(tick) in (0, 100) else 0.9}"{da}/>')
        p.append(f'<text x="{gx - 8}" y="{yt + 3}" text-anchor="end" class="t-xs f-mono">{tick:+d}%</text>')

    for hr in range(0, 25, 3):
        xh = x_hr(hr)
        p.append(f'<line x1="{xh}" y1="{gy}" x2="{xh}" y2="{gy + gh}" stroke="#f1f5f9"/>')
        p.append(f'<text x="{xh}" y="{gy + gh + 16}" text-anchor="middle" class="t-xs f-mono">{hr:02d}:00</text>')

    # Three curves across 25 hourly points
    pre2018 = [28, 25, 24, 24, 25, 28, 34, 41, 45, 44, 42, 41, 42, 41, 40, 41, 44, 48, 49, 47, 43, 39, 34, 30, 28]
    summer_pv = [26, 24, 23, 23, 24, 26, 18, -12, -52, -92, -118, -127, -129, -126, -112, -82, -38, 12, 44, 52, 48, 41, 35, 30, 26]
    winter_pk = [58, 55, 53, 52, 54, 62, 78, 96, 104, 98, 92, 89, 88, 90, 94, 105, 122, 134, 138, 133, 118, 98, 80, 66, 58]

    for pts_vals, col, sw, dash in [
        (pre2018, "#64748b", "2.0", ' stroke-dasharray="4,3"'),
        (summer_pv, "#d97706", "2.8", ""),
        (winter_pk, "#dc2626", "3.0", ""),
    ]:
        poly = " ".join(f"{x_hr(h)},{y_pct(v)}" for h, v in enumerate(pts_vals))
        p.append(f'<polyline points="{poly}" fill="none" stroke="{col}" stroke-width="{sw}"{dash}/>')

    p.append(f'<text x="{x_hr(18.5)}" y="{y_pct(143)}" text-anchor="middle" class="t-xs f-mono halo" fill="#dc2626">Winter 18:30 Peak: +138% (&lt;207 V)</text>')
    p.append(f'<text x="{x_hr(12.2)}" y="{y_pct(-139)}" text-anchor="middle" class="t-xs f-mono halo" fill="#b45309">Midday Solar Surge: -129% (&gt;253 V)</text>')
    p.append(f'<text x="{x_hr(19.0)}" y="{y_pct(56)}" class="t-xs f-mono halo" fill="#475569">Pre-2018 Peak: +49%</text>')

    # Legend strip
    p.append(f'<text x="{gx}" y="{ly + lh - 12}" class="t-xs" fill="#dc2626">━━ Winter Dunkelflaute Afname (+138%)</text>')
    p.append(f'<text x="{gx + 225}" y="{ly + lh - 12}" class="t-xs" fill="#b45309">━━ Summer Solar Opwek (-129%)</text>')
    p.append(f'<text x="{gx + 435}" y="{ly + lh - 12}" class="t-xs" fill="#475569">╌╌ Pre-2018 Passive Grid (48%)</text>')

    # Right panel: Ghost Capacity (Spookcapaciteit) Paradox
    rx, rw = 728.0, 404.0
    p.append(f'<rect x="{rx}" y="{ly}" width="{rw}" height="{lh}" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append(f'<text x="{rx + 18}" y="{ly + 24}" class="t-kicker">CONTRACTUAL VS. PHYSICAL SCARCITY</text>')
    p.append(f'<text x="{rx + 18}" y="{ly + 43}" class="t-h2">The &quot;Ghost Capacity&quot; (Spookcapaciteit) Paradox</text>')
    p.append(f'<text x="{rx + 18}" y="{ly + 61}" class="t-sm">Why stations lock at 64% physical load: 100% GTV reservation duty</text>')

    # Two side-by-side vertical columns comparing Physical Load vs Contracted GTV
    bx1, bx2, by_top, bh_max = rx + 62, rx + 232, ly + 92, 230.0
    # 100% N-1 limit line
    y_n1 = by_top + bh_max * (1.0 - 100.0 / 120.0)
    p.append(f'<line x1="{rx + 28}" y1="{y_n1:.1f}" x2="{rx + rw - 28}" y2="{y_n1:.1f}" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="5,3"/>')
    p.append(f'<text x="{rx + rw - 28}" y="{y_n1 - 5:.1f}" text-anchor="end" class="t-xs f-mono" fill="#dc2626">100% N-1 Firm Limit</text>')

    # Bar 1: Physical Measured Load (64%)
    h_phys = bh_max * (64.0 / 120.0)
    p.append(f'<rect x="{bx1}" y="{by_top + bh_max - h_phys:.1f}" width="108" height="{h_phys:.1f}" rx="6" fill="#2563eb"/>')
    p.append(f'<text x="{bx1 + 54}" y="{by_top + bh_max - h_phys - 8:.1f}" text-anchor="middle" class="f-mono" font-size="14" font-weight="800" fill="#1d4ed8">64%</text>')
    p.append(f'<text x="{bx1 + 54}" y="{by_top + bh_max + 18:.1f}" text-anchor="middle" class="t-lbl">Physical SCADA</text>')
    p.append(f'<text x="{bx1 + 54}" y="{by_top + bh_max + 32:.1f}" text-anchor="middle" class="t-xs">Measured Typical Load</text>')

    # Bar 2: Contracted GTV Rights (105% = 64% active + 41% unused headroom)
    h_gtv = bh_max * (105.0 / 120.0)
    h_ghost = h_gtv - h_phys
    p.append(f'<rect x="{bx2}" y="{by_top + bh_max - h_phys:.1f}" width="108" height="{h_phys:.1f}" rx="4" fill="#2563eb"/>')
    p.append(f'<rect x="{bx2}" y="{by_top + bh_max - h_gtv:.1f}" width="108" height="{h_ghost:.1f}" rx="4" fill="#fde68a" stroke="#d97706" stroke-width="1.8" stroke-dasharray="4,2"/>')
    p.append(f'<text x="{bx2 + 54}" y="{by_top + bh_max - h_gtv - 8:.1f}" text-anchor="middle" class="f-mono" font-size="14" font-weight="800" fill="#dc2626">105% LOCKED</text>')
    p.append(f'<text x="{bx2 + 54}" y="{by_top + bh_max - h_phys - 0.5 * h_ghost + 4:.1f}" text-anchor="middle" class="t-xs f-mono" fill="#92400e">41% Unused GTV</text>')
    p.append(f'<text x="{bx2 + 54}" y="{by_top + bh_max + 18:.1f}" text-anchor="middle" class="t-lbl">Contracted GTV</text>')
    p.append(f'<text x="{bx2 + 54}" y="{by_top + bh_max + 32:.1f}" text-anchor="middle" class="t-xs">100% Legal Guarantee</text>')

    # Mechanism note box
    ny = ly + 368
    p.append(f'<rect x="{rx + 16}" y="{ny}" width="{rw - 32}" height="96" rx="7" fill="#ffffff" stroke="#e2e8f0"/>')
    p.append(f'<text x="{rx + 28}" y="{ny + 20}" class="t-xs" fill="#1d4ed8">REGULATORY REMEDIES UNLOCKING GHOST CAPACITY</text>')
    p.append(f'<text x="{rx + 28}" y="{ny + 38}" class="t-xs">1. ACM GOTORK (Use-It-Or-Lose-It): Claws back Hoarded GTV.</text>')
    p.append(f'<text x="{rx + 28}" y="{ny + 55}" class="t-xs">2. GTO Group Contracts: Pools non-coincident peaks across firms.</text>')
    p.append(f'<text x="{rx + 28}" y="{ny + 72}" class="t-xs">3. TDTR &amp; Blokstroom: Sells unused off-peak valleys (85% / night).</text>')
    p.append(f'<text x="{rx + 28}" y="{ny + 88}" class="t-xs">4. AMvB Spitsstrook: Unlocks N-1 reserve trafo (~1,300 MW).</text>')

    return svg_document(
        1160,
        636,
        "Figure 03 • Diurnal Physics & Contractual GTV Lock",
        "Bidirectional Duck-Curve Overloads (+138% / -129%) & The Contracted GTV Paradox",
        "Why simultaneous electrification breaches thermal/voltage limits at peak hours while leaving off-peak headroom trapped in static GTV rights",
        "Sources: Enexis IP 2026-2035, ACM Codebesluit GOTORK & TDTR, Netbeheer Nederland Netbewust Laden / ZonBalans studies.",
        "\n    ".join(p),
    )


def build_fig04_4quadrant_and_7operators() -> str:
    """Figure 04: 4-Quadrant National PC6 Scarcity Breakdown & 7-Operator Comparison."""
    p: List[str] = []
    # Left panel: 2x2 Quadrant Matrix for 462,940 Dutch PC6 Postcodes (Afname)
    lx, ly, lw, lh = 28.0, 96.0, 524.0, 470.0
    p.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append(f'<text x="{lx + 18}" y="{ly + 24}" class="t-kicker">4-QUADRANT TSO × DSO INTERACTION (462,940 PC6 POSTCODES)</text>')
    p.append(f'<text x="{lx + 18}" y="{ly + 43}" class="t-h2">National Demand (Afname) Scarcity Decomposition</text>')
    p.append(f'<text x="{lx + 18}" y="{ly + 60}" class="t-sm">93.96% (434,989 PC6) effectively locked; only 6.04% (27,951 PC6) open/yellow</text>')

    quads = [
        ("Q1: TSO × DSO Double Lock", "47.30%", "218,981 PC6 Postcodes", "Both upstream TenneT EHV/HS AND local DSO MS/HS are in scarcity. Upgrading only one layer unlocks 0 MW.", "#991b1b", "#fef2f2"),
        ("Q2: Upstream TSO-Only Lock", "32.56%", "150,746 PC6 Postcodes", "Local DSO station has physical headroom (e.g., 82/83 Enexis Fase 0), but TenneT 110-380 kV blocks firm GTV.", "#dc2626", "#fff7ed"),
        ("Q3: Pure Local DSO Lock", "14.10%", "65,262 PC6 Postcodes", "TenneT backbone has headroom, but local DSO transformer or switchgear bays (Tekort MS velden) are full.", "#d97706", "#fffbeb"),
        ("Q4: Open / Limited (Fase 0-1)", "6.04%", "27,951 PC6 Postcodes", "Remaining connectable postcodes (incl. Westland WKK cogeneration pocket & isolated coastal/northern nodes).", "#059669", "#ecfdf5"),
    ]
    for i, (qt, pct, cnt, desc, col, bg) in enumerate(quads):
        qx = lx + 18 + (i % 2) * 248
        qy = ly + 78 + (i // 2) * 184
        p.append(f'<rect x="{qx}" y="{qy}" width="236" height="170" rx="8" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'<text x="{qx + 14}" y="{qy + 22}" class="t-lbl" fill="{col}">{esc(qt)}</text>')
        p.append(f'<text x="{qx + 14}" y="{qy + 52}" class="f-mono" font-size="24" font-weight="800" fill="{col}">{pct}</text>')
        p.append(f'<text x="{qx + 14}" y="{qy + 70}" class="t-xs f-mono" fill="#334155">{cnt}</text>')
        for li, ch in enumerate([desc[:38], desc[38:76], desc[76:114], desc[114:]]):
            if ch.strip():
                p.append(f'<text x="{qx + 14}" y="{qy + 94 + li * 15}" class="t-xs" fill="#334155">{esc(ch.strip())}</text>')

    # Right panel: 7 Dutch Grid Operators Comparison Bars (Afname vs Opwek)
    rx, rw = 568.0, 564.0
    p.append(f'<rect x="{rx}" y="{ly}" width="{rw}" height="{lh}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append(f'<text x="{rx + 18}" y="{ly + 24}" class="t-kicker">ALL SEVEN DUTCH SYSTEM OPERATORS (1 TSO + 6 RNBs)</text>')
    p.append(f'<text x="{rx + 18}" y="{ly + 43}" class="t-h2">Operator-by-Operator Scarcity Rate: Afname vs. Opwek</text>')
    p.append(f'<text x="{rx + 18}" y="{ly + 60}" class="t-sm">Red bar = Demand (Afname) lock % • Amber bar = Feed-in (Opwek) lock %</text>')

    ops = [
        ("Stedin (ZH • UT • ZE)", "2.36M conn", 98.7, 34.1),
        ("Liander (NH • GE • FL • FR)", "3.36M conn", 98.0, 71.1),
        ("Enexis Netbeheer (5 Prov.)", "2.99M conn", 81.7, 98.6),
        ("TenneT TSO (110–380 kV)", "271 areas", 80.0, 47.2),
        ("Coteq Netbeheer (Twente)", "~60k conn", 80.4, 100.0),
        ("N.V. RENDO (S-DR / N-OV)", "~36k conn", 77.2, 100.0),
        ("Westland Infra (WKK Cluster)", "~66k conn", 0.0, 87.7),
    ]
    for idx, (oname, sub, afn, opw) in enumerate(ops):
        oy = ly + 78 + idx * 54
        is_enx = "Enexis" in oname
        if is_enx:
            p.append(f'<rect x="{rx + 12}" y="{oy - 5}" width="{rw - 24}" height="48" rx="6" fill="#eff6ff" stroke="#93c5fd"/>')
        p.append(f'<text x="{rx + 20}" y="{oy + 12}" class="t-lbl" fill="{("#1d4ed8" if is_enx else "#0f172a")}">{esc(oname)}</text>')
        p.append(f'<text x="{rx + 20}" y="{oy + 27}" class="t-xs f-mono">{esc(sub)}</text>')
        bx = rx + 228
        bw_max = 250.0
        p.append(f'<rect x="{bx}" y="{oy + 2}" width="{bw_max}" height="11" rx="3" fill="#f1f5f9"/>')
        p.append(f'<rect x="{bx}" y="{oy + 2}" width="{bw_max * afn / 100.0:.1f}" height="11" rx="3" fill="#dc2626"/>')
        p.append(f'<text x="{bx + bw_max + 58}" y="{oy + 11}" text-anchor="end" class="t-xs f-mono" fill="#b91c1c">{afn:.1f}% A</text>')
        p.append(f'<rect x="{bx}" y="{oy + 18}" width="{bw_max}" height="11" rx="3" fill="#f1f5f9"/>')
        p.append(f'<rect x="{bx}" y="{oy + 18}" width="{bw_max * opw / 100.0:.1f}" height="11" rx="3" fill="#d97706"/>')
        p.append(f'<text x="{bx + bw_max + 58}" y="{oy + 27}" text-anchor="end" class="t-xs f-mono" fill="#b45309">{opw:.1f}% O</text>')

    return svg_document(
        1160,
        626,
        "Figure 04 • National Postcode Census & 7-Operator Matrix",
        "Four-Quadrant TSO × DSO Scarcity Lock & All Seven Dutch Grid Operators Compared",
        "Effective postcode lock synthesis across 462,940 PC6 zones (93.96% Afname / 72.14% Opwek) and structural contrast across operators",
        "Sources: Netbeheer Nederland Landelijke Capaciteitskaart API, TenneT, Enexis, Liander, Stedin, Coteq, RENDO & Westland Infra (2026).",
        "\n    ".join(p),
    )


def build_fig06_dutch_energy_value_chain() -> str:
    """Figure 06: Statutory Unbundling Architecture — Physical Electron Path vs Commercial Market Path."""
    p: List[str] = []
    # Top Lane: Physical 50 Hz Regulated Monopoly Layer
    p.append('<rect x="28" y="96" width="1104" height="176" rx="10" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>')
    p.append('<text x="46" y="119" class="t-kicker" fill="#1d4ed8">LAYER A — PHYSICAL 50.00 Hz ELECTRON INFRASTRUCTURE (100% PUBLIC REGULATED MONOPOLIES • WET VET)</text>')
    phys_boxes = [
        (46, "1. Generation Fleet", "132.0 TWh (CBS 2025)", "Wind + Solar 45.0% (59.4 TWh), Gas/WKK, Borssele Nuclear & Ties", "#0f766e"),
        (316, "2. National TSO (TenneT)", "100% Dutch State", "380/220/150/110 kV Backbone + 2 GW Offshore HVDC (Net op Zee)", "#991b1b"),
        (586, "3. Six Regional DSOs", "100% Prov. / Municipal", "Liander, Enexis, Stedin, Westland, Coteq, RENDO (50/20/10/0.4 kV)", "#1d4ed8"),
        (856, "4. Physical EAN Points", "~8.93M Electricity EANs", "KV <=3x80 A (~8.75M homes/SMEs) & GV >3x80 A (~180k sites)", "#0f172a"),
    ]
    for bx, bt, bsub, btxt, col in phys_boxes:
        p.append(f'<rect x="{bx}" y="132" width="250" height="124" rx="8" fill="#ffffff" stroke="{col}" stroke-width="1.6"/>')
        p.append(f'<text x="{bx + 12}" y="154" class="t-lbl" fill="{col}">{esc(bt)}</text>')
        p.append(f'<text x="{bx + 12}" y="171" class="t-xs f-mono" fill="#334155">{esc(bsub)}</text>')
        p.append(f'<text x="{bx + 12}" y="196" class="t-xs" fill="#475569">{esc(btxt[:38])}</text>')
        p.append(f'<text x="{bx + 12}" y="212" class="t-xs" fill="#475569">{esc(btxt[38:])}</text>')
    for ax in (296, 566, 836):
        p.append(f'<line x1="{ax}" y1="194" x2="{ax + 18}" y2="194" stroke="#1d4ed8" stroke-width="2.6" marker-end="url(#arr-blue)"/>')

    # Middle Spine: EDSN + ACM Statutory Firewall
    p.append('<rect x="28" y="286" width="1104" height="68" rx="8" fill="#0f172a"/>')
    p.append('<text x="580" y="313" text-anchor="middle" class="t-lbl" fill="#ffffff">STATUTORY OWNERSHIP UNBUNDLING FIREWALL (SPLITSINGSWET 2006 &amp; 1 JAN 2026 ENERGIEWET) + EDSN / MFFBAS DATA SPINE</text>')
    p.append('<text x="580" y="335" text-anchor="middle" class="t-xs f-mono" fill="#93c5fd">Grid operators may NEVER generate, trade, or supply energy • ACM regulates x-factor WACC tariffs • EDSN routes EAN-18 telemetry &amp; Allocatie 2.0</text>')

    # Bottom Lane: Commercial Wholesale, Balancing & Retail Competition Layer
    p.append('<rect x="28" y="368" width="1104" height="196" rx="10" fill="#fffbeb" stroke="#fcd34d" stroke-width="1.5"/>')
    p.append('<text x="46" y="391" class="t-kicker" fill="#b45309">LAYER B — LIBERALIZED COMMERCIAL TRADING, BALANCING &amp; RETAIL SETTLEMENT LAYER</text>')
    com_boxes = [
        (46, "Wholesale & Derivatives", "ICE Endex + EPEX SPOT + ETPA", "Forward curves, 15-min Day-Ahead & Intraday continuous orderbooks", "#d97706"),
        (316, "BRPs (PVs) & Imbalance", "Programmaverantwoordelijken", "Submit daily E-programma's to TenneT; settle 15-min PTU imbalance", "#7c3aed"),
        (586, "~58 Retail Suppliers & CSPs", "ACM-Licensed Leveranciers", "Essent (29%), Eneco (22%), Vattenfall (21%), Budget, Dynamic & CSPs", "#dc2626"),
        (856, "KV vs. GV Billing Split", "Leveranciersmodel vs. Split", "KV: single supplier bill • GV: separate DSO GTV + B2B energy + MV", "#059669"),
    ]
    for bx, bt, bsub, btxt, col in com_boxes:
        p.append(f'<rect x="{bx}" y="406" width="250" height="140" rx="8" fill="#ffffff" stroke="{col}" stroke-width="1.6"/>')
        p.append(f'<text x="{bx + 12}" y="428" class="t-lbl" fill="{col}">{esc(bt)}</text>')
        p.append(f'<text x="{bx + 12}" y="445" class="t-xs f-mono" fill="#334155">{esc(bsub)}</text>')
        p.append(f'<text x="{bx + 12}" y="{470}" class="t-xs" fill="#475569">{esc(btxt[:38])}</text>')
        p.append(f'<text x="{bx + 12}" y="{486}" class="t-xs" fill="#475569">{esc(btxt[38:])}</text>')
    for ax in (296, 566, 836):
        p.append(f'<line x1="{ax}" y1="476" x2="{ax + 18}" y2="476" stroke="#d97706" stroke-width="2.4" stroke-dasharray="5,3" marker-end="url(#arr-amber)"/>')

    return svg_document(
        1160,
        624,
        "Figure 06 • Dutch Electricity Market Architecture",
        "Statutory Ownership Unbundling: Physical 50 Hz Grid vs. Commercial Wholesale & Retail",
        "Visual companion to energy_market_nl.html: separating public TSO/DSO infrastructure from EPEX SPOT, BRPs, suppliers & CSPs",
        "Sources: Energiewet (1 Jan 2026), Wet onafhankelijk netbeheer (Splitsingswet), ACM Energiemonitor, EDSN & CBS StatLine (2025).",
        "\n    ".join(p),
    )


def build_fig07_edsn_mffbas_spine() -> str:
    """Figure 07: EDSN & MFFBAS Central Digital Clearinghouse Architecture (Allocatie 2.0, MLOEA, GOPACS)."""
    p: List[str] = []
    # Central EDSN Core Bus
    p.append('<rect x="250" y="198" width="660" height="236" rx="12" fill="#0f172a" stroke="#1d4ed8" stroke-width="2"/>')
    p.append('<text x="580" y="224" text-anchor="middle" class="t-kicker" fill="#60a5fa">ENERGIE DATA SERVICES NEDERLAND (EDSN) &amp; MFFBAS B2B CLEARINGHOUSE</text>')
    p.append('<text x="580" y="244" text-anchor="middle" class="t-xs" fill="#cbd5e1">100% Jointly Owned by TenneT, GTS &amp; the 6 Regional DSOs • Connects 100+ Market Parties Across &gt;16.4M E+G EANs</text>')

    modules = [
        ("C-AR Register", "18.3M EAN-18 Master", "Authoritative connection registry: supplier, BRP, tariff, switch & move workflows.", "#38bdf8"),
        ("Allocatie 2.0 (cSMA)", "Live 1 May 2026", "Replaces static profiles with 15-min smart-meter allocation for every BRP & supplier.", "#34d399"),
        ("P4 Batch & MV Hub", "KV Smart + GV Telemetry", "Encrypted P4 smart-meter reads & certified GV Meetverantwoordelijke (Kenter/Fudura) streams.", "#fbbf24"),
        ("CER & Switching", "2.7M+ Switches/Yr", "Contract Einde Register & automated leveranciersmodel supplier switches.", "#a78bfa"),
        ("MLOEA Sub-Metering", "Multi-Supplier EAN", "Splits 1 physical connection into multiple virtual commercial allocation points for BESS/EV.", "#fb7185"),
        ("GOPACS Bridge", "IDCONS Redispatch", "Links TenneT + 4 DSOs to ETPA & EPEX SPOT for location-tagged balance-neutral congestion bids.", "#f97316"),
    ]
    for idx, (mname, mbadge, mdesc, mcol) in enumerate(modules):
        mx = 268 + (idx % 3) * 212
        my = 260 + (idx // 3) * 80
        p.append(f'<rect x="{mx}" y="{my}" width="200" height="70" rx="7" fill="#1e293b" stroke="{mcol}" stroke-width="1.3"/>')
        p.append(f'<text x="{mx + 10}" y="{my + 18}" class="t-xs" fill="{mcol}" font-weight="800">{esc(mname)}</text>')
        p.append(f'<text x="{mx + 190}" y="{my + 18}" text-anchor="end" class="t-xs f-mono" fill="#e2e8f0">{esc(mbadge)}</text>')
        p.append(f'<text x="{mx + 10}" y="{my + 36}" class="t-xs" fill="#cbd5e1">{esc(mdesc[:33])}</text>')
        p.append(f'<text x="{mx + 10}" y="{my + 50}" class="t-xs" fill="#94a3b8">{esc(mdesc[33:68])}</text>')
        if len(mdesc) > 68:
            p.append(f'<text x="{mx + 10}" y="{my + 62}" class="t-xs" fill="#94a3b8">{esc(mdesc[68:])}</text>')

    # Top actors feeding EDSN
    top_nodes = [
        (48, "TenneT TSO & GTS", "National System Balance & HV"),
        (316, "6 Regional DSOs (RNBs)", "Smart Meters, GTV & Grid State"),
        (584, "GV Metering (MVs)", "Kenter • Fudura • TUMS (15-min)"),
        (852, "Prosumer P1 vs. EDSN P4", "Local Real-Time vs. D+1 Settlement"),
    ]
    for tx, tt, ts in top_nodes:
        p.append(f'<rect x="{tx}" y="102" width="248" height="58" rx="8" fill="#eff6ff" stroke="#2563eb"/>')
        p.append(f'<text x="{tx + 124}" y="126" text-anchor="middle" class="t-lbl" fill="#1e40af">{esc(tt)}</text>')
        p.append(f'<text x="{tx + 124}" y="144" text-anchor="middle" class="t-xs" fill="#475569">{esc(ts)}</text>')
        cx = min(max(tx + 124, 280), 880)
        p.append(f'<line x1="{tx + 124}" y1="160" x2="{cx}" y2="196" stroke="#2563eb" stroke-width="1.8" marker-end="url(#arr-blue)"/>')

    # Bottom actors consuming/transacting with EDSN
    bot_nodes = [
        (48, "~58 Retail Suppliers", "Switches, Billing & Dynamic Tariffs"),
        (316, "BRPs (PVs)", "15-min cSMA Volume Reconciliation"),
        (584, "CSPs & Aggregators", "GOPACS Congestion & Flex Bids"),
        (852, "Energy Hubs (GTO) & BESS", "Shared GTV + MLOEA Virtual Split"),
    ]
    for bx, bt, bs in bot_nodes:
        p.append(f'<rect x="{bx}" y="472" width="248" height="58" rx="8" fill="#ecfdf5" stroke="#059669"/>')
        p.append(f'<text x="{bx + 124}" y="496" text-anchor="middle" class="t-lbl" fill="#065f46">{esc(bt)}</text>')
        p.append(f'<text x="{bx + 124}" y="514" text-anchor="middle" class="t-xs" fill="#475569">{esc(bs)}</text>')
        cx = min(max(bx + 124, 280), 880)
        p.append(f'<line x1="{cx}" y1="434" x2="{bx + 124}" y2="470" stroke="#059669" stroke-width="1.8" marker-end="url(#arr-emerald)"/>')

    return svg_document(
        1160,
        590,
        "Figure 07 • Digital Settlement & Telemetry Spine",
        "EDSN & MFFBAS Clearinghouse Architecture: C-AR, Allocatie 2.0 (cSMA), MLOEA & GOPACS",
        "How >16.4 million Dutch EAN-18 endpoints connect grid operators, metering companies, BRPs, suppliers, and congestion markets",
        "Sources: EDSN B.V. (edsn.nl), MFFBAS Programma Allocatie 2.0 (1 May 2026 Go-Live), Netbeheer Nederland MLOEA & GOPACS.",
        "\n    ".join(p),
    )


def build_fig08_market_shares_and_mix() -> str:
    """Figure 08: 4-Panel Dutch Energy Market Shares, 132.0 TWh Generation Mix & Contract Modalities."""
    p: List[str] = []
    panels = [
        (28, 96, 542, 232, "PANEL A • RETAIL SUPPLIER PARENT GROUPS (ACM MARKET SYNTHESIS)", SUPPLIER_MARKET_SHARE, "share_pct", "%"),
        (590, 96, 542, 232, "PANEL B • RECORD 2025 GENERATION MIX (132.0 TWh TOTAL — CBS)", GENERATION_MIX_2025, "share_pct", "%"),
        (28, 344, 542, 214, "PANEL C • WHOLESALE & PRODUCER FLEET CAPACITY SHARE", PRODUCER_FLEET_SHARE, "share_pct", "%"),
        (590, 344, 542, 214, "PANEL D • RETAIL CONTRACT MODALITIES (KV HOUSEHOLDS/SMES)", CONTRACT_MODALITY_SHARE, "pct", "%"),
    ]
    for px, py, pw, ph, ptitle, rows, key, unit in panels:
        p.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
        p.append(f'<text x="{px + 16}" y="{py + 22}" class="t-kicker">{esc(ptitle)}</text>')
        step_y = min(29, int((ph - 42) / max(len(rows), 1)))
        for idx, item in enumerate(rows):
            ry = py + 38 + idx * step_y
            lbl = item.get("name", item.get("source_ennl", item.get("label_ennl", "")))[:36]
            val = float(item[key])
            col = item.get("color", "#1d4ed8")
            extra = f" ({item['twh']:.1f} TWh)" if "twh" in item else ""
            p.append(f'<text x="{px + 16}" y="{ry + 11}" class="t-xs" fill="#0f172a" font-weight="700">{esc(lbl)}</text>')
            bx = px + 236
            bw = round(205.0 * (val / 48.0), 1)
            bw = min(bw, 205.0)
            p.append(f'<rect x="{bx}" y="{ry + 1}" width="205" height="12" rx="3" fill="#f1f5f9"/>')
            p.append(f'<rect x="{bx}" y="{ry + 1}" width="{bw}" height="12" rx="3" fill="{col}"/>')
            p.append(f'<text x="{px + pw - 14}" y="{ry + 11}" text-anchor="end" class="t-xs f-mono" fill="#334155">{val:.1f}{unit}{esc(extra)}</text>')

    return svg_document(
        1160,
        618,
        "Figure 08 • Audited Market Shares & Generation Balance",
        "Dutch Retail Supplier Groups, CBS 2025 132.0 TWh Generation Mix & Contract Modalities",
        "Exact market-share distributions from data/nl_energy_market_and_edsn.json (each panel sums to 100.0%)",
        "Sources: CBS StatLine Elektriciteitsbalans 2025 (132.0 TWh; 45.0% wind+solar, >50% renewables), ACM Energiemonitor & Annual Reports.",
        "\n    ".join(p),
    )


def build_fig12_provincial_deficits_and_ibn_cliff(stations: List[Dict[str, str]]) -> str:
    """Figure 12: 2026->2035 Provincial Deficit Growth, Flex Trajectory & Post-2030 IBN Cliff."""
    p: List[str] = []
    # Panel A (Left): Provincial Afname & Opwek 2026 -> 2035
    p.append('<rect x="28" y="96" width="542" height="456" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="44" y="119" class="t-kicker">PROVINCIAL MW DEFICIT TRAJECTORY (2026 → 2035)</text>')
    p.append('<text x="44" y="138" class="t-h2">Afname (1,252.6 → 2,852.8 MW) &amp; Opwek (248.7 → 2,228.3 MW)</text>')

    provs = ["Noord-Brabant", "Limburg", "Overijssel", "Groningen", "Drenthe"]
    for idx, pv in enumerate(provs):
        sub = [s for s in stations if s["province"] == pv]
        a26 = sum(float(s["deficit_1st_yr_km_afname_mw"]) for s in sub if s["first_year_km_afname"] == "2026")
        a35 = sum(float(s["deficit_2035_km_afname_mw"]) for s in sub)
        o35 = sum(float(s["deficit_2035_km_opwek_mw"]) for s in sub)
        ry = 162 + idx * 74
        p.append(f'<text x="44" y="{ry + 12}" class="t-lbl">{pv} ({len(sub)} stn)</text>')
        bx = 196.0
        s_scale = 260.0 / 1600.0
        p.append(f'<rect x="{bx}" y="{ry}" width="{a35 * s_scale:.1f}" height="14" rx="3" fill="#fca5a5"/>')
        p.append(f'<rect x="{bx}" y="{ry}" width="{a26 * s_scale:.1f}" height="14" rx="3" fill="#dc2626"/>')
        p.append(f'<text x="{bx + a35 * s_scale + 6:.1f}" y="{ry + 11}" class="t-xs f-mono" fill="#991b1b">{a26:.1f} → {a35:,.1f} MW A</text>')
        p.append(f'<rect x="{bx}" y="{ry + 20}" width="{o35 * s_scale:.1f}" height="12" rx="3" fill="#f59e0b"/>')
        p.append(f'<text x="{bx + o35 * s_scale + 6:.1f}" y="{ry + 30}" class="t-xs f-mono" fill="#b45309">2035 Opwek: {o35:,.1f} MW O</text>')

    # Panel B (Top-Right): Commissioning Cliff (IBN Horizon across constrained stations)
    p.append('<rect x="590" y="96" width="542" height="224" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="608" y="119" class="t-kicker">THE 2030–2035 COMMISSIONING CLIFF (INBEDRIJFNAME / IBN)</text>')
    p.append('<text x="608" y="138" class="t-h2">84% of Major Grid Expansions Commission in 2030–2035+</text>')

    buckets: List[Tuple[str, int, str]] = [
        ("2026–2027", 0, "#059669"),
        ("2028–2029", 0, "#0ea5e9"),
        ("2030–2031", 0, "#f59e0b"),
        ("2032–2033", 0, "#ea580c"),
        ("2034–2035+", 0, "#dc2626"),
    ]
    b_counts = [0, 0, 0, 0, 0]
    for s in stations:
        ibn = s["joint_ibn_year"]
        digits = [int(tok) for tok in ibn.replace("-", " ").replace("/", " ").split() if tok.isdigit() and 2024 <= int(tok) <= 2040]
        if not digits:
            if "Onbekend" in ibn or "2035" in ibn:
                b_counts[4] += 1
            continue
        yr = max(digits)
        if yr <= 2027:
            b_counts[0] += 1
        elif yr <= 2029:
            b_counts[1] += 1
        elif yr <= 2031:
            b_counts[2] += 1
        elif yr <= 2033:
            b_counts[3] += 1
        else:
            b_counts[4] += 1

    tot_ibn = max(sum(b_counts), 1)
    for i, ((blbl, _, bcol), cnt) in enumerate(zip(buckets, b_counts)):
        bx = 618 + i * 100
        pct = 100.0 * cnt / tot_ibn
        bh = round(108.0 * (cnt / max(max(b_counts), 1)), 1)
        p.append(f'<rect x="{bx}" y="{278 - bh:.1f}" width="72" height="{bh:.1f}" rx="5" fill="{bcol}"/>')
        p.append(f'<text x="{bx + 36}" y="{272 - bh:.1f}" text-anchor="middle" class="t-xs f-mono" font-weight="800" fill="{bcol}">{cnt} ({pct:.0f}%)</text>')
        p.append(f'<text x="{bx + 36}" y="296" text-anchor="middle" class="t-xs f-mono">{blbl}</text>')

    # Panel C (Bottom-Right): Bijlage 10.6 Annual Flex Volume Bridge (2026 -> 2030 -> 2035)
    p.append('<rect x="590" y="336" width="542" height="216" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append('<text x="608" y="359" class="t-kicker">BIJLAGE 10.6 FLEXIBILITY VOLUME BRIDGE (MWh / YEAR)</text>')
    p.append('<text x="608" y="378" class="t-h2">Directional Shift: Afname Relief Post-2030 vs. Opwek Persistence</text>')
    flex_bars = [
        ("2026 Total Flex", 586180, 10205, "596,385 MWh (98.3% Afname)"),
        ("2030 Total Flex", 467396, 38424, "505,820 MWh (VVL10 hits 99.2 GWh)"),
        ("2035 Total Flex", 521, 89671, "90,192 MWh (99.4% Solar Opwek!)"),
    ]
    for idx, (ylbl, fa, fo, note) in enumerate(flex_bars):
        ry = 404 + idx * 46
        w_a = round(250.0 * (fa / 600000.0), 1)
        w_o = max(round(250.0 * (fo / 600000.0), 1), 3.0)
        p.append(f'<text x="608" y="{ry + 14}" class="t-lbl">{ylbl}</text>')
        p.append(f'<rect x="742" y="{ry + 2}" width="{w_a}" height="16" rx="3" fill="#dc2626"/>')
        p.append(f'<rect x="{742 + w_a:.1f}" y="{ry + 2}" width="{w_o}" height="16" rx="3" fill="#f59e0b"/>')
        p.append(f'<text x="{750 + w_a + w_o:.1f}" y="{ry + 14}" class="t-xs f-mono">{note}</text>')

    return svg_document(
        1160,
        612,
        "Figure 12 • Scarcity Horizon & Commissioning Cliff",
        "Enexis 2026–2035 Deficit Growth, Post-2030 IBN Cliff & Directional MWh Flex Shift",
        "Why bridge contracts and non-wires solutions are indispensable through 2032: 84% of HV/MS reinforcements arrive in 2030–2035+",
        "Sources: Enexis Netbeheer Definitief Investeringsplan 2026-2035 (Bijlage 10.2, 10.5 & 10.6; 119 station records).",
        "\n    ".join(p),
    )


def build_fig13_industrial_and_co2_triangulation(clusters: List[Dict[str, str]]) -> str:
    """Figure 13: 20 Industrial Clusters Operator Domain Split & Process-CO2 Bias Waterfall."""
    tri = audit_industrial_clusters_triangulation(clusters)
    p: List[str] = []
    # Left panel: +9,640 MW Operator Domain Attribution
    p.append('<rect x="28" y="96" width="542" height="446" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="119" class="t-kicker">20 REGIONAL INDUSTRIAL CLUSTERS (~2,408 MW EXISTING → +9,640 MW)</text>')
    p.append('<text x="46" y="138" class="t-h2">Grid-Operator Domain Attribution Preventing TSO/DSO Conflation</text>')
    p.append('<text x="46" y="156" class="t-sm">Only +880 MW (+785 MW pure Enexis MS + +95 MW RENDO corridor) hits regional MS directly</text>')

    domains = [
        ("TenneT EHV / HS Direct (110–380 kV)", 3500.0, "#991b1b", "Eemshaven (+3,500 MW: offshore wind H2, data centers, Oostpolder)"),
        ("Mixed TenneT HS + Enexis MS", 3230.0, "#d97706", "Moerdijk (+950), Brainport (+650), W-Brabant (+390), Limburg, Twente, Drenthe"),
        ("Private GDS + TenneT / Enexis Coupled", 2030.0, "#7c3aed", "Chemelot USG (+1,000 MW on 380kV Graetheide), Chemport (+850), EMMTEC (+180)"),
        ("Pure Enexis 10/20 kV MS Primary", tri["pure_enexis_ms_add_mw"], "#1d4ed8", "NO-Brabant (+280), Venlo (+240), Zwolle (+190), Enschede (+75 MW)"),
        ("Enexis + N.V. RENDO Enclave Corridor", tri["rendo_enclave_corridor_mw"], "#059669", "SW-Drenthe / Hoogeveen Buitenvaart (OS Riegmeer RENDO enclave: +95 MW)"),
    ]
    for i, (dname, mw_val, col, note) in enumerate(domains):
        ry = 178 + i * 68
        bw = round(310.0 * (mw_val / 3500.0), 1)
        p.append(f'<text x="46" y="{ry + 12}" class="t-lbl" fill="{col}">{esc(dname)}</text>')
        p.append(f'<rect x="46" y="{ry + 18}" width="320" height="14" rx="4" fill="#f1f5f9"/>')
        p.append(f'<rect x="46" y="{ry + 18}" width="{bw}" height="14" rx="4" fill="{col}"/>')
        p.append(f'<text x="550" y="{ry + 29}" text-anchor="end" class="t-xs f-mono" font-weight="800" fill="{col}">+{mw_val:,.0f} MW</text>')
        p.append(f'<text x="46" y="{ry + 46}" class="t-xs" fill="#475569">{esc(note)}</text>')

    # Right panel: Thermodynamic Process-CO2 Bias Waterfall & Agro-Food Seasonal Uplift
    p.append('<rect x="590" y="96" width="542" height="446" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append('<text x="608" y="119" class="t-kicker">THERMODYNAMIC &amp; SEASONAL TRIANGULATION AUDIT</text>')
    p.append('<text x="608" y="138" class="t-h2">Avoiding 1,975.2 MW Process-CO₂ Bias &amp; 3,200 h Agro Peaking</text>')

    steps = [
        ("1. Naive Uncorrected EU-ETS CO₂ Conversion", f"{tri['naive_uncorrected_equiv_mw']:,.1f} MW", "#64748b", "Treats all PRTR/ETS CO2 as natural gas at 56.6 kg/GJ (ignores calcination/feedstock)."),
        ("2. Deduct Non-Energetic Process CO₂ (ψ_proc & EF)", f"-{tri['process_co2_and_ef_bias_avoided_mw']:,.1f} MW", "#dc2626", "Removes mineral wool/glass/NH3/cracker feedstock bias (e.g., Rockwool -49.8 MW_e)."),
        ("3. Audited 2030–2035 Electrification Baseline", f"+{tri['total_electrification_add_mw']:,.1f} MW", "#059669", "Includes COP >= 0.50 floor for green H2 electrolyzers (η_LHV ~65%)."),
        ("4. Autumn/Winter Agro-Campaign Peak Uplift", f"+{tri['seasonal_agro_campaign_winter_uplift_mw']:,.1f} MW", "#d97706", "Sugar-beet/starch campaigns (Cosun VVL10, Avebe) run 3,200 h/yr = 2.50x winter peak!"),
    ]
    for idx, (st_lbl, st_val, col, desc) in enumerate(steps):
        sy = 166 + idx * 86
        p.append(f'<rect x="608" y="{sy}" width="506" height="74" rx="8" fill="#ffffff" stroke="#e2e8f0"/>')
        p.append(f'<rect x="608" y="{sy}" width="5" height="74" rx="2.5" fill="{col}"/>')
        p.append(f'<text x="624" y="{sy + 23}" class="t-lbl" fill="#0f172a">{esc(st_lbl)}</text>')
        p.append(f'<text x="1100" y="{sy + 23}" text-anchor="end" class="f-mono" font-size="14" font-weight="800" fill="{col}">{esc(st_val)}</text>')
        p.append(f'<text x="624" y="{sy + 44}" class="t-xs" fill="#475569">{esc(desc[:68])}</text>')
        if len(desc) > 68:
            p.append(f'<text x="624" y="{sy + 58}" class="t-xs" fill="#475569">{esc(desc[68:])}</text>')

    return svg_document(
        1160,
        602,
        "Figure 13 • Grootverbruik Industrial Triangulation",
        "20 Industrial Clusters: Operator Domain Split (+9,640 MW) & Process-CO₂ Bias Correction",
        "Exact output from audit_industrial_clusters_triangulation(): deducting non-fuel CO₂ (-1,975.2 MW) and modeling 3,200 h agro peaks",
        "Sources: NEa EU-ETS Registry, PBL/TNO MIDDEN, RVO PRTR & SDE++, CES 3.0 / pMIEK & Enexis Grid Topology Pipeline (v2.2).",
        "\n    ".join(p),
    )


def build_fig14_iec60076_dunkelflaute_curve() -> str:
    """Figure 14: Exact 72-Hour IEC 60076-7 Dunkelflaute Transformer Hot-Spot & Aging Curve."""
    res_unmit = simulate_iec60076_dunkelflaute_aging(bivalent_hybrid_gas_cutover=False)
    res_hyb = simulate_iec60076_dunkelflaute_aging(bivalent_hybrid_gas_cutover=True)

    # Reconstruct 30-min trajectory points using identical IEC 60076-7 ODE parameters
    def trace_hs(hybrid: bool) -> List[Tuple[float, float]]:
        dt_h, tau_oil_h, tau_w_h = 5.0 / 60.0, 3.0, 7.0 / 60.0
        eff_amb = -10.0 + 12.0
        k0 = 0.70 if hybrid else 1.15
        doil = 55.0 * (((1.0 + 5.0 * k0 * k0) / 6.0) ** 0.8) * 0.85
        dhs = 23.0 * (k0 ** 1.6)
        pts: List[Tuple[float, float]] = []
        for step in range(int(72 * 12) + 1):
            t_h = step * dt_h
            hod = t_h % 24.0
            k = (0.78 if 17 <= hod < 21 else (0.68 if 7 <= hod < 10 else 0.52)) if hybrid else (1.72 if 17 <= hod < 21 else (1.42 if 7 <= hod < 10 else 1.18))
            doil_u = 55.0 * (((1.0 + 5.0 * k * k) / 6.0) ** 0.8)
            dhs_u = 23.0 * (k ** 1.6)
            doil += (doil_u - doil) * (1.0 - math.exp(-dt_h / tau_oil_h))
            dhs += (dhs_u - dhs) * (1.0 - math.exp(-dt_h / tau_w_h))
            if step % 6 == 0:
                pts.append((t_h, eff_amb + doil + dhs))
        return pts

    pts_u = trace_hs(False)
    pts_h = trace_hs(True)

    p: List[str] = []
    gx, gy, gw, gh = 78.0, 118.0, 700.0, 404.0
    p.append('<rect x="28" y="96" width="772" height="464" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')

    def xp(th: float) -> float:
        return round(gx + gw * (th / 72.0), 1)

    def yp(tc: float) -> float:
        return round(gy + gh * (180.0 - tc) / 160.0, 1)

    # Danger zone > 140 C (free-gas bubble flashover)
    p.append(f'<rect x="{gx}" y="{yp(180)}" width="{gw}" height="{yp(140) - yp(180):.1f}" fill="#fee2e2" fill-opacity="0.78"/>')
    p.append(f'<text x="{gx + 10}" y="{yp(168)}" class="t-xs f-mono" fill="#991b1b">IEC 60076-7 EMERGENCY BUBBLE-EVOLUTION DIELECTRIC FLASHOVER ZONE (&gt;140 °C)</text>')

    for tc in (20, 60, 98, 120, 140, 160, 180):
        yt = yp(tc)
        col = "#dc2626" if tc == 140 else ("#d97706" if tc == 98 else "#e2e8f0")
        da = ' stroke-dasharray="5,3"' if tc in (98, 140) else ""
        p.append(f'<line x1="{gx}" y1="{yt}" x2="{gx + gw}" y2="{yt}" stroke="{col}" stroke-width="{1.5 if tc in (98, 140) else 0.9}"{da}/>')
        p.append(f'<text x="{gx - 8}" y="{yt + 3}" text-anchor="end" class="t-xs f-mono">{tc} °C</text>')

    for hr in range(0, 73, 12):
        xh = xp(hr)
        p.append(f'<line x1="{xh}" y1="{gy}" x2="{xh}" y2="{gy + gh}" stroke="#f1f5f9"/>')
        p.append(f'<text x="{xh}" y="{gy + gh + 16}" text-anchor="middle" class="t-xs f-mono">t={hr}h (Day {hr // 24 + 1 if hr < 72 else 3})</text>')

    p.append(f'<polyline points="{" ".join(f"{xp(t)},{yp(v)}" for t, v in pts_u)}" fill="none" stroke="#dc2626" stroke-width="2.8"/>')
    p.append(f'<polyline points="{" ".join(f"{xp(t)},{yp(v)}" for t, v in pts_h)}" fill="none" stroke="#059669" stroke-width="2.8"/>')
    p.append(f'<text x="{xp(56)}" y="{yp(res_unmit.peak_hotspot_c) - 8}" text-anchor="middle" class="t-xs f-mono halo" fill="#dc2626">Peak θ_hs = {res_unmit.peak_hotspot_c:.1f} °C ({res_unmit.hours_above_140c_bubble_limit:.1f} h &gt; 140 °C)</text>')
    p.append(f'<text x="{xp(44)}" y="{yp(res_hyb.peak_hotspot_c) - 8}" text-anchor="middle" class="t-xs f-mono halo" fill="#059669">Bivalent Hybrid Cutover: Peak θ_hs = {res_hyb.peak_hotspot_c:.1f} °C</text>')

    # Right KPI Scorecard
    rx, rw = 816.0, 316.0
    p.append(f'<rect x="{rx}" y="96" width="{rw}" height="464" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append(f'<text x="{rx + 16}" y="119" class="t-kicker">72-HOUR (-10 °C) ODE DIAGNOSTICS</text>')
    p.append(f'<text x="{rx + 16}" y="139" class="t-h2">Unmitigated vs. Bivalent Hybrid</text>')

    cards = [
        ("Unmitigated All-Electric + Bijstook", "#dc2626", [
            f"Peak Winding Hot-Spot: {res_unmit.peak_hotspot_c:.2f} °C",
            f"Peak Top-Oil Temp: {res_unmit.peak_top_oil_c:.2f} °C",
            f"Hours >140 °C Bubble Limit: {res_unmit.hours_above_140c_bubble_limit:.2f} h",
            f"Kraft Paper Aging Lost: {res_unmit.equivalent_aging_days_lost:,.1f} days!",
        ]),
        ("Bivalent Hybrid Gas Cutover (<= -2 °C)", "#059669", [
            f"Peak Winding Hot-Spot: {res_hyb.peak_hotspot_c:.2f} °C",
            f"Peak Top-Oil Temp: {res_hyb.peak_top_oil_c:.2f} °C",
            f"Hours >140 °C Bubble Limit: {res_hyb.hours_above_140c_bubble_limit:.2f} h",
            f"Kraft Paper Aging Lost: {res_hyb.equivalent_aging_days_lost:.2f} days",
        ]),
    ]
    for ci, (ctitle, col, lines) in enumerate(cards):
        cy = 156 + ci * 164
        p.append(f'<rect x="{rx + 14}" y="{cy}" width="{rw - 28}" height="148" rx="8" fill="#ffffff" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'<text x="{rx + 26}" y="{cy + 22}" class="t-lbl" fill="{col}">{esc(ctitle)}</text>')
        for li, ln in enumerate(lines):
            p.append(f'<text x="{rx + 26}" y="{cy + 48 + li * 23}" class="t-xs f-mono" fill="#1e293b">{esc(ln)}</text>')

    p.append(f'<text x="{rx + 16}" y="502" class="t-xs" fill="#334155">Why DTR works in mild winters (&lt;4 h peak)</text>')
    p.append(f'<text x="{rx + 16}" y="518" class="t-xs" fill="#334155">but fails during multi-day frost: τ_oil = 3 h</text>')
    p.append(f'<text x="{rx + 16}" y="534" class="t-xs" fill="#334155">ratchets enclosed compactstation oil temperature.</text>')

    return svg_document(
        1160,
        620,
        "Figure 14 • IEC 60076-7 Winter Dunkelflaute Physics",
        "72-Hour (-10 °C) Transformer Hot-Spot Ratcheting vs. Bivalent Hybrid Gas Peak-Shaving",
        "Exact 5-minute ODE trajectory from simulate_iec60076_dunkelflaute_aging(): enclosed compactstation (+12 K) Kraft-paper aging & bubble risk",
        "Sources: IEC 60076-7:2018 Mineral-Oil Transformer Loading Guide, TNO/NBNL Hybrid Heat Pump Studies & Enexis Topology Pipeline.",
        "\n    ".join(p),
    )


def build_fig15_post2027_saldering_and_vpp_herding() -> str:
    """Figure 15: Post-2027 Salderingsregeling Repeal, 10:15 Battery Cliff & VPP Herding vs Droop."""
    p: List[str] = []
    # Left panel: LV Feeder Terminal Voltage Profile across Day (207 V .. 275 V)
    gx, gy, gw, gh = 78.0, 132.0, 640.0, 390.0
    p.append('<rect x="28" y="96" width="714" height="458" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="118" class="t-kicker">POST-1 JAN 2027 SALDERINGSREGELING REPEAL: LV FEEDER VOLTAGE DYNAMICS</text>')

    def xh(hr: float) -> float:
        return round(gx + gw * (hr / 24.0), 1)

    def yv(volts: float) -> float:
        return round(gy + gh * (280.0 - volts) / 80.0, 1)

    # EN 50160 safe band (207 V - 253 V)
    p.append(f'<rect x="{gx}" y="{yv(280)}" width="{gw}" height="{yv(253) - yv(280):.1f}" fill="#fee2e2" fill-opacity="0.72"/>')
    p.append(f'<rect x="{gx}" y="{yv(253)}" width="{gw}" height="{yv(207) - yv(253):.1f}" fill="#ecfdf5" fill-opacity="0.55"/>')
    p.append(f'<line x1="{gx}" y1="{yv(253)}" x2="{gx + gw}" y2="{yv(253)}" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="5,3"/>')
    p.append(f'<text x="{gx + 8}" y="{yv(253) - 5}" class="t-xs f-mono" fill="#dc2626">253.0 V Inverter Trip Ceiling (+10% EN 50160)</text>')
    p.append(f'<line x1="{gx}" y1="{yv(230)}" x2="{gx + gw}" y2="{yv(230)}" stroke="#64748b" stroke-width="1.0"/>')

    for v in (210, 230, 253, 270):
        p.append(f'<text x="{gx - 8}" y="{yv(v) + 3}" text-anchor="end" class="t-xs f-mono">{v} V</text>')
    for h in range(0, 25, 3):
        p.append(f'<text x="{xh(h)}" y="{gy + gh + 16}" text-anchor="middle" class="t-xs f-mono">{h:02d}:00</text>')

    # Uncoordinated greedy BESS + EPEX +1800 EUR/MWh VPP dump at 19:15 (272.8 V spike!)
    uncoord = [(0, 229), (6, 228), (8, 231), (10.0, 233), (10.25, 256.5), (12, 258.4), (14, 256.0), (17, 224), (18.5, 214), (19.0, 218), (19.25, 272.8), (19.75, 266.0), (20.2, 222), (22, 227), (24, 229)]
    droop = [(0, 230), (6, 229), (8, 231), (10.25, 238), (12, 246.2), (14, 245.5), (17, 226), (18.5, 221), (19.25, 248.8), (20.0, 244.0), (21, 228), (24, 230)]

    p.append(f'<polyline points="{" ".join(f"{xh(t)},{yv(v)}" for t, v in uncoord)}" fill="none" stroke="#dc2626" stroke-width="2.8"/>')
    p.append(f'<polyline points="{" ".join(f"{xh(t)},{yv(v)}" for t, v in droop)}" fill="none" stroke="#059669" stroke-width="2.8"/>')
    p.append(f'<text x="{xh(10.3)}" y="{yv(261)}" class="t-xs f-mono halo" fill="#b45309">10:15 Battery Full Cliff!</text>')
    p.append(f'<text x="{xh(18.0)}" y="{yv(275)}" text-anchor="middle" class="t-xs f-mono halo" fill="#dc2626">VPP Imbalance Herding: 272.8 V (298% I²R)</text>')
    p.append(f'<text x="{xh(15.2)}" y="{yv(242)}" class="t-xs f-mono halo" fill="#047857">Autonomous P(U)/Q(U) Droop: &lt;= 248.8 V (2.87% loss)</text>')

    # Right explanation cards
    rx, rw = 758.0, 374.0
    p.append(f'<rect x="{rx}" y="96" width="{rw}" height="458" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append(f'<text x="{rx + 16}" y="119" class="t-kicker">BEHAVIORAL &amp; CONTROL FAILURE MODES</text>')
    p.append(f'<text x="{rx + 16}" y="139" class="t-h2">Why Repealing Net-Metering Needs Droop</text>')
    boxes = [
        ("Failure 1: 10:15 Saturation Cliff", "#d97706", "Greedy self-consumption charges 5-10 kWh home batteries at 08:00-10:15; batteries hit 100% SoC BEFORE the 13:00 solar peak, restoring 100% export surge."),
        ("Failure 2: EPEX / Imbalance VPP Herding", "#dc2626", "When TenneT imbalance hits +€1,800/MWh or EPEX = €0.00/MWh, thousands of dynamic-tariff batteries/EVs discharge or charge at 1.00 coincidence (272.8 V)."),
        ("Remedy (RND-06): Mandatory P(U)/Q(U) + Envelopes", "#059669", "Local voltage-droop curves in NEN-EN 50549-1 + DSO dynamic kW envelopes cap street voltage at 248.8 V and keep LV cable losses at 2.87% without cloud lag."),
    ]
    for bi, (bt, col, bd) in enumerate(boxes):
        by = 158 + bi * 126
        p.append(f'<rect x="{rx + 14}" y="{by}" width="{rw - 28}" height="114" rx="8" fill="#ffffff" stroke="{col}" stroke-width="1.4"/>')
        p.append(f'<text x="{rx + 26}" y="{by + 22}" class="t-lbl" fill="{col}">{esc(bt)}</text>')
        for li, ch in enumerate([bd[:48], bd[48:96], bd[96:144], bd[144:]]):
            if ch.strip():
                p.append(f'<text x="{rx + 26}" y="{by + 42 + li * 16}" class="t-xs" fill="#334155">{esc(ch.strip())}</text>')

    return svg_document(
        1160,
        614,
        "Figure 15 • Post-2027 Saldering & VPP Synchronization",
        "Home-Battery Saturation Cliffs & Dynamic-Tariff VPP Herding vs. Autonomous P(U)/Q(U) Droop",
        "Why price signals without local grid-voltage envelopes create artificial 1.00 coincidence spikes on 400 V Dutch feeders",
        "Sources: Wet afbouw salderingsregeling (1 Jan 2027), NEN-EN 50549-1, Netbeheer Nederland Smart Storage & Enexis RND-06 Simulation.",
        "\n    ".join(p),
    )


def build_fig16_heq_regimes_and_lorenz(stations: List[Dict[str, str]]) -> str:
    """Figure 16: Equivalent Congestion Hours (H_eq) Regimes & Exact Lorenz Concentration Curves."""
    # Classify constrained stations by H_eq = flex_2026_afname_mwh / deficit_2026_mw
    needle, diurnal, chronic = [], [], []
    for s in stations:
        dmw = float(s["deficit_1st_yr_km_afname_mw"])
        fmwh = int(s["flex_need_2026_afname_mwh"])
        if dmw <= 0.0:
            continue
        heq = fmwh / dmw
        if heq < 50.0:
            needle.append((s, heq, fmwh))
        elif heq <= 400.0:
            diurnal.append((s, heq, fmwh))
        else:
            chronic.append((s, heq, fmwh))

    tot_flex_a = max(sum(int(s["flex_need_2026_afname_mwh"]) for s in stations), 1)
    p: List[str] = []
    # Left panel: 3-Regime Triage Distribution
    p.append('<rect x="28" y="96" width="542" height="452" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="119" class="t-kicker">EMPIRICAL LAW 1 — EQUIVALENT CONGESTION HOURS (H_eq = E_flex / ΔP)</text>')
    p.append('<text x="46" y="139" class="t-h2">Three Distinct Operational Regimes Across Constrained Stations</text>')

    regimes = [
        ("Regime A: Needle-Peak (H_eq < 50 h/yr)", len(needle), sum(x[2] for x in needle), "#059669", "Sharp winter/solar spikes or bay limits. Ideal for TDTR (85% hours), GOPACS IDCONS & DTR."),
        ("Regime B: Diurnal Cyclic (50 – 400 h/yr)", len(diurnal), sum(x[2] for x in diurnal), "#d97706", "Recurring daily peaks. Solved by 4-hr BESS, Blokstroom night windows & GTO industrial hubs."),
        ("Regime C: Chronic Structural (> 400 h/yr)", len(chronic), sum(x[2] for x in chronic), "#dc2626", "4h BESS cannot clear multi-day energy! Needs Spitsstrook N-1, Prefab Stations & H2/Gas."),
    ]
    for idx, (rtitle, cnt, mwh_sum, col, desc) in enumerate(regimes):
        ry = 162 + idx * 120
        share = 100.0 * mwh_sum / tot_flex_a
        p.append(f'<rect x="46" y="{ry}" width="506" height="106" rx="8" fill="#f8fafc" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'<text x="62" y="{ry + 22}" class="t-lbl" fill="{col}">{esc(rtitle)}</text>')
        p.append(f'<text x="536" y="{ry + 22}" text-anchor="end" class="t-xs f-mono" font-weight="800" fill="{col}">{cnt} stations • {share:.1f}% of MWh</text>')
        p.append(f'<rect x="62" y="{ry + 32}" width="474" height="12" rx="4" fill="#e2e8f0"/>')
        p.append(f'<rect x="62" y="{ry + 32}" width="{max(4.74 * share, 4.0):.1f}" height="12" rx="4" fill="{col}"/>')
        p.append(f'<text x="62" y="{ry + 62}" class="t-xs f-mono" fill="#1e293b">2026 Afname Flex Volume: {mwh_sum:,} MWh / yr</text>')
        p.append(f'<text x="62" y="{ry + 80}" class="t-xs" fill="#475569">{esc(desc[:74])}</text>')
        if len(desc) > 74:
            p.append(f'<text x="62" y="{ry + 94}" class="t-xs" fill="#475569">{esc(desc[74:])}</text>')

    # Right panel: Exact Lorenz Curves across all 119 stations
    p.append('<rect x="590" y="96" width="542" height="452" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="608" y="119" class="t-kicker">EMPIRICAL LAW 2 — EXTREME PARETO &amp; LORENZ CONCENTRATION</text>')
    p.append('<text x="608" y="139" class="t-h2">Lorenz Curves Across All 119 Enexis Stations (MW vs. MWh)</text>')

    lx0, ly0, lsize = 656.0, 170.0, 320.0
    p.append(f'<rect x="{lx0}" y="{ly0}" width="{lsize}" height="{lsize}" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append(f'<line x1="{lx0}" y1="{ly0 + lsize}" x2="{lx0 + lsize}" y2="{ly0}" stroke="#94a3b8" stroke-dasharray="4,4"/>')

    def lorenz_pts(vals: List[float]) -> Tuple[str, float]:
        sv = sorted(max(v, 0.0) for v in vals)
        n = len(sv)
        tot = sum(sv) or 1.0
        cum = 0.0
        coords = [f"{lx0},{ly0 + lsize}"]
        area = 0.0
        prev_y = 0.0
        for i, v in enumerate(sv, 1):
            cum += v
            yn = cum / tot
            area += 0.5 * (prev_y + yn) / n
            prev_y = yn
            coords.append(f"{lx0 + lsize * (i / n):.1f},{ly0 + lsize * (1.0 - yn):.1f}")
        gini = 1.0 - 2.0 * area
        return " ".join(coords), gini

    pts_mw26, g_mw26 = lorenz_pts([float(s["deficit_1st_yr_km_afname_mw"]) for s in stations])
    pts_flx26, g_flx26 = lorenz_pts([float(int(s["flex_need_2026_afname_mwh"]) + int(s["flex_need_2026_opwek_mwh"])) for s in stations])
    pts_flx35, g_flx35 = lorenz_pts([float(int(s["flex_need_2035_afname_mwh"]) + int(s["flex_need_2035_opwek_mwh"])) for s in stations])

    p.append(f'<polyline points="{pts_mw26}" fill="none" stroke="#2563eb" stroke-width="2.5"/>')
    p.append(f'<polyline points="{pts_flx26}" fill="none" stroke="#d97706" stroke-width="2.6"/>')
    p.append(f'<polyline points="{pts_flx35}" fill="none" stroke="#dc2626" stroke-width="2.6"/>')

    p.append(f'<text x="{lx0 + 160}" y="{ly0 + lsize + 18}" text-anchor="middle" class="t-xs f-mono">Cumulative Share of 119 Substations (0% → 100%)</text>')
    p.append(f'<text x="{lx0 + 12}" y="{ly0 + 22}" class="t-xs f-mono" fill="#2563eb">━━ MW Deficit (Gini = {g_mw26:.3f})</text>')
    p.append(f'<text x="{lx0 + 12}" y="{ly0 + 40}" class="t-xs f-mono" fill="#b45309">━━ 2026 Flex MWh (Gini = {g_flx26:.3f})</text>')
    p.append(f'<text x="{lx0 + 12}" y="{ly0 + 58}" class="t-xs f-mono" fill="#dc2626">━━ 2035 Flex MWh (Gini = {g_flx35:.3f})</text>')
    p.append(f'<text x="608" y="530" class="t-xs" fill="#334155">Top 5 stations = 62.6% of all 2026 MWh flex; by 2035 just 2 stations (Venray* &amp; Hapert*) = 97.1%!</text>')

    return svg_document(
        1160,
        608,
        "Figure 16 • Empirical Laws of Grid Scarcity",
        "Bimodal Equivalent Congestion Hours (H_eq) & Lorenz Pareto Concentration (Gini 0.71–0.98)",
        "Computed directly across all 119 Enexis HV/MS stations: why 4-hour batteries solve Diurnal hubs while Chronic stations require copper/molecules",
        "Sources: Enexis IP 2026-2035 (Bijlage 10.2 & 10.6) & Technical Report Section 3.8 Empirical Laws.",
        "\n    ".join(p),
    )


def generate_problem_and_market_figures(out_dir: Path = FIGURES_DIR) -> List[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    _, stations, clusters = load_spatial_datasets()
    specs = [
        ("fig02_regional_grid_pocket_cutaway_infographic.svg", build_fig02_regional_grid_pocket_cutaway()),
        ("fig03_diurnal_duck_curve_and_ghost_gtv_chart.svg", build_fig03_diurnal_duck_curve_and_ghost_gtv()),
        ("fig04_4quadrant_pc6_lock_and_7operators.svg", build_fig04_4quadrant_and_7operators()),
        ("fig06_dutch_energy_value_chain_architecture.svg", build_fig06_dutch_energy_value_chain()),
        ("fig07_edsn_mffbas_allocatie20_spine.svg", build_fig07_edsn_mffbas_spine()),
        ("fig08_nl_market_shares_and_132twh_mix.svg", build_fig08_market_shares_and_mix()),
        ("fig12_provincial_deficits_and_ibn_cliff_2026_2035.svg", build_fig12_provincial_deficits_and_ibn_cliff(stations)),
        ("fig13_industrial_20clusters_domain_and_co2_bias.svg", build_fig13_industrial_and_co2_triangulation(clusters)),
        ("fig14_iec60076_72h_dunkelflaute_thermal_curve.svg", build_fig14_iec60076_dunkelflaute_curve()),
        ("fig15_post2027_saldering_vpp_herding_vs_droop.svg", build_fig15_post2027_saldering_and_vpp_herding()),
        ("fig16_heq_regimes_and_lorenz_gini_curves.svg", build_fig16_heq_regimes_and_lorenz(stations)),
    ]
    written: List[Path] = []
    for fname, content in specs:
        fp = out_dir / fname
        fp.write_text(content, encoding="utf-8", newline="\n")
        written.append(fp)
    return written
