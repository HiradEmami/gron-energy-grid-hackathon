# Structural Grid Congestion in the Enexis Netbeheer Distribution Network: Multi-Voltage Graph Topology, Industrial Load Triangulation, and Techno-Regulatory Mitigation

**Document Version:** `v2.2.0` (Canonical Post-Adversarial Audit Publication-Grade Technical Research Monograph)  
**Date:** October 2026  
**Target Network:** Enexis Netbeheer B.V. (Groningen, Drenthe, Overijssel, Noord-Brabant, Limburg) & National TenneT / RNB Interfaces  
**Coordinate Reference System:** `EPSG:28992` (Amersfoort / RD New — *Rijksdriehoeksstelsel*) & `EPSG:4326` (`WGS84`)  
**Canonical Repository Companion Suite:**
- Interactive 7-Page HTML Suite: [`index.html`](../index.html) (`10` modules) • [`pages/start.html`](../pages/start.html) • [`pages/congestion_scale_dashboard.html`](../pages/congestion_scale_dashboard.html) • [`pages/grid_congestion_nl.html`](../pages/grid_congestion_nl.html) • [`pages/powerup_drenthe.html`](../pages/powerup_drenthe.html) • [`pages/energy_market_nl.html`](../pages/energy_market_nl.html) • [`pages/grid_congestion_3d.html`](../pages/grid_congestion_3d.html)
- 7-Volume Illustrated Print & Markdown Reading Series (`77` A4 pages, `28` SVG plates): [`docs/reading_series/`](./reading_series) (`01_...pdf`/`.md` through `07_...pdf`/`.md`)
- Verbatim Primary-Source Station Bottleneck & Investment Dataset (`119 stations`, OSM-verified `0.0 m`): [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](../data/enexis_hs_ms_stations_ip2026_matrix.csv)
- Industrial Cluster & Grootverbruiker Dataset (`20 clusters`, updated for 2024–2026 closures, M&A & process-$\text{CO}_2$): [`data/enexis_grootverbruikers_industrial_clusters.csv`](../data/enexis_grootverbruikers_industrial_clusters.csv)
- National Congestion Economics, Market & PowerUp Drenthe Payloads: [`data/nl_grid_congestion_economics_and_solutions.json`](../data/nl_grid_congestion_economics_and_solutions.json) • [`data/nl_energy_market_and_edsn.json`](../data/nl_energy_market_and_edsn.json) • [`data/powerup_drenthe_hackathon_tracks.json`](../data/powerup_drenthe_hackathon_tracks.json)
- Spatial Graph, Radial DistFlow, Dunkelflaute ODE & Process-$\text{CO}_2$ Pipeline: [`src/enexis_graph_topology_pipeline.py`](../src/enexis_graph_topology_pipeline.py)
- Adversarial Audit & Revision Dossier (`12 / 12` Quality Gates): [`Adversarial_Audit_and_Revision_Log.md`](./Adversarial_Audit_and_Revision_Log.md)

---

## Abstract

The Dutch electricity distribution network operated by **Enexis Netbeheer B.V.**—spanning five provinces (**Groningen, Drenthe, Overijssel, Noord-Brabant, and Limburg**), **134 municipalities**, **2,990,000 electricity connections**, **117,900 km** of medium- and low-voltage transport/distribution cables (excluding ~31,400 km of public lighting cables under the harmonized 2025 NBNL CODATA standard), **119 primary High-Voltage/Medium-Voltage (HS/MS) station assessment records** (representing **118 physical substations** in `Bijlage 10.2`, as *Vierverlaten 10* and *Vierverlaten 20* share one site, growing to **120 active stations** by October 2026), **1,580 active transport/switching E-stations**, and **39,150 active MS/LS neighborhood transformer rooms (*E-ruimtes*)**—is experiencing unprecedented structural transport scarcity (*netcongestie*). As of October 2026, Enexis has published **549 formal congestion management investigations (*congestieonderzoeken*)** across its five provinces, while its large-consumer waiting queue (*wachtrij*) reached **11,128 customer requests (*klantaanvragen*)** on 30 June 2026 (up from 10,394 at year-end 2025, representing ~44% of the national regional DSO queue). Effective **1 July 2026**, the cessation of automatic capacity reservations for small consumers (*kleinverbruikers* $\le 3\times80\text{ A}$) and the creation of a single joint waiting list under the ACM *Maatschappelijk Prioriteringskader* (`ACM/UIT/652233`) triggered a pre-deadline surge of **>200,000 small-consumer connection requests**, leaving **>85,000 planned new-build homes** without immediate grid access and requiring **27 critical grid locations** (up from 22 in 2025) to be placed under heightened winter-peak monitoring (*verhoogde dijkbewaking*) for Winter 2026–2027.

This `v2.0` monograph—subjected to a rigorous two-subagent adversarial peer review (`adversarial-critic-judge`) against the full 256-page official **Enexis *Definitief Investeringsplan 2026–2035***, live Enexis *congestieonderzoeken*, ACM *Codebesluiten*, and 2024–2026 industrial registries—presents a three-part scientific investigation:
1. **Section 1 (Problem Statement & Structural Diagnosis):** Quantifies demand (*afname*) and feed-in (*invoeding / teruglevering*) bottlenecks across Enexis's multi-voltage hierarchy ($380/220/150/110\text{ kV} \rightarrow 33/30/20/10\text{ kV MS-T} \rightarrow 20/10\text{ kV MS-D} \rightarrow 0.4\text{ kV LS}$), evaluates the 5-to-10-year infrastructure lead-time mismatch (*maakbaarheidsgat* of **€514–520 million** in 2026–2028 despite a record **€6,910 million** feasible 3-year investment plan and **>€22 billion** 10-year capital program, plus a **48.4% execution gap** in neighborhood *Buurtaanpak* reinforcements), and diagnoses the upstream coupling dependency between TenneT's high-voltage transmission grid and Enexis's medium-voltage distribution grid.
2. **Section 2 (Deep Technical Research — Graph Topology, Bottleneck Mapping & Industrial Load Triangulation):** Formulates the mathematical reconstruction of Enexis's physical meshed MS rings and operational radial spanning forests ($G = (V, E)$ via *netopeningen* in `EPSG:28992` with $O(|E|)$ spatial-grid snapping and multi-root cyclomatic number verification), details a privacy-preserving triangulation methodology to map large industrial consumers (*grootverbruikers* $>3\times80\text{ A}$) despite the Dutch **10/20 privacy and dominance rules** (explicitly deducting non-fuel process/calcination/feedstock $\text{CO}_2$ fraction $\psi_{\text{proc}, k}$ and applying fuel-specific emission factors $EF_{\text{fuel}, k}$), and provides an exhaustive province-by-province matrix of **all 119 verbatim primary HS/MS station records** from `Bijlage 10.2–10.6` and **20 regional industrial clusters** (totaling **2,408 MW** triangulated existing baseload under the `10/20-regel` privacy framework and **+9,640 MW** projected 2030–2035 regional CES 3.0 / pMIEK electrification demand across TSO-direct, private-GDS, and Enexis MS connections—explicitly separated from Enexis's DSO-connected industry & data center demand of **3.6 GW $\rightarrow$ 5.8–6.4 GW** in `Tabel 5.3`).
3. **Section 3 (Potential Solutions — Technical, Market, Algorithmic & Regulatory):** Evaluates six evidence-based mitigation pillars: (i) physical grid reinforcement (*Investeringsplan 2026–2035*: 130 HS/MS station expansions, 42 new HS/MS stations, 10 kV $\rightarrow$ 20 kV upgrades, and the Sept 2025 **LV-NExT Challenge**), (ii) ACM congestion contracts (*CBC, bidirectional CSC, TDTR 85% rule, TBTR / Enexis "Blokstroom" 00:00–06:00 with 75% GTV credit, Groepstransportovereenkomsten [GTO], and Energiewet Art. 3.109 Cable Pooling*), (iii) empirical industrial Energy Hubs (*Hessenpoort Zwolle, XL Businesspark Twente, Kempisch Bedrijvenpark Hapert, Coöperatie Bedrijvenpark Pannenweg II Nederweert on Station Weert, De Waterlaat Bergeijk, and Veghel*), (iv) intraday market redispatch via **GOPACS** (`IDCONS` on ETPA/EPEX SPOT), (v) graph-level algorithmic optimization (MISOCP *netopeningen* reconfiguration with an executable DistFlow benchmark on `Zwolle Hessenweg` $\leftrightarrow$ `Zwolle Frankhuis`, IEC 60076-7 two-time-constant Dynamic Transformer Rating, $N-1$ *spitsstrook* AMvB unlocking ~1,300 MW opwek, OLTC voltage regulation, and directional PTDF BESS placement), and (vi) societal queue prioritization (*Codebesluit prioriteringsruimte transportverzoeken 2025* `ACM/UIT/652233` following `ECLI:NL:CBB:2025:145`, the 19 October 2026 195 MW Cat 2/3 release, 1 October 2026 municipal *Eerder aanvragen*, and provincial *pMIEK* / ROBAM allocation).

---

# Section 1: Problem Statement & Structural Diagnosis

## 1.1 Coverage Area, Asset Base & Scale of Grid Congestion Across Enexis's Five Provinces

**Enexis Netbeheer B.V.** (the regulated distribution system operator within **Enexis Holding N.V.**, owned by its 5 provincial and 134 municipal shareholders) is one of the three major regional grid operators (*regionale netbeheerders*, RNBs) in the Netherlands alongside Liander (Alliander) and Stedin. Geographically, Enexis operates a non-contiguous service territory bifurcated into two macro-regions:
* **Regio Noord:** The provinces of **Groningen**, **Drenthe**, and **Overijssel** (interfacing with TenneT's **110 kV**, **220 kV**, and **380 kV** transmission grids across **58 primary HS/MS station records** in `Bijlage 10.2`).
* **Regio Zuid:** The provinces of **Noord-Brabant** and **Limburg** (interfacing with TenneT's **150 kV** and **380 kV** transmission grids across **61 primary HS/MS station records** in `Bijlage 10.2`, including legacy $50\text{ kV}$ intermediate links at *Limmel* Maastricht).

### 1.1.1 Multi-Year Evolution of the Enexis Grid Asset Base (2021–2025 & CODATA Standardization)

In both the **Definitief Investeringsplan 2026–2035** (dated 1 January 2026 and published following ACM review on 23 April 2026; [Official IP 2026 Definitief PDF](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf) / [Enexis Investeringsplan Portal](https://www.enexis.nl/over-ons/wie-zijn-wij/ons-investeringsplan)) and the **Enexis Jaarverslag 2025** ([Jaarverslag 2025 Portal](https://publicaties.enexis.nl/jaarverslag/jaarverslag-2025/verslag/overige-informatie/overige-nietfinanciele-informatie)), Enexis documents a rapid physical expansion of its electricity infrastructure alongside a structural contraction of its natural gas distribution network.

> [!NOTE]
> **Methodological Restatements under NBNL CODATA (2025/2026):** Starting with the 2025 Annual Report and the 2026–2035 Investment Plan (*Tabel 2.1, p. 14*), Enexis aligned its asset accounting with Netbeheer Nederland's harmonized **CODATA** definitions:
> 1. **Low-Voltage (LS) Cable Length:** Approximately **31,400 km** of dedicated public lighting cables (*openbare verlichting*, OV) are now excluded from regulated LS transport cable length. Consequently, the 2024 LS grid length is reported as **68,666 km** under the new CODATA definition versus **100,100 km** under the legacy definition (and **103,218 km** as of 31-12-2022 in IP 2024).
> 2. **Stations (*E-stations*) vs. Transformer Rooms (*E-ruimtes*):** Previously, Enexis aggregated all primary HS/MS substations, MS transport/regulation stations, MS/LS distribution transformer kiosks, and planned/decommissioned sites into a single figure (**58,000** in 2024; **57,154** in IP 2024). Under CODATA, Enexis strictly separates active primary/transport **E-stations** (**1,580** stations, comprising **119–120 primary HS/MS substations** plus **~1,460 MS transport/switching stations**) from active **E-ruimtes** (**38,478** MS/LS distribution transformer rooms in 2024, growing to **39,150** in 2025).

Table 1.1 synthesizes the exact multi-year physical, operational, and distributed generation metrics of Enexis Netbeheer from 2021 through 2025/2026.

#### Table 1.1: Enexis Netbeheer Physical Grid Architecture, Connections, and Distributed Generation (2021–2025)
*Sources: Enexis Definitief Investeringsplan 2024–2033 (Tabel 2.1, p. 14), Enexis Definitief Investeringsplan 2026–2035 (Tabel 2.1, p. 14), and Enexis Jaarverslag 2025 (Overige niet-financiële informatie).*

| Grid Metric / Asset Category | Unit | 2021 (Legacy) | 2022 (IP 2024) | 2023 (Legacy) | 2024 (Legacy) | 2024 (CODATA / IP 2026 p. 14) | 2025 (CODATA / JV 2025) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **ELECTRICITY CONNECTIONS & VOLUMES** | | | | | | | |
| **Total Electricity Connections** | # | 2,894,000 | 2,940,947 | 2,956,000 | 2,967,039 | **2,967,039** | **2,990,000** |
| — *LS Connections ($\le 0.4\text{ kV}$, Total)* | # | — | 2,924,879 | 2,939,000 | 2,949,825 | **2,949,825** | **2,972,000** |
| — *LS Household ($\le 3\times25\text{ A}$)* | # | — | — | 2,692,000 | 2,722,000 | **2,722,000** | **2,746,000** |
| — *LS Small Commercial ($>3\times25\text{ A}$ to $3\times80\text{ A}$)* | # | — | — | 247,000 | 227,000 | **227,000** | **226,000** |
| — *MS Grootverbruik Connections ($10/20\text{ kV}$)* | # | — | 16,068 | 17,000 | 17,214 | **17,214** | **18,000** |
| **Active Prosumer Connections (Solar/Opwek)** | # | — | — | — | 1,184,959 | **1,184,959** | **1,244,207** |
| **Electricity Transported (Annual Volume)** | GWh | 33,893 | 32,643 | 32,126 | 33,110 | **33,110** | **33,557** |
| **Annual Outage Duration (JUD Electricity)** | min/yr | 15.8 | 14.0 | 17.5 | 22.5 | **22.5** | **18.8** *(HS 0.7, MS 11.2, LS 6.9)* |
| **ELECTRICITY CABLE & STATION ASSETS** | | | | | | | |
| **Total Electricity Circuit Length** | km | 143,900 | 150,057 | 146,150 | 147,700 | **116,185** *(excl. OV)* | **117,900** *(excl. OV)* |
| — *Low-Voltage (LS, $0.4\text{ kV}$) Cables* | km | 97,500 | 103,218 | 99,200 | 100,100 | **68,666** *(excl. OV)* | **69,400** *(excl. OV)* |
| — *Medium-Voltage (MS, $10/20/30\text{ kV}$) Cables* | km | 46,300 | 46,839 | 46,800 | 47,519 | **47,519** | **48,400** |
| — *Intermediate Voltage (TS, legacy $50\text{ kV}$)* | km | 100 | — | 150 | 100 | **100** | **100** |
| **Primary HS/MS Substations (*Koppelpunten*)** | # | 115 | 116 | 118 | 119 | **119** | **120** *(Oct 2026)* |
| **Active E-stations (HS/MS + MS-T Regelstations)** | # | 56,600* | 57,154* | 56,900* | 58,000* | **1,580** | **1,580** |
| **Active E-ruimtes (MS/LS Transformer Kiosks)** | # | 37,600 | 38,100 | 38,370 | 38,478 | **38,478** | **39,150** |
| **INSTALLED GENERATION CAPACITY (OPWEK)** | | | | | | | |
| **Total Connected Generation Capacity** | MW | — | **11,656** | — | **15,357** | **15,357** | **>16,100** *(est.)* |
| — *Large-Scale Solar PV (MS/HS Grootverbruik)* | $\text{MW}_{\text{p}}$ | — | 5,361 | — | 7,095 | **7,095** | — |
| — *Small-Scale Rooftop Solar PV (LS Kleinverbruik)* | $\text{MW}_{\text{p}}$ | — | 3,585 | — | 5,270 | **5,270** | — |
| — *Onshore Wind Turbines (MS/HS)* | MW | — | 1,624 | — | 1,712 | **1,712** | — |
| — *Fossil Gas / Industrial CHP (WKK)* | MW | — | 1,076 | — | 956 | **956** | — |
| — *Biomass & Other Dispatchable Generation* | MW | — | 10 | — | 324 | **324** *(279 Bio + 45 Other)* | — |
| **GAS NETWORK (ELECTRIFICATION DRIVER)** | | | | | | | |
| **Total Gas Connections (LD + HD)** | # | 2,315,000 | 2,303,206 | 2,272,000 | 2,260,030 | **2,260,030** | **2,246,000** |
| **Removed Gas Connections (Annual Electrification)** | #/yr | — | — | — | 12,925 | **12,925** | **10,848** |
| **Natural Gas + Green Gas Transported** | $\text{Mm}^3$ | 5,651 | 4,714 | 4,230 | 4,229 | **4,229** *(118 green)* | **4,361** *(139 green)* |

*\*Note: Legacy 2021–2024 E-station numbers included all E-ruimtes and non-active stations prior to the 2025 CODATA separation.*

---

### 1.1.2 Scenario Framework (`Koersvaste Middenweg [KM]` vs. `Eigen Vermogen [EV]`) & Quantitative Scale of Congestion (2026–2035)

In **Section 5.3.2 (p. 39)** and **Bijlage 10.1 (pp. 82–83)** of the *Definitief Investeringsplan 2026–2035*, Enexis grounds its 10-year capacity bottleneck analysis in the four Netbeheer Nederland 2025 operational scenarios:
1. **`KM` (*Koersvaste Middenweg* — Central Planning Baseline):** Represents the central trajectory (*centrale pad*) for national climate and energy policy execution. Enexis uses **`KM`** to determine **which bottlenecks occur and in which year (`Jaar van optreden`)** investments must be commissioned (`Bijlage 10.2` and `Bijlage 10.6`).
2. **`EV` (*Eigen Vermogen* — High Electrification & Distributed Generation Scenario):** Represents rapid decentralized electrification, battery storage, and solar/wind deployment. Crucially, Enexis uses **`EV`** for **robust capacity sizing (*robuust dimensioneren*)**: whenever a station bottleneck is triggered under `KM`, Enexis immediately dimensions the physical expansion to cover the **`EV` scenario demand through 2040** (*Section 5.3.2, p. 39*).
3. **`GB` (*Gezamenlijke Balans*)** and **`HA` (*Horizon Aanvoer*)**: Sensitivity scenarios representing lower-growth or central-import trajectories.

Table 1.1b summarizes the exact driver trajectories across Enexis's service territory from **Tabel 5.3 (pp. 43–44)** of *Investeringsplan 2026–2035*.

#### Table 1.1b: Enexis Netbeheer Electrification & Distributed Generation Scenario Trajectories (2025–2040)
*Source: Enexis Definitief Investeringsplan 2026–2035, Tabel 5.3 (Overzicht belangrijkste ontwikkelingen voor het elektriciteitsnet per scenario, pp. 43–44).*

| Transition Driver (Enexis Service Area) | Unit | 2025 Baseline | 2030 (`GB` / **`KM`** / `EV`) | 2035 (`GB` / **`KM`** / `EV`) | 2040 (`GB` / **`KM`** / `EV`) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Battery-Electric Passenger Cars (EVs)** | $\times 10^6$ cars | **0.3M** | 0.7M / **0.8M** / 1.0M | 1.4M / **1.6M** / 2.0M | 2.2M / **2.5M** / 3.0M |
| **Residential Heat Pumps (All-Electric + Hybrid)** | $\times 10^6$ units | **0.5M** | 0.9M / **0.9M** / 1.0M | 1.3M / **1.3M** / 1.6M | 1.5M / **1.7M** / 2.0M |
| **Solar PV Capacity (Rooftop + Ground-Mounted)** | GW | **12.9 GW** | 16.5 / **18.0** / 19.6 GW | 19.3 / **22.5** / 26.8 GW | 21.5 / **25.9** / 31.8 GW |
| **Onshore Wind Capacity (Enexis Grid)** | GW | **1.8 GW** | 2.6 / **3.2** / 3.2 GW | 2.9 / **3.6** / 3.7 GW | 3.0 / **3.8** / 4.0 GW |
| **Grid-Connected Battery Storage (BESS)** | GW | **0.1 GW** | 1.4 / **2.2** / 2.9 GW | 2.2 / **3.0** / 3.6 GW | 2.2 / **3.1** / 3.9 GW |
| **Industry & Data Center Peak Demand** | GW | **3.6 GW** | 4.8 / **5.3** / 5.7 GW | 5.2 / **5.8** / 6.4 GW | 5.4 / **6.3** / 7.0 GW |

Against this rapid driver growth, Enexis's congestion footprint as of October 2026 comprises three verified empirical pillars:

1. **549 Formal Congestion Investigations (*Congestieonderzoeken*):** As of October 2026, Enexis has published **549 station- and feeder-level congestion investigations** on its official portal ([Enexis Congestieonderzoeken Portal](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken)), distributed across:
   * **Noord-Brabant:** **172 investigations** ([Noord-Brabant Portal](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant))
   * **Overijssel:** **147 investigations** ([Overijssel Portal](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/overijssel))
   * **Limburg:** **100 investigations** ([Limburg Portal](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/limburg))
   * **Groningen:** **73 investigations** ([Groningen Portal](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/groningen))
   * **Drenthe:** **57 investigations** ([Drenthe Portal](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/drenthe))
2. **Verbatim Station Bottleneck Deficits (`Bijlage 10.2` IP 2026–2035, pp. 85–110):** Across all **119 primary HS/MS station records** analyzed in **Bijlage 10.2** of the *Investeringsplan 2026–2035* (transcribed verbatim in [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](../data/enexis_hs_ms_stations_ip2026_matrix.csv), where 1st-year underlined values represent MS-installation bottlenecks and 2035 values represent whole-station bottlenecks under the **`KM` [*Koersvaste Middenweg*]** scenario):
   * **Demand (*Afname*) Deficit (Non-Coincident Station Sum):** The **non-coincident sum** of first-year station deficits (`Capaciteitstekort 1e jaar`, summing individual station peak shortfalls regardless of diurnal/seasonal coincidence) across all 119 station records (118 physical substations) is **1,295.5 MW** (of which **1,252.6 MW** already occurs in **2026**: **304.9 MW** in Regio Noord and **947.7 MW** in Regio Zuid), growing to **2,852.8 MW** in **2035** (**807.7 MW** in Regio Noord and **2,045.1 MW** in Regio Zuid) prior to ongoing expansions.
   * **Feed-in (*Opwek*) Deficit:** The sum of first-year station deficits is **398.1 MW** (of which **248.7 MW** occurs in **2026**: **69.5 MW** in Regio Noord and **179.2 MW** in Regio Zuid), growing to **2,228.3 MW** in **2035** (**625.7 MW** in Regio Noord and **1,602.6 MW** in Regio Zuid).
   * **Theoretical Annual Flexibility Requirement (`Bijlage 10.6`, pp. 134–140):** The station-by-station curtailment/redispatch volume required to bridge construction delays equals **596,385 MWh/year in 2026** (**586,180 MWh** *Afname* + **10,205 MWh** *Opwek*), **505,820 MWh/year in 2030** (**467,396 MWh** *Afname* + **38,424 MWh** *Opwek*), and **90,192 MWh/year in 2035** (**521 MWh** *Afname* + **89,671 MWh** *Opwek*).
3. **Post-Reinforcement Residual Station Deficits (`Tabel 6.5` IP 2026–2035, p. 61):** Even after executing Enexis's maximum feasible investment program (130 existing station expansions + 42 new stations), construction lead times leave substantial residual station capacity deficits through 2035 *(note: in `Tabel 6.5`, the 2026 baseline snapshot sums to **1,267 MW** vs. **1,252.6 MW** in `Bijlage 10.2` because `Tabel 6.5` aggregates rounded whole-station residual trajectories across commissioned work packages, whereas `Bijlage 10.2` tabulates first-year MS-switchgear vs. whole-station bottlenecks)*:
   * **Regio Noord (Groningen, Drenthe, Overijssel):** Residual *Afname* deficit under `KM` declines from **278 MW** (2026) to **43 MW** (2030) and **22 MW** (2035); residual *Opwek* deficit moves from **43 MW** (2026) to **38 MW** (2030) and **36 MW** (2035).
   * **Regio Zuid (Noord-Brabant, Limburg):** Residual *Afname* deficit under `KM` declines from **989 MW** (2026) to **338 MW** (2030) and **266 MW** (2035) (a combined Enexis total of **1,267 MW** in 2026 $\rightarrow$ **381 MW** in 2030 $\rightarrow$ **288 MW** in 2035); residual *Opwek* deficit rises from **92 MW** (2026) to **274 MW** (2030) and **294 MW** (2035) (combined Enexis total of **135 MW** in 2026 $\rightarrow$ **312 MW** in 2030 $\rightarrow$ **330 MW** in 2035) due to continued solar/wind additions intersecting TenneT/Enexis construction queues.

---

## 1.2 Waiting Queues (*Wachtrijen*), the July 2026 *Kleinverbruik* Expansion & Winter Peak Risks

### 1.2.1 Grootverbruik Waiting Queue Dynamics (Ultimo 2025 vs. Mid-2026)

When an Enexis HS/MS substation or MS transport block enters **Phase 1a (*Oranje — In onderzoek*)** or **Phase 2 (*Rood — Structurele congestie*)**, new applications for transport capacity (*transportverzoeken*) cannot be granted firm access and are placed on a formal **waiting list (*wachtlijst / wachtrij*)**:
* **National Regional DSO Queue Context:** According to Netbeheer Nederland's *Stand van de Uitvoering* (Ultimo 2025), all Dutch regional grid operators combined held **15,014 unique demand (*afname*) requests** totaling **9,305 MW (9.31 GW)** (up from 6,739 MW in 2024 and 3,472 MW in 2023) and **8,687 feed-in (*invoeding*) requests** totaling **5,027 MW (5.03 GW)**—a combined national queue of **23,701 requests** and **14,332 MW**.
* **Enexis Official Queue Trajectory ([Halfjaarbericht 2026 – Doelstellingen en prestaties](https://publicaties.enexis.nl/halfjaarbericht/doelstellingen-en-prestaties)):**
  * **Ultimo 2025 (31 December 2025):** **10,394 customer requests (*klantaanvragen*)** were waiting in the Enexis transport queue (~43.9% of all queued requests in the Netherlands).
  * **H1 2026 Outflow vs. Inflow (1 January – 30 June 2026):** During the first half of 2026, Enexis accommodated **416 queued customer requests** (representing **4%** of the ultimo 2025 queue, primarily via substation expansions and flexible capacity releases in Noord-Brabant and Limburg, against an annual KPI target of $\ge 25\%$). However, **1,150 new customer requests** entered the waiting list over the same six-month period.
  * **Mid-2026 (30 June 2026):** The net Enexis waiting list reached **11,128 customer requests** (+734 net requests in 6 months).
  * **Structural Shift from Feed-in to Demand:** As documented by Enexis's Executive Board in the *Jaarverslag 2025*, the waiting list for **feed-in (*teruglevering*) stabilized for the first time in H2 2025** due to saturation of utility-scale solar subsidies and negative midday electricity prices, whereas the waiting list for **demand (*afname*) continued to accelerate sharply** due to industrial electrification, logistics EV charging, and commercial heat pumps.

### 1.2.2 The 1 July 2026 Expansion of Waiting Lists to *Kleinverbruikers* ($\le 3\times80\text{ A}$) and the October 2026 195 MW Capacity Release

Historically, Dutch grid operators automatically reserved a slice of transport capacity on every HS/MS substation for the autonomous growth of **small consumers (*kleinverbruikers*, connections $\le 3\times80\text{ A}$ on $0.4\text{ kV}$ LS: residential housing, schools, small retail, and public street EV chargers)**, placing only large commercial/industrial users (*grootverbruikers* $> 3\times80\text{ A}$) on waiting lists.

1. **Cessation of Automatic *Kleinverbruik* Reservation (Legal Basis 1 Jan 2026; Enexis Operational Merger 1 Jul 2026):** Under the ACM's repaired **Maatschappelijk Prioriteringskader** (*Codebesluit prioriteringsruimte transportverzoeken 2025*, `ACM/UIT/652233`, *Stcrt. 2025, 42323 & 42474*, decided 12 December 2025 and effective 31 December 2025 ahead of the *Energiewet* on **1 January 2026**), automatic blanket reservation for *kleinverbruikers* ceased to be legally mandated in structural congestion zones after 1 January 2026. Following IT and operational implementation, Enexis formally merged *kleinverbruik* and *grootverbruik* applications in congested areas onto **one single integrated waiting list (*één gezamenlijke wachtlijst*)** on **1 July 2026** ([Update Netcapaciteit Augustus 2026](https://www.enexis.nl/nieuws/2026/08/update-netcapaciteit-augustus)).
2. **Pre-Deadline Surge of >200,000 Applications & >85,000 Blocked New-Build Homes:** In anticipation of the 1 July 2026 rule change, project developers, housing corporations, and households submitted an unprecedented wave of **more than 200,000 applications for new or upgraded *kleinverbruik* connections** ([Update Netcapaciteit September 2026, 17-09-2026](https://www.enexis.nl/nieuws/2026/09/update-netcapaciteit-september)). This sudden surge exhausted remaining local autonomous margins across multiple sub-regions, resulting in **more than 85,000 planned new-build homes (*nieuwbouwwoningen*) across Enexis territory being unable to obtain a timely grid connection**.
3. **19 October 2026 Release of 195 MW for ~2,500 Category 2 (*Veiligheid*) & Category 3 (*Basisbehoeften*) Priority Requests:** Following a comprehensive summer recalculation of station load margins ([Procesupdate Berekeningen Beschikbare Netcapaciteit, 25-08-2026](https://www.enexis.nl/nieuws/2026/08/berekeningen-beschikbare-netcapaciteit-en-knelpunten-een-procesupdate)), Enexis announced on **19 October 2026** ([Ruimte vrij op het stroomnet voor klanten op de wachtlijst](https://www.enexis.nl/nieuws/2026/10/ruimte-vrij-op-het-stroomnet-voor-klanten-op-de-wachtlijst); [Landkaart Vrijgave Capaciteit PDF](https://www.enexisgroep.nl/media/arahmaos/landkaart-vrijgave-capaciteit-v1.pdf)) the reallocation of the formerly reserved *kleinverbruik* autonomous growth buffer:
   * **195 MW of demand (*afname*) capacity** was released across **101 of Enexis's 120 HS/MS stations** (on ~19 stations with severe double congestion, 0 MW could be released).
   * Because this 195 MW originated from the former *kleinverbruik* autonomous growth buffer, Enexis earmarked this specific release exclusively for **~2,500 queued applications in Category 2 (*Veiligheid*: hospitals, water, emergency services, defense) and Category 3 (*Basisbehoeften*: residential housing construction, primary/secondary schools, collective district heating)** allocated in **chronological order of application date** (whereas **Category 1 *Congestieverzachters*** are evaluated through continuous bespoke station-level grid-relief assessments rather than drawing down the 195 MW *kleinverbruik* buffer):
     * **Regio Noord (Groningen, Drenthe, Overijssel):** **~1,300 Category 2 & 3 requests** unlocked for up to **98 MW**.
     * **Regio Zuid (Noord-Brabant, Limburg):** **~1,200 Category 2 & 3 requests** unlocked for up to **97 MW**.
   * Offers are issued to large consumers by late November 2026 and small consumers in Q1 2027, while a second allocation round—incorporating municipal **"Eerder aanvragen"** applications (which officially opened on **1 October 2026**; [Enexis Eerder Aanvragen Portal](https://www.enexis.nl/partners/onze-partners/provincies-en-gemeenten/maatschappelijk-prioriteren/eerder-aanvragen))—is scheduled for **H1 2027**. Meanwhile, in **Noord-Brabant**, the planned regional release of extra feed-in (*teruglevering*) capacity had to be postponed to **Q2 2027** due to ongoing TenneT/Enexis recalculations ([Update Netcapaciteit Oktober 2026](https://www.enexis.nl/nieuws/2026/10/update-netcapaciteit-oktober-2026)).

### 1.2.3 Winter Peak Risks & Preventive Disconnection Protocols (22 $\rightarrow$ 27 Critical Locations)

In addition to contractual queue congestion, Enexis faces acute **physical thermal overload risks during freezing winter weather** when residential heat pumps, electric resistance heating, EV charging, and industrial processes peak simultaneously between **07:00–10:00** and **16:00–21:00**:
* In **Winter 2025–2026**, Enexis placed **22 critical grid bottlenecks** under heightened emergency monitoring (*verhoogde dijkbewaking*) ([Jaarverslag 2025 – Dynamisch systeembeheer](https://publicaties.enexis.nl/jaarverslag/jaarverslag-2025/verslag/dynamisch-systeembeheer)). As disclosed in **Bijlage 10.16 (`Zienswijze #152`, p. 234)** of the *Investeringsplan 2026–2035*, **'s-Hertogenbosch Noord (`HTN-a`)** is explicitly designated as one of these 22 critical bottlenecks and one of only 4 Enexis stations where **mandatory congestion management (*verplichte deelname*)** was enforced.
* In **Autumn/Winter 2026–2027**, Enexis expanded this emergency watchlist to **27 critical grid locations** across Groningen, Drenthe, Overijssel, Noord-Brabant, and Limburg ([Update Netcapaciteit September 2026](https://www.enexis.nl/nieuws/2026/09/update-netcapaciteit-september)). At these 27 bottlenecks, Enexis deploys a four-tier escalation protocol to prevent catastrophic equipment failure or forced rolling blackouts (*preventief afschakelen*):
  1. Mandatory curtailment calls (*afroepen*) on industrial *grootverbruikers* under CBC/CSC contracts and GOPACS;
  2. Temporary operational utilization of the $N-1$ fault reserve (*storingsreserve*);
  3. Deployment of mobile diesel/gas generators and container batteries at overloaded MS stations; and
  4. Public behavioral appeals to households and businesses in affected feeding areas to shift appliance and EV load outside **07:00–10:00** and **16:00–21:00**.

---

## 1.3 Multi-Voltage Network Architecture & Power Flow Hierarchy

Power flows across the Enexis service territory through a strictly structured four-tier voltage hierarchy coupling **TenneT TSO B.V.** (national transmission system operator, $\ge 110\text{ kV}$) to **Enexis Netbeheer B.V.** (regional distribution system operator, $\le 50\text{ kV}$, predominantly $33/30/20/10\text{ kV}$ and $0.4\text{ kV}$).

```mermaid
flowchart TD
    subgraph TenneT["TenneT High-Voltage Backbone (EHV / HV Transmission)"]
        EHV["380 kV / 220 kV National Backbone Ring<br/>(Eemshaven, Meeden, Vierverlaten, Zwolle Hessenweg,<br/>Hengelo Oele, Eindhoven Oost, Geertruidenberg, Maasbracht)"]
        HV_North["110 kV Regional Transmission Pockets<br/>Regio Noord: Groningen, Drenthe, Overijssel"]
        HV_South["150 kV Regional Transmission Pockets<br/>Regio Zuid: Noord-Brabant, Limburg"]
        EHV -->|"380/110 kV & 220/110 kV<br/>Koppeltransformatoren"| HV_North
        EHV -->|"380/150 kV<br/>Koppeltransformatoren"| HV_South
    end

    subgraph Enexis_HS_MS["Enexis Primary Substations (119-120 HS/MS Koppelpunten)"]
        HSMS_N["HS/MS Stations Regio Noord (58 Records in Bijlage 10.2)<br/>110/20 kV, 110/10 kV, 110/30-33 kV<br/>Standard: 100 MVA Trafo + 43/86 MVA MS Blocks (Max 344 MW)"]
        HSMS_S["HS/MS Stations Regio Zuid (61 Records in Bijlage 10.2)<br/>150/20 kV, 150/10 kV, 150/30-50 kV<br/>Standard: 100 MVA Trafo + 43/86 MVA MS Blocks (Max 344 MW)"]
        HV_North -->|"TenneT HS Bays (Velden)"| HSMS_N
        HV_South -->|"TenneT HS Bays (Velden)"| HSMS_S
    end

    subgraph Enexis_MST["Enexis Medium-Voltage Transport Network (MS-T: 20 kV / 10 kV / 30-33 kV)"]
        MST_Rings["MS-T Transport Rings & ~1,460 MS Regelstations / Schakelstations<br/>Dedicated Parallel XLPE Feeders (240-630 mm² Al)<br/>20 kV -> 10 kV Regeltransformatoren"]
        GV_MST["Grootverbruikers MS-T (> 1.5 MW to 10-20 MVA)<br/>Heavy Industry, E-Boilers, Utility Solar/Wind, Energy Hubs"]
        HSMS_N --> MST_Rings
        HSMS_S --> MST_Rings
        MST_Rings <-->|"Direct MS-T Point-to-Point / Loop"| GV_MST
    end

    subgraph Enexis_MSD["Enexis Medium-Voltage Distribution Network (MS-D: 10 kV & 20 kV)"]
        MSD_Mesh["MS-D Physical Meshed Cable Rings (48,400 km total MS)<br/>Operated as Radial Trees via Normally Open Switches (Netopeningen)"]
        GV_MSD["Grootverbruikers MS-D (160 kW to 1.5 MW)<br/>SME Manufacturing, Logistics, Commercial Buildings, Rooftop PV"]
        MSLS["39,150 Active MS/LS Transformer Kiosks (E-ruimtes)<br/>250 kVA - 1,000 kVA Distribution Transformers (10/0.4 kV or 20/0.4 kV)"]
        MST_Rings --> MSD_Mesh
        MSD_Mesh <-->|"Customer MS Compact Station"| GV_MSD
        MSD_Mesh --> MSLS
    end

    subgraph Enexis_LS["Enexis Low-Voltage Street Network (LS: 0.4 kV / 400 V)"]
        LS_Grid["LS Radial Street Feeders & Verdeelkasten<br/>69,400 km Active Transport Cables (+31,400 km Public Lighting)"]
        GV_LS["LS Grootverbruikers (> 3x80 A to 630 kVA)"]
        KV_LS["2,972,000 LS Kleinverbruikers (<= 3x80 A)<br/>2.75M Households + 226k Small Businesses + 1.24M Prosumers (5,270 MWp PV)"]
        MSLS --> LS_Grid
        LS_Grid --> GV_LS
        LS_Grid <--> KV_LS
    end
```

### 1.3.1 Voltage Hierarchy & Engineering Specifications

1. **TenneT High-Voltage Backbone ($\text{EHV } 380/220\text{ kV}$ & $\text{HV } 150/110\text{ kV}$):**
   * TenneT operates the national $380\text{ kV}$ (and northeastern $220\text{ kV}$) extra-high-voltage ring and steps voltage down via $380/110\text{ kV}$, $220/110\text{ kV}$, and $380/150\text{ kV}$ coupling transformers (*koppeltransformatoren*, typically $350\text{ MVA} - 750\text{ MVA}$ per unit) into regional HV load pockets: **$110\text{ kV}$** across Groningen, Drenthe, and Overijssel, and **$150\text{ kV}$** across Noord-Brabant and Limburg.
   * Industrial consumers with contracted capacity **$> 10\text{ MVA}$** (and power plants/electrolyzers $> 100\text{ MVA}$) connect directly to TenneT's $110/150\text{ kV}$ or $220/380\text{ kV}$ busbars (e.g., *Nyrstar Budel* on $150\text{ kV}$, *Google Data Center Eemshaven* and offshore wind farms on $220/380\text{ kV}$).
2. **Enexis Primary Substations (119–120 `HS_MS_station` *Koppelpunten*):**
   * At each primary substation, TenneT owns the high-voltage bays (*HS-velden*) and busbars, while Enexis owns the step-down **HS/MS power transformers** ($110/20\text{ kV}$, $110/10\text{ kV}$, $150/20\text{ kV}$, or $150/10\text{ kV}$, plus specialized $30\text{ kV}$ and $50\text{ kV}$ installations at *Moerdijk* and *Limmel Maastricht*) and the primary **MS switchgear blocks (*MS-schakelinstallaties* / *MS-blokken*)**.
   * **Standardized Enexis Modular Design (`IP 2026 Section 6.2.3, p. 59`):** Enexis has standardized its HS/MS substation architecture on **100 MVA HS/MS power transformers** paired with **43 MVA or 86 MVA MS switchgear installations** (where a standard full expansion module adds **86 MVA / ~86 MW** of firm $N-1$ capacity). The maximum standardized design for a new Enexis HS/MS station comprises **5 transformers and 4 MS switchgear installations**, yielding a maximum station capacity of **344 MW**.
   * Internally, each HS/MS station is divided into electrically segregated busbar blocks (designated e.g. `Blok MS00`, `Blok MS01`, `Blok MS10` in Regio Noord, `Blok A`, `Blok B`, `Blok C` in Noord-Brabant, and `Systeem X`, `Systeem Noord`, `Systeem R`, `MST Netdeel 1–6` in Limburg) so that short-circuit currents remain below switchgear breaking limits (typically $20\text{ kA} - 25\text{ kA}$).
3. **Medium-Voltage Transport Network (**$\text{MS-T}$**, $20\text{ kV}$ & $10\text{ kV}$, *MST Netdelen*):**
   * From the HS/MS busbar blocks, heavy underground XLPE trunk cables ($240\text{ mm}^2 - 630\text{ mm}^2$ aluminum) form the **MS-T (*Middenspanning Transportnet*)**, feeding **~1,460 MS transport and regulation stations (*regelstations / schakelstations*)** as well as individual **MS-T *grootverbruikers* with contracted capacity $> 1.5\text{ MW}$ up to $10\text{ MVA}$** (and custom redundant double-circuits up to $15–20\text{ MVA}$).
   * In legacy $10\text{ kV}$ provinces (Groningen, Drenthe, Overijssel, and parts of Brabant/Limburg), Enexis increasingly deploys $20\text{ kV}$ MS-T transport backbones with $20/10\text{ kV}$ *regeltransformatoren* at intermediate MS stations to bridge long distances without excessive voltage drop.
4. **Medium-Voltage Distribution Rings (**$\text{MS-D}$**, $10\text{ kV}$ & $20\text{ kV}$):**
   * Downstream of the HS/MS stations and MS-T *regelstations*, finer underground cable rings ($95\text{ mm}^2 - 240\text{ mm}^2$ Al, totaling **48,400 km** across MS-T and MS-D) form the **MS-D (*Middenspanning Distributienet*)**.
   * MS-D rings connect **MS-D *grootverbruikers* ($160\text{ kW}$ to $1.5\text{ MW}$)** via customer-owned compact switchgear kiosks and feed **39,150 active Enexis MS/LS distribution transformer stations (*E-ruimtes / wijktransformatorstations*)**.
   * **Meshed Construction vs. Radial Operation:** Physically, every MS-D ring is built as a closed loop between two busbars or stations to satisfy the statutory $N-1$ security criterion (*enkelvoudige storingsreserve*). Operationally, however, every ring contains a **normally open switch (*netopening*)**, converting the physical mesh into two **radial trees** during normal operation to prevent circulating currents and ensure selective overcurrent relay coordination.
5. **Low-Voltage Street Grids (**$\text{LS}$**, $0.4\text{ kV}$ / $400\text{ V}$ Three-Phase) & Coincident Load Parameters (`Bijlage 10.15`, p. 166):**
   * Each `MS_LS_station` steps $10\text{ kV}$ or $20\text{ kV}$ down to $0.4\text{ kV}$ via a distribution transformer (typically $250\text{ kVA}$, $400\text{ kVA}$, $630\text{ kVA}$, or $1,000\text{ kVA}$) and feeds 4 to 10 radial underground $0.4\text{ kV}$ street cables (**69,400 km** active transport cables, plus **~31,400 km** public lighting cables).
   * In **Bijlage 10.15 (p. 166)** of *Investeringsplan 2026–2035*, Enexis publishes its empirical low-voltage simultaneity (*gelijktijdigheid*) planning norms evaluated across **~100 residential connections** behind an MS/LS transformer:
     * **All-Electric Heat Pump:** `2.2–5.2 kWp` individual connection peak $\rightarrow$ **`1.5–3.6 kW` coincident peak per unit** (`~68%` cold-wave simultaneity!).
     * **Hybrid Heat Pump:** `1.2–2.2 kWp` individual peak $\rightarrow$ **`0.6–1.4 kW` coincident peak per unit**.
     * **Residential Home EV Charger:** `11.0 kWp` individual peak $\rightarrow$ **`1.3 kW` coincident peak per charger** (`~11.8%` simultaneity).
     * **Public Street EV Charger:** `17.25 kWp` individual peak $\rightarrow$ **`2.5 kW` coincident peak per charger** (`~14.5%` simultaneity).
     * **Residential Rooftop Solar PV:** `4.5–5.7 kWp` installed $\rightarrow$ **`65%` coincident feed-in factor** (`2.9–3.7 kW` simultaneous injection during cloudless noon).

---

## 1.4 Structural Mismatch: Exponential Demand/Generation Growth vs. 5–10 Year Grid Expansion Lead Times

The root cause of structural congestion in the Enexis network is a fundamental **temporal asymmetry** between the deployment speed of customer assets and the construction lead time of high- and medium-voltage grid infrastructure:
* **Customer Asset Lead Times (6–24 Months):** A commercial rooftop solar installation ($1–5\text{ MW}_{\text{p}}$), an industrial electric boiler ($10–50\text{ MW}_{\text{e}}$ subsidized under SDE++), a logistics depot megawatt charging hub ($2–10\text{ MW}$), or a residential heat-pump neighborhood can be procured, permitted, and commissioned within **6 to 24 months**.
* **Enexis & TenneT Grid Expansion Lead Times (1.3 to 10 Years):** In **Section 6.2.4 (p. 62)** of the *Investeringsplan 2026–2035*, Enexis publishes the empirical phase-by-phase duration of its primary substation investments (Table 1.2).

#### Table 1.2: Empirical Project Lead Times for Enexis HS/MS Substation Reinforcements
*Source: Enexis Netbeheer Definitief Investeringsplan 2026–2035, Section 6.2.4 (Doorlooptijden van investeringen in HS/MS-stations, p. 62).*

| Reinforcement Type | Phase 1: Initiative (Land, Spatial Zoning) | Phase 2: Definition & Design (Permits, Engineering) | Phase 3: Execution (Civil Works, Installation, Testing) | **Total Lead Time (Incl. Initiative)** | **Lead Time (Excl. Initiative)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Upgrading an existing HS/MS Transformer (*Verzwaren bestaande trafo*)** | ~4 months | ~7 months | ~5 months | **~16 months (~1.3 yrs)** | **< 1 year (12 mos)** |
| **2. Expanding an existing HS/MS Station (+2 HS/MS Trafos & +2 MS Installations)** | ~13 months | ~29 months | ~18 months | **~60 months (~5.0 yrs)** | **~47 months (~4.0 yrs)** |
| **3. Building a completely new HS/MS Station (*Nieuwbouw HS/MS-station*)** | **~48 months (~4 yrs)** | **~36 months (~3 yrs)** | **~36 months (~3 yrs)** | **~120 months (~10.0 yrs)** | **~72–84 months (~6–7 yrs)** |

### 1.4.1 Five Structural Bottlenecks Delaying Physical Grid Expansion (`Bijlage 10.3` IP 2026, pp. 112–120)

In **Bijlage 10.3 (pp. 112–120)** of the *Investeringsplan 2026–2035*, Enexis discloses that **more than 40 out of nearly 90 major HS/MS station projects** in its pipeline have suffered schedule delays, with an **average delay exceeding 1 year** per delayed project. Five compounding constraints drive this execution gap:

1. **Spatial Procedures, Land Acquisition & Permitting (*Ruimtelijke inpassing & Omgevingswet*):** A modern standardized 344 MW HS/MS station requires **2 to 5 hectares** of land (and combined TenneT/Enexis 380/150/20 kV complexes such as *Station Moerdijk* or *Graetheide* require **35 to 45 hectares**), plus wide underground cable corridors free of tree roots, gas pipelines, and archaeological constraints. Municipal zoning changes (*omgevingsplanwijzigingen*), Council of State (*Raad van State*) appeals by adjacent landowners, and compulsory purchase (*onteigening*) routinely consume **4 to 7 years** before a single spade enters the ground.
2. **Nitrogen Deposition Regulations (*Stikstof / AERIUS*):** Construction equipment, civil transport, and SF6/insulation works near Natura 2000 areas (particularly across the Peel in Brabant/Limburg, Sallandse Heuvelrug in Overijssel, and Drents-Friese Wold) require complex *AERIUS* nitrogen calculations and nature permits (*Natuurvergunningen*), even using zero-emission electric construction machinery.
3. **Global Supply Chain Bottlenecks for Power Transformers & Switchgear:** Lead times from European transformer manufacturers (e.g., Royal SMIT, Siemens Energy, Hitachi Energy) for 100 MVA HS/MS transformers and 20 kV GIS switchgear have stretched from 12–18 months pre-2021 to **30–48 months**, driven by global grain-oriented electrical steel (GOES) and copper winding shortages. Enexis mitigates this only partially via multi-billion-euro long-term frame agreements for standardized 100 MVA transformers and 43/86 MVA MS blocks.
4. **Acute Shortage of Certified Electrical Technicians (*Maakbaarheidsgat* & *Buurtaanpak* Gap):**
   * In **Tabel 4.1 (p. 33)** and **Tabel 9.1 (p. 80)** of IP 2026–2035, Enexis quantifies the gap between the **required (*benodigd*)** 2026–2028 investment volume (**€7,424 million** incl. ICT/OT) and the **feasible (*maakbaar*)** work package (**€6,910 million**)—a 3-year **execution deficit (*maakbaarheidsgat*) of €514–520 million** (concentrated entirely in Electricity Capacity: €5,420M feasible vs. €5,940M required).
   * Even more acutely at the neighborhood level (**Tabel 6.1 & 6.2, p. 52**), Enexis's **Buurtaanpak** requires reinforcing **888 neighborhoods** in 2026–2028 (**185** in 2026, **311** in 2027, and **392** in 2028), but technician and contractor constraints limit feasible execution to **458 neighborhoods** (**130** in 2026, **156** in 2027, and **172** in 2028)—a **51.6% execution rate** leaving **430 neighborhoods deferred**. To break this bottleneck, Enexis launched the **LV-NExT Challenge** in **September 2025** (*Section 4.3.2, p. 34*) to procure next-generation plug-and-play MS/LS compact stations and automated cable laying systems that cut neighborhood installation man-hours by >30%.
5. **Upstream TenneT Coupling Delays:** Even when Enexis completes its 100 MVA transformer and 86 MVA MS switchgear bays on schedule, the capacity cannot be energized until TenneT completes the corresponding 110 kV or 150 kV bay (*HS-veld*), busbar reinforcement, and 380/150 kV or 380/110 kV coupling transformers.

---

## 1.5 Coupling Dependency Between TenneT's 110/150/380 kV Grid and Enexis's 10/20 kV Grid

The electrical coupling between TenneT and Enexis operates as a tightly coupled cascade where bottlenecks propagate bidirectionally across the `HS_MS_station` boundary:

$$\text{TenneT } 380/220\text{ kV Backbone} \;\xrightarrow{S_{\text{koppel}}^{\max}}\; \text{TenneT } 150/110\text{ kV Pocket} \;\xrightarrow{S_{\text{HS-veld}}^{\max}}\; \text{Enexis HS/MS Trafo } (100\text{ MVA}) \;\xrightarrow{S_{\text{MS-blok}}^{\max}}\; \text{Enexis } 20/10\text{ kV MS-T/MS-D}$$

### 1.5.1 Analysis of `Bijlage 10.4` (*Relatie congestiegebieden Elektriciteit*, pp. 125–132)

In **Bijlage 10.4 (pp. 125–132)** of the *Investeringsplan 2026–2035*, Enexis cross-tabulates the scarcity phase of every primary station on the **Enexis MS side** against the **TenneT HS side** (as of the 1 September 2025 reference date, compiled verbatim in [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](../data/enexis_hs_ms_stations_ip2026_matrix.csv)). Three distinct coupling regimes emerge:

1. **Upstream TenneT-Dominated Congestion (Enexis `Fase 0` / TenneT `Fase 2 met CM`):**
   * Across **Drenthe, Overijssel, Noord-Brabant, and Limburg**, TenneT's 110 kV and 150 kV provincial grids are locked in **Phase 2 with Congestion Management (*Fase 2 met CM*)** for **Demand (*Afname*)** across all stations (and for **Feed-in (*Opwek*)** across Overijssel, Noord-Brabant, Limburg, and 3 Drenthe stations, with the remaining 9 Drenthe stations in TenneT `Fase 1` for *Opwek*).
   * Consequently, out of **83 Enexis primary station records** where Enexis's own local station is in **`Fase 0`** for *Afname* (`Bijlage 10.4`), **82 station records are completely blocked from granting firm transport capacity** because the upstream TenneT HV pocket is saturated (**TenneT = `Fase 2 met CM`**; the 83rd, `Eemshaven Midden`, sits in TenneT `Fase 1`). Examples include:
     * *Noord-Brabant (Afname):* `Bergen op Zoom`, `Best`, `Biesbosch`, `Boxtel`, `Breda`, `Cuijk`, `Dinteloord`, `Eindhoven Noord/Oost/Zuid`, `Geertruidenberg`, `Helmond Oost`, `'s-Hertogenbosch Noord/West`, `Moerdijk`, `Oosteind`, `Oss`, `Princenhage`, `Tilburg Centrum/West`, `Woensdrecht`, plus **`Hapert`** after Enexis completed `HPT-i1*` and officially **withdrew (`Ingetrokken`)** its local Enexis *congestieonderzoek* on **19 October 2026**.
     * *Limburg (Afname):* `Beek`, `Belfeld`, `Blerick`, `Boekend`, `Born`, `Boschpoort`, `Buggenum`, `Californië`, `Gennep`, `Heer`, `Helden`, `Horst`, `Huskensweg`, `Limmel`, `Lutterade`, `Maalbroek`, `Merum`, `Roermond`, `Schoonbron`, `Terwinselen`, `Treebeek`, `Weertheide`, `Witte Vrouwenveld`.
     * *Overijssel & Drenthe (Afname):* `Almelo Mosterdpot`, `Almelo Urenco`, `Dedemsvaart`, `Deventer Bergweide/Platvoet`, `Enschede Heekstraat/Marssteden/Vechtstraat`, `Goor`, `Haaksbergen`, `Hengelo Bolderhoek/Weideweg`, `IJsselmuiden`, `Kampen`, `Losser`, `Nijverdal`, `Oldenzaal`, `Olst`, `Steenwijk`, `Tubbergen`, `Zwolle Frankhuis/Hessenweg/Weteringkade`, `Zwartsluis`, `Beilen`, `Coevorden`, `Emmen Weerdinge`, `Klazienaveen Zwet`, `Marsdijk`, `Meppel`, `Musselkanaal Zandberg`, plus **`Zeyerveen`** (completed Oct 2026).
   * Conversely, in **Groningen**, TenneT's 110/220/380 kV grid at `Eemshaven Oost`, `Meeden`, and `Weiwerd` is in **Fase 0 for Demand (*Afname*)** (and `Eemshaven Midden` is in TenneT `Fase 1`). There, the **19.0 MW** demand deficit at `Weiwerd` (`WEW-a`) and the `Fase 1a` investigations at `Eemshaven Oost` and `Meeden` are purely local **Enexis HS/MS station bottlenecks**.
2. **Double Congestion (Both Enexis and TenneT in `Fase 1`, `Fase 1a`, or `Fase 2`):**
   * Out of the remaining **36 primary station records with local Enexis *Afname* scarcity** (`2 Fase 1` + `7 Fase 1a` + `1 Fase 2 zonder CM` + `26 Fase 2 met CM`), **33 station records** (`26` double `Fase 2` + `7` Enexis `Fase 1/1a` under TenneT `Fase 2 met CM`—such as `Stadskanaal`, `Veendam`, `Winsum-Ranum`, `Bargermeer`, `Gasselte Kraanlanden`, `Hoogeveen`, `Veenoord`, `Zeyerveen`, `Enschede Wesselerbrink`, `Hardenberg`, `Ommen Dante`, `Rijssen`, `Raalte`, `Vroomshoop`, `Vollenhove`, `Aarle Rixtel`, `Eindhoven West`, `Eerde`, `Etten`, `Helmond Zuid`, `Haps`, `Hapert`, `Maarheeze`, `Roosendaal`, `Tilburg Noord/Zuid`, `Uden`, `Waalwijk`, `Kelpen`, `Maasbracht`, `Nederweert`, `Venray`, alongside `Groningen Bornholmstraat`)—and **56 primary station records for *Opwek***—face simultaneous scarcity on **both** the Enexis HS/MS station and the upstream TenneT HV grid (whereas 3 local scarcity stations in Groningen—`Eemshaven Oost`, `Meeden`, `Weiwerd`—have TenneT `Fase 0`). Resolving double-congested queues requires synchronized capital execution by both operators.
3. **Methodological Shift to Joint Enexis + TenneT Commissioning Year (*Gezamenlijk IBN-jaar*):**
   * In the *Investeringsplan 2024–2033*, Enexis reported the commissioning year (*Inbedrijfnamejaar*, IBN) of its own transformer/switchgear installation even if TenneT's HV bay was not yet ready.
   * In **Investeringsplan 2026–2035 (`Bijlage 10.2` & `Bijlage 10.3`)**, Enexis reformed its reporting to state the **joint Enexis + TenneT commissioning year**—the year when customers actually receive transport capacity. A prime illustration cited in **Bijlage 10.3 (p. 113)** is **Almelo Mosterdpot (`AMLM-i1`)**: while Enexis's own station expansion shifted by 9 months from 2026 to 2027, the official joint IBN year in IP 2026 shifted from **2026 to 2030** because TenneT's upstream 110 kV bay expansion will not be energized until 2030.
   * Furthermore, in **Noord-Brabant**, TenneT and Enexis are executing a fundamental topological split of the overloaded provincial $150\text{ kV}$ ring into **isolated $150\text{ kV}$ load pockets (*deelnetten*)**, each anchored by a dedicated $380/150\text{ kV}$ substation (*Geertruidenberg*, *Tilburg-Noord / Boxtel*, *Eindhoven-Oost*, and the new *Station Moerdijk*), preventing loop flows from paralyzing regional HS/MS stations.

---

# Section 2: Deep Technical Research — Network Graph Topology, Bottleneck Mapping & Industrial Load Triangulation

## 2.1 Four-Layer Data Inventory & Schema Cross-Examination

Reconstructing an end-to-end digital twin of the Enexis distribution network—capable of linking high-voltage substation bottlenecks to individual medium-voltage cable rings and large industrial consumers (*grootverbruikers*)—requires fusing four distinct open data layers published across Dutch energy institutions.

```mermaid
flowchart LR
    subgraph LayerA["Layer A: Congestion & Capacity Status"]
        A1["NBNL Landelijke Capaciteitskaart v2.1/v3.0<br/>GeoJSON / ArcGIS Feature Service<br/>(Afname, Invoeding, LS-Capaciteitskaart)"]
        A2["Enexis Monthly Capacity Updates &<br/>549 Published Congestieonderzoeken PDFs<br/>(-ea, -et, -ta, -tt + Ingetrokken status)"]
    end

    subgraph LayerB["Layer B: Physical GIS Network Topology"]
        B1["Enexis Liggingsgegevens Elektriciteitsnet<br/>(EPSG:28992 Shapefile / GPKG / WKT CSV)<br/>1. HS_MS_station  2. MS_station<br/>3. MS_verbinding  4. MS_LS_station<br/>5. LS_station     6. LS_verbinding"]
    end

    subgraph LayerC["Layer C: 10-Yr Investments & Time-Series"]
        C1["Enexis Investeringsplan 2026-2035<br/>Bijlage 10.2 (119 Stations KM/EV)<br/>Bijlage 10.3 (Vertragingen)<br/>Bijlage 10.4 (Relatie TenneT)<br/>Bijlage 10.6 (Flexbehoefte MWh)<br/>Bijlage 10.11 & 10.14-10.16"]
        C2["Enexis Time-Series Open Data<br/>Profiel station congestiemanagement (15-min)<br/>Afgeroepen congestievermogen (Art. 9.8)"]
    end

    subgraph LayerD["Layer D: Grootverbruiker Triangulation (>3x80A)"]
        D1["PBL / TNO MIDDEN Database & ESDL<br/>(Plant-level MW/PJ profiles & COPs)"]
        D2["RVO Emissieregistratie (PRTR X,Y)<br/>& NEa EU-ETS Registry (with psi_proc & EF_fuel)"]
        D3["RVO SDE++ Projecten in Beheer<br/>(E-boilers, Heat Pumps, PV/Wind MW)"]
        D4["PDOK IBIS Bedrijventerreinen (WFS)<br/>& CBS StatLine 82538NED / 83882NED"]
        D5["CES 3.0 & Provincial pMIEK<br/>(2030-2035 Industrial MW Requests)"]
    end

    subgraph GraphTwin["Multi-Layered Attributed Spatial Graph G = (V, E)"]
        GT["Attributed Graph in EPSG:28992<br/>Nodes V: Substations, MS-T, MS/LS, Industrial Loads<br/>Edges E: Meshed Rings + Radial Netopeningen<br/>Polygons P: Voedingsgebieden x IBIS Parks"]
    end

    LayerA --> GraphTwin
    LayerB --> GraphTwin
    LayerC --> GraphTwin
    LayerD --> GraphTwin
```

---

### 2.1.1 Layer A: Congestion & Capacity Status Data

1. **Landelijke Capaciteitskaart (Netbeheer Nederland / Partners in Energie):**
   * **Portals & API Endpoints:** Interactive portal at [`capaciteitskaart.netbeheernederland.nl`](https://capaciteitskaart.netbeheernederland.nl/), machine-readable GeoJSON and ArcGIS Feature Services at [`data.partnersinenergie.nl/capaciteitskaart`](https://data.partnersinenergie.nl/capaciteitskaart), and formal LinkML/JSON-Schema specifications under the **NBNL Capaciteitskaart Information Model v2.1 / v3.0** ([`modellen.netbeheernederland.nl`](https://modellen.netbeheernederland.nl/); [GitHub Repository](https://github.com/Netbeheer-Nederland/capaciteitskaart)).
   * **Data Schema (`HeatmapDataSet` $\rightarrow$ `EnergyArea` $\rightarrow$ `AreaCapacity` / `CongestionInfo`):** Each `EnergyArea` polygon represents the electrical feeding territory (*voedingsgebied*) of an Enexis `HS_MS_station` (or TenneT HV pocket) and exposes separate attribute records for **Demand (*Afname*)** and **Feed-in (*Invoeding*)**:
     * `shortName` / `id`: Station identifier (e.g., `ZLH` for *Zwolle Hessenweg*, `EHVW` for *Eindhoven West*).
     * `colorCode`: Standardized four-phase regulatory congestion status (ACM *Netcode Elektriciteit* Art. 9.5–9.10):
       * **Transparant / Wit (Fase 0 — Regulier beheer):** Transport capacity available (`presentCapacity > neededCapacity`); immediate firm allocation.
       * **Geel (Fase 1 — Dreigende transportschaarste):** Available margin nearly exhausted; preparation for congestion investigation and market solicitation.
       * **Oranje (Fase 1a — In onderzoek naar congestiemanagement):** Formal pre-notification (*vooraankondiging*) filed with ACM; mandatory 6–12 month *congestieonderzoek* active; new requests placed in waiting queue (`queuedCapacity`); active solicitation of CBC/CSC/GOPACS flexibility.
       * **Rood (Fase 2 — Structurele congestie):** Investigation concluded that either technical limits (150% ceiling) or financial limits (€1.02/MWh ceiling) are reached, or insufficient market flexibility exists (`Fase 2 met CM` vs. `Fase 2 zonder CM`); queue remains locked until physical reinforcement (`expectedExpansionYear`).
     * `presentCapacity` (installed firm $N-1$ capacity in MW/MVA), `neededCapacity` (contracted peak capacity in MW/MVA), `queuedCapacity` (total MW waiting in queue), and `numberOfQueuedRequests` (count of queued *grootverbruik* requests).
   * **Low-Voltage Capacity Map (*LS-Capaciteitskaart*):** Harmonizes DSO low-voltage tools (including the **Enexis Stroomnetchecker**) to expose transformer loading and voltage constraints across the **39,150 MS/LS transformer areas** and $0.4\text{ kV}$ street feeders.
2. **Enexis Monthly Capacity Updates & Station Congestion Reports (*Congestieonderzoeken*):**
   * Enexis publishes monthly **Update Netcapaciteit** bulletins ([`enexis.nl/zakelijk/netcapaciteit`](https://www.enexis.nl/zakelijk/netcapaciteit)) tracking monthly phase transitions and **549 formal PDF *Congestiemanagementrapporten*** ([`enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken`](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken)).
   * Crucially, Enexis tags every investigation with a four-way suffix distinguishing local MS bottlenecks from upstream TenneT HV bottlenecks, plus lifecycle status (`Loopt`, `Afgerond`, or **`Ingetrokken` [Withdrawn]**—which occurs for two distinct operational reasons: **(a) TSO Handover:** e.g., `Steenwijk` (`25-11-2022`), `Boekend` (`25-11-2022`), and `Almelo Mosterdpot: blok MS00–MS40` (`16-05-2024`), which Enexis withdrew because the binding bottleneck proved to reside in TenneT's upstream HV network and TenneT assumed the investigation; versus **(b) Completed Local Enexis Upgrade:** e.g., `Winsum-Ranum: blok MS10`, `Zeyerveen: blok MS10`, and `Hapert: blok A en B`, all withdrawn on `19-10-2026` following local substation/switchgear commissioning):
     * `-ea` (*Enexis Afname*): Local Enexis HS/MS transformer, busbar block, or MS-T netdeel demand bottleneck.
     * `-et` (*Enexis Teruglevering*): Local Enexis HS/MS transformer, busbar block, or MS-T netdeel feed-in bottleneck.
     * `-ta` (*TenneT Afname*): Upstream TenneT 110/150/380 kV demand bottleneck affecting the Enexis station.
     * `-tt` (*TenneT Teruglevering*): Upstream TenneT 110/150/380 kV feed-in bottleneck affecting the Enexis station.

---

### 2.1.2 Layer B: Physical Network Topology (GIS `Liggingsgegevens elektriciteitsnet`)

Published via the **Enexis Open Data Portal** ([`enexis.nl/over-ons/waar-staan-wij-voor/open-data`](https://www.enexis.nl/over-ons/waar-staan-wij-voor/open-data)) and the **Nationaal Energiedataportaal** ([`energiedatawijzer.nl`](https://energiedatawijzer.nl/) / [`data.overheid.nl`](https://data.overheid.nl/)), the `Liggingsgegevens elektriciteitsnet` dataset provides the complete physical geography of Enexis's grid in **EPSG:28992 (RD New)** across six vector sub-layers (Shapefile, GeoPackage, and WKT CSV):
1. `HS_MS_station` (Point/Polygon): Primary substations stepping $110/150\text{ kV}$ down to $10/20/30/33/50\text{ kV}$ (119–120 active stations).
2. `MS_station` (Point/Polygon): Medium-voltage transport/switching stations (*regelstations / schakelstations*, ~1,460 active Enexis stations) plus customer-owned MS stations.
3. `MS_verbinding` (LineString/MultiLineString): **48,400 km** of underground $10\text{ kV}$, $20\text{ kV}$, and $30/33\text{ kV}$ transport and distribution cable segments (`STATUS = 'In bedrijf'`).
4. `MS_LS_station` (Point): **39,150 active MS/LS neighborhood distribution transformer kiosks (*E-ruimtes*)** stepping $10/20\text{ kV}$ down to $0.4\text{ kV}$.
5. `LS_station` (Point): Low-voltage $0.4\text{ kV}$ street sectioning and distribution cabinets (*verdeelkasten*).
6. `LS_verbinding` (LineString): **69,400 km** of active $0.4\text{ kV}$ street mains and service branch cables (plus ~31,400 km public lighting cables).

---

### 2.1.3 Layer C: Engineering Bottlenecks, 10-Year Investment Plans & Curtailment Time-Series

1. **Enexis Definitief Investeringsplan (IP) 2026–2035 ([Official IP 2026 PDF](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf)):**
   * **Bijlage 10.2 (pp. 85–110):** Complete engineering register of all **119 major HS/MS station bottleneck records** (`[CODE]-a` for *afname*, `[CODE]-o` for *opwek*), specifying voltage level, first year of overload (`Jaar van optreden`), MW deficit in year 1 (`Capaciteitstekort 1e jaar`, where underlined figures denote MS-installation bottlenecks) and in 2035 (`Capaciteitstekort 2035`, whole-station deficits) across scenarios **GB (*Gezamenlijke Balans*)**, **KM (*Koersvaste Middenweg* — central timing baseline)**, and **EV (*Eigen Vermogen* — robust sizing baseline)**, matched to specific expansion projects (`[CODE]-i1/i2` and new stations `NB-[CODE]-i1`), project status (*Studie* vs. *Opdracht*), and joint Enexis+TenneT commissioning year (*IBN*).
   * **Bijlage 10.3 (pp. 112–120):** Root-cause register of project schedule changes between IP 2024 and IP 2026.
   * **Bijlage 10.4 (pp. 125–132):** Station-by-station comparison of Enexis vs. TenneT congestion phases.
   * **Bijlage 10.6 (pp. 134–140):** Theoretical annual flexibility requirement (*Flexbehoefte* in **MWh/year**) per bottleneck for 2026, 2030, and 2035 after planned investments.
   * **Bijlage 10.11 (pp. 151–156):** Provincial spatial maps and summary tables of **130 existing HS/MS station expansions** and **42 new-build HS/MS stations**.
   * **Bijlage 10.14–10.16 (pp. 159–255):** Prioritization methodology (EENS at €0.50/customer-minute and ROBAM risk matrix), LS simultaneity norms, and responses to **160+ stakeholder *Zienswijzen*** from provinces, municipalities, and industrial users.
2. **Enexis Time-Series & Dispatched Flexibility Datasets:**
   * **Profiel station congestiemanagement:** Open 15-minute / hourly annual load profiles (`Datum_Tijd`, `Belasting_MW`, `Beschikbare_Capaciteit_MW`, `Overschrijding_MW`) characterizing peak duration curves on congested HS/MS stations.
   * **Afgeroepen congestievermogen:** Mandatory monthly publication under **Article 9.8 of the ACM *Systeemcode Elektriciteit*** reporting actual dispatched MWh volumes, peak MW curtailed, product type (GOPACS redispatch vs. bilateral CBC/CSC), and financial compensation (EUR) per station.

---

### 2.1.4 Layer D: Large Industrial & Non-Household Consumers (*Grootverbruikers*) and the 10/20 Privacy Rule

Under the Dutch *Elektriciteitswet 1998* / *Energiewet 2026* and GDPR (*AVG*) statistical disclosure controls enforced by Netbeheer Nederland and CBS, individual smart-meter consumption data is strictly anonymized via the **10/20-regel** and **dominantieregel**:
* **The 10-Connection Rule (PC6 *Kleinverbruik* Open Data):** In Enexis's postcode-level open consumption datasets (`Kleinverbruik_YYYY.csv`), **100% of *grootverbruikers* ($>3\times80\text{ A}$) are completely excluded**, and any 6-character postcode (`PC6`) with $<10$ active connections is merged with adjacent postcodes (`POSTCODE_VAN`–`POSTCODE_TOT`).
* **The 20-Connection & Dominance Rule (*Grootverbruik* Aggregations):** In CBS and regional grid operator aggregations of *grootverbruik* data at the neighbourhood (*buurt*), PC4, or SBI-sector level, values are suppressed (`geheim` / `.`) whenever a cell contains **fewer than 10 to 20 connections**, or when **1 or 2 dominant industrial facilities account for $>75\%–85\%$ of total cell demand (*dominantieregel*)**.

To overcome this statistical suppression and map exact industrial load centers and their MW demand trajectories across Groningen, Drenthe, Overijssel, Noord-Brabant, and Limburg, we cross-reference six open public datasets (detailed in Table 2.1).

#### Table 2.1: Six-Source Open Data Triangulation Architecture for Mapping Enexis *Grootverbruikers* ($>3\times80\text{ A}$)
| # | Open Dataset & Institution | Spatial Resolution & Key Identifiers | Extracted Electrical / Thermal Attributes | Verifiable Portal / API URL |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **MIDDEN Database & ESDL** (PBL & TNO) | Individual manufacturing plant coordinates & ESDL asset graphs (`PowerPlant`, `EBoiler`, `HeatPump`, `IndustrialLoad`) | Current electrical baseload ($\text{MW}_{\text{e}}$, $\text{PJ}_{\text{e}}/\text{yr}$), thermal steam/furnace demand ($\text{PJ}_{\text{th}}/\text{yr}$), process COPs, and decarbonization pathways | [`pbl.nl/en/middenweb`](https://www.pbl.nl/en/middenweb) / [`esdl.nl`](https://www.esdl.nl/) / [`github.com/pbl-nl/MIDDEN`](https://github.com/pbl-nl/MIDDEN) |
| **2** | **RVO Emissieregistratie (PRTR)** & **NEa EU-ETS Registry** | Exact point coordinates (`X, Y` in `EPSG:28992`), KvK number, SBI 2008 code for $>700$ PRTR sites & ~380 EU-ETS sites ($>20\text{ MW}_{\text{th}}$) | Verified annual fossil $\text{CO}_2$, $\text{NO}_x$, $\text{SO}_2$ emissions ($\text{kg/yr}$), enabling inversion of thermal fuel input after deducting process $\text{CO}_2$ ($\psi_{\text{proc}, k}$) | [`emissieregistratie.nl`](https://www.emissieregistratie.nl/) / [`emissieautoriteit.nl`](https://www.emissieautoriteit.nl/) |
| **3** | **RVO SDE++ Projecten in Beheer** | Applicant legal entity, exact 6-digit postcode / municipality, realization status | Contracted MW capacity of subsidized industrial **e-boilers ($10–50\text{ MW}_{\text{e}}$)**, **industrial heat pumps**, **rooftop/ground PV ($\ge 1\text{ MW}_{\text{p}}$)**, and **wind** | [`rvo.nl/subsidies-financiering/sde/feiten-en-cijfers`](https://www.rvo.nl/subsidies-financiering/sde/feiten-en-cijfers) |
| **4** | **PDOK IBIS Bedrijventerreinen** | Polygon boundaries (`EPSG:28992`) of all ~3,800 Dutch business/industrial parks (`TERREIN_ID`, `NAAM`) | Gross/net area ($\text{ha}$) and maximum environmental zoning category (**HMC 1–6**, isolating heavy industrial HMC 4.2–6.0 clusters) | [`pdok.nl`](https://www.pdok.nl/) (`service.pdok.nl/provincies/ibis/wfs/v1_0`) |
| **5** | **Enexis `Opwekdata GV`** & **CBS StatLine (`82538NED`, `83882NED`)** | CBS Buurtcode (`BU_CODE`), Municipality, COROP, and 2-digit **SBI 2008 sector** (`C10`–`C29`) | Neighbourhood-level *grootverbruik* solar/wind kW (`Opwekdata GV`) and sectoral electricity ($\text{GWh}$) + gas ($\text{Mm}^3$) deliveries (`82538NED`) | [`opendata.cbs.nl/statline/#/CBS/nl/dataset/82538NED`](https://opendata.cbs.nl/statline/#/CBS/nl/dataset/82538NED) |
| **6** | **CES 3.0** & **Provincial pMIEK Registers** | Industrial cluster nodes (Chemport, Chemelot, Moerdijk, Brainport, Cluster 6 Twente/Zwolle) | Facility- and cluster-level MW grid capacity requests and prioritized TenneT/Enexis substation expansions for 2026–2035 | [`verduurzamingindustrie.nl`](https://www.verduurzamingindustrie.nl/) / [`pbl.nl`](https://www.pbl.nl/publicaties/reflectie-op-cluster-energiestrategieen-2024-ces-30) |

---

## 2.2 Mathematical Graph Representation & Topology Reconstruction ($G = (V, E)$)

A complete, self-contained reference implementation of the mathematical formulations below is provided in [`src/enexis_graph_topology_pipeline.py`](../src/enexis_graph_topology_pipeline.py) (classes [`SpatialGridIndex2D`](../src/enexis_graph_topology_pipeline.py#L85-L141), [`extract_multi_root_radial_forest`](../src/enexis_graph_topology_pipeline.py#L196-L249), [`solve_radial_distflow`](../src/enexis_graph_topology_pipeline.py#L263-L370), [`run_enexis_ms_reconfiguration_benchmark`](../src/enexis_graph_topology_pipeline.py#L373-L433), and [`triangulate_facility_electrification_mw`](../src/enexis_graph_topology_pipeline.py#L569-L609)).

### 2.2.1 Multi-Layered Attributed Graph Definition & $O(|E|)$ Spatial Snapping

We model the Enexis distribution network in `EPSG:28992` (where planar Euclidean coordinates $(x_i, y_i) \in \mathbb{R}^2$ are measured directly in meters) as a multi-layered attributed undirected graph:

$$G = \left(V, E, \mathcal{W}_V, \mathcal{W}_E\right)$$

The vertex set $V$ is partitioned into five disjoint electrical hierarchy tiers:

$$V = V_{\text{HS/MS}} \;\cup\; V_{\text{MS-T}} \;\cup\; V_{\text{MS/LS}} \;\cup\; V_{\text{LS}} \;\cup\; V_{\text{GV}}$$

where:
* $V_{\text{HS/MS}}$ ($|V_{\text{HS/MS}}| \approx 120$): Primary HV/MV substations (`HS_MS_station`), acting as slack/root injection buses coupled to TenneT's $110/150\text{ kV}$ grid, parameterized by installed $N-1$ transformer capacity $S_s^{\text{firm}}$ (MVA), busbar blocks $B_s = \{b_1, \dots, b_m\}$, and congestion phase $\phi_s \in \{0, 1, 1\text{a}, 2\}$.
* $V_{\text{MS-T}}$ ($|V_{\text{MS-T}}| \approx 1,460$): Medium-voltage transport and switching stations (`MS_station`, *regelstations* and *schakelstations*), including $20/10\text{ kV}$ step-down autotransformers.
* $V_{\text{MS/LS}}$ ($|V_{\text{MS/LS}}| = 39,150$): Neighborhood distribution transformer kiosks (`MS_LS_station` / *E-ruimtes*), transforming $10/20\text{ kV}$ to $0.4\text{ kV}$.
* $V_{\text{LS}}$: Low-voltage sectioning cabinets (`LS_station`) and aggregated street load nodes.
* $V_{\text{GV}}$ ($|V_{\text{GV}}| \approx 18,000$ on MS + LS *grootverbruik*): Customer-owned *grootverbruiker* connection nodes looped into `MS_verbinding` (MS-D: $0.16–1.5\text{ MW}$) or connected via dedicated point-to-point feeders to $V_{\text{HS/MS}} \cup V_{\text{MS-T}}$ (MS-T: $1.5–20\text{ MVA}$).

The edge set $E = E_{\text{MS-T}} \cup E_{\text{MS-D}} \cup E_{\text{LS}} \cup E_{\text{trafo}}$ consists of underground cable segments (`MS_verbinding`, `LS_verbinding`) and inter-voltage transformers. Because raw GIS polylines in `Liggingsgegevens` frequently terminate at parcel walls or substation fences $0.5–2.5\text{ m}$ short of the station centroid point geometry, we apply a planar snapping operator $\mathcal{S}_{\delta}$ with tolerance $\delta = 2.5\text{ m}$ in `EPSG:28992` accelerated via a 2D spatial hash grid / KD-tree (`SpatialGridIndex2D` with $50\text{ m}$ cells, achieving $O(|E|)$ complexity across all $40,730+$ station nodes):

$$\forall e \in E_{\text{raw}}, \quad \tilde{\gamma}_e = \mathcal{S}_{\delta}\!\left(\gamma_e, \bigcup_{v \in V} \mathbf{x}_v\right), \quad \ell_e = \frac{\text{Length}_{28992}(\tilde{\gamma}_e)}{1000} \;\; [\text{km}]$$

Each edge $e = (i, j) \in E$ is assigned a complex series impedance $Z_e = R_e + j X_e = (r_e + j x_e)\cdot \ell_e$ ($\Omega$), thermal current limit $I_e^{\max}$ ($\text{A}$), nominal apparent power rating $S_e^{\max} = \sqrt{3}\, V_{\text{nom}}\, I_e^{\max}$ ($\text{MVA}$), and binary switch status $z_e \in \{0, 1\}$.

---

### 2.2.2 Reconciling Physical Meshed MS Rings with Operational Radial Spanning Forests (*Netopeningen*)

Physically, Enexis's medium-voltage distribution network $G_{\text{phys}} = (V_{\text{MS}}, E_{\text{MS}})$ contains numerous cycles (closed rings connecting an `HS_MS_station` busbar through a sequence of $8–25$ `MS_LS_station` kiosks back to the same or an adjacent busbar) to guarantee $N-1$ restoration within minutes of a cable fault.

To rigorously define the **multi-root cyclomatic identity** when multiple primary substations $r \in V_{\text{HS/MS}}$ feed the MS network, we construct the **super-source augmented graph** $\hat{G}_{\text{phys}} = \left(V_{\text{MS}} \cup \{v_0\}, \; E_{\text{MS}} \cup E_0\right)$, where $v_0$ is the virtual TenneT/Enexis super-root connected to every primary substation $r \in V_{\text{HS/MS}}$ by a zero-impedance edge $(v_0, r) \in E_0$ ($|E_0| = |V_{\text{HS/MS}}|$). Assuming $\hat{G}_{\text{phys}}$ has $c_{\hat{G}} = 1$ connected component, the cyclomatic number (circuit rank) of $\hat{G}_{\text{phys}}$ is:

$$\nu\!\left(\hat{G}_{\text{phys}}\right) = \left(|E_{\text{MS}}| + |V_{\text{HS/MS}}|\right) - \left(|V_{\text{MS}}| + 1\right) + 1 = |E_{\text{MS}}| - |V_{\text{MS}}| + |V_{\text{HS/MS}}| = |E_{\text{open}}|$$

Operationally, Enexis operates its MS-D rings as a **radial spanning forest** $F_{\text{op}} = (V_{\text{MS}}, E_{\text{op}})$ rooted at $V_{\text{HS/MS}}$ (equivalently, a spanning tree of $\hat{G}_{\text{phys}}$ rooted at $v_0$), where $E_{\text{op}} = \{e \in E_{\text{MS}} : z_e = 1\}$ and $E_{\text{open}} = E_{\text{MS}} \setminus E_{\text{op}} = \{e \in E_{\text{MS}} : z_e = 0\}$ is the set of **normally open switches (*netopeningen*)**. For $F_{\text{op}}$ to be strictly radial with each downstream node served by a unique directed path from exactly one root busbar $r \in V_{\text{HS/MS}}$, we introduce directed parent-child orientation variables $y_{ij}, y_{ji} \in \{0, 1\}$ for every undirected edge $e = \{i, j\} \in E_{\text{MS}}$ alongside single-commodity connectivity flows $f_{ij} \in \mathbb{R}_{\ge 0}$:

1. **Forest Cardinality & Directed Orientation Constraints:**
   $$\sum_{e \in E_{\text{MS}}} z_e = |V_{\text{MS}}| - |V_{\text{HS/MS}}|, \qquad y_{ij} + y_{ji} = z_e \quad \forall e = \{i, j\} \in E_{\text{MS}}$$
2. **Unique Parent & Root In-Degree Constraints:**
   $$\sum_{i : \{i, j\} \in E_{\text{MS}}} y_{ij} = 1 \quad \forall j \in V_{\text{MS}} \setminus V_{\text{HS/MS}}, \qquad \sum_{i : \{i, r\} \in E_{\text{MS}}} y_{ir} = 0 \quad \forall r \in V_{\text{HS/MS}}$$
3. **Loop-Breaking & Root-Connectivity Flow Constraints:**
   $$\sum_{i : \{i, j\} \in E_{\text{MS}}} f_{ij} - \sum_{k : \{j, k\} \in E_{\text{MS}}} f_{jk} = 1 \quad \forall j \in V_{\text{MS}} \setminus V_{\text{HS/MS}}, \qquad 0 \le f_{ij} \le \left(|V_{\text{MS}}| - |V_{\text{HS/MS}}|\right) y_{ij}$$

On the resulting radial operational forest $F_{\text{op}}$, steady-state AC power flow is governed by the **Branch-Flow (DistFlow) equations** ([`solve_radial_distflow`](../src/enexis_graph_topology_pipeline.py#L263-L370)) for each active directed edge $(i \to j) \in E_{\text{op}}$ at time step $t$:

$$\begin{aligned}
P_{ij, t} &= p_{j, t}^{\text{load}} - p_{j, t}^{\text{gen}} + \sum_{k : (j \to k) \in E_{\text{op}}} \left(P_{jk, t} + R_{jk} \, \ell_{jk, t}\right) \\
Q_{ij, t} &= q_{j, t}^{\text{load}} - q_{j, t}^{\text{gen}} + \sum_{k : (j \to k) \in E_{\text{op}}} \left(Q_{jk, t} + X_{jk} \, \ell_{jk, t}\right) \\
v_{j, t} &= v_{i, t} - 2\left(R_{ij} P_{ij, t} + X_{ij} Q_{ij, t}\right) + \left(R_{ij}^2 + X_{ij}^2\right) \ell_{ij, t} \\
\ell_{ij, t} &= \frac{P_{ij, t}^2 + Q_{ij, t}^2}{v_{i, t}}, \qquad P_{ij, t}^2 + Q_{ij, t}^2 \le \left(S_{ij}^{\max}\right)^2, \qquad \underline{V}^2 \le v_{i, t} \le \overline{V}^2
\end{aligned}$$

where $v_{i,t} = |V_{i,t}|^2$ is the squared nodal voltage magnitude (bounded within $[0.90^2, 1.10^2]\text{ p.u.}$ per the ACM *Netcode Elektriciteit*) and $\ell_{ij,t} = |I_{ij,t}|^2$ is the squared branch current magnitude.

---

### 2.2.3 Spatial Polygon-to-Graph Coupling & Process-$\text{CO}_2$-Corrected Grootverbruiker Load Triangulation

To couple the polygon-based *Landelijke Capaciteitskaart* (`EnergyArea` feeding polygons $\mathcal{P}_{\text{cap}} = \{P_s\}$) and PDOK IBIS industrial estates ($\mathcal{P}_{\text{IBIS}} = \{P_p\}$) with the physical graph $G = (V, E)$ in `EPSG:28992`:

1. **Voronoi-Constrained Graph Partitioning vs. Published *Voedingsgebieden*:**
   Each operational radial tree $T_s \subset F_{\text{op}}$ rooted at primary substation $s \in V_{\text{HS/MS}}$ defines a true topological service basin $V(T_s) = \{i \in V : \text{path}_{F_{\text{op}}}(s, i) \text{ exists}\}$. Where an industrial business park polygon $P_p \in \mathcal{P}_{\text{IBIS}}$ straddles the boundary between two adjacent substation feeding areas $P_{s_1}$ and $P_{s_2}$, we compute the exact area-weighted intersection matrix via `gpd.overlay`:

   $$\alpha_{p, s} = \frac{\text{Area}_{28992}\!\left(P_p \cap P_s\right)}{\text{Area}_{28992}\!\left(P_p\right)}, \qquad \sum_{s \in V_{\text{HS/MS}}} \alpha_{p, s} = 1$$

2. **Process-$\text{CO}_2$-Corrected Facility-Level *Grootverbruiker* Load Triangulation (`v2.0` Formulation):**
   In RVO *Emissieregistratie* (PRTR) and the NEa *EU-ETS Registry*, verified facility-level $\text{CO}_2$ emissions $M_{\text{CO}_2, k}^{\text{total}}$ ($\text{kg/yr}$) combine **fuel combustion emissions** with **non-fuel chemical process, calcination, and feedstock emissions** (such as limestone/dolomite/soda-ash carbonate decomposition $\text{CaCO}_3 \to \text{CaO} + \text{CO}_2$ in mineral wool, glass, ceramics, and sugar lime kilns; Steam Methane Reforming [SMR] hydrogen/ammonia feedstock $\text{CO}_2$ at Chemelot; and petcoke-quartz reaction $\text{SiO}_2 + 3\text{C} \to \text{SiC} + 2\text{CO}$ at ESD-SIC Delfzijl). Moreover, heavy industrial furnaces frequently burn refinery/cracker fuel gas ($EF \approx 60–65\text{ kg/GJ}$), foundry coke ($EF \approx 94–107\text{ kg/GJ}$ at Rockwool Roermond), or waste/biogenic fractions rather than pipeline natural gas ($EF_{\text{NG}} = 56.6\text{ kg/GJ}$).

   To prevent severe overestimation of thermal boiler loads, we deduct the facility's non-fuel process $\text{CO}_2$ fraction $\psi_{\text{proc}, k} \in [0, 1)$ (derived from PBL/TNO **MIDDEN** sector reports) and divide by the facility-specific fuel emission factor $EF_{\text{fuel}, k}$ ($\text{kg CO}_2/\text{GJ}$):

   $$E_{\text{fuel}, k}^{\text{th}} = \frac{\left(1 - \psi_{\text{proc}, k}\right) M_{\text{CO}_2, k}^{\text{total}}}{EF_{\text{fuel}, k}} \;\; [\text{GJ/yr}], \qquad P_{\text{th}, k}^{\text{est}} = \frac{\eta_{\text{th}, k} \, E_{\text{fuel}, k}^{\text{th}}}{3.6 \times H_{\text{op}, k}} \;\; [\text{MW}_{\text{th}}]$$

   Combining $P_{\text{th}, k}^{\text{est}}$ with the process-specific Coefficient of Performance ($\text{COP}_k$) from MIDDEN ($\text{COP}_k \approx 0.99$ for direct electric boilers / submerged-arc e-melters; $\text{COP}_k \approx 3.0–5.5$ for MVR and industrial heat pumps) and contracted SDE++ power-to-heat capacity yields the facility's incremental electrical peak demand addition $\Delta P_{\text{elec}, k}$:

   $$\Delta P_{\text{elec}, k} = \max\!\left(\frac{P_{\text{th}, k}^{\text{est}}}{\text{COP}_k}, \;\; P_{\text{SDE++}, k}^{\text{e-boiler}} + P_{\text{SDE++}, k}^{\text{heatpump}}\right) \;\; [\text{MW}_{\text{e}}]$$

   > [!IMPORTANT]
   > **Empirical Audit of the Process-$\text{CO}_2$ Correction ([`src/enexis_graph_topology_pipeline.py`](../src/enexis_graph_topology_pipeline.py)):** On a $220\text{ kt CO}_2/\text{yr}$ mineral wool / cupola furnace cluster ($\psi_{\text{proc}} = 0.26$ carbonate calcination fraction, $EF_{\text{fuel}} = 74.0\text{ kg/GJ}$ coke/gas blend, $\eta_{\text{th}} = 0.85$, $H_{\text{op}} = 8,000\text{ h/yr}$), a naive natural-gas inversion ($\psi_{\text{proc}} = 0, EF = 56.6$) falsely predicts **$114.7\text{ MW}_{\text{e}}$**, whereas the process-$\text{CO}_2$-corrected `v2.0` equation yields **`64.9 MW_e`**—eliminating **$-49.8\text{ MW}_{\text{e}}$** ($-43.4\%$) of upward estimation bias.


---

## 2.3 Regional Bottleneck & Industrial Cluster Matrix (Province-by-Province Deep Dive)

Across all five Enexis provinces, the interaction between HS/MS station bottlenecks (`Bijlage 10.2`, `10.3`, `10.4`, `10.6`, and `10.11` of *Investeringsplan 2026–2035*, transcribed verbatim in [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](../data/enexis_hs_ms_stations_ip2026_matrix.csv)) and large industrial load clusters (compiled in [`data/enexis_grootverbruikers_industrial_clusters.csv`](../data/enexis_grootverbruikers_industrial_clusters.csv)) exhibits sharp regional differentiation. Table 2.2 summarizes the exact Python-verified provincial sums across all 119 primary station records before examining each province in detail.

#### Table 2.2: Verbatim Provincial Summary of Enexis HS/MS Station Investments, Deficits (`Bijlage 10.2`), Flexibility Needs (`Bijlage 10.6`), and Industrial Electrification
*Sources: Enexis Definitief Investeringsplan 2026–2035 (Bijlage 10.2 pp. 85–110, Bijlage 10.6 pp. 134–140, Bijlage 10.11 pp. 151–156), Enexis Congestieonderzoeken Portal (Oct 2026), and CES 3.0 / MIDDEN Triangulation.*

| Province | Primary HS/MS Stations (`Bijlage 10.2`) | Existing Station Expansions (`Bijlage 10.11`) | New-Build HS/MS Stations (`Bijlage 10.11`) | Published *Congestieonderzoeken* (Oct 2026) | `Bijlage 10.2` 1st-Yr / 2035 *Afname* Deficit `KM` (MW) | `Bijlage 10.2` 1st-Yr / 2035 *Opwek* Deficit `KM` (MW) | `Bijlage 10.6` 2026 / 2030 / 2035 Flex Need (MWh/yr) | Industrial Clusters Existing / +2030–35 Add (MW) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Groningen** | **15** | **13** | **6** | **73** | **115.3** *(110.4 in '26)* $\rightarrow$ **202.4 MW** | **37.0** *(19.3 in '26)* $\rightarrow$ **118.8 MW** | **43,006** / **102,772** / **0 MWh** | 600 MW / **+4,650 MW** *(incl. Eemshaven H2)* |
| **Drenthe** | **12** | **10** | **8** | **57** | **53.7** *(52.1 in '26)* $\rightarrow$ **165.9 MW** | **62.6** *(25.9 in '26)* $\rightarrow$ **273.9 MW** | **11,921** / **11,071** / **95 MWh** | 160 MW / **+405 MW** |
| **Overijssel** | **31** | **31** | **7** | **147** | **155.5** *(142.4 in '26)* $\rightarrow$ **439.4 MW** | **35.2** *(24.3 in '26)* $\rightarrow$ **233.0 MW** | **47,593** / **24,425** / **1,594 MWh** | 313 MW / **+540 MW** |
| **Noord-Brabant** | **34** | **43** | **13** | **172** | **729.5** *(725.0 in '26)* $\rightarrow$ **1,578.1 MW** | **185.4** *(127.9 in '26)* $\rightarrow$ **1,130.5 MW** | **434,738** / **338,490** / **39,273 MWh** | 890 MW / **+2,450 MW** |
| **Limburg** | **27** | **33** | **8** | **100** | **241.5** *(222.7 in '26)* $\rightarrow$ **467.0 MW** | **77.9** *(51.3 in '26)* $\rightarrow$ **472.1 MW** | **59,127** / **29,062** / **49,230 MWh** | 445 MW / **+1,595 MW** |
| **Total Enexis** | **119 records** | **130 expansions** | **42 new stations** | **549 reports** | **1,295.5** *(1,252.6 in '26)* $\rightarrow$ **2,852.8 MW** | **398.1** *(248.7 in '26)* $\rightarrow$ **2,228.3 MW** | **596,385** / **505,820** / **90,192 MWh** | **2,408 MW / +9,640 MW** |

---

### 2.3.1 Province of Groningen (73 Congestion Investigations | 15 Stations in `Bijlage 10.2` | 13 Expansions + 6 New HS/MS Stations)

#### A. Structural Grid & TSO–DSO Profile
Groningen is characterized by a stark duality: massive multi-gigawatt renewable feed-in (offshore wind landing at **Eemshaven** plus vast ground-mounted solar parks in **Veenkoloniën / Oost-Groningen** around *Meeden*, *Stadskanaal*, *Veendam*, and *Weiwerd*) colliding with energy-intensive chemical, salt, data center, paper/board, and agro-industrial clusters (**Chemport Europe**). Uniquely within Enexis territory (`Bijlage 10.4`, p. 125), TenneT's $110/220/380\text{ kV}$ grid at `Eemshaven Oost`, `Meeden`, and `Weiwerd` remains in **Fase 0 for Demand (*Afname*)** (and `Eemshaven Midden` in TenneT `Fase 1`), meaning the **19.0 MW** 2026 demand deficit at `Weiwerd` (`WEW-a`) and the `Fase 1a` investigations at `Eemshaven Oost` and `Meeden` are purely governed by Enexis's own transformer and MS switchgear limits. Conversely, **Groningen City** (`Bloemsingel`, `Bornholmstraat`, `Heemskerkstraat`, `Hunze`), `Kropswolde`, and `Vierverlaten 10/20` are in Enexis `Fase 0/1` for *Afname* but blocked by **TenneT `Fase 2 met CM`**, while `Stadskanaal`, `Veendam`, and `Winsum-Ranum` face **double congestion** (`Fase 2 met CM` on both Enexis and TenneT for *Afname*).

#### B. Verbatim Station-by-Station Bottleneck & Investment Matrix (Groningen, $N = 15$)
*Sources: Enexis IP 2026–2035 Bijlage 10.2 (pp. 86–89), Bijlage 10.4 (p. 125), Bijlage 10.6 (p. 135), Bijlage 10.11 (p. 152), and Published Congestieonderzoeken.*

| Primary Station (`Voltage`) | Bottleneck IDs | 1st-Yr (`Yr`) $\rightarrow$ 2035 Deficit `KM` (*Afname* / *Opwek* MW) | Enexis Scarcity (`Bijlage 10.4`) | TenneT Scarcity (`Bijlage 10.4`) | `Bijlage 10.6` Flex Need 2026 / 2030 (MWh) & Planned Reinforcements (`ID`, Joint IBN) |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Eemshaven Midden** (`10 kV`) | `EHAVM-a/o` | 0.0 (A) / 0.0 (O) *(MS-velden tekort)* | Fase 0 (A) / **Fase 1a (O)** | Fase 1 (A) / **Fase 2 CM (O)** | Flex: 0 MWh. `NB-EHAV-i1` (Studie, **IBN 2034**): New station *Eemshaven Oostpolderweg*. |
| **Eemshaven Oost** (`20 kV`) | `EHAVO-a/o` | 0.0 (A)<br/>3.8 (`2035`) $\rightarrow$ 3.8 (O) | **Fase 1a (A & O)** | Fase 0 (A) / Fase 1 (O) | Flex: 0 MWh. `NB-EHAV-i1` (Studie, **IBN 2034**): New station *Eemshaven Oostpolderweg*. |
| **Groningen Bornholmstraat** (`10 kV`) | `GNBH-a/o` | 7.3 (`2026`) $\rightarrow$ 28.6 (A)<br/>5.8 (`2026`) $\rightarrow$ 60.6 (O) | Fase 1 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex 2026: **439 A + 172 O MWh**. `NB-MRS-i1` (Opdracht, **IBN 2028**): New station *Meerstad*. |
| **Groningen Bloemsingel** (`10 kV`) | `GNBS-a/o` | 1.7 (`2034`) $\rightarrow$ 3.7 (A)<br/>0.0 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | Flex: 0 MWh. `GNBS-i1` (Studie, **IBN 2031**): Trafo upgrade + MS-schakelinstallatie. |
| **Groningen Heemskerkstraat** (`10 kV`) | `GNHK-a/o` | 4.6 (`2026`) $\rightarrow$ 17.7 (A)<br/>0.0 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | Flex: **218 MWh** (2026) $\rightarrow$ **1,499 MWh** (2030). `VVL10-i1` (Opdracht, **IBN n.n.b.**): MS-net omzwaaien. |
| **Groningen Hunze** (`10 kV`) | `GNHU-a/o` | 1.1 (`2029`) $\rightarrow$ 17.0 (A)<br/>4.3 (`2036`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / Fase 1 (O) | **Fase 2 CM (A & O)** | Flex 2030: **17 A MWh**. `GNHU-i2` (Opdracht, **2026**) & `GNHU-i1` (Studie, **2030**). |
| **Kropswolde** (`10 kV`) | `KWD-a/o` | 4.2 (`2026`) $\rightarrow$ 0.0 (A)<br/>1.8 (`2032`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / Fase 1 (O) | **Fase 2 CM (A & O)** | **Blok MS10 & MS50 (`-ea`):** Available **82.0 MW** vs Requested **90.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/groningen/kropswolde-blok-ms10-en-ms50-ea)). Flex 2026: **206 A MWh**. `KWD-i1` (**2029**) & `NB-GRM1-i1*` (*Groningen Midden 1*, **2035**). |
| **Meeden** (`20 kV`) | `MEE-a/o` | 0.3 (`2026`) $\rightarrow$ 0.0 (A)<br/>2.1 (`2027`) $\rightarrow$ 0.0 (O) | **Fase 1a (A)** / **Fase 2 CM (O)** | Fase 0 (A) / Fase 1 (O) | **Blok MS40 (`-et`):** Available **86.0 MW** vs Requested **87.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/groningen/meeden-blok-ms40-et)). Flex 2030: **177 A + 416 O MWh**. `NB-GRM2-i1*` (*Groningen Midden 2*, **2035**). |
| **Stadskanaal** (`10 kV`) | `SKN-a/o` | **27.5 (`2026`) $\rightarrow$ 0.0 (A)**<br/>2.3 (`2026`) $\rightarrow$ 0.0 (O) | **Fase 2 CM (A & O)** | **Fase 2 CM (A)** / Fase 1 (O) | Flex 2026: **15,696 A + 20 O MWh**. `SKN-i1` (Opdracht, **IBN 2027**): Trafo upgrade + MS-inst. (i.c.m. `NB-MSK-i1`). |
| **Veendam** (`10 kV`) | `VDM-a/o` | 0.2 (`2026`) $\rightarrow$ 0.0 (A)<br/>5.8 (`2026`) $\rightarrow$ 0.0 (O) | **Fase 2 CM (A & O)** | **Fase 2 CM (A)** / Fase 1 (O) | Flex 2026: **157 O MWh**. `VDM-i1` (Studie, **IBN 2029**): HS bay + trafo + MS-inst. |
| **Vierverlaten 10** (`10/20 kV`) | `VVL10-a/o` | **33.0 (`2026`) $\rightarrow$ 82.5 (A)**<br/>2.9 (`2029`) $\rightarrow$ 25.1 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | **10kV Blok MS70 (`-ea`):** Available **86.0 MW** vs Requested **86.0 MW** (*100% allocated in signed offers; reinf. 2029*) ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/groningen/vierverlaten-10kv-blok-ms70-ea)). Flex: **22,257 A MWh** (2026) $\rightarrow$ **99,154 A + 25 O MWh** (2030). `VVL10-i1/i2` (**2032/2034**) & `NB-GRW1-i1*` (**>2035**). |
| **Vierverlaten 20** (`20 kV`) | `VVL20-a/o` | 0.0 (A) / 0.0 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | Flex: 0 MWh. `VVL20-i1` (Opdracht, **IBN 2029**): MS-schakelinstallatie bijplaatsen. |
| **Weiwerd** (`20 kV`) | `WEW-a/o` | **19.0 (`2026`) $\rightarrow$ 0.0 (A)**<br/>0.8 (`2028`) $\rightarrow$ 0.0 (O) | **Fase 2 CM (A)** / **Fase 1a (O)** | Fase 0 (A) / Fase 1 (O) | **Blok 40 (`-et`):** Available **~501.0 MW** vs Requested **617.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/groningen/weiwerd-blok-40-et)). Flex: **1,055 A MWh** (2026) $\rightarrow$ **1,055 A + 33 O MWh** (2030). `NB-FMO-i1` (Opdracht, **IBN 2032**): New station *Farmsum Oosterlaan*. |
| **Winschoten** (`10 kV`) | `WS-a/o` | 2.1 (`2028`) $\rightarrow$ 14.4 (A)<br/>2.0 (`2036`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A)** / Fase 1 (O) | Flex 2030: **396 A MWh**. `WS-i1` (Studie, **IBN 2030**): Trafo upgrade + MS-inst. |
| **Winsum-Ranum** (`10 kV`) | `WSMR-a/o` | 14.3 (`2026`) $\rightarrow$ 38.5 (A)<br/>5.4 (`2026`) $\rightarrow$ 29.3 (O) | **Fase 2 CM (A & O)** | **Fase 2 CM (A & O)** | Flex 2026: **2,739 A + 47 O MWh**. `WSMR-i1` (Opdracht, **2027**) & `WSMR-i2` (Opdracht, **2030**). |

#### C. Major Industrial Estates (*Bedrijventerreinen*) & *Grootverbruikers* in Groningen (Updated for 2024–2026 Status)
1. **Chemport Europe — Delfzijl / Oosterhorn (`Weiwerd`, `Farmsum Oosterlaan`, `Meeden`):**
   * **Nobian Delfzijl:** Operates vacuum salt evaporation (~2.8 Mt/yr) and membrane chlor-alkali electrolysis (~120–140 $\text{MW}_{\text{e}}$ existing baseload); transitioning steam evaporation to Mechanical Vapour Recompression (MVR) heat pumps and e-boilers.
   * **ESD-SIC (Oosterhorn):** Produces silicon carbide in cyclic batch Acheson electric resistance furnaces drawing **50–70 $\text{MW}_{\text{e}}$** peak power (with ~35% non-fuel petcoke-quartz reaction process $\text{CO}_2$, $\psi_{\text{proc}} \approx 0.35$).
   * **BioMCN / Methanex & DeltaNor (2021–2026 Restructuring):** BioMCN's biomethanol synthesis in Delfzijl has been **mothballed since July 2021** due to natural gas price spikes and was **sold by OCI Global to Methanex Corporation in 2025**. Active green e-methanol and hydrogen expansion in Oosterhorn is now spearheaded by **DeltaNor** (joint venture of **Lhyfe** and **Perpetual Next**) alongside **Djewels / HyCC** and **Teijin Aramid**.
2. **Eemshaven & Oostpolder Energy/Data Hub (`Eemshaven Midden`, `Eemshaven Oost`, `Eemshaven Oostpolderweg`, TenneT `Oudeschip 380 kV`):**
   * **Google Data Center Eemshaven:** Hyperscale computing campus with **150–250+ $\text{MW}_{\text{e}}$** continuous load.
   * **CES Noord-Nederland 3.0 Electrolyzer & Offshore Wind Hub:** Landing point for **4.7 GW to >5.7 GW** of North Sea offshore wind (*Doordewind* 2 GW, *Ten noorden van de Waddeneilanden* 0.7 GW), driving planned green hydrogen electrolyzers (RWE, Engie *HyNetherlands* 100 MW $\rightarrow$ 1.85 GW, Shell *NortH2*, VoltH2) totaling up to **3.5–5.6 GW** of projected 2030–2035 electrical demand (requiring the new TenneT 380 kV *Oostpolder* station and Enexis station *Eemshaven Oostpolderweg* `NB-EHAV-i1` in 2034).
3. **Groningen West & East Groningen Agro-Food and Board Mills (`Vierverlaten 10/20`, `Kropswolde`, `Veendam`, `Stadskanaal`, `Musselkanaal`):**
   * **Cosun Beet Company (Suiker Unie Vierverlaten):** Sugar beet refinery (~3.5 Mt/yr campaign, ~2.2 PJ/yr energy) directly adjacent to Station `Vierverlaten 10` (`VVL10-a`), where `Blok MS70` has **86.0 MW requested vs 86.0 MW available** (100% allocated in signed offers) and *Afname* flexibility needs surge from **22,257 MWh** (2026) to **99,154 MWh** (2030) before `VVL10-i1/i2` and `NB-GRW1-i1*` arrive.
   * **Royal Avebe (Ter Apelkanaal)** (potato starch & protein extraction, deploying 15–30 MW e-boilers and MVR heat pumps), **Eska (Hoogezand/Sappemeer)**, **Solidus Solutions (Oude Pekela & Bad Nieuweschans)**, and **Nedmag (Veendam)**.

---

### 2.3.2 Province of Drenthe (57 Congestion Investigations | 12 Stations in `Bijlage 10.2` | 10 Expansions + 8 New HS/MS Stations)

#### A. Structural Grid & TSO–DSO Profile
Drenthe operates predominantly on a **10 kV** MS distribution grid coupled to TenneT's **110 kV** ring, which is 100% locked in **Fase 2 met CM** for *Afname* (and in `Fase 2 met CM` at `Coevorden`, `Gasselte Kraanlanden`, and `Meppel` for *Opwek*, with the remaining 9 stations in TenneT `Fase 1` for *Opwek*). On the Enexis side, `Gasselte Kraanlanden`, `Hoogeveen`, and `Veenoord` are in **Enexis `Fase 2 met CM` for *Afname***, while **Zeyerveen (`ZYV-a`)** was in `Fase 2 zonder CM` until Enexis completed its MS switchgear upgrade `ZYV-i1` in **October 2026** (lifting local Enexis demand scarcity, though TenneT 110 kV remains in `Fase 2 met CM`).

#### B. Verbatim Station-by-Station Bottleneck & Investment Matrix (Drenthe, $N = 12$)
*Sources: Enexis IP 2026–2035 Bijlage 10.2 (pp. 90–92), Bijlage 10.4 (p. 126), Bijlage 10.6 (p. 136), Bijlage 10.11 (p. 153), and Published Congestieonderzoeken.*

| Primary Station (`Voltage`) | Bottleneck IDs | 1st-Yr (`Yr`) $\rightarrow$ 2035 Deficit `KM` (*Afname* / *Opwek* MW) | Enexis Scarcity (`Bijlage 10.4`) | TenneT Scarcity (`Bijlage 10.4`) | `Bijlage 10.6` Flex Need 2026 / 2030 / 2035 (MWh) & Planned Reinforcements (`ID`, Joint IBN) |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Bargermeer (Emmen)** (`10 kV`) | `BGMR-a/o` | 0.9 (`2027`) $\rightarrow$ 1.0 (A)<br/>5.4 (`2033`) $\rightarrow$ 21.3 (O) | **Fase 1a (A & O)** | **Fase 2 CM (A)** / Fase 1 (O) | Flex: 0 MWh. `BGMR-i1` (Studie, **2029**) & `NB-BGMR-i1*` (New station *Emmen Bargerweg*, **2031**). |
| **Beilen** (`10 kV`) | `BL-a/o` | 0.0 (A) / 0.0 (O) *(MS-net omzwaaien)* | Fase 0 (A) / **Fase 1a (O)** | **Fase 2 CM (A)** / Fase 1 (O) | Flex: 0 MWh. `BL-i1` (**2030**) & `BL-i2` (**n.n.b.**): MS-net omzwaaien. |
| **Coevorden** (`10 kV`) | `CVD-a/o` | 0.0 (A)<br/>6.7 (`2036`) $\rightarrow$ 0.0 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | Flex: 0 MWh. `NB-CVD-i1` (Studie, **>2035**): New station *Omgeving Coevorden*. |
| **Emmen Weerdinge** (`10 kV`) | `EMW-a/o` | 0.5 (`2030`) $\rightarrow$ 11.0 (A)<br/>7.7 (`2026`) $\rightarrow$ **65.3 (O)** | Fase 0 (A) / **Fase 1a (O)** | **Fase 2 CM (A)** / Fase 1 (O) | **Blok MS00 (`-ea`):** Available **44.0 MW** vs Requested **47.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/drenthe/emmen-weerdinge-blok-ms00-ea)). Flex: **227 A + 63 O MWh** (2026) $\rightarrow$ **228 A + 800 O MWh** (2030). `EMW-i1` (**2030**) & `NB-EMN-i1*` (**2031**). |
| **Gasselte Kraanlanden** (`10 kV`) | `GLTK-a/o` | 0.4 (`2026`) $\rightarrow$ 12.9 (A)<br/>8.2 (`2026`) $\rightarrow$ 0.0 (O) | **Fase 2 CM (A)** / Fase 0 (O) | **Fase 2 CM (A & O)** | Flex 2026: **40 A + 382 O MWh**. `GLTK-i1` (Opdracht, **IBN 2029**): HS bay + trafo + MS-inst. |
| **Hoogeveen** (`10 kV`) | `HGV-a/o` | 4.8 (`2026`) $\rightarrow$ 34.3 (A)<br/>0.9 (`2027`) $\rightarrow$ **71.1 (O)** | **Fase 2 CM (A)** / **Fase 1a (O)** | **Fase 2 CM (A)** / Fase 1 (O) | **Blok MS01 (`-ea`):** Available **62.0 MW** vs Requested **70.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/drenthe/hoogeveen-blok-ms01-ea)). Flex 2026: **145 A MWh**. `HGV-i1` (Opdracht, **2027**) & `NB-WT-i1` (New station *Wijster*, **2029**). |
| **Klazienaveen Zwet** (`10 kV`) | `KZVZ-a/o` | 0.0 (A)<br/>2.8 (`2026`) $\rightarrow$ 32.2 (O) | Fase 0 (A & O) | **Fase 2 CM (A)** / Fase 1 (O) | Flex: **58 O MWh** (2026) $\rightarrow$ **895 O MWh** (2030). `KZVZ-i1` & `NB-BGMR-i1*` (Studie, **2031**). |
| **Marsdijk (Assen)** (`10 kV`) | `MAK-a/o` | 4.9 (`2026`) $\rightarrow$ 30.8 (A)<br/>13.3 (`2029`) $\rightarrow$ 47.9 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A)** / Fase 1 (O) | **Rail 11-21-31 (`-ea`):** Available **56.0 MW** vs Requested **61.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/drenthe/marsdijk-blok-ms10-ms20-ms30-rail-11-21-en-31-ea)). Flex: **37 A MWh** ('26) $\rightarrow$ **1,692 A + 84 O MWh** ('30) $\rightarrow$ **1 A + 94 O MWh** ('35). `MAK-i1` (**2031**) & `NB-ASN-i1*` (**2035**). |
| **Meppel** (`10 kV`) | `MP-a/o` | **20.4 (`2026`) $\rightarrow$ 46.2 (A)**<br/>0.8 (`2030`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex 2026: **7,790 A MWh**. `MP-i1` (*Meppel Westerstouwe*, Opdracht **2027**) & `NB-MPN-i1` (New station *Meppel Noord*, Opdracht **2028**). |
| **Musselkanaal Zandberg** (`10 kV`) | `MSKZ-a/o` | 0.2 (`2033`) $\rightarrow$ 0.0 (A)<br/>7.9 (`2033`) $\rightarrow$ 24.8 (O) | Fase 0 (A & O) | **Fase 2 CM (A)** / Fase 1 (O) | Flex: 0 MWh. `NB-MSK-i1` (New station *Musselkanaal*, Opdracht **2026**) & `MSKZ-i1` (Studie, **2030**). |
| **Veenoord** (`10 kV`) | `VO-a/o` | **15.8 (`2026`) $\rightarrow$ 29.7 (A)**<br/>1.7 (`2031`) $\rightarrow$ 11.3 (O) | **Fase 2 CM (A)** / **Fase 1a (O)** | **Fase 2 CM (A)** / Fase 1 (O) | Flex: **2,593 A MWh** (2026) $\rightarrow$ **7,372 A MWh** (2030). `VO-i1` (Studie, **2031**) & `NB-VOB-i1` (New station *Veenoord Boerdijk*, Opdracht **2031**). |
| **Zeyerveen (Assen)** (`10 kV`) | `ZYV-a/o` | 5.8 (`2026`) $\rightarrow$ 0.0 (A)<br/>7.2 (`2026`) $\rightarrow$ 0.0 (O) | **Fase 2 no CM (A; solved Oct '26!)** / **Fase 2 CM (O)** | **Fase 2 CM (A)** / Fase 1 (O) | Flex 2026: **366 A + 220 O MWh**. `ZYV-i1` (Opdracht, **Completed Oct 2026**). |

#### C. Major Industrial Estates (*Bedrijventerreinen*) & *Grootverbruikers* in Drenthe
1. **EMMTEC Industry & Business Park / GETEC Park.Emmen (`Bargermeer`, `Emmen Weerdinge`, `Veenoord`, `Klazienaveen Zwet`):**
   * Houses **Envalior (formerly DSM Engineering Materials)**, **Teijin Aramid** (Twaron spinning/polymerization), and **Senbis Polymer Innovations**, supplied by **GETEC Park.Emmen** utilities. Under CES Noord-Nederland 3.0 and pMIEK Drenthe, replacing gas-fired CHP steam boilers with electric boilers, heat pumps, and the **GZI Next** hydrogen hub requires **+100 MW to +250 MW** of additional grid import capacity (`NB-BGMR-i1*`, `NB-EMN-i1*`, `NB-VOB-i1`).
2. **Central Drenthe Agro-Dairy & Circular Hub (`Beilen`, `Gasselte Kraanlanden`, New Station `Wijster` `NB-WT-i1`):**
   * **FrieslandCampina Beilen** (~1.8 PJ/yr thermal/electrical demand for infant nutrition spray-drying towers; installing SDE++ e-boilers and MVR heat pumps on `Beilen`), **Royal Avebe Gasselternijveen** (potato starch electrification on `Gasselte Kraanlanden`), and **Attero Wijster** (MSW waste-to-energy, green gas, and hydrogen hub prompting the new `NB-WT-i1` station in 2029; note $\psi_{\text{proc}} = 0.35$ for non-natural-gas MSW/biogenic fractions).
3. **Hoogeveen, Coevorden & Meppel Manufacturing Parks (`Hoogeveen`, `Coevorden`, `Meppel`):**
   * **Solidus Solutions Coevorden** (recycled solid board mill on Enexis MS), **Trivium Packaging & GKN Fokker Aerospace (Hoogeveen — Buitenvaart / De Wieken)** — which connect inside **enclave DSO `N.V. RENDO`'s** `10 kV` network (`OS Riegmeer` *net-op-net* behind Enexis/TenneT `Hoogeveen` `HGV`), and **Scania Production Meppel** (automated electric paint shop for truck cabins on Enexis MS). Separating `N.V. RENDO`'s Hoogeveen enclave reconciles the five `Enexis_MS_Primary` cluster rows (`+880.0 MW` total = `+785.0 MW` pure Enexis MS + `+95.0 MW` Enexis/`RENDO` corridor).

---

### 2.3.3 Province of Overijssel (147 Congestion Investigations | 31 Stations in `Bijlage 10.2` | 31 Expansions + 7 New HS/MS Stations)

#### A. Structural Grid & TSO–DSO Profile
Overijssel operates **31 primary HS/MS substations** on **10 kV** (fed by TenneT's **110 kV** and **380 kV** *Zwolle Hessenweg – Hengelo Oele* backbone). Every single TenneT 110 kV pocket in Overijssel (`Bijlage 10.4`, pp. 126–127) is locked in **Fase 2 met CM** for both *Afname* and *Opwek*. On the Enexis side, **Almelo Urenco (`AMLU-a`: 38.6 MW 1st-year deficit, 29,627 MWh flex need in 2026)**, **Ommen Dante (`OMD-a`: 20.8 MW deficit, 8,958 MWh flex need)**, **Zwolle Hessenweg (`ZLH-a`: 17.5 MW 1st-year MS deficit, 13,274 MWh flex need in 2030, and 134.0 MW requested vs 91.4 MW available in its published *congestieonderzoek*)**, and **Zwolle Weteringkade (`ZLW-a`: 11.5 MW deficit)** represent the sharpest urban/industrial bottlenecks.

#### B. Verbatim Station-by-Station Bottleneck & Investment Matrix (Overijssel, $N = 31$)
*Sources: Enexis IP 2026–2035 Bijlage 10.2 (pp. 93–98), Bijlage 10.4 (pp. 126–127), Bijlage 10.6 (p. 137), Bijlage 10.11 (p. 154), and Published Congestieonderzoeken.*

| Primary Station (`Voltage`) | Bottleneck IDs | 1st-Yr (`Yr`) $\rightarrow$ 2035 Deficit `KM` (*Afname* / *Opwek* MW) | Enexis Scarcity (`Bijlage 10.4`) | TenneT Scarcity (`Bijlage 10.4`) | `Bijlage 10.6` Flex Need 2026 / 2030 / 2035 (MWh) & Planned Reinforcements (`ID`, Joint IBN) |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Almelo Mosterdpot** (`10 kV`) | `AMLM-a/o` | 1.9 (`2026`) $\rightarrow$ 15.5 (A)<br/>0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | **Blok MS00–MS40 (`-ea`) WITHDRAWN (`Ingetrokken 16-05-2024` — bottleneck sat in TenneT HS grid & taken over by TenneT)**, alongside local **Blok MS01** (`Afgerond`) and **MST Netdeel 1, 2, en 3** (`Loopt`, [URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/overijssel/almelo-mosterdpot-mst-netdeel-1-ea)). Flex: **415 A MWh** ('26) $\rightarrow$ **1,115 A MWh** ('30). `AMLM-i1` (**2027 Enexis / 2030 Joint TenneT IBN**). |
| **Almelo Urenco** (`10 kV`) | `AMLU-a/o` | **38.6 (`2026`) $\rightarrow$ 40.8 (A)**<br/>0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | **Blok MS00 (`-ea`):** Available **54.0 MW** vs Requested **56.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/overijssel/almelo-urenco-blok-ms00-ea)). #1 Flex need in Overijssel: **29,627 A MWh** (2026). `AMLU-i1` (**2028**) & `NB-AML-i1*` (**2034**). |
| **Dedemsvaart** (`10 kV`) | `DDV-a/o` | 1.5 (`2039`) $\rightarrow$ 0.0 (A) / 0.0 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | Flex: 0 MWh. `DDV-i1` (Studie, **IBN 2029**): HS bay + trafo + MS-inst. |
| **Deventer Bergweide** (`10 kV`) | `DVTB-a/o` | 0.7 (`2028`) $\rightarrow$ 20.5 (A)<br/>4.8 (`2026`) $\rightarrow$ **52.3 (O)** | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | **Blok MS00-01-10 (`-ea`):** Available **70.0 MW** vs Requested **74.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/overijssel/deventer-bergweide-blok-ms00-ms01-ms10-ea)). Flex: **105 O MWh** ('26) $\rightarrow$ **32 A + 1,562 O MWh** ('35). `DVTB-i1` (**2029**) & `NB-DVT-i1*` (**>2035**). |
| **Deventer Platvoet** (`10 kV`) | `DVTP-a/o` | 2.3 (`2032`) $\rightarrow$ 7.7 (A)<br/>1.2 (`2034`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / Fase 1 (O) | **Fase 2 CM (A & O)** | Flex: 0 MWh. `DVTP-i1` (Opdracht, **IBN 2028**): HS bay + trafo + MS-inst. |
| **Enschede Heekstraat** (`10 kV`) | `ESDH-a/o` | 5.1 (`2026`) $\rightarrow$ 0.3 (A) / 0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex: **406 A MWh** ('26) $\rightarrow$ **1,267 A MWh** ('30). `ESDH-i1` (Studie, **IBN 2030**). |
| **Enschede Marssteden** (`10 kV`) | `ESDM-a/o` | 2.9 (`2026`) $\rightarrow$ 18.0 (A) / 0.0 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | Flex: **118 A MWh** ('26) $\rightarrow$ **3,746 A MWh** ('30). `ESDM-i1` (**2031**) & `NB-ESD-i2*` (**2034**). |
| **Enschede Vechtstraat** (`10 kV`) | `ESDV-a/o` | 0.9 (`2031`) $\rightarrow$ 4.6 (A) / 0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex: 0 MWh. `ESDV-i1` (**2027**) & `NB-ESD-i1*` (*Enschede 1*, **2034**). |
| **Enschede Wesselerbrink** (`10 kV`) | `ESDW-a/o` | 0.3 (`2029`) $\rightarrow$ 9.0 (A)<br/>2.0 (`2034`) $\rightarrow$ 6.3 (O) | **Fase 2 CM (A)** / **Fase 2 no CM (O)** | **Fase 2 CM (A & O)** | **Blok MS00 & MS10 (`-ea`):** Available **42.0 MW** vs Requested **42.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/overijssel/enschede-wesselerbrink-blok-ms00-en-ms10-ea)). `ESDW-i1/i2` (**2029/2032**) & `NB-ESD-i1*` (**2034**). |
| **Goor & Haaksbergen** (`10 kV`) | `GO` / `HBG` | 0.6 (`2037`) / 0.8 (`2028`) $\rightarrow$ 6.7 (`HBG`) | Fase 0 (A) / Fase 1 (O) | **Fase 2 CM (A & O)** | `HBG` Flex 2030: **23 A MWh**. `GO-i2` (Studie, **2030**) & `HBG-i1` (Studie, **2030**). |
| **Hardenberg** (`10 kV`) | `HDB-a/o` | 9.1 (`2026`) $\rightarrow$ 11.5 (A)<br/>0.6 (`2027`) $\rightarrow$ **55.2 (O)** | **Fase 1a (A)** / Fase 1 (O) | **Fase 2 CM (A & O)** | Flex 2026: **2,361 A MWh**. `HDB-i1` (Opdracht, **2027**) & `NB-HDB-i1` (Studie, **>2035**). |
| **Hengelo Bolderhoek** (`10 kV`) | `HGLB-a/o` | 7.6 (`2026`) $\rightarrow$ 16.3 (A)<br/>0.8 (`2034`) $\rightarrow$ 2.2 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex 2026: **798 A MWh**. `HGLB-i1` (Opdracht, **2028**) & `NB-ESD-i2*` (Studie, **2034**). |
| **Hengelo Weideweg** (`10 kV`) | `HGLW-a/o` | 6.3 (`2026`) $\rightarrow$ **35.5 (A)**<br/>0.1 (`2039`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex 2026: **86 A MWh**. `HGLW-i1` (Opdracht, **IBN 2028**): Trafo upgrade + MS-inst. |
| **IJsselmuiden & Kampen** (`10 kV`) | `ISM` / `KP` | 5.0 $\rightarrow$ 5.7 (`ISM`)<br/>2.9 $\rightarrow$ 4.8 (`KP`) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | `ISM` Flex: **63** ('26) $\rightarrow$ **112 MWh** ('30); `KP` Flex: **44** ('26) $\rightarrow$ **669 MWh** ('30). `ISM-i1` (**2031**), `KP-i2` (**2032**). |
| **Losser, Olst, Steenwijk, Tubbergen, Vollenhove** | `LS`/`OL`/`SW`/`TBG`/`VLH` | 0.0 (A) / 0.2 (`SW-o` `2026`) | Fase 0–1 (A & O) | **Fase 2 CM (A & O)** | Flex: 0 MWh. `LS-i1` (**2030**), `SW-i1` (**2031**), `VLH-i1` (**2032**), `OL-i2` (**2034**), `NB-KLH-i1*` (*Overijssel NO*, **2034**). |
| **Nijverdal & Oldenzaal** (`10 kV`) | `NVD` / `ODZ` | 0.7 (`2026`) $\rightarrow$ 14.7 (`NVD-a`)<br/>5.0 (`2026`) $\rightarrow$ 43.9 (`ODZ-o`) | Fase 0 (A) / **Fase 1–2 CM (O)** | **Fase 2 CM (A & O)** | `NVD` Flex '26: **2 A MWh**; `ODZ` Flex '26: **16 O MWh**. `NVD-i1/i2` (**2026/2030**), `ODZ-i1/i2` (**2026/2029**). |
| **Ommen Dante** (`10 kV`) | `OMD-a/o` | **20.8 (`2026`) $\rightarrow$ 41.7 (A)**<br/>2.4 (`2026`) $\rightarrow$ 29.1 (O) | **Fase 2 CM (A & O)** | **Fase 2 CM (A & O)** | Flex 2026: **8,958 A + 23 O MWh**. `OMD-i1` (Studie, **IBN 2028**): Trafo upgrade + MS-inst. + omzwaaien. |
| **Rijssen & Raalte** (`10 kV`) | `RS` / `RT` | 7.8 $\rightarrow$ 41.3 (`RS-a`)<br/>4.4 $\rightarrow$ 35.9 (`RT-a`); 11.9 (`RT-o`) | **Fase 2 CM (A & `RS-o`)** / **Fase 2 no CM (`RT-o`)** | **Fase 2 CM (A & O)** | `RT` Flex 2026: **378 A + 367 O MWh**. `RT-i1` (**2027**), `RS-i1/i2` (**2028/2034**), `NB-DVT-i1*` (**>2035**). |
| **Vroomshoop & Zwartsluis** (`10 kV`) | `VH` / `ZS` | 0.3 $\rightarrow$ 18.3 (`VH-a`); 4.2 $\rightarrow$ 30.5 (`VH-o`)<br/>0.0 $\rightarrow$ 9.8 (`ZS-a`) | **Fase 1a (`VH-a`)** / Fase 0 (`ZS-a`) | **Fase 2 CM (A & O)** | `VH` Flex '26: **1 A MWh**; `ZS` Flex '30: **58 A MWh**. `VH-i1` (**2028**), `ZS-i1` (**2029**), `NB-KLH-i1*` (**2034**). |
| **Zwolle Frankhuis** (`10 kV`) | `ZLF-a/o` | 5.3 (`2030`) $\rightarrow$ 14.4 (A) / 0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex: 0 MWh. `ZLF-i2` (Studie, **IBN 2029**): HS bay + trafo + MS-inst. |
| **Zwolle Hessenweg** (`10 kV`) | `ZLH-a/o` | **17.5 (`2026`) $\rightarrow$ 31.3 (A)**<br/>0.0 (O) | Fase 0 (A) / Fase 1 (O) | **Fase 2 CM (A & O)** | **Blok MS00 & MS01 (`-ea`):** Available **91.4 MW** vs Requested **134.0 MW** (*42.6 MW queue deficit; reinf. 2035*) ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/overijssel/zwolle-hessenweg-blok-ms00-en-ms01-ea)). Flex: **2,099 A MWh** ('26) $\rightarrow$ **13,274 A MWh** ('30). `ZLH-i1` (**2030**) & `NB-ZLB-i1` (*Zwolle Berkummerbroekweg*, **2032**). |
| **Zwolle Weteringkade** (`10 kV`) | `ZLW-a/o` | **11.5 (`2026`) $\rightarrow$ 33.2 (A)**<br/>0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex: **1,726 A MWh** ('26) $\rightarrow$ **4,161 A MWh** ('30). `ZLW-i1` (Studie, **IBN 2031**): Trafo upgrade + MS-inst. |

#### C. Major Industrial Estates (*Bedrijventerreinen*) & *Grootverbruikers* in Overijssel (Updated for 2024–2026 Status)
1. **Regio Zwolle — Hessenpoort, Voorst & Hardenberg (`Zwolle Hessenweg`, `Zwolle Frankhuis`, `Zwolle Weteringkade`, `Hardenberg`):**
   * **Bedrijventerrein Hessenpoort (Zwolle):** Flagship logistics and e-commerce corridor along the A28 (**IKEA, Wehkamp, Cotap, DHS, DHL, WDODelta**), fed by `Zwolle Hessenweg` (`ZLH-a`), where **134.0 MW** is requested against **91.4 MW** available capacity, motivating the **Smart Energy Hub Hessenpoort (CEURZ)** (operating under a **14.7 MW** aggregate feeder cap with a 20 MW BESS and the H2-GO electrolyzer) and the new station *Zwolle Berkummerbroekweg* (`NB-ZLB-i1`, 2032).
   * **Voorst (Zwolle) & Hardenberg:** **Scania Production Zwolle** (largest Scania truck assembly plant in Europe, deploying megawatt battery-electric truck charging and electrified logistics on `Zwolle Frankhuis`/`Weteringkade`) and **Wavin Hardenberg** (polymer pipe extrusion on `Hardenberg`).
2. **Twente Cluster 6 — Almelo, Hengelo & Enschede (`Almelo Urenco`, `Almelo Mosterdpot`, `Hengelo Bolderhoek/Weideweg`, `Enschede` stations):**
   * **Almelo (`Almelo Urenco` & `Almelo Mosterdpot`):** **Urenco Nederland** operates gas-centrifuge uranium enrichment cascades requiring ultra-reliable continuous baseload power on `Almelo Urenco` (`AMLU-a`: **38.6 MW** 1st-year deficit, **56.0 MW** requested vs **54.0 MW** available, and **29,627 MWh/yr** flex need in 2026), while **XL Businesspark Twente** (7-firm GTO hub: **Bolk Transport, Eurol, Elektramat, Bleckmann, ITG, E. van Wijk, Huus**) sits under `Almelo Mosterdpot` (where `blok MS00-MS40` was withdrawn on `16-05-2024` because the bottleneck sat in TenneT's HS grid, while local `blok MS01` and `MST Netdeel 1, 2, en 3` address MS constraints).
   * **Hengelo (`Hengelo Bolderhoek`, `Hengelo Weideweg`, TenneT `Hengelo Oele`):** **Nobian Hengelo** (vacuum salt evaporation ~2.2 Mt/yr + chlor-alkali membrane electrolysis drawing **70–90 $\text{MW}_{\text{e}}$** existing baseload and requiring **+40–80 $\text{MW}_{\text{e}}$** for MVR electrification), **Twence** (waste-to-energy, biomass, CCU $\text{CO}_2$ capture, and hydrogen; $\psi_{\text{proc}} = 0.28$), and **Thales / Eaton** (defense radar & switchgear manufacturing at High Tech Systems Park).
   * **Enschede (`Marssteden`, `Vechtstraat`, `Heekstraat`, `Wesselerbrink`) — Summer 2026 Apollo Vredestein Closure:** On 25 April 2025, **Apollo Vredestein** announced the closure of its Enschede tyre manufacturing factory, and **production permanently ceased in Summer 2026** (~500 jobs lost; only R&D and administrative offices remain, and the Municipality of Enschede placed a statutory pre-emption right [*voorkeursrecht*] on the brownfield industrial parcel). Consequently, Enschede's active industrial electrification demand is now anchored by **Royal Grolsch** (brewery heat-pump and e-boiler electrification), **Kennispark Twente**, and brownfield redevelopment across **Marssteden & Haven** (`ESDM-a` flex need grows from **118 MWh** in 2026 to **3,746 MWh** in 2030 prior to new stations `NB-ESD-i1*` and `NB-ESD-i2*` in 2034).

---

### 2.3.4 Province of Noord-Brabant (172 Congestion Investigations | 34 Stations in `Bijlage 10.2` | 43 Expansions + 13 New HS/MS Stations)

#### A. Structural Grid & TSO–DSO Profile
Noord-Brabant is the single largest congestion hotspot in Enexis's entire service territory, accounting for **172 published congestion investigations**, **43 existing HS/MS station expansions**, **13 new-build HS/MS stations**, **729.5 MW of 1st-year `KM` *Afname* deficit** (of which **725.0 MW** occurs in 2026 = **57.9% of Enexis's total**, growing to **1,578.1 MW** in 2035), and **434,738 MWh/yr of 2026 theoretical flexibility need** (**72.9% of Enexis's total**, led by *Moerdijk* at `124,516 MWh`, *Geertruidenberg* at `66,976 MWh` [`80,695 MWh` in 2030], *Roosendaal* at `61,687 MWh`, *Oosteind* at `61,478 MWh` [`79,257 MWh` in 2030], *Maarheeze* at `23,111 MWh`, *Eindhoven Noord* at `19,481 MWh`, *Bergen op Zoom* at `16,519 MWh` [`40,527 MWh` in 2030], and *Breda* at `10,566 MWh`). By 2035, **Hapert (`HPT-o`: 279.6 MW opwek deficit, `39,273 MWh` flex need)** is the largest remaining renewable curtailment bottleneck in Noord-Brabant.

#### B. Verbatim Station-by-Station Bottleneck & Investment Matrix (Noord-Brabant, $N = 34$)
*Sources: Enexis IP 2026–2035 Bijlage 10.2 (pp. 99–105), Bijlage 10.4 (pp. 128–130), Bijlage 10.6 (pp. 138–139), Bijlage 10.11 (p. 155), and Published Congestieonderzoeken.*

| Primary Station (`Voltage`) | Bottleneck IDs | 1st-Yr (`Yr`) $\rightarrow$ 2035 Deficit `KM` (*Afname* / *Opwek* MW) | Enexis Scarcity (`Bijlage 10.4`) | TenneT Scarcity (`Bijlage 10.4`) | `Bijlage 10.6` Flex Need 2026 / 2030 / 2035 (MWh) & Planned Reinforcements (`ID`, Joint IBN) |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Aarle Rixtel** (`10 kV`) | `ARI-a/o` | 7.3 (`2026`) $\rightarrow$ 10.5 (A)<br/>19.6 (`2026`) $\rightarrow$ 72.5 (O) | **Fase 2 CM (A)** / Fase 0 (O) | **Fase 2 CM (A & O)** | Flex: **176 A + 1,013 O MWh** ('26) $\rightarrow$ **7,303 A + 7,024 O MWh** ('30). `ARI-i1` (**2030**) & `NB-MEI-i1` (*Meierijstad*, **>2035**). |
| **Biesbosch, Cuijk, Dinteloord, Woensdrecht** | `BBS`/`CU`/`DTO`/`WDT` | 3.6 (`BBS`), 0.1 (`CU`), 0.0 (`DTO`), 2.0 (`WDT`) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | Flex: 0 MWh. `WDT-i1` (**2027**), `DTO-i1` (**2028**), `BBS-i1` (**2030**), `CU-i1` (**2033**), `WDT-i2` (**2034**). |
| **Breda\*** (`10 kV`) | `BD-a/o` | **29.5 (`2026`) $\rightarrow$ 65.2 (A)**<br/>3.2 (`2035`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | **Blok B (`-ea`):** Available **69.0 MW** vs Requested **96.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/breda-blok-b-ea)). Flex 2026: **10,566 A MWh**. `BD-i1*` (Studie, **IBN 2028**). |
| **Bergen op Zoom** (`10 kV`) | `BOZ-a/o` | **35.0 (`2026`) $\rightarrow$ 3.2 (A)**<br/>0.5 (`2034`) $\rightarrow$ 0.0 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | Flex: **16,519 A MWh** ('26) $\rightarrow$ **40,527 A MWh** ('30). `NB-HALS-i1*` (Studie, **IBN 2030**): New station *Halsteren*. |
| **Best\* & Boxtel** (`10 kV`) | `BT` / `BXT` | 10.7 $\rightarrow$ 69.1 (`BT-a`); 9.4 $\rightarrow$ 57.0 (`BT-o`)<br/>14.0 $\rightarrow$ 28.7 (`BXT-a`) | Fase 0 (A) / **Fase 2 CM (`BT-o`)** | **Fase 2 CM (A & O)** | `BT` Flex '26: **650 A MWh**; `BXT` Flex: **2,284** ('26) $\rightarrow$ **4,953 A + 84 O MWh** ('30). `BT-i1*` (**2028**), `BXT-i1` (**2030**), `NB-OIR-i1*` (*Oirschot*, **2032**). |
| **Eindhoven Noord** (`10 kV`) | `EHVN-a/o` | **38.4 (`2026`) $\rightarrow$ 81.8 (A)**<br/>0.0 (O) | Fase 0 (A) / **Fase 1a (O)** | **Fase 2 CM (A & O)** | **Blok A (`-ea`):** Available **57.0 MW** vs Requested **58.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/eindhoven-noord-blok-a-ea)). Flex 2026: **19,481 A MWh**. `EHVN-i1` (**2027**) & `NB-EHV-i1` (**2033**). |
| **Eindhoven Oost** (`10 kV`) | `EHVO-a/o` | 10.9 (`2026`) $\rightarrow$ 59.1 (A)<br/>1.0 (`2035`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / **Fase 1a (O)** | **Fase 2 CM (A & O)** | **Blok C (`-ea`):** Available **69.0 MW** vs Requested **86.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/eindhoven-oost-blok-c-ea)). Flex: **956 A MWh** ('26) $\rightarrow$ **8,830 A MWh** ('30). `EHVO-i1` (**2030**). |
| **Eindhoven West\*** (`10 kV`) | `EHVW-a/o` | **46.9 (`2026`) $\rightarrow$ 101.5 (A)**<br/>6.0 (`2032`) $\rightarrow$ 27.7 (O) | **Fase 1a (A)** / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | **Blok A & B (`-ea`):** Available **~73.0 MW** vs Requested **90.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/eindhoven-west-blok-a-en-b-ea)). Flex: **6,434 A MWh** ('26) $\rightarrow$ **17,234 A MWh** ('30). `EHVW-i3*` (**2027**), `EHVW-i1*` (**2030**), `NB-EHV-i1` (**2033**). |
| **Eindhoven Zuid\*** (`10 kV`) | `EHVZ-a/o` | 0.2 (`2031`) $\rightarrow$ 0.0 (A)<br/>1.6 (`2034`) $\rightarrow$ 0.0 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | **Blok C (`-ea`):** Available **69.0 MW** vs Requested **80.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/eindhoven-zuid-blok-c-ea)). `EHVZ-i1*` (Opdracht, **IBN 2030**). |
| **Eerde** (`10 kV`) | `ERD-a/o` | 17.6 (`2026`) $\rightarrow$ 65.8 (A)<br/>5.5 (`2029`) $\rightarrow$ 71.3 (O) | **Fase 2 CM (A & O)** | **Fase 2 CM (A & O)** | Flex 2026: **4,252 A MWh**. `ERD-i1` (Opdracht, **2028**) & `NB-MEI-i1` (Studie, **>2035**). |
| **Etten (Etten-Leur)** (`10 kV`) | `ETN-a/o` | 18.0 (`2026`) $\rightarrow$ 20.1 (A)<br/>12.0 (`2026`) $\rightarrow$ 0.3 (O) | **Fase 2 CM (A & O)** | **Fase 2 CM (A & O)** | Flex 2026: **2,781 A + 105 O MWh**. `ETN-i1` (Opdracht, **2028**) & `NB-ETN/PCH-i1` (Studie, **>2035**). |
| **Geertruidenberg** (`10 kV`) | `GT-a/o` | **68.3 (`2026`) $\rightarrow$ 66.9 (A)**<br/>0.4 (`2033`) $\rightarrow$ 0.0 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | #2 Flex need in Enexis: **66,976 A MWh** ('26) $\rightarrow$ **80,695 A MWh** ('30). `GT-i2` (Studie, **IBN 2030**). |
| **Helmond Oost & Zuid\*** (`10/20 kV`) | `HMO` / `HMZ` | 1.4 $\rightarrow$ 0.0 (`HMO-a`)<br/>**32.1 $\rightarrow$ 94.7 (`HMZ-a`)**; 15.7 $\rightarrow$ 70.5 (`HMZ-o`) | Fase 0 (`HMO`) / **Fase 2 CM (`HMZ` A & O)** | **Fase 2 CM (A & O)** | `HMZ` Flex 2026: **7,974 A + 317 O MWh**. `HMZ-i1*` (**2029**), `HMO-i1` (**2032**), `HLVN-i1` (*Helenaveen*, **>2035**). |
| **Haps** (`10 kV`) | `HPS-a/o` | 10.8 (`2026`) $\rightarrow$ 42.8 (A)<br/>8.0 (`2026`) $\rightarrow$ **96.9 (O)** | **Fase 2 CM (A)** / Fase 0 (O) | **Fase 2 CM (A & O)** | **Blok A (`-et`):** Available **~84.0 MW** vs Requested **380.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/haps-blok-a-et)). Flex 2026: **1,180 A + 98 O MWh**. `HPS-i1` (**2028**), `NB-BOXM-i1` (*Boxmeer*, **2030**), `HPS-i2` (**2034**). |
| **Hapert\*** (`10/20 kV`) | `HPT-a/o` | **34.7 (`2026`) $\rightarrow$ 65.7 (A)**<br/>**49.2 (`2026`) $\rightarrow$ 279.6 (O)** | **Fase 2 CM (A solved Oct '26!)** / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | **Blok A & B (`-ea`):** 93 MW req vs ~75 MW avail — **officially WITHDRAWN (`Ingetrokken`) on 19 Oct 2026** after Enexis completed `HPT-i1*` (10kV **2026**); customers remain queued by TenneT 150kV ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/hapert-blok-a-b-ea)). Flex: **437 A + 2,502 O MWh** ('26) $\rightarrow$ **5,353 O MWh** ('30) $\rightarrow$ **39,273 O MWh** ('35). `HPT-i3*` (20kV **2031**), `NB-KEMP-i1` (**2035**). |
| **'s-Hertogenbosch Noord & West** (`10 kV`) | `HTN` / `HTW` | 19.2 $\rightarrow$ **107.6 (`HTN-a`)**<br/>9.3 $\rightarrow$ 28.9 (`HTW-a`) | Fase 0 (A) / **Fase 2 CM (`HTN-o`)** | **Fase 2 CM (A & O)** | **Noord Blok A (`-ea`):** Available **~69.0 MW** vs Requested **100.0 MW**; 1 of 22 critical winter stations & 1 of 4 mandatory CM stations (`Zienswijze #152`, p. 234; [URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/s-hertogenbosch-noord-blok-a-ea)). `HTN` Flex '26: **2,765 A MWh**. `HTN-i1` (**2028**), `HTW-i1` (**2032**), `NB-HTB-i1` (**2033**). |
| **Moerdijk** (`10/30 kV`) | `MDK-a/o` | **66.1 (`2026`) $\rightarrow$ 38.0 (A)**<br/>0.4 (`2027`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / **Fase 2 no CM (O)** | **Fase 2 CM (A & O)** | **Blok A (`-ea`):** Available **43.0 MW** vs Requested **51.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/moerdijk-blok-a-ea)). **#1 Flex need in Enexis: 124,516 A MWh (2026)**. `MDK-i1` (**2027**), `MDK-i2` (**2032**), `NB-MDK-i1` (**2033**; 20kV station added per `Zienswijze #80`, p. 199). |
| **Maarheeze** (`10 kV`) | `MZ-a/o` | **39.6 (`2026`) $\rightarrow$ 38.5 (A)**<br/>2.0 (`2028`) $\rightarrow$ 23.3 (O) | **Fase 2 CM (A)** / Fase 1 (O) | **Fase 2 CM (A & O)** | Flex 2026: **23,111 A MWh**. `MZ-i1` (Opdracht, **IBN 2028**): HS bay + trafo + MS-inst. |
| **Oss** (`10 kV`) | `OS-a/o` | 15.4 (`2026`) $\rightarrow$ 67.8 (A)<br/>0.3 (`2027`) $\rightarrow$ 88.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex: **3,164 A MWh** ('26) $\rightarrow$ **16,922 A + 895 O MWh** ('30). `OS-i2` (**2028**), `OS-i1` (**2030**), `NB-MAAS-i1` (*Het Maasland*, **>2035**). |
| **Oosteind & Princenhage\*** (`10 kV`) | `OTD` / `PCH` | **54.0 $\rightarrow$ 102.4 (`OTD-a`)**<br/>16.8 $\rightarrow$ 34.8 (`PCH-a`) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | `OTD` Flex: **61,478 A MWh** ('26) $\rightarrow$ **79,257 A MWh** ('30); `PCH` Flex: **445** ('26) $\rightarrow$ **3,624 A MWh** ('30). `OTD-i1` (**2031**), `PCH-i1*` (**2031**), `NB-ETN/PCH-i1` (**>2035**). |
| **Roosendaal** (`10 kV`) | `RSD-a/o` | **50.0 (`2026`) $\rightarrow$ 52.4 (A)**<br/>0.9 (`2027`) $\rightarrow$ 0.0 (O) | **Fase 2 CM (A)** / **Fase 1a (O)** | **Fase 2 CM (A & O)** | #3 Flex need in Enexis: **61,687 A MWh** (2026). `RSD-i1` (Studie, **2029**) & `NB-RSZW-i1` (*Roosendaal ZW*, **>2035**). |
| **Tilburg Centrum, Noord\*, West\* & Zuid\*** (`10/20 kV`) | `TBC`/`TBN`/`TBW`/`TBZ` | 20.2 $\rightarrow$ 80.3 (`TBN-a`)<br/>12.6 (`TBW-a`); 10.8 $\rightarrow$ 76.6 (`TBZ-a`) | **Fase 2 CM (`TBN`, `TBZ` A)** / Fase 0 (`TBC`, `TBW` A) | **Fase 2 CM (A & O)** | **Tilburg Noord Blok A (`-ea`):** Available **~69.0 MW** vs Requested **103.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant/tilburg-noord-blok-a-ea)). `TBW` Flex '30: **7,438 A MWh**. `TBZ-i1*` (**2027**), `TBN-i1*` (**2029**), `TBW-i2*` (**2030**), `TBN-i2*` (**2031**), `NB-OIR-i1*` (**2032**). |
| **Uden & Waalwijk** (`10 kV`) | `UD` / `WW` | 20.1 $\rightarrow$ 75.6 (`UD-a`); 17.5 $\rightarrow$ **146.4 (`UD-o`)**<br/>11.7 $\rightarrow$ 75.5 (`WW-a`) | **Fase 2 CM (A & `UD-o`)** / Fase 0 (`WW-o`) | **Fase 2 CM (A & O)** | `UD` Flex: **6,098 A + 444 O** ('26) $\rightarrow$ **16,774 A + 18,739 O MWh** ('30). `WW` Flex: **2,126 A + 56 O** ('26) $\rightarrow$ **21,293 A + 1,476 O MWh** ('30). `WW-i1` (**2030**), `UD-i1/i2` (**2031**), `NB-WW-i1` (**2035**). |

#### C. Major Industrial Estates (*Bedrijventerreinen*) & *Grootverbruikers* in Noord-Brabant (Updated for 2024–2026 Status)
1. **Port of Moerdijk & West-Brabant Petrochemical/Sugar/Glass/Plastics Cluster (`Moerdijk`, `Geertruidenberg`, `Oosteind`, `Dinteloord`, `Bergen op Zoom`, `Roosendaal`, `Etten`):**
   * **Shell Chemicals Park Moerdijk** (steam cracker >900 kt/yr ethylene, MSPO-1/2, ~34 PJ fuel/steam input; electrifying cracker furnaces, compressors, and e-boilers requiring **+150–250+ $\text{MW}_{\text{e}}$**), **Ardagh Glass Moerdijk & Dongen** (electric/hybrid glass furnaces; $\psi_{\text{proc}} \approx 0.18$ carbonate calcination), and **Cosun Beet Company Dinteloord** (sugar refinery MVR & biogas). Together, Port of Moerdijk requires **+600 MW to +1,200 MW** by 2030–2035, driving the combined TenneT/Enexis 380/150/20 kV *Station Moerdijk* (`NB-MDK-i1`, where Enexis added a dedicated 20 kV station following `Zienswijze #80`, p. 199) and explaining why `Moerdijk` (`MDK-a`) has the highest flexibility deficit in Enexis territory (**124,516 MWh/yr** in 2026).
   * **NexPoint Materials (ex-SABIC Bergen op Zoom — August 2026 Divestment):** On **4 August 2026**, SABIC completed the divestment of its Engineering Thermoplastics business in Bergen op Zoom to **Mutares**, which rebranded the facility as **NexPoint Materials** (while a smaller unit remains *SABIC Specialties*), operating alongside **Cargill / Lamb Weston (Bergen op Zoom)** and **Saint-Gobain Isover (Etten-Leur)** (glass-wool electric melters ~15–30 MW).
2. **Brainport Eindhoven & Kempen High-Tech / Zinc Cluster (`Eindhoven West/Zuid/Noord/Oost`, `Best`, `Hapert`, `Maarheeze`, `Helmond`):**
   * **ASML (Veldhoven — De Run):** World's leading semiconductor lithography manufacturer, fed via `Eindhoven West` (46.9 MW 1st-year deficit; 90 MW requested vs 73 MW available) and `Eindhoven Zuid` (80 MW requested vs 69 MW available). Under the national **Project Beethoven** covenant and *pMIEK Noord-Brabant 2.0*, ASML's cleanroom and EUV campus expansion requires **+100 MW to +150+ MW** of new HV/MV capacity alongside **40,000+ NOVEX homes**.
   * **DAF Trucks (Eindhoven)**, **Brainport Industries Campus (BIC)**, **VDL Groep**, the **18-company Kempisch Bedrijvenpark (KBP Hapert)** GTO energy hub (where Enexis completed local upgrade `HPT-i1*` and officially withdrew `Hapert: blok A en B` on 19 Oct 2026), and the **13-company De Waterlaat (Bergeijk)** GTO energy hub.
   * **Nyrstar Budel (Cranendonck, fed on 150 kV near `Maarheeze` — 2024–2026 Status):** Primary zinc smelter with ~160 $\text{MW}_{\text{e}}$ electrolysis capacity. Placed on temporary care-and-maintenance in **Jan–May 2024**, Nyrstar now operates as a **price-responsive flexible virtual battery** (curtailing during peak wholesale/congested hours) and entered a formal **Strategic Business Review in September 2026** due to Dutch HV grid tariff increases and the abolition of indirect ETS cost compensation (*IKC-ETS*).
3. **Noordoost- & Midden-Brabant Agro-Food, Pharma & Logistics (`Eerde`, `Uden`, `Oss`, `'s-Hertogenbosch Noord`, `Tilburg Noord/Zuid`, `Waalwijk`):**
   * **Veghel / Meierijstad (`Eerde` & `Uden`):** **FrieslandCampina DMV Veghel** (~2.0 PJ/yr dairy protein drying) and **Mars Nederland Veghel** (chocolate manufacturing electrification), anchored by **Energiehub Veghel** (~500 ha across *Doornhoek, De Dubbelen, De Amert, Foodpark*).
   * **Oss & Cuijk:** **Organon / MSD Pharma (Pivot Park / Danenhoef Oss)** and **Essity Cuijk** (paper mill).
   * **Tilburg (`Katsbogten`, `Vossenberg`, `Loven`):** **Fujifilm Manufacturing Europe**, **IFF**, **Tesla**, and megawatt logistics hubs driving `Tilburg Noord` (`TBN-a`) to **103.0 MW requested vs 69.0 MW available**.

---

### 2.3.5 Province of Limburg (100 Congestion Investigations | 27 Stations in `Bijlage 10.2` | 33 Expansions + 8 New HS/MS Stations)

#### A. Structural Grid & TSO–DSO Profile
Limburg's grid interfaces with TenneT's **150 kV** transmission network (linked to the national **380 kV** grid solely at **Maasbracht**). Because TenneT's 150 kV Limburg pockets are 100% saturated (**Fase 2 met CM** across all 27 Enexis stations for both *Afname* and *Opwek* in `Bijlage 10.4`), **23 of Limburg's 27 primary stations** are in Enexis `Fase 0` for *Afname* (`Bijlage 10.4`, pp. 131–132) yet remain blocked on the demand side by TenneT 150 kV constraints (or local MS switchgear limits), while `Kelpen`, `Maasbracht`, `Venray`, and `Nederweert` (`Fase 1a`) face direct Enexis demand scarcity. By far the largest 2026 demand deficit in Limburg occurs at **Buggenum (`BUGG-a`: 119.2 MW 1st-year deficit, 151.9 MW in 2035, and `36,309 MWh` flex need in 2026)** followed by **Horst (`HRST-a`: 26.8 MW deficit, `11,585 MWh` flex need in 2026 $\rightarrow$ `24,251 MWh` in 2030)**, while **Venray (`VENR-o`: 28.6 MW $\rightarrow$ 173.4 MW opwek deficit, `48,313 MWh` flex need in 2035)** is the largest renewable curtailment hotspot in Limburg.

#### B. Verbatim Station-by-Station Bottleneck & Investment Matrix (Limburg, $N = 27$)
*Sources: Enexis IP 2026–2035 Bijlage 10.2 (pp. 106–110), Bijlage 10.4 (pp. 131–132), Bijlage 10.6 (p. 140), Bijlage 10.11 (p. 156), and Published Congestieonderzoeken.*

| Primary Station (`Voltage`) | Bottleneck IDs | 1st-Yr (`Yr`) $\rightarrow$ 2035 Deficit `KM` (*Afname* / *Opwek* MW) | Enexis Scarcity (`Bijlage 10.4`) | TenneT Scarcity (`Bijlage 10.4`) | `Bijlage 10.6` Flex Need 2026 / 2030 / 2035 (MWh) & Planned Reinforcements (`ID`, Joint IBN) |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Beek & Born** (`10 kV`) | `BEEK` / `BORN` | 4.3 (`2026`) $\rightarrow$ 0.0 (`BEEK-a`)<br/>0.7 (`2028`) / 3.2 (`BORN-o`) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | `BORN` Flex 2030: **47 A + 2,242 O MWh**. `BEEK-i1/i2` (**2025/2032**), `BORN-i1/i2` (**2030/2034**). |
| **Belfeld, Boekend, Californië (Venlo)** | `BELF`/`BOEK`/`CALF` | 0.8 $\rightarrow$ 4.4 (`BELF-a`); 0.4 $\rightarrow$ 28.4 (`BELF-o`)<br/>5.3 (`BOEK-a` `2027`); 0.0 (`CALF`) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | `BOEK` Flex 2030: **1,310 A MWh**; `BELF` Flex '30: **22 A + 2 O MWh**. `BELF-i1` (**2032**), `BOEK-i1` (**2033**), `CALF-i1` (**2034**), `NB-HLVN-i1` (**>2035**). |
| **Blerick\* (Venlo)** (`10 kV`) | `BLER-a/o` | 2.3 (`2028`) $\rightarrow$ 26.8 (A)<br/>1.5 (`2035`) $\rightarrow$ 1.5 (O) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | **MST Netdeel 4 (`-et`):** Available **10.6 MW** vs Requested **16.9 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/limburg/blerick-mst-netdeel-4-et)). Flex: **169 A MWh** ('30) $\rightarrow$ **2 O MWh** ('35). `BLER-i1*/i2*` (**2033/2034**). |
| **Buggenum\*** (`10/20 kV`) | `BUGG-a/o` | **119.2 (`2026`) $\rightarrow$ 151.9 (A)**<br/>0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | **#1 Flex need in Limburg (2026): 36,309 A MWh**. `BUGG-i1*` (10kV Opdracht, **2026**) & `BUGG-i2*` (20kV Studie, **2033**). |
| **Gennep & Helden** (`10 kV`) | `GENN` / `HELD` | 1.0 (`2032`) / 0.8 (`GENN-o`)<br/>3.1 (`2036`) / 0.9 $\rightarrow$ 12.4 (`HELD-o`) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | `HELD` Flex 2030: **23 O MWh**. `HELD-i1` (**2030**), `GENN-i1` (**2034**), `NB-HLVN-i1` (**>2035**). |
| **Horst\*** (`10 kV`) | `HRST-a/o` | **26.8 (`2026`) $\rightarrow$ 45.5 (A)**<br/>3.7 (`2029`) $\rightarrow$ 66.4 (O) | Fase 0 (A) / Fase 1 (O) | **Fase 2 CM (A & O)** | Flex: **11,585 A MWh** ('26) $\rightarrow$ **24,251 A + 331 O MWh** ('30). `HRST-i1*` (**2030**) & `NB-YSSN-i1` (New station *Ysselsteyn*, **2035**). |
| **Huskensweg, Schoonbron\*, Terwinselen, Treebeek\* (Parkstad)** | `HUSK`/`SBRN`/`TERW`/`TRBK` | 2.6 $\rightarrow$ 30.3 (`HUSK-a`)<br/>**12.8 $\rightarrow$ 64.2 (`TERW-a`)**; 0.7 $\rightarrow$ 34.8 (`TRBK-a`) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | `TERW` Flex '26: **2,505 A MWh**; `HUSK` Flex '30: **665 A MWh**; `TRBK` Flex '35: **488 A + 427 O MWh**. `TRBK-i1*` (**2028**), `TERW-i1` (**2029**), `NB-BSDL-i1` (*Beersdal*, **2032**), `SBRN-i2*` (**2032**), `NB-BRSM-i1` (*Brunssum*, **2034**). |
| **Kelpen & Weertheide\*** (`10 kV`) | `KELP` / `WRTH` | 0.0 (`KELP-a`); 1.8 $\rightarrow$ 9.7 (`KELP-o`)<br/>0.8 (`WRTH-a` `2034`) / 3.7 (`WRTH-o` `2038`) | **Fase 2 CM (`KELP-a`)** / Fase 0 (`WRTH`) | **Fase 2 CM (A & O)** | Flex: 0 MWh. `WRTH-i1*` (Studie, **2031**) & `KELP-i2` (Studie, **2033**). |
| **Lutterade (Geleen / Chemelot)** (`10 kV`) | `LUTT-a/o` | 8.2 (`2026`) $\rightarrow$ **47.8 (A)**<br/>1.7 (`2030`) $\rightarrow$ 0.0 (O) | Fase 0 (A) / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex 2026: **457 A MWh**. `LUTT-i2` (Studie, **2027**) & `NB-GRTH-1` (New station *Graetheide*, Studie **2032**). |
| **Maasbracht** (`10 kV`) | `MSBT-a/o` | 0.5 (`2028`) $\rightarrow$ 10.5 (A)<br/>**20.4 (`2026`) $\rightarrow$ 115.5 (O)** | **Fase 2 CM (A)** / Fase 0 (O) | **Fase 2 CM (A & O)** | **Systeem X (`-et`):** Available **43.0 MW** vs Requested **93.0 MW** ([URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/limburg/maasbracht-blok-systeem-x-et)). Flex 2026: **1,144 O MWh**. `MSBT-i1` (Opdracht, **2028**) & `MSBT-i2` (Studie, **2034**). |
| **Maastricht: Boschpoort, Heer, Limmel\*, Witte Vrouwenveld** (`10/50 kV`) | `BOSP`/`HEER`/`LIMM`/`WVV` | **15.6 $\rightarrow$ 32.2 (`HEER-a`)**<br/>9.7 $\rightarrow$ 0.0 (`LIMM-a`); 0.2 (`WVV-a`) | Fase 0 (A) / **Fase 2 CM (`LIMM-o`)**, **Fase 1a (`HEER-o`)** | **Fase 2 CM (A & O)** | **Limmel Systeem Noord (`-ea`):** Available **43.0 MW** vs Requested **48.0 MW** (*start 19-10-2026, reinf. 2029*, [URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/limburg/limmel-systeem-noord-ea)). **Heer Systeem X (`-ea`):** **44.0 MW** vs **45.0 MW**. Flex '26: **1,705 A MWh** (`LIMM`) + **160 A MWh** (`HEER`). `LIMM-i1*` (**2027**), `HEER-i1` (**2028**), `NB-MSTW-i1` & `NB-MSTZ-i1` (*Maastricht West & Zuid*, **2034**). |
| **Nederweert\*** (`10 kV`) | `NEDW-a/o` | 11.0 (`2026`) $\rightarrow$ 0.0 (A)<br/>2.3 (`2026`) $\rightarrow$ 17.6 (O) | **Fase 1a (A)** / **Fase 2 CM (O)** | **Fase 2 CM (A & O)** | Flex 2026: **1,003 A + 12 O MWh**. `NEDW-i2*` (Studie, **2029**) & `WRTH-i1*` (**2031**): MS-net omzwaaien naar *Weertheide*. |
| **Roermond, Maalbroek & Merum\*** (`10 kV`) | `RMND`/`MLBK`/`MRUM` | 1.4 (`2035`) $\rightarrow$ 1.4 (`RMND-a`)<br/>0.1 $\rightarrow$ 17.2 (`MLBK-a`); 0.4 (`MRUM-a`) | Fase 0 (A & O) | **Fase 2 CM (A & O)** | **Roermond Systeem X (`-ea`):** Available **37.0 MW** vs Requested **37.0 MW** (*start 19-10-2026, reinf. 2035*, [URL](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/limburg/roermond-systeem-x-ea)). `MLBK-i1/i2` (**2026/2033**), `MRUM-i2*` (**2033**), `RMND-i1` (**2034**), `NB-RSRK-i1` (*Roerstreek*, **>2035**). |
| **Venray\*** (`10 kV`) | `VENR-a/o` | 11.0 (`2026`) $\rightarrow$ 0.0 (A)<br/>**28.6 (`2026`) $\rightarrow$ 173.4 (O)** | **Fase 2 CM (A & O)** | **Fase 2 CM (A & O)** | Flex: **1,357 A + 2,881 O MWh** ('26) $\rightarrow$ **48,313 O MWh** ('35, #1 Opwek flex in Enexis!). `VENR-i2*` (**2029**) & `NB-YSSN-i1` (*Ysselsteyn*, **2035**). *(Note: per `Zienswijze #124`, pp. 221–223, Enexis excluded the €120M Energielandgoed Wells Meer solar/wind connection to prevent stranded assets).* |

#### C. Major Industrial Estates (*Bedrijventerreinen*) & *Grootverbruikers* in Limburg (Updated for 2024–2026 Status)
1. **Chemelot Industrial Cluster (`Lutterade`, `Born`, New TenneT/Enexis Station `Graetheide` `NB-GRTH-1`):**
   * **2024–2026 Restructuring & Ownership Changes at Chemelot:**
     1. **Permanent Closure of Olefins 3 (April 2024):** SABIC permanently shut down its older **Olefins 3** naphtha steam cracker in Geleen in April 2024; only the larger **Olefins 4** cracker remains in operation.
     2. **Sale of SABIC European Petrochemicals to AEQUITA (Jan – Sep 2026):** On 8 January 2026, SABIC signed the sale of its European Petrochemicals division—including the **Geleen Olefins 4 cracker and Chemelot polymer plants**—to German industrial group **AEQUITA** (cleared unconditionally by the European Commission on **25 September 2026**).
     3. **Sale of 50% & Operational Control of OCI Nitrogen to Agrofert (June 2026) & 2025 Plant Closures (*Fuenix* / *Fibrant*):** Following OCI Global's strategic review, **Agrofert** acquired a 50% stake and operational control of **OCI Nitrogen** (ammonia, nitric acid, CAN fertilizers, and melamine at Chemelot) on **1 June 2026** (note $\psi_{\text{proc}} = 0.38$ due to SMR ammonia feedstock $\text{CO}_2$). Concurrently, **Fuenix Ecogy** (plastic pyrolysis) was declared bankrupt in **July 2025**, and **Fibrant** permanently closed **three caprolactam/ammonium-sulfate plants** at Chemelot in **October 2025**.
   * Operating alongside **AnQore**, remaining **Fibrant** operations, **Arlanxeo**, and **USG Utilities** (~60 plants), Chemelot draws **~150–180 $\text{MW}_{\text{e}}$** on the 150 kV grid and requires **+650 MW to +1,000 MW by 2030–2035** under **CES Chemelot 3.0** (stochastic FID-adjusted winter peak median significantly lower once structural closures and delayed $\text{H}_2$ FIDs are factored in), gated by the **380 kV Maasbracht–Graetheide line and Station Graetheide (`NB-GRTH-1`, IBN 2032)**.
2. **Central Limburg Mineral Wool, Paper & Manufacturing Cluster (`Roermond`, `Maasbracht`, `Buggenum`, `Weert/Nederweert`):**
   * **Rockwool Roermond (Industrieterrein Oost / Willem-Alexander):** Largest stone-wool insulation factory in the world (~350+ kt/yr; ~4.5 PJ energy input). Converting foundry-coke cupola furnaces ($EF_{\text{coke}} \approx 94–107\text{ kg/GJ}$ plus basalt/dolomite carbonate calcination $\psi_{\text{proc}} \approx 0.26$) to submerged-arc **electric melting furnaces** adds **25–40 $\text{MW}_{\text{e}}$ per furnace** (**>100 $\text{MW}_{\text{e}}$** total trajectory).
   * **Smurfit Westrock Roermond Paper** (~650 kt/yr recycled containerboard, deploying e-boilers) and **WEPA Nederland (Swalmen)**.
   * **Coöperatie Bedrijvenpark Pannenweg U.A. (Nederweert, fed via Station `Weert`):** On **26 November 2025**, **14 industrial companies** on Bedrijvenpark Pannenweg II in Nederweert signed **Enexis's first official regular Groepstransportovereenkomst (GTO)—and one of the first regular GTOs in the Netherlands**—with Enexis, pooling **~1,600 kW** of non-coincident peak demand within a **493 kW** collective GTV contract ([Enexis Official Press Release, 26-11-2025](https://www.enexisgroep.nl/nieuws/enexis-sluit-eerste-groepstransportovereenkomst-met-14-bedrijven-op-bedrijvenpark-pannenweg-mijlpaal-voor-slim-en-duurzaam-stroomverbruik/)).
3. **Noord-Limburg Greenport Venlo & Logistics Corridor (`Blerick`, `Boekend`, `Californië`, `Horst`, `Venray`):**
   * **Trade Port Noord / Greenport Venlo** (DSV, VidaXL, Arrow, PVH) and **Californië Glastuinbouw** (all-electric greenhouse heat pumps and LED lighting), prompting `HRST-i1*` (**2030**), `BLER-i1*/i2*` (**2033/2034**), and the new station *Ysselsteyn* (`NB-YSSN-i1`, **2035**).
4. **Maastricht Paper, Glass & Ceramics Cluster (`Limmel`, `Boschpoort`, `Heer`, `Witte Vrouwenveld`):**
   * **Sappi Maastricht** (~260 kt/yr coated paper/board, installing a **20+ $\text{MW}_{\text{e}}$ electric boiler**), **O-I Manufacturing Maastricht** (hollow glass container furnaces; $\psi_{\text{proc}} \approx 0.16$), and **Royal Mosa** (electric ceramic tile kilns), relieved by `LIMM-i1*` (**2027**), `HEER-i1` (**2028**), and the new $50/10\text{ kV}$ stations *Maastricht West* (`NB-MSTW-i1`) and *Maastricht Zuid* (`NB-MSTZ-i1`) in **2034**.


---

# Section 3: Potential Solutions (Technical, Market/Flexibility, Algorithmic & Regulatory)

Overcoming the structural mismatch between rapid demand/generation growth and multi-year grid construction lead times requires a coordinated six-pillar mitigation strategy combining physical copper/transformer reinforcement, regulatory contract innovation, industrial energy hubs, market-based intraday redispatch, algorithmic topology optimization, and societal queue prioritization.

---

## 3.1 Physical Grid Reinforcement (*Netuitbreiding* — Enexis IP 2026–2035 Strategy)

### 3.1.1 Capital Expenditure, Physical Build-Out Trajectory & the *Buurtaanpak* Execution Gap (2026–2035)

In the **Definitief Investeringsplan 2026–2035** ([Official IP 2026 PDF](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf), *Tabel 4.1 p. 33*, *Tabel 8.1 p. 78*, and *Tabel 9.1 p. 80*), Enexis commits to a 3-year feasible (*maakbaar*) capital program of **€6,910 million (~€6.91 billion)** for 2026–2028 (**+44.4%** above the €4,786 million planned for 2024–2026 in IP 2024, against a required *benodigd* volume of **€7,424 million**) and **>€22 billion over the 10-year horizon 2026–2035**. During the first half of 2026 alone ([Halfjaarbericht 2026](https://publicaties.enexis.nl/halfjaarbericht/doelstellingen-en-prestaties)), Enexis executed **€1,165 million** in work-package volume (toward a full-year 2026 target of **$\ge\text{€2,400 million}$**) and commissioned **1,150 MVA** of new HS/MS transformer capacity in six months (more than double H1 2025's 520 MVA, toward a full-year 2026 target of **$\ge 2,050\text{ MVA}$**, following **1,260 MVA** realized in 2025).

#### Table 3.1: Enexis Netbeheer Required (*Benodigd*) vs. Feasible (*Maakbaar*) Investment Budget & Physical Volumes (2026–2028)
*Sources: Enexis Definitief Investeringsplan 2026–2035, Tabel 4.1 (p. 33), Tabel 6.1 & 6.2 (p. 52), Tabel 6.3 (p. 57), Tabel 7.2 (p. 71), Tabel 8.1 (p. 78), Tabel 9.1 (p. 80), and Bijlage 10.11 (pp. 151–156).*

| Investment Category / Physical Asset Stream | Unit | 2026 (Benodigd / **Maakbaar**) | 2027 (Benodigd / **Maakbaar**) | 2028 (Benodigd / **Maakbaar**) | **3-Year Total 2026–2028 (Benodigd / Maakbaar)** |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **CAPITAL EXPENDITURE (PRICE LEVEL 2026, `Tabel 4.1 & 9.1`)** | | | | | |
| **Electricity – Capacity (Expansion)** | EUR M | €1,920M / **€1,680M** | €1,980M / **€1,870M** | €2,040M / **€1,870M** | **€5,940M / €5,420M** |
| **Electricity – Quality (Replacement)** | EUR M | €240M / **€240M** | €230M / **€230M** | €230M / **€230M** | **€700M / €700M** |
| **Electricity – Net-Related (SCADA/DMS, ICT/OT, Security)** | EUR M | €18M / **€18M** | €18M / **€18M** | €18M / **€18M** | **€54M / €54M** |
| **Gas – Capacity & Quality (Replacement)** | EUR M | €230M / **€230M** | €260M / **€260M** | €240M / **€240M** | **€730M / €730M** |
| **Total Investment Program (Incl. ICT/OT)** | **EUR M** | **€2,408M / €2,170M** | **€2,498M / €2,380M** | **€2,518M / €2,360M** | **€7,424M / €6,910M** |
| **PHYSICAL EXPANSION & REPLACEMENT VOLUMES (`Tabel 6.1–7.2`)** | | | | | |
| **HS/MS Existing Station Expansions (2026–2035)** | # | — | — | — | **130 expansions** *(10-yr IP)* |
| **HS/MS New-Build Stations (*Nieuwbouw*, 2026–35+)** | # | — | — | — | **42 new stations** *(10-yr IP)* |
| **MS Cables (Expansion + 100 km/yr Replacement)** | km | 3,200 / **2,900** | 3,200 / **2,900** | 3,600 / **3,300** | **10,000 / 9,100 km** |
| **LS Cables (Expansion + 60 km/yr Replacement)** | km | 2,260 / **1,860** | 2,260 / **1,860** | 2,260 / **1,860** | **6,780 / 5,580 km** |
| **MS Transport/Switching Stations (*Regelstations*)** | # | 103 / **103** | 103 / **133** | 103 / **133** | **309 / 369 stations** |
| **MS Switchgear Bays (*MS-schakelvelden*, Exp+Repl)** | # | 10,300 / **9,500** | 10,400 / **10,500** | 11,400 / **10,500** | **32,100 / 30,500 bays** |
| **MS/LS Transformer Rooms (*MS-ruimtes*, Exp+Repl)** | # | 1,950 / **1,750** | 1,950 / **1,750** | 1,950 / **1,750** | **5,850 / 5,250 rooms** |
| **MS/LS Distribution Transformers (Exp+Repl)** | # | 2,450 / **2,250** | 2,450 / **2,250** | 2,450 / **2,250** | **7,350 / 6,750 trafo's** |
| **Neighborhood Reinforcements (*Buurtaanpak*, `Tabel 6.1 & 6.2, p. 52`)** | # | 185 / **130 buurten** | 311 / **156 buurten** | 392 / **172 buurten** | **888 benodigd / 458 maakbaar (51.6%)** |

> [!WARNING]
> **The Neighborhood *Buurtaanpak* Execution Bottleneck & the LV-NExT Challenge (`IP 2026`, pp. 34 & 52):** As shown in the bottom row of Table 3.1 (`Tabel 6.1 & 6.2`, p. 52), while Enexis must reinforce **888 residential neighborhoods** in 2026–2028 (`185` in 2026, `311` in 2027, `392` in 2028), technician and contractor shortages restrict feasible execution to **458 neighborhoods** (`130` in 2026, `156` in 2027, `172` in 2028)—leaving **430 neighborhoods (48.4%) deferred**. To overcome this bottleneck, Enexis launched the **LV-NExT Challenge** in **September 2025** (*Section 4.3.2, p. 34*), co-developing prefabricated, plug-and-play MS/LS compact stations and mechanized trenching systems designed to cut neighborhood installation labor by >30%. Furthermore, in response to provincial *Zienswijzen* (`#42`, `#54`, `#97` in `Bijlage 10.16`), Enexis replaced generic national PRIMOS housing forecasts with localized provincial housing registers (**`JUNO`** in Limburg and **`PRIMOS-Tenzij`** in Noord-Brabant) to target neighborhood reinforcements with surgical precision.

### 3.1.2 Engineering Physics of the 10 kV $\rightarrow$ 20 kV Voltage Upgrade

A cornerstone of Enexis's physical reinforcement strategy—particularly across legacy **10 kV** grids in Groningen, Drenthe, Overijssel, and older urban/rural rings in Noord-Brabant and Limburg—is the systematic migration of **MS-T** transport corridors and **MS-D** distribution rings from $V_1 = 10\text{ kV}$ to $V_2 = 20\text{ kV}$ (e.g., at *Meeden*, *Vierverlaten*, *Weiwerd*, *Dinteloord*, *Moerdijk* [where a dedicated 20 kV station was added per `Zienswijze #80`, p. 199], *Hapert*, *Helmond Oost*, *Tilburg Noord/West/Zuid*, *Woensdrecht*, *Buggenum*, and *Californië*). For a three-phase underground cable with thermal ampacity $I_{\max}$, doubling the nominal line-to-line voltage from $10\text{ kV}$ to $20\text{ kV}$ yields three compounding physical benefits:

1. **200% Transport Capacity per Cable Trench:**
   $$S_{\max}(20\text{ kV}) = \sqrt{3} \cdot (2 V_1) \cdot I_{\max} = 2 \, S_{\max}(10\text{ kV})$$
   A standard $240\text{ mm}^2\text{ Al}$ XLPE feeder ($I_{\max} = 410\text{ A}$) doubles its nominal rating from **$7.10\text{ MVA}$** at $10\text{ kV}$ to **$14.20\text{ MVA}$** at $20\text{ kV}$ within the exact same right-of-way.
2. **75% Reduction in Resistive Line Losses ($P_{\text{loss}}$) for Constant Power Transfer $S$:**
   $$I(20\text{ kV}) = \frac{S}{\sqrt{3} \cdot (2 V_1)} = \frac{1}{2} I(10\text{ kV}) \quad \Longrightarrow \quad P_{\text{loss}}(20\text{ kV}) = 3 \left(\frac{I(10\text{ kV})}{2}\right)^2 R = \frac{1}{4} P_{\text{loss}}(10\text{ kV})$$
3. **75% Reduction in Percentage Voltage Drop ($\Delta V / V_{\text{nom}}$):**
   $$\frac{\Delta V}{V_{\text{nom}}} \approx \frac{R P + X Q}{V_{\text{nom}}^2} \quad \Longrightarrow \quad \left(\frac{\Delta V}{V_{\text{nom}}}\right)_{20\text{ kV}} = \frac{1}{4} \left(\frac{\Delta V}{V_{\text{nom}}}\right)_{10\text{ kV}}$$
   This quadruples the maximum electrical reach of rural solar/wind feeders in Drenthe, Groningen, and Overijssel before hitting the statutory $+10\%$ overvoltage ceiling.

---

## 3.2 Alternative Transport Rights & ACM Congestion Management Contracts

To unlock residual thermal capacity on existing cables and transformers while physical expansions are under construction, the **Authority for Consumers and Markets (ACM)** has enacted a comprehensive suite of binding regulatory decisions (*Codebesluiten*) amending the *Netcode elektriciteit* and *Tarievencode elektriciteit*, operationalized by Enexis through standardized flexible contracts.

#### Table 3.2: Master Matrix of ACM Regulatory Decisions (*Codebesluiten*) & Enexis Flexible Contract Modalities
| Contract / Regulatory Instrument | ACM Case & Decision Number (*Staatscourant*) | Effective Date | Core Technical & Legal Mechanism | Financial Compensation / Tariff Billing Formula | Verified HTTP 200 URL |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **1. Codebesluit Congestiemanagement** *(Original)* | `ACM/UIT/577139`<br/>(*Stcrt. 2022, 14201*) | 25 Nov 2022 | Establishes Fase 0/1/1a/2 framework; sets **Financial Limit at €1.02/MWh** transported in congestion zone & **Technical Limit at 150%** of physical capacity. | Redispatch / CBC compensation paid by DSO/TSO up to €1.02/MWh cap. | [`zoek.officielebekendmakingen.nl/stcrt-2022-14201.html`](https://zoek.officielebekendmakingen.nl/stcrt-2022-14201.html) |
| **2. Herziening Regels Congestiemanagement** | `ACM/23/184221` / `ACM/UIT/618381`<br/>(*Stcrt. 2024, 12275*) | 18 Apr 2024 | Revises *regelbaar vermogen* & 150% *technische grens*; obligates DSOs with feed-in congestion to unlock capacity starting from **1 MW**. | Standardizes curtailment remuneration for renewable feed-in. | [`zoek.officielebekendmakingen.nl/stcrt-2024-12275.html`](https://zoek.officielebekendmakingen.nl/stcrt-2024-12275.html) |
| **3. Verplichting Aanbieden CM-Diensten** *(Deelnameplicht)* | `ACM/23/186822` / `ACM/UIT/626951`<br/>(*Stcrt. 2024, 27562*) | 26 Aug 2024 | Lowers mandatory participation threshold (*deelnameplicht*) from $>60\text{ MW}$ down to **$> 1\text{ MW}$ contracted capacity** in designated congestion areas via a **CSP**. | Mandatory cost-based or market-based bid submission via accredited CSP. | [`zoek.officielebekendmakingen.nl/stcrt-2024-27562.html`](https://zoek.officielebekendmakingen.nl/stcrt-2024-27562.html) |
| **4. Enexis CBC & Bidirectional CSC** | Enexis Standard Contract under *Netcode* Art. 9.5–9.10 | Active 2022–2026 | **CBC:** Unidirectional peak curtailment.<br/>**CSC (*Capaciteitssturingscontract*):** Bidirectional control (curtailing & increasing load/generation) in **fixed windows** or **on-call** (from **100 kW** via CSP). | Availability fee ($€/\text{kW}$) + activation fee ($€/\text{kWh}$) or GOPACS market price. | [`enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement`](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement) |
| **5. Alternatieve Transportrechten (TDTR & TBTR / Blokstroom)** | `ACM/23/187219` / **`ACM/UIT/619367`**<br/>(*Stcrt. 2024, 23594*, 19 July 2024) | 1 Apr 2025 | **TDTR:** Firm access during **$\ge 85\%$ of hours/yr** ($7,446\text{ h/yr}$), max $15\%$ ($1,314\text{ h/yr}$) day-ahead restriction.<br/>**TBTR (Enexis "Blokstroom"):** Firm regional DSO transport during fixed night block (**00:00–06:00**, $t = 6\text{ h}$). | **Blokstroom Billing Formula:** Customer pays $t/24 = 6/24 = \mathbf{25\%}$ of the `kW gecontracteerd` GTV tariff (implemented via a **75% credit line on GTV**) plus regular `kW max` tariff (~50% net transport bill reduction). | [`zoek.officielebekendmakingen.nl/stcrt-2024-23594.html`](https://zoek.officielebekendmakingen.nl/stcrt-2024-23594.html) / [`enexis.nl/.../blokstroom`](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/blokstroom) |
| **6. Groepstransportovereenkomst (GTO) & Cable Pooling (`Energiewet` Art. 3.109)** | `ACM/23/184255` / `ACM/UIT/636594`<br/>(*Stcrt. 2025, 43262*) & **Energiewet Art. 3.109** | GTO Decision 11 Dec 2025 *(Active 2024–26; Mandatory 1 Jan 2027)*; **Energiewet 1 Jan 2026** | **GTO:** Multiple *grootverbruikers* retain individual connections/EANs but pool GTVs into **one collective group limit**.<br/>**Cable Pooling (*Energiewet* Art. 3.109):** Up to **4 parties $>100\text{ kVA}$** across all sectors share **1 physical connection**. | Collective GTV optimization + reduced contracted peak charges. | [`zoek.officielebekendmakingen.nl/stcrt-2025-43262.html`](https://zoek.officielebekendmakingen.nl/stcrt-2025-43262.html) / [`enexis.nl/.../groepstransportovereenkomst`](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/groepstransportovereenkomst) |

---

## 3.3 Industrial Energy Hubs (*Energiehubs op Bedrijventerreinen*)

### 3.3.1 Mathematical Formulation of Behind-the-Substation Simultaneity (*Gelijktijdigheid*)

On a traditional industrial business park (*bedrijventerrein*) fed by a congested Enexis HS/MS substation or MS-T feeder, each individual *grootverbruiker* $i \in \{1, \dots, N\}$ holds an isolated firm contracted transport capacity $\text{GTV}_i$ ($\text{MW}$) sized to its worst-case annual 15-minute peak $\max_t P_{i,t}$. Consequently, Enexis must reserve the non-coincident sum $\sum_{i=1}^N \text{GTV}_i$ on the substation, even though individual industrial processes, logistics EV chargers, rooftop solar arrays, and cold-storage compressors peak at different hours of the day.

Define the **Energy Hub Simultaneity Factor (*gelijktijdigheidsfactor*)** $\gamma_{\text{hub}} \in (0, 1]$ across the $N$ participating connections, augmented by a shared hub Battery Energy Storage System ($P_{\text{BESS}, t} \in [-P_{\text{BESS}}^{\max}, +P_{\text{BESS}}^{\max}]$) and controllable power-to-heat / electrolyzer load ($P_{\text{flex}, t}$) orchestrated in real time by a central Energy Management System (EMS):

$$\gamma_{\text{hub}} = \frac{\max_{t \in \mathcal{T}} \left| \sum_{i=1}^N \left(P_{i, t}^{\text{load}} - P_{i, t}^{\text{PV}}\right) + P_{\text{BESS}, t} + P_{\text{flex}, t} \right|}{\sum_{i=1}^N \text{GTV}_i} < 1$$

Under a **Groepstransportovereenkomst (GTO)** (`ACM/UIT/636594`), the cooperative signs a single collective transport limit $\text{GTV}_{\text{group}} \ge \gamma_{\text{hub}} \sum_{i=1}^N \text{GTV}_i$ with Enexis, immediately unlocking **$\Delta P_{\text{unlocked}} = (1 - \gamma_{\text{hub}}) \sum_{i=1}^N \text{GTV}_i$** of headroom (typically **25% to 70% additional effective capacity**) for expansion and electrification behind the substation without laying a single new HV cable.

### 3.3.2 Empirical Analysis of Six Real-World Enexis Industrial Energy Hubs

Enexis has pioneered the transition from theoretical energy hubs to legally binding **pilot and regular GTOs** across Overijssel, Noord-Brabant, Limburg, Drenthe, and Groningen:

1. **Bedrijvenpark Pannenweg II (Nederweert, Limburg — Fed via Station `Weert` / `Nederweert`) — *Enexis's First Official Regular GTO (26 November 2025)*:**
   * **Governance & Participants:** On **26 November 2025**, **14 industrial SMEs** united in **Coöperatie Bedrijvenpark Pannenweg U.A.** signed **Enexis's first official regular (post-pilot) Groepstransportovereenkomst—and one of the first regular GTOs in the Netherlands**—with Enexis ([Enexis Official Press Release, 26-11-2025](https://www.enexisgroep.nl/nieuws/enexis-sluit-eerste-groepstransportovereenkomst-met-14-bedrijven-op-bedrijvenpark-pannenweg-mijlpaal-voor-slim-en-duurzaam-stroomverbruik/)).
   * **Exact Quantitative Parameters:** Connected behind congested **Station Weert** (adjacent to `Nederweert`), the 14 participating companies have a combined non-coincident peak demand of **~1,600 kW**, which is orchestrated via an automated EMS, solar PV, and battery storage to operate strictly within their existing collective contracted transport capacity (**GTV**) of **493 kW** ($\gamma_{\text{hub}} = 493 / 1,600 \approx \mathbf{0.308}$, unlocking **>3.2x effective peak power** without adding 1 kW of substation load!).
2. **Smart Energy Hub Hessenpoort (Zwolle, Overijssel — Station `Zwolle Hessenweg` `ZLH-a/o`):**
   * **Governance & Participants:** Organized under energy cooperative **CEURZ** (*Coöperatieve Energie Uitwisseling Regio Zwolle-Noord*; [`ceurz.nl`](https://www.ceurz.nl/)) in partnership with Enexis Netbeheer, Municipality of Zwolle, and Province of Overijssel. Phase 2 unites $>10$ major industrial/logistics enterprises including **IKEA, Wehkamp, Cotap, DHS**, and regional water board **WDODelta** (RWZI Hessenpoort).
   * **Quantitative Architecture:** While `Zwolle Hessenweg` faces a **134.0 MW vs 91.4 MW** station queue, the participating Hessenpoort hub cluster operates under a **14.7 MW** aggregate feeder cap, combining a central *Slim Sturingsplatform* (EMS), a **20 MW hub battery (BESS)**, and the **H2-GO Electrolyzer** at RWZI Hessenpoort (converting curtailed midday solar/wind peaks into green hydrogen for heavy transport and pure oxygen injected directly into WDODelta's biological aeration tanks).
3. **XL Businesspark Twente (Almelo, Overijssel — Station `Almelo Mosterdpot` `AMLM-a/o`):**
   * **Governance & Participants:** Triggered by acute demand and feed-in congestion on `Almelo Mosterdpot` (where Enexis's expansion `AMLM-i1` waits until **2030** for TenneT's upstream 110 kV bay). In **October 2024**, **seven major companies** on XL Businesspark Twente—**Bolk Transport, Eurol, Elektramat, Bleckmann, Inland Terminals Group (ITG), E. van Wijk, and Huus (Bammbooo)**—signed a landmark pilot **Groepstransportovereenkomst (GTO)** with Enexis, supported by **Oost NL**, **Firan**, and Province of Overijssel ([Smart Energy Hubs Official Release](https://www.smartenergyhubs.eu/news/xl-businesspark-in-almelo-zet-volgende-stap-in-verduurzaming-zeven-bedrijven-ondertekenen-groepsovereenkomst-met-enexis)).
4. **Kempisch Bedrijvenpark (KBP, Hapert/Bladel, Noord-Brabant — Station `Hapert` `HPT-a/o`):**
   * **Governance & Participants:** Established in **May 2024** by **18 companies** united in **Coöperatie KBP** (including **VDL Groep, VGI Groep, ATD Machinery, CoTrans**) in partnership with Enexis Netbeheer, **Firan** ([Enexis Groep Official Release](https://www.enexisgroep.nl/nieuws/energiehub-kempisch-bedrijvenpark-garandeert-stroom-voor-18-bedrijven/)), Municipality of Bladel, and Province of Noord-Brabant. Pools contracted MVA transport capacity across the 18 connections with a shared MVA-scale BESS and EMS. Notably, after Enexis completed local MS expansion `HPT-i1*` and officially **withdrew (`Ingetrokken`)** the local `Hapert: blok A en B` investigation on **19 October 2026**, the KBP GTO remains critical to bypass the upstream **TenneT 150 kV** queue.
5. **Bedrijventerrein De Waterlaat (Bergeijk, Noord-Brabant — Station `Hapert`) — *First Official Regular GTO in Noord-Brabant*:**
   * Organized under the *Kempisch Ondernemers Platform (KOP)*, **13 companies** (structured into two feeder clusters of 4 and 9 connections) operating local batteries and an EMS signed Noord-Brabant's first formal regular GTO with Enexis on **9 July 2026**.
6. **Energiehub Veghel (Meierijstad, Noord-Brabant — Stations `Eerde` & `Uden`):**
   * Spanning **~500 hectares and ~500 companies** across *Doornhoek, De Dubbelen, De Amert, Foodpark, and Poort van Veghel* under *Platform Ondernemend Meierijstad*, developing a multi-commodity GTO hub with Enexis to unlock heavy electric freight charging and agro-food electrification (FrieslandCampina, Mars).

---

## 3.4 Market Platforms & Intraday Redispatch (GOPACS, ETPA & EPEX SPOT)

When Enexis or TenneT forecasts a physical thermal overload on a substation block or line despite static contract limits, it procures market-based **redispatch** through **GOPACS (*Grid Operators Platform for Congestion Solutions*)** ([`gopacs.eu`](https://www.gopacs.eu/); [`enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/hoe-werkt-het/gopacs`](https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/hoe-werkt-het/gopacs)), the joint TSO–DSO platform of TenneT, Enexis, Liander, and Stedin integrated with intraday electricity exchanges **ETPA (*Energy Trading Platform Amsterdam*)** and **EPEX SPOT**.

```mermaid
sequenceDiagram
    autonumber
    participant Enexis as Enexis DSO / TenneT TSO<br/>(Forecasting & State Check)
    participant GOPACS as GOPACS Platform<br/>(18-Digit EAN Nodal Filter)
    participant Exchange as Intraday Exchanges<br/>(ETPA & EPEX SPOT)
    participant CSP_In as Grootverbruiker / CSP<br/>INSIDE Congested Zone (e.g. Moerdijk)
    participant Mkt_Out as Counter-Party Generator/Load<br/>OUTSIDE Congested Zone

    Enexis->>GOPACS: 1. Publish Afroepbericht (Station ID, Window t, Volume ΔP MW, Direction: Afregelen/Opregelen)
    CSP_In->>Exchange: 2. Submit Location-Specific Intraday Order tagged with 18-digit EAN (Price P_in €/MWh)
    Mkt_Out->>Exchange: 3. Submit Opposite Intraday Order outside congested zone (Price P_out €/MWh)
    Exchange->>GOPACS: 4. Forward EAN-tagged order books for spatial-topological validation
    GOPACS->>Enexis: 5. Run TSO-DSO Coordination Check (Verify Mkt_Out does not worsen TenneT/Enexis congestion)
    Enexis-->>GOPACS: 6. Approve paired redispatch transaction (National System Balance ΔP_in + ΔP_out = 0 MW)
    GOPACS->>Exchange: 7. Pay Intraday Congestion Spread (IDCONS = P_out - P_in) to bridge bid-ask spread
    Exchange-->>CSP_In: 8. Execute trade & dispatch physical curtailment/flexibility at EAN node
```

### 3.4.1 Step-by-Step Mechanics & Mathematical Settlement of `IDCONS`

Unlike traditional central redispatch markets where the grid operator becomes a direct energy trading counterparty (which would unbalance the national system unless offset), GOPACS uses the **IDCONS (*Intraday Congestion Spread*)** product:

1. **Nodal Geolocation via 18-Digit EAN Codes:** Every industrial *grootverbruiker*, battery, solar park, or CSP portfolio (>100 kW at Enexis) registers its **18-digit EAN code (*European Article Number*)** on GOPACS, mapping the asset to its exact `HS_MS_station` and `MS-T` feeder in Enexis's topology.
2. **Paired Inside/Outside Order Matching (Zero Net National Imbalance):** Suppose Enexis forecasts a $\Delta P = 10\text{ MW}$ demand overload (*afnamecongestie*) on Station `Moerdijk` (`MDK-a`) during hour $t$. Enexis needs a participant *inside* the `Moerdijk` feeding polygon to **reduce demand (or increase local generation)** by $\Delta P_{\text{in}} = +10\text{ MW}$ (selling energy back to the intraday market at ask price $\pi_{\text{in}}^{\text{sell}}$, say $€110/\text{MWh}$). Simultaneously, a market participant *outside* the congested zone (in an uncongested region) is willing to buy $\Delta P_{\text{out}} = -10\text{ MW}$ on ETPA or EPEX SPOT, but only bids $\pi_{\text{out}}^{\text{buy}} = €75/\text{MWh}$.
3. **Spread Financing via `IDCONS`:** In the regular intraday order book, these two orders cannot match because $\pi_{\text{in}}^{\text{sell}} > \pi_{\text{out}}^{\text{buy}}$. GOPACS steps in and pays the **Intraday Congestion Spread**:

   $$C_{\text{IDCONS}, t} = \left(\pi_{\text{in}, t}^{\text{sell}} - \pi_{\text{out}, t}^{\text{buy}}\right) \cdot \Delta P_t \cdot \Delta t \;\; [\text{EUR}]$$

   Because $\Delta P_{\text{in}, t} + \Delta P_{\text{out}, t} = +10\text{ MW} - 10\text{ MW} = 0\text{ MW}$, **national BRP (*Programma-verantwoordelijke*) balance neutrality is preserved 100%**, and GOPACS's TSO–DSO topology filter verifies that the counter-order $\Delta P_{\text{out}, t}$ does not lie in another congested TenneT or DSO zone.
4. **Transparency under Art. 9.8 *Systeemcode*:** Every month, Enexis publishes all dispatched GOPACS and CBC/CSC volumes and costs per station in its open dataset **`Afgeroepen congestievermogen`** ([Enexis Open Data](https://www.enexis.nl/over-ons/waar-staan-wij-voor/open-data)).

---

## 3.5 Graph-Level & Algorithmic Optimization

In both the *Investeringsplan 2026–2035* and *Jaarverslag 2025 / Halfjaarbericht 2026*, Enexis documents its **Flexibel Uitnutten Net (FUN)** and **Dynamisch Systeembeheer** programs—which unlocked **542 MW of additional capacity in 2025** (368 MW via reserve utilization + 174 MW via flexible contracts) and a further **219 MW in H1 2026** (118 MW via reserve utilization + 101 MW via flexible contracts, toward a $\ge 500\text{ MW}$ full-year 2026 target). Four graph-level and hardware-assisted algorithmic methods underpin this program:

### 3.5.1 Dynamic MS Topology Reconfiguration (*Netopeningen Optimalisatie* via MISOCP & Executable DistFlow Benchmark)

As established in Section 2.2.2, Enexis's MS-D rings are physically meshed ($G_{\text{phys}}$) but operated radially ($F_{\text{op}}$) via normally open switches (*netopeningen* $E_{\text{open}}$). Because industrial estates, commercial offices, residential heat-pump neighborhoods, and rural solar parks exhibit non-coincident diurnal peaks, a static placement of *netopeningen* often leaves Feeder A (or Station $s_1$, e.g., `Zwolle Hessenweg`) overloaded while an adjacent tied Feeder B (or Station $s_2$, e.g., `Zwolle Frankhuis`) has spare thermal headroom.

By equipping strategic MS ring-main units (*schakelstations*) with **Distribution Automation (DA / telecontrol)**, Enexis solves a **Multi-Period Topology Reconfiguration Mixed-Integer Second-Order Cone Program (MISOCP)** to dynamically shift *netopeningen* $\mathbf{z}_t \in \{0, 1\}^{|E_{\text{MS}}|}$:

$$\min_{\mathbf{z}_t, \mathbf{y}_t, P_{ij,t}, Q_{ij,t}, \ell_{ij,t}, v_{i,t}} \;\; \sum_{t \in \mathcal{T}} \left( w_1 \max_{s \in V_{\text{HS/MS}}} \left(\frac{S_{s, t}}{S_s^{\text{firm}}}\right)^2 + w_2 \sum_{(i,j) \in E_{\text{MS}}} R_{ij} \, \ell_{ij, t} + w_3 \|\mathbf{z}_t - \mathbf{z}_{t-1}\|_1 \right)$$

subject to:
1. **Second-Order Cone (SOC) Relaxed DistFlow Constraints:**
   $$\left\| \begin{matrix} 2 P_{ij, t} \\ 2 Q_{ij, t} \\ \ell_{ij, t} - v_{i, t} \end{matrix} \right\|_2 \le \ell_{ij, t} + v_{i, t}, \qquad P_{ij, t}^2 + Q_{ij, t}^2 \le z_{ij, t} \left(S_{ij}^{\max}\right)^2 \quad \forall (i,j) \in E_{\text{MS}}$$
2. **Big-M Voltage Drop Coupling Across Open/Closed Switches:**
   $$\left| v_{i, t} - v_{j, t} - 2\left(R_{ij} P_{ij, t} + X_{ij} Q_{ij, t}\right) + \left(R_{ij}^2 + X_{ij}^2\right) \ell_{ij, t} \right| \le M \left(1 - z_{ij, t}\right)$$
3. **Directed Radial Spanning Forest Constraints:** $\sum_{e \in E_{\text{MS}}} z_{e, t} = |V_{\text{MS}}| - |V_{\text{HS/MS}}|$, $y_{ij, t} + y_{ji, t} = z_{e, t}$, unique parent in-degree $\sum_i y_{ij, t} = 1$, and single-commodity root-connectivity flow constraints (Section 2.2.2), plus a switching-action budget $\|\mathbf{z}_t - \mathbf{z}_{t-1}\|_1 \le 2 K_{\max}$.

> [!TIP]
> **Executable Exact AC Radial DistFlow Reconfiguration Benchmark (`Zwolle Hessenweg [ZLH]` $\leftrightarrow$ `Zwolle Frankhuis [ZLF]`):** Implemented and verified in [`src/enexis_graph_topology_pipeline.py`](../src/enexis_graph_topology_pipeline.py#L289-L509), our 7-node, 6-edge $10\text{ kV}$ coupled MS ring benchmark (cyclomatic number $\nu(\hat{G}_{\text{phys}}) = 6 - 7 + 2 = 1$ *netopening*) solves exact Farivar–Low AC branch power flow across all 6 candidate switches, demonstrating that shifting the *netopening* from the static tie switch `E_TIE_4_5` to the global optimum `E_RING_2_3` transfers industrial nodes `N3_HESSENPOORT_W` and `N4_VOORST_TIE` ($3.4\text{ MW} + j 1.1\text{ MVAr}$) from `ZLH` to `ZLF` *(with single-node shift `E_RING_3_4` shown in parentheses)*:
> * **Station MVA Loading Balance:** `ZLH` drops from **$8.01\text{ MVA}$ to $4.25\text{ MVA}$** ($-46.9\%$; or **$5.88\text{ MVA}$** at `E_RING_3_4`), while `ZLF` rises from $1.16\text{ MVA}$ to **$4.80\text{ MVA}$** ($3.17\text{ MVA}$ at `E_RING_3_4`).
> * **Maximum Feeder Thermal Ampacity Utilization:** Eliminates the thermal overload on trunk feeder `E_ZLH_1`, dropping peak cable current loading from **$112.8\%$ to $67.5\%$** ($-45.3\text{ percentage points}$; or **$82.9\%$** at `E_RING_3_4`).
> * **Resistive $I^2 R$ Line Losses & Voltage Profile:** Total ring $I^2 R$ loss falls by **$-53.4\%$** (from **$204.0\text{ kW}$ to $95.0\text{ kW}$**; or **$104.2\text{ kW}$** at `E_RING_3_4`), while minimum nodal voltage improves from **$0.9586\text{ p.u.}$ to $0.9813\text{ p.u.}$** ($0.9780\text{ p.u.}$ at `E_RING_3_4`).

### 3.5.2 Two-Time-Constant IEC 60076-7 Dynamic Transformer Rating (DTR) & the $N-1$ "Spitsstrook" AMvB (~1,300 MW Unlocked)

1. **Two-Time-Constant IEC 60076-7 Dynamic Thermal Rating (DTR) & Insulation Aging Model:**
   Power transformers (`HS_MS_station` 100 MVA units) and underground XLPE cables (`MS_verbinding`) exhibit distinct thermal time constants: a slow **top-oil time constant** ($\tau_{\text{oil}} \approx 120–240\text{ min}$) and a fast **winding-to-oil hot-spot gradient time constant** ($\tau_{\text{w}} \approx 4–10\text{ min}$). Under **IEC 60076-7**, the coupled differential equations governing top-oil temperature $\theta_{\text{oil}}(t)$, winding hot-spot gradient $\Delta\theta_{\text{hs}}(t)$, total hot-spot temperature $\theta_{\text{hs}}(t)$, and relative thermal insulation aging rate $V_{\text{aging}}(t)$ (for thermally upgraded paper with reference $110^\circ\text{C}$) are:

   $$\begin{aligned}
   \tau_{\text{oil}} \frac{d\theta_{\text{oil}}(t)}{dt} &= \Delta \theta_{\text{oil, R}} \left( \frac{K(t)^2 R_{\text{loss}} + 1}{R_{\text{loss}} + 1} \right)^n - \left(\theta_{\text{oil}}(t) - \theta_{\text{amb}}(t)\right) \\
   \tau_{\text{w}} \frac{d\Delta\theta_{\text{hs}}(t)}{dt} &= \Delta\theta_{\text{hs, R}} \, K(t)^{2m} - \Delta\theta_{\text{hs}}(t), \qquad \theta_{\text{hs}}(t) = \theta_{\text{oil}}(t) + \Delta\theta_{\text{hs}}(t) \le \theta_{\text{hs}}^{\max} \\
   V_{\text{aging}}(t) &= \exp\!\left( \frac{15000}{383} - \frac{15000}{\theta_{\text{hs}}(t) + 273} \right), \qquad \frac{1}{T} \int_0^T V_{\text{aging}}(t)\,dt \le 1.0
   \end{aligned}$$

   where $K(t) = S(t) / S_{\text{nom}}$ is the per-unit loading factor, $R_{\text{loss}}$ is the ratio of load losses to no-load losses at rated current, and $n, m \in [0.8, 1.0]$ are cooling-mode exponents (ONAN/ONAF). During cold Dutch winter evenings ($\theta_{\text{amb}} \le 5^\circ\text{C}$) and cyclic 2–4 hour peaks, Enexis safely operates transformers and *dubbelrail/duplex* MS switchgear at **$K(t) = 1.15 - 1.30$ (115%–130% of nameplate MVA)** while keeping cumulative insulation loss-of-life below unity.
2. **AMvB *Vrijstelling enkelvoudige storingsreserve ("Spitsstrook")* & FUN Program (`IP 2026 Section 3.2.1, p. 23`):**
   Historically, the statutory $N-1$ security rule required keeping one HS/MS transformer in reserve so that a single fault would cause zero interruption. Under the **AMvB *vrijstelling enkelvoudige storingsreserve*** (the regulatory "spitsstrook" / rush-hour lane exemption detailed in **Section 3.2.1, p. 23** of *Investeringsplan 2026–2035*), Enexis is permitted to connect renewable generation (*opwek*) onto the reserve HS/MS transformer capacity provided automatic fault disconnection is installed—unlocking **approximately 1,300 MW of extra feed-in capacity** across Enexis territory, complementing the **368 MW (2025) + 118 MW (H1 2026)** unlocked via the **FUN (*Flexibel Uitnutten Net*)** program.

### 3.5.3 On-Load Tap Changers (OLTC / *Regelbare Distributietransformatoren*)

In rural MS-D and LS feeders with high solar PV penetration, reverse active power flow ($P < 0$) across resistive cables ($R/X \approx 1.5 - 3.0$ on underground MS/LS cables) drives nodal voltage rise:

$$\Delta V_j \approx \frac{-R_{ij} |P_{\text{PV}}| + X_{ij} Q_{\text{PV}}}{V_{\text{nom}}}$$

Enexis resolves this voltage bottleneck by deploying **On-Load Tap Changers (OLTCs / *belaste tapschakelaars*)** on HS/MS transformers, $20/10\text{ kV}$ *regeltransformatoren*, and **smart voltage-regulated MS/LS distribution transformers (*regelbare distributietransformatoren*)**, dynamically shifting the transformer turns ratio $a_t \in [0.90, 1.10]$ in real time.

### 3.5.4 Optimal Siting of Grid-Scale BESS via Directional PTDF & Impedance Betweenness Centrality

To maximize the congestion-relief impact of **Category 1 *Congestieverzachter* BESS** installations, candidate graph nodes $v \in V_{\text{MS}}$ are ranked using two complementary topological sensitivity metrics:
1. **Electrical Impedance Betweenness Centrality ($C_B^{\text{elec}}(v)$):**
   $$C_B^{\text{elec}}(v) = \sum_{s \in V_{\text{HS/MS}}} \sum_{d \in V_{\text{GV}} \cup V_{\text{MS/LS}}} \frac{\sigma_{sd}^{\text{elec}}(v)}{\sigma_{sd}^{\text{elec}}}$$
2. **Directional Congestion Relief Sensitivity via Power Transfer Distribution Factors ($\text{PTDF}_{e, v}$):**
   Let $P_{e, t}^0$ denote the baseline active power flow on congested branch/transformer $e \in E_{\text{cong}}$ (oriented from root substation toward downstream feeders so that $P_{e,t}^0 > 0$ during winter demand congestion and $P_{e,t}^0 < 0$ during summer solar feed-in congestion), and let $\text{PTDF}_{e, v} = \partial P_e / \partial p_v^{\text{inj}}$ denote the sensitivity of branch flow $P_e$ to a net active power injection at node $v$. Because a BESS **discharges** ($p_{v,t}^{\text{inj}} > 0$) during winter demand peaks ($t \in \mathcal{T}_{\text{winter}}$) and **charges** ($p_{v,t}^{\text{inj}} < 0$) during summer solar peaks ($t \in \mathcal{T}_{\text{summer}}$), the directional overload reduction on branch $e$ requires $\text{sgn}(P_{e,t}^0)\,\text{PTDF}_{e,v} < 0$ (i.e., node $v$ sits electrically downstream of congested element $e$):

   $$v^* = \arg\max_{v \in V_{\text{MS}}} \sum_{e \in E_{\text{cong}}} \left( \sum_{t \in \mathcal{T}_{\text{winter}}} \lambda_{e, t}^{\text{afname}} \max\!\left(0, \; -\text{sgn}(P_{e, t}^0)\,\text{PTDF}_{e, v}\right) + \sum_{t \in \mathcal{T}_{\text{summer}}} \lambda_{e, t}^{\text{opwek}} \max\!\left(0, \; \text{sgn}(P_{e, t}^0)\,\text{PTDF}_{e, v}\right) \right)$$

---

## 3.6 Regulatory Prioritization (*Maatschappelijk Prioriteren*, *Energiewet 2026* & Provincial *pMIEK* / ROBAM)

When transport capacity becomes available on a congested Enexis station (through physical upgrades, FUN reserve releases, or the 19 October 2026 reallocation of **195 MW** across 101 HS/MS stations), allocation is governed by two complementary regulatory instruments: **ACM Queue Prioritization (*Maatschappelijk Prioriteren*)** for allocating transport capacity to waiting customers, and **Provincial *pMIEK* + Enexis ROBAM/EENS** for prioritizing the construction order of physical grid expansion projects.

### 3.6.1 Legal Evolution: From the 2024 ACM Framework (`ACM/UIT/605893`) to the CBb Annulment (`ECLI:NL:CBB:2025:145`) and the Repaired 2025 Decision (`ACM/UIT/652233`)

1. **Original 2024 Prioritization Decision (`ACM/23/182341` / `ACM/UIT/605893`, *Stcrt. 2024, 12928*, effective 1 October 2024):** Replaced strict *first-come, first-served* (FCFS) queue allocation with three societal priority categories.
2. **Annulment by the Trade and Industry Appeals Tribunal (CBb) on 11 March 2025 (`ECLI:NL:CBB:2025:145`):** Following appeals by commercial and industrial associations (Cases `CBb 24/465`, `24/466`, `24/468`, `24/479–24/488`; [`uitspraken.rechtspraak.nl/details?id=ECLI:NL:CBB:2025:145`](https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:CBB:2025:145)), the CBb confirmed that the ACM holds statutory authority to depart from FCFS in congestion zones, but annulled the 2024 decision due to insufficient empirical and legal substantiation regarding the inclusion/exclusion of specific economic sectors. To prevent operational chaos on DSO queues, the CBb maintained the 2024 rules provisionally until **1 January 2026**.
3. **Repaired 2025 Decision (*Codebesluit prioriteringsruimte transportverzoeken 2025*, `ACM/25/194782` / `ACM/UIT/652233`, *Stcrt. 2025, 42323* + Rectification *Stcrt. 2025, 42474*, effective 31 December 2025 ahead of the *Energiewet* on 1 January 2026):** Re-established the legally fortified three-tier priority hierarchy ([ACM Publication](https://www.acm.nl/nl/publicaties/codebesluit-prioriteringsruimte-transportverzoeken-2025); [Enexis Implementation Portal](https://www.enexis.nl/zakelijk/netcapaciteit/transportcapaciteit/maatschappelijk-prioriteren)):
   * **Category 1 — *Congestieverzachters* (Grid-Relievers):** Installations (such as grid-scale BESS, power-to-heat boilers, or flexible loads) that demonstrably create net positive transport room for other users on the congested station. Must provide **$\ge 1\text{ MW}$** of controllable capacity, be 100% callable by Enexis, and execute a binding congestion contract (CSC/CBC).
   * **Category 2 — *Veiligheid* (Security & Emergency Functions):** Acute healthcare (hospitals), public drinking water supply, water boards (*waterschappen* pumping stations), national defense (*Defensie* barracks/airbases), police, fire brigades, and penitentiary institutions.
   * **Category 3 — *Basisbehoeften* (Basic Societal Needs):** Residential housing construction (*woningbouw*), primary and secondary education (*scholen*), collective district heating networks (*warmtenetten*), and municipal waste/sewage infrastructure.
4. **Enexis "Eerder Aanvragen" (10-Year Advance Municipal Reservation, Launched 1 October 2026):** Because housing developments and schools previously applied for grid connections only months before completion—landing at the back of multi-year industrial queues—Enexis launched the **Eerder aanvragen** mechanism on **1 October 2026** ([`enexis.nl/partners/onze-partners/provincies-en-gemeenten/maatschappelijk-prioriteren/eerder-aanvragen`](https://www.enexis.nl/partners/onze-partners/provincies-en-gemeenten/maatschappelijk-prioriteren/eerder-aanvragen)), enabling municipalities and housing developers to submit binding transport capacity requests for Category 3 housing and schools **up to 10 years in advance**.

### 3.6.2 Provincial *pMIEK* & Enexis ROBAM / EENS Investment Prioritization (`Bijlage 10.14`, pp. 159–165)

Whereas ACM *Maatschappelijk Prioriteren* ranks customer applications in the queue, **Bijlage 10.14 (pp. 159–165)** of *Investeringsplan 2026–2035* details how Enexis allocates scarce engineering, land, and contractor execution capacity across four ordered portfolio streams using its **ROBAM (Risk & Opportunity Based Asset Management)** matrix and **Expected Energy Not Served (*EENS*, valued at €0.50 per customer-minute)**:
1. **Priority Stream 1 — Risk-Driven Replacements (*Risicogestuurde vervangingen*):** Safety, environmental compliance, and end-of-life asset replacement to prevent acute grid failures.
2. **Priority Stream 2 — Autonomous Growth & Winter-Peak Safety (*Autonome groei*):** Preventing physical overload on existing connections and the 27 critical winter-peak locations.
3. **Priority Stream 3 — Provincial *pMIEK* Projects (*Provinciaal Meerjarenprogramma Infrastructuur Energie en Klimaat*):** Projects formally prioritized by the five provincial governments (Groningen, Drenthe, Overijssel, Noord-Brabant *pMIEK 2.0*, and Limburg) for housing, energy hubs, and CES 3.0 industrial decarbonization (e.g., *Station Graetheide* for Chemelot, *Station Moerdijk* and *Project Beethoven / Brainport* in Brabant, *Eemshaven Oostpolderweg* in Groningen, *Wijster / Emmen* in Drenthe, and *Zwolle Berkummerbroekweg / Almelo* in Overijssel).
4. **Priority Stream 4 — Regular Grid Expansion & Outsourcing (*Netuitbreiding & Uitbesteding*, N&U):** Ranked by EENS (€0.50/customer-minute) and unlocked MW per scarce technician hour.

---

## 3.7 Round 3 Techno-Economic, Upstream, Power-Electronics & Multi-Carrier Synthesis (October 2026 Evidence Expansion)

Because **115 of Enexis's 119 primary HS/MS assessment records (96.6%)** face upstream TenneT `Fase 2 met CM` demand constraints (`Bijlage 10.4`), **430 of 888 residential neighborhoods (48.4%)** cannot be physically excavated in 2026–2028 due to technician scarcity (`Tabel 6.1–6.2`, p. 52), and heavy logistics plus industrial process heat threaten sharp new evening/winter peaks, a third-round deep dive across Enexis, TenneT, ACM, RVO, TNO, ElaadNL, TU Delft, and Gasunie/Hynetwork primary filings (`SOL-09..12`, `TRL-09..12`, `RND-06..09`, `AUD-37..48`) identifies **seven high-leverage structural, hardware, financial, and multi-carrier levers**:

### 3.7.1 Upstream TenneT Relief (`9.1 GW TDTR`, `MaxLimit` & Category-1 BESS) + `GOTORK` Hoarded-Capacity Reclamation

1. **Upstream TenneT `TDTR` (`ATR85`), `MaxLimit` Thermal Recalibration & `Sequoia` Category-1 BESS (`SOL-11`, `AUD-37`, `AUD-38`):**
   * **9.1 GW Off-Peak HV Headroom (`TDTR`):** TenneT's national time-block analysis identified **9.1 GW** of off-peak HV transport room available during **$\ge 85\%$ of hours/year ($7,446\text{ h/yr}$)** under `ACM/UIT/619367` (`kW gecontracteerd = €0`, yielding a **50%–65% effective HV transport tariff reduction** via monthly actual `kW max` billing).
   * **`MaxLimit` (+10%–20%) & Dynamic Line Rating (+30%):** Recalibrating seasonal conductor thermal limits across 113–1,200 HV circuits (`MaxLimit`) and deploying ambient-aware DLR unlocked **966 MW** of HV feed-in capacity across Noord-Brabant and Limburg on **14 April 2026** ([Enexis Release](https://www.enexis.nl/nieuws/2026/04/bijna-1000-megawatt-transportcapaciteit-vrijgegeven)), **200 MW** immediate demand room (**80 MW** allocated directly to Enexis + **>605 MW** flex pipeline) in West-Brabant, **130 MW** in Limburg, **236 MW** immediate + **350 MW** (2027) in Groningen/Drenthe, and **118 MW** off-peak room in West-Overijssel.
   * **First Dutch ACM Category-1 *Congestieverzachter* BESS (`Project Sequoia`, Oosterhout):** On **12 June 2026**, Giga Storage's **200 MW / 800 MWh** 4-hour battery in Oosterhout (coupled to TenneT's **150 kV Geertruidenberg** pocket—Enexis's #2 flexibility bottleneck at `66,976 MWh` in 2026 $\rightarrow$ `80,695 MWh` in 2030) became the first asset in the Netherlands granted priority queue access under `ACM/UIT/652233` via a dual **TDTR (85%) + CSC** contract ([NP RES Case Study](https://www.regionale-energiestrategie.nl/praktijkverhalen/3284828.aspx?t=Batterij-in-Oosterhout-krijgt-eerste-contract-als-congestieverzachter-in-Nederland)).
   * **LAN Autumn 2026 Macro Stabilization (`Kamerstuk 29 023, nr. 735`, 5 Oct 2026, `AUD-39`):** Across all Dutch grid operators (cutoff 30 June 2026), contracted flexible capacity reached **4.4 GW**, honoring **1,699 queue requests in H1 2026** and stabilizing the national *Afname* queue at **15,498 requests (9.986 GW vs. 9.305 GW end-2025)**.
2. **Eliminating *Spookcongestie* via ACM `GOTORK` (`ACM/UIT/612014`) & Operational Enexis Products (`SOL-09`, `SOL-10`, `AUD-40`):**
   * Under *Netcode elektriciteit* Art. 7.13 (*Use-It-Or-Lose-It*, [`ACM/UIT/612014`](https://www.acm.nl/nl/publicaties/codebesluit-niet-gebruikte-transportrechten-gotork)), DSOs may reclaim firm `GTV` unused by **$>50\%$ and $\ge 1\text{ MW}$** over 12 rolling months on congested MS/HS stations after a 2-month substantiation window. In Enexis's 2025 operational pilot ([Jaarverslag 2025 — Dynamisch systeembeheer](https://publicaties.enexis.nl/jaarverslag/jaarverslag-2025/verslag/dynamisch-systeembeheer)), approaching **14 *grootverbruikers*** scaled back 6 hoarded contracts and reclaimed **$>26,000\text{ kW}$ ($>26\text{ MW}$)** of zero-CAPEX firm headroom.
   * Simultaneously, Enexis's **`ZonBalans`** ($\le 1,750\text{ kVA}$ queued commercial PV exporting up to **70%** of annual yield outside $W/\text{m}^2$ irradiance peaks), **`Congestieneutrale batterij`** ($>1\text{ MW}$ BESS paired with mandatory CSC), and mandatory **Realtime Interface (`RTI`)** DMS curtailment for $>1\text{ MW}$ *Opwek* bypass multi-year queues safely ([Enexis ZonBalans](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/zonbalans)).

### 3.7.2 Industrialized Execution, Prefab *Transportverdeelstations* (`10` $\rightarrow$ `120/yr`) & Digitized Substations (`TRL-09`, `TRL-10`)

To close its **€514 million** 2026–2028 *maakbaarheidsgat* (`Tabel 4.1`, p. 33), Enexis has industrialized civil and electromechanical delivery ([Enexis Groep Prefab Release](https://www.enexisgroep.nl/nieuws/nieuwe-bouwmethode-enexis-zorgt-voor-grote-versnelling-in-bouwtijd-van-transportverdeelstations/)):
* **10x–12x Scaling of Prefab *Transportverdeelstations*:** Standardized modular MV transport stations scale output from **10/year to 100–120/year** (**800 stations in 8 years**, cutting per-station build time by **12 months**).
* ***"Grijze Weide"* Pre-Built Greenfield Substations & Plug-In MV Connectors:** Building new substations *outside the fence* of live yards before cut-over—demonstrated at **Station Kelpen-Oler** (`85 MVA` $\rightarrow$ `200 MVA`)—eliminates live-bay outage bottlenecks, while DSO-challenge winner **Prysmian's flexible plug-in MV connector** cuts `E-ruimte` medium-voltage termination labor by **50% (2 days $\rightarrow$ 1 day)**. Combined with **€8.5B+ in 8–12 year contractor alliances**, a **2,700 transformers/yr** supply framework, and the **9,000 $\text{m}^2$ Best refurbishment hub**, Enexis **more than doubled H1 2026 HS/MS capacity additions to 1,150 MVA** (vs. 520 MVA in H1 2025, **+121%**).
* **>30,000 Digitized `E-ruimtes` & Mobile MV Frost-Peak Batteries:** Equipping **>30,000 of ~39,150 MS/LS transformer houses** with live telemetry allowed Enexis in Groningen (2025) to lift blanket HV station congestion and isolate scarcity strictly to overloaded `MS-T` sections, while **4 containerized mobile MV batteries (`1,272 kVA / 1,688 kWh`) in Oudleusen** shave $\le 2^\circ\text{C}$ winter frost peaks on `Station Ommen Dante` (`OMD-a`, [Enexis Oudleusen BESS](https://www.enexisgroep.nl/nieuws/enexis-plaatst-mobiele-batterij-in-oudleusen-om-winterse-stroompieken-op-te-vangen/)).

### 3.7.3 Active LV & MV Power Electronics: On-Load `RDT` + Phase Balancing & `Soft Open Points` (`RND-07`, `RND-08`)

1. **LV Voltage-Constrained Feeders — On-Load *Regelbare Distributietransformatoren* (`RDT`) + 4-Leg Active Phase Balancers (`RND-07`):**
   On rural and suburban $400\text{ V}$ underground feeders ($L > 350\text{ m}$) across Enexis's **430 deferred *Buurtaanpak* neighborhoods**, statutory **EN 50160** voltage limits ($230\text{ V} \pm 10\% = [207\text{ V}, 253\text{ V}]$) bind at just **45%–65% of cable thermal ampacity**, compounded by single-phase EV/HP/PV neutral-point displacement $\Delta \underline{V}_N$:
   $$\Delta \underline{V}_N = \underline{Z}_N \left(\underline{I}_a + \underline{I}_b + \underline{I}_c\right), \qquad V_{p,\text{end}}(t) = \frac{V_{\text{MS}}(t)}{a_{\text{RDT}}(t)} - \Delta V_p(t) - \Delta V_N(t) \in [0.90, 1.10]\text{ p.u.}$$
   Replacing fixed-tap MS/LS transformers inside existing `E-ruimtes` with vacuum-switched on-load **RDTs** ($a_{\text{RDT}}(t) \in [0.90, 1.10]$ in 9 steps, $\sim 15$ tap operations/day; [Phase to Phase RDT](https://www.phasetophase.nl/kennis-over-netten/ontwerpen-en-bedrijfsvoering/regelbare-distributietrafo/)) decouples LV street voltage from upstream $10/20\text{ kV}$ drops, unlocking **+40% to +90% PV *Opwek*** and **+35% to +75% EV/HP *Afname*** hosting capacity. Pairing the RDT with a pole/cabinet **4-leg SiC active phase balancer** ($\underline{I}_a + \underline{I}_b + \underline{I}_c \rightarrow 0$) cuts neutral losses $I_N^2 R_N$ by **60%–85%** and boosts combined LV hosting capacity by **+75% to +120%** at **15%–30% of cable-replacement CAPEX with zero street excavation**—aligning with **TNO's February 2026 national study (`TNO-2025-R11978`) quantifying €4.5B to €24.5B in avoided Dutch grid CAPEX through 2040** ([TNO-2026-18185](https://publications.tno.nl/publication/34646828/8KUunOcm/TNO-2026-18185.pdf)).
2. **MV `Soft Open Points` (`SOP`) & `NPR 9090` Bipolar $\pm 350/700\text{ V}$ DC Microgrids (`RND-08`):**
   Mechanical *netopening* reconfiguration (Section 3.5.1) cannot permanently parallel two HS/MS substations fed by different TenneT $110/150\text{ kV}$ pockets with distinct voltage phase angles ($\delta_A \neq \delta_B$) without inducing uncontrolled circulating currents and doubling short-circuit levels $I_k''$. Replacing a strategic *netopening* with a **1–5 MVA back-to-back Silicon-Carbide (SiC) Voltage Source Converter (`SOP`)** introduces three continuous control degrees of freedom $(P_{\text{SOP},t}, Q_{\text{SOP},A,t}, Q_{\text{SOP},B,t})$ subject to dual converter apparent-power cones:
   $$\sqrt{P_{\text{SOP},A,t}^2 + Q_{\text{SOP},A,t}^2} \le S_{\text{SOP}}^{\max}, \qquad \sqrt{P_{\text{SOP},B,t}^2 + Q_{\text{SOP},B,t}^2} \le S_{\text{SOP}}^{\max}, \qquad P_{\text{SOP},A,t} + P_{\text{SOP},B,t} + P_{\text{loss},t}^{\text{SOP}} = 0$$
   An SOP rated at just **10%–20% of feeder MVA** unlocks **+30% to +70% feeder MVA hosting capacity**, cuts $I^2 R$ losses by **15%–35%**, provides independent dual-bus STATCOM voltage support, and blocks fault currents within **$<2\text{ ms}$**. On business parks and public lighting corridors, **NEN `NPR 9090` bipolar $\pm 350/700\text{ V}$ DC microgrids** ([TU Delft The Green Village](https://thegreenvillage.tudelftcampus.nl/projecten/dc-opportunities)) couple rooftop PV, BESS, and EV/MCS chargers directly on DC, eliminating **8%–10% AC-DC-AC conversion losses**.

### 3.7.4 Multi-Carrier Bivalent Peak-Shaving (`Groengas` & `Hynetwork`), Heavy E-Logistics (`CEH`) & 2026 Subsidies/Tariffs (`SOL-12`, `TRL-11`, `TRL-12`, `RND-06`, `RND-09`)

1. **Bivalent Hybrid Electrification Backed by Enexis `Groengasboosters` (`139 Mm³/yr`) & Gasunie `Hynetwork`:**
   For industrial process steam/drying (`+585 MW` on Enexis MS Primary clusters) and residential space heating, thermal load duration curves $Q_{\text{th}}(\tau)$ exhibit a steep cold-weather peak during only $\tau_{\text{tail}} \approx 150–400\text{ h/yr}$ ($\theta_{\text{amb}} \le 2^\circ\text{C}$). Sizing an electric heat pump or e-boiler to **bivalent share $\beta_P = P_{\text{elec}}^{\text{biv}} / P_{\text{elec}}^{\text{mono}} \in [0.25, 0.45]$** paired with `TDTR` ($\ge 85\%$ firm hours) and green-gas/hydrogen peaking boilers yields:
   $$\eta_{\text{energy}}(\beta_P) = \frac{\int_0^{8760} \min\!\left(Q_{\text{th}}(\tau), \; \text{COP}(\tau)\,\beta_P P_{\text{elec}}^{\text{mono}}\right) d\tau}{\int_0^{8760} Q_{\text{th}}(\tau)\,d\tau} \approx 0.85 - 0.95 \quad \text{while} \quad \Delta\text{GTV}_{\text{saved}} = (1 - \beta_P) P_{\text{elec}}^{\text{mono}} = \mathbf{55\% - 80\%}$$
   Empirically, Enexis's **`DACS-HW` pilot in Dalen (Drenthe)** (steering 100 Intergas hybrid heat pumps across ~40% of a neighborhood with TU/e) achieved a **10%–25% evening LV peak reduction with zero comfort loss** (`TRL-11`), while Enexis's regional gas grid already injected **139 million $\text{m}^3$ of biomethane in 2025 (41.4% of the Netherlands' 336 $\text{Mm}^3$ total $\approx 1.36\text{ TWh}_{\text{th}}/\text{yr}$)**, reinforced by containerized **`Groengasboosters`** at *Eursinge/Wijster*, *Tilburg*, and *Mill* (~2 $\text{Mm}^3/\text{yr}$ saved each toward ~20 boosters by 2030; [Enexis Groengasbooster](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/groen-gas-booster)) alongside Gasunie's **`HyStock` Zuidwending salt caverns (~960 GWh)** and **`Waterstofnetwerk Limburg`** (`Ravenstein–Venlo–Chemelot` cNRD published Oct 2026; [Hynetwork Limburg](https://www.hynetwork.nl/kennisbank/artikel/volgende-stap-waterstofnetwerk-limburg-onderzoeksplan-ter-inzage)).
2. **Heavy-Duty E-Logistics *Charging Energy Hubs* (`CEH`, `RND-09`, `AUD-44`):**
   **ElaadNL** telemetry (Nov 2025 & **28 Jan 2026**, [ElaadNL CEH Report](https://elaad.nl/onderzoek-combineren-van-logistieke-laadvraag-met-lokale-opwek-en-opslag-heeft-potentie/)) demonstrates that unsteered battery-electric freight trucks returning to depots create a severe **16:00–19:00 demand spike** directly atop winter residential congestion, with **75% of 2050 truck charging (`17–20 TWh/yr`)** concentrated on *bedrijventerreinen* (such as *Venlo Trade Port Noord*, *Hessenpoort Zwolle*, *Acht/Brainport*, *Tilburg Vossenberg/Katsbogten*, and *XL Businesspark Almelo*). Orchestrating depot `CCS`/`MCS` chargers behind a `GTO` envelope $\text{GTV}_{\text{CEH}}$ with local PV/wind, SPRILA-co-financed BESS, and `00:00–06:00 Blokstroom` (`TBTR`) overnight charging cuts **peak-hour grid loading by nearly 60% (`57%` peak shift, `+55%` local renewable self-consumption)** across **~500 prime Dutch business parks**.
3. **2026 RVO Subsidies (`Flex-e`, `EHUB`, `SPRILA`) & ACM October 2026 Time-Differentiated Tariffs (`SOL-12`, `RND-06`, `AUD-41`, `AUD-42`):**
   * **RVO Co-Financing (`SOL-12`):** **`Flex-e`** (*Stcrt. 2026, 25389*, **€28.98M** 2026 budget; 40% hardware grant up to €300k for BTM BESS, EMS, and thermal buffers, **220% subscribed at €35.48M by 15 Oct 2026**; [RVO Flex-e](https://www.rvo.nl/subsidies-financiering/flex-e)), **`EHUB`** (opened **1 Oct 2026**, **€9.6M** for 70% GTO hub engineering grants alongside the **€166M *Stimuleringsprogramma Energiehubs***), and **`SPRILA 2026`** (**€122.5M**, including **€45M** for commercial EV/e-truck depot buffer batteries).
   * **ACM Draft Time-Differentiated Network Tariffs (Published 8 Oct 2026, `RND-06`):** Replacing flat residential `capaciteitstarief` fees (`ACM/24/193312` for 2029: ~1/3 fixed + ~2/3 volume/ToU $€/\text{kWh}$ with a **17:00–22:00** winter peak) and time-blind `kW max` industrial charges (`ACM/UIT/674739` for 2028) is projected by ACM/Berenschot & CE Delft (`240472`) to shave **~10% off household evening peaks (~1.0 GW nationally)**—freeing distribution capacity for **~700,000 additional homes** while lowering bills for ~60% of households, provided randomized EMS start-time dithering prevents a synchronized `22:00` rebound spike ([ACM ToU Proposal](https://www.acm.nl/nl/publicaties/acm-publiceert-voorstel-voor-tijdsafhankelijke-nettarieven-voor-huishoudens-die-ruimte-op-het-elektriciteitsnet-moeten-vergroten)).

#### Table 3.3: Executive Cross-Walk of Round 3 Additions (`SOL-09..12`, `TRL-09..12`, `RND-06..09`)
| ID & Tier | Intervention / Innovation | Quantified MW / % / EUR Relief | Primary Bottleneck Targeted |
| :--- | :--- | :--- | :--- |
| **`SOL-09`** *(Deployed)* | **ACM `GOTORK` UIOLI Reclamation** (`ACM/UIT/612014`) | **$>26,000\text{ kW}$ ($>26\text{ MW}$)** reclaimed from 6 of 14 firms in Enexis 2025 pilot | Hoarded *Grootverbruik* `GTV` (*spookcongestie*) |
| **`SOL-10`** *(Deployed)* | **`ZonBalans`, `Congestieneutrale Batterij` & `RTI`** | Up to **70%** annual PV export for queued $\le 1,750\text{ kVA}$; zero peak-worsening $>1\text{ MW}$ BESS | Commercial *Opwek* & BESS connection waitlists |
| **`SOL-11`** *(Deployed)* | **TenneT `9.1 GW TDTR`, `MaxLimit` & `Sequoia` BESS** | **966 MW** Brabant/Limburg + **200 MW** W-Brabant + **236+350 MW** North + **200 MW/800 MWh** Cat-1 BESS | **115/119** TenneT `Fase 2 met CM` upstream stations |
| **`SOL-12`** *(Deployed)* | **RVO `Flex-e` (€28.98M), `EHUB` (€9.6M/€166M) & `SPRILA`** | **40%** BTM flex grant (**220%** subscribed at €35.48M); **70%** GTO study grant; **€45M** depot BESS | Customer & GTO hub CAPEX hurdle |
| **`TRL-09`** *(Pilot)* | **Prefab `Transportverdeelstations`, `Grijze Weide` & Prysmian** | **10 $\rightarrow$ 120 stations/yr** (-12 mo); **-50%** MV hookup time; **1,150 MVA** H1 '26 (+121%) | €514M *maakbaarheidsgat* & technician shortage |
| **`TRL-10`** *(Pilot)* | **Oudleusen Mobile MV BESS & >30k Digitized `E-ruimtes`** | **1.27 MVA / 1.69 MWh** frost-peak shaving (`Ommen Dante`); >30,000 telemetered `E-ruimtes` | Winter frost peaks & unmonitored MS/LS stations |
| **`TRL-11`** *(Pilot)* | **`DACS-HW` Dalen (100 Hybrid HPs) & `Joule4Joule`** | **-10% to -25%** evening LV electricity peak with zero comfort loss; 4 district storage pilots | Winter LV heating peaks & summer PV backfeed |
| **`TRL-12`** *(Pilot)* | **`Groengasboosters` (`139 Mm³/yr`) & Smart `DBS`** | **~2 $\text{Mm}^3/\text{yr}$** (~20 $\text{GWh}_{\text{th}}$) per booster; **41.4%** of NL green gas on Enexis grid | Biomethane curtailment & winter hybrid backup |
| **`RND-06`** *(R&D Lead)* | **ACM ToU Grid Tariffs (GV 2028 / KV 2029) + Anti-Rebound** | **~10% (~1.0 GW)** household peak cut (**~700,000 homes** unlocked) + **~5%** GV shift | Coincident 17:00–22:00 winter peaks |
| **`RND-07`** *(R&D Lead)* | **On-Load `RDT` (LV OLTC) + 4-Leg Active Phase Balancers** | **+75% to +120%** LV hosting capacity at **15%–30% CAPEX**, zero excavation (€4.5B–24.5B TNO) | **430** deferred *Buurtaanpak* neighborhoods |
| **`RND-08`** *(R&D Lead)* | **MV SiC `Soft Open Points` & `NPR 9090` $\pm 350/700\text{ V}$ DC** | **+30% to +70%** MV feeder MVA, **-15% to -35%** $I^2 R$ loss, $<2\text{ ms}$ fault block, **-8–10%** DC loss | Asynchronous HS/MS ties & industrial DC parks |
| **`RND-09`** *(R&D Lead)* | **Bivalent Hybrid Sizing & E-Truck `Charging Energy Hubs`** | **-55% to -80%** industrial heat `GTV`; **~60%** peak-hour grid cut across **~500** logistics hubs | `+880 MW` (`+785` MS + `+95` `RENDO`) & e-truck spikes |

---

## 3.8 National `7`-Operator × `12`-Province Forensic Synthesis, Eight Empirical Laws & `v2.2.0` Canonical Precision

To situate Enexis Netbeheer within the complete Dutch electricity system and verify every spatial, mathematical, and regulatory assumption at journal-grade precision, all **`462,940` Dutch 6-digit postcodes (`PC6`)**, **`602` regional DSO feeding areas**, **`271` TenneT HV stations**, **`2,038` OpenStreetMap physical HV/MS substations**, and **`342` CBS municipalities** (`CBS 85005NED`, `85523NED`, `86266NED`, `85237NED`) were cross-examined in `v2.2.0`:

### 3.8.1 National `4`-Quadrant Lock Topology (`462,940` PC6 Postcodes across `7` Operators)
1. **National Demand (*Afname*) & Feed-In (*Opwek*) Saturation (October 2026 Census):** Across all `462,940` Dutch PC6 postcodes, effective scarcity ($\max(\text{DSO}, \text{TenneT}) \ge 2$) locks **`93.96%` (`434,989` PC6) for *Afname*** and **`72.14%` (`333,960` PC6) for *Opwek***. Crucially, **`47.30%` (`218,981` PC6)** of the Netherlands sits in a **Double Lock (`TSO + DSO`)** for *Afname*—requiring *both* TenneT `110/150/380 kV` upgrades and local DSO `HS/MS` reinforcement before firm capacity clears—alongside **`32.61%` (`150,974` PC6) TSO-Only Lock**, **`14.05%` (`65,034` PC6) Pure DSO Lock**, and **`6.04%` (`27,951` PC6) Open/Yellow**.
2. **All Seven Dutch Grid Operators Compared (`TenneT` + `6` RNBs):**
   * **Big-3 RNBs:** **Liander** (`177,624` PC6 = `38.37%` NL; `97.95%` eff. *Afname* lock; `FGU` dynamic `MVAr` voltage-collapse risk & `87.0%` pure-DSO *Afname* lock in Friesland where TenneT HV is `Code 1 Geel`), **Enexis** (`159,640` PC6 = `34.48%` NL; `81.70%` live eff. *Afname* lock after Oct-2026 Northern TenneT `Code 1` unmasking, and **`98.61%` eff. *Opwek* lock**—highest of the Big-3), and **Stedin** (`117,134` PC6 = `25.30%` NL; **`98.69%` eff. *Afname* lock** including the 1 July 2026 Greater Utrecht *kleinverbruik* pause, vs. `34.10%` *Opwek* lock; note Stedin omits MW capacity fields on `84.4%` of `voedingsgebieden.csv` rows and `38` `1-PC6` busbar/dock rows totaling `164.62 MW` are culled if scraping `z=8` vector tiles alone).
   * **Three Enclave RNBs (*Net-op-Net* & Horticultural):** **Westland Infra** (`3,351` PC6; **`0.00%` *Afname* lock** today thanks to `~0.8–1.0 GW_e` decentralized greenhouse gas-`WKK` CHP, but `87.73%` *Opwek* lock and acute winter polarity-flip risk if `CO2-heffing` shifts `WKK` to e-boilers), **Coteq Netbeheer** (`3,270` PC6 in Almelo/Oldenzaal/Goor; `58.65%` *Afname* / `100.0%` *Opwek* lock behind Enexis stations `AMLM`, `AMLU`, `ODZ`, `GO`), and **N.V. RENDO** (`1,921` PC6 in Hoogeveen/Steenwijk; **`100.0%` dual lock** on `OS Riegmeer` behind Enexis `HGV` and `SW`).

### 3.8.2 Eight Empirical Laws & Physical ODE Proofs (`src/enexis_graph_topology_pipeline.py`)
1. **Bimodal Duration Regimes ($H_{\text{eq}} = E_{\text{flex}} / P_{\text{def}}$) & `12`-Station Hyper-Concentration:** In 2026, **`18` Needle-Peak stations ($H_{\text{eq}} < 50\text{ h}$)** represent just **`0.38%` (`2,248 MWh`)** of Enexis demand flex volume (solvable via `2–4 h` BESS & `DTR`), **`36` Cyclic Diurnal stations ($50\text{--}400\text{ h}$)** hold **`20.83%` (`122,041 MWh`)**, and just **`12` Chronic Baseload stations ($H_{\text{eq}} > 400\text{ h}$: max `1,883.8 h` at `Moerdijk`, `1,233.7 h` at `Roosendaal`, `1,138.5 h` at `Oosteind`)** account for **`78.79%` (`461,891 MWh`)** of all curtailment energy—where `2–4 h` batteries saturate after Day 1. Conversely, **`100%` (`23/23`)** of 2026 *Opwek* stations satisfy $H_{\text{eq}} \le 100.7\text{ h}$ (median `20.7 h`).
2. **Cross-Scale Lorenz Invariance (`Gini ≈ 0.70`) & Energy Tail Escalation:** Peak MW *Afname* deficit inequality across Enexis's `119` stations (`Gini = 0.711`) mirrors national *Afname* queue inequality across all `602` DSO areas (`Gini = 0.696`), whereas annual flex-energy `Gini` escalates from **`0.880` (2026)** $\rightarrow$ **`0.916` (2030)** $\rightarrow$ **`0.983` (2035)** (`Venray*` + `Hapert*` = `97.1%` of 2035 residual MWh). Note also that `Bijlage 10.6` MWh reflects *post-investment* residual curtailment while `Bijlage 10.2` MW reflects *pre-investment* deficits.
3. **Two `N = 342` Municipal Econometric Laws:** Across all `342` Dutch municipalities, population density vs. solar $\text{kWp/capita}$ exhibits **Spearman $\rho = -0.7549$** (rural residential PV driving *Opwek* locks, $r = +0.4782$), whereas municipal gas-free dwelling share (`CBS 81528NED`) shows **zero correlation ($r = -0.0125$)** with HS/MS *Afname* lock because HS/MS scarcity is driven by *grootverbruik* `GTV` + TSO `110/150 kV` saturation while residential heating stresses unmetered `0.4 kV` street cables (`2,178,397` unregistered reversible *airco's* = `71.5%` of all `3.05M` Dutch heat pumps in `CBS 85523NED`).
4. **The `2030–2035` Commissioning Cliff (`84.0%` Waiting $\ge 2030$):** Only **`16.0%` (`19/119`)** of Enexis HS/MS stations commission joint TSO+DSO upgrades in `2026–2029`; **`84.0%` (`100/119`)** cluster in `2030–2035+` (median wait = **`6.0` years**), mandating a half-decade non-wires flexibility bridge.
5. **Quadratic `20 kV` Impedance Scaling ($Z_{\text{base}} = V_{\text{nom}}^2 / S_{\text{base}}$) & Zwolle Operational Guardrails:** Using exact per-tree root nominal voltage in `solve_radial_distflow()` (`Z_base = 10 Ohm` at `10 kV`, `40 Ohm` at `20 kV`), pure `20 kV` stations exhibit **`4x` lower per-unit impedance** and significantly lower thermal deficits (`median 0.15 MW` vs. `4.60 MW` on `10 kV`, Mann-Whitney $p = 0.00311$). In `evaluate_reconfiguration_guardrails()`, live `ZLH <-> ZLF` (`8.36 km` physical switchyard chord vs. `7.30 km` stylized canonical ring) switching across asynchronous TenneT `110 kV` pockets (`Zwolle West` at `128.7%`) is gated on upstream TSO headroom plus `ANSI 25` synchro-check relays or a back-to-back SiC `SOP`.
6. **Thermal Inertia Ratcheting in `72 h` Freezing *Dunkelflaute* (`simulate_iec60076_dunkelflaute_aging()`):** Integrating the two-time-constant `IEC 60076-7` ONAN transformer ODE ($\tau_{\text{oil}} = 180\text{ min}, \tau_{\text{w}} = 7\text{ min}$) over a `72 h` `-10 °C` *Dunkelflaute* inside an enclosed `compactstation` ($\Delta T_{\text{encl}} = +12\text{ K}$) proves that unmitigated all-electric COP collapse + resistive *bijstook* (`1.18 p.u.` frost base, `1.72 p.u.` evening peak) ratchets Day-3 top-oil temperature and drives winding hot-spots to **`163.2 °C` (`9.8 h > 140 °C` free-gas bubble flashover threshold; `344.1` aging days lost in `3` days)**, whereas bivalent hybrid gas cutover (`T < -2 °C`, `0.78 p.u.` cap) holds peak hot-spot at **`54.0 °C` (`0.0 h > 140 °C`)**.
7. **Post-2027 *Saldering* Repeal & Market-Blind VPP Herding:** Uncoordinated dynamic-price home batteries saturate at `10:15` on sunny days (leaving noon `0.4 kV` voltage spikes unchanged) while `+€1,800/MWh` TenneT *onbalans* VPP discharge herds breach `253 V` statutory EN 50160 limits unless inverters enforce autonomous local **`P(U)`/`Q(U)` voltage droop** (`~2.87%` annual PV yield loss) and DSO hardware-interlocked operating envelopes.
8. **Canonical `v2.2.0` Spatial & Ledger Remediation Summary:** All `119` rows in `data/enexis_hs_ms_stations_ip2026_matrix.csv` now carry **verified OpenStreetMap HV/MS physical switchyard coordinates (`119/119 = 100%` parcel accuracy, `0.0 m` fence offset)**, explicit `Tekort MS velden` (`12` stations / `17` directional IDs), `NB-MSK-i1` (`120th` active station, Oct 2026), and `6` `Coteq`/`RENDO` `net-op-net` markers; `audit_industrial_clusters_triangulation()` actively verifies `-1,975.2 MW` process-$\text{CO}_2$/fuel-EF bias avoidance and `+450.0 MW` `3,200 h/yr` winter agro-campaign peaking across all `20` industrial clusters.

---

# Section 4: Master Bibliography & Verified HTTP 200 Data Access Links

Every statistic, station bottleneck, regulatory rule, and spatial dataset analyzed in this `v2.0` monograph is backed by primary documentation and verified live URLs from Dutch energy institutions.

## 4.1 Enexis Netbeheer & Enexis Groep Primary Reports & Portals

1. **Enexis Netbeheer B.V. (1 January 2026 / Published 23 April 2026).** *Regulier / Definitief Investeringsplan 2026–2035 (Netbeheerplan Elektriciteit en Gas).* 256 pages. Specifically analyzed: *Tabel 2.1 (Kerngegevens netten, p. 14)*, *Section 3.2.1 (AMvB vrijstelling enkelvoudige storingsreserve ~1,300 MW, p. 23)*, *Tabel 4.1 (Benodigd vs. maakbaar werkpakket, p. 33)*, *Section 4.3.2 (LV-NExT Challenge, p. 34)*, *Section 5.3.2 & Tabel 5.3 (Scenarios Koersvaste Middenweg [KM] & Eigen Vermogen [EV], pp. 39, 43–44)*, *Tabel 6.1 & 6.2 (Buurtaanpak 888 vs. 458 buurten, p. 52)*, *Tabel 6.3 (Reguliere uitbreidingsvolumes 2026–2028, p. 57)*, *Section 6.2.3 (Standaardisatie 100 MVA / 344 MW HS/MS-stations, p. 59)*, *Tabel 6.5 (Resterend capaciteitstekort, p. 61)*, *Section 6.2.4 (Doorlooptijden HS/MS-stations, p. 62)*, *Tabel 7.2 (Vervangingsvolumes, p. 71)*, *Tabel 8.1 (Netgerelateerde investeringen, p. 78)*, *Tabel 9.1 (Investeringsuitgaven, p. 80)*, *Bijlage 10.1 (Scenariokader, pp. 82–83)*, *Bijlage 10.2 (Majeure capaciteitsknelpunten en uitbreidingsinvesteringen Elektriciteit — 119 stations, pp. 85–110)*, *Bijlage 10.3 (Wijzigingen IBN-jaren en vertragingen, pp. 112–120)*, *Bijlage 10.4 (Relatie congestiegebieden Elektriciteit Enexis vs. TenneT, pp. 125–132)*, *Bijlage 10.6 (Theoretische jaarlijkse flexbehoefte in MWh, pp. 134–140)*, *Bijlage 10.11 (Investeringen in hoogspanningsstations per provincie, pp. 151–156)*, *Bijlage 10.14 (Prioriteringsmethodiek EENS €0.50/min & ROBAM, pp. 159–165)*, *Bijlage 10.15 (Gelijktijdigheid LS, p. 166)*, and *Bijlage 10.16 (Zienswijzen #1–160+, pp. 167–255)*.
   * Direct Official Definitief PDF URL: `https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf`
   * Portal URL: `https://www.enexis.nl/over-ons/wie-zijn-wij/ons-investeringsplan`
2. **Enexis Netbeheer B.V. (2024).** *Definitief Investeringsplan 2024–2033.* Specifically analyzed: *Tabel 2.1 (p. 14)*, *Tabel 5.1 (p. 43)*, *Tabel 8.1 (p. 67)*.
   * Direct PDF URL: `https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2024.pdf`
3. **Enexis Holding N.V. (Signed 4 March 2026 / Published 5 March 2026).** *Jaarverslag 2025 (Annual Report 2025).* Specifically analyzed: *2025 in één oogopslag*, *Doelstellingen en prestaties*, *Dynamisch systeembeheer (22 critical winter locations; 542 MW FUN)*, and *Overige niet-financiële informatie (2021–2025 CODATA tables)*.
   * Direct PDF URL: `https://www.enexisgroep.nl/media/dotj5ufw/enexis-netbeheer-jaarverslag-2025.pdf`
   * Online Portal: `https://publicaties.enexis.nl/jaarverslag/jaarverslag-2025/verslag`
   * Multi-Year Grid Metrics Table: `https://publicaties.enexis.nl/jaarverslag/jaarverslag-2025/verslag/overige-informatie/overige-nietfinanciele-informatie`
4. **Enexis Holding N.V. (30 July 2026).** *Halfjaarbericht 2026 (Interim Report H1 2026).* Specifically analyzed: *Doelstellingen en prestaties (10,394 $\rightarrow$ 11,128 waiting queue requests; 1,150 MVA realized in H1 2026; 219 MW FUN)* and *Toelichting op de investeringen (€1,165M work package H1 2026)*.
   * Online Portal: `https://publicaties.enexis.nl/halfjaarbericht/doelstellingen-en-prestaties`
   * Investments Breakdown: `https://publicaties.enexis.nl/halfjaarbericht/toelichting-op-de-geconsolideerde-halfjaarcijfers/investeringen`
5. **Enexis Netbeheer B.V. (November 2025 – October 2026).** *Monthly Netcapacity Updates, GTO Press Releases & Queue Release Bulletins:*
   * *Ruimte vrij op het stroomnet voor klanten op de wachtlijst (19 Oct 2026 — 195 MW release across 101 HS/MS stations for ~2,500 Category 2 & 3 requests):* `https://www.enexis.nl/nieuws/2026/10/ruimte-vrij-op-het-stroomnet-voor-klanten-op-de-wachtlijst`
   * *Landkaart Vrijgave Capaciteit PDF (19 Oct 2026):* `https://www.enexisgroep.nl/media/arahmaos/landkaart-vrijgave-capaciteit-v1.pdf`
   * *Update Netcapaciteit Oktober 2026 (15 Oct 2026 — Noord-Brabant feed-in release postponed to Q2 2027):* `https://www.enexis.nl/nieuws/2026/10/update-netcapaciteit-oktober-2026`
   * *Update Netcapaciteit September 2026 (17 Sep 2026 — >200,000 kleinverbruik requests, >85,000 blocked new-build homes, 27 critical winter-peak locations):* `https://www.enexis.nl/nieuws/2026/09/update-netcapaciteit-september`
   * *Procesupdate Berekeningen Beschikbare Netcapaciteit (25 Aug 2026):* `https://www.enexis.nl/nieuws/2026/08/berekeningen-beschikbare-netcapaciteit-en-knelpunten-een-procesupdate`
   * *Update Netcapaciteit Augustus 2026 (17 Aug 2026):* `https://www.enexis.nl/nieuws/2026/08/update-netcapaciteit-augustus`
   * *Eerste groepstransportovereenkomst in Nederland voor Bedrijvenpark Pannenweg in Nederweert (26 Nov 2025 — Coöperatie Bedrijvenpark Pannenweg U.A., 14 firms, Station Weert, ~1,600 kW peak within 493 kW GTV):* `https://www.enexisgroep.nl/nieuws/enexis-sluit-eerste-groepstransportovereenkomst-met-14-bedrijven-op-bedrijvenpark-pannenweg-mijlpaal-voor-slim-en-duurzaam-stroomverbruik/`
6. **Enexis Netbeheer B.V. (2024–2026).** *Congestieonderzoeken Portal & Station Reports (549 investigations across 5 provinces, verified HTTP 200 URLs):*
   * National Overview (549 reports): `https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken`
   * Groningen (73 reports): `https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/groningen`
   * Drenthe (57 reports): `https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/drenthe`
   * Overijssel (147 reports): `https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/overijssel`
   * Noord-Brabant (172 reports): `https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/noord-brabant`
   * Limburg (100 reports): `https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken/limburg`
7. **Enexis Open Data & Flexibility Product Portals (Verified HTTP 200 URLs):**
   * Open Data Portal (`Liggingsgegevens elektriciteitsnet` in `EPSG:28992`, `Profiel station congestiemanagement`, `Afgeroepen congestievermogen`, `Opwekdata grootverbruikaansluitingen`): `https://www.enexis.nl/over-ons/waar-staan-wij-voor/open-data`
   * Congestiemanagement & CSC/CBC: `https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement`
   * GOPACS on Enexis: `https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/hoe-werkt-het/gopacs`
   * Blokstroom (TBTR 00:00–06:00, 75% GTV credit): `https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/blokstroom`
   * Groepstransportovereenkomst (GTO): `https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/groepstransportovereenkomst`
   * Maatschappelijk Prioriteren: `https://www.enexis.nl/zakelijk/netcapaciteit/transportcapaciteit/maatschappelijk-prioriteren`
   * Eerder Aanvragen (Launched 1 Oct 2026): `https://www.enexis.nl/partners/onze-partners/provincies-en-gemeenten/maatschappelijk-prioriteren/eerder-aanvragen`

---

## 4.2 Netbeheer Nederland, TenneT & GOPACS Portals

8. **Netbeheer Nederland / Partners in Energie.** *Landelijke Capaciteitskaart (Afname, Invoeding & LS-Capaciteitskaart) & Capaciteitskaart Informatie Model v2.1 / v3.0.*
   * Interactive Map: `https://capaciteitskaart.netbeheernederland.nl/`
   * Open GeoJSON / ArcGIS Data Hub: `https://data.partnersinenergie.nl/capaciteitskaart`
   * Information Model Specification: `https://modellen.netbeheernederland.nl/` & `https://github.com/Netbeheer-Nederland/capaciteitskaart`
9. **Energiedatawijzer / Overheid.nl Open Data.** *Open Energy Infrastructure & Postcode Consumption Datasets.*
   * Portal URL: `https://energiedatawijzer.nl/` & `https://data.overheid.nl/`
10. **GOPACS (Grid Operators Platform for Congestion Solutions).** *Intraday Congestion Spread (IDCONS) & TSO–DSO Redispatch Architecture (integrated with ETPA and EPEX SPOT).*
    * Portal URL: `https://www.gopacs.eu/`

---

## 4.3 Authority for Consumers and Markets (ACM), Legislation & Judicial Rulings (CBb)

11. **ACM (24 May 2022).** *Codebesluit congestiemanagement*, Decision `ACM/UIT/577139`, *Stcrt. 2022, 14201* (effective 25 Nov 2022; €1.02/MWh financial limit & 150% technical limit).
    * URL: `https://zoek.officielebekendmakingen.nl/stcrt-2022-14201.html` & `https://www.acm.nl/nl/publicaties/codebesluit-congestiemanagement`
12. **ACM (18 April 2024).** *Codebesluit herziening regels congestiemanagement*, Case `ACM/23/184221`, Decision `ACM/UIT/618381`, *Stcrt. 2024, 12275*.
    * URL: `https://zoek.officielebekendmakingen.nl/stcrt-2024-12275.html`
13. **ACM (22 August 2024).** *Codebesluit verplichting aanbieden congestiemanagementdiensten*, Case `ACM/23/186822`, Decision `ACM/UIT/626951`, *Stcrt. 2024, 27562* (lowering mandatory participation threshold to $>1\text{ MW}$).
    * URL: `https://zoek.officielebekendmakingen.nl/stcrt-2024-27562.html`
14. **ACM (19 July 2024).** *Codebesluit alternatieve transportrechten (TDTR 85% rule & TBTR)*, Case `ACM/23/187219`, Decision **`ACM/UIT/619367`**, *Stcrt. 2024, 23594* (effective 1 April 2025).
    * URL: `https://zoek.officielebekendmakingen.nl/stcrt-2024-23594.html` & `https://www.acm.nl/nl/publicaties/codebesluit-alternatieve-transportrechten`
15. **ACM (11 December 2025).** *Codebesluit Groepstransportovereenkomst (GTO)*, Case `ACM/23/184255`, Decision `ACM/UIT/636594`, *Stcrt. 2025, 43262*.
    * URL: `https://zoek.officielebekendmakingen.nl/stcrt-2025-43262.html`
16. **ACM (April 2024).** *Codebesluit maatschappelijk prioriteringskader (2024)*, Case `ACM/23/182341`, Decision **`ACM/UIT/605893`**, *Stcrt. 2024, 12928*.
    * URL: `https://zoek.officielebekendmakingen.nl/stcrt-2024-12928.html`
17. **College van Beroep voor het bedrijfsleven (CBb) (11 March 2025).** *Ruling on Maatschappelijk Prioriteringskader*, **`ECLI:NL:CBB:2025:145`** (Cases `CBb 24/465` et al.).
    * URL: `https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:CBB:2025:145`
18. **ACM (12 December 2025).** *Codebesluit prioriteringsruimte transportverzoeken 2025*, Case `ACM/25/194782`, Decision **`ACM/UIT/652233`**, published in *Stcrt. 2025, 42323* and Rectification *Stcrt. 2025, 42474* (moving entry-into-force to **31 December 2025** ahead of the *Energiewet* on **1 January 2026**, which also codifies expanded Cable Pooling under **Art. 3.109**).
    * URL: `https://www.acm.nl/nl/publicaties/codebesluit-prioriteringsruimte-transportverzoeken-2025`

---

## 4.4 Industrial Triangulation, Emissions, Subsidies, Spatial & Cluster Strategy Sources (PBL, TNO, RVO, NEa, CBS, PDOK)

19. **PBL Netherlands Environmental Assessment Agency & TNO.** *MIDDEN Database (Manufacturing Industry Decarbonisation Data Exchange Network) & Energy System Description Language (ESDL).*
    * PBL MIDDEN Web Portal: `https://www.pbl.nl/en/middenweb`
    * MIDDEN Open GitHub Repository: `https://github.com/pbl-nl/MIDDEN`
    * ESDL Specification & Repository: `https://www.esdl.nl/` & `https://github.com/EnergyTransition/ESDL`
20. **RVO / RIVM Emissieregistratie (Pollutant Release and Transfer Register — PRTR).** *Facility-level industrial emissions and exact `EPSG:28992` coordinates.*
    * Portal URL: `https://www.emissieregistratie.nl/`
21. **Nederlandse Emissieautoriteit (NEa).** *EU-ETS Verified Emissions Registry (`Emissiecijfers ETS-bedrijven` $>20\text{ MW}_{\text{th}}$).*
    * Portal URL: `https://www.emissieautoriteit.nl/`
22. **Rijksdienst voor Ondernemend Nederland (RVO).** *SDE++ Projecten in Beheer (Subsidized industrial e-boilers, heat pumps, solar PV $\ge 1\text{ MW}_{\text{p}}$, and wind).*
    * Portal URL: `https://www.rvo.nl/subsidies-financiering/sde/feiten-en-cijfers`
23. **PDOK (Publieke Dienstverlening Op de Kaart).** *IBIS Bedrijventerreinen WFS/WMS Polygon Dataset (`EPSG:28992`, environmental HMC categories 1–6).*
    * Portal URL: `https://www.pdok.nl/`
24. **Centraal Bureau voor de Statistiek (CBS StatLine).**
    * *Tabel `82538NED` (Aardgas en elektriciteit; levering openbare net, bedrijfstak SBI 2008, regio):* `https://opendata.cbs.nl/statline/#/CBS/nl/dataset/82538NED`
    * *Tabel `83882NED` (Elektriciteitslevering openbare net; woningkenmerken en regio):* `https://opendata.cbs.nl/statline/#/CBS/nl/dataset/83882NED`
25. **Cluster Energie Strategieën (CES 3.0) & Real-World Energy Hub Documentation:**
    * PBL *Reflectie op Cluster Energiestrategieën 2024 (CES 3.0)*: `https://www.pbl.nl/publicaties/reflectie-op-cluster-energiestrategieen-2024-ces-30`
    * National Programme Verduurzaming Industrie (CES & Cluster 6): `https://www.verduurzamingindustrie.nl/` & `https://www.cluster6.nl/`
    * Chemport Europe / Groningen Seaports (CES Noord-Nederland): `https://www.groningen-seaports.com/`
    * Chemelot (CES Chemelot 3.0): `https://www.chemelot.nl/`
    * Port of Moerdijk & Smart Delta Resources: `https://www.portofmoerdijk.nl/` & `https://www.smartdeltaresources.com/`
    * Smart Energy Hub Hessenpoort Zwolle (CEURZ): `https://www.ceurz.nl/`
    * XL Businesspark Twente GTO (Smart Energy Hubs / Enexis): `https://www.smartenergyhubs.eu/news/xl-businesspark-in-almelo-zet-volgende-stap-in-verduurzaming-zeven-bedrijven-ondertekenen-groepsovereenkomst-met-enexis`
    * Kempisch Bedrijvenpark Hapert Energiehub & GTO (Enexis Groep / Coöperatie KBP): `https://www.enexisgroep.nl/nieuws/energiehub-kempisch-bedrijvenpark-garandeert-stroom-voor-18-bedrijven/`

---

## 4.5 Round 3 Primary Evidence Expansion: Upstream TSO Relief, GOTORK, Subsidies, Tariffs, Power Electronics & Multi-Carrier Sources (`AUD-37..48`)

26. **TenneT Upstream Relief (`9.1 GW TDTR`, `MaxLimit`, `966 MW` Brabant/Limburg Release, Category-1 `Sequoia` BESS & `LAN` Autumn 2026):**
    * Enexis & TenneT *Bijna 1.000 MW (966 MW) transportcapaciteit vrijgegeven in Noord-Brabant en Limburg* (14 April 2026, covering `MaxLimit` +10–20% thermal recalibration and regional `TDTR` releases alongside 9.1 GW off-peak HV headroom): `https://www.enexis.nl/nieuws/2026/04/bijna-1000-megawatt-transportcapaciteit-vrijgegeven`
    * NP RES *Batterij in Oosterhout (`Project Sequoia` 200 MW / 800 MWh) krijgt eerste contract als congestieverzachter in Nederland* (12 June 2026): `https://www.regionale-energiestrategie.nl/praktijkverhalen/3284828.aspx?t=Batterij-in-Oosterhout-krijgt-eerste-contract-als-congestieverzachter-in-Nederland`
    * Ministry of KGG & RVO *Voortgangsrapportage Landelijk Actieprogramma Netcongestie (LAN) Najaar 2026* (`Kamerstuk 29 023, nr. 735`, 5 October 2026): `https://kennisdelen.rvo.nl/file/download/f8e328f4-a1f1-4f15-9593-e06729515333/Voortgangsrapportage-LAN-najaar-2026.pdf`
27. **ACM `GOTORK` Reclamation, October 2026 Time-Differentiated Tariffs & Operational Enexis Flexibility Products:**
    * ACM *Codebesluit niet-gebruikte transportrechten (`GOTORK`, `ACM/UIT/612014`, Stcrt. 2024, 13531)*: `https://www.acm.nl/nl/publicaties/codebesluit-niet-gebruikte-transportrechten-gotork`
    * Enexis *Jaarverslag 2025 — Dynamisch systeembeheer (`>26,000 kW` GOTORK reclaimed & `>30,000` digitized `E-ruimtes`)*: `https://publicaties.enexis.nl/jaarverslag/jaarverslag-2025/verslag/dynamisch-systeembeheer`
    * Enexis Operational Products — *`ZonBalans` ($\le 1,750\text{ kVA}$) & `Congestieneutrale batterij` ($>1\text{ MW}$ + mandatory `RTI`)*: `https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/zonbalans` & `https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/congestieneutrale-batterij`
    * ACM *Voorstel tijdsafhankelijke nettarieven kleinverbruik (`ACM/24/193312`, 2029) & grootverbruik (`ACM/UIT/674739`, 2028)* (8 October 2026): `https://www.acm.nl/nl/publicaties/acm-publiceert-voorstel-voor-tijdsafhankelijke-nettarieven-voor-huishoudens-die-ruimte-op-het-elektriciteitsnet-moeten-vergroten`
28. **RVO Industrial Flexibility Subsidies (`Flex-e`, `EHUB`, `SPRILA`) & Enexis Execution Acceleration:**
    * RVO *Subsidieregeling Flexibel Elektriciteitsverbruik (`Flex-e` 2026, €28.98M, Stcrt. 2026, 25389)*: `https://www.rvo.nl/subsidies-financiering/flex-e` & `https://zoek.officielebekendmakingen.nl/stcrt-2026-25389.html`
    * RVO *Subsidiemodule Energiehubs (`EHUB`, €9.6M opened 1 Oct 2026 alongside €166M Stimuleringsprogramma Energiehubs & €122.5M SPRILA 2026 depot BESS/charging grants)*: `https://www.rvo.nl/subsidies-financiering/ehub`
    * Enexis Groep *Nieuwe bouwmethode versnelt transportverdeelstations van 10 naar 120 per jaar* (incl. modular prefabrication, *grijze weide* buildouts & plug-in MV connectors): `https://www.enexisgroep.nl/nieuws/nieuwe-bouwmethode-enexis-zorgt-voor-grote-versnelling-in-bouwtijd-van-transportverdeelstations/`
    * Enexis Groep *Mobiele batterij in Oudleusen (`1.27 MVA / 1.69 MWh`)* & *Pilot `DACS-HW` in Dalen (100 hybride warmtepompen, 10–25% LS-piekverlaging)*: `https://www.enexisgroep.nl/nieuws/enexis-plaatst-mobiele-batterij-in-oudleusen-om-winterse-stroompieken-op-te-vangen/` & `https://www.enexisgroep.nl/nieuws/slimme-aansturing-van-hybride-warmtepompen-biedt-oplossing-tegen-netcongestie-op-het-laagspanningsnet-pilot-dacs-hw-in-dalen-toont-het-potentieel-aan/`
29. **Active LV/MV Power Electronics (`RDT`, `SOP`, `NPR 9090` DC), TNO CAPEX Studies, Heavy E-Logistics (`ElaadNL`) & Multi-Carrier Infrastructure:**
    * TNO *Flexibiliteitsrelevante Assetbase Bedrijfsleven (`TNO-2026-18185`, Oct 2026)* & *Decentrale Energiesystemen (`TNO-2025-R11978`, Feb 2026: €4.5B–€24.5B avoided CAPEX)*: `https://publications.tno.nl/publication/34646828/8KUunOcm/TNO-2026-18185.pdf` & `https://publications.tno.nl/publication/34645526/W3hK8s/TNO-2025-R11978.pdf`
    * Phase to Phase *Regelbare Distributietransformator (`RDT` / LV OLTC ontwerp & bedrijfsvoering)*: `https://www.phasetophase.nl/kennis-over-netten/ontwerpen-en-bedrijfsvoering/regelbare-distributietrafo/`
    * TU Delft The Green Village *DC Opportunities (`NPR 9090` bipolar $\pm 350/700\text{ V}$ DC microgrids)*: `https://thegreenvillage.tudelftcampus.nl/projecten/dc-opportunities`
    * ElaadNL *Charging Energy Hubs (~60% piekverlaging op ~500 bedrijventerreinen, 28 Jan 2026 & 16:00 e-truck arrival telemetry)*: `https://elaad.nl/onderzoek-combineren-van-logistieke-laadvraag-met-lokale-opwek-en-opslag-heeft-potentie/`
    * Enexis *Groen gas booster (`139 Mm³/yr` = 41.4% of NL green gas)* & Gasunie *Waterstofnetwerk Limburg (`Hynetwork` cNRD Oct 2026) / `HyStock` Zuidwending (960 GWh)*: `https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/groen-gas-booster`, `https://www.hynetwork.nl/kennisbank/artikel/volgende-stap-waterstofnetwerk-limburg-onderzoeksplan-ter-inzage` & `https://www.gasunie.nl/projecten/hystock-waterstofopslag`
