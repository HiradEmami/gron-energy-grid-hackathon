"""
Structured Markdown Content Generators for Volumes 05–07 of the 7-Volume
Enexis & Dutch Grid Congestion Visual Reading Series (`reading_series_vol5_to_7.py`).
"""

from __future__ import annotations

from typing import Any, Dict, List

from congestion_benchmarks_and_top5 import (
    INTERNATIONAL_BENCHMARKS,
    NL_TRIED_SCORECARD,
    TOP_5_RANKED_SOLUTIONS,
)
from congestion_evidence_ledger import CONGESTION_EVIDENCE_LEDGER
from enexis_graph_topology_pipeline import (
    MSEdge,
    MSNode,
    STANDARD_MS_CABLE_IMPEDANCE,
    evaluate_reconfiguration_guardrails,
    extract_multi_root_radial_forest,
    run_enexis_ms_reconfiguration_benchmark,
    solve_radial_distflow,
)
from html_demo_assets import AUDIT_LEDGER
from html_glossary_assets import GLOSSARY_TERMS
from html_schema_and_solutions_assets import (
    DATASET_SCHEMAS,
    EXTRA_INNOVATION_AUDIT_ENTRIES,
    SOLUTIONS_CATALOG,
)
from markdown_katex_utils import BACKTICK_TO_KATEX, katexify_md
from reading_series_vol1_to_4 import SERIES_FILES, nav_header


def build_volume_05() -> Dict[str, Any]:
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
        ("E_ZLH_1", "ZLH", "N1_HESSENPOORT_O", 1.4, "10kV_MS_T_240Al", spec_t),
        ("E_RING_1_2", "N1_HESSENPOORT_O", "N2_HESSENPOORT_M", 1.1, "10kV_MS_T_240Al", spec_t),
        ("E_RING_2_3", "N2_HESSENPOORT_M", "N3_HESSENPOORT_W", 1.2, "10kV_MS_D_150Al", spec_d),
        ("E_RING_3_4", "N3_HESSENPOORT_W", "N4_VOORST_TIE", 1.3, "10kV_MS_D_150Al", spec_d),
        ("E_TIE_4_5", "N4_VOORST_TIE", "N5_FRANKHUIS_O", 1.2, "10kV_MS_T_240Al", spec_t),
        ("E_ZLF_5", "ZLF", "N5_FRANKHUIS_O", 1.1, "10kV_MS_T_240Al", spec_t),
    ]

    sweep_rows = []
    for eid, u, v, km, ctype, _ in ring_specs:
        ed_list = [MSEdge(i, un, vn, ln_km, sp["r_ohm_per_km"] * ln_km, sp["x_ohm_per_km"] * ln_km, sp["s_nom_mva"]) for i, un, vn, ln_km, _, sp in ring_specs]
        ce, oe, _ = extract_multi_root_radial_forest(nodes, ed_list, forced_open_edge_ids={eid})
        r = solve_radial_distflow(nodes, ce, oe)
        status = "**OPTIMAL**" if eid == opt_r.open_switch_ids[0] else ("Static Baseline" if eid == base_r.open_switch_ids[0] else ("Feasible" if r.max_cable_loading_pct <= 100.0 else "Overloaded"))
        sweep_rows.append(
            f"| `{eid}` (`{u}` ↔ `{v}`) | `{ctype}` (`{km:.1f} km`) | `{r.root_loading_mva['ZLH']:.2f} MVA` | `{r.root_loading_mva['ZLF']:.2f} MVA` | **`{r.max_cable_loading_pct:.1f}%`** | **`{r.total_i2r_loss_kw:.1f} kW`** | `{r.min_voltage_pu:.4f} p.u.` | {status} |"
        )

    guard = evaluate_reconfiguration_guardrails(
        nodes["ZLH"], nodes["ZLF"], transferred_load_mva=3.61, routed_ring_km=11.04
    )

    cable_rows = [
        f"| `{ck}` | `{cv['r_ohm_per_km']:.3f} Ω/km` | `{cv['x_ohm_per_km']:.3f} Ω/km` | `{cv['i_max_a']:.0f} A` | **`{cv['s_nom_mva']:.2f} MVA`** |"
        for ck, cv in STANDARD_MS_CABLE_IMPEDANCE.items()
    ]

    md = rf"""# Volume 05: Multi-Voltage Network Physics, AC DistFlow Reconfiguration & Power Electronics

{nav_header("05", "Schematic Grid Layers, Synthetic DistFlow Benchmark, Idealized Voltage Scaling and Power-Electronics Research", "[Main Atlas Tab 02 (`index.html`)](../../index.html) • [PowerUp Drenthe Track 1 (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Python Solver (`src/enexis_graph_topology_pipeline.py`)](../../src/enexis_graph_topology_pipeline.py)")}

---

## 1. Enexis 5-Tier Multi-Voltage Hierarchy & Planarized Graph Construction (`EPSG:28992`)

The schematic spans transmission interfaces, 119 HS/MS assessment records, medium-voltage transport and distribution feeders, and low-voltage streets. The repository does not contain a validated full Enexis cable or transformer inventory; its worked feeder topology and electrical parameters are authored examples.

The graph builder can process GIS-like cable geometry in EPSG:28992. Its current benchmark is synthetic; describing ingestion capabilities does not establish that actual feeder routes were ingested. Snap tolerances and fence buffers are implementation assumptions requiring local validation.
1. **$O(1)$ Spatial-Hash Endpoint Snapping (`SpatialGridIndex2D`):** Replaces quadratic $O(\lvert E \rvert \cdot \lvert V \rvert)$ distance matrices with `50 m` grid-cell hashing (`2.5 m` cable snap tolerance; `15.0 m` station fence buffer).
2. **Parallel-Circuit & T-Joint Preservation (`nx.MultiGraph` + `MultiLineString.geoms`):** Iterates individual branched segments rather than collapsing T-branched `MultiLineString` geometries, and uses `nx.MultiGraph` so parallel `240Al XLPE` circuits between identical busbars are never overwritten.
3. **Multi-Root Cyclomatic Identity:** Physical `MS` networks are built as meshed loops for $N-1$ fault restoration, but operated strictly as **radial spanning forests** rooted at `HS/MS` busbars via normally open switches (*netopeningen*, $E_{{\text{{open}}}}$). Collapsing all $\lvert V_{{\text{{HS/MS}}}} \rvert$ root busbars into a virtual super-source $v_0$ yields the exact number of mandatory open switches:

$$
\nu(\hat{{G}}_{{\text{{phys}}}}) = \lvert E_{{\text{{MS}}}} \rvert - \lvert V_{{\text{{MS}}}} \rvert + \lvert V_{{\text{{HS/MS}}}} \rvert = \lvert E_{{\text{{open}}}} \rvert
$$

![Figure 17 — Enexis 5-Tier Multi-Voltage Hierarchy & Multi-Root Cyclomatic Spanning Forest](../../assets/figures/fig17_enexis_5tier_topology_and_cyclomatic_graph.svg)

### Assumed Cable Parameters for the Synthetic Benchmark

| Standard Cable Class | Resistance $R'$ | Reactance $X'$ | Thermal Ampacity $I_{{\max}}$ | Nominal Thermal Rating $S_{{\text{{nom}}}}$ |
| :--- | :---: | :---: | :---: | :---: |
{chr(10).join(cable_rows)}

---

## 2. Nonlinear DistFlow and a Synthetic Ring Using ZLH/ZLF Anchors

Linearized "DC" or lossless power-flow approximations ignore reactive voltage drop and quadratic $I^2R$ cable heating—precisely the physical quantities that bind on heavily loaded `10 kV` feeders! Our solver implements the **nonlinear radial AC branch-flow (`DistFlow`) backward/forward sweep** (`solve_radial_distflow()`) with **per-tree nominal voltage impedance normalization** $Z_{{\text{{base}},r}} = V_{{\text{{nom}},r}}^2 / S_{{\text{{base}}}}$:

$$
P_{{ij}} = p_j + \sum_{{k \in \mathcal{{C}}(j)}} P_{{jk}} + r_{{ij}}\,\ell_{{ij}}, \qquad Q_{{ij}} = q_j + \sum_{{k \in \mathcal{{C}}(j)}} Q_{{jk}} + x_{{ij}}\,\ell_{{ij}}
$$

$$
v_j = v_i - 2(r_{{ij}} P_{{ij}} + x_{{ij}} Q_{{ij}}) + (r_{{ij}}^2 + x_{{ij}}^2)\,\ell_{{ij}}, \qquad \ell_{{ij}} = \frac{{P_{{ij}}^2 + Q_{{ij}}^2}}{{v_i}}
$$

### Synthetic Open-Point Sweep — Not Actual Zwolle Feeder Data

The **synthetic 7.30 km ring** uses the ZLH/ZLF names as anchors and five authored load buses totaling 8.50 MW + j2.75 MVAr. It is not an observed Zwolle route, historical switching state or field trial. Under the selected initial open point, loading is **{base_r.max_cable_loading_pct:.1f}%** and losses are **{base_r.total_i2r_loss_kw:.1f} kW**; among the tested synthetic candidates, the selected alternative gives **{opt_r.max_cable_loading_pct:.1f}%**, **{opt_r.total_i2r_loss_kw:.1f} kW** and minimum voltage **{opt_r.min_voltage_pu:.4f} p.u.**. These results follow the prescribed loads and cable assumptions; they are not deployable switching instructions.

![Figure 18 — Zwolle Hessenweg (ZLH) ↔ Frankhuis (ZLF): 6-Switch Sweep, Voltage & Guardrails](../../assets/figures/fig18_zwolle_zlh_zlf_distflow_benchmark.svg)

| Candidate Open Switch (`u ↔ v`) | Cable Spec (`Length`) | `ZLH` Root Load | `ZLF` Root Load | Peak Cable Loading | Total $I^2R$ Loss | Min Voltage $V_{{\min}}$ | Model Check Only |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
{chr(10).join(sweep_rows)}

> [!WARNING]
> **Limits of the switching illustration:** The mapped root chord is {guard.euclidean_root_chord_km:.2f} km, longer than the synthetic 7.30 km ring. The guardrail routine's 11.04 km route, upstream loading and phase-angle inputs are assumptions, not surveyed routes or TenneT measurements. Actual switching requires operator-approved topology, contingency, voltage, fault-current and protection studies; this benchmark grants no operational permission.

---

## 3. Quadratic `10 kV → 20 kV` Scaling & Back-to-Back `SiC Soft Open Points (SOP)`

Two medium-voltage hardware strategies complement topological switching:
1. **Idealized 10-to-20 kV scaling:** At unchanged resistance, power factor and transferred power, doubling voltage halves current and reduces conductor I-squared-R loss to one quarter. The displayed 410 A and 7.10-to-14.20 MVA ratings are assumed cable parameters. Actual conversion requires suitable insulation, equipment, protection and network studies; a 75% reduction in total network losses is not established.
2. **Back-to-back soft open points:** Converter-based ties may regulate active and reactive exchange between suitable feeders. Device losses, fault response and ratings are design-specific; the former 98.4% efficiency and universal zero fault-current contribution are unverified. No actual Zwolle or mixed-voltage installation is demonstrated here.

![Figure 19 — Quadratic 10 kV → 20 kV Impedance Physics & Back-to-Back SiC Soft Open Points (SOP)](../../assets/figures/fig19_10kv_vs_20kv_and_sic_sop_architecture.svg)

---

## 4. Research Options: Regulating Transformers, Phase Balancers and DC Systems

At low voltage, regulating transformers, phase balancing and alternative connection designs are research options. The 430-neighborhood planning difference is not a measured 2025 excavation backlog. Avoided excavation, installation speed and additional hosting capacity need site-specific evidence.

- **Regulating transformers and active phase balancing:** These are engineering options to investigate. Achievable voltage improvement, installation time, hosting capacity and cost depend on equipment, network configuration and controls. The former universal one-day installation and +75–120% hosting-capacity claim are not established by the cited evidence.
- **DC microgrid research:** A common DC bus may change conversion stages and coordination among PV, storage and charging. Efficiency, voltage choice, fault protection and grid compliance depend on the design. The former universal +6–10% gain and 1.2 p.u. fault-current cap are not established by a generic standards reference.

![Figure 20 — Drop-In RDT + 4-Leg Active Phase Balancers & NPR 9090 ±350/700 V DC Microgrids](../../assets/figures/fig20_lv_rdt_active_balancer_and_dc_microgrid.svg)
"""
    md = katexify_md(md)
    return {
        "vol": "05",
        "stem": SERIES_FILES[4][1],
        "title": "Volume 05: Multi-Voltage Network Physics, AC DistFlow Reconfiguration & Power Electronics",
        "subtitle": "Synthetic DistFlow Benchmark, Idealized 10-to-20 kV Scaling and Unverified Hardware Concepts",
        "kpis": [
            ("5 tiers", "Schematic network hierarchy"),
            ("112.8%→67.5%", "Illustrative DistFlow result"),
            ("-75% I²R", "Ideal equal-power conductor scaling"),
            ("LV concepts", "Hosting gains require validation"),
        ],
        "markdown": md,
    }


def build_volume_06() -> Dict[str, Any]:
    kt = lambda s: katexify_md(s, escape_pipes_for_table=True)
    tier_blocks: List[str] = []
    for tier_key, heading in [
        ("Deployed at Scale", "## 5. Tier 1 Catalog — 12 Reported Products and Measures; Availability Varies (`SOL-01` .. `SOL-12`)"),
        ("In Trial / Pilot", "## 6. Tier 2 Catalog — 12 Pilot and Development Reports; Status Varies (`TRL-01` .. `TRL-12`)"),
        ("High-Potential R&D Lead", "## 7. Tier 3 Catalog — 9 Research Proposals; Benefits Not Established (`RND-01` .. `RND-09`)"),
    ]:
        items = [s for s in SOLUTIONS_CATALOG if s["tier"] == tier_key]
        rows = []
        for s in items:
            rows.append(
                f"### `{s['id']}` — {katexify_md(s['title'])}\n"
                f"- **Domain & Voltage Scope:** {katexify_md(s['domain'])} • **Source / Scenario Date:** `{s['date']}`\n"
                f"- **Engineering / Market Mechanism:** {katexify_md(s['mechanism'])}\n"
                f"- **Effect and Evidence Scope:** {katexify_md(s['quantified_impact'])}\n"
                f"- **Target Enexis Bottleneck:** {katexify_md(s['target_bottleneck'])}\n"
                f"- **Source or Background Reference:** [{katexify_md(s['source_title'])}]({s['url']})\n"
            )
        tier_blocks.append(f"{heading}\n\n" + "\n".join(rows))

    intl_rows = [
        f"| **{b['country']}** | `{b['fit_tier']}` | **{kt(b['model_ennl'])}** | {kt(b['pro_nl_ennl'])} | {kt(b['verdict_ennl'])} ([Ref]({b['url']})) |"
        for b in INTERNATIONAL_BENCHMARKS
    ]
    top5_rows = [
        f"| **`#{s['rank']} {s['id']}`** | **`{s['total_score']}/100`** (`{s['scores']['capacity_30']}/{s['scores']['speed_25']}/{s['scores']['cost_20']}/{s['scores']['nl_fit_15']}/{s['scores']['equity_10']}`) | **{kt(s['title_ennl'])}** | {kt(s['why_ranked_ennl'])} | {kt(s['nl_rollout_path_ennl'])} |"
        for s in TOP_5_RANKED_SOLUTIONS
    ]
    nl_score_rows = [
        f"| **`{n['id']}`** | `{n['verdict']}` | **{kt(n['title_ennl'])}** ({kt(n['scale_kpi'])}) | {kt(n['lesson_ennl'])} |"
        for n in NL_TRIED_SCORECARD
    ]

    md = rf"""# Volume 06: Solutions Compendium — International Benchmarks, MCDA Top-5 & 33 Interventions

{nav_header("06", "Regime-Matched Triage, 6-Country Benchmarks, MCDA Top-5 Portfolio, TDTR/Blokstroom, GTO Energy Hubs, GOPACS & All 33 Interventions", "[Congestion & Top-5 (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Main Atlas Tab 06 (`index.html`)](../../index.html) • [3D Twin (`pages/grid_congestion_3d.html`)](../../pages/grid_congestion_3d.html) • [Solutions Doc (`docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`)](../../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md)")}

---

## 1. Strategic Triage Principle: Matching Interventions to Station $H_{{\text{{eq}}}}$ Regimes

Scheduled reinforcement can leave a period requiring contractual and operational measures. The appropriate portfolio depends on the physical constraint and chronological operating profiles; annual equivalent-hour ratios alone cannot select storage duration or prove feasibility.

| Bottleneck Regime | Physical Signature (`Bijlage 10.2 / 10.6`) | What Fails (Anti-Pattern) | High-Yield Solution Stack |
| :--- | :--- | :--- | :--- |
| **Switchgear Bay Shortage** (`12` stations) | `Tekort MS velden`; physical bay constraint | `GOPACS` redispatch or `TDTR` alone cannot create physical breaker cells | Standardized **Prefab `HS/MS` Skid Bays (`TRL-02`)**, **Eligible cable pooling**, **`GTO` behind existing bays** |
| **Low equivalent-hours band** (`H_eq < 50 h/yr`) | Low annual-energy-to-deficit ratio; chronology unknown | Inferring event length from annual totals | Investigate load profiles and contractual flexibility |
| **Middle equivalent-hours band** (`50–400 h/yr`) | Intermediate ratio; daily cycles not established | Assuming four-hour storage fits without a dispatch study | Evaluate storage, flexible contracts and group control using time series |
| **High equivalent-hours band** (`>400 h/yr`, `12` records = `78.8%` demand MWh) | Concentrated annual energy requirement; not proof of continuous congestion | Inferring no overnight recharge or a universal flexibility limit | Compare reinforcement and flexibility with matched investment and load scenarios |

---

## 2. Regulatory & Contractual Remedies Unlocking Trapped Grid Headroom

Transport products and congestion-management mechanisms have different eligibility and network conditions. They can improve utilization in suitable cases, but do not automatically create immediate access for every applicant:
1. **Time-duration transport rights (TDTR):** The TenneT product offers capacity during at least 85% of annual hours under its conditions. It is distinct from regional time-block products; a universal 50–65% discount or verified 9.1 GW deployed pipeline is not established here.
2. **Enexis Blokstroom (TBTR):** A time-block product for eligible night use, subject to local availability and the contract. The advertised 75% reduction concerns the contracted-power component, not the whole bill, and does not guarantee immediate access.
3. **GOTORK and prioritization:** Enexis reports over 26 MW of unused contracted rights reduced in its 2025 pilot. This is not necessarily equal physical network relief. Separately, staged release of formerly reserved small-user capacity began in October 2026; the cited announcement does not establish 195 MW, 2,500 completed allocations or a universal priority entitlement.
4. **Reserve-capacity operation:** Exemptions and controlled use of redundancy depend on applicable rules, contingencies and protection design. They do not authorize arbitrary transformer overload; the former universal immediate 1,300 MW gain is not established here.

![Figure 21 — Unlocking Trapped Grid Headroom: TDTR, Enexis Blokstroom, GOTORK & AMvB Spitsstrook](../../assets/figures/fig21_flexible_contracts_blokstroom_tdtr_spitsstrook.svg)

---

## 3. Cooperative `GTO` Smart Energy Hubs & `GOPACS` Balance-Neutral Redispatch

On Dutch business parks (*bedrijventerreinen*) and wholesale congestion corridors, two flagship architectures coordinate multi-party flexibility without destabilizing national `50.00 Hz` frequency:

- ***Groepstransportovereenkomst (`GTO`)* Smart Energy Hubs (`SOL-07`):** A group agreement can coordinate participants within an agreed transport envelope, subject to the operator's conditions. Enexis reported its first regular agreement with **14 Pannenweg firms on 26 November 2025** and explicitly stated that it creates no extra physical grid capacity. The former `1,600/493 kW` ratio is not substantiated by that release and is withdrawn as a field result. The 18-company Kempisch Bedrijvenpark agreement is a separate pilot. Eligibility for RVO support requires an application and does not establish an award.
- **GOPACS redispatch:** Location-dependent counteractions are coordinated with market participants. Paired volumes target energy balance, but do not by themselves guarantee zero losses, zero imbalance for each BRP or suitability at every network location.

![Figure 22 — GTO Cooperative Smart Energy Hubs & GOPACS Balance-Neutral IDCONS Redispatch](../../assets/figures/fig22_gto_energy_hub_and_gopacs_idcons_architecture.svg)

![Figure 23 — Catalog: 12 Products and Measures, 12 Pilot Reports and 9 Research Leads](../../assets/figures/fig23_33_solutions_triage_matrix_roadmap.svg)

---

## 4. International Benchmarks (`6` Countries), 12-Intervention NL Scorecard & MCDA Top-5 Portfolio

To synthesize our `33`-intervention catalog with global best practices—mirroring the interactive portfolio simulator in [`pages/grid_congestion_nl.html`](../../pages/grid_congestion_nl.html) and [`docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`](../../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md)—we benchmarked **six international jurisdictions**, scored **`12` remedies already attempted in the Netherlands** (`PROVEN` / `MIXED` / `FAILED`), and ranked the **Top-5 integrated Dutch action packages** across a `100`-point Multi-Criteria Decision Analysis (`MCDA`: Capacity `30` • Speed `25` • Cost `20` • NL Legal/Grid Fit `15` • Societal Equity `10`):

$$
S_{{\text{{MCDA}},i}} = s_{{i,\text{{cap}}}}^{{(30)}} + s_{{i,\text{{spd}}}}^{{(25)}} + s_{{i,\text{{cost}}}}^{{(20)}} + s_{{i,\text{{fit}}}}^{{(15)}} + s_{{i,\text{{eq}}}}^{{(10)}} \in [0, 100]
$$

> [!IMPORTANT]
> **Scenario assumption, not a physical ceiling:** The interactive portfolio model uses an authored **52% non-copper relief cap** to limit its illustrative outputs. Neither the annual MWh concentration nor equivalent congestion hours derive that percentage. Real achievable relief requires chronological network and dispatch studies, and overlapping measures must not be counted twice. MCDA weights and rankings are editorial judgements, not measured effectiveness.

![Figure 28 — 6-Country International Benchmarks & 5-Criteria MCDA Top-5 Dutch Solutions Portfolio](../../assets/figures/fig28_international_benchmarks_and_mcda_top5.svg)

### Six International Grid Scarcity Benchmarks & Dutch 2026 *Energiewet* Transferability

| Jurisdiction | NL Fit Tier | Benchmark Mechanism | Key Dutch Advantage (`Pro`) | Recommended NL Adoption Verdict |
| :--- | :---: | :--- | :--- | :--- |
{chr(10).join(intl_rows)}

### 5-Criteria MCDA Top-5 Ranked Solutions Portfolio for the Netherlands (`/100`)

| Rank & ID | Score (`Cap/Spd/Cost/Fit/Eq`) | Integrated Action Package | Why Ranked in Top 5 | Concrete Dutch Rollout Path (`2026–2032`) |
| :--- | :---: | :--- | :--- | :--- |
{chr(10).join(top5_rows)}

### Editorial Assessment of 12 Dutch Interventions — Evidence Scope Varies

| ID | Verdict | Dutch Policy / Technical Intervention (`Scale KPI`) | Source-Based Context and Editorial Interpretation |
| :--- | :---: | :--- | :--- |
{chr(10).join(nl_score_rows)}

---

{chr(10).join(tier_blocks)}
"""
    md = katexify_md(md)
    return {
        "vol": "06",
        "stem": SERIES_FILES[5][1],
        "title": "Volume 06: Solutions Compendium — International Benchmarks, MCDA Top-5 & 33 Interventions",
        "subtitle": "6-Country Evidence Review, Illustrative MCDA Portfolio, 12 NL Assessments & 33 Interventions",
        "kpis": [
            ("TOP-01: 92/100", "Authored MCDA score"),
            ("33 + Top-5", "Full Solutions Dossier"),
            ("14 firms", "Pannenweg GTO signing; no ratio verified"),
            ("52% model cap", "Illustrative assumption"),
        ],
        "markdown": md,
    }


def build_volume_07() -> Dict[str, Any]:
    kt = lambda s: katexify_md(s, escape_pipes_for_table=True)
    full_ledger = AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES
    total_claims = len(full_ledger) + len(CONGESTION_EVIDENCE_LEDGER)

    schema_sections: List[str] = []
    for ds in DATASET_SCHEMAS.values():
        c_rows = [
            f"| `{c['pos']}` | **`{c['name']}`** | `{c['type']}` | {kt(c['unit'])} | {kt(c['description'])} | {kt(c['validation'])} |"
            for c in ds["columns"]
        ]
        schema_sections.append(
            f"""### `{ds['dataset_id']}` — {katexify_md(ds['title'])}
- **Canonical File:** `{ds['file_path']}` (${ds['row_count']} \\times {ds['column_count']}$) • **CRS:** `{ds['crs']}` • **Ref. Date:** `{ds['reference_date']}`
- **Primary Institutional Source:** [{ds['primary_source']}]({ds['source_url']})

| # | Column Name | Type | Unit / CRS | Engineering Semantics | Automated Gate Rule |
| :---: | :--- | :--- | :--- | :--- | :--- |
{chr(10).join(c_rows)}
"""
        )

    audit_rows = []
    for a in full_ledger:
        claim_c = kt("[" + a["evidence_status"] + "] " + a["claim"] + " Scope: " + a["evidence_note"])
        audit_rows.append(
            f"| `{a['id']}` | **{a['category']}** | {claim_c} | `{a['date']}` | [{kt(a['source_title'])}]({a['url']}) |"
        )

    cng_rows = []
    for c in CONGESTION_EVIDENCE_LEDGER:
        claim_c = kt("[" + c["evidence_status"] + "] " + c["claim"] + " Scope: " + c["evidence_note"])
        metric_c = kt(c["metric"])
        cng_rows.append(
            f"| `{c['id']}` | **{kt(c['category'])}** | **{metric_c}** | {claim_c} | `{c['date']}` | [{kt(c['source_title'])}]({c['url']}) |"
        )

    gloss_rows = []
    for g in GLOSSARY_TERMS:
        raw_ab = g["abbr"]
        ab_cell = f"**{BACKTICK_TO_KATEX[raw_ab]}**" if raw_ab in BACKTICK_TO_KATEX else f"**`{raw_ab.replace('|', '\\|')}`**"
        nl_t = kt(g["nl"])
        en_t = kt(g["en"])
        def_s = kt(g.get("def_ennl", g["def"]))
        gloss_rows.append(f"| {ab_cell} | `{g['cat']}` | *{nl_t}* | {en_t} | {def_s} |")

    md = rf"""# Volume 07: Data Governance, 8 JSON Schemas (65 Core Columns), {total_claims} Reviewed Claim Records & Trilingual Glossary

{nav_header("07", f"4-Layer Open-Data Architecture, Data-Access Limits, 8 JSON Schemas (65 Core Columns), 12 Quality Gates, {total_claims} Reviewed Claim Records & Trilingual Glossary", "[Main Atlas Tabs 05, 07 & 08 (`index.html`)](../../index.html) • [Winning Ideas Lab (`pages/hackathon_winning_ideas.html`)](../../pages/hackathon_winning_ideas.html) • [PowerUp Drenthe JSON (`data/powerup_drenthe_hackathon_tracks.json`)](../../data/powerup_drenthe_hackathon_tracks.json) • [Congestion Economics JSON (`data/nl_grid_congestion_economics_and_solutions.json`)](../../data/nl_grid_congestion_economics_and_solutions.json) • [Audit Log (`docs/Adversarial_Audit_and_Revision_Log.md`)](../../docs/Adversarial_Audit_and_Revision_Log.md)")}

---

## 1. Data Provenance, Access Limits and Structural Build Checks

The reproducible build and twelve software quality gates check structure, consistency and selected numerical properties. They do not certify every external claim. The independent source review below distinguishes supported statements, corrected claims, derived quantities, illustrative scenarios and unresolved evidence.

1. **Data access and disclosure:** Public datasets have individual disclosure rules; a 10/20 aggregation heuristic is not a universal law or proof of GDPR compliance. Meter data, EDSN access and device control require appropriate permissions. Industrial estimates and their ranges are authored scenarios, not confidential telemetry or statistically derived confidence intervals.
2. **Build reproducibility:** The provenance manifest records hashes, and eight JSON schema contracts check their designated data structures. Hashes establish file identity, not source truth, licensing completeness, survey accuracy, legal compliance or engineering readiness. The quality gate result belongs to the exact build that was checked.

![Figure 24 — Public Sources, Authored Inputs and Structural Build Checks](../../assets/figures/fig24_4layer_data_lineage_and_12gate_pipeline.svg)

![Figure 25 — 8 JSON Schema Contracts (65 Core Columns), 76 Reviewed Claim Records & Trilingual Grid Glossary](../../assets/figures/fig25_audit_sources_and_glossary_taxonomy.svg)

---

## 2. Complete `8` JSON Schema Contracts & `65`-Column Core Data Dictionary

| Schema Contract (`schemas/`) | Schema Target (`data/` & Root) | Structural Scope |
| :--- | :--- | :--- |
| [`stations-row.schema.json`](../../schemas/stations-row.schema.json) | [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](../../data/enexis_hs_ms_stations_ip2026_matrix.csv) | $119 \times 29$ HS/MS substations, deficits, flex MWh & OSM/RD coords |
| [`industrial-clusters-row.schema.json`](../../schemas/industrial-clusters-row.schema.json) | [`data/enexis_grootverbruikers_industrial_clusters.csv`](../../data/enexis_grootverbruikers_industrial_clusters.csv) | $20 \times 17$ industrial clusters, process-$\text{{CO}}_2$ $\psi$ & MW pipeline |
| [`provinces-geojson.schema.json`](../../schemas/provinces-geojson.schema.json) | [`data/nl_provinces_pdok_cbs_2024.json`](../../data/nl_provinces_pdok_cbs_2024.json) | `12` official CBS/Kadaster PDOK provincial polygons (`EPSG:4326`) |
| [`data-lineage.schema.json`](../../schemas/data-lineage.schema.json) | [`data/enexis_v2_data_schema_and_lineage.json`](../../data/enexis_v2_data_schema_and_lineage.json) | `65`-column dictionary, `33` solutions, `19` MS-ring records & lineage |
| [`congestion-economics.schema.json`](../../schemas/congestion-economics.schema.json) | [`data/nl_grid_congestion_economics_and_solutions.json`](../../data/nl_grid_congestion_economics_and_solutions.json) | `€10B–€40B/yr` channels, `6` benchmarks, Top-5 MCDA & `CNG-01..28` |
| [`powerup-drenthe.schema.json`](../../schemas/powerup-drenthe.schema.json) | [`data/powerup_drenthe_hackathon_tracks.json`](../../data/powerup_drenthe_hackathon_tracks.json) | `5` PowerUp Drenthe tracks, `43` Drenthe/OV stations & `DON-01..10` |
| [`winning-ideas.schema.json`](../../schemas/winning-ideas.schema.json) | [`data/powerup_winning_ideas.json`](../../data/powerup_winning_ideas.json) | `10` authored PowerUp Drenthe concept blueprints (`WIN-01..10`) |
| [`asset-provenance.schema.json`](../../schemas/asset-provenance.schema.json) | [`ASSET_PROVENANCE.json`](../../ASSET_PROVENANCE.json) | Cryptographic `SHA-256` manifest & license provenance across suite |

{chr(10).join(schema_sections)}

---

## 3. Master Primary-Source Audit Ledger (`{total_claims}` Reviewed Source Claims)

### 3A. Core Enexis, EDSN, Industrial & Power-Electronics Ledger (`{len(full_ledger)}` Records)

| Audit ID | Domain Category | Reviewed Claim & Scope | Ref. Date | Authoritative Source |
| :--- | :--- | :--- | :---: | :--- |
{chr(10).join(audit_rows)}

### 3B. National Macroeconomics, Queue Scale & International Benchmark Ledger (`{len(CONGESTION_EVIDENCE_LEDGER)}` Records: `CNG-01` .. `CNG-28`)

| Claim ID | Category | Headline Metric | Reviewed Claim & Scope | Ref. Date | Authoritative Source |
| :--- | :--- | :--- | :--- | :---: | :--- |
{chr(10).join(cng_rows)}

---

## 4. Complete `{len(GLOSSARY_TERMS)}`-Term Trilingual Dutch & IEEE Power-Systems Glossary (`NL` | `EN` | `EN+NL`)

| Term / Code | Category | Nederlands (`NL`) | International English (`EN`) | Professional Bilingual Definition (`EN+NL` Context) |
| :--- | :--- | :--- | :--- | :--- |
{chr(10).join(gloss_rows)}
"""
    md = katexify_md(md)
    return {
        "vol": "07",
        "stem": SERIES_FILES[6][1],
        "title": f"Volume 07: Data Governance, 8 JSON Schemas, {total_claims} Reviewed Claim Records & Trilingual Glossary",
        "subtitle": f"Data-Access Limits, 8 JSON Schemas (65 Core Columns), 12 Quality Gates, {total_claims} Reviewed Claim Records & {len(GLOSSARY_TERMS)}-Term Glossary",
        "kpis": [
            ("8 Schemas", "65 Core Data Columns"),
            ("12 gates", "Structural checks; consult build result"),
            (f"{total_claims} Claims", "48 Core + 28 Macro/Intl"),
            (f"{len(GLOSSARY_TERMS)} Terms", "NL • EN • EN+NL Lexicon"),
        ],
        "markdown": md,
    }
