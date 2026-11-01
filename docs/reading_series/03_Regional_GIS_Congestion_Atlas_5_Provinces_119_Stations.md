# Volume 03: Regional GIS Congestion Atlas — Enexis's Five Provinces, DON-Regio & 119 Substations

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 03 of 07)**  
> **Scope:** OpenStreetMap HV/MS Switchyard Census, Regio Zuid & Regio Noord Cartography, PowerUp Drenthe DON-Regio Case Study & 119-Station Register  
> **Matching Print Edition:** [`03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf`](./03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf) • **Interactive Companions:** [Main Atlas Tab 01 & Tab 04 (`index.html`)](../../index.html) • [PowerUp Drenthe & DON-Regio (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Standalone Map Widget (`assets/enexis_congestion_map_inline_widget.html`)](../../assets/enexis_congestion_map_inline_widget.html) • [Stations CSV (`data/enexis_hs_ms_stations_ip2026_matrix.csv`)](../../data/enexis_hs_ms_stations_ip2026_matrix.csv)  
> **Series Navigation:** [← Vol 02](./02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.md) | [README Index](../../README.md) | [Vol 04 →](./04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.md)
> **Evidence review (30 October 2026):** [Findings and limitations](../fact-check/FINAL_REPORT.md). Source observations, study estimates and authored scenarios are different evidence classes. Postcode percentages and unsourced market-share estimates remain unverified; simulations are not field results.


---

## 1. Station Reference Locations and Spatial Checks (`119` Records)

The station capacity and flexibility fields were reconciled against the official IP 2026 appendices. The **119 assessment records represent 118 physical locations**. Coordinates provide approximate reference locations; province-membership checks do not establish survey accuracy or zero-metre parcel error. Appendix 10.4 contains 118 scarcity entries: the local Vierverlaten 20 status is inherited from Vierverlaten 10 and must be distinguished from a directly published entry.

Four structural insights govern spatial interpretation across the `119` records:
1. **119 assessment records at 118 locations:** Vierverlaten 10 kV and 20 kV share a mapped site. This record count does not establish 120 commissioned operational stations; additional project status requires dated operator evidence.
2. **Upstream constraints:** The official scarcity appendix has **114/118 TenneT phase-2 demand entries**. Including the inherited Vierverlaten 20 record gives **115/119** locally. Of 83 locally phase-0 records, 82 have TenneT phase 2; **Eemshaven Midden has TenneT phase 1**. The locally scarce records with TenneT phase 0 are **Eemshaven Oost, Meeden and Weiwerd**.
3. **Switchgear bay constraints (`12` stations):** The 17 directional records concern `EHAVM`, `EHAVO`, `WEW`, `MSKZ`, `ESDV`, `LS`, `CU`, `DTO`, `OS`, `UD`, `WDT` and `CALF`. Energy redispatch cannot itself create a physical switchgear bay; connection solutions require station-specific engineering.
4. **Embedded *Net-op-Net* Regional DSO Enclaves (`6` Interface Stations):** Six Enexis stations feed downstream municipal DSOs: **Coteq Netbeheer** behind `Almelo Mosterdpot (AMLM)`, `Almelo Urenco (AMLU)`, `Goor (GO)`, and `Oldenzaal (ODZ)`; and **N.V. RENDO** behind `Hoogeveen (HGV / OS Riegmeer)` and `Steenwijk (SW)`.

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

The [hackathon preparation page](../../pages/powerup_drenthe.html) paraphrases the five broad public tracks of **PowerUp Drenthe, 12–13 November 2026**, a 30-hour online event. The [official portal](https://www.powerup-drenthe.nl/) names Provincie Drenthe, TenneT, Enexis, RENDO and Netbeheer Nederland as partners. It does not establish the repository's former per-track owner mapping, exact clock timetable, submission format or formal scoring weights. Participant-pack contents and eligibility of pre-existing work remain unverified.

- **Available evidence:** Coverage percentages have been removed. The page distinguishes public track summaries from authored preparations and lists missing inputs without claiming official readiness scores.
- **Track 5 DON-Regio scenario:** The repository selects 21 core records within the 43 Drenthe/Overijssel records and ten authored work packages. Their sums (+192.3 MW, 21,900 home equivalents, EUR 99.9M assumed CapEx and EUR 326.0M assumed avoided loss) are scenario inputs and outputs, not secured capacity, quotes or measured benefits.
- **Ten bounded hackathon concepts:** The [focused review and preserved ballots](../fact-check/hackathon/FINAL_REPORT.md) assess WIN-01..WIN-10 for an expert team using public or synthetic data. No AERIUS zero-deposition finding, field compression benefit, subsidy award or winning probability is established. Final group votes are separate from adjustable personal preference scores.

![Figure 27 — Public Hackathon Tracks and Illustrative DON Planning Inputs](../../assets/figures/fig27_powerup_drenthe_don_regio_beslismodel_map.svg)

### Five Public Track Summaries and Authored Preparation

Track ownership and detailed challenge briefs require organizer confirmation.

| Track | Public Scope (Paraphrased) | Repository Inputs | Authored Next Step |
| :--- | :--- | :--- | :--- |
| **`TRK-01`** | **Future energy infrastructure** | The repository provides educational network and heat scenarios, not an operational future-grid design. | Suggested application, not an official detailed brief. Choose one small prototype, expose missing inputs and confirm the challenge briefing with the organizer. |
| **`TRK-02`** | **Regional choices** | Published planning fields for 119 station records are available. The map is not a complete electrical network model. | Suggested application, not an official detailed brief. Choose one small prototype, expose missing inputs and confirm the challenge briefing with the organizer. |
| **`TRK-03`** | **Economic development within limits** | Company loads are authored estimates. A demonstration can use synthetic hourly profiles; a real GTO requires separate agreements. | Suggested application, not an official detailed brief. Choose one small prototype, expose missing inputs and confirm the challenge briefing with the organizer. |
| **`TRK-04`** | **Faster development with people and nature** | Public map layers can help compare alternatives. Permitting, acoustics, ecology and nitrogen require their own data and assessments. | Suggested application, not an official detailed brief. Choose one small prototype, expose missing inputs and confirm the challenge briefing with the organizer. |
| **`TRK-05`** | **Prioritizing measures** | 43 Drenthe and Overijssel stations provide context; 21 records form an authored DON selection. Work packages and weights are illustrative. | Suggested application, not an official detailed brief. Choose one small prototype, expose missing inputs and confirm the challenge briefing with the organizer. |

### Illustrative Planning Exercise — Ten Geographic Scenarios

All numerical package inputs are authored. They are not operator project commitments, legal priority decisions, capacity awards or cost quotations. Geographic proximity does not establish an electrical boundary; Enexis IP2026 distinguishes Wijster (TenneT/Enexis, no RENDO role) from Riegmeer (RENDO, no Enexis role).

| Package | Geographic Context | Illustrative Scenario | Assumed MW | Assumed CapEx |
| :--- | :--- | :--- | :---: | :---: |
| **`DON-01`** | **Hoogeveen (Buitenvaart & Krakeel)** (`HGV`) | Hoogeveen: illustrative group profiles and heat demand | `18.5` | `€8.4M` |
| **`DON-02`** | **Meppel (Nieuwveense Landen & Oevers)** (`MP`) | Meppel: illustrative housing and charging profiles | `22.0` | `€11.2M` |
| **`DON-03`** | **Steenwijkerland (Steenwijk, Vollenhove & Zwartsluis)** (`SW,VLH,ZS`) | Steenwijkerland: illustrative generation and heat demand | `11.4` | `€4.9M` |
| **`DON-04`** | **Emmen (EMMTEC, Bargermeer & Veenoord)** (`VO,EMW,BGMR,KZVZ`) | Emmen: illustrative industrial flexibility options | `28.0` | `€16.5M` |
| **`DON-05`** | **Hardenberg & Dedemsvaart (Vechtdal)** (`HDB,DDV`) | Hardenberg and Dedemsvaart: illustrative winter profiles | `14.8` | `€6.8M` |
| **`DON-06`** | **Ommen (Ommen Dante MS-Ring)** (`OMD`) | Ommen: illustrative storage and network questions | `16.2` | `€4.2M` |
| **`DON-07`** | **Coevorden (Europark & Leeuwerikenveld)** (`CVD`) | Coevorden: illustrative heat storage and backup fuel | `13.5` | `€7.6M` |
| **`DON-08`** | **Midden-Drenthe (Beilen & Wijster)** (`BL,GLTK`) | Midden-Drenthe: illustrative heat and investment comparison | `19.4` | `€12.8M` |
| **`DON-09`** | **Assen (Marsdijk, Zeyerveen & Kloosterveen III)** (`MAK,ZYV`) | Assen: illustrative demand profiles and social preferences | `17.0` | `€9.1M` |
| **`DON-10`** | **Zwolle (Hessenpoort CEURZ & Stadshagen)** (`ZLH,ZLF,ZLW`) | Zwolle: illustrative flexibility and investment dependencies | `31.5` | `€18.4M` |

### Evidence Notes and Unverified Historical Pack Attribution

| ID | Metric / Parameter | Historical Pack Attribution | Current Source Context | Interpretation Limits |
| :--- | :--- | :--- | :--- | :--- |
| **`REC-01`** | **Regional demand queue / Regionale afnamewachtrij** | Unverified participant-pack attribution | H1 2026: 15,498 regional requests / 9,986 MW requested | The former participant-pack comparison is unverified. The general fact check supports the separately dated H1-2026 regional demand series; requested MW is not simultaneous physical loading. |
| **`REC-02`** | **Queue scope / Wachtrijafbakening** | Unverified participant-pack attribution | Keep regional and TenneT customer groups, direction and date separate | The historical pack comparison is not established. PC6 snapshots are unverified and are not physical capacity measurements. Aggregates do not establish national net GW. |
| **`REC-03`** | **Enexis investment planning / Investeringsplanning** | Unverified participant-pack attribution | IP2026 Table 4.1: EUR 7,370m required vs EUR 6,850m feasible for 2026–2028 | The pack attribution is unverified. Reconciled planning amounts give an approximately EUR 520m gap over 2026–2028; these are not realized expenditure or benefits of this demo. |
| **`REC-04`** | **Project timing / Projectdoorlooptijd** | Unverified participant-pack attribution | Use the relevant project planning record and its status | The former fixed permitting/construction split is not established for these projects. A planning date proves neither a fixed permitting duration nor time saved by a hackathon proposal. |
| **`REC-05`** | **Economic study scope / Economische studies** | Unverified participant-pack attribution | BCG 2024: conditional EUR 10–40bn/year opportunity; not measured annual loss | The pack comparison is unverified. BCG and Ecorys use different scenarios and definitions; do not add their results or allocate national amounts to a station without a project model. |
| **`REC-06`** | **Priority framework / Prioriteringskader** | Unverified participant-pack attribution | Category 1: congestion relief; 2: safety; 3: basic needs including education and housing | The pack attribution and former effective-date claim are not used as evidence here. Education belongs in Category 3. Eligibility conditions and application assessment still apply; the framework does not authorize an authored neighborhood or investment ranking. |
| **`REC-07`** | **Authored DON selection / Eigen DON-selectie** | Unverified participant-pack attribution | 43 Drenthe/Overijssel context records; 21 selected core records (12 Drenthe + 9 Overijssel) | This is the repository selection, not a complete electrical DON network model. Geography establishes no feeder connection, access right or currently available capacity. The former pack attribution is unconfirmed. |
| **`REC-08`** | **GOTORK pilot / GOTORK-proef** | Unverified participant-pack attribution | Enexis 2025: over 26 MW contractual reduction across six of fourteen approached customers | The reported pilot result is separate from the unconfirmed pack comparison. A conditional contractual reduction is not guaranteed physical network gain or evidence of capacity at other customers. |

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
- **Coupled Industrial Demand Drivers:** Twente Salt/Defense/Circular [Mixed TSO+DSO] (Nobian Hengelo MVR & electrolysis, Twence, Thales: ~110 MW -> +160 MW), Regio Zwolle & Hessenpoort Smart Energy Hub [Enexis MS] (CEURZ 14.7 MW cap, 20 MW BESS, $\text{H}_2$-GO electrolyzer, Scania Zwolle, Wavin: ~90 MW -> +190 MW), Almelo Urenco & XL Businesspark 7-firm GTO (~75 MW -> +115 MW), Enschede Grolsch & Marssteden [Enexis MS] (~38 MW -> +75 MW; Apollo Vredestein closed Summer 2026).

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
- **Coupled Industrial Demand Drivers:** Eemshaven & Oostpolder Hub [TenneT EHV/HS Direct] (Google Data Center, RWE, 4.7-5.7 GW offshore wind & GW-scale $\text{H}_2$ electrolyzers: ~250 MW -> +3,500 MW), Chemport Europe Delfzijl [Private GDS + TenneT/Enexis] (Nobian, ESD-SIC, DeltaNor e-methanol; BioMCN mothballed Jul 2021 & sold to Methanex 2025: ~220 MW -> +850 MW), East Groningen Board/Starch (~85 MW -> +190 MW), Groningen West Agro (~45 MW -> +110 MW).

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
- **Coupled Industrial Demand Drivers:** EMMTEC Industry & Business Park Emmen [Private GDS + TenneT/Enexis] (Envalior, Teijin Aramid, Senbis, GETEC / GZI Next $\text{H}_2$: ~65 MW -> +180 MW), Central Drenthe Dairy & Circular Hub [Mixed TSO+DSO] (FrieslandCampina Beilen, Attero Wijster, Avebe Gasselternijveen: ~55 MW -> +130 MW), South-West Drenthe Estates [Enexis MS + N.V. RENDO OS Riegmeer Hoogeveen enclave] (Solidus Coevorden, Fokker/GKN Hoogeveen, Scania Meppel: ~40 MW -> +95 MW).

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
