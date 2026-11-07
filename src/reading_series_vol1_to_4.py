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
from markdown_katex_utils import katexify_md
from visual_atlas_maps import PROVINCE_LOCK_META, load_spatial_datasets

SERIES_FILES = [
    ("01", "01_Problem_Description_and_National_Grid_Scarcity", "Problem Description, €25B/yr Economics & National Scarcity"),
    ("02", "02_Dutch_Energy_Market_EDSN_and_Sector_Architecture", "Dutch Energy Industry, Market Unbundling & EDSN Spine"),
    ("03", "03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations", "Regional GIS Atlas, PowerUp Drenthe DON-Regio & 119 Substations"),
    ("04", "04_Root_Causes_Industrial_Electrification_and_Dunkelflaute", "Root Causes: Industry, Dunkelflaute & Post-Saldering Herding"),
    ("05", "05_Network_Topology_AC_DistFlow_and_Power_Electronics", "Multi-Voltage Topology, AC DistFlow & Power Electronics"),
    ("06", "06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS", "Solutions Compendium: Benchmarks, MCDA Top-5 & 33 Interventions"),
    ("07", "07_Data_Governance_65_Column_Schema_Audit_and_Glossary", "Data Governance, 8 JSON Schemas, 76 Audited Claims & Glossary"),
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
        f"> **Evidence review (30 October 2026):** [Findings and limitations](../fact-check/FINAL_REPORT.md). "
        f"Source observations, study estimates and authored scenarios are different evidence classes. "
        f"Postcode percentages and unsourced market-share estimates remain unverified; simulations are not field results.\n"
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

    kt = lambda s: katexify_md(s, escape_pipes_for_table=True)
    chan_rows = [
        f"| **`{c['id']}`** • **{kt(c['label_ennl'])}** | `{c['share_pct']:.0f}%` | **`{c['eur_bn_range']}`** | {kt(c['detail_ennl'])} |"
        for c in ECONOMIC_DAMAGE_CHANNELS
    ]
    reg_dmg_rows = [
        f"| **{kt(r['region'])}** | `{r['operators']}` | `{r['pc6_lock_summary']}` | `{r['headline_metric']}` | {kt(r['damage_drivers_ennl'])} |"
        for r in REGIONAL_DAMAGE_PROFILES
    ]

    md = rf"""# Volume 01: Problem Description, Stakeholder Impact & National Grid Scarcity Anatomy

{nav_header("01", "Physical and Contractual Context, Study Estimates, Directional Queues and Unverified Postcode Snapshot", "[Starting Portal (`pages/start.html`)](../../pages/start.html) • [Cost & Scale Bento (`pages/congestion_scale_dashboard.html`)](../../pages/congestion_scale_dashboard.html) • [Congestion & Top-5 (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [3D Twin (`pages/grid_congestion_3d.html`)](../../pages/grid_congestion_3d.html) • [Main Atlas (`index.html`)](../../index.html)")}

---

## 1. Executive Summary: Why a 99.996%-Reliable Grid Hit a Structural Wall

The Netherlands operates one of the most reliable underground electricity networks in the world, historically achieving **>99.996% supply availability** (`<22 minutes` annual outage duration per customer). Yet between 2019 and 2026, Dutch electricity infrastructure transitioned from abundant passive headroom into acute, nationwide **transport scarcity (*netcongestie*)**.

Grid congestion is **not** a shortage of annual electricity generation—in 2025, Dutch power generation reached an all-time record of **`132.0 TWh`**, with wind and solar supplying **`45.0%`** (`59.4 TWh`; `>50%` total renewables). Rather, *netcongestie* is a **spatial, thermal, voltage, and contractual bottleneck** inside the transformers, switchgear bays, and underground cables that transport power at simultaneous peak moments:

- **Unverified postcode snapshot:** The repository retains percentages of 93.96% demand and 72.14% feed-in flags across 462,940 postcode records. The raw dated export was unavailable for reproduction. These are neither customer counts nor proof that every connection in a colored postcode is impossible.
- **Enexis planning footprint:** The IP2026 matrix has 119 assessment records. Non-coincident pre-investment demand deficits sum to {def_26_a:,.1f} MW for first deficits in 2026 and {def_35_a:,.1f} MW in 2035; feed-in sums are {def_26_o:,.1f} and {def_35_o:,.1f} MW. The {flex_26:,} MWh annual 2026 theoretical flex quantity already accounts for planned investment and is not procured or delivered flexibility.
- **Human and economic queues:** Enexis reported 11,128 queued large-user requests in H1 2026 and over 85,000 homes without immediate capacity in September 2026. These have different scopes and dates; the home figure is not an annual flow. National regional-operator demand queues contained 15,498 requests at H1 2026.

> [!IMPORTANT]
> **Physical and contractual limits:** Congestion depends on coincident demand, voltage, equipment and transport-right conditions. The simplified examples below illustrate mechanisms; their load percentages are authored scenarios, not national measurements or a universal legal requirement to sum all customer maxima.

![Figure 01 — Official 12-Province Netherlands Scarcity, TenneT 380 kV Backbone & Enexis Footprint](../../assets/figures/fig01_nl_12_provinces_scarcity_and_380kv_map.svg)

---

## 2. Physical & Institutional Cross-Section of a Congested Regional Grid Pocket

To understand how a national `380 kV` bottleneck translates into a waiting list for a local bakery, housing estate, or solar park—the exact system simulated in [`pages/grid_congestion_3d.html`](../../pages/grid_congestion_3d.html)—electricity must traverse four coupled physical tiers:

1. **Tier 1 — TenneT extra-high and high voltage (`380 / 220 / 150 / 110 kV`):** Upstream transmission constraints can restrict downstream capacity. A congestion classification does not decide every connection request; network studies and available transport products remain relevant.
2. **Tier 2 — Primary HS/MS stations:** The 119 assessment records include 12 stations with switchgear-bay constraints. Redispatch alone cannot add a physical bay. Transformer contingency capacity and possible connection designs require equipment-specific studies; no universal damage-free overload or construction-only remedy is inferred.
3. **Tier 3 — Medium-Voltage `10 / 20 kV` Underground Rings (`MS-T` & `MS-D`):** Cross-linked polyethylene (`XLPE`) and legacy paper-insulated (`PILC`) aluminum cables (`150–630 mm²`) built as physical loops for fault restoration, but operated **strictly radially** via normally open switches (*netopeningen*) to preserve overcurrent relay coordination. Roughly **`~18,000` Enexis *grootverbruikers* (`>3×80 A`)** connect directly here.
4. **Tier 4 — MS/LS neighborhood transformers and 0.4 kV streets:** Local constraints include transformer loading, voltage variation and phase imbalance. The familiar 207–253 V range is a supply-quality reference subject to its standard and assessment conditions, not a universal instantaneous inverter trip setting.

![Figure 02 — Physical Cross-Section of a Congested Dutch Grid Pocket & Six Blocked Stakeholder Groups](../../assets/figures/fig02_regional_grid_pocket_cutaway_infographic.svg)

### Six Real-World Stakeholder Archetypes Caught in Scarcity

| Stakeholder Group | Connection Tier | Primary Bottleneck Encountered | Operational / Regulatory Consequence |
| :--- | :--- | :--- | :--- |
| **1. Residential Housing & Construction** | `0.4 kV` and construction connections | Local transformer, cable and upstream limits | Enexis reported over 85,000 homes without immediate capacity in September 2026. The 430-neighborhood difference is a planning-feasibility comparison, not 430 streets deferred in 2025. |
| **2. Schools, Hospitals, Water & Defense** | `0.4 kV` / `10 kV` | Capacity scarcity and queue conditions | Eligible projects may receive societal priority under the repaired rules; eligibility does not guarantee capacity, and a universal 195 MW priority pool is not established here. |
| **3. SME Business Parks** | `10 / 20 kV` | Contract and physical capacity limits | GTO participants can coordinate within an agreed envelope. Pannenweg signed with 14 firms; its release does not substantiate 3.25-fold peak compression. |
| **4. Heavy Industry & Chemical Clusters** | `10–380 kV` and private GDS | Location-specific electrification constraints | The 9,640 MW cluster total is an authored estimate, not a verified project pipeline. Congestion causation for closures is not established. |
| **5. E-Logistics & Zero-Emission Freight** | Site-specific charging connections | Charging peaks and local transport availability | Blokstroom may suit eligible night charging. Its discount concerns the contracted-power tariff component; access, subsidies and technical suitability require separate assessment. |
| **6. Solar Parks, Wind & PV Prosumers** | `0.4 kV` and MV | Export and local voltage constraints | The 98.6% postcode snapshot is unverified and not an area-wide connection ban. ZonBalans and cable pooling have product-specific conditions; no universal export cap, yield loss or 253 V trip threshold is established. Net-metering ends 1 January 2027. |

---

## 3. Diurnal Duck-Curve Physics & The Contracted *GTV* ("Ghost Capacity") Paradox

Figure 03 uses authored loading curves to illustrate why average utilization alone cannot determine capacity available at critical peaks. Its 64% load and 105% reservation figures are synthetic examples, not SCADA observations.

1. **Illustrative bidirectional load cases:** The following load percentages and timings are selected model inputs, not measured national history.
   - **Low-load synthetic case:** A selected 48% peak illustrates an assumed load shape; it is not a reconstructed pre-2018 history.
   - **Summer synthetic case:** A selected -129% reverse-flow peak illustrates simultaneous export. Neither its coincidence factor nor a voltage-limit breach is a measured national result.
   - **Winter synthetic case:** A selected +138% peak illustrates coincident heating and charging under an assumed -10 °C ambient profile; it does not predict a particular network voltage or contingency outcome.
2. **Contractual *Spookcapaciteit* (`105%` `GTV` Lock at `64%` Physical Load):**
   - The equation below is a conservative illustrative envelope assuming every included reservation coincides. Actual capacity assessments require network-specific profiles, diversity, operating limits and applicable transport terms; the equation is not a universal statutory allocation rule.

$$
\sum_{{i=1}}^{{N}} \text{{GTV}}_i + P_{{\text{{KV,auton}}}} \ge C_{{\text{{firm}}}}^{{(N-1)}} \Rightarrow \Delta C_{{\text{{available}}}} = 0\text{{ MW}}
$$

![Figure 03 — Bidirectional Duck-Curve Overloads (+138% / -129%) & The Contracted GTV Paradox](../../assets/figures/fig03_diurnal_duck_curve_and_ghost_gtv_chart.svg)

---

## 4. Indicative Postcode Snapshot — Not Independently Reproduced

The repository retains a historical postcode aggregation for exploration. Its raw snapshot, join rules and deduplication are not archived here, and the source download could not be retrieved during this audit. The percentages below are therefore **unverified**. NBNL describes its map as indicative for new/heavier large-user connections; a colored postcode is not a count of households denied electricity.

- **Upstream and regional constraints:** Archived example: 47.30% / 218,981 postcode rows, unverified. Both network levels may need attention; a region-wide color does not decide an individual connection.
- **Upstream-only classification:** Archived example: 32.56% / 150,746 postcode rows, unverified. Local headroom may still depend on upstream capacity.
- **Regional-only classification:** Archived example: 14.10% / 65,262 postcode rows, unverified. Location-specific equipment and lower-voltage constraints require separate assessment.
- **Other classification:** Archived example: 6.04% / 27,951 postcode rows, unverified. An apparently uncongested color is not a connection guarantee; no causal inference about greenhouse CHP is established.

![Figure 04 — Four-Quadrant TSO × DSO Scarcity Lock & All Seven Dutch Grid Operators Compared](../../assets/figures/fig04_4quadrant_pc6_lock_and_7operators.svg)

### Historical Province Percentages — Unverified Snapshot

| Province | Primary Regional DSO(s) (*RNB*) | Enexis Concession | Unverified demand flag (`% PC6`) | Unverified feed-in flag (`% PC6`) |
| :--- | :--- | :---: | :---: | :---: |
{chr(10).join(prov_rows)}

---

## 5. Enexis *Investeringsplan 2026–2035*, Financial Trap & Commissioning Cliff

Enexis IP2026 sets out a large multi-year reinforcement program. Investment intentions, scheduled commissioning and completed capacity are distinct; the repository tables should be read with their source dates and project scope.

However, Enexis's *Investeringsplan 2026–2035* highlights two binding macro-constraints that prevent physical construction alone from clearing queues before **2030–2035**:

1. **Execution and permitting:** Station-specific land, permitting, staffing and equipment constraints can delay reinforcement. Repository commissioning bins describe scheduled assessment records; the former 84% claim was not a verified share of completed major projects.
2. **Financing:** Upfront investment, regulated revenue recovery and financing capacity affect delivery. Shareholder funding and tariff decisions require separate evidence; no universal statutory A-grade rating or fixed borrowing ceiling is inferred here.

---

## 6. Economic Study Estimates, Directional Queues and Regional Context

BCG's September 2024 study estimates EUR 10–40 billion annual potential from resolving LV/MV congestion, with scope limitations. The separate Ecorys model reports EUR 3,500 gross/EUR 2,500 net per unserved MWh across specified cost and energy-use scenarios. Ecorys' accelerated-investment study estimates EUR 8–30 billion average annual benefits under its scenarios. The EUR 195 billion IBO figure is a historical 2025 forecast for 2024–2040, not actual expenditure. These estimates must not be blended into a measured 2026 damage total.

- **Illustrative midpoint:** EUR 25 billion is the midpoint of the BCG range. Per-household and daily divisions are illustrative comparisons, not household bills or observed losses. The channel percentages and dashboard annual trajectories are authored assumptions. Enexis separately reported over 85,000 homes without immediate capacity in September 2026; a national 180,000 extrapolation is not verified.
- **Queue capacity is not simultaneous demand:** The autumn 2026 LAN report records **15,498 regional demand requests totaling 9.986 GW**, alongside **34.2 GW demand and 26.1 GW feed-in** in TenneT's queue. These are requested transport rights in separate directions. NBNL explains that TenneT's direct-customer and regional-customer queues do not overlap. The repository's former **12–16 GW net backlog** had no reproducible deduplication method and has been withdrawn; a storage-needs scenario cannot establish which applications are duplicates.

![Figure 26 — Study Estimate with Authored Economic Channels & Separate Directional Queue Applications](../../assets/figures/fig26_nl_congestion_cost_25b_and_76gw_scale.svg)

### Four Authored Economic Channels Applied to a Study Range

| Authored Channel & Mechanism | Assumed Share | Illustrative Annual Band | Study Context; Allocation Not Verified |
| :--- | :---: | :---: | :--- |
{chr(10).join(chan_rows)}

### Six Regional Dutch Grid Scarcity & Economic Exposure Profiles

| Regional Corridor | Grid Operators | Postcode Scarcity | Headline Queue / Stress Metric | Primary Physical & Economic Damage Drivers |
| :--- | :--- | :--- | :--- | :--- |
{chr(10).join(reg_dmg_rows)}

> [!TIP]
> **Reading Roadmap Across Volumes 02–07:** Having established *what* grid congestion is, *who* it affects, and the scope of published economic estimates, **Volume 02** explains how the Dutch electricity market and **EDSN** clearinghouse operate; **Volume 03** maps all `119` Enexis substations plus the **PowerUp Drenthe 2026 *DON-Regio* smart prioritization case study**; **Volume 04** explores authored industrial, thermal and battery-control scenarios; **Volume 05** derives the multi-voltage graph and **AC DistFlow** switching physics; **Volume 06** benchmarks `6` peer countries, ranks the **MCDA Top-5 portfolio**, and catalogs all **`33` interventions**; and **Volume 07** documents the `8` JSON schemas (`65` core columns), `76` reviewed claim records, and `112`-term trilingual glossary.
"""
    md = katexify_md(md)
    return {
        "vol": "01",
        "stem": SERIES_FILES[0][1],
        "title": "Volume 01: Problem Description, Stakeholder Impact & National Grid Scarcity Anatomy",
        "subtitle": "Physical and Contractual Context, Study Estimates, Directional Queues and Unverified Postcodes",
        "kpis": [
            ("€10B–€40B/yr", "BCG study estimate; scope applies"),
            ("93.96% PC6", "Unverified demand-flag snapshot"),
            ("15,498", "Regional demand requests, H1 2026"),
            ("2026–2035", "Scheduled investment horizon"),
        ],
        "markdown": md,
    }


def build_volume_02() -> Dict[str, Any]:
    kt = lambda s: katexify_md(s, escape_pipes_for_table=True)
    edsn_rows = [
        f"| **`{m['code']}`** | **{kt(m['title_ennl'])}** | `{m['badge']}` | {kt(m['body_ennl'])} |"
        for m in EDSN_PLATFORMS
    ]
    sup_rows = [
        f"| **{s['name']}** | {kt(s['brands'])} | `{s['share_pct']:.1f}%` | {kt(s['customers_est'])} | {kt(s['hq_owner'])} |"
        for s in SUPPLIER_MARKET_SHARE
    ]
    gen_rows = [
        f"| **{kt(g['source_ennl'])}** | `{g['twh']:.1f} TWh` | `{g['share_pct']:.1f}%` | *{kt(g['source_nl'])}* |"
        for g in GENERATION_MIX_2025
    ]
    ent_rows = [
        f"| **{e['name']}** | `{e['role']}` | {kt(e['ownership'])} | `{e['share_metric']}` | {kt(e['congestion_role'])} ([Portal]({e['url']})) |"
        for e in MARKET_ENTITIES
    ]

    md = rf"""# Volume 02: The Dutch Energy Industry, Market Unbundling & EDSN Digital Spine

{nav_header("02", "Statutory Unbundling (Wet VET & 2026 Energiewet), EDSN / MFFBAS Clearinghouse, Allocatie 2.0, Indicative Shares & 24-Entity Directory", "[Standalone Market Guide (`pages/energy_market_nl.html`)](../../pages/energy_market_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Main Atlas Tab 09 (`index.html`)](../../index.html) • [JSON Dataset (`data/nl_energy_market_and_edsn.json`)](../../data/nl_energy_market_and_edsn.json)")}

---

## 1. Statutory Unbundling: *Splitsingswet* (2006) & The 1 January 2026 *Energiewet*

Effective congestion mitigation in the Netherlands is impossible without understanding the legal boundary between **regulated public grid infrastructure** and **competitive commercial energy markets**. Under the Dutch *Wet onafhankelijk netbeheer* (*Splitsingswet*, 2006) and the unified **Dutch Energy Act (*Energiewet*)**—which entered into force on **1 January 2026**, replacing both the *Elektriciteitswet 1998* and *Gaswet 2000*—no grid operator may generate, trade, or supply electricity or gas, nor belong to a commercial holding group that does.

The **1 January 2026 *Energiewet*** modernized four pillars directly relevant to grid congestion:
1. **Cable pooling:** Eligible parties may share a connection under applicable conditions. The catalog describes the mechanism; the former universal threshold and precise article attribution are not relied on here.
2. **Codified Data & Digital Clearinghouse Governance (*Gegevensuitwisseling*):** Elevates data exchange, smart-meter privacy, automated `Contract Einde Register (CER)` switching, and decentralized asset registration to statutory duties executed via **EDSN** and **MFFBAS**.
3. **Active Customer, Aggregator (`CSP`) & Sub-Metering Rights (`MLOEA`):** Grants households and businesses an explicit legal right to contract an independent aggregator/flexibility provider alongside their primary retail supplier on a single physical connection.
4. **Flexible access instruments:** Time-duration, time-block, group and congestion-management products have distinct code and contractual conditions. They should not all be attributed to one statutory provision or treated as universally available.

![Figure 05 — Geography of the Six Dutch Regional DSOs (RNBs), Net-op-Net Enclaves & Industrial GDS](../../assets/figures/fig05_nl_dso_concession_geography_map.svg)

---

## 2. Physical 50 Hz Infrastructure vs. Commercial Wholesale & Retail Value Chain

As depicted in Figure 06, every kilowatt-hour consumed in the Netherlands travels simultaneously along two decoupled pathways:

- **Pathway A — Regulated Physical Delivery (`50.00 Hz` Monopolies):**
  - **TenneT Holding B.V. (`100%` Ministry of Finance):** Operates onshore `110 / 150 / 220 / 380 kV` grids (`271` areas), cross-border interconnectors (`NorNed`, `COBRAcable`, `BritNed`, DE/BE ties), and the `2 GW` HVDC offshore *Net op Zee* grid, maintaining real-time `50.00 Hz` Area Control Error (`ACE`) via `FCR`, `aFRR`, and `mFRR` reserves.
  - **Six regional DSOs:** Liander, Enexis Netbeheer, Stedin, Westland Infra, Coteq Netbeheer and N.V. RENDO operate regional networks. The previously displayed exact market shares lack a common verified denominator and are withdrawn. Coteq and RENDO have embedded network interfaces relevant to the DON-Regio illustration; province fills are not legal concession boundaries.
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
| **Tariff Basis (proposals, October 2026)** | Current connection/fuse tiers; proposed time-dependent tariffs target **1 January 2029** | Contracted and peak-power components; proposed regional time-dependent tariffs target **1 January 2028** |
| **Metering Regime** | DSO smart meter read via EDSN **`P4`** (`D+1`) or local user **`P1`** port (`1 s` real-time) | Mandatory ACM-certified ***Meetverantwoordelijke* (`MV`)** (*Kenter*, *Fudura*, *TUMS*) |
| **Congestion Queue Exposure** | Small-user connections may also face capacity queues following the July 2026 transition; net-metering ends 1 January 2027 | Transport agreements and conditional congestion-management obligations apply; there is no blanket duty for every >=1 MW customer to bid on GOPACS |

---

## 3. Deep Dive: EDSN (*Energie Data Services Nederland*) & MFFBAS Spine

EDSN provides shared energy-data services for Dutch network operators, while MFFBAS supports market-process governance. Connection-register records, active connections and eligible electricity smart meters are different populations. The repository does not use the former 16.4M/18.3M figures as a verified common-denominator telemetry inventory.

![Figure 07 — EDSN & MFFBAS Clearinghouse Architecture: C-AR, Allocatie 2.0 (cSMA), MLOEA & GOPACS](../../assets/figures/fig07_edsn_mffbas_allocatie20_spine.svg)

### Six Core EDSN & MFFBAS Platforms Enabling Flexibility

| Platform Code | Official System Name | Operational Scale | Engineering & Market Role in Congestion Mitigation |
| :--- | :--- | :--- | :--- |
{chr(10).join(edsn_rows)}

> [!NOTE]
> **Allocation 2.0:** EDSN reports the final rollout tranche on 1 May 2026. Quarter-hour allocation improves settlement using eligible smart-meter data. It is not a public telemetry feed, does not itself control devices, and does not imply that all electricity/gas EANs are electricity smart meters. Access and processing require the applicable authorizations.

---

## 4. Indicative Market-Share Estimates, CBS Generation Balance & Entity Directory

The generation table uses the cited CBS 2025 electricity balance. Supplier, dynamic-contract and DSO shares use different denominators and lack complete dated source derivations here: the former 72% retail concentration and 12% dynamic-contract figures remain unverified. Tables displaying these estimates are illustrative, not audited market measurements.

![Figure 08 — Dutch Retail Supplier Groups, CBS 2025 132.0 TWh Generation Mix & Contract Modalities](../../assets/figures/fig08_nl_market_shares_and_132twh_mix.svg)

### Retail Electricity Supplier Parent Groups (2025/2026 Synthesis)

| Parent Group | Brand Context | Unverified Share Estimate | Unverified Customer Estimate | Ownership Context |
| :--- | :--- | :---: | :--- | :--- |
{chr(10).join(sup_rows)}

### CBS 2025 National Electricity Generation Mix (`132.0 TWh` Record)

| Generation Source | 2025 Output | Share (`%`) | Structural & Grid Congestion Role |
| :--- | :---: | :---: | :--- |
{chr(10).join(gen_rows)}

### Complete 24-Entity Dutch Energy Ecosystem Directory

| Institution / Company | Market Role | Ownership Context | Scale Requiring Source Review | Descriptive Scope & Portal |
| :--- | :--- | :--- | :--- | :--- |
{chr(10).join(ent_rows)}
"""
    md = katexify_md(md)
    return {
        "vol": "02",
        "stem": SERIES_FILES[1][1],
        "title": "Volume 02: The Dutch Energy Industry, Market Unbundling & EDSN Digital Spine",
        "subtitle": "Wet VET & 2026 Energiewet, EDSN / MFFBAS (Allocatie 2.0 & MLOEA), Indicative Shares & 24-Entity Directory",
        "kpis": [
            ("1 Jan 2026", "Energiewet In Force"),
            ("EDSN / MFFBAS", "Data services and market governance"),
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

    kt = lambda s: katexify_md(s, escape_pipes_for_table=True)
    pu_track_rows = [
        f"| **`{t['id']}`** | **{kt(t['title_ennl'])}** | {kt(t['covered_evidence_ennl'])} | {kt(t['gap_delta_ennl'])} |"
        for t in CHALLENGE_TRACKS
    ]
    don_wp_rows = [
        f"| **`{w['id']}`** | **{kt(w['municipality'])}** (`{','.join(w['station_codes'])}`) | {kt(w['title_ennl'])} | `{w['mw_unlocked']:.1f}` | `€{w['capex_eur_m']:.1f}M` |"
        for w in DON_WORK_PACKAGES
    ]
    rec_rows = [
        f"| **`{r['id']}`** | **{kt(r['metric_en'])}** | {kt(r['hackpack_val'])} | {kt(r['repo_val'])} | {kt(r['reconciliation_en'])} |"
        for r in BASELINE_RECONCILIATION
    ]
    don_tot_mw = sum(float(w["mw_unlocked"]) for w in DON_WORK_PACKAGES)
    don_tot_homes = sum(int(w["homes_eq"]) for w in DON_WORK_PACKAGES)
    don_tot_capex = sum(float(w["capex_eur_m"]) for w in DON_WORK_PACKAGES)
    don_tot_avoid = sum(float(w["avoided_damage_eur_m"]) for w in DON_WORK_PACKAGES)

    md = rf"""# Volume 03: Regional GIS Congestion Atlas — Enexis's Five Provinces, DON-Regio & 119 Substations

{nav_header("03", "OpenStreetMap HV/MS Switchyard Census, Regio Zuid & Regio Noord Cartography, PowerUp Drenthe DON-Regio Case Study & 119-Station Register", "[Main Atlas Tab 01 & Tab 04 (`index.html`)](../../index.html) • [PowerUp Drenthe & DON-Regio (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Standalone Map Widget (`assets/enexis_congestion_map_inline_widget.html`)](../../assets/enexis_congestion_map_inline_widget.html) • [Stations CSV (`data/enexis_hs_ms_stations_ip2026_matrix.csv`)](../../data/enexis_hs_ms_stations_ip2026_matrix.csv)")}

---

## 1. Station Reference Locations and Spatial Checks (`119` Records)

The station capacity and flexibility fields were reconciled against the official IP 2026 appendices. The **119 assessment records represent 118 physical locations**. Coordinates provide approximate reference locations; province-membership checks do not establish survey accuracy or zero-metre parcel error. Appendix 10.4 contains 118 scarcity entries: the local Vierverlaten 20 status is inherited from Vierverlaten 10 and must be distinguished from a directly published entry.

Four structural insights govern spatial interpretation across the `119` records:
1. **119 assessment records at 118 locations:** Vierverlaten 10 kV and 20 kV share a mapped site. This record count does not establish 120 commissioned operational stations; additional project status requires dated operator evidence.
2. **Upstream constraints:** The official scarcity appendix has **114/118 TenneT phase-2 demand entries**. Including the inherited Vierverlaten 20 record gives **115/119** locally. Of 83 locally phase-0 records, 82 have TenneT phase 2; **Eemshaven Midden has TenneT phase 1**. The locally scarce records with TenneT phase 0 are **Eemshaven Oost, Meeden and Weiwerd**.
3. **Switchgear bay constraints (`{len(tekort_rows)}` stations):** The 17 directional records concern `EHAVM`, `EHAVO`, `WEW`, `MSKZ`, `ESDV`, `LS`, `CU`, `DTO`, `OS`, `UD`, `WDT` and `CALF`. Energy redispatch cannot itself create a physical switchgear bay; connection solutions require station-specific engineering.
4. **Embedded *Net-op-Net* Regional DSO Enclaves (`{len(enclave_rows)}` Interface Stations):** Six Enexis stations feed downstream municipal DSOs: **Coteq Netbeheer** behind `Almelo Mosterdpot (AMLM)`, `Almelo Urenco (AMLU)`, `Goor (GO)`, and `Oldenzaal (ODZ)`; and **N.V. RENDO** behind `Hoogeveen (HGV / OS Riegmeer)` and `Steenwijk (SW)`.

![Figure 09 — 119 Approximate Station Reference Points, 20 Industrial Clusters & Flex Halos](../../assets/figures/fig09_enexis_full_119_osm_substations_atlas.svg)

---

## 2. Regional Deep Dive A — *Regio Zuid* (Noord-Brabant & Limburg)

*Regio Zuid* (`61` stations across TenneT's `150 kV` southern pockets and `380 kV` Geertruidenberg–Tilburg–Eindhoven–Maasbracht corridor) is the undisputed epicenter of Enexis demand congestion, accounting for **`75.7%` (`947.7 MW` of `1,252.6 MW`)** of Enexis's 2026 *afname* deficit and **`82.8%` (`493,865 MWh` of `596,385 MWh`)** of 2026 flexibility volume:

- **West-Brabant planning volumes:** Moerdijk has 66.1 MW first-year demand deficit and 124,516 MWh theoretical annual 2026 demand flex, followed by Geertruidenberg (68.3 MW; 66,976 MWh) and Roosendaal Borchwerf (50.0 MW; 61,687 MWh). The annual ratio does not establish chronic or contiguous congestion; MW and MWh use different investment assumptions.
- **Brainport and Kempen planning context:** The IP2026 records rising pre-investment demand deficits at several stations. A withdrawn congestion notice does not by itself prove transformer commissioning; the date and reason require the individual notice. Hapert has a 279.6 MW modeled 2035 feed-in deficit.
- **Central & South Limburg (`Buggenum*`, `Venray*`, `Horst*`, `Weert`, `Graetheide`):** `Buggenum*` (`BGN`) carries the **largest single-station MW deficit in Enexis (`119.2 MW` in 2026 → `151.9 MW` in 2035)**, while `Weert` hosts Enexis's flagship **`Pannenweg II` `GTO`** (`14` SMEs) and `Venray*` becomes Enexis's `#1` 2035 *opwek* flex bottleneck (`48,313 MWh`).

![Figure 10 — Noord-Brabant & Limburg Scarcity Epicenter: 61 Substations & Southern Industrial Corridors](../../assets/figures/fig10_regio_zuid_brabant_limburg_atlas.svg)

---

## 3. Regional Deep Dive B — *Regio Noord* (Groningen, Drenthe & Overijssel)

*Regio Noord* (`58` records across TenneT's `110 kV` Friesland–Groningen–Drenthe–Overijssel grid and `220/380 kV` Eemshaven–Meeden–Zwolle–Hengelo backbone) combines heavy coastal chemical/data-center corridors, utility-scale ground-mounted solar (*zonneweides*), seasonal agro-food campaigns, and embedded *net-op-net* DSO enclaves:

- **Groningen Coastal Hub & Agro-Corridor (`Eemshaven`, `Weiwerd`, `Vierverlaten`, `Stadskanaal`):** While GW-scale offshore wind landing and electrolyzers at *Eemshaven* connect directly to TenneT `220/380 kV`, Enexis `Vierverlaten 10 kV` (`VVL10`, feeding West-Groningen and *Cosun Beet Company*'s autumn sugar-beet campaign) surges from `22,257 MWh` flex in 2026 to **`99,179 MWh` in 2030** (`#1` single-station flex volume in 2030!). `Weiwerd` (`19.0 MW`) is a rare pure-Enexis local *afname* bottleneck (`Fase 2 met CM` locally while TenneT demand is `Fase 0`).
- **Drenthe Solar Export Belt (`Bargemeer/Emmen`, `Marsdijk`, `Hoogeveen`, `Meppel`):** Ground-mounted peat-colony solar parks push Drenthe's *opwek* deficit from `25.9 MW` (`2026`) to **`273.9 MW` (`2035`)**, while `Meppel` (`20.4 → 46.2 MW`) and `Veenoord` (`15.8 → 29.7 MW`) anchor industrial demand scarcity.
- **Overijssel — Regio Zwolle & Twente Enclaves (`ZLH/ZLF`, `Almelo Urenco`, `Ommen Dante`):** `Almelo Urenco` (`38.6 MW`, `29,627 MWh`) and `Zwolle Hessenweg` (`ZLH`, coupled to the *Hessenpoort* `CEURZ` Smart Energy Hub) lead regional *afname* scarcity, with `Coteq` and `RENDO` operating embedded municipal grids behind six interface stations.

![Figure 11 — Groningen, Drenthe & Overijssel: 58 Station Records, Solar Belt & Net-op-Net Enclaves](../../assets/figures/fig11_regio_noord_gr_dr_ov_atlas.svg)

---

## 4. Ten-Year Trajectory (`2026–2035`), *Ingetrokken* Taxonomy & `IBN` Cliff

A withdrawn congestion investigation (*ingetrokken onderzoek*) can reflect changed demand, scope, institutional responsibility or reinforcement. Withdrawal alone does not establish completed construction, cancelled speculative demand or a boundary transfer. The former station-specific causal examples require individual dated notices and are not treated as verified here.

![Figure 12 — Enexis 2026–2035 Deficit Growth, Post-2030 IBN Cliff & Directional MWh Flex Shift](../../assets/figures/fig12_provincial_deficits_and_ibn_cliff_2026_2035.svg)

---

## 5. Applied Regional Case Study: PowerUp Drenthe (`12–13 Nov 2026`) & Track 5 *DON-Regio Beslismodel*

The [PowerUp Drenthe page](../../pages/powerup_drenthe.html) paraphrases the five broad public tracks of **PowerUp Drenthe, 12–13 November 2026**, a 30-hour online event. The [official portal](https://www.powerup-drenthe.nl/) names Provincie Drenthe, TenneT, Enexis, RENDO and Netbeheer Nederland as partners. It does not establish the repository's former per-track owner mapping, exact clock timetable, submission format or formal scoring weights. Participant-pack contents and eligibility of pre-existing work were not verified in the sources checked on 30 October 2026.

- **Available evidence:** Coverage percentages have been removed. The page distinguishes public track summaries from authored preparations and lists missing inputs without claiming official readiness scores.
- **Track 5 DON-Regio scenario:** The repository selects 21 core records within the 43 Drenthe/Overijssel records and ten authored work packages. Their sums (+{don_tot_mw:.1f} MW, {don_tot_homes:,} home equivalents, EUR {don_tot_capex:.1f}M assumed CapEx and EUR {don_tot_avoid:.1f}M assumed avoided loss) are scenario inputs and outputs, not secured capacity, quotes or measured benefits.
- **Ten bounded hackathon concepts:** The [focused review and preserved ballots](../fact-check/hackathon/FINAL_REPORT.md) assess WIN-01..WIN-10 for an expert team using public or synthetic data. No AERIUS zero-deposition finding, field compression benefit, subsidy award or winning probability is established. Final group votes are separate from adjustable personal preference scores.

![Figure 27 — Public Hackathon Tracks and Illustrative DON Planning Inputs](../../assets/figures/fig27_powerup_drenthe_don_regio_beslismodel_map.svg)

### Five Public Track Summaries and Authored Preparation

Track ownership and detailed challenge briefs require organizer confirmation.

| Track | Public Scope (Paraphrased) | Repository Inputs | Authored Next Step |
| :--- | :--- | :--- | :--- |
{chr(10).join(pu_track_rows)}

### Illustrative Planning Exercise — Ten Geographic Scenarios

All numerical package inputs are authored. They are not operator project commitments, legal priority decisions, capacity awards or cost quotations. Geographic proximity does not establish an electrical boundary; Enexis IP2026 distinguishes Wijster (TenneT/Enexis, no RENDO role) from Riegmeer (RENDO, no Enexis role).

| Package | Geographic Context | Illustrative Scenario | Assumed MW | Assumed CapEx |
| :--- | :--- | :--- | :---: | :---: |
{chr(10).join(don_wp_rows)}

### Evidence Notes and Unverified Historical Pack Attribution

| ID | Metric / Parameter | Historical Pack Attribution | Current Source Context | Interpretation Limits |
| :--- | :--- | :--- | :--- | :--- |
{chr(10).join(rec_rows)}

---

## 6. Complete Province-by-Province Register of All `119` Enexis HS/MS Stations

{chr(10).join(prov_sections)}
"""
    md = katexify_md(md)
    return {
        "vol": "03",
        "stem": SERIES_FILES[2][1],
        "title": "Volume 03: Regional GIS Congestion Atlas — Enexis's Five Provinces, DON-Regio & 119 Substations",
        "subtitle": "Approximate Station Locations, Regio Zuid & Noord Plates, PowerUp Drenthe DON-Regio Model & 119-Station Ledger",
        "kpis": [
            ("119 / 119", "Approximate station reference points"),
            ("115 / 119", "Local phase-2 records; one inherited"),
            ("21 DON-Core", "RENDO + Enexis + TenneT"),
            (f"+{don_tot_mw:.1f} MW", "10 authored DON scenarios"),
        ],
        "markdown": md,
    }


def build_volume_04() -> Dict[str, Any]:
    _, stations, clusters = load_spatial_datasets()
    tri = audit_industrial_clusters_triangulation(clusters)
    df_unmit = simulate_iec60076_dunkelflaute_aging(False)
    df_hyb = simulate_iec60076_dunkelflaute_aging(True)

    kt = lambda s: katexify_md(s, escape_pipes_for_table=True)
    cl_rows = []
    for c in clusters:
        cl_rows.append(
            f"| **{kt(c['cluster_or_park_name'])}** ({c['province']}) | `{c['grid_operator_domain']}` | `{c['est_existing_load_mw_range']}` | **`+{float(c['electrification_add_mw_2030_2035']):,.0f} MW`** | ${float(c['process_co2_fraction_psi']):.2f}$ | {kt(c['primary_decarbonization_tech'][:44])} |"
        )

    md = rf"""# Volume 04: Illustrative Industrial, Thermal and Battery-Control Scenarios

{nav_header("04", "20 Authored Cluster Estimates, Synthetic Thermal and Voltage Models, Policy Context and Derived Planning Ratios", "[Main Atlas Tab 03 (`index.html`)](../../index.html) • [Congestion & Simulators (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Technical Monograph (`docs/Enexis_Grid_Congestion_Technical_Report.md`)](../../docs/Enexis_Grid_Congestion_Technical_Report.md)")}

---

## 1. Nine Interlocking Drivers of Dutch Distribution Congestion

Distribution scarcity across Enexis's five provinces is driven not by a single shock, but by **nine simultaneous supply, demand, physical, and market shifts**:
1. **Distributed solar:** Export can stress rural MV and residential LV networks. The repository's selected coincidence factors are modeling assumptions, not measured simultaneity for all national PV installations.
2. **Industrial heat and feedstock electrification:** Candidate technologies include e-boilers, heat pumps, furnaces and electrolysis. The repository's 9,640 MW across 20 clusters is an authored scenario, not a verified investment pipeline.
3. **Residential and commercial heat pumps:** Installed-unit statistics include multiple technologies and uses. Air-to-air equipment counts do not establish that every unit supplies winter heating, is unregistered with a DSO or switches simultaneously. Peak demand requires operating profiles and temperature-dependent performance.
4. **Passenger EV & Heavy-Duty E-Truck Synchronization:** Unmanaged `11 kW` AC home charging at `17:30–20:00` plus `350–1,000 kW` `MCS` logistics depots along the `A67`, `A16`, `A73`, `A2`, and `A1` corridors.
5. **Hyperscale Data Centers, Cold-Stores & Agro-Food Campaigns:** High-load-factor digital loads plus seasonal `3,200 h/yr` autumn-winter sugar-beet and potato-starch processing peaks (*Cosun Vierverlaten*, *Avebe*).
6. **Upstream TenneT constraints:** The local matrix has 115/119 phase-2 demand classifications including one inherited co-located record. This does not prove every downstream request is impossible until 2030–2035.
7. **Static `GTV` Hoarding (*Spookcapaciteit*) & Switchgear Bay Shortages (`12` `Tekort MS velden` stations).**
8. **Delivery constraints:** Permitting, land, staffing and equipment can constrain reinforcement; the 430-neighborhood planning difference is not a count of 2025 execution deferrals.
9. **Post-2027 net-metering change and control incentives:** Common price signals can synchronize flexible devices. The extent depends on controls and profiles; unity coincidence and mandatory local droop are not established.

---

## 2. Industrial Electrification (`20` Clusters) & Illustrative Process-$\text{{CO}}_2$ Sensitivity

The **20 industrial cluster profiles are authored scenarios**. Their 2,408 MW existing and 9,640 MW additional loads are not independently reconstructed from facility emissions, operating hours or committed project identifiers. The pipeline groups these input estimates by operator domain and demonstrates sensitivity to assumed process-emission fractions. Its back-calculation does not validate the inputs. Statistical disclosure rules are dataset-specific and do not establish general legal permission or GDPR compliance.

$$
\hat{{P}}_{{\text{{elec,add}},k}} = \frac{{E_{{\text{{CO}}_2,k}} \cdot (1 - \psi_{{\text{{proc}},k}})}}{{\text{{EF}}_{{\text{{fuel}},k}}}} \cdot \frac{{\eta_{{\text{{boiler}},k}}}}{{\text{{COP}}_{{\text{{process}},k}} \cdot H_{{\text{{op}},k}} \cdot 3.6 \times 10^{{-3}}}}
$$

**Units and provenance:** In this illustrative equation, $E_{{\text{{CO}}_2,k}}$ is in **tonnes CO2 per year**, the fuel factor is in **kg CO2/GJ**, and operating hours are in **h/year**; efficiency and COP are dimensionless. The factor $3.6 \times 10^{{-3}}$ combines 3.6 GJ/MWh with the tonne-to-kilogram conversion. If emissions were entered in kg, this factor would instead be 3.6. The repository derives its comparison from assumed MW inputs; it does not independently ingest facility emissions, operating hours and efficiencies to validate those MW.

1. **Illustrative operator-domain allocation:** The authored 9,640 MW additional-load scenario is split across TenneT, private GDS, mixed sites and regional networks. This classification does not establish committed projects or the connection point of each actual facility.
2. **Sensitivity to process emissions:** The model illustrates why combustion and process emissions differ. Its process fractions and fuel factors are assumptions; back-calculating from an already assumed MW input is not independent evidence of an avoided error. Plant-specific energy balances, operating hours and technology efficiencies would be needed.
3. **Corporate context:** Closures, ownership and project decisions require dated company or authority announcements. The source leads in the cluster dataset do not establish every listed transaction, and do not prove congestion caused a closure.

![Figure 13 — 20 Industrial Clusters: Operator Domain Split (+9,640 MW) & Authored Process-CO₂ Sensitivity](../../assets/figures/fig13_industrial_20clusters_domain_and_co2_bias.svg)

### Authored 20-Cluster Scenario Matrix — Source Derivations Unverified

| Cluster (`Province`) | Assumed Domain | Authored Existing Range | Authored Additional MW | Assumed Process Fraction | Candidate Technology |
| :--- | :--- | :---: | :---: | :---: | :--- |
{chr(10).join(cl_rows)}

---

## 3. Winter *Dunkelflaute* Transformer Physics (`IEC 60076-7` `72 h` `-10 °C` ODE)

This **illustrative thermal scenario** uses a 72-hour, -10 °C ambient profile, a 180-minute oil time constant, a 7-minute winding time constant and an assumed +12 K enclosure increment. These parameters are project assumptions, not measured Dutch transformer characteristics or KNMI observations. The simplified model illustrates sensitivity to loading; it cannot certify safe operation or predict a transformer failure.

$$
\tau_{{\text{{oil}}}} \frac{{d\theta_{{\text{{oil}}}}}}{{dt}} = \Delta\theta_{{\text{{oil,R}}}} \left(\frac{{1 + R_{{\text{{loss}}}} K(t)^2}}{{1 + R_{{\text{{loss}}}}}}\right)^{{x}} - \bigl(\theta_{{\text{{oil}}}}(t) - \theta_{{\text{{amb}}}}(t) - \Delta T_{{\text{{enc}}}}\bigr)
$$

- **Unmitigated model case:** Assumed loading of `1.18 p.u.` outside the evening peak and `1.72 p.u.` at the peak gives a modeled hot spot of **`{df_unmit.peak_hotspot_c:.2f} °C`**, with **`{df_unmit.hours_above_140c_bubble_limit:.2f} hours` above the selected `140 °C` screening reference**. The model's relative-aging integral is `{df_unmit.equivalent_aging_days_lost:,.1f}` equivalent reference days; this is not measured remaining life or evidence of inevitable flashover. Bubble formation also depends on insulation moisture, gas content and pressure.
- **Hybrid model case:** An assumed `0.78 p.u.` load cap gives **`{df_hyb.peak_hotspot_c:.2f} °C`** and `{df_hyb.equivalent_aging_days_lost:.2f}` equivalent reference days. The separate Dalen field trial reported a local 10–25% evening electricity-peak reduction at approximately 40% participation; it did not validate these transformer temperatures or a universal frost cutover threshold.

![Figure 14 — 72-Hour (-10 °C) Transformer Hot-Spot Ratcheting vs. Bivalent Hybrid Gas Peak-Shaving](../../assets/figures/fig14_iec60076_72h_dunkelflaute_thermal_curve.svg)

---

## 4. 1 Jan 2027 *Salderingsregeling* Repeal & Dynamic-Tariff `VPP` Battery Herding

Residential net-metering ends on 1 January 2027. Household battery adoption and operating responses remain uncertain. The following authored scenarios illustrate possible saturation and synchronization effects; they do not establish inevitable feeder failures.
1. **Battery saturation scenario:** A small battery may fill before the solar peak, reducing its ability to absorb later exports. Saturation time depends on capacity, state of charge, weather and control policy; the figure's `10:15` time is an authored example.
2. **Synchronized-control scenario:** Common price signals can align charging or discharging and worsen a local constraint. The figure's `272.8 V` and `248.8 V` values are illustrative feeder-model outputs, not measured HomeWizard/Zonnedimmer results or guaranteed voltage limits. Local inverter control can help, subject to network parameters, device capability and applicable settings.

![Figure 15 — Home-Battery Saturation Cliffs & Dynamic-Tariff VPP Herding vs. Autonomous P(U)/Q(U) Droop](../../assets/figures/fig15_post2027_saldering_vpp_herding_vs_droop.svg)

---

## 5. Derived Equivalent-Hour Ratios and Energy Concentration

The ratio below is a screening statistic. Here, records require a first demand-deficit year of 2026 and positive 2026 demand-flex energy and MW. The two source tables use different investment assumptions, so the ratio cannot establish a chronological event length or a battery recharge window.

$$
H_{{\text{{eq}},s}} = \frac{{E_{{\text{{flex}},s}}}}{{\Delta P_s}} \quad \left[\frac{{\text{{MWh/yr}}}}{{\text{{MW}}}} = \text{{h/yr}}\right]
$$

- **Low equivalent-hours band** ($H_{{\text{{eq}}}} < 50\text{{ h/yr}}$): A screening ratio only; the timing and height of individual events are unknown.
- **Middle equivalent-hours band** ($50 \le H_{{\text{{eq}}}} \le 400\text{{ h/yr}}$): Does not establish a daily cycle or suitability for four-hour storage.
- **High equivalent-hours band** ($H_{{\text{{eq}}}} > 400\text{{ h/yr}}$): The selected 12 records hold approximately 78.8% of the dataset's 2026 demand-flex energy. This does **not** establish contiguous multi-day congestion or absence of overnight recharge. The numerator includes planned investments while the deficit series has different assumptions; use matched chronological profiles before sizing flexibility or reinforcement.

![Figure 16 — Derived Equivalent-Hour Bands and Planning-Data Concentration](../../assets/figures/fig16_heq_regimes_and_lorenz_gini_curves.svg)
"""
    md = katexify_md(md)
    return {
        "vol": "04",
        "stem": SERIES_FILES[3][1],
        "title": "Volume 04: Illustrative Industrial, Thermal and Battery-Control Scenarios",
        "subtitle": "20 Authored Cluster Estimates, Synthetic Thermal and Voltage Models and Derived Planning Ratios",
        "kpis": [
            ("+9,640 MW", "Authored 20-cluster input"),
            ("20 clusters", "Input derivations unverified"),
            (f"{df_unmit.peak_hotspot_c:.1f} °C", "Synthetic 72h model hot spot"),
            ("78.8% MWh", "Annual demand-MWh share; no duration inference"),
        ],
        "markdown": md,
    }
