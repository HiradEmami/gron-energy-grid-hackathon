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

{nav_header("05", "Enexis 5-Tier Graph Topology, Exact Farivar–Low AC DistFlow Reconfiguration, 10→20 kV Scaling, SiC SOPs, LV RDT/Balancers & DC Microgrids", "[Main Atlas Tab 02 (`index.html`)](../../index.html) • [PowerUp Drenthe Track 1 (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Python Solver (`src/enexis_graph_topology_pipeline.py`)](../../src/enexis_graph_topology_pipeline.py)")}

---

## 1. Enexis 5-Tier Multi-Voltage Hierarchy & Planarized Graph Construction (`EPSG:28992`)

Enexis Netbeheer's **`148,700 km`** electricity network spans five tightly coupled electrical tiers—from TenneT `380/220/150/110 kV` interface bays through **`119` `HS/MS` *verdeelstation* records**, `20 kV` / `10 kV` `MS-T` transport trunks, `10 kV` `MS-D` open-ring distribution feeders, and **`54,200+` `MS/LS` *wijktransformatorstations*** down to `0.4 kV` residential streets (`2.99 million` connections).

When ingesting public GIS cable datasets (*Liggingsgegevens elektriciteitsnet* in `EPSG:28992`), raw CAD polylines contain micro-gaps at substation fences (`0.5–2.5 m`) and three-way underground splice T-joints (`moffen`). Our spatial graph builder (`EnexisSpatialGraphBuilder` in [`src/enexis_graph_topology_pipeline.py`](../../src/enexis_graph_topology_pipeline.py)) enforces four exact topological invariants:
1. **$O(1)$ Spatial-Hash Endpoint Snapping (`SpatialGridIndex2D`):** Replaces quadratic $O(|E|\cdot|V|)$ distance matrices with `50 m` grid-cell hashing (`2.5 m` cable snap tolerance; `15.0 m` station fence buffer).
2. **Parallel-Circuit & T-Joint Preservation (`nx.MultiGraph` + `MultiLineString.geoms`):** Iterates individual branched segments rather than collapsing T-branched `MultiLineString` geometries, and uses `nx.MultiGraph` so parallel `240Al XLPE` circuits between identical busbars are never overwritten.
3. **Multi-Root Cyclomatic Identity:** Physical `MS` networks are built as meshed loops for `N-1` fault restoration, but operated strictly as **radial spanning forests** rooted at `HS/MS` busbars via normally open switches (*netopeningen*, $E_{{\text{{open}}}}$). Collapsing all $|V_{{\text{{HS/MS}}}}|$ root busbars into a virtual super-source $v_0$ yields the exact number of mandatory open switches:

$$\nu(\hat{{G}}_{{\text{{phys}}}}) = |E_{{\text{{MS}}}}| - |V_{{\text{{MS}}}}| + |V_{{\text{{HS/MS}}}}| = |E_{{\text{{open}}}}|$$

![Figure 17 — Enexis 5-Tier Multi-Voltage Hierarchy & Multi-Root Cyclomatic Spanning Forest](../../assets/figures/fig17_enexis_5tier_topology_and_cyclomatic_graph.svg)

### Standard Enexis Underground Cable Electrical Building Blocks

| Standard Cable Class | Resistance $R'$ | Reactance $X'$ | Thermal Ampacity $I_{{\max}}$ | Nominal Thermal Rating $S_{{\text{{nom}}}}$ |
| :--- | :---: | :---: | :---: | :---: |
{chr(10).join(cable_rows)}

---

## 2. Exact Nonlinear AC DistFlow & Zwolle `ZLH ↔ ZLF` Reconfiguration Benchmark

Linearized "DC" or lossless power-flow approximations ignore reactive voltage drop and quadratic $I^2R$ cable heating—precisely the physical quantities that bind on heavily loaded `10 kV` feeders! Our solver implements the **exact nonlinear Farivar–Low radial AC Branch-Flow (`DistFlow`) backward/forward sweep** (`solve_radial_distflow()`) with **per-tree nominal voltage impedance normalization** $Z_{{\text{{base}},r}} = V_{{\text{{nom}},r}}^2 / S_{{\text{{base}}}}$:

$$P_{{ij}} = p_j + \sum_{{k \in \mathcal{{C}}(j)}} P_{{jk}} + r_{{ij}}\,\ell_{{ij}}, \qquad Q_{{ij}} = q_j + \sum_{{k \in \mathcal{{C}}(j)}} Q_{{jk}} + x_{{ij}}\,\ell_{{ij}}$$

$$v_j = v_i - 2(r_{{ij}} P_{{ij}} + x_{{ij}} Q_{{ij}}) + (r_{{ij}}^2 + x_{{ij}}^2)\,\ell_{{ij}}, \qquad \ell_{{ij}} = \frac{{P_{{ij}}^2 + Q_{{ij}}^2}}{{v_i}}$$

### Worked Benchmark: Shifting `Netopeningen` Between `Zwolle Hessenweg (ZLH)` & `Zwolle Frankhuis (ZLF)`

Consider the canonical `7.30 km` `10 kV` ring coupling `ZLH` and `ZLF` across five intermediate industrial/urban load buses (`8.50 MW + j2.75 MVAr` total load, `cos φ ≈ 0.95`). Under the historical static *netopening* at `E_TIE_4_5`, `ZLH` carries four heavy *Hessenpoort*/*Voorst* buses (`7.4 MW`), overloading feeder `E_ZLH_1` to **`{base_r.max_cable_loading_pct:.1f}%`** (`{base_r.total_i2r_loss_kw:.1f} kW` $I^2R$ loss; $V_{{\min}} = {base_r.min_voltage_pu:.4f}\text{{ p.u.}}$). Sweeping all six candidate open-switch positions proves that shifting the open point to **`E_RING_2_3`** (transferring `N3` + `N4` = `3.4 MW` onto `ZLF`) drops peak cable loading by **`-45.3 percentage points` to `{opt_r.max_cable_loading_pct:.1f}%`**, cuts $I^2R$ losses by **`-53.4%` (`{opt_r.total_i2r_loss_kw:.1f} kW`)**, and lifts minimum voltage to **`{opt_r.min_voltage_pu:.4f} p.u.`**!

![Figure 18 — Zwolle Hessenweg (ZLH) ↔ Frankhuis (ZLF): 6-Switch Sweep, Voltage & Guardrails](../../assets/figures/fig18_zwolle_zlh_zlf_distflow_benchmark.svg)

| Candidate Open Switch (`u ↔ v`) | Cable Spec (`Length`) | `ZLH` Root Load | `ZLF` Root Load | Peak Cable Loading | Total $I^2R$ Loss | Min Voltage $V_{{\min}}$ | Operational Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
{chr(10).join(sweep_rows)}

> [!WARNING]
> **Mandatory Live-Switching Guardrails (`evaluate_reconfiguration_guardrails()`):** In physical field service, the Euclidean chord between `ZLH` and `ZLF` is `{guard.euclidean_root_chord_km:.2f} km` (`~11.04 km` routed trench), and `ZLF` sits inside TenneT's Red-locked *Zwolle West* `110 kV` pocket (`128.7%` peak utilization) with an inter-pocket phase shift $\Delta\delta \approx 4.2^\circ$. Consequently, automated `SCADA/FLISR` load transfer is permitted **only** when: (1) upstream TenneT pocket headroom is cleared (e.g., off-peak or post-upgrade), (2) **`ANSI 25` synchro-check relays** or a **back-to-back `SiC Soft Open Point`** prevent loop circulating surges during make-before-break switching, and (3) post-transfer short-circuit current $I_k''$ remains within `16/20 kA` switchgear ratings.

---

## 3. Quadratic `10 kV → 20 kV` Scaling & Back-to-Back `SiC Soft Open Points (SOP)`

Two medium-voltage hardware strategies complement topological switching:
1. **Upgrading `10 kV` Corridors to `20 kV` (`Z_base`: `10.0 Ω → 40.0 Ω` at `10 MVA` base):** Doubling operating voltage on the same `240 mm² Al XLPE` conductor (`I_max = 410 A`) doubles thermal transfer capacity (`7.10 → 14.20 MVA`) while **cutting per-unit impedance and $I^2R$ thermal losses by exactly `75%` (`4×`)** for any given MW transfer!
2. **Back-to-Back Silicon-Carbide (`SiC`) Soft Open Points (`RND-02`):** Replacing a mechanical *netopening* between adjacent `110/150 kV` TenneT pockets (or mixed `10 kV` / `20 kV` rings like `VVL10`/`VVL20`) with a containerized `5–10 MVA` back-to-back `SiC` voltage-source converter (`98.4%` efficiency) routes exact real-time active power $P_{{\text{{set}}}}$ while providing independent reactive voltage support $\pm Q_1, \pm Q_2$ and **zero fault-current ($I_k''$) contribution** across the isolated DC bus!

![Figure 19 — Quadratic 10 kV → 20 kV Impedance Physics & Back-to-Back SiC Soft Open Points (SOP)](../../assets/figures/fig19_10kv_vs_20kv_and_sic_sop_architecture.svg)

---

## 4. Rescuing `430` Deferred *Buurtaanpak* Streets: LV `RDT`s, Phase Balancers & `NPR 9090` DC

At low voltage (`0.4 kV`), Enexis had to defer roughly **`430` planned *Buurtaanpak* neighborhood cable excavations** in 2025 due to technician shortages. Two rapid, non-excavation power-electronic architectures bridge this civil bottleneck:

- **Drop-In On-Load Regulating Distribution Transformers (`RDT`, `±8–10%`) + 4-Leg `SiC` Active Phase Balancers (`RND-03`):** Swapping the legacy fixed-tap oil transformer inside an existing *compactstation* for an on-load vacuum-tap `RDT` decouples `400 V` street voltage from upstream `10 kV` drops—simultaneously curing `>253 V` summer PV trips and `<207 V` winter heat-pump sags in **a single day of technician work**. Pairing it with a `30–50 kVA` 4-leg shunt phase balancer redistributes single-phase PV/EV load across `L1/L2/L3` and cancels neutral return current ($I_N \to 0$), unlocking **`+75% to +120%` additional LV hosting capacity** without opening sidewalks!
- **Dutch `NPR 9090` Bipolar `±350 V / 700 V` DC Industrial & Logistics Microgrids (`RND-07`):** Interconnecting commercial rooftop PV, buffer `BESS`, and `350–1,000 kW` `MCS` e-truck chargers on a common DC bus behind a single grid-forming Active Front-End (`AFE`) eliminates `3–4` redundant AC/DC conversion stages (`+6–10%` efficiency) and caps fault current on Enexis `MS` bays to `≤1.2 p.u.`.

![Figure 20 — Drop-In RDT + 4-Leg Active Phase Balancers & NPR 9090 ±350/700 V DC Microgrids](../../assets/figures/fig20_lv_rdt_active_balancer_and_dc_microgrid.svg)
"""
    return {
        "vol": "05",
        "stem": SERIES_FILES[4][1],
        "title": "Volume 05: Multi-Voltage Network Physics, AC DistFlow Reconfiguration & Power Electronics",
        "subtitle": "EPSG:28992 Multigraphs, Farivar–Low AC DistFlow (112.8% → 67.5%), 10→20 kV Scaling, SiC SOPs, LV RDTs & DC Microgrids",
        "kpis": [
            ("148,700 km", "5-Tier Enexis Grid"),
            ("112.8%→67.5%", "Zwolle DistFlow Relief"),
            ("-75% I²R Loss", "10 kV → 20 kV Upgrade"),
            ("+75..120% LV", "RDT + 4-Leg Balancer"),
        ],
        "markdown": md,
    }


def build_volume_06() -> Dict[str, Any]:
    tier_blocks: List[str] = []
    for tier_key, heading in [
        ("Deployed at Scale", "## 5. Tier 1 Catalog — 12 Solutions Deployed at Scale (`SOL-01` .. `SOL-12`)"),
        ("In Trial / Pilot", "## 6. Tier 2 Catalog — 12 Active Field Trials & Regulatory Pilots (`TRL-01` .. `TRL-12`)"),
        ("High-Potential R&D Lead", "## 7. Tier 3 Catalog — 9 Quantitative Engineering & Multi-Carrier R&D Leads (`RND-01` .. `RND-09`)"),
    ]:
        items = [s for s in SOLUTIONS_CATALOG if s["tier"] == tier_key]
        rows = []
        for s in items:
            rows.append(
                f"### `{s['id']}` — {s['title']}\n"
                f"- **Domain & Voltage Scope:** `{s['domain']}` • **Active Window:** `{s['date']}`\n"
                f"- **Engineering / Market Mechanism:** {s['mechanism']}\n"
                f"- **Quantified Impact:** {s['quantified_impact']}\n"
                f"- **Target Enexis Bottleneck:** {s['target_bottleneck']}\n"
                f"- **Authoritative Source:** [{s['source_title']}]({s['url']})\n"
            )
        tier_blocks.append(f"{heading}\n\n" + "\n".join(rows))

    intl_rows = [
        f"| **{b['country']}** | `{b['fit_tier']}` | **{b['model_ennl'].replace('|', '\\|')}** | {b['pro_nl_ennl'].replace('|', '\\|')} | {b['verdict_ennl'].replace('|', '\\|')} ([Ref]({b['url']})) |"
        for b in INTERNATIONAL_BENCHMARKS
    ]
    top5_rows = [
        f"| **`#{s['rank']} {s['id']}`** | **`{s['total_score']}/100`** (`{s['scores']['capacity_30']}/{s['scores']['speed_25']}/{s['scores']['cost_20']}/{s['scores']['nl_fit_15']}/{s['scores']['equity_10']}`) | **{s['title_ennl'].replace('|', '\\|')}** | {s['why_ranked_ennl'].replace('|', '\\|')} | {s['nl_rollout_path_ennl'].replace('|', '\\|')} |"
        for s in TOP_5_RANKED_SOLUTIONS
    ]
    nl_score_rows = [
        f"| **`{n['id']}`** | `{n['verdict']}` | **{n['title_ennl'].replace('|', '\\|')}** (`{n['scale_kpi']}`) | {n['lesson_ennl'].replace('|', '\\|')} |"
        for n in NL_TRIED_SCORECARD
    ]

    md = rf"""# Volume 06: Solutions Compendium — International Benchmarks, MCDA Top-5 & 33 Interventions

{nav_header("06", "Regime-Matched Triage, 6-Country Benchmarks, MCDA Top-5 Portfolio, TDTR/Blokstroom, GTO Energy Hubs, GOPACS & All 33 Interventions", "[Congestion & Top-5 (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Main Atlas Tab 06 (`index.html`)](../../index.html) • [3D Twin (`pages/grid_congestion_3d.html`)](../../pages/grid_congestion_3d.html) • [Solutions Doc (`docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`)](../../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md)")}

---

## 1. Strategic Triage Principle: Matching Interventions to Station $H_{{\text{{eq}}}}$ Regimes

Because **`84%` of major joint TenneT–Enexis HV/MS substation expansions commission in `2030–2035+`**, bridging the `2026–2032` scarcity decade requires deploying the right portfolio of **contractual, market, cooperative, power-electronic, and multi-carrier remedies** matched strictly to each substation's physical bottleneck type:

| Bottleneck Regime | Physical Signature (`Bijlage 10.2 / 10.6`) | What Fails (Anti-Pattern) | High-Yield Solution Stack |
| :--- | :--- | :--- | :--- |
| **Switchgear Bay Shortage** (`12` stations) | `Tekort MS velden` (`0 MWh` flex usability) | `GOPACS` redispatch or `TDTR` alone cannot create physical breaker cells | Standardized **Prefab `HS/MS` Skid Bays (`TRL-02`)**, **Cable Pooling (`Art. 3.109`)**, **`GTO` behind existing bays** |
| **Regime A: Needle-Peak** (`H_eq < 50 h/yr`, `18` stn) | Sharp `2–4 h` winter or solar spikes | Spending €20M on standalone copper for `<40 h/yr` | **`TDTR` (`85%` hours, `SOL-05`)**, **`GOPACS IDCONS` (`SOL-04`)**, mild-weather **`IEC 60076-7 DTR` (`SOL-12`)** |
| **Regime B: Diurnal Cyclic** (`50–400 h/yr`, `36` stn) | Daily evening/solar peaks with night valleys | Uncoordinated dynamic-tariff batteries | **Enexis `Blokstroom` (`00:00–06:00`, `SOL-06`)**, **`GTO` Hubs + `4h BESS` (`SOL-07`)**, **`ZonBalans` (`TRL-03`)** |
| **Regime C: Chronic Structural** (`>400 h/yr`, `12` stn = `78.8%` MWh) | Sustained multi-day deficit (`Moerdijk`, `Roosendaal`) | `4-hour` lithium `BESS` saturates on Day 1 and cannot recharge overnight | **`AMvB Spitsstrook` (`N-1` `~1,300 MW`, `SOL-11`)**, **`GOTORK` clawbacks (`SOL-09`)**, **Bivalent Gas/`Hynetwork` $\text{{H}}_2$ (`TRL-07`, `RND-08`)** |

---

## 2. Regulatory & Contractual Remedies Unlocking Trapped Grid Headroom

Four deployed statutory and contractual instruments convert static `24/7` `GTV` reservations into dynamic, high-utilization grid access right now:
1. **ACM Time-Bound Transport Rights (`TDTR`, `SOL-05`):** Guarantees firm capacity for **`≥85%` of annual hours (`≥7,446 h/yr`)** with up to `50–65%` tariff discount (`~9.1 GW` national non-firm contract pipeline).
2. **Enexis `Blokstroom` Night-Valley Contract (`SOL-06`):** Grants firm `GTV` strictly between **`00:00` and `06:00`** with up to **`75%` capacity-tariff discount**—unlocking immediate overnight depot charging for e-trucks, cold-storage blast freezers, and industrial batch autoclaves.
3. **ACM `GOTORK` ("Use-It-Or-Lose-It") & Societal Prioritization (`SOL-09`, `SOL-10`):** Reclaims hoarded industrial `GTV` (*spookcapaciteit*) and reserves an explicit **`~195 MW` Enexis societal priority pool** for hospitals, schools, water boards, and housing grids.
4. **Statutory `AMvB Spitsstrook op het Net` (`SOL-11`):** Allows TenneT and DSOs to temporarily load the redundant `N-1` reserve transformer during peak windows—guarded by automated fast load/battery tripping—unlocking **`~1,300 MW` of immediate national bridge capacity**.

![Figure 21 — Unlocking Trapped Grid Headroom: TDTR, Enexis Blokstroom, GOTORK & AMvB Spitsstrook](../../assets/figures/fig21_flexible_contracts_blokstroom_tdtr_spitsstrook.svg)

---

## 3. Cooperative `GTO` Smart Energy Hubs & `GOPACS` Balance-Neutral Redispatch

On Dutch business parks (*bedrijventerreinen*) and wholesale congestion corridors, two flagship architectures coordinate multi-party flexibility without destabilizing national `50.00 Hz` frequency:

- ***Groepstransportovereenkomst (`GTO`)* Smart Energy Hubs (`SOL-07`):** Multiple neighbouring `>3×80 A` enterprises pool their individual `GTV` allocations into a single collective contractual envelope managed by a real-time Energy Management System (`EMS`), shared `BESS`, and **`MLOEA` (`TRL-08`)** multi-supplier virtual `EAN` sub-allocation. At **Pannenweg II (Nederweert, Station Weert)**—Enexis's first regular `GTO`—**`14` firms fit `1,600 kW` of summed individual peaks inside a `493 kW` collective `GTV` (`3.25×` simultaneity compression, `-69%` grid reservation)**, replicated at **Kempisch Bedrijvenpark Hapert (`18` firms)**, **Hessenpoort Zwolle (`CEURZ`, `14.7 MW` cap)**, and **XL Businesspark Almelo (`7` firms)**, supported by **`€165M` RVO *Energiehubs* + `€62M` *Flex-e*** grants!
- **GOPACS Intraday Congestion Spreads (`IDCONS`, `SOL-04`):** Rather than operating an isolated local flex market that would distort TenneT's national balance, GOPACS links **ETPA** and **EPEX SPOT** continuous intraday orderbooks with `EAN-18` geographic tags. Every downward demand/export bid inside a congested Enexis pocket is simultaneously paired with an equal upward bid outside the pocket ($\Delta \text{{ACE}} = 0.0\text{{ MW}}$), with TSO+DSO topological screening paying only the net congestion spread!

![Figure 22 — GTO Cooperative Smart Energy Hubs & GOPACS Balance-Neutral IDCONS Redispatch](../../assets/figures/fig22_gto_energy_hub_and_gopacs_idcons_architecture.svg)

![Figure 23 — Stratified Solutions Catalog: 12 Deployed at Scale, 12 Field Pilots & 9 R&D Leads](../../assets/figures/fig23_33_solutions_triage_matrix_roadmap.svg)

---

## 4. International Benchmarks (`6` Countries), 12-Intervention NL Scorecard & MCDA Top-5 Portfolio

To synthesize our `33`-intervention catalog with global best practices—mirroring the interactive portfolio simulator in [`pages/grid_congestion_nl.html`](../../pages/grid_congestion_nl.html) and [`docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`](../../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md)—we benchmarked **six international jurisdictions**, scored **`12` remedies already attempted in the Netherlands** (`PROVEN` / `MIXED` / `FAILED`), and ranked the **Top-5 integrated Dutch action packages** across a `100`-point Multi-Criteria Decision Analysis (`MCDA`: Capacity `30` • Speed `25` • Cost `20` • NL Legal/Grid Fit `15` • Societal Equity `10`):

> [!IMPORTANT]
> **Hard Physics Guardrail (`≤52%` Non-Copper Peak Ceiling):** Even if every contractual, tariff, and battery-steering package (`TOP-01` .. `TOP-04`) is deployed simultaneously at `100%` execution, non-copper flexibility physically caps at **`≤52%` peak congestion relief** because **`12` chronic Enexis substations (`H_eq > 400 h/yr`, up to `1,884 h/yr` at `Moerdijk`)** hold **`78.79%`** of all annual MWh energy deficit. Flexibility (`TOP-01` .. `TOP-04`) buys indispensable `2026–2031` survival headroom; modular physical reinforcement + `10 → 20 kV` uprating + `T < -2 °C` hybrid frost cutover (`TOP-05`) remains mandatory to cure baseload scarcity.

![Figure 28 — 6-Country International Benchmarks & 5-Criteria MCDA Top-5 Dutch Solutions Portfolio](../../assets/figures/fig28_international_benchmarks_and_mcda_top5.svg)

### Six International Grid Scarcity Benchmarks & Dutch 2026 *Energiewet* Transferability

| Jurisdiction | NL Fit Tier | Benchmark Mechanism | Key Dutch Advantage (`Pro`) | Recommended NL Adoption Verdict |
| :--- | :---: | :--- | :--- | :--- |
{chr(10).join(intl_rows)}

### 5-Criteria MCDA Top-5 Ranked Solutions Portfolio for the Netherlands (`/100`)

| Rank & ID | Score (`Cap/Spd/Cost/Fit/Eq`) | Integrated Action Package | Why Ranked in Top 5 | Concrete Dutch Rollout Path (`2026–2032`) |
| :--- | :---: | :--- | :--- | :--- |
{chr(10).join(top5_rows)}

### Empirical Scorecard of 12 Interventions Already Attempted in the Netherlands

| ID | Verdict | Dutch Policy / Technical Intervention (`Scale KPI`) | Empirical Lesson Learned (`2022–2026`) |
| :--- | :---: | :--- | :--- |
{chr(10).join(nl_score_rows)}

---

{chr(10).join(tier_blocks)}
"""
    return {
        "vol": "06",
        "stem": SERIES_FILES[5][1],
        "title": "Volume 06: Solutions Compendium — International Benchmarks, MCDA Top-5 & 33 Interventions",
        "subtitle": "6-Country Transferability Audit, MCDA Top-5 Action Portfolio (≤52% Flex Cap), 12 NL Verdicts & All 33 Interventions",
        "kpis": [
            ("TOP-01: 92/100", "Gate-2 + Blokstroom + GOTORK"),
            ("33 + Top-5", "Full Solutions Dossier"),
            ("3.25× Peak Cut", "Pannenweg II GTO Hub"),
            ("≤52% Flex Cap", "Physics Guardrail vs Copper"),
        ],
        "markdown": md,
    }


def build_volume_07() -> Dict[str, Any]:
    full_ledger = AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES
    total_claims = len(full_ledger) + len(CONGESTION_EVIDENCE_LEDGER)

    schema_sections: List[str] = []
    for ds in DATASET_SCHEMAS.values():
        c_rows = [
            f"| `{c['pos']}` | **`{c['name']}`** | `{c['type']}` | {c['unit']} | {c['description']} | {c['validation']} |"
            for c in ds["columns"]
        ]
        schema_sections.append(
            f"""### `{ds['dataset_id']}` — {ds['title']}
- **Canonical File:** `{ds['file_path']}` (`{ds['row_count']} × {ds['column_count']}`) • **CRS:** `{ds['crs']}` • **Ref. Date:** `{ds['reference_date']}`
- **Primary Institutional Source:** [{ds['primary_source']}]({ds['source_url']})

| # | Column Name | Type | Unit / CRS | Engineering Semantics | Automated Gate Rule |
| :---: | :--- | :--- | :--- | :--- | :--- |
{chr(10).join(c_rows)}
"""
        )

    audit_rows = []
    for a in full_ledger:
        claim_c = a["claim"].replace("|", "\\|")
        audit_rows.append(
            f"| `{a['id']}` | **{a['category']}** | {claim_c} | `{a['date']}` | [{a['source_title']}]({a['url']}) |"
        )

    cng_rows = []
    for c in CONGESTION_EVIDENCE_LEDGER:
        claim_c = c["claim"].replace("|", "\\|")
        metric_c = c["metric"].replace("|", "\\|")
        cng_rows.append(
            f"| `{c['id']}` | **{c['category']}** | `{metric_c}` | {claim_c} | `{c['date']}` | [{c['source_title']}]({c['url']}) |"
        )

    gloss_rows = []
    for g in GLOSSARY_TERMS:
        ab = g["abbr"].replace("|", "\\|")
        nl_t = g["nl"].replace("|", "\\|")
        en_t = g["en"].replace("|", "\\|")
        def_s = g.get("def_ennl", g["def"]).replace("|", "\\|")
        gloss_rows.append(f"| **`{ab}`** | `{g['cat']}` | *{nl_t}* | {en_t} | {def_s} |")

    md = rf"""# Volume 07: Data Governance, 7 JSON Schemas (65 Core Columns), {total_claims} Audited Claims & Trilingual Glossary

{nav_header("07", f"4-Layer Open-Data Architecture, 10/20-Regel Privacy, 7 JSON Schemas (65 Core Columns), 12 Quality Gates, {total_claims} Audited Claims & Trilingual Glossary", "[Main Atlas Tabs 05, 07 & 08 (`index.html`)](../../index.html) • [PowerUp Drenthe JSON (`data/powerup_drenthe_hackathon_tracks.json`)](../../data/powerup_drenthe_hackathon_tracks.json) • [Congestion Economics JSON (`data/nl_grid_congestion_economics_and_solutions.json`)](../../data/nl_grid_congestion_economics_and_solutions.json) • [Audit Log (`docs/Adversarial_Audit_and_Revision_Log.md`)](../../docs/Adversarial_Audit_and_Revision_Log.md)")}

---

## 1. Four-Layer Open-Data Fusion, `10/20-Regel` Privacy & 12-Gate Verification

Every number, map polygon, substation coordinate, power-flow benchmark, hackathon work package, and policy claim across all **`7` interactive HTML applications** (`index.html` + `6` standalone `pages/*.html` apps) and this **7-volume reading series (`28` vector SVG plates)** is governed by **deterministic, zero-drift compilation (`python -B scripts/build.py`)** and verified by **12 automated quality gates (`npm run quality:gate`)**:

1. **Statutory Privacy Compliance (`10/20-Regel`):** Under ACM/NBNL open-data rules, individual `EAN-18` customer meter profiles cannot be disclosed if an aggregate contains `<10` connections or if a single enterprise accounts for `>20%` of consumption. Rather than using fabricated or confidential telemetry, this research fuses public **Enexis `IP 2026–2035`** filings, **Kadaster `PDOK` / OpenStreetMap** parcel geometries, **NEa `EU-ETS` / PBL `MIDDEN` / `RVO`** industrial disclosures, **EDSN / ACM / CBS / IBO / Ecorys** macro-statistics, and **PowerUp Drenthe (`DON-regio`)** specifications—reporting explicit uncertainty bands (`est_existing_load_mw_range`) and deducting non-fuel process $\text{{CO}}_2$.
2. **Cryptographic Reproducibility (`ASSET_PROVENANCE.json` & `7` Draft 2020-12 Schemas):** Every canonical dataset, compiled UI bundle, visual monograph, and solver module is hashed with `SHA-256` and validated against **7 JSON Schema Draft 2020-12 contracts** (`schemas/*.schema.json`) across `QG-01` .. `QG-12`.

![Figure 24 — Four-Layer Open-Data Fusion, 10/20-Regel Privacy & 12-Gate Cryptographic Pipeline](../../assets/figures/fig24_4layer_data_lineage_and_12gate_pipeline.svg)

![Figure 25 — 7 JSON Schema Contracts (65 Core Columns), 76 Audited Claims & Trilingual Grid Glossary](../../assets/figures/fig25_audit_sources_and_glossary_taxonomy.svg)

---

## 2. Complete `7` JSON Schema Contracts & `65`-Column Core Data Dictionary

| Schema Contract (`schemas/`) | Validated Canonical Target (`data/` & Root) | Structural Scope |
| :--- | :--- | :--- |
| [`stations-row.schema.json`](../../schemas/stations-row.schema.json) | [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](../../data/enexis_hs_ms_stations_ip2026_matrix.csv) | `119 × 29` HS/MS substations, deficits, flex MWh & OSM/RD coords |
| [`industrial-clusters-row.schema.json`](../../schemas/industrial-clusters-row.schema.json) | [`data/enexis_grootverbruikers_industrial_clusters.csv`](../../data/enexis_grootverbruikers_industrial_clusters.csv) | `20 × 17` industrial clusters, process-$\text{{CO}}_2$ $\psi$ & MW pipeline |
| [`provinces-geojson.schema.json`](../../schemas/provinces-geojson.schema.json) | [`data/nl_provinces_pdok_cbs_2024.json`](../../data/nl_provinces_pdok_cbs_2024.json) | `12` official CBS/Kadaster PDOK provincial polygons (`EPSG:4326`) |
| [`data-lineage.schema.json`](../../schemas/data-lineage.schema.json) | [`data/enexis_v2_data_schema_and_lineage.json`](../../data/enexis_v2_data_schema_and_lineage.json) | `65`-column dictionary, `33` solutions, `19` MS-ring records & lineage |
| [`congestion-economics.schema.json`](../../schemas/congestion-economics.schema.json) | [`data/nl_grid_congestion_economics_and_solutions.json`](../../data/nl_grid_congestion_economics_and_solutions.json) | `€10B–€40B/yr` channels, `6` benchmarks, Top-5 MCDA & `CNG-01..28` |
| [`powerup-drenthe.schema.json`](../../schemas/powerup-drenthe.schema.json) | [`data/powerup_drenthe_hackathon_tracks.json`](../../data/powerup_drenthe_hackathon_tracks.json) | `5` PowerUp Drenthe tracks, `43` Drenthe/OV stations & `DON-01..10` |
| [`asset-provenance.schema.json`](../../schemas/asset-provenance.schema.json) | [`ASSET_PROVENANCE.json`](../../ASSET_PROVENANCE.json) | Cryptographic `SHA-256` manifest & license provenance across suite |

{chr(10).join(schema_sections)}

---

## 3. Master Primary-Source Audit Ledger (`{total_claims}` HTTP-200 Verified Claims)

### 3A. Core Enexis, EDSN, Industrial & Power-Electronics Ledger (`{len(full_ledger)}` Records)

| Audit ID | Domain Category | Verified Quantitative / Statutory Claim | Ref. Date | Authoritative Source |
| :--- | :--- | :--- | :---: | :--- |
{chr(10).join(audit_rows)}

### 3B. National Macroeconomics, Queue Scale & International Benchmark Ledger (`{len(CONGESTION_EVIDENCE_LEDGER)}` Records: `CNG-01` .. `CNG-28`)

| Claim ID | Category | Headline Metric | Verified Quantitative / Statutory Claim | Ref. Date | Authoritative Source |
| :--- | :--- | :--- | :--- | :---: | :--- |
{chr(10).join(cng_rows)}

---

## 4. Complete `{len(GLOSSARY_TERMS)}`-Term Trilingual Dutch & IEEE Power-Systems Glossary (`NL` | `EN` | `EN+NL`)

| Term / Code | Category | Nederlands (`NL`) | International English (`EN`) | Professional Bilingual Definition (`EN+NL` Context) |
| :--- | :--- | :--- | :--- | :--- |
{chr(10).join(gloss_rows)}
"""
    return {
        "vol": "07",
        "stem": SERIES_FILES[6][1],
        "title": f"Volume 07: Data Governance, 7 JSON Schemas, {total_claims} Audited Claims & Trilingual Glossary",
        "subtitle": f"10/20-Regel Privacy, 7 JSON Schemas (65 Core Columns), 12 Quality Gates, {total_claims} Audited Claims & {len(GLOSSARY_TERMS)}-Term Glossary",
        "kpis": [
            ("7 Schemas", "65 Core Data Columns"),
            ("12 / 12 Gates", "QG-01..QG-12 Verified"),
            (f"{total_claims} Claims", "48 Core + 28 Macro/Intl"),
            (f"{len(GLOSSARY_TERMS)} Terms", "NL • EN • EN+NL Lexicon"),
        ],
        "markdown": md,
    }
