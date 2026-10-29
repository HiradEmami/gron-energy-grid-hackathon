# Volume 03: Regional GIS Congestion Atlas — Enexis's Five Provinces, DON-Regio & 119 Substations

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 03 of 07)**  
> **Scope:** OpenStreetMap HV/MS Switchyard Census, Regio Zuid & Regio Noord Cartography, PowerUp Drenthe DON-Regio Case Study & 119-Station Register  
> **Matching Print Edition:** [`03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf`](./03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf) • **Interactive Companions:** [Main Atlas Tab 01 & Tab 04 (`index.html`)](../../index.html) • [PowerUp Drenthe & DON-Regio (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Standalone Map Widget (`assets/enexis_congestion_map_inline_widget.html`)](../../assets/enexis_congestion_map_inline_widget.html) • [Stations CSV (`data/enexis_hs_ms_stations_ip2026_matrix.csv`)](../../data/enexis_hs_ms_stations_ip2026_matrix.csv)  
> **Series Navigation:** [← Vol 02](./02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.md) | [README Index](../../README.md) | [Vol 04 →](./04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.md)


---

## 1. Spatial Census & OpenStreetMap Physical Switchyard Verification (`119 / 119`)

Every substation record in [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](../../data/enexis_hs_ms_stations_ip2026_matrix.csv) reconciles Enexis Netbeheer's *Definitief Investeringsplan 2026–2035* (`Bijlage 10.2` bottlenecks, `Bijlage 10.4` TenneT coupling, `Bijlage 10.5` project portfolio, and `Bijlage 10.6` directional MWh flexibility volumes) against **exact OpenStreetMap (`OSM`) HV/MS physical switchyard polygons** and **Kadaster PDOK `EPSG:28992` (*Rijksdriehoeksstelsel*)** coordinates (`0.0 m` parcel centroid error across all `119` rows).

Four structural insights govern spatial interpretation across the `119` records:
1. **`119` Assessment Records = `118` Existing Switchyards + `120th` Active Station (`NB-MSK-i1`):** In Groningen, `Vierverlaten 10 kV` (`VVL10`) and `Vierverlaten 20 kV` (`VVL20`, where `20 kV` switchgear is customer-owned!) share one physical TenneT/Enexis compound (`RD 226992.2, 581018.8`), while `Musselkanaal` (`MSKZ`) couples to newly commissioned **`NB-MSK-i1`** (`120` operational station entities in field service).
2. **Upstream TenneT Dominance (`115 / 119` Blocked Upstream):** While `83` Enexis stations are locally `Fase 0` for *afname*, **`82 of those 83`** sit behind TenneT `Fase 2 met CM` (`only Eemshaven Oost 20 kV` has TenneT `Fase 0`, yet even `EHAVO` has a local bay constraint!). Among the `36` locally scarce Enexis stations, `33` are double-locked with TenneT (`only Weiwerd`, `Best`, and `Hapert*` represent pure DSO *afname* scarcity).
3. **Physical Switchgear Bay Exhaustion (`12` Stations with `Tekort MS velden`):** At **`12` stations** (`17` directional bottleneck IDs including `EHAVM`, `EHAVO`, `KRW`, `LPZ`, `ASZ`, `EMW`, `HGV`, `AMLM`, `HGLW`, `OMD`, `RSN`, `BGN`), the binding constraint includes a physical shortage of indoor `10/20 kV` circuit-breaker panels (*velden*). **Market redispatch (`GOPACS`) and batteries yield `0` new physical cable bays**—modular civil switchgear extensions are mandatory.
4. **Embedded *Net-op-Net* Regional DSO Enclaves (`6` Interface Stations):** Six Enexis stations feed downstream municipal DSOs: **Coteq Netbeheer** behind `Almelo Mosterdpot (AMLM)`, `Almelo Urenco (AMLU)`, `Goor (GO)`, and `Oldenzaal (ODZ)`; and **N.V. RENDO** behind `Hoogeveen (HGV / OS Riegmeer)` and `Steenwijk (SW)`.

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
- **Track 5 *DON-Regio* (*Drents Overijsselse Netversterking*: TenneT + Enexis + N.V. RENDO):** Spans **`21` core HS/MS station records** (`12` Drenthe + `9` North-Overijssel / Regio Zwolle) within the `43`-station Drenthe + Overijssel grid, explicitly resolving **N.V. RENDO**'s *net-op-net* enclaves behind `Hoogeveen (HGV / OS Riegmeer)` and `Steenwijk (SW)` alongside **ACM 2026 Societal Priority Categories (`Cat 1–3`)** and technician (`FTE-month`) execution scarcity. Across **`10` concrete municipal work packages (`DON-01` .. `DON-10`)**, the portfolio unlocks **`+192.3 MW`** (`21,900` homes equivalent) for **`€99.9M` CapEx**, avoiding **`€326.0M`** in regional welfare loss.
- **10 Jury-Calibrated Winning Hackathon Blueprints (`WIN-01` .. `WIN-10`):** Complementing the 5-track coverage hub, [`pages/hackathon_winning_ideas.html`](../../pages/hackathon_winning_ideas.html) and [`data/powerup_winning_ideas.json`](../../data/powerup_winning_ideas.json) pair two high-win-probability concepts per track—including **Blue-Ocean Track 4 `NatuurSpoor 0.0`** (`AERIUS = 0.00 mol N/ha/yr` electric `HDD` + *Drents Bijenlint*), **Track 5 `DON-Kompas`** (TenneT/Enexis/RENDO enclave & `monteurs-FTE` knapsack + public explainability card), and **Track 3 `BuurtSynergie GTO+`** (`3.25×` industrial `GTV` compression with social-housing heat spillover)—complete with 30-hour sprint timelines, 120-second `.MP4` storyboards, and 4-minute live Jury Q&A defenses.

![Figure 27 — PowerUp Drenthe 2026 Hackathon Readiness & Track 5 DON-Regio PDOK Prioritization Map](../../assets/figures/fig27_powerup_drenthe_don_regio_beslismodel_map.svg)

### PowerUp Drenthe (`12–13 Nov 2026`) — 5 Official Challenge Tracks & Coverage Audit

| Track | Challenge Owner | Official Challenge Scope | Repo Coverage | Existing Audited Assets in Suite | Target Delta for 100% Jury Score |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **`TRK-01`** (`T1`) | **Netbeheer Nederland** | **Redesign the Dutch Electricity Grid (Herontwerp NL Net)** | **`70%`** | Full 5-tier topology (380 kV to 0.4 kV), exact Farivar-Low AC DistFlow solver (112.8% -> 67.5% loading via Netopeningen, -53.4% I2R losses), SST/MVDC power electronics, 2026 Energiewet, and EDSN Allocatie 2.0 (15-min cSMA). | Synthesize a clean-sheet 2050 cellular AC/MVDC target grid diagram + 3-horizon brownfield migration blueprint (2026-2030 dynamic Netopeningen -> 2030-2040 hybrid MVDC/GTO rings -> 2040-2050 autonomous cells). |
| **`TRK-02`** (`T2`) | **TenneT TSO** | **Regional Intervention Map of NL (Regionale Maatregelkaart)** | **`92%`** | 92% turnkey in our suite: official Kadaster/CBS 12-province GIS map, all 7 operators, 119 Enexis HS/MS stations (MW deficit & MWh flex '26-'35), 20 industrial clusters, 33 cataloged solutions, and Top-5 MCDA simulator. | Bind a 1-click 'Regional Measure Prescription' badge per station archetype (e.g., Curtailment + Cable Pooling in Drenthe Opwek zones vs. GTO + TDTR + BESS in Brainport/Zwolle Afname hubs). |
| **`TRK-03`** (`T3`) | **Provincie Drenthe** | **Business Park of the Future (Bedrijventerrein v/d Toekomst)** | **`75%`** | 3 audited Drenthe clusters (EMMTEC Emmen, Beilen/Wijster, Buitenvaart Hoogeveen [RENDO enclave] / Meppel / Coevorden), real GTO proofs (Pannenweg II: 1,600 kW peak inside 493 kW GTV = 3.2x; Hessenpoort CEURZ), and 3D Twin. | Pair a Drenthe Brownfield (Buitenvaart Hoogeveen / EMMTEC) vs. Greenfield blueprint with a neighborhood heat/PV spillover loop and cooperative GTO SPV governance sheet. |
| **`TRK-04`** (`T4`) | **Provincie Drenthe** | **Faster Buildout with Draagvlak & Natuurwinst (Natura 2000)** | **`20%`** | Lead-time diagnosis (5–7 yr permitting vs. 2–3 yr build; €8B–€30B/yr IBO acceleration value) and exact PDOK RD coordinates of Drenthe HS/MS stations. | Add PDOK Drenthe Natura 2000 layers (Dwingelderveld, Bargerveen, Drentsche Aa), zero-emission electric HDD trenching (AERIUS stikstof = 0), ecological heather/pollinator cable corridors, and citizen omgevingsparticipatie. |
| **`TRK-05`** (`T5`) | **N.V. RENDO & Enexis Netbeheer** | **Smart Prioritization Beslismodel — DON-Regio (RENDO + Enexis)** | **`85%`** | 85% in canonical CSVs + LIVE simulator built in Section 3 below! Covers all 21 DON-corridor stations (incl. N.V. RENDO enclaves Hoogeveen HGV & Steenwijk SW), exact IP2026 MW/MWh deficits, IBN years & ACM Cat 1–3 societal weights. | Attach granular CBS wijk/buurt LV compactstation telemetry & municipal Woondeal schedules on top of the interactive Section 3 DON-Regio Beslismodel below. |

### Track 5 *DON-Regio Beslismodel* — 10 Municipal & Enclave Work Packages (`2027–2035`)

| Package | Municipality & Station(s) | Engineering & Cooperative Intervention | ACM Priority Tier | MW Unlocked | Homes Eq. | CapEx / Avoided Loss | Joint `IBN` Anchor |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **`DON-01`** | **Hoogeveen (Buitenvaart & Krakeel)** (`HGV`) | Hoogeveen OS Riegmeer (RENDO Enclave) GTO + 12 MWh BESS & Krakeel Wijk Flex | `Cat 1 (Congestieverzachter) + Cat 3 (Woningbouw)` | **`+18.5 MW`** | `2,400` | `€8.4M` / `€31.2M` | `HGV-i1 (2027) / NB-WT-i1 (2029)` |
| **`DON-02`** | **Meppel (Nieuwveense Landen & Oevers)** (`MP`) | Meppel Nieuwveense Landen (3,200 Homes) Thermal Buffer + Scania MCS TDTR | `Cat 2 (Zorg/Scholen) + Cat 3 (Woningbouw)` | **`+22.0 MW`** | `3,200` | `€11.2M` / `€38.5M` | `MP-i1 (2027) / NB-MPN-i1 (2028)` |
| **`DON-03`** | **Steenwijkerland (Steenwijk, Vollenhove & Zwartsluis)** (`SW,VLH,ZS`) | Steenwijk (RENDO Enclave SW) Cable Pooling + Groot Verlaat Power-to-Heat | `Cat 2 (Zorg) + Cat 3 (Woningbouw)` | **`+11.4 MW`** | `1,650` | `€4.9M` / `€19.8M` | `ZS-i1 (2029) / SW-i1 (2031) / VLH-i1 (2032)` |
| **`DON-04`** | **Emmen (EMMTEC, Bargermeer & Veenoord)** (`VO,EMW,BGMR,KZVZ`) | EMMTEC Emmen & Veenoord (VO/EMW) Industrial GTO + GZI Next H2 Flex | `Cat 1 (Systeembijdrage / Elektrolyse)` | **`+28.0 MW`** | `1,100` | `€16.5M` / `€44.0M` | `BGMR-i1 (2029) / VO-i1 & EMW-i1 (2030–2031)` |
| **`DON-05`** | **Hardenberg & Dedemsvaart (Vechtdal)** (`HDB,DDV`) | Hardenberg Blokstroom Shift + Dedemsvaart WKK Winter Dunkelflaute Support | `Cat 1 (Winterpiek) + Cat 3 (Woningbouw)` | **`+14.8 MW`** | `1,850` | `€6.8M` / `€25.4M` | `HDB-i1 (2027) / DDV-i1 (2029) / NB-HDB-i1 (>2035)` |
| **`DON-06`** | **Ommen (Ommen Dante MS-Ring)** (`OMD`) | Ommen Dante (8,958 MWh Flex) Automated MS-Net Omzwaaien + Agro-BESS | `Cat 1 (Netverzwaring & Flex)` | **`+16.2 MW`** | `1,900` | `€4.2M` / `€27.6M` | `OMD-i1 (2028)` |
| **`DON-07`** | **Coevorden (Europark & Leeuwerikenveld)** (`CVD`) | Coevorden (>2035 IBN Cliff Bridge) Thermal Steam Battery + Biogas Flex | `Cat 1 + Cat 3 (Krimp-/Grensregio Leefbaarheid)` | **`+13.5 MW`** | `1,250` | `€7.6M` / `€22.1M` | `NB-CVD-i1 (>2035 — critical 9-yr bridge)` |
| **`DON-08`** | **Midden-Drenthe (Beilen & Wijster)** (`BL,GLTK`) | Wijster (NB-WT-i1) Substation + Attero/FrieslandCampina Circular MVR Hub | `Cat 1 (Structurele Netverzwaring Noord-Zuid)` | **`+19.4 MW`** | `1,500` | `€12.8M` / `€30.8M` | `GLTK-i1 (2029) / NB-WT-i1 (2029) / BL-i1 (2030)` |
| **`DON-09`** | **Assen (Marsdijk, Zeyerveen & Kloosterveen III)** (`MAK,ZYV`) | Assen Acute Care/Security Priority (ACM Cat 2) + Kloosterveen III Smart EV | `Cat 2 (Acute Zorg & Veiligheid) + Cat 3 (Woningbouw)` | **`+17.0 MW`** | `2,950` | `€9.1M` / `€32.0M` | `ZYV-i1 (Oct 2026) / MAK-i1 (2031) / NB-ASN-i1* (2035)` |
| **`DON-10`** | **Zwolle (Hessenpoort CEURZ & Stadshagen)** (`ZLH,ZLF,ZLW`) | Zwolle Hessenpoort CEURZ (20 MW BESS + H2-GO) & Berkummerbroekweg Spine | `Cat 1 + Cat 3 (NOVEX Grootschalige Woningbouw)` | **`+31.5 MW`** | `4,100` | `€18.4M` / `€54.6M` | `ZLF-i2 (2029) / ZLH-i1 (2030) / NB-ZLB-i1 (2032)` |

### Baseline Data Reconciliation: Official HackPack `v0.8` vs. H1-2026 Primary Filings

| ID | Metric / Parameter | HackPack `v0.8` Value | Canonical Suite Baseline (`H1-2026` / `IP2026`) | Methodological Reconciliation |
| :--- | :--- | :--- | :--- | :--- |
| **`REC-01`** | **Regional DSO Large-User Demand Queue (Afname)** | >14.000 unieke aanvragen (~9.130 MW) | 15.106 DSO aanvragen (9,99 GW) in H1-2026; 11.128 GV-wachtenden incl. opwek bij Enexis | HackPack p. 5 cites the end-2025/early-2026 NBNL snapshot (>14k / 9.13 GW); by H1-2026 NBNL recorded 15,106 regional DSO demand requests (9.99 GW). |
| **`REC-02`** | **Regional DSO Feed-In Queue (Invoeding / Opwek)** | >8.500 unieke aanvragen (~4.590 MW) | 72,14% PC6 opwek-slot (98,6% bij Enexis); 75,98 GW bruto totaalwachtrij incl. TenneT HS/BESS | Regional DSO feed-in queue (>8,500 / 4.59 GW) sits alongside tens of GW queued directly on TenneT HV/EHV (75.98 GW gross combined; ~12-16 GW net physical). |
| **`REC-03`** | **Annual Grid CapEx & 2040 System Investment** | >€8 miljard per jaar door netbeheerders | >€8B–€9B/jr nu; €195B–€206B cumulatief t/m 2040 (IBO); >€22B Enexis IP 2026–2035 | 100% aligned: combined TenneT + DSO annual CapEx exceeds €8B/yr today and totals €195B cumulative to 2040 per the Dutch government IBO study. |
| **`REC-04`** | **Permitting vs. Physical Construction Lead Time** | 5 tot 7 jaar aan procedures vóór de schop de grond in gaat | 8–12 jaar totale HS/MS doorlooptijd (5–7 jr ruimtelijk/stikstof/bezwaar + 2–3 jr bouw); 84% IBN >= 2030 | Directly explains Track 4 and the 2030 IBN cliff: spatial zoning, nitrogen (AERIUS), and appeals consume 5-7 years before 2-3 years of physical assembly. |
| **`REC-05`** | **Economic Welfare Loss (€/MWh & €B/yr)** | Ecorys: duizenden euro's welvaartsverlies per niet-geleverde MWh (IT, hightech, zakelijke dienstverlening) | Ecorys/VNO-NCW: €1.400–€3.800/MWh gemitigeerd; BCG/TNO/NBNL: €10B–€40B/jr (~€25B/jr midden) | Cite both Ecorys's micro unit-welfare loss (thousands of €/MWh in high-tech/IT/services) and the €10B-€40B/yr national macro damage range. |
| **`REC-06`** | **ACM Societal Prioritization Framework (Mid-2026)** | Van 'wie het eerst komt, wie het eerst maalt' naar voorrang voor acute zorg, veiligheid en basale woningbouw | ACM Prioriteringskader 2026: Cat 1 Congestieverzachters, Cat 2 Veiligheid/Zorg/Scholen, Cat 3 Woningbouw | Foundational legal pillar for Track 5: following the CBb annulment of the 2024 draft, ACM's revised mid-2026 framework prioritizes grid-relievers, acute care/security, and housing. |
| **`REC-07`** | **DON-Regio Operators & Net-op-Net Enclaves** | DON-regio (Zuid-Drenthe & Noord-Overijssel): samenwerking TenneT, Enexis en N.V. RENDO | 21 DON-corridor HS/MS-stations (12 Drenthe + 9 Noord-OV) incl. RENDO-enclaves Hoogeveen (HGV) & Steenwijk (SW) | N.V. RENDO operates ~42,000 electricity connections (58.7% demand lock, 100% feed-in lock) as a net-op-net enclave fed via Enexis/TenneT Hoogeveen and Steenwijk. |
| **`REC-08`** | **Paper GTV Hoarding (GOTORK) vs. Physical Peak** | Gecontracteerd vermogen (GTV) op papier volledig vergeven terwijl kabels gemiddeld deels onbenut zijn | 25%–45% gem. jaarbelasting vs. >100% piek; ACM GOTORK maakte al 2.986 MW onbenut GTV vrij | ACM GOTORK ('use-it-or-lose-it', 2,986 MW reclaimed) and GTO group contracts (3.2x GTV utilization at Pannenweg II) unlock paper scarcity without digging. |

---

## 6. Complete Province-by-Province Register of All `119` Enexis HS/MS Stations

### Noord-Brabant — `34 records (34 physical)` (`725.0 MW` '26 *Afname* → `1,578.1 MW` '35)

- **Grid Corridor:** Regio Zuid (TenneT 150 kV Pockets & 380 kV Backbone) • **Expansions:** `43` • **New Stations:** `13` • **2026 Flex Need:** `434,738 MWh` (`338,490 MWh` in 2030; `39,273 MWh` in 2035)
- **Primary Bottlenecks:** Moerdijk (124,516 MWh Afname flex, 66.1 MW deficit), Geertruidenberg (68.3 MW, 66,976 MWh), Oosteind (54.0->102.4 MW), Roosendaal (50.0 MW, 61,687 MWh), Eindhoven West* (46.9->101.5 MW), Maarheeze (39.6 MW), Eindhoven Noord (38.4 MW), Bergen op Zoom (35.0 MW), Hapert* (local Blok A en B withdrawn 19-10-2026 after HPT-i1* upgrade; 279.6 MW Opwek deficit & 39,273 MWh in 2035), 's-Hertogenbosch Noord (19.2->107.6 MW; mandatory CM & winter watchlist).
- **Coupled Industrial Demand Drivers:** Port of Moerdijk [Mixed TSO+DSO] (Shell, Ardagh Glass, Cosun: ~210 MW -> +950 MW), Brainport Eindhoven [Mixed TSO+DSO] (ASML Project Beethoven, DAF, VDL: ~190 MW -> +650 MW), West/Midden-Brabant (NexPoint Materials ex-SABIC Aug 2026, Cargill, Isover: ~160 MW -> +390 MW), Noordoost-Brabant [Enexis MS] (FrieslandCampina, Mars, Organon: ~135 MW -> +280 MW), Kempen/Budel (Nyrstar 150kV flexible zinc + KBP Hapert 18-firm GTO: ~195 MW -> +180 MW).

| Substation (`Code` & Hardware Flags) | MS Tier | Scarcity (`Enexis` / `TenneT` *Afname*) | *Afname* Deficit (`1st` → `'35 MW`) | *Opwek* `'35 MW` | `2026` Flex (`MWh`) | Joint `IBN` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **Geertruidenberg** (`GT`) | `10kV` | Fase 0 / Fase 2 met CM | `68.3` → `66.9` | `0.0` | `66,976` | `2030` |
| **Moerdijk** (`MDK`) | `10/30kV` | Fase 0 / Fase 2 met CM | `66.1` → `38.0` | `0.0` | `124,516` | `2027 / 2032 / 2033` |
| **Oosteind** (`OTD`) | `10kV` | Fase 0 / Fase 2 met CM | `54.0` → `102.4` | `16.1` | `61,478` | `2031` |
| **Roosendaal** (`RSD`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `50.0` → `52.4` | `0.0` | `61,687` | `2029 / >2035` |
| **Eindhoven West*** (`EHVW`) | `10kV` | Fase 1a / Fase 2 met CM | `46.9` → `101.5` | `27.7` | `6,434` | `2027 / 2030 / 2033` |
| **Maarheeze** (`MZ`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `39.6` → `38.5` | `23.3` | `23,111` | `2028` |
| **Eindhoven Noord** (`EHVN`) | `10kV` | Fase 0 / Fase 2 met CM | `38.4` → `81.8` | `0.0` | `19,481` | `2027 / 2033` |
| **Hapert*** (`HPT`) | `10/20kV` | Fase 2 met CM / Fase 2 met CM | `34.7` → `65.7` | `279.6` | `2,939` | `2026 / 2031 / 2035` |
| **Bergen op Zoom** (`BOZ`) | `10kV` | Fase 0 / Fase 2 met CM | `35.0` → `3.2` | `0.0` | `16,519` | `2030` |
| **Helmond Zuid*** (`HMZ`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `32.1` → `94.7` | `70.5` | `8,291` | `2029 / >2035` |
| **Breda*** (`BD`) | `10kV` | Fase 0 / Fase 2 met CM | `29.5` → `65.2` | `0.0` | `10,566` | `2028` |
| **Uden** (`UD`) `[Bay-Shortage]` | `10kV` | Fase 2 met CM / Fase 2 met CM | `20.1` → `75.6` | `146.4` | `6,542` | `2031 / >2035` |
| **Tilburg Noord*** (`TBN`) | `10/20kV` | Fase 2 met CM / Fase 2 met CM | `20.2` → `80.3` | `37.4` | `1,758` | `2029 / 2031` |
| **'s-Hertogenbosch Noord** (`HTN`) | `10kV` | Fase 0 / Fase 2 met CM | `19.2` → `107.6` | `30.1` | `2,765` | `2028 / 2033` |
| **Eerde** (`ERD`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `17.6` → `65.8` | `71.3` | `4,252` | `2028 / >2035` |
| **Etten** (`ETN`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `18.0` → `20.1` | `0.3` | `2,886` | `2028 / >2035` |
| **Princenhage*** (`PCH`) | `10kV` | Fase 0 / Fase 2 met CM | `16.8` → `34.8` | `0.0` | `445` | `2031 / >2035` |
| **Oss** (`OS`) `[Bay-Shortage]` | `10kV` | Fase 0 / Fase 2 met CM | `15.4` → `67.8` | `88.0` | `3,164` | `2028 / 2030 / >2035` |
| **Boxtel** (`BXT`) | `10kV` | Fase 0 / Fase 2 met CM | `14.0` → `28.7` | `26.1` | `2,284` | `2030 / 2032` |
| **Tilburg West*** (`TBW`) | `10/20kV` | Fase 0 / Fase 2 met CM | `12.6` → `6.9` | `0.0` | `1,398` | `2030` |
| **Haps** (`HPS`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `10.8` → `42.8` | `96.9` | `1,278` | `2028 / 2030 / 2034` |
| **Waalwijk** (`WW`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `11.7` → `75.5` | `0.0` | `2,182` | `2030 / 2035` |
| **Best*** (`BT`) | `10kV` | Fase 0 / Fase 2 met CM | `10.7` → `69.1` | `57.0` | `650` | `2028 / 2032` |
| **Tilburg Zuid*** (`TBZ`) | `10/20kV` | Fase 2 met CM / Fase 2 met CM | `10.8` → `76.6` | `44.8` | `924` | `2027 / 2032` |
| **Eindhoven Oost** (`EHVO`) | `10kV` | Fase 0 / Fase 2 met CM | `10.9` → `59.1` | `0.0` | `956` | `2030` |
| **'s-Hertogenbosch West** (`HTW`) | `10kV` | Fase 0 / Fase 2 met CM | `9.3` → `28.9` | `20.9` | `60` | `2032 / 2033` |
| **Aarle Rixtel** (`ARI`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `7.3` → `10.5` | `72.5` | `1,189` | `2030 / >2035` |
| **Biesbosch** (`BBS`) | `10kV` | Fase 0 / Fase 2 met CM | `3.6` → `11.3` | `4.8` | `0` | `2030` |
| **Tilburg Centrum** (`TBC`) | `10kV` | Fase 0 / Fase 2 met CM | `2.2` → `5.2` | `0.0` | `0` | `n.n.b.` |
| **Woensdrecht** (`WDT`) `[Bay-Shortage]` | `10/20kV` | Fase 0 / Fase 2 met CM | `2.0` → `0.2` | `16.8` | `0` | `2027 / 2034` |
| **Helmond Oost** (`HMO`) | `10/20kV` | Fase 0 / Fase 2 met CM | `1.4` → `0.0` | `0.0` | `7` | `2032` |
| **Eindhoven Zuid*** (`EHVZ`) | `10kV` | Fase 0 / Fase 2 met CM | `0.2` → `0.0` | `0.0` | `0` | `2030` |
| **Cuijk** (`CU`) `[Bay-Shortage]` | `10kV` | Fase 0 / Fase 2 met CM | `0.1` → `1.0` | `0.0` | `0` | `2033` |
| **Dinteloord** (`DTO`) `[Bay-Shortage]` | `20kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2028` |

### Limburg — `27 records (27 physical)` (`222.7 MW` '26 *Afname* → `467.0 MW` '35)

- **Grid Corridor:** Regio Zuid (TenneT 150 kV & Maasbracht 380 kV) • **Expansions:** `33` • **New Stations:** `8` • **2026 Flex Need:** `59,127 MWh` (`29,062 MWh` in 2030; `49,230 MWh` in 2035)
- **Primary Bottlenecks:** Buggenum* (#1 single-station MW deficit: 119.2 MW in 2026 -> 151.9 MW in 2035; 36,309 MWh Afname flex), Horst* (26.8->45.5 MW; 11,585->24,582 MWh), Heer Maastricht (15.6->32.2 MW), Terwinselen (12.8->64.2 MW), Venray* (#1 Opwek flex in 2035: 48,313 MWh, 28.6->173.4 MW), Maasbracht (20.4->115.5 MW Opwek; 93 vs 43 MW), Boekend (Enexis CM withdrawn 25-11-2022 on TSO handover to TenneT).
- **Coupled Industrial Demand Drivers:** Chemelot Industrial Park [Private GDS + TenneT 150/380kV] (AEQUITA ex-SABIC Olefins 4 & polymers Sep 2026 [Olefins 3 closed Apr 2024; Fuenix bankrupt Jul 2025; 3 Fibrant plants closed Oct 2025], OCI Nitrogen / Agrofert Jun 2026: ~170 MW -> +1,000 MW on new 380/150kV Graetheide), Central Limburg [Mixed TSO+DSO] (Rockwool electric furnaces, Smurfit Paper, plus Enexis's 1st regular GTO at Pannenweg II Nederweert on Station Weert: ~95 MW -> +210 MW), Greenport Venlo [Enexis MS] (~110 MW -> +240 MW), Maastricht Paper/Glass (~70 MW -> +145 MW).

| Substation (`Code` & Hardware Flags) | MS Tier | Scarcity (`Enexis` / `TenneT` *Afname*) | *Afname* Deficit (`1st` → `'35 MW`) | *Opwek* `'35 MW` | `2026` Flex (`MWh`) | Joint `IBN` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **Buggenum*** (`BUGG`) | `10/20kV` | Fase 0 / Fase 2 met CM | `119.2` → `151.9` | `0.0` | `36,309` | `2026 / 2033` |
| **Horst*** (`HRST`) | `10kV` | Fase 0 / Fase 2 met CM | `26.8` → `45.5` | `66.4` | `11,585` | `2030 / 2035` |
| **Heer (Maastricht)** (`HEER`) | `10kV` | Fase 0 / Fase 2 met CM | `15.6` → `32.2` | `3.3` | `160` | `2028 / 2034` |
| **Terwinselen** (`TERW`) | `10kV` | Fase 0 / Fase 2 met CM | `12.8` → `64.2` | `0.0` | `2,505` | `2029` |
| **Venray*** (`VENR`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `11.0` → `0.0` | `173.4` | `4,238` | `2029 / 2035` |
| **Nederweert*** (`NEDW`) | `10kV` | Fase 1a / Fase 2 met CM | `11.0` → `0.0` | `17.6` | `1,015` | `2029 / 2031` |
| **Limmel* (Maastricht)** (`LIMM`) | `10/50kV` | Fase 0 / Fase 2 met CM | `9.7` → `0.0` | `0.0` | `1,705` | `2027 / 2034` |
| **Lutterade (Geleen)** (`LUTT`) | `10kV` | Fase 0 / Fase 2 met CM | `8.2` → `47.8` | `0.0` | `457` | `2027 / 2032` |
| **Boekend (Venlo)** (`BOEK`) | `10kV` | Fase 0 / Fase 2 met CM | `5.3` → `0.0` | `0.0` | `0` | `2033` |
| **Beek** (`BEEK`) | `10kV` | Fase 0 / Fase 2 met CM | `4.3` → `0.0` | `0.0` | `0` | `2025 / 2032` |
| **Helden** (`HELD`) | `10kV` | Fase 0 / Fase 2 met CM | `3.1` → `0.0` | `12.4` | `0` | `2030 / >2035` |
| **Schoonbron*** (`SBRN`) | `10kV` | Fase 0 / Fase 2 met CM | `3.0` → `0.0` | `7.5` | `0` | `2032` |
| **Huskensweg (Beersdal)** (`HUSK`) | `10kV` | Fase 0 / Fase 2 met CM | `2.6` → `30.3` | `0.0` | `8` | `2032` |
| **Blerick* (Venlo)** (`BLER`) | `10kV` | Fase 0 / Fase 2 met CM | `2.3` → `26.8` | `1.5` | `0` | `2033 / 2034` |
| **Maasbracht** (`MSBT`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `0.5` → `10.5` | `115.5` | `1,144` | `2028 / 2034` |
| **Roermond** (`RMND`) | `10kV` | Fase 0 / Fase 2 met CM | `1.4` → `1.4` | `0.0` | `0` | `2034` |
| **Belfeld** (`BELF`) | `10kV` | Fase 0 / Fase 2 met CM | `0.8` → `4.4` | `28.4` | `1` | `2032 / >2035` |
| **Treebeek*** (`TRBK`) | `10kV` | Fase 0 / Fase 2 met CM | `0.7` → `34.8` | `36.4` | `0` | `2028 / 2034` |
| **Gennep** (`GENN`) | `10kV` | Fase 0 / Fase 2 met CM | `1.0` → `0.0` | `0.0` | `0` | `2034` |
| **Weertheide*** (`WRTH`) | `10kV` | Fase 0 / Fase 2 met CM | `0.8` → `0.0` | `0.0` | `0` | `2031` |
| **Born** (`BORN`) | `10kV` | Fase 0 / Fase 2 met CM | `0.7` → `0.0` | `0.0` | `0` | `2030 / 2034` |
| **Merum*** (`MRUM`) | `10kV` | Fase 0 / Fase 2 met CM | `0.4` → `0.0` | `0.0` | `0` | `2033 / >2035` |
| **Witte Vrouwenveld (Maastricht)** (`WVV`) | `10kV` | Fase 0 / Fase 2 met CM | `0.2` → `0.0` | `0.0` | `0` | `2034` |
| **Maalbroek (Roermond)** (`MLBK`) | `10kV` | Fase 0 / Fase 2 met CM | `0.1` → `17.2` | `0.0` | `0` | `2026 / 2033 / >2035` |
| **Kelpen** (`KELP`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `0.0` → `0.0` | `9.7` | `0` | `2033` |
| **Boschpoort (Maastricht West)** (`BOSP`) | `10kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2034` |
| **Californie (Venlo)** (`CALF`) `[Bay-Shortage]` | `20kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2034` |

### Overijssel — `31 records (31 physical)` (`142.4 MW` '26 *Afname* → `439.4 MW` '35)

- **Grid Corridor:** Regio Noord (TenneT 110 kV & 380 kV) • **Expansions:** `31` • **New Stations:** `7` • **2026 Flex Need:** `47,593 MWh` (`24,425 MWh` in 2030; `1,594 MWh` in 2035)
- **Primary Bottlenecks:** Almelo Urenco (38.6 MW deficit, 29,627 MWh Afname flex in 2026), Ommen Dante (20.8->41.7 MW, 8,981 MWh flex), Zwolle Hessenweg (17.5->31.3 MW in Bijlage 10.2; 134.0 MW req vs 91.4 MW avail in CM report; 13,274 MWh flex in 2030), Zwolle Weteringkade (11.5->33.2 MW), Hengelo Weideweg (6.3->35.5 MW), Almelo Mosterdpot (blok MS00-MS40 withdrawn 16-05-2024 on TenneT HS handover; MST Netdeel 1-3 active; Joint IBN 2030), Steenwijk (withdrawn 25-11-2022 on TenneT handover).
- **Coupled Industrial Demand Drivers:** Twente Salt/Defense/Circular [Mixed TSO+DSO] (Nobian Hengelo MVR & electrolysis, Twence, Thales: ~110 MW -> +160 MW), Regio Zwolle & Hessenpoort Smart Energy Hub [Enexis MS] (CEURZ 14.7 MW cap, 20 MW BESS, H2-GO electrolyzer, Scania Zwolle, Wavin: ~90 MW -> +190 MW), Almelo Urenco & XL Businesspark 7-firm GTO (~75 MW -> +115 MW), Enschede Grolsch & Marssteden [Enexis MS] (~38 MW -> +75 MW; Apollo Vredestein closed Summer 2026).

| Substation (`Code` & Hardware Flags) | MS Tier | Scarcity (`Enexis` / `TenneT` *Afname*) | *Afname* Deficit (`1st` → `'35 MW`) | *Opwek* `'35 MW` | `2026` Flex (`MWh`) | Joint `IBN` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **Almelo Urenco** (`AMLU`) `[Enclave]` | `10kV` | Fase 0 / Fase 2 met CM | `38.6` → `40.8` | `0.0` | `29,627` | `2028 / 2034` |
| **Ommen Dante** (`OMD`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `20.8` → `41.7` | `29.1` | `8,981` | `2028` |
| **Zwolle Hessenweg** (`ZLH`) | `10kV` | Fase 0 / Fase 2 met CM | `17.5` → `31.3` | `0.0` | `2,099` | `2030 / 2032` |
| **Zwolle Weteringkade** (`ZLW`) | `10kV` | Fase 0 / Fase 2 met CM | `11.5` → `33.2` | `0.0` | `1,726` | `2031` |
| **Hardenberg** (`HDB`) | `10kV` | Fase 1a / Fase 2 met CM | `9.1` → `11.5` | `55.2` | `2,361` | `2027 / >2035` |
| **Rijssen** (`RS`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `7.8` → `41.3` | `13.5` | `0` | `2028 / 2034` |
| **Hengelo Bolderhoek** (`HGLB`) | `10kV` | Fase 0 / Fase 2 met CM | `7.6` → `16.3` | `2.2` | `798` | `2028 / 2034` |
| **Hengelo Weideweg** (`HGLW`) | `10kV` | Fase 0 / Fase 2 met CM | `6.3` → `35.5` | `0.0` | `86` | `2028` |
| **Zwolle Frankhuis** (`ZLF`) | `10kV` | Fase 0 / Fase 2 met CM | `5.3` → `14.4` | `0.0` | `0` | `2029` |
| **Enschede Heekstraat** (`ESDH`) | `10kV` | Fase 0 / Fase 2 met CM | `5.1` → `0.3` | `0.0` | `406` | `2030` |
| **IJsselmuiden** (`ISM`) | `10kV` | Fase 0 / Fase 2 met CM | `5.0` → `5.7` | `0.0` | `63` | `2031` |
| **Raalte** (`RT`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `4.4` → `35.9` | `0.0` | `745` | `2027 / >2035` |
| **Enschede Marssteden** (`ESDM`) | `10kV` | Fase 0 / Fase 2 met CM | `2.9` → `18.0` | `0.0` | `118` | `2031 / 2034` |
| **Kampen** (`KP`) | `10kV` | Fase 0 / Fase 2 met CM | `2.9` → `4.8` | `0.0` | `44` | `2032` |
| **Deventer Platvoet** (`DVTP`) | `10kV` | Fase 0 / Fase 2 met CM | `2.3` → `7.7` | `0.0` | `0` | `2028` |
| **Almelo Mosterdpot** (`AMLM`) `[Enclave]` | `10kV` | Fase 0 / Fase 2 met CM | `1.9` → `15.5` | `0.0` | `415` | `2030` |
| **Dedemsvaart** (`DDV`) | `10kV` | Fase 0 / Fase 2 met CM | `1.5` → `0.0` | `0.0` | `0` | `2029` |
| **Deventer Bergweide** (`DVTB`) | `10kV` | Fase 0 / Fase 2 met CM | `0.7` → `20.5` | `52.3` | `105` | `2029 / >2035` |
| **Oldenzaal** (`ODZ`) `[Enclave]` | `10kV` | Fase 0 / Fase 2 met CM | `0.7` → `1.9` | `43.9` | `16` | `2026 / 2029` |
| **Enschede Vechtstraat** (`ESDV`) `[Bay-Shortage]` | `10kV` | Fase 0 / Fase 2 met CM | `0.9` → `4.6` | `0.0` | `0` | `2027 / 2034` |
| **Haaksbergen** (`HBG`) | `10kV` | Fase 0 / Fase 2 met CM | `0.8` → `6.7` | `0.0` | `0` | `2030` |
| **Nijverdal** (`NVD`) | `10kV` | Fase 0 / Fase 2 met CM | `0.7` → `14.7` | `0.0` | `2` | `2026 / 2030` |
| **Vroomshoop** (`VH`) | `10kV` | Fase 1a / Fase 2 met CM | `0.3` → `18.3` | `30.5` | `1` | `2028 / 2034` |
| **Goor** (`GO`) `[Enclave]` | `10kV` | Fase 0 / Fase 2 met CM | `0.6` → `0.0` | `0.0` | `0` | `2030` |
| **Enschede Wesselerbrink** (`ESDW`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `0.3` → `9.0` | `6.3` | `0` | `2029 / 2032 / 2034` |
| **Losser** (`LS`) `[Bay-Shortage]` | `10kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2030 / 2034` |
| **Olst** (`OL`) | `10kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2034` |
| **Steenwijk** (`SW`) `[Enclave]` | `10kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2031` |
| **Tubbergen** (`TBG`) | `10kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2034` |
| **Vollenhove** (`VLH`) | `10kV` | Fase 1 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2032` |
| **Zwartsluis** (`ZS`) | `10kV` | Fase 0 / Fase 2 met CM | `0.0` → `9.8` | `0.0` | `0` | `2029` |

### Groningen — `15 records (14 physical: VVL10/20 co-located)` (`110.4 MW` '26 *Afname* → `202.4 MW` '35)

- **Grid Corridor:** Regio Noord (TenneT 110 / 220 / 380 kV) • **Expansions:** `13` • **New Stations:** `6` • **2026 Flex Need:** `43,006 MWh` (`102,772 MWh` in 2030; `0 MWh` in 2035)
- **Primary Bottlenecks:** Vierverlaten 10 (33.0->82.5 MW deficit; 86 MW req vs 86 MW avail in Blok MS70; 22,257 MWh flex in 2026 -> 99,179 MWh in 2030!), Stadskanaal (27.5 MW deficit, 15,716 MWh flex), Weiwerd (19.0 MW purely local Enexis Afname deficit; 617 vs 501 MW Opwek), Winsum-Ranum (14.3->38.5 MW; Blok MS10 local CM withdrawn 19-10-2026 after upgrade), Kropswolde (4.2 MW A '26 / 1.8 MW O '32).
- **Coupled Industrial Demand Drivers:** Eemshaven & Oostpolder Hub [TenneT EHV/HS Direct] (Google Data Center, RWE, 4.7-5.7 GW offshore wind & GW-scale H2 electrolyzers: ~250 MW -> +3,500 MW), Chemport Europe Delfzijl [Private GDS + TenneT/Enexis] (Nobian, ESD-SIC, DeltaNor e-methanol; BioMCN mothballed Jul 2021 & sold to Methanex 2025: ~220 MW -> +850 MW), East Groningen Board/Starch (~85 MW -> +190 MW), Groningen West Agro (~45 MW -> +110 MW).

| Substation (`Code` & Hardware Flags) | MS Tier | Scarcity (`Enexis` / `TenneT` *Afname*) | *Afname* Deficit (`1st` → `'35 MW`) | *Opwek* `'35 MW` | `2026` Flex (`MWh`) | Joint `IBN` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **Vierverlaten 10** (`VVL10`) | `10/20kV` | Fase 0 / Fase 2 met CM | `33.0` → `82.5` | `25.1` | `22,257` | `2032 / 2034 / >2035` |
| **Stadskanaal** (`SKN`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `27.5` → `0.0` | `0.0` | `15,716` | `2027` |
| **Weiwerd** (`WEW`) `[Bay-Shortage]` | `20kV` | Fase 2 met CM / Fase 0 | `19.0` → `0.0` | `0.0` | `1,055` | `2032` |
| **Winsum-Ranum** (`WSMR`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `14.3` → `38.5` | `29.3` | `2,786` | `2027 / 2030` |
| **Groningen Bornholmstraat** (`GNBH`) | `10kV` | Fase 1 / Fase 2 met CM | `7.3` → `28.6` | `60.6` | `611` | `2028` |
| **Groningen Heemskerkstraat** (`GNHK`) | `10kV` | Fase 0 / Fase 2 met CM | `4.6` → `17.7` | `0.0` | `218` | `n.n.b.` |
| **Kropswolde** (`KWD`) | `10kV` | Fase 0 / Fase 2 met CM | `4.2` → `0.0` | `0.0` | `206` | `2029 / 2035` |
| **Winschoten** (`WS`) | `10kV` | Fase 0 / Fase 2 met CM | `2.1` → `14.4` | `0.0` | `0` | `2030` |
| **Groningen Bloemsingel** (`GNBS`) | `10kV` | Fase 0 / Fase 2 met CM | `1.7` → `3.7` | `0.0` | `0` | `2031` |
| **Groningen Hunze** (`GNHU`) | `10kV` | Fase 0 / Fase 2 met CM | `1.1` → `17.0` | `0.0` | `0` | `2026 / 2030` |
| **Meeden** (`MEE`) | `20kV` | Fase 1a / Fase 0 | `0.3` → `0.0` | `0.0` | `0` | `2035` |
| **Veendam** (`VDM`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `0.2` → `0.0` | `0.0` | `157` | `2029` |
| **Eemshaven Oost** (`EHAVO`) `[Bay-Shortage]` | `20kV` | Fase 1a / Fase 0 | `0.0` → `0.0` | `3.8` | `0` | `2034` |
| **Eemshaven Midden** (`EHAVM`) `[Bay-Shortage]` | `10kV` | Fase 0 / Fase 1 | `0.0` → `0.0` | `0.0` | `0` | `2034` |
| **Vierverlaten 20** (`VVL20`) | `20kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2029` |

### Drenthe — `12 records (12 physical)` (`52.1 MW` '26 *Afname* → `165.9 MW` '35)

- **Grid Corridor:** Regio Noord (TenneT 110 kV & 220 kV) • **Expansions:** `10` • **New Stations:** `8` • **2026 Flex Need:** `11,921 MWh` (`11,071 MWh` in 2030; `95 MWh` in 2035)
- **Primary Bottlenecks:** Meppel (20.4->46.2 MW deficit, 7,790 MWh Afname flex in 2026), Veenoord (15.8->29.7 MW deficit, 2,593->7,372 MWh flex), Zeyerveen Assen (5.8 MW local Enexis Blok MS10 deficit withdrawn 19-10-2026 after ZYV-i1 completion), Marsdijk Assen (4.9->30.8 MW A, 47.9 MW O; 61 vs 56 MW), Hoogeveen (4.8->34.3 MW A, 0.9->71.1 MW O; 70 vs 62 MW), Emmen Weerdinge (0.5->11.0 MW A, 7.7->65.3 MW O).
- **Coupled Industrial Demand Drivers:** EMMTEC Industry & Business Park Emmen [Private GDS + TenneT/Enexis] (Envalior, Teijin Aramid, Senbis, GETEC / GZI Next H2: ~65 MW -> +180 MW), Central Drenthe Dairy & Circular Hub [Mixed TSO+DSO] (FrieslandCampina Beilen, Attero Wijster, Avebe Gasselternijveen: ~55 MW -> +130 MW), South-West Drenthe Estates [Enexis MS + N.V. RENDO OS Riegmeer Hoogeveen enclave] (Solidus Coevorden, Fokker/GKN Hoogeveen, Scania Meppel: ~40 MW -> +95 MW).

| Substation (`Code` & Hardware Flags) | MS Tier | Scarcity (`Enexis` / `TenneT` *Afname*) | *Afname* Deficit (`1st` → `'35 MW`) | *Opwek* `'35 MW` | `2026` Flex (`MWh`) | Joint `IBN` |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **Meppel** (`MP`) | `10kV` | Fase 0 / Fase 2 met CM | `20.4` → `46.2` | `0.0` | `7,790` | `2027 / 2028` |
| **Veenoord** (`VO`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `15.8` → `29.7` | `11.3` | `2,593` | `2031` |
| **Zeyerveen (Assen)** (`ZYV`) | `10kV` | Fase 2 zonder CM / Fase 2 met CM | `5.8` → `0.0` | `0.0` | `586` | `2026` |
| **Hoogeveen** (`HGV`) `[Enclave]` | `10kV` | Fase 2 met CM / Fase 2 met CM | `4.8` → `34.3` | `71.1` | `145` | `2027 / 2029` |
| **Marsdijk (Assen)** (`MAK`) | `10kV` | Fase 0 / Fase 2 met CM | `4.9` → `30.8` | `47.9` | `37` | `2031 / 2035` |
| **Emmen Weerdinge** (`EMW`) | `10kV` | Fase 0 / Fase 2 met CM | `0.5` → `11.0` | `65.3` | `290` | `2030 / 2031` |
| **Bargermeer** (`BGMR`) | `10kV` | Fase 1a / Fase 2 met CM | `0.9` → `1.0` | `21.3` | `0` | `2029 / 2031` |
| **Musselkanaal Zandberg** (`MSKZ`) `[Bay-Shortage]` | `10kV` | Fase 0 / Fase 2 met CM | `0.2` → `0.0` | `24.8` | `0` | `2026 / 2030` |
| **Gasselte Kraanlanden** (`GLTK`) | `10kV` | Fase 2 met CM / Fase 2 met CM | `0.4` → `12.9` | `0.0` | `422` | `2029` |
| **Klazienaveen Zwet** (`KZVZ`) | `10kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `32.2` | `58` | `2031` |
| **Beilen** (`BL`) | `10kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `2030 / n.n.b.` |
| **Coevorden** (`CVD`) | `10kV` | Fase 0 / Fase 2 met CM | `0.0` → `0.0` | `0.0` | `0` | `>2035` |
