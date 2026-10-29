"""
Structured Markdown Content Generators for Volumes 01–04 of the 7-Volume
Enexis & Dutch Grid Congestion Visual Reading Series (`reading_series_vol1_to_4.py`).
"""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

from congestion_economics_data import (
    ECONOMIC_DAMAGE_CHANNELS,
    REGIONAL_DAMAGE_PROFILES,
)
from enexis_graph_topology_pipeline import (
    audit_industrial_clusters_triangulation,
    simulate_iec60076_dunkelflaute_aging,
)
from html_demo_assets import PROVINCE_SUMMARIES
from html_energy_market_assets import (
    CONTRACT_MODALITY_SHARE,
    DSO_MARKET_SHARE,
    EDSN_PLATFORMS,
    GENERATION_MIX_2025,
    MARKET_ENTITIES,
    PRODUCER_FLEET_SHARE,
    SUPPLIER_MARKET_SHARE,
)
from powerup_drenthe_assets import (
    BASELINE_RECONCILIATION,
    CHALLENGE_TRACKS,
    DON_WORK_PACKAGES,
)
from visual_atlas_maps import PROVINCE_LOCK_META, load_spatial_datasets

SERIES_FILES = [
    ("01", "01_Problem_Description_and_National_Grid_Scarcity", "Problem Description, €25B/yr Economics & National Scarcity"),
    ("02", "02_Dutch_Energy_Market_EDSN_and_Sector_Architecture", "Dutch Energy Industry, Market Unbundling & EDSN Spine"),
    ("03", "03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations", "Regional GIS Atlas, PowerUp Drenthe DON-Regio & 119 Substations"),
    ("04", "04_Root_Causes_Industrial_Electrification_and_Dunkelflaute", "Root Causes: Industry, Dunkelflaute & Post-Saldering Herding"),
    ("05", "05_Network_Topology_AC_DistFlow_and_Power_Electronics", "Multi-Voltage Topology, AC DistFlow & Power Electronics"),
    ("06", "06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS", "Solutions Compendium: Benchmarks, MCDA Top-5 & 33 Interventions"),
    ("07", "07_Data_Governance_65_Column_Schema_Audit_and_Glossary", "Data Governance, 7 JSON Schemas, 76 Audited Claims & Glossary"),
]


def nav_header(vol_num: str, subtitle: str, html_links: str) -> str:
    idx = int(vol_num) - 1
    prev_part = (
        f"[← Vol {SERIES_FILES[idx - 1][0]}](./{SERIES_FILES[idx - 1][1]}.md)"
        if idx > 0
        else "Series Start"
    )
    next_part = (
        f"[Vol {SERIES_FILES[idx + 1][0]} →](./{SERIES_FILES[idx + 1][1]}.md)"
        if idx < len(SERIES_FILES) - 1
        else "Series Complete"
    )
    cur_stem = SERIES_FILES[idx][1]
    return (
        f"> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume {vol_num} of 07)**  \n"
        f"> **Scope:** {subtitle}  \n"
        f"> **Matching Print Edition:** [`{cur_stem}.pdf`](./{cur_stem}.pdf) • **Interactive Companions:** {html_links}  \n"
        f"> **Series Navigation:** {prev_part} | [README Index](../../README.md) | {next_part}\n"
    )


def build_volume_01() -> Dict[str, Any]:
    _, stations, _ = load_spatial_datasets()
    def_26_a = sum(float(r["deficit_1st_yr_km_afname_mw"]) for r in stations if r["first_year_km_afname"] == "2026")
    def_35_a = sum(float(r["deficit_2035_km_afname_mw"]) for r in stations)
    def_26_o = sum(float(r["deficit_1st_yr_km_opwek_mw"]) for r in stations if r["first_year_km_opwek"] == "2026")
    def_35_o = sum(float(r["deficit_2035_km_opwek_mw"]) for r in stations)
    flex_26 = sum(int(r["flex_need_2026_afname_mwh"]) + int(r["flex_need_2026_opwek_mwh"]) for r in stations)

    prov_rows = []
    for pname, meta in sorted(PROVINCE_LOCK_META.items(), key=lambda kv: (-kv[1]["afname_pct"], -kv[1]["opwek_pct"])):
        enx_tag = "**Yes (Enexis)**" if pname in {"Groningen", "Drenthe", "Overijssel", "Noord-Brabant", "Limburg"} else "No"
        prov_rows.append(
            f"| **{pname}** | {meta['dso']} | {enx_tag} | `{meta['afname_pct']:.1f}%` | `{meta['opwek_pct']:.1f}%` |"
        )

    chan_rows = [
        f"| **`{c['id']}`** • **{c['label_ennl'].replace('|', '\\|')}** | `{c['share_pct']:.0f}%` | **`{c['eur_bn_range']}`** | {c['detail_ennl'].replace('|', '\\|')} |"
        for c in ECONOMIC_DAMAGE_CHANNELS
    ]
    reg_dmg_rows = [
        f"| **{r['region'].replace('|', '\\|')}** | `{r['operators']}` | `{r['pc6_lock_summary']}` | `{r['headline_metric']}` | {r['damage_drivers_ennl'].replace('|', '\\|')} |"
        for r in REGIONAL_DAMAGE_PROFILES
    ]

    md = rf"""# Volume 01: Problem Description, Stakeholder Impact & National Grid Scarcity Anatomy

{nav_header("01", "Physical & Contractual Anatomy of Dutch Grid Congestion, €10B–€40B/yr Welfare Economics, 75.98 GW Queue & 4-Quadrant PC6 Census", "[Starting Portal (`pages/start.html`)](../../pages/start.html) • [Cost & Scale Bento (`pages/congestion_scale_dashboard.html`)](../../pages/congestion_scale_dashboard.html) • [Congestion & Top-5 (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [3D Twin (`pages/grid_congestion_3d.html`)](../../pages/grid_congestion_3d.html) • [Main Atlas (`index.html`)](../../index.html)")}

---

## 1. Executive Summary: Why a 99.996%-Reliable Grid Hit a Structural Wall

The Netherlands operates one of the most reliable underground electricity networks in the world, historically achieving **>99.996% supply availability** (`<22 minutes` annual outage duration per customer). Yet between 2019 and 2026, Dutch electricity infrastructure transitioned from abundant passive headroom into acute, nationwide **transport scarcity (*netcongestie*)**.

Grid congestion is **not** a shortage of annual electricity generation—in 2025, Dutch power generation reached an all-time record of **`132.0 TWh`**, with wind and solar supplying **`45.0%`** (`59.4 TWh`; `>50%` total renewables). Rather, *netcongestie* is a **spatial, thermal, voltage, and contractual bottleneck** inside the transformers, switchgear bays, and underground cables that transport power at simultaneous peak moments:

- **National Postcode Scarcity (`462,940` PC6 Zones):** Combining upstream **TenneT** high-voltage scarcity with regional distribution (*Regionale Netbeheerder*, `RNB`) limits, **`93.96%` (`434,989` PC6 postcodes)** of the Netherlands is effectively locked or restricted for new large-user demand (*afname*), and **`72.14%` (`333,944` PC6 postcodes)** is locked for new renewable feed-in (*opwek*).
- **Enexis Netbeheer Footprint (`5` Provinces, `119` HS/MS Records):** Across Groningen, Drenthe, Overijssel, Noord-Brabant, and Limburg (`2.99 million` electricity connections; `148,700 km` network), Enexis's *Definitief Investeringsplan 2026–2035* documents a **`{def_26_a:,.1f} MW`** immediate 2026 *afname* deficit expanding to **`{def_35_a:,.1f} MW`** by 2035, alongside a **`{def_26_o:,.1f} MW` → `{def_35_o:,.1f} MW`** *opwek* deficit and **`{flex_26:,} MWh`** of annual congestion-management flexibility needed in 2026 alone.
- **Human & Economic Queue:** Across all Dutch grid operators, **`11,128` commercial, industrial, and utility *grootverbruik* (`>3×80 A`) requests** and **`>200,000` *kleinverbruik* (`≤3×80 A`) connection/upgrade applications** sit in queues—delaying **`>85,000` new homes**, municipal schools, SME business-park expansions, e-truck charging hubs, and industrial decarbonization projects.

> [!IMPORTANT]
> **Core Takeaway — Physical Peaks vs. Contractual Reservations:** Dutch grid congestion arises from two compounding layers: (1) **physical simultaneity (*gelijktijdigheid*)** during sunny midday hours (`13:00` solar reverse flow) and freezing winter evenings (`18:30` *Dunkelflaute* heat-pump + EV + industrial load), and (2) **contractual *spookcapaciteit***, where operators must legally reserve `100%` of every large customer's contracted transport capacity (*Gecontracteerd Transportvermogen*, `GTV`) simultaneously, locking substations even when physical SCADA meters average `55–65%` load.

![Figure 01 — Official 12-Province Netherlands Scarcity, TenneT 380 kV Backbone & Enexis Footprint](../../assets/figures/fig01_nl_12_provinces_scarcity_and_380kv_map.svg)

---

## 2. Physical & Institutional Cross-Section of a Congested Regional Grid Pocket

To understand how a national `380 kV` bottleneck translates into a waiting list for a local bakery, housing estate, or solar park—the exact system simulated in [`pages/grid_congestion_3d.html`](../../pages/grid_congestion_3d.html)—electricity must traverse four coupled physical tiers:

1. **Tier 1 — TenneT Extra-High & High Voltage (`380 / 220 / 150 / 110 kV`):** The national meshed transmission backbone (`271` TenneT assessment areas). When `150 kV` southern rings (Brabant/Limburg) or `110 kV` northern pockets (Groningen/Drenthe/Overijssel) reach `N-1` thermal limits, TenneT declares **`Fase 2 met CM`**, freezing firm capacity allocations to every downstream regional substation.
2. **Tier 2 — Primary `HS/MS` *Verdeelstations* (`119` Enexis Records across `118` Switchyards):** Step-down power transformers (`40–100 MVA`, operated under `N-1` redundancy so if one transformer trips, the parallel unit carries `100%` of peak load without thermal damage) and `10 kV` / `20 kV` switchgear rails. Notably, **`12` Enexis stations** suffer from **`Tekort MS velden`**—a physical shortage of indoor circuit-breaker bays where even zero-MW connections cannot be wired in until civil building extensions complete.
3. **Tier 3 — Medium-Voltage `10 / 20 kV` Underground Rings (`MS-T` & `MS-D`):** Cross-linked polyethylene (`XLPE`) and legacy paper-insulated (`PILC`) aluminum cables (`150–630 mm²`) built as physical loops for fault restoration, but operated **strictly radially** via normally open switches (*netopeningen*) to preserve overcurrent relay coordination. Roughly **`~18,000` Enexis *grootverbruikers* (`>3×80 A`)** connect directly here.
4. **Tier 4 — `MS/LS` *Wijktransformatorstations* (`54,200+`) & `0.4 kV` Low-Voltage Streets:** Neighborhood `250–630 kVA` oil-immersed transformers feeding `2.99 million` homes and small shops. Here scarcity manifests as **voltage excursions** outside the statutory `230 V ±10%` (`207 V – 253 V`, `NEN-EN 50160`) envelope and phase-unbalance neutral currents.

![Figure 02 — Physical Cross-Section of a Congested Dutch Grid Pocket & Six Blocked Stakeholder Groups](../../assets/figures/fig02_regional_grid_pocket_cutaway_infographic.svg)

### Six Real-World Stakeholder Archetypes Caught in Scarcity

| Stakeholder Group | Connection Tier | Primary Bottleneck Encountered | Operational / Regulatory Consequence |
| :--- | :--- | :--- | :--- |
| **1. Residential Housing & Construction** | `0.4 kV` (`≤3×80 A`) + `MS/LS` *wijkstation* | Shortage of new neighborhood transformers & `>3×80 A` tower-crane *bouwaansluitingen*; `~430` deferred *Buurtaanpak* streets | Risk of delaying **>85,000 homes/yr** unless developers use battery-buffered construction skids and low-simultaneity heat-pump designs (`~1.0–1.5 kW` diversified peak). |
| **2. Schools, Hospitals, Water & Defense** | `0.4 kV` / `10 kV` (`>3×80 A`) | Blocked behind commercial FIFO *grootverbruik* queues on `Fase 2/3` stations | Eligible since **1 Oct 2024** for ACM **Societal Prioritization (*Maatschappelijk Prioriteren*)** (`~195 MW` Enexis priority pool across `veiligheid`, `basisbehoeften`, `leefbaarheid`). |
| **3. SME Business Parks (*Bedrijventerreinen*)** | `10 / 20 kV` (`>3×80 A`) | Hard `GTV` caps blocking cold-stores, bakeries, CNC metalworks, and delivery-van chargers | Primary candidates for **Group Transport Agreements (`GTO` *Smart Energy Hubs*)**, pooling non-coincident peaks behind a shared `EMS` + `BESS` (`3.25×` compression at *Pannenweg II*). |
| **4. Heavy Industry & Chemical Clusters** | `10–380 kV` & Private `GDS` | `+9,640 MW` planned e-boilers/furnaces/electrolyzers vs. `2030–2035` TenneT `IBN` horizon | Stalled electrification FIDs alongside high European electricity/grid costs; contributed to 2024–2026 restructuring (*Chemelot*, *Delfzijl*, *Enschede*). |
| **5. E-Logistics & Zero-Emission Freight** | `10 / 20 kV` (`1–10 MVA`) | Urban zero-emission (`ZE`) zones require `350–1,000 kW` `MCS` truck chargers on locked stations | Viable via **Enexis `Blokstroom`** (`00:00–06:00` night window, `75%` tariff discount), **NPR 9090 DC microgrids**, and RVO `SPRILA`-co-funded buffer batteries. |
| **6. Solar Parks, Wind & PV Prosumers** | `0.4 kV` (`1.24M` rooftops) & `10/20 kV` | `98.6%` of Enexis area locked for *opwek*; LV street voltage trips inverters at **`>253.0 V`** | Utility PV uses **`ZonBalans`** (`<30%` export cap sacrifices only `3–6%` annual kWh) or *Energiewet* `Art. 3.109` **Cable Pooling**; prosumers face **1 Jan 2027** *saldering* repeal. |

---

## 3. Diurnal Duck-Curve Physics & The Contracted *GTV* ("Ghost Capacity") Paradox

A frequent question from policymakers and executives is: *"If SCADA telemetry shows a substation transformer averaging 55–64% loading across the year, why is the station declared 100% full (`Fase 2` / `Fase 3`)?"* Figure 03 illustrates the two distinct mechanisms responsible:

1. **Extreme Bidirectional Coincidence (*Gelijktijdigheid*):**
   - **Pre-2018 Passive Grid (`~48%` Peak):** Households drew `~1.0–1.2 kW` diversified evening load (`ketel` gas heating, no EVs, minimal PV).
   - **Summer `13:00` Solar Tsunami (`-129%` Reverse Flow):** Every solar park (*zonneweide*) and `1.24 million` Enexis rooftop PV installations reach solar noon simultaneously (`coincidence ≈ 0.85–1.00`) while daytime residential load is minimal, driving reverse power up `MS/HS` transformers and pushing LV street voltages past **`253 V`**.
   - **Winter `18:30` *Dunkelflaute* Crunch (`+138%` Forward Overload):** During a `-10 °C` windless freeze (`0%` solar, minimal wind), heat-pump `COP` drops while resistive backup heaters (*bijstook*), commuter `11 kW` EV chargers, induction cooking, and industrial e-boilers coincide—exceeding `N-1` transformer limits and sagging LV terminal voltages below **`207 V`**.
2. **Contractual *Spookcapaciteit* (`105%` `GTV` Lock at `64%` Physical Load):**
   - Under traditional Dutch grid codes, every *grootverbruiker* (`>3×80 A`) holds an unconditional, `24/7` firm transport right (**`GTV`** in `kW` or `MW`). Because the grid operator is legally required to honour `100%` of all contracted `GTV`s simultaneously without violating `N-1` security, once $\sum \text{{GTV}}_i \ge C_{{\text{{firm}}}}$, **zero firm MW remain**—even if individual firms only hit their contracted peak `20 hours/year` or hoard unused headroom for future expansion!

![Figure 03 — Bidirectional Duck-Curve Overloads (+138% / -129%) & The Contracted GTV Paradox](../../assets/figures/fig03_diurnal_duck_curve_and_ghost_gtv_chart.svg)

---

## 4. National 4-Quadrant Postcode Census (`462,940` PC6) & All Seven Operators

Evaluating local DSO maps in isolation severely understates national scarcity because distribution grids sit electrically downstream of TenneT's `110–380 kV` network. Cross-tabulating TenneT and regional DSO status across all **`462,940` Dutch 6-character postcodes (`PC6`)** reveals four distinct structural quadrants for demand (*afname*):

- **Quadrant 1 — TSO × DSO Double Lock (`47.30%` / `218,981` PC6):** Both upstream TenneT transmission AND local regional distribution are in scarcity. Reinforcing only the local Enexis/Liander/Stedin substation unlocks **zero firm MW** until TenneT commissions its upstream `110/150/380 kV` project.
- **Quadrant 2 — Upstream TSO-Only Lock (`32.56%` / `150,746` PC6):** Local DSO cables and transformers have physical headroom—exemplified by **`82 of Enexis's 83` locally `Fase 0` stations**—yet firm customer *afname* requests are blocked by upstream TenneT `Fase 2 met CM`.
- **Quadrant 3 — Pure Local DSO Lock (`14.10%` / `65,262` PC6):** Upstream TenneT has capacity, but local `HS/MS` transformers, `10/20 kV` feeders, or switchgear bays (`Tekort MS velden`) are exhausted (e.g., Enexis `Weiwerd`, `Best`, and `Hapert*` before October 2026 relief).
- **Quadrant 4 — Open / Conditional (`6.04%` / `27,951` PC6):** Remaining connectable zones, notably including **Westland Infra** (`0.0%` *afname* lock because dense greenhouse gas-CHP *warmtekrachtkoppeling* `WKK` engines generate local electricity on-site, creating `87.7%` *opwek* export congestion instead!).

![Figure 04 — Four-Quadrant TSO × DSO Scarcity Lock & All Seven Dutch Grid Operators Compared](../../assets/figures/fig04_4quadrant_pc6_lock_and_7operators.svg)

### National 12-Province Effective Scarcity Matrix

| Province | Primary Regional DSO(s) (*RNB*) | Enexis Concession | Effective *Afname* Lock (`% PC6`) | Effective *Opwek* Lock (`% PC6`) |
| :--- | :--- | :---: | :---: | :---: |
{chr(10).join(prov_rows)}

---

## 5. Enexis *Investeringsplan 2026–2035*, Financial Trap & Commissioning Cliff

To break physical scarcity, Enexis Netbeheer scaled gross annual grid investments past **`€1.67 billion/yr`** in 2025, committing **`€6.91 billion` for `2026–2028`** and **`>€22 billion` across `2026–2035`** (`130` major `HS/MS` expansions, `42` brand-new primary stations, `~14,000–18,000 km` of new medium/low-voltage cable, and thousands of modular *wijktransformatorstations*).

However, Enexis's *Investeringsplan 2026–2035* highlights two binding macro-constraints that prevent physical construction alone from clearing queues before **2030–2035**:

1. **The Execution & Permitting Gap (*Maakbaarheidsgat*):** Spatial-planning procedures (*Omgevingswet* land acquisition and nitrogen/ecological permits take `4–6 years` before a spade hits the ground), shortage of certified HV/MV commissioning engineers (~`2,200+` FTE gap nationally), and global transformer lead times mean **`84%` of major joint TenneT–Enexis station reinforcements have target commissioning (*Inbedrijfname*, `IBN`) dates in `2030–2035+`** (`only 16%` complete in `2026–2029`).
2. **The Public Equity & Credit-Rating Trap (`Eigen Vermogen` Constraint):** Because ACM tariff regulation recovers depreciation over `40 years` while CAPEX is spent upfront, Enexis's `Koersvaste Middenweg` plan requires repeated equity injections (`reverse convertible` shareholder loans & public capital) from its provincial and municipal owners to preserve a statutory `A`-grade credit rating. Without public equity or higher ACM `WACC` cash-flow allowances, DSOs hit hard balance-sheet borrowing ceilings mid-transition.

---

## 6. Macroeconomic Welfare Cost (`€10B–€40B/yr`), `75.98 GW` Queue & Regional Damage Synthesis

Synthesizing independent macroeconomic impact studies from **Ecorys** (`€10B–€40B/yr` societal welfare loss; `€2,500–€3,500/MWh` unserved/mitigated commercial load cost), **TNO / CE Delft**, **CPB**, and the Dutch interdepartmental **IBO *Netcongestie* (`€195–206B` cumulative 2040 system grid expenditure; `€8B–€30B/yr` fast-build welfare dividend)**—visualized interactively in [`pages/congestion_scale_dashboard.html`](../../pages/congestion_scale_dashboard.html) and [`pages/grid_congestion_nl.html`](../../pages/grid_congestion_nl.html)—quantifies the national cost of inaction:

- **Central Macroeconomic Drag (`€25.0B/yr` Midpoint = `~2.2%` of Dutch GDP):** Equivalent to **`~€2,976` per Dutch household per year** (`~€68.5M/day`) across deferred high-productivity industrial Gross Value Added, **`>180,000` delayed Dutch homes** (`>85,000` in Enexis's `5` provinces, plus the historic **1 July 2026 Greater Utrecht `FGU` *kleinverbruik* connection pause**), **`584` negative EPEX wholesale hours** (`2025`), and diesel-generator / fossil-boiler lock-in.
- **Gross vs. De-Duplicated National Queue (`75.98 GW` Gross → `~12–16 GW` Net Physical Demand):** In H1-2026 (`LAN` / `NBNL` / `TenneT` telemetry), national connection queues reached **`44.19 GW` *afname*** (`34.20 GW` TenneT EHV/HV + `9.99 GW` across `15,106` regional DSO requests) plus **`31.79 GW` *invoeding*** (`26.10 GW` TenneT + `5.69 GW` regional DSO) = **`75.98 GW` gross** (`3.86×` the Netherlands' `19.7 GW` simultaneous peak load!). Crucially, purging `>87%` speculative standalone `BESS` queue duplication (`>70 GW` applied vs. `8.6 GW` 2030 system storage need) and multi-site shopping yields **`~12–16 GW` of genuine net physical demand backlog**.

![Figure 26 — €10B–€40B/yr Macroeconomic Welfare Cost Channels & 75.98 GW National Queue De-Duplication](../../assets/figures/fig26_nl_congestion_cost_25b_and_76gw_scale.svg)

### Four Macroeconomic Welfare Damage Channels (`€10B–€40B / yr`)

| Channel & Mechanism | Share | Annual Cost Band | Audited Empirical Scope (`Ecorys` / `IBO` / `NBNL` / `CBS`) |
| :--- | :---: | :---: | :--- |
{chr(10).join(chan_rows)}

### Six Regional Dutch Grid Scarcity & Economic Exposure Profiles

| Regional Corridor | Grid Operators | Postcode Scarcity | Headline Queue / Stress Metric | Primary Physical & Economic Damage Drivers |
| :--- | :--- | :--- | :--- | :--- |
{chr(10).join(reg_dmg_rows)}

> [!TIP]
> **Reading Roadmap Across Volumes 02–07:** Having established *what* grid congestion is, *who* it affects, and its `€10B–€40B/yr` macroeconomic cost, **Volume 02** explains how the Dutch electricity market and **EDSN** clearinghouse operate; **Volume 03** maps all `119` Enexis substations plus the **PowerUp Drenthe 2026 *DON-Regio* smart prioritization case study**; **Volume 04** quantifies industrial, *Dunkelflaute*, and battery-herding root causes; **Volume 05** derives the multi-voltage graph and **AC DistFlow** switching physics; **Volume 06** benchmarks `6` peer countries, ranks the **MCDA Top-5 portfolio**, and catalogs all **`33` interventions**; and **Volume 07** documents the `7` JSON schemas (`65` core columns), `76` audited primary-source claims, and `112`-term trilingual glossary.
"""
    return {
        "vol": "01",
        "stem": SERIES_FILES[0][1],
        "title": "Volume 01: Problem Description, Stakeholder Impact & National Grid Scarcity Anatomy",
        "subtitle": "Physical & Contractual Anatomy, €10B–€40B/yr Welfare Economics, 75.98 GW Queue & 4-Quadrant PC6 Census",
        "kpis": [
            ("€10B–€40B/yr", "NL Macro Welfare Cost"),
            ("93.96% PC6", "National Afname Lock"),
            ("75.98 GW", "Gross Queue (12–16 Net)"),
            ("84% >= 2030", "IBN Commissioning Cliff"),
        ],
        "markdown": md,
    }


def build_volume_02() -> Dict[str, Any]:
    edsn_rows = [
        f"| **`{m['code']}`** | **{m['title_ennl']}** | `{m['badge']}` | {m['body_ennl']} |"
        for m in EDSN_PLATFORMS
    ]
    sup_rows = [
        f"| **{s['name']}** | {s['brands']} | `{s['share_pct']:.1f}%` | {s['customers_est']} | {s['hq_owner']} |"
        for s in SUPPLIER_MARKET_SHARE
    ]
    gen_rows = [
        f"| **{g['source_ennl']}** | `{g['twh']:.1f} TWh` | `{g['share_pct']:.1f}%` | *{g['source_nl']}* |"
        for g in GENERATION_MIX_2025
    ]
    ent_rows = [
        f"| **{e['name']}** | `{e['role']}` | {e['ownership']} | `{e['share_metric']}` | {e['congestion_role']} ([Portal]({e['url']})) |"
        for e in MARKET_ENTITIES
    ]

    md = rf"""# Volume 02: The Dutch Energy Industry, Market Unbundling & EDSN Digital Spine

{nav_header("02", "Statutory Unbundling (Wet VET & 2026 Energiewet), EDSN / MFFBAS Clearinghouse, Allocatie 2.0, Market Shares & 24-Entity Directory", "[Standalone Market Guide (`pages/energy_market_nl.html`)](../../pages/energy_market_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Main Atlas Tab 09 (`index.html`)](../../index.html) • [JSON Dataset (`data/nl_energy_market_and_edsn.json`)](../../data/nl_energy_market_and_edsn.json)")}

---

## 1. Statutory Unbundling: *Splitsingswet* (2006) & The 1 January 2026 *Energiewet*

Effective congestion mitigation in the Netherlands is impossible without understanding the legal boundary between **regulated public grid infrastructure** and **competitive commercial energy markets**. Under the Dutch *Wet onafhankelijk netbeheer* (*Splitsingswet*, 2006) and the unified **Dutch Energy Act (*Energiewet*)**—which entered into force on **1 January 2026**, replacing both the *Elektriciteitswet 1998* and *Gaswet 2000*—no grid operator may generate, trade, or supply electricity or gas, nor belong to a commercial holding group that does.

The **1 January 2026 *Energiewet*** modernized four pillars directly relevant to grid congestion:
1. **Broadened Cable Pooling (*Energiedelen op één aansluiting*, `Art. 3.109`):** No longer restricted solely to wind + solar parks; industrial enterprises, solar parks, batteries, and commercial neighbours (`≥100 kVA`) can now legally share a single physical connection and `GTV` envelope.
2. **Codified Data & Digital Clearinghouse Governance (*Gegevensuitwisseling*):** Elevates data exchange, smart-meter privacy, automated `Contract Einde Register (CER)` switching, and decentralized asset registration to statutory duties executed via **EDSN** and **MFFBAS**.
3. **Active Customer, Aggregator (`CSP`) & Sub-Metering Rights (`MLOEA`):** Grants households and businesses an explicit legal right to contract an independent aggregator/flexibility provider alongside their primary retail supplier on a single physical connection.
4. **Flexible & Non-Firm Access Instruments:** Embeds time-bound (`TDTR`), group (`GTO`), and congestion-management obligations directly into primary legislation overseen by the **Authority for Consumers & Markets (`ACM`)**.

![Figure 05 — Geography of the Six Dutch Regional DSOs (RNBs), Net-op-Net Enclaves & Industrial GDS](../../assets/figures/fig05_nl_dso_concession_geography_map.svg)

---

## 2. Physical 50 Hz Infrastructure vs. Commercial Wholesale & Retail Value Chain

As depicted in Figure 06, every kilowatt-hour consumed in the Netherlands travels simultaneously along two decoupled pathways:

- **Pathway A — Regulated Physical Delivery (`50.00 Hz` Monopolies):**
  - **TenneT Holding B.V. (`100%` Ministry of Finance):** Operates onshore `110 / 150 / 220 / 380 kV` grids (`271` areas), cross-border interconnectors (`NorNed`, `COBRAcable`, `BritNed`, DE/BE ties), and the `2 GW` HVDC offshore *Net op Zee* grid, maintaining real-time `50.00 Hz` Area Control Error (`ACE`) via `FCR`, `aFRR`, and `mFRR` reserves.
  - **Six Regional DSOs (`100%` Provincial & Municipal Shareholders):** **Liander (`37.6%`)**, **Enexis Netbeheer (`33.6%`)**, **Stedin (`26.4%`)**, **Westland Infra (`0.8%`)**, **Coteq Netbeheer (`0.7%`)**, and **N.V. RENDO (`0.5%`, `~42,000` electricity connections across South Drenthe & North Overijssel)** operate `0.4–50 kV` networks. Crucially, `Coteq` (Almelo/Oldenzaal/Goor) and `RENDO` (Hoogeveen/Steenwijk) operate **embedded *net-op-net* enclaves** electrically fed through Enexis `HS/MS` switchyards—forming the institutional core of the *Drents Overijsselse Netversterking (`DON-regio`)* modeled in [`pages/powerup_drenthe.html`](../../pages/powerup_drenthe.html)!
- **Pathway B — Liberalized Commercial Trading, `BRP` Balancing & Retail Billing:**
  - **Wholesale Markets:** Multi-year forwards clear on **ICE Endex** (Amsterdam); Day-Ahead (`SDAC`) and continuous `15-minute` Intraday (`SIDC`) orderbooks clear on **EPEX SPOT** and **ETPA**.
  - **Balance Responsible Parties (*Programmaverantwoordelijken*, `BRP` / `PV`):** Every `EAN-18` connection is assigned to an accredited `BRP` that submits daily `15-minute` *E-programma's* (`PTU`s) to TenneT. Deviations settle at TenneT's single/dual imbalance price (*onbalansprijs*, which can swing from `-€500` to `>+€1,800/MWh`).
  - **Retail Suppliers (*Energieleveranciers*) & `CSP`s:** Roughly `58` ACM-licensed suppliers bill households and SMEs, while **Congestion Service Providers (`CSP`s)** bid flexible industrial/battery MW onto **GOPACS**.

![Figure 06 — Statutory Ownership Unbundling: Physical 50 Hz Grid vs. Commercial Wholesale & Retail](../../assets/figures/fig06_dutch_energy_value_chain_architecture.svg)

### Structural Split: *Kleinverbruik* (`≤ 3×80 A`) vs. *Grootverbruik* (`> 3×80 A`)

| Structural Dimension | *Kleinverbruik* (`KV`, `≤ 3×80 A` at `230/400 V`) | *Grootverbruik* (`GV`, `> 3×80 A` — `MS` & `HS`) |
| :--- | :--- | :--- |
| **Connection Count** | `~8.75 million` households, shops & small offices | `~180,000` utility, SME, industrial & PV/wind sites (`~18,000` in Enexis) |
| **Invoicing Model** | ***Leveranciersmodel***: 1 unified bill from retail supplier (passes through DSO fixed capacitive tariff) | **Split Billing**: direct `GTV` transport contract with Enexis/DSO + separate B2B supply/spot contract |
| **Tariff Basis (2026 → 2028/29)** | Flat annual connection/fuse tier (`3×25 A` vs `3×35 A`); ACM **ToU bands arrive 2028** | Contracted `kW_contracted` (`GTV`) + peak `kW_max/month`; ACM **amortization/ToU reform 2029** |
| **Metering Regime** | DSO smart meter read via EDSN **`P4`** (`D+1`) or local user **`P1`** port (`1 s` real-time) | Mandatory ACM-certified ***Meetverantwoordelijke* (`MV`)** (*Kenter*, *Fudura*, *TUMS*) |
| **Congestion Queue Exposure** | Exempt from individual `Fase 2` `GTV` queues; residential *saldering* ends **1 Jan 2027** | Subject to `Fase 2/3` transport queues, `TDTR`, `Blokstroom`, `GTO`, `GOTORK` & `≥1 MW` GOPACS duty |

---

## 3. Deep Dive: EDSN (*Energie Data Services Nederland*) & MFFBAS Spine

Operated jointly (`100%` owned) by TenneT, Gasunie Transport Services (`GTS`), and the six regional DSOs, **EDSN** and the **MFFBAS (*Marktfacilitair Forum / Basissysteem*)** governance body run the central digital nervous system of the Dutch energy transition across **`>16.4 million` active electricity and gas connections** (`18.3M` registered `EAN-18` master records).

![Figure 07 — EDSN & MFFBAS Clearinghouse Architecture: C-AR, Allocatie 2.0 (cSMA), MLOEA & GOPACS](../../assets/figures/fig07_edsn_mffbas_allocatie20_spine.svg)

### Six Core EDSN & MFFBAS Platforms Enabling Flexibility

| Platform Code | Official System Name | Operational Scale | Engineering & Market Role in Congestion Mitigation |
| :--- | :--- | :--- | :--- |
{chr(10).join(edsn_rows)}

> [!NOTE]
> **Why 1 May 2026 (`Allocatie 2.0` / `cSMA`) Is a Watershed Moment:** Prior to `Allocatie 2.0`, residential smart-meter flexibility could not be rewarded accurately by wholesale `BRP`s unless the household switched to a dynamic hourly supplier, because legacy settlement smeared *kleinverbruik* volumes across synthetic national standard profiles (*profielafnemers*). Under `cSMA`, EDSN aggregates actual `15-minute` smart-meter intervals per `BRP` and supplier across every grid area—unlocking mass-market heat-pump, EV, and home-battery demand response.

---

## 4. Audited Market Shares, `132.0 TWh` Generation Balance & 24-Entity Directory

Consolidating CBS *StatLine* final 2025 electricity balances, ACM *Energiemonitor* retail concentration disclosures, and corporate annual reports reveals a market characterized by **three foreign-owned/state-backed retail parent groups (`72%` combined share)** alongside a rapidly growing cohort of **dynamic spot-tariff challengers (`12.0%` of contracts)** and a **record `45.0%` wind-and-solar generation share (`59.4 TWh`; `>50%` total renewables)**.

![Figure 08 — Dutch Retail Supplier Groups, CBS 2025 132.0 TWh Generation Mix & Contract Modalities](../../assets/figures/fig08_nl_market_shares_and_132twh_mix.svg)

### Retail Electricity Supplier Parent Groups (2025/2026 Synthesis)

| Parent Group | Active Dutch Retail Brands | Market Share | Customer Base | Ultimate Ownership |
| :--- | :--- | :---: | :--- | :--- |
{chr(10).join(sup_rows)}

### CBS 2025 National Electricity Generation Mix (`132.0 TWh` Record)

| Generation Source | 2025 Output | Share (`%`) | Structural & Grid Congestion Role |
| :--- | :---: | :---: | :--- |
{chr(10).join(gen_rows)}

### Complete 24-Entity Dutch Energy Ecosystem Directory

| Institution / Company | Market Role | Ownership | Operational Scale | Verified Scope & Portal |
| :--- | :--- | :--- | :--- | :--- |
{chr(10).join(ent_rows)}
"""
    return {
        "vol": "02",
        "stem": SERIES_FILES[1][1],
        "title": "Volume 02: The Dutch Energy Industry, Market Unbundling & EDSN Digital Spine",
        "subtitle": "Wet VET & 2026 Energiewet, EDSN / MFFBAS (Allocatie 2.0 & MLOEA), Market Shares & 24-Entity Directory",
        "kpis": [
            ("1 Jan 2026", "Energiewet In Force"),
            (">16.4M EANs", "EDSN C-AR Spine"),
            ("1 May 2026", "Allocatie 2.0 (cSMA)"),
            ("132.0 TWh", "CBS 2025 Record Gen"),
        ],
        "markdown": md,
    }


def build_volume_03() -> Dict[str, Any]:
    _, stations, _ = load_spatial_datasets()
    tekort_rows = [r for r in stations if "Tekort MS velden" in r["planned_measure"]]
    enclave_rows = [r for r in stations if "Net-op-net enclave:" in r["planned_measure"]]

    prov_sections: List[str] = []
    for pv in ["Noord-Brabant", "Limburg", "Overijssel", "Groningen", "Drenthe"]:
        meta = PROVINCE_SUMMARIES[pv]
        sub = sorted(
            [s for s in stations if s["province"] == pv],
            key=lambda r: -(float(r["deficit_1st_yr_km_afname_mw"]) + 0.01 * float(r["deficit_2035_km_opwek_mw"])),
        )
        t_rows = []
        for s in sub:
            code = s["bottleneck_id_afname"].split("-")[0]
            a1 = float(s["deficit_1st_yr_km_afname_mw"])
            a35 = float(s["deficit_2035_km_afname_mw"])
            o35 = float(s["deficit_2035_km_opwek_mw"])
            flx26 = int(s["flex_need_2026_afname_mwh"]) + int(s["flex_need_2026_opwek_mwh"])
            flags = []
            if "Tekort MS velden" in s["planned_measure"]:
                flags.append("Bay-Shortage")
            if "Net-op-net enclave:" in s["planned_measure"]:
                flags.append("Enclave")
            flag_str = f" `[{','.join(flags)}]`" if flags else ""
            t_rows.append(
                f"| **{s['station_name']}** (`{code}`){flag_str} | `{s['voltage_kv']}` | {s['enexis_scarcity_afname']} / {s['tennet_scarcity_afname']} | `{a1:.1f}` → `{a35:.1f}` | `{o35:.1f}` | `{flx26:,}` | `{s['joint_ibn_year']}` |"
            )

        prov_sections.append(
            f"""### {pv} — `{meta['stations']}` (`{meta['afname_2026']:.1f} MW` '26 *Afname* → `{meta['afname_2035']:,.1f} MW` '35)

- **Grid Corridor:** {meta['region']} • **Expansions:** `{meta['expansions']}` • **New Stations:** `{meta['new_stations']}` • **2026 Flex Need:** `{meta['flex_2026']:,} MWh` (`{meta['flex_2030']:,} MWh` in 2030; `{meta['flex_2035']:,} MWh` in 2035)
- **Primary Bottlenecks:** {meta['top_bottlenecks']}
- **Coupled Industrial Demand Drivers:** {meta['key_contributors']}

| Substation (`Code` & Hardware Flags) | MS Tier | Scarcity (`Enexis` / `TenneT` *Afname*) | *Afname* Deficit (`1st` → `'35 MW`) | *Opwek* `'35 MW` | `2026` Flex (`MWh`) | Joint `IBN` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
{chr(10).join(t_rows)}
"""
        )

    pu_track_rows = [
        f"| **`{t['id']}`** (`T{t['track_num']}`) | **{t['owner']}** | **{t['title_ennl'].replace('|', '\\|')}** | **`{t['coverage_pct']}%`** | {t['covered_evidence_ennl'].replace('|', '\\|')} | {t['gap_delta_ennl'].replace('|', '\\|')} |"
        for t in CHALLENGE_TRACKS
    ]
    don_wp_rows = [
        f"| **`{w['id']}`** | **{w['municipality'].replace('|', '\\|')}** (`{','.join(w['station_codes'])}`) | {w['title_ennl'].replace('|', '\\|')} | `{w['acm_category']}` | **`+{w['mw_unlocked']:.1f} MW`** | `{w['homes_eq']:,}` | `€{w['capex_eur_m']:.1f}M` / `€{w['avoided_damage_eur_m']:.1f}M` | `{w['ibn_anchor']}` |"
        for w in DON_WORK_PACKAGES
    ]
    rec_rows = [
        f"| **`{r['id']}`** | **{r['metric_en'].replace('|', '\\|')}** | {r['hackpack_val'].replace('|', '\\|')} | {r['repo_val'].replace('|', '\\|')} | {r['reconciliation_en'].replace('|', '\\|')} |"
        for r in BASELINE_RECONCILIATION
    ]
    don_tot_mw = sum(float(w["mw_unlocked"]) for w in DON_WORK_PACKAGES)
    don_tot_homes = sum(int(w["homes_eq"]) for w in DON_WORK_PACKAGES)
    don_tot_capex = sum(float(w["capex_eur_m"]) for w in DON_WORK_PACKAGES)
    don_tot_avoid = sum(float(w["avoided_damage_eur_m"]) for w in DON_WORK_PACKAGES)

    md = rf"""# Volume 03: Regional GIS Congestion Atlas — Enexis's Five Provinces, DON-Regio & 119 Substations

{nav_header("03", "OpenStreetMap HV/MS Switchyard Census, Regio Zuid & Regio Noord Cartography, PowerUp Drenthe DON-Regio Case Study & 119-Station Register", "[Main Atlas Tab 01 & Tab 04 (`index.html`)](../../index.html) • [PowerUp Drenthe & DON-Regio (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Standalone Map Widget (`assets/enexis_congestion_map_inline_widget.html`)](../../assets/enexis_congestion_map_inline_widget.html) • [Stations CSV (`data/enexis_hs_ms_stations_ip2026_matrix.csv`)](../../data/enexis_hs_ms_stations_ip2026_matrix.csv)")}

---

## 1. Spatial Census & OpenStreetMap Physical Switchyard Verification (`119 / 119`)

Every substation record in [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](../../data/enexis_hs_ms_stations_ip2026_matrix.csv) reconciles Enexis Netbeheer's *Definitief Investeringsplan 2026–2035* (`Bijlage 10.2` bottlenecks, `Bijlage 10.4` TenneT coupling, `Bijlage 10.5` project portfolio, and `Bijlage 10.6` directional MWh flexibility volumes) against **exact OpenStreetMap (`OSM`) HV/MS physical switchyard polygons** and **Kadaster PDOK `EPSG:28992` (*Rijksdriehoeksstelsel*)** coordinates (`0.0 m` parcel centroid error across all `119` rows).

Four structural insights govern spatial interpretation across the `119` records:
1. **`119` Assessment Records = `118` Existing Switchyards + `120th` Active Station (`NB-MSK-i1`):** In Groningen, `Vierverlaten 10 kV` (`VVL10`) and `Vierverlaten 20 kV` (`VVL20`, where `20 kV` switchgear is customer-owned!) share one physical TenneT/Enexis compound (`RD 226992.2, 581018.8`), while `Musselkanaal` (`MSKZ`) couples to newly commissioned **`NB-MSK-i1`** (`120` operational station entities in field service).
2. **Upstream TenneT Dominance (`115 / 119` Blocked Upstream):** While `83` Enexis stations are locally `Fase 0` for *afname*, **`82 of those 83`** sit behind TenneT `Fase 2 met CM` (`only Eemshaven Oost 20 kV` has TenneT `Fase 0`, yet even `EHAVO` has a local bay constraint!). Among the `36` locally scarce Enexis stations, `33` are double-locked with TenneT (`only Weiwerd`, `Best`, and `Hapert*` represent pure DSO *afname* scarcity).
3. **Physical Switchgear Bay Exhaustion (`{len(tekort_rows)}` Stations with `Tekort MS velden`):** At **`{len(tekort_rows)}` stations** (`17` directional bottleneck IDs including `EHAVM`, `EHAVO`, `KRW`, `LPZ`, `ASZ`, `EMW`, `HGV`, `AMLM`, `HGLW`, `OMD`, `RSN`, `BGN`), the binding constraint includes a physical shortage of indoor `10/20 kV` circuit-breaker panels (*velden*). **Market redispatch (`GOPACS`) and batteries yield `0` new physical cable bays**—modular civil switchgear extensions are mandatory.
4. **Embedded *Net-op-Net* Regional DSO Enclaves (`{len(enclave_rows)}` Interface Stations):** Six Enexis stations feed downstream municipal DSOs: **Coteq Netbeheer** behind `Almelo Mosterdpot (AMLM)`, `Almelo Urenco (AMLU)`, `Goor (GO)`, and `Oldenzaal (ODZ)`; and **N.V. RENDO** behind `Hoogeveen (HGV / OS Riegmeer)` and `Steenwijk (SW)`.

![Figure 09 — All 119 Verified OpenStreetMap HV/MS Switchyards, 20 Industrial Clusters & Flex Halos](../../assets/figures/fig09_enexis_full_119_osm_substations_atlas.svg)

---

## 2. Regional Deep Dive A — *Regio Zuid* (Noord-Brabant & Limburg)

*Regio Zuid* (`61` stations across TenneT's `150 kV` southern pockets and `380 kV` Geertruidenberg–Tilburg–Eindhoven–Maasbracht corridor) is the undisputed epicenter of Enexis demand congestion, accounting for **`75.7%` (`947.7 MW` of `1,252.6 MW`)** of Enexis's 2026 *afname* deficit and **`82.8%` (`493,865 MWh` of `596,385 MWh`)** of 2026 flexibility volume:

- **West-Brabant Port & Agro-Logistics Belt (`Moerdijk`, `Geertruidenberg`, `Roosendaal`, `Oosteind`):** `Moerdijk` (`MRD`, `66.1 MW` deficit) requires **`124,516 MWh`** of annual *afname* flexibility in 2026 (`#1` MWh station in Enexis, `H_eq = 1,884 h/yr` chronic structural overload!), followed by `Geertruidenberg` (`68.3 MW`, `66,976 MWh`) and `Roosendaal Borchwerf` (`50.0 MW`, `61,687 MWh`).
- **Brainport Eindhoven & Kempen Cooperative Hubs (`EHVW`, `EHVN`, `HPT*`, `HTBN`):** High-tech semiconductor expansion (*ASML Project Beethoven*), logistics, and municipal heat networks drive rapid growth toward `2035` (`'s-Hertogenbosch Noord` `19.2 → 107.6 MW`; `Eindhoven West*` `46.9 → 101.5 MW`). Notably, local congestion at `Eindhoven West` and `Hapert*` (*Blok A en B*) was formally **withdrawn (*ingetrokken*) on `19-10-2026`** following transformer commissioning, though `Hapert*` emerges as a `279.6 MW` solar/agro *opwek* hub by 2035.
- **Central & South Limburg (`Buggenum*`, `Venray*`, `Horst*`, `Weert`, `Graetheide`):** `Buggenum*` (`BGN`) carries the **largest single-station MW deficit in Enexis (`119.2 MW` in 2026 → `151.9 MW` in 2035)**, while `Weert` hosts Enexis's flagship **`Pannenweg II` `GTO`** (`14` SMEs) and `Venray*` becomes Enexis's `#1` 2035 *opwek* flex bottleneck (`48,313 MWh`).

![Figure 10 — Noord-Brabant & Limburg Scarcity Epicenter: 61 Substations & Southern Industrial Corridors](../../assets/figures/fig10_regio_zuid_brabant_limburg_atlas.svg)

---

## 3. Regional Deep Dive B — *Regio Noord* (Groningen, Drenthe & Overijssel)

*Regio Noord* (`58` records across TenneT's `110 kV` Friesland–Groningen–Drenthe–Overijssel grid and `220/380 kV` Eemshaven–Meeden–Zwolle–Hengelo backbone) combines heavy coastal chemical/data-center corridors, utility-scale ground-mounted solar (*zonneweides*), seasonal agro-food campaigns, and embedded *net-op-net* DSO enclaves:

- **Groningen Coastal Hub & Agro-Corridor (`Eemshaven`, `Weiwerd`, `Vierverlaten`, `Stadskanaal`):** While GW-scale offshore wind landing and electrolyzers at *Eemshaven* connect directly to TenneT `220/380 kV`, Enexis `Vierverlaten 10 kV` (`VVL10`, feeding West-Groningen and *Cosun Beet Company*'s autumn sugar-beet campaign) surges from `22,257 MWh` flex in 2026 to **`99,179 MWh` in 2030** (`#1` single-station flex volume in 2030!). `Weiwerd` (`19.0 MW`) is a rare pure-Enexis local *afname* bottleneck (`Fase 2 met CM` locally while TenneT is `Fase 1`).
- **Drenthe Solar Export Belt (`Bargemeer/Emmen`, `Marsdijk`, `Hoogeveen`, `Meppel`):** Ground-mounted peat-colony solar parks push Drenthe's *opwek* deficit from `25.9 MW` (`2026`) to **`273.9 MW` (`2035`)**, while `Meppel` (`20.4 → 46.2 MW`) and `Veenoord` (`15.8 → 29.7 MW`) anchor industrial demand scarcity.
- **Overijssel — Regio Zwolle & Twente Enclaves (`ZLH/ZLF`, `Almelo Urenco`, `Ommen Dante`):** `Almelo Urenco` (`38.6 MW`, `29,627 MWh`) and `Zwolle Hessenweg` (`ZLH`, coupled to the *Hessenpoort* `CEURZ` Smart Energy Hub) lead regional *afname* scarcity, with `Coteq` and `RENDO` operating embedded municipal grids behind six interface stations.

![Figure 11 — Groningen, Drenthe & Overijssel: 58 Station Records, Solar Belt & Net-op-Net Enclaves](../../assets/figures/fig11_regio_noord_gr_dr_ov_atlas.svg)

---

## 4. Ten-Year Trajectory (`2026–2035`), *Ingetrokken* Taxonomy & `IBN` Cliff

Not all congestion withdrawals (*ingetrokken onderzoeken*) represent new copper in the ground. Auditing Enexis's historical congestion notices reveals **three distinct withdrawal mechanisms** that planners must never conflate:
1. **Genuine Physical Reinforcement Completed:** e.g., `Eindhoven West`, `Hapert*` (*Blok A/B*), `Zeyerveen Assen` (`ZYV-i1`), and `Winsum-Ranum` (*Blok MS10*) withdrawn on `19-10-2026` after transformer/bay commissioning.
2. **Customer Queue Withdrawal / Industrial Demand Collapse:** e.g., earlier withdrawals at `Tilburg Noord` or `Roosendaal` subgroups when speculative battery/industrial applicants cancelled `GTV` requests.
3. **Institutional Boundary Handover (`TSO` ↔ `DSO` or `kV` Migration):** e.g., `Boekend` and `Steenwijk` (`25-11-2022`) or `Almelo Mosterdpot` (`MS00-MS40`, `16-05-2024`) transferred to TenneT congestion management.

![Figure 12 — Enexis 2026–2035 Deficit Growth, Post-2030 IBN Cliff & Directional MWh Flex Shift](../../assets/figures/fig12_provincial_deficits_and_ibn_cliff_2026_2035.svg)

---

## 5. Applied Regional Case Study: PowerUp Drenthe (`12–13 Nov 2026`) & Track 5 *DON-Regio Beslismodel*

To demonstrate how our canonical spatial and engineering datasets solve real multi-operator planning problems, [`pages/powerup_drenthe.html`](../../pages/powerup_drenthe.html) and [`data/powerup_drenthe_hackathon_tracks.json`](../../data/powerup_drenthe_hackathon_tracks.json) map all five official tracks of the **PowerUp Drenthe Netcongestie Hackathon (`12 & 13 November 2026`)** organized by **Provincie Drenthe**, **TenneT**, **Enexis Netbeheer**, **N.V. RENDO**, and **Netbeheer Nederland** ([Participant Portal](https://www.powerup-drenthe.nl/deelnemers) • [Official HackPack v0.8 PDF](https://www.powerup-drenthe.nl/deelnemers/deelnemers.pdf)):

- **Repository Readiness (`68.4%` Weighted Coverage Across All `5` Tracks):** Tracks `TRK-02` (*Regionale Maatregelkaart*, `92%`) and `TRK-05` (*DON-Regio Slimme Prioritering*, `85%`) are turnkey operational in our suite; Tracks `TRK-03` (*Bedrijventerrein v/d Toekomst*, `75%`) and `TRK-01` (*Herontwerp NL Net*, `70%`) build directly on our `GTO` and `AC DistFlow` engines; while `TRK-04` (*Sneller bouwen met draagvlak én natuurwinst*, `20%`) pinpoints the clean-sheet `Natura 2000` ecological permitting frontier.
- **Track 5 *DON-Regio* (*Drents Overijsselse Netversterking*: TenneT + Enexis + N.V. RENDO):** Spans **`21` core HS/MS station records** (`12` Drenthe + `9` North-Overijssel / Regio Zwolle) within the `43`-station Drenthe + Overijssel grid, explicitly resolving **N.V. RENDO**'s *net-op-net* enclaves behind `Hoogeveen (HGV / OS Riegmeer)` and `Steenwijk (SW)` alongside **ACM 2026 Societal Priority Categories (`Cat 1–3`)** and technician (`FTE-month`) execution scarcity. Across **`10` concrete municipal work packages (`DON-01` .. `DON-10`)**, the portfolio unlocks **`+{don_tot_mw:.1f} MW`** (`{don_tot_homes:,}` homes equivalent) for **`€{don_tot_capex:.1f}M` CapEx**, avoiding **`€{don_tot_avoid:.1f}M`** in regional welfare loss.
- **10 Jury-Calibrated Winning Hackathon Blueprints (`WIN-01` .. `WIN-10`):** Complementing the 5-track coverage hub, [`pages/hackathon_winning_ideas.html`](../../pages/hackathon_winning_ideas.html) and [`data/powerup_winning_ideas.json`](../../data/powerup_winning_ideas.json) pair two high-win-probability concepts per track—including **Blue-Ocean Track 4 `NatuurSpoor 0.0`** (`AERIUS = 0.00 mol N/ha/yr` electric `HDD` + *Drents Bijenlint*), **Track 5 `DON-Kompas`** (TenneT/Enexis/RENDO enclave & `monteurs-FTE` knapsack + public explainability card), and **Track 3 `BuurtSynergie GTO+`** (`3.25×` industrial `GTV` compression with social-housing heat spillover)—complete with 30-hour sprint timelines, 120-second `.MP4` storyboards, and 4-minute live Jury Q&A defenses.

![Figure 27 — PowerUp Drenthe 2026 Hackathon Readiness & Track 5 DON-Regio PDOK Prioritization Map](../../assets/figures/fig27_powerup_drenthe_don_regio_beslismodel_map.svg)

### PowerUp Drenthe (`12–13 Nov 2026`) — 5 Official Challenge Tracks & Coverage Audit

| Track | Challenge Owner | Official Challenge Scope | Repo Coverage | Existing Audited Assets in Suite | Target Delta for 100% Jury Score |
| :--- | :--- | :--- | :---: | :--- | :--- |
{chr(10).join(pu_track_rows)}

### Track 5 *DON-Regio Beslismodel* — 10 Municipal & Enclave Work Packages (`2027–2035`)

| Package | Municipality & Station(s) | Engineering & Cooperative Intervention | ACM Priority Tier | MW Unlocked | Homes Eq. | CapEx / Avoided Loss | Joint `IBN` Anchor |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
{chr(10).join(don_wp_rows)}

### Baseline Data Reconciliation: Official HackPack `v0.8` vs. H1-2026 Primary Filings

| ID | Metric / Parameter | HackPack `v0.8` Value | Canonical Suite Baseline (`H1-2026` / `IP2026`) | Methodological Reconciliation |
| :--- | :--- | :--- | :--- | :--- |
{chr(10).join(rec_rows)}

---

## 6. Complete Province-by-Province Register of All `119` Enexis HS/MS Stations

{chr(10).join(prov_sections)}
"""
    return {
        "vol": "03",
        "stem": SERIES_FILES[2][1],
        "title": "Volume 03: Regional GIS Congestion Atlas — Enexis's Five Provinces, DON-Regio & 119 Substations",
        "subtitle": "100% OSM-Verified Switchyards, Regio Zuid & Noord Plates, PowerUp Drenthe DON-Regio Model & 119-Station Ledger",
        "kpis": [
            ("119 / 119", "OSM Switchyards (0.0m)"),
            ("115 / 119", "Upstream TenneT Locked"),
            ("21 DON-Core", "RENDO + Enexis + TenneT"),
            (f"+{don_tot_mw:.1f} MW", "10 DON Work Packages"),
        ],
        "markdown": md,
    }


def build_volume_04() -> Dict[str, Any]:
    _, stations, clusters = load_spatial_datasets()
    tri = audit_industrial_clusters_triangulation(clusters)
    df_unmit = simulate_iec60076_dunkelflaute_aging(False)
    df_hyb = simulate_iec60076_dunkelflaute_aging(True)

    cl_rows = []
    for c in clusters:
        cl_rows.append(
            f"| **{c['cluster_or_park_name']}** ({c['province']}) | `{c['grid_operator_domain']}` | `{c['est_existing_load_mw_range']}` | **`+{float(c['electrification_add_mw_2030_2035']):,.0f} MW`** | `{float(c['process_co2_fraction_psi']):.2f}` | {c['primary_decarbonization_tech'][:44]} |"
        )

    md = rf"""# Volume 04: Root Causes — Industrial Electrification, *Dunkelflaute* Aging & Post-*Saldering* Herding

{nav_header("04", "20 Industrial Clusters (+9,640 MW), Process-CO₂ Triangulation, 72h IEC 60076-7 Dunkelflaute ODE, 2027 Saldering Repeal & 8 Empirical Laws", "[Main Atlas Tab 03 (`index.html`)](../../index.html) • [Congestion & Simulators (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Technical Monograph (`docs/Enexis_Grid_Congestion_Technical_Report.md`)](../../docs/Enexis_Grid_Congestion_Technical_Report.md)")}

---

## 1. Nine Interlocking Drivers of Dutch Distribution Congestion

Distribution scarcity across Enexis's five provinces is driven not by a single shock, but by **nine simultaneous supply, demand, physical, and market shifts**:
1. **Distributed Solar PV Surge (`~29.4 GWp` DC nationally; `1.24M` Enexis rooftops):** Installed on rural `10 kV` feeders and `0.4 kV` residential streets originally sized for `1.2 kW` load, creating `0.85–1.00` midday export coincidence.
2. **Industrial Heat & Feedstock Electrification (`+9,640 MW` pipeline across `20` regional clusters):** E-boilers, mechanical vapor recompression (`MVR`) heat pumps, electric glass/mineral-wool furnaces, and `H₂` electrolyzers replacing natural gas.
3. **Residential & Commercial Heat Pumps (`~3.05M` units incl. `71.5%` Unregistered Air-to-Air *Airco's*):** Roughly `2.18 million` split-unit air conditioners operate as unregistered space heaters in winter—invisible to DSO asset registers until cold-snap `COP` collapse triggers synchronized feeder spikes!
4. **Passenger EV & Heavy-Duty E-Truck Synchronization:** Unmanaged `11 kW` AC home charging at `17:30–20:00` plus `350–1,000 kW` `MCS` logistics depots along the `A67`, `A16`, `A73`, `A2`, and `A1` corridors.
5. **Hyperscale Data Centers, Cold-Stores & Agro-Food Campaigns:** High-load-factor digital loads plus seasonal `3,200 h/yr` autumn-winter sugar-beet and potato-starch processing peaks (*Cosun Vierverlaten*, *Avebe*).
6. **Upstream TenneT `110/150/380 kV` Cascading Lock (`115/119` Enexis stations):** Regional `HS/MS` headroom is unusable for firm `GTV` until TenneT completes `2030–2035` backbone upgrades.
7. **Static `GTV` Hoarding (*Spookcapaciteit*) & Switchgear Bay Shortages (`12` `Tekort MS velden` stations).**
8. **Permitting, Nitrogen & Technician Bottlenecks (*Maakbaarheidsgat*):** Deferring `~430` *Buurtaanpak* neighborhood reinforcements in 2025 alone.
9. **Post-2027 *Salderingsregeling* Repeal & Dynamic-Tariff `VPP` Battery Herding:** Turning price-chasing home batteries into artificial `1.00`-coincidence feeder spikes unless local voltage-droop controls are mandated.

---

## 2. Industrial Electrification (`20` Clusters) & Process-$\text{{CO}}_2$ Triangulation Physics

Under the Dutch statutory **`10/20-regel`** privacy rule, grid operators cannot publish individual corporate `EAN` meter loads when `<10` connections or a dominant (`>20%`) customer occupies an aggregate. To prevent conflating TenneT `150/380 kV` chemical complexes with Enexis `10/20 kV` distribution feeders—and to avoid overestimating electrical demand from raw `EU-ETS` $\text{{CO}}_2$ filings—our pipeline (`src/enexis_graph_topology_pipeline.py`) enforces two strict engineering corrections across all **`20` audited industrial clusters**:

$$\hat{{P}}_{{\text{{elec,add}},k}} = \frac{{E_{{\text{{CO}}_2,k}} \cdot (1 - \psi_{{\text{{proc}},k}})}}{{\text{{EF}}_{{\text{{fuel}},k}}}} \cdot \frac{{\eta_{{\text{{boiler}},k}}}}{{\text{{COP}}_{{\text{{process}},k}} \cdot H_{{\text{{op}},k}} \cdot 3.6 \times 10^{{-3}}}}$$

1. **Operator Domain Separation (`+9,640.0 MW` Total Pipeline):** Only **`+{tri['enexis_ms_primary_total_mw']:,.1f} MW`** (`+{tri['pure_enexis_ms_add_mw']:,.1f} MW` pure Enexis `10/20 kV` MS + `+{tri['rendo_enclave_corridor_mw']:,.1f} MW` Enexis/`N.V. RENDO` Hoogeveen corridor) lands directly on primary regional `MS` feeders, whereas **`+{tri['ehv_hs_gds_mixed_add_mw']:,.1f} MW`** lands on TenneT `EHV/HS`, private `GDS` (*Chemelot USG*, *Chemport*, *EMMTEC*), or mixed `TSO+DSO` estates!
2. **Deducting Non-Energetic Process $\text{{CO}}_2$ ($\psi_{{\text{{proc}},k}}$ Saves `{tri['process_co2_and_ef_bias_avoided_mw']:,.1f} MW` Error):** Carbonate calcination in mineral wool/glass (*Rockwool Roermond*: `220 kt CO₂`, $\psi = 0.26$, coke `74 kg/GJ` → avoids a **`49.8 MW_e`** overestimation!), silicon-carbide petcoke reaction (*ESD-SIC*), and ammonia/cracker feedstock emissions cannot be converted as `56.6 kg/GJ` natural-gas boiler fuel. Conversely, green $\text{{H}}_2$ electrolyzers enforce $\text{{COP}} \ge 0.50$ (`η_LHV ≈ 65%`), and **autumn/winter agro-campaigns (`3,200 h/yr` vs `8,000 h/yr`)** add **`+{tri['seasonal_agro_campaign_winter_uplift_mw']:,.1f} MW`** of winter peak coincidence (`2.50×` multiplier).
3. **2024–2026 De-Industrialization Reality Check:** High European energy/network tariffs and congestion delays triggered concrete plant closures documented in our ledger—including *SABIC Olefins 3* (Apr 2024), *Fuenix Ecogy* bankruptcy (Jul 2025), and *Fibrant*'s 3-plant closure (Oct 2025) at **Chemelot**, *BioMCN* divestment at **Delfzijl**, and *Apollo Vredestein* closure in **Enschede** (Summer 2026).

![Figure 13 — 20 Industrial Clusters: Operator Domain Split (+9,640 MW) & Process-CO₂ Bias Correction](../../assets/figures/fig13_industrial_20clusters_domain_and_co2_bias.svg)

### Complete 20-Cluster Industrial Electrification & Attribution Matrix

| Industrial Cluster (`Province`) | Operator Domain | Est. Existing Load | `2030–2035` Add | $\psi_{{\text{{proc}}}}$ | Primary Decarbonization Tech |
| :--- | :--- | :---: | :---: | :---: | :--- |
{chr(10).join(cl_rows)}

---

## 3. Winter *Dunkelflaute* Transformer Physics (`IEC 60076-7` `72 h` `-10 °C` ODE)

During a mild `+5 °C` winter evening, `IEC 60076-7` Dynamic Transformer Rating (`DTR`) safely rides through a `2–3 hour` residential peak because mineral oil has a `~3 hour` thermal time constant ($\tau_{{\text{{oil}}}} = 180\text{{ min}}$). However, integrating the two-time-constant `IEC 60076-7` ODE ($\tau_{{\text{{oil}}}} = 180\text{{ min}}$, $\tau_w = 7\text{{ min}}$, enclosed Dutch concrete *compactstation* solar/ventilation penalty $\Delta T_{{\text{{enc}}}} = +12\text{{ K}}$) across a **`72-hour`, `-10 °C` windless *Dunkelflaute*** exposes a critical dielectric failure mode:

- **Unmitigated All-Electric + Resistive *Bijstook* (`1.18 p.u.` frost baseload, `1.72 p.u.` evening peak):** Top-oil temperature fails to cool overnight (`{df_unmit.day3_pre_evening_oil_c:.1f} °C` pre-evening oil on Day 3), driving peak winding hot-spot temperature $\theta_{{\text{{hs}}}}$ to **`{df_unmit.peak_hotspot_c:.2f} °C`** and holding windings above the **`140 °C` free-gas bubble-evolution dielectric flashover threshold for `{df_unmit.hours_above_140c_bubble_limit:.2f} hours`**, destroying **`{df_unmit.equivalent_aging_days_lost:,.1f} equivalent days`** of Kraft-paper insulation life in just three days!
- **Bivalent Hybrid Gas Cutover (`T_amb ≤ -2 °C`):** Automatically switching hybrid heat pumps to *groengas*/natural-gas boilers during extreme frost caps transformer loading at `0.78 p.u.`, holding peak $\theta_{{\text{{hs}}}}$ at a benign **`{df_hyb.peak_hotspot_c:.2f} °C`** (`0.00 hours > 140 °C`; **`{df_hyb.equivalent_aging_days_lost:.2f} days`** aging).

![Figure 14 — 72-Hour (-10 °C) Transformer Hot-Spot Ratcheting vs. Bivalent Hybrid Gas Peak-Shaving](../../assets/figures/fig14_iec60076_72h_dunkelflaute_thermal_curve.svg)

---

## 4. 1 Jan 2027 *Salderingsregeling* Repeal & Dynamic-Tariff `VPP` Battery Herding

Statutory termination of residential net-metering (*salderingsregeling*) on **1 January 2027** accelerates household adoption of `5–15 kWh` behind-the-meter batteries. Without local grid-voltage control, two severe failure modes emerge on `400 V` feeders:
1. **The `10:15` Morning Saturation Cliff:** Greedy self-consumption firmware charges home batteries between `08:00` and `10:15` on sunny days; by `13:00` solar noon, every battery is `100%` full (`SoC`), snapping feeder export right back to the unmitigated `>253 V` inverter-trip ceiling!
2. **Wholesale / Imbalance `VPP` Synchronization (`272.8 V` Spike):** When TenneT imbalance prices spike (`+€1,800/MWh`) or `EPEX` Day-Ahead prices hit `€0.00/MWh`, cloud-aggregated Virtual Power Plants (`VPP`s) command every battery and EV on a street to discharge or charge at **`1.00` simultaneity**—driving terminal voltage to `272.8 V` (`298%` $I^2R$ loss surge). Mandating autonomous **`P(U)` / `Q(U)` inverter voltage-droop curves (`NEN-EN 50549-1`)** + dynamic DSO `kW` envelopes caps street voltage at **`248.8 V`** (`2.87%` loss) with zero cloud latency.

![Figure 15 — Home-Battery Saturation Cliffs & Dynamic-Tariff VPP Herding vs. Autonomous P(U)/Q(U) Droop](../../assets/figures/fig15_post2027_saldering_vpp_herding_vs_droop.svg)

---

## 5. Empirical Laws of Grid Scarcity: Bimodal $H_{{\text{{eq}}}}$ Regimes & Lorenz Concentration

Defining **Equivalent Congestion Hours** $H_{{\text{{eq}},s}} = E_{{\text{{flex}},s}} / \Delta P_s$ (`MWh / MW`) across Enexis's constrained stations reveals why one-size-fits-all battery policies fail, alongside extreme Pareto concentration (`Gini = 0.711` for MW deficits vs. **`Gini = 0.880` in 2026 → `0.983` in 2035** for MWh flexibility):

- **Regime A — Needle-Peak (`H_eq < 50 h/yr`):** Rare winter/solar spikes; solved cheaply via **`TDTR` (`85%` firm hours)**, **`GOPACS IDCONS`**, and mild-weather **`DTR`**.
- **Regime B — Diurnal Cyclic (`50 ≤ H_eq ≤ 400 h/yr`):** Daily `3–5 h` peaks; ideal sweet spot for **`4-hour BESS`**, **`Blokstroom` (`00:00–06:00`)**, and **`GTO` Energy Hubs**.
- **Regime C — Chronic Structural (`H_eq > 400 h/yr`, accounting for `78.8%` of all Enexis MWh!):** Multi-day sustained deficits (e.g., `Moerdijk` `1,884 h/yr`, `Roosendaal` `1,234 h/yr`) where `4-hour` batteries cannot recharge overnight—requiring **`AMvB Spitsstrook` (`N-1` bridge)**, **modular prefab substations**, and **multi-carrier gas/$\text{{H}}_2$ infrastructure**.

![Figure 16 — Bimodal Equivalent Congestion Hours (H_eq) & Lorenz Pareto Concentration (Gini 0.71–0.98)](../../assets/figures/fig16_heq_regimes_and_lorenz_gini_curves.svg)
"""
    return {
        "vol": "04",
        "stem": SERIES_FILES[3][1],
        "title": "Volume 04: Root Causes — Industrial Electrification, Dunkelflaute Aging & Post-Saldering Herding",
        "subtitle": "20 Industrial Clusters (+9,640 MW), Process-CO₂ Physics, 72h IEC 60076-7 Thermal ODE, VPP Herding & Empirical Laws",
        "kpis": [
            ("+9,640 MW", "20-Cluster Pipeline"),
            ("-1,975.2 MW", "Process-CO₂ Bias Avoided"),
            (f"{df_unmit.peak_hotspot_c:.1f} °C", "72h Unmitigated Hot-Spot"),
            ("78.8% MWh", "Chronic H_eq > 400h Share"),
        ],
        "markdown": md,
    }
