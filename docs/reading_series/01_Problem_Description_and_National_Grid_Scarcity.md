# Volume 01: Problem Description, Stakeholder Impact & National Grid Scarcity Anatomy

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 01 of 07)**  
> **Scope:** Physical & Contractual Anatomy of Dutch Grid Congestion, €10B–€40B/yr Welfare Economics, 75.98 GW Queue & 4-Quadrant PC6 Census  
> **Matching Print Edition:** [`01_Problem_Description_and_National_Grid_Scarcity.pdf`](./01_Problem_Description_and_National_Grid_Scarcity.pdf) • **Interactive Companions:** [Starting Portal (`pages/start.html`)](../../pages/start.html) • [Cost & Scale Bento (`pages/congestion_scale_dashboard.html`)](../../pages/congestion_scale_dashboard.html) • [Congestion & Top-5 (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [3D Twin (`pages/grid_congestion_3d.html`)](../../pages/grid_congestion_3d.html) • [Main Atlas (`index.html`)](../../index.html)  
> **Series Navigation:** Series Start | [README Index](../../README.md) | [Vol 02 →](./02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.md)


---

## 1. Executive Summary: Why a 99.996%-Reliable Grid Hit a Structural Wall

The Netherlands operates one of the most reliable underground electricity networks in the world, historically achieving **>99.996% supply availability** (`<22 minutes` annual outage duration per customer). Yet between 2019 and 2026, Dutch electricity infrastructure transitioned from abundant passive headroom into acute, nationwide **transport scarcity (*netcongestie*)**.

Grid congestion is **not** a shortage of annual electricity generation—in 2025, Dutch power generation reached an all-time record of **`132.0 TWh`**, with wind and solar supplying **`45.0%`** (`59.4 TWh`; `>50%` total renewables). Rather, *netcongestie* is a **spatial, thermal, voltage, and contractual bottleneck** inside the transformers, switchgear bays, and underground cables that transport power at simultaneous peak moments:

- **National Postcode Scarcity (`462,940` PC6 Zones):** Combining upstream **TenneT** high-voltage scarcity with regional distribution (*Regionale Netbeheerder*, `RNB`) limits, **`93.96%` (`434,989` PC6 postcodes)** of the Netherlands is effectively locked or restricted for new large-user demand (*afname*), and **`72.14%` (`333,944` PC6 postcodes)** is locked for new renewable feed-in (*opwek*).
- **Enexis Netbeheer Footprint (`5` Provinces, `119` HS/MS Records):** Across Groningen, Drenthe, Overijssel, Noord-Brabant, and Limburg (`2.99 million` electricity connections; `148,700 km` network), Enexis's *Definitief Investeringsplan 2026–2035* documents a **`1,252.6 MW`** immediate 2026 *afname* deficit expanding to **`2,852.8 MW`** by 2035, alongside a **`248.7 MW` → `2,228.3 MW`** *opwek* deficit and **`596,385 MWh`** of annual congestion-management flexibility needed in 2026 alone.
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
   - Under traditional Dutch grid codes, every *grootverbruiker* (`>3×80 A`) holds an unconditional, `24/7` firm transport right (**`GTV`** in `kW` or `MW`). Because the grid operator is legally required to honour `100%` of all contracted `GTV`s simultaneously without violating `N-1` security, once $\sum \text{GTV}_i \ge C_{\text{firm}}$, **zero firm MW remain**—even if individual firms only hit their contracted peak `20 hours/year` or hoard unused headroom for future expansion!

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
| **`CHN-01`** • **Deferred Industrial & Commercial Expansion (GVA Foregone)** | `44%` | **`€4.4B – €17.6B / yr`** | 15,106 RNB grootverbruik requests (9.99 GW) plus 34.2 GW TenneT HV demand sit in queues; even after CPB/IBO full-employment labor reallocation adjustments, high-productivity clusters (Brainport, Chemelot, ports) suffer severe deferred Gross Value Added. |
| **`CHN-02`** • **Stalled Housing Construction & LV Buurtaanpak Delays** | `24%` | **`€2.4B – €9.6B / yr`** | Over 85,000 new-build homes in Enexis (>180,000 nationally) face connection delays, compounded by the 1 July 2026 Greater Utrecht kleinverbruik freeze and 48.4% technician deferral across LV upgrades. |
| **`CHN-03`** • **Renewable Curtailment, Redispatch & Negative-EPEX Erosion** | `19%` | **`€1.9B – €7.6B / yr`** | 72.14% PC6 Opwek lock (333,960 postcodes), 31.79 GW gross feed-in queues, 584 negative-EPEX hours, rural >253 V inverter cutouts, and slipped offshore wind-to-industry synchronization. |
| **`CHN-04`** • **Diesel Genset Workarounds, Fossil Lock-In & CO2/NOx Costs** | `13%` | **`€1.3B – €5.2B / yr`** | Blocked factories, logistics depots, and construction sites burn diesel gensets or retain natural gas boilers, incurring €2,500–€3,500/MWh welfare loss (Ecorys), EU-ETS/CO2-heffing costs, and Nitrogen limits. |

### Six Regional Dutch Grid Scarcity & Economic Exposure Profiles

| Regional Corridor | Grid Operators | Postcode Scarcity | Headline Queue / Stress Metric | Primary Physical & Economic Damage Drivers |
| :--- | :--- | :--- | :--- | :--- |
| **FGU Crisis Pocket (Flevoland, Gelderland, Utrecht)** | `TenneT + Liander + Stedin` | `99.3% FGU HV/MV Afname lock • 104,640 PC6` | `1.93 GW DSO Afname queue + Jul '26 Utrecht KV pause` | Most acute multi-layer stability bottleneck in NL: dynamic voltage / MVAr collapse risk (FIDVR) forced the historic 1 July 2026 Greater Utrecht kleinverbruik pause, 5-zone FGU busbar splitting, and emergency gas tenders. |
| **Southern High-Tech & Chemical Belt (Noord-Brabant, Limburg)** | `TenneT + Enexis Netbeheer` | `97,637 PC6 • 100% TenneT 150 kV Fase 2 met CM` | `947.7 MW ('26) = 75.7% of Enexis Afname deficit • 493.9 GWh flex` | Concentrates 10 of Enexis's 12 chronic (>400 h) baseload stations (Moerdijk 1,884 h, Roosendaal 1,234 h), Brainport ASML/semiconductor expansion, Tilburg/Venlo logistics hubs, and Chemelot transition. |
| **Western Metro, Port & Data-Center Belt (Noord- & Zuid-Holland)** | `TenneT + Liander + Stedin + Westland Infra` | `157,279 PC6 • NH 86.7% / ZH 56.4% DSO Afname lock` | `1.94 GW DSO Afname queue + 3.0 GW NH HV data-center queue` | Amsterdam/Haarlemmermeer 2N data-center GTV hoarding, Schiphol/port electrification, Maasvlakte H2/e-boilers, and the Westland WKK paradox (0.0% Afname lock today, but +2.5–4.5 GW winter flip risk if CHP retires). |
| **Northern Renewable Export & E-Boiler Hub (Groningen, Drenthe, Friesland)** | `TenneT + Enexis + Liander + N.V. RENDO` | `55,279 PC6 • Highest rural PV density (3.13–3.69 kWp/cap)` | `162.5 MW Enexis GR+DR '26 deficit + 916.5 MW DSO Opwek queue` | Extreme inverse density-solar ratio drives rural LV/MV >253 V cutouts, Eemshaven 8+ GW North Sea landing vs. Delfzijl chemical e-boilers, seasonal Cosun/Avebe agro peaks, and RENDO Hoogeveen (+95 MW) enclave limits. |
| **Eastern Twente–Salland–IJsselvallei Corridor (Overijssel)** | `TenneT + Enexis + Coteq Netbeheer` | `33,309 PC6 • 59.4% DSO Afname lock + Red Zwolle West TSO` | `142.4 MW ('26) -> 601.5 MW ('35) Enexis OV Afname deficit (+322%)` | Fastest 2026–2035 relative Afname growth in Enexis (+322%), constrained 110 kV TenneT Hessenweg/Zwolle West rings (128.7% loaded), Twente manufacturing estates, and Coteq Almelo/Oldenzaal net-op-net enclaves. |
| **Southwest Offshore Wind & Scheldt Chemical Hub (Zeeland)** | `TenneT + Stedin` | `14,421 PC6 • 24.1x Afname-to-Opwek DSO queue asymmetry` | `594.2 MW DSO Afname queue vs. 24.6 MW Opwek queue` | Borssele offshore wind landings saturate 380 kV transit while Dow Terneuzen, Yara Sluiskil, and Zeeland Refinery drive NL's sharpest industrial demand-to-export DSO queue ratio (24.1x) across river/estuary crossings. |

> [!TIP]
> **Reading Roadmap Across Volumes 02–07:** Having established *what* grid congestion is, *who* it affects, and its `€10B–€40B/yr` macroeconomic cost, **Volume 02** explains how the Dutch electricity market and **EDSN** clearinghouse operate; **Volume 03** maps all `119` Enexis substations plus the **PowerUp Drenthe 2026 *DON-Regio* smart prioritization case study**; **Volume 04** quantifies industrial, *Dunkelflaute*, and battery-herding root causes; **Volume 05** derives the multi-voltage graph and **AC DistFlow** switching physics; **Volume 06** benchmarks `6` peer countries, ranks the **MCDA Top-5 portfolio**, and catalogs all **`33` interventions**; and **Volume 07** documents the `7` JSON schemas (`65` core columns), `76` audited primary-source claims, and `112`-term trilingual glossary.
