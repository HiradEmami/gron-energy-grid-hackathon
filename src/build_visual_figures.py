"""
Topology, AC DistFlow, Power Electronics, Economics, Hackathon & Governance Visual Plates
(`build_visual_figures.py`).

Generates `fig17` .. `fig28` and orchestrates all 28 publication-grade vector plates
(`assets/figures/fig01_...svg` .. `fig28_...svg`) for the 7-Volume Reading & Research Series.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, List

sys.dont_write_bytecode = True

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from congestion_benchmarks_and_top5 import (  # noqa: E402
    INTERNATIONAL_BENCHMARKS,
    TOP_5_RANKED_SOLUTIONS,
)
from congestion_economics_data import (  # noqa: E402
    ECONOMIC_DAMAGE_CHANNELS,
    NATIONAL_KPIS,
)
from congestion_evidence_ledger import CONGESTION_EVIDENCE_LEDGER  # noqa: E402
from enexis_graph_topology_pipeline import (  # noqa: E402
    MSEdge,
    MSNode,
    STANDARD_MS_CABLE_IMPEDANCE,
    extract_multi_root_radial_forest,
    run_enexis_ms_reconfiguration_benchmark,
    solve_radial_distflow,
)
from html_demo_assets import AUDIT_LEDGER  # noqa: E402
from html_glossary_assets import GLOSSARY_TERMS  # noqa: E402
from html_schema_and_solutions_assets import (  # noqa: E402
    DATASET_SCHEMAS,
    EXTRA_INNOVATION_AUDIT_ENTRIES,
    SOLUTIONS_CATALOG,
)
from powerup_drenthe_assets import (  # noqa: E402
    CHALLENGE_TRACKS,
    DON_WORK_PACKAGES,
    build_powerup_drenthe_payload,
)
from visual_atlas_maps import FIGURES_DIR, clip_text, esc, generate_cartographic_figures, svg_document, wrap_text  # noqa: E402
from visual_problem_and_market_figures import generate_problem_and_market_figures  # noqa: E402


def build_fig17_5tier_topology_and_cyclomatic() -> str:
    """Figure 17: Enexis 5-Tier Multi-Voltage Architecture & Multi-Root Kruskal Spanning Forest."""
    p: List[str] = []
    # Left panel: 5-tier vertical network stack
    p.append('<rect x="28" y="96" width="536" height="456" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="119" class="t-kicker">SCHEMATIC MULTI-VOLTAGE ASSET HIERARCHY</text>')
    p.append('<text x="46" y="139" class="t-h2">From TenneT 380 kV Backbone to 0.4 kV Residential Streets</text>')

    tiers = [
        ("Tier 1 • TenneT EHV / HS", "380 / 220 / 150 / 110 kV", "Meshed national N-1 transmission grid (271 areas)", "#991b1b", "#fef2f2"),
        ("Tier 2 • HS/MS Verdeelstations", "119 Primary Records (118 Sites)", "N-1 power transformers (40-100 MVA) + 10/20 kV rail bays", "#dc2626", "#fff1f2"),
        ("Tier 3 • MS-T Transportnet", "20 kV / 10 kV • 240-630Al XLPE", "7.10 MVA (10 kV) to 14.20 MVA (20 kV) high-capacity trunks", "#d97706", "#fffbeb"),
        ("Tier 4 • MS-D Distributieringen", "10 kV • 150Al XLPE (5.28 MVA)", "Built as physical rings; operated RADIALLY via Netopeningen", "#1d4ed8", "#eff6ff"),
        ("Tier 5 • MS/LS &amp; 0.4 kV LS Net", "Local MS/LS Stations • 400 V", "250-630 kVA ONAN compactstations feeding 2.99M connections", "#059669", "#ecfdf5"),
    ]
    for i, (tt, tsub, tdesc, col, bg) in enumerate(tiers):
        ty = 156 + i * 76
        p.append(f'<rect x="46" y="{ty}" width="500" height="62" rx="8" fill="{bg}" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'<text x="62" y="{ty + 21}" class="t-lbl" fill="{col}">{tt}</text>')
        p.append(f'<text x="532" y="{ty + 21}" text-anchor="end" class="t-xs f-mono" fill="#1e293b">{esc(tsub)}</text>')
        p.append(f'<text x="62" y="{ty + 43}" class="t-xs" fill="#334155">{esc(tdesc)}</text>')
        if i < 4:
            p.append(f'<line x1="296" y1="{ty + 62}" x2="296" y2="{ty + 75}" stroke="#475569" stroke-width="2" marker-end="url(#arr-slate)"/>')

    # Right panel: Multi-Root Planarized Graph & Cyclomatic Theorem
    p.append('<rect x="580" y="96" width="552" height="456" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append('<text x="598" y="119" class="t-kicker">MULTI-ROOT SPANNING FOREST &amp; CYCLOMATIC THEOREM</text>')
    p.append('<text x="598" y="139" class="t-h2">ν(G_phys) = |E_MS| − |V_MS| + |V_HS/MS| = |E_open|</text>')

    # Schematic of 2 HS/MS roots + 5 MS ring buses + 1 open tie switch
    p.append('<rect x="598" y="156" width="516" height="226" rx="8" fill="#ffffff" stroke="#e2e8f0"/>')
    # Roots R1, R2
    p.append('<rect x="630" y="182" width="110" height="40" rx="6" fill="#dc2626"/><text x="685" y="206" text-anchor="middle" class="t-xs f-mono" fill="#fff">Root 1: ZLH 10kV</text>')
    p.append('<rect x="974" y="182" width="110" height="40" rx="6" fill="#1d4ed8"/><text x="1029" y="206" text-anchor="middle" class="t-xs f-mono" fill="#fff">Root 2: ZLF 10kV</text>')
    nodes_xy = [("B1", 650, 278), ("B2", 745, 336), ("B3", 856, 336), ("B4", 965, 336), ("B5", 1045, 278)]
    # Closed edges
    closed_lines = [(685, 222, 650, 278), (650, 278, 745, 336), (745, 336, 856, 336), (1029, 222, 1045, 278), (1045, 278, 965, 336)]
    for x1, y1, x2, y2 in closed_lines:
        p.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#0f172a" stroke-width="2.8"/>')
    # Open switch edge B3 -- B4
    p.append('<line x1="856" y1="336" x2="965" y2="336" stroke="#059669" stroke-width="2.6" stroke-dasharray="6,4"/>')
    p.append('<rect x="886" y="324" width="48" height="22" rx="4" fill="#ecfdf5" stroke="#059669" stroke-width="1.8"/>')
    p.append('<text x="910" y="339" text-anchor="middle" class="t-xs f-mono" fill="#047857">NOP</text>')

    for nid, nx_c, ny_c in nodes_xy:
        p.append(f'<circle cx="{nx_c}" cy="{ny_c}" r="15" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/>')
        p.append(f'<text x="{nx_c}" y="{ny_c + 4}" text-anchor="middle" class="t-xs f-mono" font-weight="800">{nid}</text>')

    p.append('<text x="856" y="256" text-anchor="middle" class="t-xs f-mono" fill="#475569">|V_HS/MS| = 2 roots • |V_MS| = 7 total nodes • |E_MS| = 6 cables</text>')
    p.append('<text x="856" y="274" text-anchor="middle" class="t-xs f-mono" fill="#047857">ν = 6 − 7 + 2 = 1 Exact Netopening Required for Radiality!</text>')

    # Engineering safeguards box
    p.append('<rect x="598" y="396" width="516" height="140" rx="8" fill="#ffffff" stroke="#e2e8f0"/>')
    p.append('<text x="614" y="418" class="t-xs" fill="#1d4ed8">SPATIAL PLANARIZATION &amp; GRAPH INVARIANTS (EPSG:28992)</text>')
    rules = [
        "1. O(1) SpatialGridIndex2D snaps cable endpoints within 2.5 m & 15 m station buffers.",
        "2. MultiLineString.geoms & nx.MultiGraph preserve T-joints and parallel XLPE circuits.",
        "3. Super-source Kruskal forest enforces radial trees with deterministic tie-breaking.",
        "4. Protection grading and contingency restoration require separate engineering checks.",
    ]
    for ri, rl in enumerate(rules):
        p.append(f'<text x="614" y="{440 + ri * 21}" class="t-xs" fill="#334155">{esc(rl)}</text>')

    return svg_document(
        1160,
        612,
        "Figure 17 • Graph Topology & Radiality Mathematics",
        "Enexis 5-Tier Multi-Voltage Hierarchy & Multi-Root Cyclomatic Spanning Forest",
        "Illustrative graph and equipment ratings; geometry alone does not establish electrical connectivity or safe switching",
        "Model: repository topology example. Enexis open-data context does not validate the authored feeder connectivity or equipment ratings.",
        "\n    ".join(p),
    )


def build_fig18_zwolle_distflow_benchmark() -> str:
    """Figure 18: Exact Farivar-Low AC DistFlow Reconfiguration on Zwolle ZLH <-> ZLF Ring."""
    bench = run_enexis_ms_reconfiguration_benchmark()
    base_r = bench["baseline_static"]
    opt_r = bench["reconfigured_optimal"]

    spec_t = STANDARD_MS_CABLE_IMPEDANCE["10kV_MS_T_240Al"]
    spec_d = STANDARD_MS_CABLE_IMPEDANCE["10kV_MS_D_150Al"]
    nodes = {
        "ZLH": MSNode("ZLH", "HS_MS_station", 10.0, 0.0, 0.0, 209255.7, 505126.7, True),
        "ZLF": MSNode("ZLF", "HS_MS_station", 10.0, 0.0, 0.0, 200961.3, 504055.0, True),
        "N1_HESSENPOORT_O": MSNode("N1_HESSENPOORT_O", "MS_station", 10.0, 2.2, 0.7, 207600.0, 505200.0),
        "N2_HESSENPOORT_M": MSNode("N2_HESSENPOORT_M", "MS_LS_station", 10.0, 1.8, 0.6, 206000.0, 505450.0),
        "N3_HESSENPOORT_W": MSNode("N3_HESSENPOORT_W", "MS_LS_station", 10.0, 1.5, 0.5, 204400.0, 505150.0),
        "N4_VOORST_TIE": MSNode("N4_VOORST_TIE", "MS_station", 10.0, 1.9, 0.6, 202800.0, 504750.0),
        "N5_FRANKHUIS_O": MSNode("N5_FRANKHUIS_O", "MS_LS_station", 10.0, 1.1, 0.35, 201600.0, 504350.0),
    }
    ring_specs = [
        ("E_ZLH_1", "ZLH", "N1_HESSENPOORT_O", 1.4, spec_t),
        ("E_RING_1_2", "N1_HESSENPOORT_O", "N2_HESSENPOORT_M", 1.1, spec_t),
        ("E_RING_2_3", "N2_HESSENPOORT_M", "N3_HESSENPOORT_W", 1.2, spec_d),
        ("E_RING_3_4", "N3_HESSENPOORT_W", "N4_VOORST_TIE", 1.3, spec_d),
        ("E_TIE_4_5", "N4_VOORST_TIE", "N5_FRANKHUIS_O", 1.2, spec_t),
        ("E_ZLF_5", "ZLF", "N5_FRANKHUIS_O", 1.1, spec_t),
    ]
    cands = []
    for eid, _, _, _, _ in ring_specs:
        ed_list = [MSEdge(i, u, v, km, sp["r_ohm_per_km"] * km, sp["x_ohm_per_km"] * km, sp["s_nom_mva"]) for i, u, v, km, sp in ring_specs]
        ce, oe, _ = extract_multi_root_radial_forest(nodes, ed_list, forced_open_edge_ids={eid})
        cands.append(solve_radial_distflow(nodes, ce, oe))

    p: List[str] = []
    # Left panel: 6-Switch Candidate Sweep Bars (Max Cable Loading % & I2R Loss kW)
    p.append('<rect x="28" y="96" width="556" height="456" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="119" class="t-kicker">SYNTHETIC 7.30 KM 10 kV RING; ZLH/ZLF ARE LOCATION ANCHORS</text>')
    p.append('<text x="46" y="139" class="t-h2">Exhaustive AC DistFlow Sweep Across All 6 Candidate Netopeningen</text>')
    p.append('<text x="46" y="156" class="t-sm">Moving open switch E_TIE_4_5 → E_RING_2_3 cuts peak loading 112.8% → 67.5% (-45.3 pp)</text>')

    x0 = 172.0
    x100 = x0 + 220.0 * (100.0 / 145.0)
    p.append(f'<line x1="{x100:.1f}" y1="170" x2="{x100:.1f}" y2="526" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4,3"/>')
    p.append(f'<text x="{x100:.1f}" y="540" text-anchor="middle" class="t-xs f-mono" fill="#dc2626">100% Thermal Limit</text>')

    for idx, c in enumerate(cands):
        sw_id = c.open_switch_ids[0]
        ld = c.max_cable_loading_pct
        loss = c.total_i2r_loss_kw
        ry = 180 + idx * 56
        is_opt = sw_id == opt_r.open_switch_ids[0]
        is_base = sw_id == base_r.open_switch_ids[0]
        col = "#059669" if is_opt else ("#dc2626" if ld > 100.0 else "#2563eb")
        if is_opt or is_base:
            bg = "#ecfdf5" if is_opt else "#fef2f2"
            p.append(f'<rect x="42" y="{ry - 6}" width="528" height="46" rx="6" fill="{bg}" stroke="{col}" stroke-width="1"/>')
        tag = " [OPTIMAL]" if is_opt else (" [STATIC]" if is_base else "")
        p.append(f'<text x="50" y="{ry + 13}" class="t-xs f-mono" font-weight="800" fill="{col}">{sw_id}{tag}</text>')
        bw = min(round(220.0 * (ld / 145.0), 1), 235.0)
        p.append(f'<rect x="{x0}" y="{ry + 2}" width="235" height="14" rx="3" fill="#f1f5f9"/>')
        p.append(f'<rect x="{x0}" y="{ry + 2}" width="{bw}" height="14" rx="3" fill="{col}"/>')
        p.append(f'<text x="558" y="{ry + 13}" text-anchor="end" class="t-xs f-mono" fill="#0f172a">{ld:.1f}% • {loss:.1f} kW</text>')
        p.append(f'<text x="50" y="{ry + 29}" class="t-xs f-mono" fill="#64748b">V_min = {c.min_voltage_pu:.4f} p.u.</text>')

    # Right panel: Nodal Voltage Profile & Guardrail Checklist
    p.append('<rect x="600" y="96" width="532" height="456" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="618" y="119" class="t-kicker">SYNTHETIC BRANCH-FLOW NODAL VOLTAGE PROFILE</text>')
    p.append(f'<text x="618" y="139" class="t-h2">Minimum Bus Voltage Lifted: {base_r.min_voltage_pu:.4f} → {opt_r.min_voltage_pu:.4f} p.u.</text>')

    bus_order = ["ZLH", "N1_HESSENPOORT_O", "N2_HESSENPOORT_M", "N3_HESSENPOORT_W", "N4_VOORST_TIE", "N5_FRANKHUIS_O", "ZLF"]
    short_b = ["ZLH", "N1_HES_O", "N2_HES_M", "N3_HES_W", "N4_VOOR", "N5_FRNK", "ZLF"]
    gx, gy, gw, gh = 656.0, 168.0, 448.0, 204.0
    p.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#f8fafc" stroke="#cbd5e1"/>')

    def xb(idx_b: int) -> float:
        return round(gx + gw * (idx_b / 6.0), 1)

    def ypu(vpu: float) -> float:
        return round(gy + gh * (1.005 - vpu) / 0.055, 1)

    for vtick in (1.00, 0.99, 0.98, 0.97, 0.96):
        yt = ypu(vtick)
        p.append(f'<line x1="{gx}" y1="{yt}" x2="{gx + gw}" y2="{yt}" stroke="#e2e8f0"/>')
        p.append(f'<text x="{gx - 8}" y="{yt + 3}" text-anchor="end" class="t-xs f-mono">{vtick:.2f}</text>')

    b_pts = " ".join(f"{xb(i)},{ypu(base_r.node_voltage_pu[b])}" for i, b in enumerate(bus_order))
    o_pts = " ".join(f"{xb(i)},{ypu(opt_r.node_voltage_pu[b])}" for i, b in enumerate(bus_order))
    p.append(f'<polyline points="{b_pts}" fill="none" stroke="#dc2626" stroke-width="2.6" stroke-dasharray="5,3"/>')
    p.append(f'<polyline points="{o_pts}" fill="none" stroke="#059669" stroke-width="2.8"/>')
    for i, sb in enumerate(short_b):
        p.append(f'<circle cx="{xb(i)}" cy="{ypu(base_r.node_voltage_pu[bus_order[i]])}" r="3.6" fill="#dc2626"/>')
        p.append(f'<circle cx="{xb(i)}" cy="{ypu(opt_r.node_voltage_pu[bus_order[i]])}" r="4.0" fill="#059669"/>')
        p.append(f'<text x="{xb(i)}" y="{gy + gh + 16}" text-anchor="middle" class="t-xs f-mono">{sb}</text>')

    p.append('<rect x="618" y="400" width="496" height="136" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append('<text x="634" y="421" class="t-xs" fill="#1d4ed8">BENCHMARK GAINS &amp; MANDATORY SWITCHING GUARDRAILS</text>')
    g_lines = [
        f"• Peak Cable Loading: {base_r.max_cable_loading_pct:.1f}% → {opt_r.max_cable_loading_pct:.1f}% | I²R Losses: {base_r.total_i2r_loss_kw:.1f} → {opt_r.total_i2r_loss_kw:.1f} kW (-53.4%).",
        "• Actual upstream capacity and pocket assignments require operator verification.",
        "  Authored node loads and cable lengths are not a surveyed Zwolle circuit.",
        "• Protection, phase angles and switching permissions are not established by this model.",
    ]
    for gi, gl in enumerate(g_lines):
        p.append(f'<text x="634" y="{442 + gi * 21}" class="t-xs" fill="#1e293b">{esc(gl)}</text>')

    return svg_document(
        1160,
        612,
        "Figure 18 • Synthetic AC DistFlow Reconfiguration Benchmark",
        "Illustrative ZLH/ZLF-Named Ring: Six-Switch Sweep and Voltage",
        "Authored loads and 7.30 km path; real anchors are 8.36 km apart. This is not a real connecting route or a switching plan",
        "Model: repository branch-flow solver. TNO-2026-18185 is an October business-asset inventory, not evidence for this simulated result.",
        "\n    ".join(p),
    )


def build_fig19_10kv_20kv_and_sic_sop() -> str:
    """Figure 19: Quadratic 10 kV -> 20 kV Scaling (Z_base 10->40 Ohm) & Back-to-Back SiC SOP."""
    p: List[str] = []
    # Left panel: 10 kV vs 20 kV Quadratic Physics
    p.append('<rect x="28" y="96" width="536" height="440" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="119" class="t-kicker">PER-TREE NOMINAL VOLTAGE SCALING (Z_base = V_nom² / S_base)</text>')
    p.append('<text x="46" y="139" class="t-h2">Equal-Power Idealization: 20 kV Gives One-Quarter I²R Loss</text>')

    cards = [
        ("Legacy 10 kV MS-T Feeder (240Al, I_max = 410 A)", "#dc2626", "Z_base = (10 kV)² / 10 MVA = 10.0 Ω", "Thermal Rating: 7.10 MVA • Current at 7 MVA = 404 A • Relative I²R = 100%", 280),
        ("Modern 20 kV MS-T Feeder (Same 240Al Cross-Section)", "#059669", "Z_base = (20 kV)² / 10 MVA = 40.0 Ω (4× Higher!)", "Thermal Rating: 14.20 MVA (2×) • Current at 7 MVA = 202 A • Relative I²R = 25% (-75%!)", 70),
    ]
    for ci, (ct, col, eq, sub, loss_w) in enumerate(cards):
        cy = 164 + ci * 150
        p.append(f'<rect x="46" y="{cy}" width="500" height="132" rx="8" fill="#f8fafc" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'<text x="62" y="{cy + 23}" class="t-lbl" fill="{col}">{esc(ct)}</text>')
        p.append(f'<text x="62" y="{cy + 45}" class="t-xs f-mono" font-weight="800" fill="#0f172a">{esc(eq)}</text>')
        p.append(f'<text x="62" y="{cy + 66}" class="t-xs" fill="#334155">{esc(sub)}</text>')
        p.append(f'<text x="62" y="{cy + 94}" class="t-xs f-mono">I²R Loss:</text>')
        p.append(f'<rect x="130" y="{cy + 83}" width="300" height="14" rx="4" fill="#e2e8f0"/>')
        p.append(f'<rect x="130" y="{cy + 83}" width="{loss_w}" height="14" rx="4" fill="{col}"/>')

    p.append('<text x="46" y="492" class="t-xs" fill="#475569">Note: Vierverlaten VVL10 (10 kV) vs VVL20 (20 kV) demonstrates why mixed-kV</text>')
    p.append('<text x="46" y="508" class="t-xs" fill="#475569">substations require per-tree Z_base normalization in radial AC DistFlow solvers.</text>')

    # Right panel: Back-to-Back SiC Soft Open Point (SOP) Inter-Pocket Tie
    p.append('<rect x="580" y="96" width="552" height="440" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="598" y="119" class="t-kicker">RND-02 • POWER-ELECTRONIC INTER-POCKET TIE</text>')
    p.append('<text x="598" y="139" class="t-h2">Back-to-Back SiC Soft Open Point (SOP) Across TSO Pockets</text>')
    p.append('<text x="598" y="157" class="t-sm">Replaces mechanical NOP when phase angle Δδ ≠ 0° or short-circuit I_k&apos;&apos; blocks hard closing</text>')

    p.append('<rect x="598" y="176" width="516" height="196" rx="8" fill="#0f172a"/>')
    # Pocket A -> VSC 1 -> DC Link -> VSC 2 -> Pocket B
    p.append('<rect x="614" y="226" width="106" height="86" rx="6" fill="#1e293b" stroke="#60a5fa"/><text x="667" y="262" text-anchor="middle" class="t-xs f-mono" fill="#93c5fd">Pocket A</text><text x="667" y="280" text-anchor="middle" class="t-xs f-mono" fill="#fff">10 kV ∠δ₁</text>')
    p.append('<rect x="744" y="216" width="96" height="106" rx="6" fill="#1d4ed8"/><text x="792" y="260" text-anchor="middle" class="t-xs f-mono" fill="#fff">SiC VSC 1</text><text x="792" y="278" text-anchor="middle" class="t-xs f-mono" fill="#bfdbfe">P_set, +Q₁</text>')
    p.append('<rect x="854" y="242" width="44" height="54" rx="4" fill="#059669"/><text x="876" y="266" text-anchor="middle" class="t-xs f-mono" fill="#fff">DC</text><text x="876" y="282" text-anchor="middle" class="t-xs f-mono" fill="#d1fae5">Firewall</text>')
    p.append('<rect x="912" y="216" width="96" height="106" rx="6" fill="#1d4ed8"/><text x="960" y="260" text-anchor="middle" class="t-xs f-mono" fill="#fff">SiC VSC 2</text><text x="960" y="278" text-anchor="middle" class="t-xs f-mono" fill="#bfdbfe">-P_set, +Q₂</text>')
    p.append('<rect x="1026" y="226" width="74" height="86" rx="6" fill="#1e293b" stroke="#fbbf24"/><text x="1063" y="262" text-anchor="middle" class="t-xs f-mono" fill="#fde68a">Pocket B</text><text x="1063" y="280" text-anchor="middle" class="t-xs f-mono" fill="#fff">10/20kV ∠δ₂</text>')
    p.append('<text x="856" y="200" text-anchor="middle" class="t-xs f-mono" fill="#34d399">5–10 MVA Skid • Zero Loop Current • Zero Fault-Current Contribution Across DC Link</text>')
    p.append('<text x="856" y="352" text-anchor="middle" class="t-xs f-mono" fill="#cbd5e1">Independent Reactive Support Q₁, Q₂: Schematic Converter Concept</text>')

    p.append('<rect x="598" y="388" width="516" height="132" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>')
    sop_pts = [
        "• A controlled converter link requires validated voltage, isolation and protection design.",
        "• Interfaces between voltage levels require suitable equipment; this diagram is conceptual.",
        "• No universal hosting-capacity increase, delivery time or excavation saving is established.",
    ]
    for si, sp in enumerate(sop_pts):
        p.append(f'<text x="614" y="{418 + si * 30}" class="t-xs" fill="#1e293b">{esc(sp)}</text>')

    return svg_document(
        1160,
        596,
        "Figure 19 • Medium-Voltage Upgrade & SiC Power Electronics",
        "Quadratic 10 kV → 20 kV Impedance Physics & Back-to-Back SiC Soft Open Points (SOP)",
        "Idealized equal-power/resistance comparison and research concept; equipment upgrades and site validation remain necessary",
        "Model: repository assumed cable ratings and elementary I²R scaling; SOP performance is not a verified site result.",
        "\n    ".join(p),
    )


def build_fig20_lv_rdt_balancer_and_dc_microgrid() -> str:
    """Figure 20: Low-Voltage RDT + 4-Leg Active Phase Balancer & NPR 9090 DC Microgrid."""
    p: List[str] = []
    # Left panel: Rescuing the 430 Deferred Buurtaanpak Neighborhoods
    p.append('<rect x="28" y="96" width="542" height="448" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="119" class="t-kicker">RESEARCH CONCEPT: LV VOLTAGE CONTROL</text>')
    p.append('<text x="46" y="139" class="t-h2">On-Load RDT (±10%) + 4-Leg SiC Active Phase Balancer</text>')
    p.append('<text x="46" y="157" class="t-sm">Illustrative equipment choices; hosting gain and installation time are unverified</text>')

    # Schematic diagram
    p.append('<rect x="46" y="176" width="506" height="184" rx="8" fill="#eff6ff" stroke="#93c5fd"/>')
    p.append('<rect x="64" y="212" width="136" height="110" rx="7" fill="#1d4ed8"/><text x="132" y="252" text-anchor="middle" class="t-xs f-mono" fill="#fff">Drop-In On-Load</text><text x="132" y="270" text-anchor="middle" class="t-lbl" fill="#fff">RDT Trafo</text><text x="132" y="290" text-anchor="middle" class="t-xs f-mono" fill="#bfdbfe">±8–10% Vacuum Tap</text>')
    p.append('<line x1="200" y1="242" x2="360" y2="242" stroke="#dc2626" stroke-width="2.2"/><text x="275" y="236" class="t-xs f-mono" fill="#dc2626">L1</text>')
    p.append('<line x1="200" y1="262" x2="360" y2="262" stroke="#d97706" stroke-width="2.2"/><text x="275" y="257" class="t-xs f-mono" fill="#b45309">L2</text>')
    p.append('<line x1="200" y1="282" x2="360" y2="282" stroke="#2563eb" stroke-width="2.2"/><text x="275" y="277" class="t-xs f-mono" fill="#1d4ed8">L3</text>')
    p.append('<line x1="200" y1="302" x2="360" y2="302" stroke="#475569" stroke-width="2.2" stroke-dasharray="4,2"/><text x="275" y="315" class="t-xs f-mono" fill="#334155">N (I_N → ~0 A!)</text>')
    p.append('<rect x="360" y="208" width="174" height="118" rx="7" fill="#059669"/><text x="447" y="246" text-anchor="middle" class="t-xs f-mono" fill="#d1fae5">Shunt 4-Leg SiC</text><text x="447" y="266" text-anchor="middle" class="t-lbl" fill="#fff">Phase Balancer</text><text x="447" y="286" text-anchor="middle" class="t-xs f-mono" fill="#fff">30–50 kVA Pole/Cabinet</text><text x="447" y="304" text-anchor="middle" class="t-xs f-mono" fill="#d1fae5">Zero-Seq Cancellation</text>')

    p.append('<text x="46" y="388" class="t-xs" fill="#1e293b">• The IP2026 neighborhood planning difference does not measure installations delayed in 2025.</text>')
    p.append('<text x="46" y="410" class="t-xs" fill="#1e293b">• Regulated transformers may improve voltage; they do not guarantee every feeder stays in limits.</text>')
    p.append('<text x="46" y="432" class="t-xs" fill="#1e293b">• Phase balancing depends on rating and control; complete neutral-current elimination is not assured.</text>')

    # Right panel: NPR 9090 ±350 V / 700 V DC Industrial & Port Microgrids
    p.append('<rect x="590" y="96" width="542" height="448" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="608" y="119" class="t-kicker">RND-07 • DUTCH NPR 9090 BIPOLAR DC MICROGRID ARCHITECTURE</text>')
    p.append('<text x="608" y="139" class="t-h2">±350 V / 700 V DC Bus Behind a Single Active Front-End (AFE)</text>')
    p.append('<text x="608" y="157" class="t-sm">Eliminates 3–4 redundant AC/DC stages across rooftop PV, BESS &amp; MCS e-truck chargers</text>')

    p.append('<rect x="608" y="176" width="506" height="184" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append('<rect x="624" y="220" width="118" height="92" rx="6" fill="#0f172a"/><text x="683" y="256" text-anchor="middle" class="t-xs f-mono" fill="#60a5fa">Enexis 10/20 kV</text><text x="683" y="274" text-anchor="middle" class="t-xs f-mono" fill="#fff">Grid-Forming</text><text x="683" y="292" text-anchor="middle" class="t-xs f-mono" fill="#34d399">AFE (I_k&apos;&apos; ≤ 1.2 pu)</text>')
    p.append('<line x1="742" y1="266" x2="1096" y2="266" stroke="#7c3aed" stroke-width="5"/>')
    p.append('<text x="918" y="255" text-anchor="middle" class="t-xs f-mono" fill="#6d28d9" font-weight="800">COMMON ±350 V / 700 V DC BUSBAR (NPR 9090)</text>')

    dc_nodes = [("Rooftop PV", "DC/DC MPPT", 772), ("Local BESS", "DC/DC Bi-Dir", 884), ("350–1000 kW", "DC e-Trucks", 996)]
    for dt1, dt2, dx in dc_nodes:
        p.append(f'<line x1="{dx + 45}" y1="266" x2="{dx + 45}" y2="288" stroke="#7c3aed" stroke-width="2.2"/>')
        p.append(f'<rect x="{dx}" y="288" width="90" height="56" rx="6" fill="#f5f3ff" stroke="#7c3aed"/><text x="{dx + 45}" y="312" text-anchor="middle" class="t-xs" fill="#4c1d95" font-weight="700">{dt1}</text><text x="{dx + 45}" y="328" text-anchor="middle" class="t-xs f-mono" fill="#6d28d9">{dt2}</text>')

    p.append('<text x="608" y="388" class="t-xs" fill="#1e293b">• Conversion losses depend on the equipment and operating point; no fixed saving is established.</text>')
    p.append('<text x="608" y="410" class="t-xs" fill="#1e293b">• Converter fault response and protection require design; a physical bay shortage can remain.</text>')
    p.append('<text x="608" y="432" class="t-xs" fill="#1e293b">• This architecture is an authored research illustration, not a validated Dutch deployment.</text>')

    return svg_document(
        1160,
        604,
        "Figure 20 • Low-Voltage & DC Microgrid Hardware",
        "Drop-In RDT + 4-Leg Active Phase Balancers & NPR 9090 ±350/700 V DC Microgrids",
        "Conceptual hardware and assumed ratings; no universal capacity multiplier, fault limit or cost saving is established",
        "Research illustration; NPR 9090 and equipment literature provide background, not validation of the displayed design.",
        "\n    ".join(p),
    )


def build_fig21_flexible_contracts_and_spitsstrook() -> str:
    """Figure 21: Non-Firm Contracts (TDTR, Blokstroom, GOTORK) & AMvB Spitsstrook N-1 Bridge."""
    p: List[str] = []
    cards = [
        ("1. ACM TDTR (85% Time-Bound Right)", "TenneT Time-Duration Right", "#1d4ed8", "#eff6ff", [
            "• Guarantees transport capacity ≥85% of annual hours (≥7,446 h/yr).",
            "• TenneT may restrict up to 15% of hours (1,314 in a non-leap year).",
            "• Applicable tariff components and operating conditions follow the contract.",
            "• Suitability requires actual operating profiles; equivalent hours are insufficient.",
        ]),
        ("2. Enexis 'Blokstroom' Night Contract", "00:00–06:00 Window • -75% Tariff", "#059669", "#ecfdf5", [
            "• Standardized night-valley product launched by Enexis for queued GV sites.",
            "• Agreed capacity applies during 00:00–06:00, subject to local availability.",
            "• Up to 75% discount on kW_contracted/month capacity tariff component!",
            "• Can suit depot charging or storage; no immediate access guarantee applies.",
        ]),
        ("3. ACM GOTORK & Societal Priority", "Conditional Rights / Priority", "#d97706", "#fffbeb", [
            "• GOTORK may reduce unused rights after notice and prospective-use checks.",
            "• Fewer contracted rights need not release equal physical capacity.",
            "• The repaired 2025 priority framework has conditional eligibility for",
            "  safety and basic needs; it does not guarantee immediate grid access.",
        ]),
        ("4. AMvB 'Spitsstrook op het Net'", "Conditional Feed-In Reserve", "#dc2626", "#fef2f2", [
            "• Dutch statutory decree permitting temporary conditional use of the N-1",
            "  redundant reserve transformer at selected TenneT/DSO interface stations.",
            "• Available feed-in capacity depends on the station and operating conditions.",
            "• Contingency controls and operator approval are required for each application.",
        ]),
    ]
    for idx, (ctitle, badge, col, bg, bullets) in enumerate(cards):
        cx = 28 + (idx % 2) * 560
        cy = 96 + (idx // 2) * 224
        p.append(f'<rect x="{cx}" y="{cy}" width="544" height="206" rx="10" fill="{bg}" stroke="{col}" stroke-width="1.6"/>')
        p.append(f'<rect x="{cx}" y="{cy}" width="544" height="32" rx="9" fill="{col}"/>')
        p.append(f'<text x="{cx + 16}" y="{cy + 21}" class="t-lbl" fill="#ffffff">{esc(ctitle)}</text>')
        p.append(f'<text x="{cx + 528}" y="{cy + 21}" text-anchor="end" class="t-xs f-mono" fill="#ffffff">{esc(badge)}</text>')
        for bi, bl in enumerate(bullets):
            p.append(f'<text x="{cx + 18}" y="{cy + 62 + bi * 32}" class="t-sm" fill="#1e293b">{esc(bl)}</text>')

    return svg_document(
        1160,
        594,
        "Figure 21 • Regulatory & Contractual Scarcity Remedies",
        "Unlocking Trapped Grid Headroom: TDTR, Enexis Blokstroom, GOTORK & AMvB Spitsstrook",
        "Four deployed regulatory/contractual mechanisms bridging the 2026–2032 physical commissioning gap",
        "Sources: ACM Codebesluiten TDTR, GOTORK & Prioriteringskader, Enexis Blokstroom Product Sheet & KGG AMvB Spitsstrook.",
        "\n    ".join(p),
    )


def build_fig22_gto_hub_and_gopacs_idcons() -> str:
    """Figure 22: Dual Architecture — GTO Industrial Smart Energy Hub & GOPACS IDCONS Spread."""
    p: List[str] = []
    # Left Half: GTO Industrial Energy Hub (Pannenweg II Case Study)
    p.append('<rect x="28" y="96" width="542" height="456" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="119" class="t-kicker">ILLUSTRATIVE GTO GROUP; NUMBERS ARE SCENARIO INPUTS</text>')
    p.append('<text x="46" y="139" class="t-h2">Hypothetical 1,600 kW Peaks and 493 kW Group Envelope</text>')
    p.append('<text x="46" y="157" class="t-sm">Authored diversity example; not a reported Pannenweg performance result</text>')

    p.append('<rect x="46" y="176" width="506" height="236" rx="8" fill="#f8fafc" stroke="#93c5fd" stroke-width="1.5" stroke-dasharray="6,3"/>')
    p.append('<text x="299" y="196" text-anchor="middle" class="t-xs f-mono" fill="#1d4ed8">HYPOTHETICAL GROUP ENVELOPE (ASSUMED COLLECTIVE LIMIT = 493 kW)</text>')
    firms = [("SMEs 1–5", "Cold & Food", 64), ("SMEs 6–10", "CNC / Metal", 188), ("SMEs 11–14", "EV + Rooftop PV", 312), ("Shared BESS", "Local Peak Shave", 436)]
    for f1, f2, fx in firms:
        col = "#059669" if "BESS" in f1 else "#1d4ed8"
        p.append(f'<rect x="{fx}" y="216" width="102" height="68" rx="6" fill="#ffffff" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'<text x="{fx + 51}" y="242" text-anchor="middle" class="t-xs" font-weight="800" fill="{col}">{esc(f1)}</text>')
        p.append(f'<text x="{fx + 51}" y="260" text-anchor="middle" class="t-xs" fill="#475569">{esc(f2)}</text>')

    p.append('<rect x="116" y="314" width="366" height="44" rx="6" fill="#0f172a"/>')
    p.append('<text x="299" y="340" text-anchor="middle" class="t-xs f-mono" fill="#38bdf8">Real-Time Cooperative Hub EMS + MLOEA Sub-Allocation</text>')
    p.append('<text x="299" y="394" text-anchor="middle" class="t-xs f-mono" fill="#047857">Illustration: 69% lower envelope under the assumed profiles; no measured pilot attribution</text>')

    p.append('<text x="46" y="440" class="t-xs" fill="#334155">• Assumed individual-peak sum: Σ P_max,i = 1,600 kW.</text>')
    p.append('<text x="46" y="462" class="t-xs" fill="#334155">• Assumed group limit: max_t Σ P_i(t) ≤ 493 kW; feasibility needs measured profiles.</text>')
    p.append('<text x="46" y="484" class="t-xs" fill="#334155">• Real example: 14 EHP-P firms signed Enexis’s first GTO in November 2025.</text>')

    # Right Half: GOPACS Intraday Congestion Spread (IDCONS)
    p.append('<rect x="590" y="96" width="542" height="456" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="608" y="119" class="t-kicker">SOL-04 • GOPACS INTRADAY CONGESTION SPREADS (IDCONS)</text>')
    p.append('<text x="608" y="139" class="t-h2">Illustrative Paired Redispatch Volumes</text>')
    p.append('<text x="608" y="157" class="t-sm">Illustrative quantities and prices; actual products follow GOPACS terms</text>')

    # Pocket 1 (Congested) + GOPACS Engine + Pocket 2 (Uncongested)
    p.append('<rect x="608" y="182" width="232" height="148" rx="8" fill="#fef2f2" stroke="#dc2626" stroke-width="1.5"/>')
    p.append('<text x="724" y="206" text-anchor="middle" class="t-lbl" fill="#dc2626">Congested Pocket (e.g. MRD)</text>')
    p.append('<text x="724" y="232" text-anchor="middle" class="t-xs f-mono" fill="#991b1b">1. CSP Sell/Down-Load Bid</text>')
    p.append('<text x="724" y="254" text-anchor="middle" class="f-mono" font-size="15" font-weight="800" fill="#dc2626">−10.0 MW Afname</text>')
    p.append('<text x="724" y="278" text-anchor="middle" class="t-xs" fill="#475569">e-Boiler / BESS ramps down</text>')
    p.append('<text x="724" y="296" text-anchor="middle" class="t-xs f-mono" fill="#334155">Ask: €115/MWh</text>')

    p.append('<rect x="882" y="182" width="232" height="148" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.5"/>')
    p.append('<text x="998" y="206" text-anchor="middle" class="t-lbl" fill="#059669">Open Zone (Outside Pocket)</text>')
    p.append('<text x="998" y="232" text-anchor="middle" class="t-xs f-mono" fill="#065f46">2. Counter-Order Matched</text>')
    p.append('<text x="998" y="254" text-anchor="middle" class="f-mono" font-size="15" font-weight="800" fill="#059669">+10.0 MW Afname</text>')
    p.append('<text x="998" y="278" text-anchor="middle" class="t-xs" fill="#475569">Flexible consumption ramps up</text>')
    p.append('<text x="998" y="296" text-anchor="middle" class="t-xs f-mono" fill="#334155">Bid: €85/MWh</text>')

    p.append('<rect x="608" y="352" width="506" height="84" rx="8" fill="#0f172a"/>')
    p.append('<text x="861" y="378" text-anchor="middle" class="t-lbl" fill="#fbbf24">Illustration: €30/MWh Spread; €300 for 10 MWh</text>')
    p.append('<text x="861" y="400" text-anchor="middle" class="t-xs f-mono" fill="#cbd5e1">Assumed local load reduction 10 MW; matched consumption change sums to zero</text>')
    p.append('<text x="861" y="419" text-anchor="middle" class="t-xs f-mono" fill="#38bdf8">Joint TSO/DSO Screening Prevents DSO Bid from Worsening Upstream TenneT Line</text>')

    p.append('<text x="608" y="468" class="t-xs" fill="#334155">• Participation duties are conditional on code provisions and operator designation.</text>')
    p.append('<text x="608" y="490" class="t-xs" fill="#334155">• Limits depend on the bottleneck, resource availability and chronological energy needs.</text>')

    return svg_document(
        1160,
        612,
        "Figure 22 • Energy Hubs & Intraday Congestion Markets",
        "GTO Cooperative Smart Energy Hubs & GOPACS Balance-Neutral IDCONS Redispatch",
        "Authored group-envelope and redispatch examples; actual GTO announcements do not validate the displayed compression ratio",
        "Sources: Enexis Groepstransportovereenkomst (GTO) Pilots, GOPACS.eu (ETPA / EPEX SPOT IDCONS) & ACM Netcode Elektriciteit.",
        "\n    ".join(p),
    )


def build_fig23_33_solutions_triage_roadmap() -> str:
    """Figure 23: Synthesis Matrix of All 33 Interventions Across Maturity Tiers & Regimes."""
    p: List[str] = []
    tiers = [
        ("TIER 1 • DEPLOYED AT SCALE (12)", "Immediate 2026 Operational Stack", "#059669", "#ecfdf5", [s for s in SOLUTIONS_CATALOG if s["tier"] == "Deployed at Scale"]),
        ("TIER 2 • ACTIVE FIELD PILOTS (12)", "2025–2028 Scaling & Tariff Reform", "#1d4ed8", "#eff6ff", [s for s in SOLUTIONS_CATALOG if s["tier"] == "In Trial / Pilot"]),
        ("TIER 3 • QUANTITATIVE R&D LEADS (9)", "Physics, Hardware & Multi-Carrier", "#7c3aed", "#f5f3ff", [s for s in SOLUTIONS_CATALOG if s["tier"] == "High-Potential R&D Lead"]),
    ]
    for col_idx, (t_head, t_sub, col, bg, items) in enumerate(tiers):
        cx = 28 + col_idx * 372
        cw = 358
        p.append(f'<rect x="{cx}" y="96" width="{cw}" height="528" rx="10" fill="{bg}" stroke="{col}" stroke-width="1.6"/>')
        p.append(f'<rect x="{cx}" y="96" width="{cw}" height="42" rx="9" fill="{col}"/>')
        p.append(f'<text x="{cx + 14}" y="115" class="t-xs" fill="#ffffff" font-weight="800">{esc(t_head)}</text>')
        p.append(f'<text x="{cx + 14}" y="130" class="t-xs f-mono" fill="#e2e8f0">{esc(t_sub)}</text>')
        step = 39 if len(items) == 12 else 51
        for i, it in enumerate(items):
            iy = 148 + i * step
            h_box = step - 5
            sid = it["id"]
            stitle = clip_text(it["title"], 47)
            v_lvl = clip_text(it["domain"], 47)
            p.append(f'<rect x="{cx + 10}" y="{iy}" width="{cw - 20}" height="{h_box}" rx="5" fill="#ffffff" stroke="#e2e8f0"/>')
            p.append(f'<text x="{cx + 18}" y="{iy + 15}" class="t-xs f-mono" font-weight="800" fill="{col}">{esc(sid)}</text>')
            p.append(f'<text x="{cx + 72}" y="{iy + 15}" class="t-xs" font-weight="700" fill="#0f172a">{esc(stitle)}</text>')
            p.append(f'<text x="{cx + 72}" y="{iy + 28}" class="t-xs f-mono" fill="#64748b">{esc(v_lvl)}</text>')

    return svg_document(
        1160,
        684,
        "Figure 23 • Complete 33-Intervention Portfolio Matrix",
        "Stratified Solutions Catalog: 12 Deployed at Scale, 12 Field Pilots & 9 R&D Leads",
        "Zero-conflation taxonomy from src/html_schema_and_solutions_assets.py mapping SOL-01..12, TRL-01..12 & RND-01..09",
        "Sources: Enexis IP 2026-2035, ACM, GOPACS, RVO (Flex-e/EHUB/SPRILA), Gasunie Hynetwork & Technical Report Section 3.",
        "\n    ".join(p),
    )


def build_fig24_4layer_lineage_and_12gates() -> str:
    """Figure 24: 4-Layer Open-Data Architecture, 10/20-Regel Privacy & 12 Quality Gates."""
    p: List[str] = []
    # Left column: 4 Primary Data Layers
    p.append('<rect x="28" y="96" width="340" height="456" rx="10" fill="#eff6ff" stroke="#93c5fd"/>')
    p.append('<text x="44" y="119" class="t-kicker">1. PUBLIC SOURCES AND AUTHORED INPUTS</text>')
    layers = [
        ("Layer 1: Enexis IP 2026–2035", "Bijlage 10.2–10.6 (119 HS/MS rows)"),
        ("Layer 2: Kadaster PDOK & OSM", "12 Provinces + 119 HV/MS Switchyards"),
        ("Layer 3: Authored Cluster Estimates", "20 Clusters; Source Derivations Unverified"),
        ("Layer 4: Market Context & Scenarios", "Actors, Reported Energy and Assumed Shares"),
    ]
    for i, (lt, ls) in enumerate(layers):
        ly = 136 + i * 76
        p.append(f'<rect x="44" y="{ly}" width="308" height="62" rx="7" fill="#ffffff" stroke="#2563eb"/>')
        p.append(f'<text x="58" y="{ly + 24}" class="t-lbl" fill="#1e40af">{esc(lt)}</text>')
        p.append(f'<text x="58" y="{ly + 44}" class="t-xs f-mono" fill="#475569">{esc(ls)}</text>')
    p.append('<rect x="44" y="446" width="308" height="90" rx="7" fill="#0f172a"/>')
    p.append('<text x="198" y="470" text-anchor="middle" class="t-xs f-mono" fill="#fbbf24">PUBLIC AND AUTHORED INPUTS</text>')
    p.append('<text x="198" y="490" text-anchor="middle" class="t-xs" fill="#e2e8f0">Zero confidential EAN telemetry;</text>')
    p.append('<text x="198" y="508" text-anchor="middle" class="t-xs" fill="#94a3b8">Privacy compliance needs separate review.</text>')

    # Middle column: Deterministic Python Compilers & Outputs
    p.append('<rect x="394" y="96" width="352" height="456" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    p.append('<text x="410" y="119" class="t-kicker">2. DETERMINISTIC COMPILERS (PYTHON -B)</text>')
    comp_boxes = [
        ("JSON Schemas (Draft 2020-12)", "65 Core Columns • 8 Schema Contracts", "#0f766e"),
        ("Physics & ODE Solvers", "Kruskal • AC DistFlow • IEC 60076-7 • CO₂", "#7c3aed"),
        ("5 Offline Interactive HTML Apps", "start • 3d • index • market • widget", "#1d4ed8"),
        ("Vector Figures + 7 MD + 7 PDF", "1:1 Reading & Research Publication Layer", "#dc2626"),
        ("ASSET_PROVENANCE.json", "Cryptographic SHA-256 & Byte Digests", "#059669"),
    ]
    for i, (ct, cs, col) in enumerate(comp_boxes):
        cy = 136 + i * 80
        p.append(f'<rect x="410" y="{cy}" width="320" height="66" rx="7" fill="#ffffff" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'<text x="424" y="{cy + 25}" class="t-lbl" fill="{col}">{esc(ct)}</text>')
        p.append(f'<text x="424" y="{cy + 45}" class="t-xs f-mono" fill="#334155">{esc(cs)}</text>')

    # Right column: 12 Automated Quality Gates (QG-01 .. QG-12)
    p.append('<rect x="772" y="96" width="360" height="456" rx="10" fill="#ecfdf5" stroke="#6ee7b7"/>')
    p.append('<text x="788" y="119" class="t-kicker" fill="#047857">3. 12 AUTOMATED STRUCTURAL CHECKS</text>')
    gates = [
        "QG-01 Structure & Zero __pycache__",
        "QG-02 JSON Schema Draft 2020-12",
        "QG-03 Zero Local Path Leaks & Links",
        "QG-04 UTF-8 LF Line-Ending Hygiene",
        "QG-05 SHA-256 Provenance Digests",
        "QG-06 Spatial Point-in-Polygon & OSM",
        "QG-07 Referential & GDS Attribution",
        "QG-08 Exact IP 2026–2035 MW/MWh Math",
        "QG-09 AC DistFlow & Thermal Physics",
        "QG-10 Offline CSP & UI Assertions",
        "QG-11 Headless node:vm DOM Runtime",
        "QG-12 Node & Python Server Security",
    ]
    for gi, gtxt in enumerate(gates):
        gy = 134 + gi * 34
        p.append(f'<rect x="788" y="{gy}" width="328" height="28" rx="5" fill="#ffffff" stroke="#a7f3d0"/>')
        p.append(f'<text x="800" y="{gy + 18}" class="t-xs f-mono" fill="#065f46">✓ {esc(gtxt)}</text>')

    p.append('<line x1="368" y1="320" x2="392" y2="320" stroke="#1d4ed8" stroke-width="2.5" marker-end="url(#arr-blue)"/>')
    p.append('<line x1="746" y1="320" x2="770" y2="320" stroke="#059669" stroke-width="2.5" marker-end="url(#arr-emerald)"/>')

    return svg_document(
        1160,
        612,
        "Figure 24 • Reproducible Data Lineage & Verification Architecture",
        "Public Sources, Authored Scenarios and Reproducible Build Checks",
        "Structural checks and hashes do not establish source truth, survey accuracy, legal compliance or deployment readiness",
        "Sources: QUALITY-GATES.md, ASSET_PROVENANCE.json, schemas/*.schema.json & scripts/quality_gate.mjs.",
        "\n    ".join(p),
    )


def build_fig25_schema_audit_glossary_taxonomy() -> str:
    """Figure 25: Eight JSON schemas, 65 core fields and 76 reviewed claim groups."""
    full_ledger = AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES
    total_claims = len(full_ledger) + len(CONGESTION_EVIDENCE_LEDGER)
    cat_counts: Dict[str, int] = {}
    for g in GLOSSARY_TERMS:
        cat_counts[g["cat"]] = cat_counts.get(g["cat"], 0) + 1

    p: List[str] = []
    # Panel A: 65-column core data dictionary plus four companion schemas.
    p.append('<rect x="28" y="96" width="356" height="436" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="44" y="119" class="t-kicker">65-COLUMN DICTIONARY • 7 JSON SCHEMAS</text>')
    p.append('<text x="44" y="139" class="t-h2">Draft 2020-12 Schema Contracts</text>')
    for idx, ds in enumerate(DATASET_SCHEMAS.values()):
        dy = 154 + idx * 72
        p.append(f'<rect x="44" y="{dy}" width="324" height="63" rx="7" fill="#f8fafc" stroke="#cbd5e1"/>')
        p.append(f'<text x="56" y="{dy + 19}" class="t-lbl" fill="#1d4ed8">{esc(ds["dataset_id"])}</text>')
        p.append(f'<text x="356" y="{dy + 19}" text-anchor="end" class="t-xs f-mono" font-weight="800">{ds["row_count"]} × {ds["column_count"]}</text>')
        p.append(f'<text x="56" y="{dy + 37}" class="t-xs" fill="#334155">{esc(clip_text(ds["title"], 56))}</text>')
        p.append(f'<text x="56" y="{dy + 53}" class="t-xs f-mono" fill="#64748b">CRS: {esc(clip_text(ds["crs"], 50))}</text>')
    p.append('<rect x="44" y="446" width="324" height="72" rx="7" fill="#eff6ff" stroke="#93c5fd"/>')
    p.append('<text x="56" y="465" class="t-lbl" fill="#1e40af">+ 4 Companion Suite Schemas (8 Total)</text>')
    p.append('<text x="56" y="483" class="t-xs" fill="#1e293b">• congestion-economics.schema.json (CNG-01..28)</text>')
    p.append('<text x="56" y="499" class="t-xs" fill="#1e293b">• powerup-drenthe.schema.json (DON-01..10 &amp; Tracks)</text>')
    p.append('<text x="56" y="514" class="t-xs" fill="#475569">• asset-provenance.schema.json (SHA-256 manifest)</text>')
    p.append('<text x="56" y="530" class="t-xs" fill="#475569">• winning-ideas.schema.json (authored proposals)</text>')

    # Panel B: claim records with differing evidence status
    p.append('<rect x="402" y="96" width="356" height="436" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append(f'<text x="418" y="119" class="t-kicker">{total_claims}-CLAIM EVIDENCE REVIEW LEDGER</text>')
    p.append('<text x="418" y="139" class="t-h2">48 Core + 28 Macro/Benchmark Claims</text>')
    inst_groups = [
        ("Enexis Netbeheer (IP 2026-2035, GTO, Blokstroom)", 13, "#1d4ed8"),
        ("TenneT TSO & Netbeheer NL (Capaciteitskaart, H1 '26)", 16, "#dc2626"),
        ("ACM, KGG, IBO, Ecorys & CPB Macro-Economics", 19, "#d97706"),
        ("NEa, PBL/TNO MIDDEN, RVO, LAN & CBS StatLine", 14, "#059669"),
        ("PDOK, EDSN, GOPACS & International Peers (DE/AU/UK)", total_claims - 62, "#7c3aed"),
    ]
    for i, (iname, icnt, col) in enumerate(inst_groups):
        iy = 164 + i * 68
        p.append(f'<text x="418" y="{iy + 12}" class="t-xs" font-weight="700" fill="#0f172a">{esc(clip_text(iname, 56))}</text>')
        p.append(f'<rect x="418" y="{iy + 20}" width="256" height="14" rx="4" fill="#f1f5f9"/>')
        p.append(f'<rect x="418" y="{iy + 20}" width="{min(icnt * 12, 256)}" height="14" rx="4" fill="{col}"/>')
        p.append(f'<text x="742" y="{iy + 31}" text-anchor="end" class="t-xs f-mono" font-weight="800" fill="{col}">{icnt} claims</text>')

    # Panel C: Trilingual Glossary Categories (NL | EN | EN+NL)
    p.append('<rect x="776" y="96" width="356" height="436" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append(f'<text x="792" y="119" class="t-kicker">{len(GLOSSARY_TERMS)}-TERM TRILINGUAL GLOSSARY</text>')
    p.append('<text x="792" y="139" class="t-h2">NL • EN • EN+NL Domain Registers</text>')
    for idx, (cat, cnt) in enumerate(sorted(cat_counts.items(), key=lambda kv: -kv[1])):
        cy = 164 + idx * 56
        p.append(f'<text x="792" y="{cy + 12}" class="t-xs" font-weight="700" fill="#0f172a">{esc(cat)}</text>')
        p.append(f'<rect x="792" y="{cy + 20}" width="250" height="12" rx="3" fill="#f1f5f9"/>')
        p.append(f'<rect x="792" y="{cy + 20}" width="{min(cnt * 10, 250)}" height="12" rx="3" fill="#0f766e"/>')
        p.append(f'<text x="1116" y="{cy + 30}" text-anchor="end" class="t-xs f-mono" fill="#0f766e">{cnt} terms</text>')

    return svg_document(
        1160,
        592,
        "Figure 25 • Reference Governance & Trilingual Lexicon",
        "8 JSON Schema Contracts, 76 Claim Records and Trilingual Glossary",
        "Ledger size and URL availability do not imply every claim is supported; consult individual evidence verdicts",
        "Sources: schemas/*.schema.json, src/html_demo_assets.py, src/congestion_evidence_ledger.py & src/html_glossary_assets.py.",
        "\n    ".join(p),
    )


def build_fig26_macro_cost_and_queue_scale() -> str:
    """Figure 26: €10B–€40B/yr Macroeconomic Welfare Cost & 75.98 GW National Directional Queues."""
    p: List[str] = []
    # Card heights follow the wrapped detail text, so no qualifier is cut off.
    channel_lines = [wrap_text(ch["detail_en"], 86) for ch in ECONOMIC_DAMAGE_CHANNELS]
    card_heights = [62 + 13 * (len(lines) - 1) for lines in channel_lines]
    footer_y = 192 + sum(h + 8 for h in card_heights) + 4
    panel_h = footer_y + 60 + 16 - 96
    # Left Panel: €10B–€40B/yr (€25.0B central) 4-Channel Welfare Damage Decomposition
    p.append(f'<rect x="28" y="96" width="540" height="{panel_h}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="119" class="t-kicker">BCG 2024 BENEFIT ESTIMATE; CHANNEL ALLOCATION IS ILLUSTRATIVE</text>')
    p.append('<text x="46" y="139" class="t-h2">€25.0B Arithmetic Midpoint; Not Measured Annual Net Welfare</text>')

    # Proportional stacked ribbon across 504 px
    bx = 46.0
    for ch in ECONOMIC_DAMAGE_CHANNELS:
        w = round(504.0 * float(ch["share_pct"]) / 100.0, 1)
        p.append(f'<rect x="{bx:.1f}" y="154" width="{max(w - 2.0, 8.0):.1f}" height="24" rx="4" fill="{ch["color"]}"/>')
        p.append(
            f'<text x="{bx + w / 2.0:.1f}" y="170" text-anchor="middle" class="t-xs f-mono" font-weight="800" fill="#ffffff">{int(ch["share_pct"])}%</text>'
        )
        bx += w

    cy = 192
    for ch, lines, card_h in zip(ECONOMIC_DAMAGE_CHANNELS, channel_lines, card_heights):
        p.append(f'<rect x="46" y="{cy}" width="504" height="{card_h}" rx="7" fill="#f8fafc" stroke="#cbd5e1"/>')
        p.append(f'<rect x="46" y="{cy}" width="6" height="{card_h}" rx="3" fill="{ch["color"]}"/>')
        p.append(f'<text x="62" y="{cy + 19}" class="t-lbl" fill="#0f172a">{esc(clip_text(ch["label_en"], 74))}</text>')
        p.append(
            f'<text x="62" y="{cy + 34}" class="t-xs f-mono" font-weight="800" fill="{ch["color"]}">{esc(ch["eur_bn_range"])} ({int(ch["share_pct"])}%)</text>'
        )
        for li, line in enumerate(lines):
            p.append(f'<text x="62" y="{cy + 50 + li * 13}" class="t-xs" fill="#475569">{esc(line)}</text>')
        cy += card_h + 8

    # Acceleration dividend footer box
    p.append(f'<rect x="46" y="{footer_y}" width="504" height="60" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1.4"/>')
    p.append(f'<text x="60" y="{footer_y + 21}" class="t-lbl" fill="#065f46">Study Averages and Historical Investment Forecast</text>')
    p.append(
        f'<text x="60" y="{footer_y + 39}" class="t-xs" fill="#064e3b">Ecorys study average: €{int(NATIONAL_KPIS["net_mitigated_cost_eur_per_mwh"]):,}–€{int(NATIONAL_KPIS["gross_unserved_cost_eur_per_mwh"]):,}/MWh • Historical 2040 grid forecast: ~€{int(NATIONAL_KPIS["ibo_2040_cumulative_grid_cost_eur_bn"])}B</text>'
    )
    p.append(f'<text x="60" y="{footer_y + 53}" class="t-xs" fill="#047857">These averages do not establish a universal cost per MWh or project payback.</text>')

    # Right Panel: directional queue applications and an explicitly illustrative comparator
    p.append(f'<rect x="586" y="96" width="546" height="{panel_h}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="604" y="119" class="t-kicker">H1-2026 APPLICATION QUEUES; KEEP DIRECTIONS SEPARATE</text>')
    p.append('<text x="604" y="139" class="t-h2">Demand and Feed-In Requests Are Not Simultaneous Load</text>')

    bars = [
        ("Gross National Queue (Afname + Invoeding)", "75.98 GW", 500, "#dc2626", "Directional arithmetic only; not physical shortage or peak demand"),
        ("Gross Demand Queue (TenneT HV + 6 RNBs)", "44.19 GW", 291, "#ea580c", "34.20 GW direct TenneT requests + 9.99 GW / 15,498 regional requests"),
        ("Gross Feed-In Queue (PV, Wind & BESS Export)", "31.79 GW", 209, "#d97706", "26.10 GW TenneT HV + 5.69 GW regional RNB feed-in applications"),
        ("Illustrative Peak-Load Scale Reference", "19.70 GW", 130, "#1d4ed8", "Authored comparator; not a dated metered national-peak observation"),
        ("Net Physical Backlog", "Not inferable", 0, "#059669", "Requires project-level data and coincident network profiles; no deduplication estimate"),
    ]
    for i, (blbl, bval, bw, bcol, bnote) in enumerate(bars):
        by = 158 + i * 74
        p.append(f'<text x="604" y="{by + 12}" class="t-xs" font-weight="700" fill="#0f172a">{esc(blbl)}</text>')
        p.append(f'<text x="1114" y="{by + 12}" text-anchor="end" class="t-xs f-mono" font-weight="800" fill="{bcol}">{esc(bval)}</text>')
        p.append(f'<rect x="604" y="{by + 18}" width="510" height="15" rx="4" fill="#f1f5f9"/>')
        p.append(f'<rect x="604" y="{by + 18}" width="{bw}" height="15" rx="4" fill="{bcol}"/>')
        p.append(f'<text x="604" y="{by + 46}" class="t-xs" fill="#475569">{esc(bnote)}</text>')

    # Human & Housing Impact KPI strip at bottom right
    kpis_r = [
        (">85k Homes", "Enexis September 2026: no direct room", "#b91c1c", "#fef2f2"),
        ("15,498 GV", "Regional H1 2026 demand requests", "#b45309", "#fffbeb"),
        ("11,128 GV", "Enexis H1 2026 queued requests", "#1d4ed8", "#eff6ff"),
    ]
    kpi_y = 96 + panel_h - 16 - 68
    for ki, (kv, kl, kc, kbg) in enumerate(kpis_r):
        kx = 604 + ki * 172
        p.append(f'<rect x="{kx}" y="{kpi_y}" width="164" height="68" rx="8" fill="{kbg}" stroke="{kc}" stroke-width="1.2"/>')
        p.append(f'<text x="{kx + 12}" y="{kpi_y + 25}" class="t-lbl f-mono" fill="{kc}">{esc(kv)}</text>')
        for li, line in enumerate(wrap_text(kl, 26)):
            p.append(f'<text x="{kx + 12}" y="{kpi_y + 44 + li * 14}" class="t-xs" fill="#334155">{esc(line)}</text>')

    return svg_document(
        1160,
        96 + panel_h + 56,
        "Figure 26 • National Congestion Economics & Queue Scale",
        "Illustrative Economic Channels and Separate Directional Queues",
        "BCG estimate and authored channel shares; LAN queue applications cannot establish a deduplicated physical-demand total",
        "Sources: data/nl_grid_congestion_economics_and_solutions.json (CNG-01..CNG-28), pages/congestion_scale_dashboard.html.",
        "\n    ".join(p),
    )


def build_fig27_powerup_drenthe_don_beslismodel() -> str:
    """Figure 27: PowerUp Drenthe 2026 Hackathon & Track 5 DON-Regio PDOK Beslismodel Map."""
    payload, svg_layers = build_powerup_drenthe_payload(SRC_DIR.parent)
    don_stations = payload["don_regio_stations"]
    don_clusters = payload["don_regio_clusters"]
    by_code = {s["code"]: s for s in don_stations}

    tot_mw = sum(float(w["mw_unlocked"]) for w in DON_WORK_PACKAGES)
    tot_homes = sum(int(w["homes_eq"]) for w in DON_WORK_PACKAGES)
    tot_capex = sum(float(w["capex_eur_m"]) for w in DON_WORK_PACKAGES)
    tot_avoid = sum(float(w["avoided_damage_eur_m"]) for w in DON_WORK_PACKAGES)

    p: List[str] = []
    p.append('<defs><clipPath id="clip-don27"><rect x="34" y="146" width="522" height="422" rx="8"/></clipPath></defs>')

    # Left Panel: Official Kadaster/CBS PDOK Drenthe + Overijssel DON-Regio Cartographic Map
    p.append('<rect x="28" y="96" width="536" height="480" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="44" y="119" class="t-kicker">OFFICIAL PDOK / CBS GEOMETRY • DRENTHE + OVERIJSSEL (43 STATIONS)</text>')
    p.append('<text x="44" y="139" class="t-h2">Regional Planning Context; Electrical Links Unverified</text>')
    p.append('<rect x="34" y="146" width="522" height="422" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>')

    p.append('<g clip-path="url(#clip-don27)">')
    p.append('<g transform="translate(8, 114) scale(0.84)">')
    p.append(f'<path d="{svg_layers["overijssel_path"]}" fill="#eff6ff" stroke="#64748b" stroke-width="1.4"/>')
    p.append(f'<path d="{svg_layers["drenthe_path"]}" fill="#ecfdf5" stroke="#0f766e" stroke-width="1.6"/>')
    p.append(
        f'<polygon points="{svg_layers["don_envelope_points"]}" fill="#fef3c7" fill-opacity="0.34" stroke="#d97706" stroke-width="2.0" stroke-dasharray="6,4"/>'
    )

    hv_corridors = [
        ("MAK", "BL"), ("BL", "HGV"), ("HGV", "MP"), ("MP", "ZLH"), ("SW", "MP"),
        ("SW", "VLH"), ("VLH", "ZS"), ("ZS", "ZLF"), ("ZLF", "ZLH"), ("ZLH", "ZLW"),
        ("GLTK", "EMW"), ("EMW", "BGMR"), ("BGMR", "KZVZ"), ("BGMR", "VO"), ("VO", "CVD"),
        ("HGV", "DDV"), ("DDV", "HDB"), ("CVD", "HDB"), ("HDB", "OMD"), ("OMD", "ZLH"),
    ]
    for a, b in hv_corridors:
        if a in by_code and b in by_code:
            p.append(
                f'<line x1="{by_code[a]["svg_x"]}" y1="{by_code[a]["svg_y"]}" x2="{by_code[b]["svg_x"]}" y2="{by_code[b]["svg_y"]}" stroke="#475569" stroke-width="1.5" stroke-dasharray="4,3" opacity="0.72"/>'
            )

    for cl in don_clusters:
        p.append(
            f'<rect x="{cl["svg_x"] - 4.5:.1f}" y="{cl["svg_y"] - 4.5:.1f}" width="9" height="9" rx="2" fill="#7c3aed" fill-opacity="0.22" stroke="#7c3aed" stroke-width="1.3"/>'
        )

    label_codes = {"MAK", "EMW", "VO", "HGV", "MP", "CVD", "SW", "OMD", "HDB", "ZLH", "AMLU"}
    for st in don_stations:
        sx, sy = st["svg_x"], st["svg_y"]
        if st["is_rendo_enclave"]:
            col, r_px = "#dc2626", 6.8
            p.append(f'<circle cx="{sx}" cy="{sy}" r="10.5" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="2.5,2"/>')
        elif st["is_coteq_enclave"]:
            col, r_px = "#7c3aed", 5.2
        elif st["is_don_core"]:
            col, r_px = "#d97706", 5.6
        else:
            col, r_px = "#2563eb", 4.0
        p.append(f'<circle cx="{sx}" cy="{sy}" r="{r_px}" fill="{col}" stroke="#ffffff" stroke-width="1.4"/>')
        if st["code"] in label_codes:
            tag = f'{st["code"]} (RENDO)' if st["is_rendo_enclave"] else st["code"]
            p.append(f'<text x="{sx + 8:.1f}" y="{sy + 3:.1f}" font-size="9.5" font-weight="800" fill="#0f172a">{esc(tag)}</text>')
    p.append("</g>")

    # Legend overlay on right margin of map box
    p.append('<rect x="386" y="156" width="160" height="148" rx="7" fill="#ffffff" fill-opacity="0.94" stroke="#cbd5e1"/>')
    p.append('<text x="396" y="173" class="t-xs" font-weight="800" fill="#0f172a">DON-Regio Map Legend</text>')
    leg = [
        ("#dc2626", "N.V. RENDO Enclave (HGV, SW)"),
        ("#d97706", "DON-Core HS/MS (21 stn)"),
        ("#2563eb", "Other Overijssel HS/MS (22)"),
        ("#7c3aed", "Coteq Enclave / Ind. Cluster"),
        ("#0f766e", "Drenthe / DON Envelope"),
    ]
    for li, (lc, lt) in enumerate(leg):
        ly = 190 + li * 22
        p.append(f'<circle cx="402" cy="{ly - 3}" r="4.5" fill="{lc}"/>')
        p.append(f'<text x="413" y="{ly}" font-size="8.6" font-weight="600" fill="#334155">{esc(lt)}</text>')
    p.append("</g>")

    # Right Panel Top: 5 Official PowerUp Drenthe Challenge Tracks (12–13 Nov 2026)
    p.append('<rect x="582" y="96" width="550" height="222" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="600" y="119" class="t-kicker">POWERUP DRENTHE • 12–13 NOV 2026 • 30 HOURS ONLINE</text>')
    p.append('<text x="600" y="139" class="t-h2">Public Track Summaries; Detailed Briefs Unconfirmed</text>')

    for idx, trk in enumerate(CHALLENGE_TRACKS):
        ty = 154 + idx * 31
        p.append(
            f'<text x="600" y="{ty + 11}" class="t-xs" font-weight="700" fill="#0f172a">T{trk["track_num"]} • {esc(trk["title_en"])}</text>'
        )

    # Right Panel Bottom: Track 5 DON-Regio Beslismodel 10 Work Packages
    p.append('<rect x="582" y="332" width="550" height="244" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="600" y="355" class="t-kicker">ILLUSTRATIVE PLANNING INPUTS • TEN AUTHORED WORK PACKAGES</text>')
    p.append(
        '<text x="600" y="375" class="t-h2">Assumed MW and Costs; No Capacity or Benefit Award</text>'
    )

    sorted_wps = sorted(DON_WORK_PACKAGES, key=lambda w: -float(w["mw_unlocked"]))[:6]
    for idx, wp in enumerate(sorted_wps):
        wy = 392 + idx * 26
        mw = float(wp["mw_unlocked"])
        p.append(
            f'<text x="600" y="{wy + 11}" class="t-xs" font-weight="700" fill="#1e293b">{wp["id"]} • {esc(clip_text(wp["municipality"], 36))}</text>'
        )
        p.append(f'<rect x="854" y="{wy + 2}" width="140" height="11" rx="3" fill="#eff6ff"/>')
        p.append(f'<rect x="854" y="{wy + 2}" width="{round(mw * 4.2)}" height="11" rx="3" fill="#0f766e"/>')
        p.append(
            f'<text x="1116" y="{wy + 11}" text-anchor="end" class="t-xs f-mono" fill="#0f766e">{mw:.1f} MW assumed</text>'
        )
    p.append(
        '<text x="600" y="562" class="t-xs" fill="#475569">All ten packages are geographic scenarios, not verified operator projects.</text>'
    )

    return svg_document(
        1160,
        632,
        "Figure 27 • PowerUp Drenthe 2026 & DON-Regio Beslismodel",
        "43 Provincial Context Records; 21-Record Authored DON Selection",
        "Map links and envelope are illustrative; station geography does not establish network connectivity or operator project roles",
        "Sources: powerup-drenthe.nl public tracks, Enexis IP2026; authored scenario inputs in data/powerup_drenthe_hackathon_tracks.json.",
        "\n    ".join(p),
    )


def build_fig28_intl_benchmarks_and_top5() -> str:
    """Figure 28: 6-Country International Grid Scarcity Benchmarks & MCDA Top-5 Portfolio."""
    p: List[str] = []
    # Card heights follow the wrapped verdicts and ranking reasons, so no qualifier is cut off.
    verdict_lines = [wrap_text(bm["verdict_en"], 86) for bm in INTERNATIONAL_BENCHMARKS]
    reason_lines = [wrap_text(sol["why_ranked_en"], 90) for sol in TOP_5_RANKED_SOLUTIONS]
    bench_heights = [59 + 13 * (len(lines) - 1) for lines in verdict_lines]
    top5_heights = [58 + 13 * (len(lines) - 1) for lines in reason_lines]
    left_bottom = 154 + sum(h + 6 for h in bench_heights) - 6
    footer_y = 156 + sum(h + 8 for h in top5_heights) + 4
    panel_h = max(left_bottom, footer_y + 66) + 14 - 96
    # Left Panel: 6 International Peer Benchmarks
    p.append(f'<rect x="28" y="96" width="530" height="{panel_h}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="46" y="119" class="t-kicker">INTERNATIONAL REGULATORY &amp; TECHNICAL BENCHMARKS (6 JURISDICTIONS)</text>')
    p.append('<text x="46" y="139" class="t-h2">Editorial Assessment of Dutch Applicability</text>')

    fit_colors = {
        "HIGH FIT": ("#059669", "#ecfdf5"),
        "MODERATE-HIGH FIT": ("#1d4ed8", "#eff6ff"),
        "SELECTIVE FIT": ("#d97706", "#fffbeb"),
        "PARTIAL FIT": ("#7c3aed", "#f5f3ff"),
    }
    by = 154
    for bm, lines, card_h in zip(INTERNATIONAL_BENCHMARKS, verdict_lines, bench_heights):
        fc, fbg = fit_colors.get(bm["fit_tier"], ("#334155", "#f8fafc"))
        p.append(f'<rect x="46" y="{by}" width="494" height="{card_h}" rx="7" fill="#f8fafc" stroke="#cbd5e1"/>')
        p.append(f'<text x="58" y="{by + 18}" class="t-lbl" fill="#0f172a">{esc(bm["country"])}</text>')
        p.append(f'<rect x="404" y="{by + 6}" width="126" height="17" rx="4" fill="{fbg}" stroke="{fc}"/>')
        p.append(
            f'<text x="467" y="{by + 18}" text-anchor="middle" font-size="8.2" font-weight="800" fill="{fc}">{esc(bm["fit_tier"])}</text>'
        )
        p.append(f'<text x="58" y="{by + 35}" class="t-xs" font-weight="700" fill="#1e293b">{esc(clip_text(bm["model_en"], 86))}</text>')
        for li, line in enumerate(lines):
            p.append(f'<text x="58" y="{by + 50 + li * 13}" class="t-xs" fill="#475569">{esc(line)}</text>')
        by += card_h + 6

    # Right Panel: editorial MCDA scores, not measured effectiveness
    p.append(f'<rect x="576" y="96" width="556" height="{panel_h}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    p.append('<text x="594" y="119" class="t-kicker">5-CRITERIA MCDA RANKING (CAPACITY 30 • SPEED 25 • COST 20 • FIT 15 • EQUITY 10)</text>')
    p.append('<text x="594" y="139" class="t-h2">Editorial Top-5 Portfolio; Scores Are Judgment Inputs</text>')

    seg_cols = [
        ("capacity_30", "#1d4ed8"),
        ("speed_25", "#059669"),
        ("cost_20", "#d97706"),
        ("nl_fit_15", "#7c3aed"),
        ("equity_10", "#dc2626"),
    ]
    sy = 156
    for sol, lines, card_h in zip(TOP_5_RANKED_SOLUTIONS, reason_lines, top5_heights):
        p.append(f'<rect x="594" y="{sy}" width="520" height="{card_h}" rx="7" fill="#f8fafc" stroke="#cbd5e1"/>')
        p.append(
            f'<text x="606" y="{sy + 18}" class="t-lbl" fill="#0f172a">#{sol["rank"]} {sol["id"]} • {esc(clip_text(sol["title_en"], 52))}</text>'
        )
        p.append(
            f'<text x="1102" y="{sy + 18}" text-anchor="end" class="t-lbl f-mono" fill="#1d4ed8">{sol["total_score"]}/100</text>'
        )
        # Stacked MCDA bar (100 pts = 400 px)
        p.append(f'<rect x="606" y="{sy + 25}" width="400" height="12" rx="3" fill="#e2e8f0"/>')
        sx_cur = 606.0
        for skey, scol in seg_cols:
            w = float(sol["scores"][skey]) * 4.0
            p.append(f'<rect x="{sx_cur:.1f}" y="{sy + 25}" width="{max(w - 1.0, 2.0):.1f}" height="12" rx="2" fill="{scol}"/>')
            sx_cur += w
        for li, line in enumerate(lines):
            p.append(f'<text x="606" y="{sy + 50 + li * 13}" class="t-xs" fill="#475569">{esc(line)}</text>')
        sy += card_h + 8

    # Physics boundary footer box
    p.append(f'<rect x="594" y="{footer_y}" width="520" height="66" rx="8" fill="#fffbeb" stroke="#d97706" stroke-width="1.4"/>')
    p.append(f'<text x="608" y="{footer_y + 20}" class="t-lbl" fill="#92400e">No Universal Non-Copper Flexibility Ceiling Established</text>')
    p.append(f'<text x="608" y="{footer_y + 37}" class="t-xs" fill="#78350f">Annual equivalent hours do not identify event duration, recharge windows or achievable relief.</text>')
    p.append(f'<text x="608" y="{footer_y + 53}" class="t-xs" fill="#78350f">Scenario overlap and relief assumptions require local profiles and network assessment.</text>')

    return svg_document(
        1160,
        96 + panel_h + 56,
        "Figure 28 • International Benchmarks & MCDA Top-5 Portfolio",
        "6-Jurisdiction Context and Editorial Dutch Action Ranking",
        "Combining DE §14a LV floors, AU dynamic envelopes, UK Gate-2 queue purge & NL GTO/DistFlow physics",
        "Sources: src/congestion_benchmarks_and_top5.py, pages/grid_congestion_nl.html & docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md.",
        "\n    ".join(p),
    )


def build_all_visual_figures(out_dir: Path = FIGURES_DIR) -> List[Path]:
    """Generates all 28 SVG cartographic maps, diagrams, plots & infographics."""
    out_dir.mkdir(parents=True, exist_ok=True)
    written: List[Path] = []
    written.extend(generate_cartographic_figures(out_dir))
    written.extend(generate_problem_and_market_figures(out_dir))

    extra_specs = [
        ("fig17_enexis_5tier_topology_and_cyclomatic_graph.svg", build_fig17_5tier_topology_and_cyclomatic()),
        ("fig18_zwolle_zlh_zlf_distflow_benchmark.svg", build_fig18_zwolle_distflow_benchmark()),
        ("fig19_10kv_vs_20kv_and_sic_sop_architecture.svg", build_fig19_10kv_20kv_and_sic_sop()),
        ("fig20_lv_rdt_active_balancer_and_dc_microgrid.svg", build_fig20_lv_rdt_balancer_and_dc_microgrid()),
        ("fig21_flexible_contracts_blokstroom_tdtr_spitsstrook.svg", build_fig21_flexible_contracts_and_spitsstrook()),
        ("fig22_gto_energy_hub_and_gopacs_idcons_architecture.svg", build_fig22_gto_hub_and_gopacs_idcons()),
        ("fig23_33_solutions_triage_matrix_roadmap.svg", build_fig23_33_solutions_triage_roadmap()),
        ("fig24_4layer_data_lineage_and_12gate_pipeline.svg", build_fig24_4layer_lineage_and_12gates()),
        ("fig25_audit_sources_and_glossary_taxonomy.svg", build_fig25_schema_audit_glossary_taxonomy()),
        ("fig26_nl_congestion_cost_25b_and_76gw_scale.svg", build_fig26_macro_cost_and_queue_scale()),
        ("fig27_powerup_drenthe_don_regio_beslismodel_map.svg", build_fig27_powerup_drenthe_don_beslismodel()),
        ("fig28_international_benchmarks_and_mcda_top5.svg", build_fig28_intl_benchmarks_and_top5()),
    ]
    for fname, content in extra_specs:
        fp = out_dir / fname
        fp.write_text(content, encoding="utf-8", newline="\n")
        written.append(fp)

    return sorted(written, key=lambda p: p.name)


if __name__ == "__main__":
    figs = build_all_visual_figures()
    print(f"Generated {len(figs)} publication SVG plates in {FIGURES_DIR.relative_to(SRC_DIR.parent)}.")
