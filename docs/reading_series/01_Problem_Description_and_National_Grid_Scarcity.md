# Volume 01: Problem Description, Stakeholder Impact & National Grid Scarcity Anatomy

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 01 of 07)**  
> **Scope:** Physical and Contractual Context, Study Estimates, Directional Queues and Unverified Postcode Snapshot  
> **Matching Print Edition:** [`01_Problem_Description_and_National_Grid_Scarcity.pdf`](./01_Problem_Description_and_National_Grid_Scarcity.pdf) • **Interactive Companions:** [Starting Portal (`pages/start.html`)](../../pages/start.html) • [Cost & Scale Bento (`pages/congestion_scale_dashboard.html`)](../../pages/congestion_scale_dashboard.html) • [Congestion & Top-5 (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [3D Twin (`pages/grid_congestion_3d.html`)](../../pages/grid_congestion_3d.html) • [Main Atlas (`index.html`)](../../index.html)  
> **Series Navigation:** Series Start | [README Index](../../README.md) | [Vol 02 →](./02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.md)
> **Evidence review (30 October 2026):** [Findings and limitations](../fact-check/FINAL_REPORT.md). Source observations, study estimates and authored scenarios are different evidence classes. Postcode percentages and unsourced market-share estimates remain unverified; simulations are not field results.


---

## 1. Executive Summary: Why a 99.996%-Reliable Grid Hit a Structural Wall

The Netherlands operates one of the most reliable underground electricity networks in the world, historically achieving **$> 99.996\%$ supply availability** (`<22 minutes` annual outage duration per customer). Yet between 2019 and 2026, Dutch electricity infrastructure transitioned from abundant passive headroom into acute, nationwide **transport scarcity (*netcongestie*)**.

Grid congestion is **not** a shortage of annual electricity generation—in 2025, Dutch power generation reached an all-time record of **`132.0 TWh`**, with wind and solar supplying **`45.0%`** (`59.4 TWh`; $> 50\%$ total renewables). Rather, *netcongestie* is a **spatial, thermal, voltage, and contractual bottleneck** inside the transformers, switchgear bays, and underground cables that transport power at simultaneous peak moments:

- **Unverified postcode snapshot:** The repository retains percentages of 93.96% demand and 72.14% feed-in flags across 462,940 postcode records. The raw dated export was unavailable for reproduction. These are neither customer counts nor proof that every connection in a colored postcode is impossible.
- **Enexis planning footprint:** The IP2026 matrix has 119 assessment records. Non-coincident pre-investment demand deficits sum to 1,252.6 MW for first deficits in 2026 and 2,852.8 MW in 2035; feed-in sums are 248.7 and 2,228.3 MW. The 596,385 MWh annual 2026 theoretical flex quantity already accounts for planned investment and is not procured or delivered flexibility.
- **Human and economic queues:** Enexis reported 11,128 queued large-user requests in H1 2026 and over 85,000 homes without immediate capacity in September 2026. These have different scopes and dates; the home figure is not an annual flow. National regional-operator demand queues contained 15,498 requests at H1 2026.

> [!IMPORTANT]
> **Physical and contractual limits:** Congestion depends on coincident demand, voltage, equipment and transport-right conditions. The simplified examples below illustrate mechanisms; their load percentages are authored scenarios, not national measurements or a universal legal requirement to sum all customer maxima.

![Figure 01 — Official 12-Province Netherlands Scarcity, TenneT 380 kV Backbone & Enexis Footprint](../../assets/figures/fig01_nl_12_provinces_scarcity_and_380kv_map.svg)

---

## 2. Physical & Institutional Cross-Section of a Congested Regional Grid Pocket

To understand how a national `380 kV` bottleneck translates into a waiting list for a local bakery, housing estate, or solar park—the exact system simulated in [`pages/grid_congestion_3d.html`](../../pages/grid_congestion_3d.html)—electricity must traverse four coupled physical tiers:

1. **Tier 1 — TenneT extra-high and high voltage (`380 / 220 / 150 / 110 kV`):** Upstream transmission constraints can restrict downstream capacity. A congestion classification does not decide every connection request; network studies and available transport products remain relevant.
2. **Tier 2 — Primary HS/MS stations:** The 119 assessment records include 12 stations with switchgear-bay constraints. Redispatch alone cannot add a physical bay. Transformer contingency capacity and possible connection designs require equipment-specific studies; no universal damage-free overload or construction-only remedy is inferred.
3. **Tier 3 — Medium-Voltage `10 / 20 kV` Underground Rings (`MS-T` & `MS-D`):** Cross-linked polyethylene (`XLPE`) and legacy paper-insulated (`PILC`) aluminum cables ($150\text{--}630\text{ mm}^2$) built as physical loops for fault restoration, but operated **strictly radially** via normally open switches (*netopeningen*) to preserve overcurrent relay coordination. Roughly **`~18,000` Enexis *grootverbruikers* ($> 3\times 80\text{ A}$)** connect directly here.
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
   - **Winter synthetic case:** A selected +138% peak illustrates coincident heating and charging under an assumed $-10\,^\circ\text{C}$ ambient profile; it does not predict a particular network voltage or contingency outcome.
2. **Contractual *Spookcapaciteit* (`105%` `GTV` Lock at `64%` Physical Load):**
   - The equation below is a conservative illustrative envelope assuming every included reservation coincides. Actual capacity assessments require network-specific profiles, diversity, operating limits and applicable transport terms; the equation is not a universal statutory allocation rule.

$$
\sum_{i=1}^{N} \text{GTV}_i + P_{\text{KV,auton}} \ge C_{\text{firm}}^{(N-1)} \Rightarrow \Delta C_{\text{available}} = 0\text{ MW}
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
| **Noord-Brabant** | Enexis | **Yes (Enexis)** | `100.0%` | `99.2%` |
| **Utrecht** | Stedin | No | `100.0%` | `41.2%` |
| **Flevoland** | Liander | No | `99.8%` | `94.5%` |
| **Gelderland** | Liander | No | `99.4%` | `86.0%` |
| **Noord-Holland** | Liander | No | `97.6%` | `52.8%` |
| **Zeeland** | Stedin | No | `96.5%` | `78.4%` |
| **Zuid-Holland** | Stedin / Liander / Westland | No | `94.2%` | `33.4%` |
| **Limburg** | Enexis | **Yes (Enexis)** | `92.8%` | `98.4%` |
| **Friesland** | Liander | No | `89.4%` | `91.2%` |
| **Overijssel** | Enexis / Coteq / RENDO | **Yes (Enexis)** | `84.6%` | `98.8%` |
| **Groningen** | Enexis | **Yes (Enexis)** | `76.2%` | `97.9%` |
| **Drenthe** | Enexis / RENDO | **Yes (Enexis)** | `74.8%` | `99.1%` |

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
| **`CHN-01`** • **Deferred business activity (illustrative share)** | `44%` | **`€4.4 B – €17.6 B / yr (illustrative allocation)`** | Illustrative 44% allocation of the BCG range, not a measured sector share. H1 2026 regional demand queues contain 15,498 requests/9,986 MW; TenneT demand is 34.2 GW. Queue capacity does not measure foregone national value added. |
| **`CHN-02`** • **Housing and connection delays (illustrative share)** | `24%` | **`€2.4 B – €9.6 B / yr (illustrative allocation)`** | Illustrative 24% allocation, not a measured housing share. Enexis reported over 85,000 registered new-build homes without immediate capacity in September 2026. This is not a national count of completed homes without electricity. |
| **`CHN-03`** • **Renewables and system constraints (illustrative share)** | `19%` | **`€1.9 B – €7.6 B / yr (illustrative allocation)`** | Illustrative 19% allocation. Feed-in constraints can delay generation projects. Negative wholesale prices and local congestion have different causes; neither directly measures the other's welfare cost. |
| **`CHN-04`** • **Mitigation costs and delayed electrification (illustrative share)** | `13%` | **`€1.3 B – €5.2 B / yr (illustrative allocation)`** | Illustrative 13% allocation. Backup generation, storage and demand shifting have project-specific costs. Ecorys's social valuation per unserved MWh is not the operating cost of a diesel generator. |

### Six Regional Dutch Grid Scarcity & Economic Exposure Profiles

| Regional Corridor | Grid Operators | Postcode Scarcity | Headline Queue / Stress Metric | Primary Physical & Economic Damage Drivers |
| :--- | :--- | :--- | :--- | :--- |
| **FGU Crisis Pocket (Flevoland, Gelderland, Utrecht)** | `TenneT + Liander + Stedin` | `Historical repository PC 6 aggregation — not independently reproduced` | `Part of Utrecht: connection pause from July 2026` | Stedin describes a pause for new or heavier connections in part of Utrecht. Regional postcode percentages, exact MW and dynamic-stability mechanisms require separate dated evidence. |
| **Southern High-Tech & Chemical Belt (Noord-Brabant, Limburg)** | `TenneT + Enexis Netbeheer` | `Historical repository PC 6 aggregation — not independently reproduced` | `Southern industry: planning-scenario constraints` | Enexis planning data identify demand and flexibility needs in southern stations. Repository regional sums are derived forecasts; they do not directly quantify economic loss or simultaneous regional demand. |
| **Western Metro, Port & Data-Center Belt (Noord- & Zuid-Holland)** | `TenneT + Liander + Stedin + Westland Infra` | `Historical repository PC 6 aggregation — not independently reproduced` | `Ports, urban growth and business demand` | Network constraints affect different projects and voltage levels across the western provinces. Data-centre reservations and greenhouse CHP retirement effects require project-level evidence rather than a single national multiplier. |
| **Northern Renewable Export & E-Boiler Hub (Groningen, Drenthe, Friesland)** | `TenneT + Enexis + Liander + N. V. RENDO` | `Historical repository PC 6 aggregation — not independently reproduced` | `Northern generation and industrial demand` | Renewable feed-in and industrial electrification can face different local constraints. High solar capacity per resident alone does not establish voltage violations on a specific feeder. |
| **Eastern Twente–Salland–IJsselvallei Corridor (Overijssel)** | `TenneT + Enexis + Coteq Netbeheer` | `Historical repository PC 6 aggregation — not independently reproduced` | `Overijssel: local planning and winter peaks` | Enexis's Oudleusen battery deployment addresses expected winter peaks near Ommen Dante. It is a local measure; broader commissioning dates and demand forecasts require source-specific interpretation. |
| **Southwest Offshore Wind & Scheldt Chemical Hub (Zeeland)** | `TenneT + Stedin` | `Historical repository PC 6 aggregation — not independently reproduced` | `Delta region: location-specific capacity` | Port, industry and renewable projects require coordinated network capacity. Queue totals and economic impacts must retain their source dates, operators and directions. |

> [!TIP]
> **Reading Roadmap Across Volumes 02–07:** Having established *what* grid congestion is, *who* it affects, and the scope of published economic estimates, **Volume 02** explains how the Dutch electricity market and **EDSN** clearinghouse operate; **Volume 03** maps all `119` Enexis substations plus the **PowerUp Drenthe 2026 *DON-Regio* smart prioritization case study**; **Volume 04** explores authored industrial, thermal and battery-control scenarios; **Volume 05** derives the multi-voltage graph and **AC DistFlow** switching physics; **Volume 06** benchmarks `6` peer countries, ranks the **MCDA Top-5 portfolio**, and catalogs all **`33` interventions**; and **Volume 07** documents the `8` JSON schemas (`65` core columns), `76` reviewed claim records, and `112`-term trilingual glossary.
