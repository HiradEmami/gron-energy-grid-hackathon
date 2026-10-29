# Volume 06: Solutions Compendium — International Benchmarks, MCDA Top-5 & 33 Interventions

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 06 of 07)**  
> **Scope:** Regime-Matched Triage, 6-Country Benchmarks, MCDA Top-5 Portfolio, TDTR/Blokstroom, GTO Energy Hubs, GOPACS & All 33 Interventions  
> **Matching Print Edition:** [`06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf`](./06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf) • **Interactive Companions:** [Congestion & Top-5 (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Main Atlas Tab 06 (`index.html`)](../../index.html) • [3D Twin (`pages/grid_congestion_3d.html`)](../../pages/grid_congestion_3d.html) • [Solutions Doc (`docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`)](../../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md)  
> **Series Navigation:** [← Vol 05](./05_Network_Topology_AC_DistFlow_and_Power_Electronics.md) | [README Index](../../README.md) | [Vol 07 →](./07_Data_Governance_65_Column_Schema_Audit_and_Glossary.md)


---

## 1. Strategic Triage Principle: Matching Interventions to Station $H_{\text{eq}}$ Regimes

Because **`84%` of major joint TenneT–Enexis HV/MS substation expansions commission in `2030–2035+`**, bridging the `2026–2032` scarcity decade requires deploying the right portfolio of **contractual, market, cooperative, power-electronic, and multi-carrier remedies** matched strictly to each substation's physical bottleneck type:

| Bottleneck Regime | Physical Signature (`Bijlage 10.2 / 10.6`) | What Fails (Anti-Pattern) | High-Yield Solution Stack |
| :--- | :--- | :--- | :--- |
| **Switchgear Bay Shortage** (`12` stations) | `Tekort MS velden` (`0 MWh` flex usability) | `GOPACS` redispatch or `TDTR` alone cannot create physical breaker cells | Standardized **Prefab `HS/MS` Skid Bays (`TRL-02`)**, **Cable Pooling (`Art. 3.109`)**, **`GTO` behind existing bays** |
| **Regime A: Needle-Peak** (`H_eq < 50 h/yr`, `18` stn) | Sharp `2–4 h` winter or solar spikes | Spending €20M on standalone copper for `<40 h/yr` | **`TDTR` (`85%` hours, `SOL-05`)**, **`GOPACS IDCONS` (`SOL-04`)**, mild-weather **`IEC 60076-7 DTR` (`SOL-12`)** |
| **Regime B: Diurnal Cyclic** (`50–400 h/yr`, `36` stn) | Daily evening/solar peaks with night valleys | Uncoordinated dynamic-tariff batteries | **Enexis `Blokstroom` (`00:00–06:00`, `SOL-06`)**, **`GTO` Hubs + `4h BESS` (`SOL-07`)**, **`ZonBalans` (`TRL-03`)** |
| **Regime C: Chronic Structural** (`>400 h/yr`, `12` stn = `78.8%` MWh) | Sustained multi-day deficit (`Moerdijk`, `Roosendaal`) | `4-hour` lithium `BESS` saturates on Day 1 and cannot recharge overnight | **`AMvB Spitsstrook` (`N-1` `~1,300 MW`, `SOL-11`)**, **`GOTORK` clawbacks (`SOL-09`)**, **Bivalent Gas/`Hynetwork` $\text{H}_2$ (`TRL-07`, `RND-08`)** |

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
- **GOPACS Intraday Congestion Spreads (`IDCONS`, `SOL-04`):** Rather than operating an isolated local flex market that would distort TenneT's national balance, GOPACS links **ETPA** and **EPEX SPOT** continuous intraday orderbooks with `EAN-18` geographic tags. Every downward demand/export bid inside a congested Enexis pocket is simultaneously paired with an equal upward bid outside the pocket ($\Delta \text{ACE} = 0.0\text{ MW}$), with TSO+DSO topological screening paying only the net congestion spread!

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
| **Germany (DE)** | `HIGH FIT` | **§14a EnWG 'Steuern statt Sperren' (4.2 kW LV Dimming Guarantee) + Redispatch 2.0** | Legally bans DSOs from refusing residential EV/HP/BESS connections in exchange for emergency dimming down to a 4.2 kW minimum floor with €110–€190/yr grid-fee rebates — directly transferable to cure Utrecht/Enexis kleinverbruik freezes. | Adopt §14a 4.2 kW 'Connect & Dim' right immediately under the 2026 Energiewet; avoid bureaucratic Redispatch 2.0 settlement overhead. ([Ref](https://www.bundesnetzagentur.de/EN/Home/home_node.html)) |
| **Australia (SA / ARENA)** | `HIGH FIT` | **SA Power Networks 'Flexible Exports' — IEEE 2030.5 Dynamic Operating Envelopes (DOE)** | Replaces 1.5 kW static export caps with 5-minute feeder-aware 1.5–10 kW limits, delivering >98% uncurtailed annual rooftop PV yield on rural radial grids remarkably similar to Drenthe, Groningen, and Overijssel. | High transferability for NL's 29.4 GWp solar fleet and post-2027 home batteries when paired with local P(U) droop. ([Ref](https://arena.gov.au/)) |
| **United Kingdom (NESO / Ofgem)** | `HIGH FIT` | **TMO4+ 'First-Ready, First-Connected' Gate 1 / Gate 2 Queue Purge** | Replaces First-Come-First-Served (FCFS) with strict Gate 2 land-rights, permitting, and strategic alignment gates — directly able to purge NL's >70 GW speculative BESS queue (>87% duplicate vs. 8.6 GW 2030 need). | Essential to clear phantom HV/MV reservations, provided readiness milestones are codified directly under the 2026 Energiewet. ([Ref](https://www.neso.energy/)) |
| **Belgium — Flanders (Fluvius)** | `MODERATE-HIGH FIT` | **Measured 15-Minute Monthly Peak Tariff (Capaciteitstarief, 2.5 kW Floor)** | Replaces NL's flat 3x25 A connection fee (~€410/yr whether peaking at 1 kW or 17 kW!) with smart-meter kW-peak billing, immediately rewarding HEMS load-spreading across ~9M small connections. | Adopt as a Time-of-Use Peak Tariff (ACM 2028 trajectory) rather than Flanders' time-blind 24/7 peak charge. ([Ref](https://www.fluvius.be/nl/factuur-en-tarieven/capaciteitstarief)) |
| **Sweden & Norway (Svenska kraftnät)** | `SELECTIVE FIT` | **SE1–SE4 Wholesale Bidding-Zone Split + Local DSO Flex Markets (sthlmflex / Effektmarknad)** | Exposes structural North-South transmission bottlenecks via locational wholesale prices, preventing northern wind surpluses from triggering negative-EPEX e-boiler stampedes in congested southern pockets. | Bidding-zone split is too slow for pre-2030 relief; use GOPACS + locational TDTR network tariffs instead. ([Ref](https://www.svk.se/en/)) |
| **United States (PJM / ERCOT / FERC)** | `PARTIAL FIT` | **5-Minute Nodal LMP + ERCOT 'Connect & Manage' + FERC Order 2023 Financial Readiness Deposits** | FERC Order 2023 refundable readiness deposits + cluster studies eliminate speculative serial queues, while ERCOT Connect & Manage connects BESS/renewables in <2 years via automated real-time curtailment. | Import FERC-style financial queue deposits & cluster studies + PTDF-signed BESS siting; reject retail nodal LMP. ([Ref](https://www.eia.gov/)) |

### 5-Criteria MCDA Top-5 Ranked Solutions Portfolio for the Netherlands (`/100`)

| Rank & ID | Score (`Cap/Spd/Cost/Fit/Eq`) | Integrated Action Package | Why Ranked in Top 5 | Concrete Dutch Rollout Path (`2026–2032`) |
| :--- | :---: | :--- | :--- | :--- |
| **`#1 TOP-01`** | **`92/100`** (`28/23/19/14/8`) | **Mandatory Gate-2 Queue Purge + Default ATR85/Blokstroom + Automated GTV Sub-Leasing** | Highest immediate GW-per-euro lever in NL: strips >50% phantom BESS/pre-FID queue bloat, unlocks ~9.1 GW TSO ATR85 off-peak headroom, and monetizes 2,986 MW of idle GTV without digging a single trench. | Codify Gate-2 readiness deposits under Energiewet 2026 (Q1 2027), make ATR85/Blokstroom default for new BESS/ZES depots, and launch busbar GTV sub-leasing on GOPACS/EDSN. |
| **`#2 TOP-02`** | **`89/100`** (`25/23/17/14/10`) | **Statutory 'Connect & Steer' LV Right (4.2 kW Floor + Local P(U) Droop + EDSN Envelopes)** | Highest societal & housing equity impact: ends kleinverbruik connection freezes (>180k NL / >85k Enexis homes), prevents the 2027 10:45 saldering battery cliff (<=248.8 V), and blocks VPP onbalans overloads. | Mandate autonomous P(U)/Q(U) droop in ACM Netcode before 1 Jan 2027, enact German-style §14a 4.2 kW dimming rights with tariff rebates, and broadcast 15-min EDSN transformer envelopes. |
| **`#3 TOP-03`** | **`86/100`** (`26/20/16/15/9`) | **Standardized <1 s Hardware-Interlocked GTO 2.0 Energy Hubs & Signed-PTDF Grid Boosters** | Proven Dutch industrial workhorse (53.9% GTV reduction at Pannenweg/Kempisch) supercharged with national contract templates and DSO-dispatched BESS+STATCOM boosters for N-1 and FGU MVAr relief. | Roll out NBNL standard GTO liability contracts + RVO Flex-e co-funding across 250+ business parks, and procure 4h grid-forming BESS+STATCOM boosters at top 30 N-1/MVAr substations. |
| **`#4 TOP-04`** | **`83/100`** (`22/22/19/13/7`) | **Closed-Loop AC DistFlow Ring Automation (SOP/Synchro-Check) + DTR & 50–70% Spitsstrook** | Extracts maximum physics headroom from existing cables in 6–24 months: cuts MV peak loading 112.8% -> 67.5% (-53% losses), adds +10–30% HV DTR ampacity, and clears 100% of peaky Opwek queues (<101 h). | Upgrade 10/20 kV ring tie-switches with remote SCADA + ANSI-25 synchro-check (and SiC SOPs on TSO-coupled borders), and mandate 60% AC/DC sizing for new SDE++ solar. |
| **`#5 TOP-05`** | **`80/100`** (`29/12/14/15/10`) | **Time-of-Use Peak Network Tariffs + Prefab 10->20 kV Buildout & T < -2°C Hybrid Thermal Shield** | Only structural cure for the irreducible 60%–75% physical deficit (incl. 12 chronic >400 h stations = 78.8% of Enexis MWh), while T < -2°C hybrid gas cutover prevents 156.2°C Dunkelflaute burnouts. | Enact ACM 2028 time-differentiated peak tariffs, fast-track Versnellingswet modular HV/MV stations + 10->20 kV uprating (4x MVA), and incentivize bivalent hybrid heat/steam backup. |

### Empirical Scorecard of 12 Interventions Already Attempted in the Netherlands

| ID | Verdict | Dutch Policy / Technical Intervention (`Scale KPI`) | Empirical Lesson Learned (`2022–2026`) |
| :--- | :---: | :--- | :--- |
| **`NLT-01`** | `WORKED` | **Collective Groepstransportovereenkomst (GTO) Industrial Energy Hubs** (`53.9% GTV compression • 18->130 hubs`) | High-impact industrial unlock (45%–54% peak diversity gain), but bespoke legal liability negotiations must be standardized into plug-and-play templates. |
| **`NLT-02`** | `WORKED` | **Non-Firm Off-Peak Contracts: TenneT ATR85 (TDTR) & Enexis Blokstroom (TBTR)** (`~9.1 GW TSO ATR85 + DSO Blokstroom`) | Ideal for ZES truck depots, cold storage, and BESS, provided local RTU/CLS hardware enforces zero export/import during the 15% peak hours. |
| **`NLT-03`** | `WORKED` | **AMvB Cable Pooling & Spitsstrook (50%–70% AC/DC Solar Overplanting)** (`~1.3 GW PV Spitsstrook • 100% Opwek <=101 h`) | Because 100% of Enexis Opwek stations have H_eq <= 100.7 h (median 20.7 h), clipping peak solar loses <3% MWh while freeing 30%–50% MW. |
| **`NLT-04`** | `WORKED` | **Dynamic Thermal Line Rating (DTR) & Standardized Modular Substations (FUN)** (`+10–30% DTR ampacity • -35% build time`) | Crucial physical foundation, though DTR loses margin during windless -10°C Dunkelflaute nights when heat-pump peaks are highest. |
| **`NLT-05`** | `MIXED` | **ACM GOTORK Unused GTV Clawback & Dynamic Reserve Buffer Release** (`2,986 MW GOTORK pool • 195 MW Oct '26`) | Meaningful relief, but reclaimed MW are non-fungible across Ik''-split busbars, and trimming statistical buffers raised winter-watch stations from 22 to 27. |
| **`NLT-06`** | `MIXED` | **GOPACS Intraday Congestion Redispatch & 2026 MVAr Reactive Pilot** (`TSO+DSO live platform • Thin MS depth`) | Strong coordination architecture, but radial MS pockets often have <=2 flexible bidders, causing thin liquidity and inc-dec gaming concerns. |
| **`NLT-07`** | `MIXED` | **Mandatory Congestion Management Participation (>1 MW / >60 MW)** (`78.8% Enexis MWh on 12 >400 h stations`) | Works on 54 peaky stations (<400 h), but physically fails on 12 chronic baseload stations (up to 1,884 h at Moerdijk) holding 78.79% of MWh. |
| **`NLT-08`** | `MIXED` | **Netbewust Laden (Public AC EV Throttling) & RVO Flex-e Subsidies** (`30–55% public EV shave • €62M+ Flex-e`) | Helpful local shave, yet leaves private driveway wallboxes, 2.18M unregistered reversible airco's, and ZES truck depots untouched. |
| **`NLT-09`** | `FAILED` | **2024 ACM Societal Prioriteringskader (Struck Down by CBb Court)** (`Annulled by CBb (Mar 2025)`) | Cost ~12 months of regulatory delay for schools, hospitals, and grid-relieving assets before ACM's repaired 2025/2026 code took effect. |
| **`NLT-10`** | `FAILED` | **Prolonged 100% Retail Net-Metering (Salderingsregeling Through Dec 2026)** (`29.4 GWp PV • 2027 10:45 SoC cliff`) | Abrupt 1 Jan 2027 repeal without mandatory P(U) inverter droop will fill greedy home batteries by 10:45 AM and trigger a 257.1 V noon step cliff. |
| **`NLT-11`** | `FAILED` | **Zero-Deposit FCFS Queueing + Flat Annual Household Connection Tariffs** (`>70 GW speculative BESS + flat 3x25 A`) | Allocating scarce public infrastructure by free timestamp and time-blind annual fees guarantees phantom scarcity and synchronized evening peaks. |
| **`NLT-12`** | `FAILED` | **Grid-Blind VPP Imbalance (Onbalans) & Negative-EPEX E-Boiler Herding** (`272.8 V LV surge + TenneT ACE swings`) | National price signals without local DSO operating envelopes turn flexible assets from congestion cures into 272.8 V / 217% GTO amplifiers. |

---

## 5. Tier 1 Catalog — 12 Solutions Deployed at Scale (`SOL-01` .. `SOL-12`)

### `SOL-01` — FUN Program (Flexibel Uitnutten Net — Dynamic & Non-Firm Capacity Release)
- **Domain & Voltage Scope:** `Grid Operations & Capacity Release` • **Active Window:** `2025 – H1 2026 (Reported 2026-07-30)`
- **Engineering / Market Mechanism:** Strategic Enexis KPI combining probabilistic load-diversity analysis, dynamic thermal headroom, and non-firm/time-bound contracts to issue transport capacity ahead of multi-year copper/transformer buildouts.
- **Quantified Impact:** 542 MW extra capacity unlocked in FY 2025 + 219 MW unlocked in H1 2026 (on top of 1,150 MVA physical HS/MS additions in H1 2026).
- **Target Enexis Bottleneck:** HS/MS Primary Substations & MS-T rings across all 5 provinces
- **Authoritative Source:** [Enexis Holding N.V. Halfjaarbericht 2026 — Doelstellingen en prestaties](https://publicaties.enexis.nl/halfjaarbericht/doelstellingen-en-prestaties)

### `SOL-02` — TDTR 'Blokstroom' Night-Block Transport Right (00:00–06:00, ACM/UIT/619367)
- **Domain & Voltage Scope:** `Contracts & Tariffs` • **Active Window:** `Codebesluit 2024-07-11 / Active Enexis Product 2025–2026`
- **Engineering / Market Mechanism:** Time-bound firm transport contract granting grootverbruikers guaranteed night-window grid capacity between 00:00 and 06:00 with a 75% discount (credit line) on contracted kW GTV charges (t/24 = 6/24 = 25% billed).
- **Quantified Impact:** Immediate queue bypass for night-shift industrial processes, e-truck depot charging, and thermal/battery charging; 75% GTV tariff reduction.
- **Target Enexis Bottleneck:** Grootverbruik (>3x80A) Afname waiting queue (11,128 requests)
- **Authoritative Source:** [Enexis Alternatieve Transportrechten: Blokstroom & ACM/UIT/619367](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/blokstroom)

### `SOL-03` — Groepstransportovereenkomst (GTO, ACM/UIT/636594) & Industrial Smart Energy Hubs
- **Domain & Voltage Scope:** `Contracts & Energy Hubs` • **Active Window:** `2025-11-26 (1st Regular GTO) – 2026`
- **Engineering / Market Mechanism:** Allows multiple grootverbruikers on the same MS ring/HS-MS station to pool individual GTV ceilings into one shared collective cap managed by a local EMS, BESS, and behind-the-meter balancing.
- **Quantified Impact:** Pannenweg II Nederweert (Enexis's 1st official regular GTO, 26 Nov 2025): 14 firms run ~1,600 kW combined peak within a 493 kW collective GTV (~69% peak diversity gain); replicated at KBP Hapert (18 firms), Hessenpoort Zwolle (14.7 MW cap + 20 MW BESS), and XL Businesspark Twente.
- **Target Enexis Bottleneck:** Business parks (bedrijventerreinen) on congested MS-T/MS-D feeders
- **Authoritative Source:** [Enexis Groep: Eerste GTO met 14 bedrijven op Bedrijvenpark Pannenweg](https://www.enexisgroep.nl/nieuws/enexis-sluit-eerste-groepstransportovereenkomst-met-14-bedrijven-op-bedrijvenpark-pannenweg-mijlpaal-voor-slim-en-duurzaam-stroomverbruik/)

### `SOL-04` — AMvB 'Spitsstrook' Exemption (Vrijstelling enkelvoudige storingsreserve voor Opwek)
- **Domain & Voltage Scope:** `Grid Operations & Regulation` • **Active Window:** `IP 2026 Peildatum 2026-01-01 / Published 2026-04-23`
- **Engineering / Market Mechanism:** Statutory exemption allowing DSOs/TSO to load redundant N-1 reserve HS/MS transformers with curtailable renewable solar/wind feed-in under automated trip protection during contingencies.
- **Quantified Impact:** Unlocks ~1,300 MW of additional renewable feed-in (Opwek) hosting capacity across Enexis HS/MS substations without waiting for new transformers.
- **Target Enexis Bottleneck:** HS/MS Substation Opwek bottlenecks (Groningen, Drenthe, Noord-Brabant, Limburg)
- **Authoritative Source:** [Enexis Definitief Investeringsplan 2026-2035 (Section 3.2.1, p. 23)](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf)

### `SOL-05` — GOPACS Intraday Congestion Spreads (IDCONS), CSC & MLOEA Coupling
- **Domain & Voltage Scope:** `GOPACS & Market Redispatch` • **Active Window:** `Upgraded 2026-09-24 through 2026-10-21`
- **Engineering / Market Mechanism:** Joint TSO-DSO congestion platform matching upward/downward intraday location-tagged bids (IDCONS) and activating Capaciteitssturingscontracten (CSC). Upgraded in Oct 2026 to link CSC, TDTR, and VVTR contracts directly with MLOEA (multiple suppliers on one connection).
- **Quantified Impact:** Coordinates 596,385 MWh/yr theoretical 2026 flex volume across Enexis without triggering TenneT/Enexis counter-activations; enables dedicated flex-CSP metering via MLOEA.
- **Target Enexis Bottleneck:** 115 TenneT Fase 2 + 36 Enexis scarcity HS/MS stations
- **Authoritative Source:** [GOPACS Product Release Notes (Sept–Oct 2026: CSC, TDTR/VVTR & MLOEA)](https://www.gopacs.eu/product-release-notes/)

### `SOL-06` — Expanded Multi-Asset Cable Pooling (Energiewet Art. 3.109, >100 kVA)
- **Domain & Voltage Scope:** `Contracts & Tariffs` • **Active Window:** `Effective 2026-01-01`
- **Engineering / Market Mechanism:** Statutory expansion effective 1 Jan 2026 allowing up to 4 legal entities (wind, solar PV, BESS, and industrial demand >100 kVA) to share a single physical grid connection, anti-correlating feed-in and load peaks.
- **Quantified Impact:** Eliminates duplicate MS feeder bays and cuts net peak GTV requirement by co-locating solar/wind with industrial load or storage.
- **Target Enexis Bottleneck:** MS-T / HS connections with low single-asset load factor (<25%)
- **Authoritative Source:** [Enexis Flexibiliteitsoplossingen (Cable Pooling & GTO) & Energiewet Art. 3.109](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/groepstransportovereenkomst)

### `SOL-07` — 10 kV -> 20 kV Distribution Uprating & Modular 'Bouwsteen' Substations
- **Domain & Voltage Scope:** `Grid Hardware & Reinforcements` • **Active Window:** `2026–2035 Plan (Published 2026-04-23)`
- **Engineering / Market Mechanism:** Phased conversion of legacy 10 kV networks to 20 kV (doubling MVA transfer per cable and cutting I^2R losses by 75% for equal MVA) paired with standardized modular HS/MS station designs sized to the high 'Eigen Vermogen (EV)' scenario out to 2040.
- **Quantified Impact:** EUR 6.91B feasible CAPEX (2026-2028) / >EUR 22B (2026-2035): 130 HS/MS station expansions + 42 greenfield HS/MS stations, cutting Tabel 6.5 post-investment Afname deficit from 1,267 MW (2026) to 288 MW (2035).
- **Target Enexis Bottleneck:** All 5 provinces (HS/MS, MS-T/MS-D 48,400 km, LS 69,400 km)
- **Authoritative Source:** [Enexis Definitief Investeringsplan 2026-2035 (Chapters 4, 6 & 8)](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf)

### `SOL-08` — Societal Prioritization (ACM/UIT/652233), 195 MW Buffer Release & 'Eerder aanvragen'
- **Domain & Voltage Scope:** `Regulation & Queue Governance` • **Active Window:** `2026-10-01 ('Eerder aanvragen') & 2026-10-19 (195 MW Release)`
- **Engineering / Market Mechanism:** Replaces pure first-come-first-served allocation with 3 priority tiers (Cat 1 Congestieverzachters, Cat 2 Veiligheid, Cat 3 Basisbehoeften incl. housing/schools) and bundles municipal permits early ('Eerder aanvragen').
- **Quantified Impact:** 195 MW demand capacity released on 19 Oct 2026 across 101 of 120 HS/MS stations to clear ~2,500 queued Cat 2 & Cat 3 societal projects.
- **Target Enexis Bottleneck:** Merged kleinverbruik/grootverbruik societal waiting queue (>85,000 blocked homes)
- **Authoritative Source:** [Enexis: Ruimte vrij op het stroomnet voor klanten op de wachtlijst (195 MW)](https://www.enexis.nl/nieuws/2026/10/ruimte-vrij-op-het-stroomnet-voor-klanten-op-de-wachtlijst)

### `SOL-09` — ACM 'GOTORK' Hoarded-Capacity Reclamation (Use-It-Or-Lose-It, ACM/UIT/612014)
- **Domain & Voltage Scope:** `Regulation & Queue Governance` • **Active Window:** `Codebesluit 2024-04-16 / Enexis Enforcement Nov 2024 – 2026`
- **Engineering / Market Mechanism:** Enforces Netcode Elektriciteit Art. 7.13 (Stcrt. 2024, 13531), empowering Enexis and TenneT in designated congestion zones to unilaterally scale back unused firm GTV (>50% or >=1 MW on MS/HS; >=10 MW on EHV/HV over 12 months) after a 2-month customer substantiation window.
- **Quantified Impact:** In Enexis's 2025 operational pilot (Jaarverslag 2025), 14 large commercial customers were notified and 6 had hoarded GTV scaled back, reclaiming >26,000 kW (>26 MW) of 'spookcongestie' capacity for queue reallocation.
- **Target Enexis Bottleneck:** Underutilized Grootverbruik GTV allocations across congested MS/HS substations
- **Authoritative Source:** [ACM Codebesluit GOTORK (ACM/UIT/612014) & Enexis Jaarverslag 2025](https://www.acm.nl/nl/publicaties/codebesluit-niet-gebruikte-transportrechten-gotork)

### `SOL-10` — Enexis 'ZonBalans' (<=1,750 kVA), 'Congestieneutrale Batterij' (>1 MW) & Mandatory RTI
- **Domain & Voltage Scope:** `Contracts & Grid Operations` • **Active Window:** `Active Enexis Operational Products (2025–2026)`
- **Engineering / Market Mechanism:** Operational Enexis flexibility suite bypassing multi-year waitlists: (1) ZonBalans lets queued commercial PV (<=1,750 kVA) export power outside irradiance (W/m2) peaks; (2) Congestieneutrale batterij (>1 MW) pairs an ATO with a mandatory CSC prohibiting peak-coincident cycling; (3) mandatory Realtime Interface (RTI) hardware caps >1 MW Opwek via Enexis DMS.
- **Quantified Impact:** Unlocks up to 70% of annual solar PV export immediately for queued commercial roofs/parks while guaranteeing zero peak exacerbation from >1 MW BESS and generation connections.
- **Target Enexis Bottleneck:** 4–10 yr commercial Opwek & BESS queues on saturated MS feeders and HS/MS stations
- **Authoritative Source:** [Enexis Zakelijk Flexibiliteitsoplossingen: ZonBalans, Congestieneutrale Batterij & RTI](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/zonbalans)

### `SOL-11` — TenneT 9.1 GW TDTR (ATR85), 'MaxLimit' (+10–20%) & Cat-1 'Sequoia' BESS (200 MW / 800 MWh)
- **Domain & Voltage Scope:** `TSO–DSO Upstream Relief` • **Active Window:** `Apr 2025 (9.1 GW TDTR) – Apr/Jun 2026 (966 MW & Sequoia)`
- **Engineering / Market Mechanism:** Attacks the upstream TenneT blockage affecting 115 of 119 Enexis HS/MS stations via: (1) 9.1 GW off-peak HV TDTR (>=85% firm hours = 7,446 h/yr, kWgecontracteerd = EUR 0, ~50–65% tariff discount); (2) MaxLimit thermal recalibration (+10–20% across 113–1,200 HV links) + DLR (up to +30%); and (3) NL's 1st ACM Cat-1 Congestieverzachter BESS (Sequoia 200 MW / 800 MWh in Oosterhout on Geertruidenberg 150 kV).
- **Quantified Impact:** Unlocked 966 MW HV feed-in in Noord-Brabant & Limburg (14 Apr 2026), 200 MW (80 MW Enexis) + >605 MW pipeline in West-Brabant, 130 MW in Limburg, and 236 MW immediate + 350 MW (2027) in Groningen/Drenthe + 118 MW off-peak in West-Overijssel.
- **Target Enexis Bottleneck:** 115 TenneT Fase 2 met CM upstream-locked HS/MS substations across all 5 provinces
- **Authoritative Source:** [Enexis & TenneT: Bijna 1.000 MW transportcapaciteit vrijgegeven in Brabant en Limburg](https://www.enexis.nl/nieuws/2026/04/bijna-1000-megawatt-transportcapaciteit-vrijgegeven)

### `SOL-12` — RVO 'Flex-e' (EUR 28.98M), 'EHUB' (EUR 9.6M / EUR 166M Program) & 'SPRILA' (EUR 122.5M)
- **Domain & Voltage Scope:** `Subsidies & Hub Co-Financing` • **Active Window:** `May–Oct 2026 (Flex-e) & 2026-10-01 to 2027-05-01 (EHUB)`
- **Engineering / Market Mechanism:** National RVO grants financing customer-side congestion hardware & GTO hubs: Flex-e (Titel 4.12 RNES) funds 50% of scans/studies and 40% (up to EUR 300k) of BTM BESS, EMS, and e-boiler thermal buffers; EHUB (opened 1 Oct 2026) funds up to 70% of >=3-firm GTO hub studies alongside the EUR 166M Stimuleringsprogramma Energiehubs; SPRILA 2026 dedicates EUR 45M to commercial depot buffer batteries (EUR 60–85/kWh).
- **Quantified Impact:** Flex-e hardware realization tier (EUR 16.15M) reached 220% subscription (EUR 35.48M applications) by 15 Oct 2026, directly co-financing peak-shaving assets for grootverbruikers in Afname congestion areas toward 500 national hubs.
- **Target Enexis Bottleneck:** CAPEX barrier for Grootverbruikers (>3x80A), GTO Energy Hubs & e-truck depots
- **Authoritative Source:** [RVO Subsidieregelingen Flex-e (Stcrt. 2026, 25389), EHUB & Stimuleringsprogramma Energiehubs](https://www.rvo.nl/subsidies-financiering/flex-e)

## 6. Tier 2 Catalog — 12 Active Field Trials & Regulatory Pilots (`TRL-01` .. `TRL-12`)

### `TRL-01` — NO-GIZMOS Smart Neighborhood Home Batteries (Ansen, Drenthe)
- **Domain & Voltage Scope:** `BTM EV, Heat Pump & Home Battery` • **Active Window:** `2024 – 2026 Pilot & Evaluation Report`
- **Engineering / Market Mechanism:** Enexis field trial in village Ansen (Drenthe) operating 9 smart batteries (iwell) across 8 households and the village hall (dorpshuis) steered via CGI Energy Islands software to actively damp local MS/LS solar and evening peaks instead of amplifying market-price spikes.
- **Quantified Impact:** Empirically tests collective LV voltage stabilization and MS/LS transformer peak shaving across a rural Drenthe feeder.
- **Target Enexis Bottleneck:** Rural MS/LS E-ruimtes & 400 V LV feeders with high PV/heat-pump penetration
- **Authoritative Source:** [Enexis Innovatieproject NO-GIZMOS: Slimme thuisbatterijen in Ansen (Drenthe)](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/no-gizmos)

### `TRL-02` — HomeWizard Plug-in Home Battery ('Stekkerbatterij') Grid-Aware Pilot in Limburg
- **Domain & Voltage Scope:** `BTM EV, Heat Pump & Home Battery` • **Active Window:** `Launched Aug 2026 (Reg. cutoff 2026-10-01; runs into 2027)`
- **Engineering / Market Mechanism:** Joint Enexis & HomeWizard province-wide research pilot in Limburg testing plug-and-play socket home batteries configured with 'slim laden' grid-aware charging/discharging schedules rather than uncoordinated all-day cycling.
- **Quantified Impact:** Quantifies whether consumer plug-in batteries reduce or exacerbate LV feeder peaks in high-solar Limburg neighborhoods (registration open until 1 Oct 2026; running into 2027).
- **Target Enexis Bottleneck:** Limburg 400 V LV residential feeders with dense rooftop PV
- **Authoritative Source:** [Enexis Innovatieproject: Impact van plug-in thuisbatterijen onderzoeken met HomeWizard](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/homewizard)

### `TRL-03` — Pilot 'Dim een beetje mee!' Residential Solar PV Curtailment (Zonnedimmer)
- **Domain & Voltage Scope:** `BTM EV, Heat Pump & Home Battery` • **Active Window:** `Completed Enexis Pilot (Evaluated 2025–2026)`
- **Engineering / Market Mechanism:** Completed Enexis & Zonnedimmer pilot paying households per curtailed kWh to automatically dim residential rooftop solar inverters during spring/summer midday LV overvoltage/overload events, with live compensation tracking in the Zonnedimmer app.
- **Quantified Impact:** Prevents automatic MS/LS neighborhood substation trip-outs and inverter overvoltage (>253 V) disconnects during peak spring/summer irradiance.
- **Target Enexis Bottleneck:** 39,150 MS/LS E-ruimtes & 400 V solar-saturated street cables
- **Authoritative Source:** [Enexis Innovatieproject Zonnedimmer: Pilot 'Dim een beetje mee!'](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/zonnedimmer)

### `TRL-04` — Netbewust Thuisladen & Publiek Laden (NBL) + GOPACS Integration
- **Domain & Voltage Scope:** `BTM EV, Heat Pump & Home Battery` • **Active Window:** `Winter 2025 Pilot -> GOPACS Live Support 2026-09-24`
- **Engineering / Market Mechanism:** Multi-DSO & CPO pilots (Enexis, Liander, ElaadNL, ANWB, Vattenfall, Eneco eMobility) throttling residential and public EV charging during the 16:00–21:00 winter peak. On 24 Sept 2026, GOPACS officially enabled live dispatch of Netbewust Publiek Laden.
- **Quantified Impact:** Cuts evening EV charging peak load by up to ~50% during 16:00–21:00 with negligible morning state-of-charge impact; now scalable via GOPACS.
- **Target Enexis Bottleneck:** 27 critical winter-peak HS/MS stations & urban LV charging feeders
- **Authoritative Source:** [Enexis Innovatieproject: Netbewust thuisladen & NBNL/GOPACS NBL](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/netbewust-thuisladen)

### `TRL-05` — Multi-Supplier BTM Device Steering & Hybrid Heat Pump Switch-Over
- **Domain & Voltage Scope:** `BTM EV, Heat Pump & Home Battery` • **Active Window:** `Active 2025–2026 Winter Seasons`
- **Engineering / Market Mechanism:** Joint DSO initiative with Essent, Eneco, Vattenfall, Zonneplan, and Frank Energie (plus hybrid heat pump OEMs Quatt, Intergas, Remeha, Greenchoice) shifting EVs, batteries, and switching hybrid heat pumps temporarily to gas during 07:00–10:00 and 16:00–21:00 winter peaks.
- **Quantified Impact:** Early evaluations demonstrate 10% to 25% evening electrical peak reduction on residential feeders from smart hybrid heat pump bivalent control without indoor comfort loss.
- **Target Enexis Bottleneck:** Winter evening LV/MS residential heating peaks (incl. Noord-Brabant)
- **Authoritative Source:** [Enexis: Samenwerken met energieleveranciers om meer ruimte te maken op het stroomnet](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/samenwerken-met-energieleveranciers)

### `TRL-06` — BuurtNet App + Free P1 Smart-Meter Dongle Neighborhood Forecasting
- **Domain & Voltage Scope:** `BTM EV, Heat Pump & Home Battery` • **Active Window:** `Phase 2 Pilot: Dec 2025 – Apr 2026`
- **Engineering / Market Mechanism:** Provides households in congested neighborhoods with a rolling 48-hour local grid loading forecast, personal appliance-timing advice (avoiding 07:00–10:00 & 16:00–21:00), and collective neighborhood challenges via a free P1 smart-meter dongle.
- **Quantified Impact:** Behavioral + P1-automated peak relief on overloaded neighborhood transformers ahead of physical Buurtaanpak cable replacement.
- **Target Enexis Bottleneck:** Congested LS neighborhoods awaiting Buurtaanpak reinforcement
- **Authoritative Source:** [Enexis Innovatieproject: Pilot BuurtNet](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/buurtnet)

### `TRL-07` — LV-NExT Challenge & Open-Hardware 'Rooibot' Robotic Cable Extractor
- **Domain & Voltage Scope:** `Grid Hardware & Robotics` • **Active Window:** `Sept 2025 – 2026 Open-Hardware Release`
- **Engineering / Market Mechanism:** Enexis developed the 'Rooibot' mini-excavator robotic attachment (shared openly with the sector) to grip, cut, and extract heavy underground cables ergonomically, alongside the joint Enexis/Alliander/Stedin LV-NExT Challenge (Sept 2025) for plug-and-play compact MS/LS stations.
- **Quantified Impact:** Directly attacks technician scarcity and physical installation bottlenecks responsible for Enexis's 51.6% Buurtaanpak execution rate (458 executed vs. 888 needed neighborhoods in 2026-2028).
- **Target Enexis Bottleneck:** Technician shortage & 69,400 km LS / 48,400 km MS cable replacement rate
- **Authoritative Source:** [Enexis Innovatieproject: Slimmer kabels rooien met de Rooibot](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/rooibot)

### `TRL-08` — GOPACS Active Reactive Power ('Blindvermogen') Pilot & Joule4Joule Neighborhood Storage
- **Domain & Voltage Scope:** `GOPACS & Multi-Carrier Storage` • **Active Window:** `2025-04-28 (GOPACS Q-Pilot) – 2026`
- **Engineering / Market Mechanism:** GOPACS pilot (announced 28 April 2025) compensating industrial/distributed assets for active reactive-power (Q) injection/absorption to improve cos(phi) and free apparent MVA capacity, paired with Enexis's Joule4Joule electricity + thermal water-basin neighborhood storage pilot.
- **Quantified Impact:** Reduces reactive current |I| = sqrt(P^2+Q^2)/V on inductive heat-pump/motor feeders and shifts seasonal/diurnal solar surpluses into neighborhood heat buffers.
- **Target Enexis Bottleneck:** Inductive MS feeders with poor power factor & all-electric districts
- **Authoritative Source:** [GOPACS Pilot compensatie blindvermogen & Enexis Joule4Joule](https://www.gopacs.eu/nieuws/pilot-blindvermogen/)

### `TRL-09` — Prefab 'Transportverdeelstations' (10->120/yr), 'Grijze Weide' & Prysmian Plug-In MV Connectors
- **Domain & Voltage Scope:** `Execution & Modular Build` • **Active Window:** `Jan 2025 – H1 2026 Rollout`
- **Engineering / Market Mechanism:** Industrialized construction alliance closing Enexis's EUR 514M maakbaarheidsgat: standardized prefab MV transport distribution stations (800 in 8 yrs), 'grijze weide' outside-the-fence buildouts (Kelpen-Oler 85->200 MVA), DSO-challenge winner Prysmian flexible plug-in MV connectors, EUR 8.5B+ 8–12 yr contractor alliances, 2,700 transformers/yr tender, and the 9,000 m2 Best refurbishment hub.
- **Quantified Impact:** Scales MV transport station output 10x–12x (10 -> 100–120/yr, -12 months build time), cuts transformer-house MV hookup time by 50% (2 days -> 1 day), and doubled H1 2026 physical additions (1,150 MVA vs. 520 MVA in H1 2025, +121%).
- **Target Enexis Bottleneck:** Technician & civil execution bottleneck across MS transport stations and 39,150 E-ruimtes
- **Authoritative Source:** [Enexis Groep: Nieuwe bouwmethode versnelt transportverdeelstations van 10 naar 120 per jaar](https://www.enexisgroep.nl/nieuws/nieuwe-bouwmethode-enexis-zorgt-voor-grote-versnelling-in-bouwtijd-van-transportverdeelstations/)

### `TRL-10` — Mobile MV Frost-Peak Battery (Oudleusen, 1.27 MVA / 1.69 MWh) & >30,000 Digitized E-ruimtes
- **Domain & Voltage Scope:** `Grid Hardware & Telemetry` • **Active Window:** `2025-11-26 (Oudleusen BESS) & FY 2025 Telemetry Rollout`
- **Engineering / Market Mechanism:** Deploys 4 containerized mobile MV battery units (318 kVA / 422 kWh each = 1,272 kVA / 1,688 kWh) in Oudleusen (Overijssel) to shave <=2 C winter frost peaks on Station Ommen Dante (OMD-a), paired with digital telemetry across >30,000 of Enexis's ~39,150 transformer stations and >100% dynamic dubbelrail MV loading.
- **Quantified Impact:** Prevents winter load-shedding on rural MV feeders while >30,000 digitized stations enabled Enexis in Groningen (2025) to withdraw blanket HV station congestion and isolate scarcity strictly to specific MS-T sections.
- **Target Enexis Bottleneck:** Winter frost-peak MV pockets (Station Ommen Dante) & unmonitored MS/LS substations
- **Authoritative Source:** [Enexis Groep: Mobiele batterij in Oudleusen (1,27 MVA) & Jaarverslag 2025 Dynamisch Systeembeheer](https://www.enexisgroep.nl/nieuws/enexis-plaatst-mobiele-batterij-in-oudleusen-om-winterse-stroompieken-op-te-vangen/)

### `TRL-11` — Pilot 'DACS-HW' Hybrid Heat Pump Steering (Dalen, Drenthe) & 'Joule4Joule' 4-District Storage
- **Domain & Voltage Scope:** `BTM Heat & Multi-Carrier Storage` • **Active Window:** `2025-04-09 (Joule4Joule MOOI) & 2025-11-27 (DACS-HW Dalen Results)`
- **Engineering / Market Mechanism:** In Dalen (Drenthe), Enexis, TU Eindhoven, Intergas, Enablemi, and Inversable centrally steered 100 household hybrid heat pumps (~40% neighborhood participation) with a resident comfort opt-out button; in parallel, Enexis leads the RVO MOOI Joule4Joule consortium building 4 neighborhood electricity + thermal water-basin storage pilots.
- **Quantified Impact:** DACS-HW empirically achieved a 10% to 25% reduction in the evening LV electricity peak with zero comfort loss, while Joule4Joule stores daytime rooftop PV locally ('salderen naar de wijkopslag').
- **Target Enexis Bottleneck:** Winter LV heating peaks & summer PV backfeed across residential neighborhoods
- **Authoritative Source:** [Enexis Groep: Pilot DACS-HW in Dalen (100 hybride warmtepompen) & Innovatieproject Joule4Joule](https://www.enexisgroep.nl/nieuws/slimme-aansturing-van-hybride-warmtepompen-biedt-oplossing-tegen-netcongestie-op-het-laagspanningsnet-pilot-dacs-hw-in-dalen-toont-het-potentieel-aan/)

### `TRL-12` — Enexis 'Groengasboosters' (Eursinge, Tilburg, Mill — 139 Mm3/yr) & Smart DBS Pressure Stations
- **Domain & Voltage Scope:** `Multi-Carrier Green Gas Relief` • **Active Window:** `2024 – Aug 2026 (Eursinge, Tilburg, Mill & DBS Pilot)`
- **Engineering / Market Mechanism:** Containerized compressors transferring excess summer biomethane from Enexis's regional gas rings into Gasunie's high-pressure national grid (NL's 1st commissioned at Eursinge/Wijster Drenthe, expanded 2025–2026 to Tilburg & Mill Noord-Brabant toward ~20 boosters by 2030), paired with 2 smart pressure-monitoring stations (DBS) automating feed-in priority.
- **Quantified Impact:** Saves ~2 million m3/yr (~20 GWh_th/yr) of green gas per booster from curtailment; Enexis's grid already injects 139 Mm3/yr in 2025 (41.4% of all Dutch green gas = ~1.36 TWh_th/yr), supplying renewable fuel for bivalent winter peak-shaving.
- **Target Enexis Bottleneck:** Rural biomethane curtailment & winter molecular backup for hybrid industrial/residential heating
- **Authoritative Source:** [Enexis Innovatieproject: Groen gas booster & Jaarverslag 2025 (139 Mm3 groengas)](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/groen-gas-booster)

## 7. Tier 3 Catalog — 9 Quantitative Engineering & Multi-Carrier R&D Leads (`RND-01` .. `RND-09`)

### `RND-01` — SCADA-Automated Dynamic 'Netopeningen' Radial Topology Optimization (MISOCP)
- **Domain & Voltage Scope:** `Algorithmic & Multi-Carrier R&D` • **Active Window:** `v2.0 Validated Physics Lead (2026)`
- **Engineering / Market Mechanism:** Replaces static seasonal normally-open ring switches (netopeningen) with day-ahead/intraday Mixed-Integer Second-Order Cone Programming (MISOCP) radial spanning-forest reconfiguration across adjacent HS/MS voedingsgebieden using remote-controlled RMUs.
- **Quantified Impact:** Validated on our exact AC DistFlow Zwolle ZLH <-> ZLF 10 kV ring benchmark (Tab 2): shifting open switch E_TIE_4_5 -> E_RING_2_3 cuts peak feeder loading from 112.8% to 67.5%, cuts I^2R losses by -53.4% (204.0 -> 95.0 kW), and lifts min voltage from 0.9586 to 0.9813 p.u.
- **Target Enexis Bottleneck:** Asymmetrically loaded adjacent HS/MS stations (e.g., ZLH/ZLF, EHVW/EHVN, HTN/OS)
- **Authoritative Source:** [Enexis Open Asset Data (Liggingsgegevens) & Exact AC DistFlow Pipeline](https://www.enexis.nl/over-ons/waar-staan-wij-voor/open-data)

### `RND-02` — KNMI-Coupled IEC 60076-7 Dynamic Transformer Rating (DTR) on Winter Watchlist Stations
- **Domain & Voltage Scope:** `Algorithmic & Multi-Carrier R&D` • **Active Window:** `v2.0 Engineering Lead (2026)`
- **Engineering / Market Mechanism:** Couples high-resolution KNMI ambient temperature/wind forecasts with IEC 60076-7 two-time-constant top-oil (tau_oil ~ 150-210 min) and winding hot-spot differential equations to safely exploit cold winter air (-5 to +5 C vs. 20 C rated) during 2-4 hour evening peaks.
- **Quantified Impact:** Potential +12% to +20% cyclic winter evening MVA emergency/non-firm transfer headroom across Enexis's 27 critical winter watchlist stations while bounding Arrhenius insulation aging V_aging(t) <= 1.0.
- **Target Enexis Bottleneck:** 27 critical winter-peak HS/MS watchlist stations (e.g., 's-Hertogenbosch Noord)
- **Authoritative Source:** [KNMI Open Data Platform + Enexis Update Netcapaciteit September 2026](https://dataplatform.knmi.nl/)

### `RND-03` — Signed-PTDF 'Congestieverzachter' BESS Siting with Anti-Gaming SoC Envelopes
- **Domain & Voltage Scope:** `Algorithmic & Multi-Carrier R&D` • **Active Window:** `v2.0 Optimization Lead (2026)`
- **Engineering / Market Mechanism:** Sites Category 1 priority BESS (ACM/UIT/652233) at MS busbars maximizing directional flow relief sgn(P_0)*PTDF_e,v, bound by automated SCADA State-of-Charge envelopes that pre-empty/pre-charge ahead of forecasted station peaks so wholesale EPEX arbitrage cannot worsen local congestion.
- **Quantified Impact:** Directly targets the 4 stations driving 52.8% of Enexis's 2026 flex volume: Moerdijk (124,516 MWh), Geertruidenberg (66,976 MWh), Roosendaal (61,687 MWh), and Oosteind (61,478 MWh), plus Vierverlaten 10 (99,154 MWh in 2030).
- **Target Enexis Bottleneck:** Top Bijlage 10.6 MWh flexibility stations & ACM Category 1 fast-track queue
- **Authoritative Source:** [ACM Codebesluit Prioriteringsruimte 2025 (ACM/UIT/652233) & Enexis IP 2026 Bijlage 10.6](https://www.acm.nl/nl/publicaties/codebesluit-prioriteringsruimte-transportverzoeken-2025)

### `RND-04` — Industrial 'Blokstroom' + High-Pressure Steam / PCM Thermal Accumulators
- **Domain & Voltage Scope:** `Algorithmic & Multi-Carrier R&D` • **Active Window:** `v2.0 Multi-Carrier Lead (2026)`
- **Engineering / Market Mechanism:** Couples SDE++ industrial electrode boilers (15-50 MW) with Ruths pressurized-water steam accumulators or phase-change thermal salt/ceramic bricks charged at 3-4x nominal rate during the 00:00–06:00 Blokstroom window (75% GTV discount) + midday solar troughs, discharging 24/7 process heat at zero daytime electrical MW.
- **Quantified Impact:** Converts +880 MW of Enexis_MS_Primary (+785 MW pure Enexis MS + +95 MW Enexis/RENDO corridor) agro-food/paper/manufacturing batch heat demand from peak-coincident load into off-peak valley filling (note: Ruths steam accumulators buffer <=1.5 h transients; 18 h daytime bridging requires high-density solid sensible/PCM storage or bivalent hybrid gas).
- **Target Enexis Bottleneck:** Agro-food, dairy, starch & paper clusters on Enexis 10/20 kV MS-T feeders
- **Authoritative Source:** [PBL/TNO MIDDEN Industrial Decarbonisation Database & RVO SDE++](https://www.pbl.nl/en/middenweb)

### `RND-05` — Privacy-Preserving Bayesian / GNN LV State Estimation Across 39,150 E-ruimtes
- **Domain & Voltage Scope:** `Algorithmic & Multi-Carrier R&D` • **Active Window:** `v2.0 Data-Science Lead (2026)`
- **Engineering / Market Mechanism:** Fuses Enexis LS-capaciteitskaart, Liggingsgegevens cable R/X parameters, CBS 10/20-regel postcode aggregates, and KNMI irradiance/temperature into a physics-informed Graph Neural Network / Gaussian Process state estimator to predict unmeasured 400 V street phase unbalance and EN 50160 voltage bounds.
- **Quantified Impact:** Targets predictive Buurtaanpak prioritization across the 430 deferred LV neighborhoods (888 needed vs. 458 executable in 2026-2028) while strictly respecting Dutch 10/20-regel privacy law.
- **Target Enexis Bottleneck:** 39,150 MS/LS transformer houses & 69,400 km unmetered 400 V LV street cables
- **Authoritative Source:** [Energiedatawijzer Open Energy Portal (10/20-regel) & Enexis Open Data](https://energiedatawijzer.nl/)

### `RND-06` — ACM Time-Differentiated Network Tariffs (GV 2028 & KV 2029) with Randomized EMS Anti-Rebound
- **Domain & Voltage Scope:** `Tariff Design & Anti-Rebound Control` • **Active Window:** `ACM Draft Decisions Published 2026-10-08 (Target Entry: 2028 GV / 2029 KV)`
- **Engineering / Market Mechanism:** Implements ACM's 8 Oct 2026 draft code decisions replacing flat 3x25A residential fees (~1/3 fixed + ~2/3 volume/ToU EUR/kWh with 17:00–22:00 winter peak, ACM/24/193312 for 2029) and time-blind regional kWmax charges (ACM/UIT/674739 for 2028), augmented with randomized EV/BESS start-time dithering to eliminate 22:00 step-boundary rebound spikes.
- **Quantified Impact:** ACM/Berenschot & CE Delft (240472) project ~10% household peak reduction (~1.0 GW nationally), freeing distribution room to connect ~700,000 additional homes (with ~60% of households paying less) plus ~5% industrial peak shift.
- **Target Enexis Bottleneck:** Coincident 17:00–22:00 residential LV winter peaks & time-blind industrial kWmax tariffs
- **Authoritative Source:** [ACM Ontwerp-codebesluiten Tijdsafhankelijke Nettarieven Klein- & Grootverbruik (8 okt 2026)](https://www.acm.nl/nl/publicaties/acm-publiceert-voorstel-voor-tijdsafhankelijke-nettarieven-voor-huishoudens-die-ruimte-op-het-elektriciteitsnet-moeten-vergroten)

### `RND-07` — On-Load Regulated Distribution Transformers (RDT / LV OLTC) + 4-Leg Active Phase Balancers
- **Domain & Voltage Scope:** `LV Power Electronics & Voltage Control` • **Active Window:** `v2.1 LV Hardware Lead (Phase to Phase / TNO-2025-R11978, Feb 2026)`
- **Engineering / Market Mechanism:** Replaces fixed-tap MV/LV transformers in voltage-constrained E-ruimtes with vacuum-switched on-load RDTs (+/-8–10% in 9 steps, ~15 switches/day) decoupling 400 V cables from 10/20 kV swings, paired with mid-feeder 4-leg SiC active phase balancers eliminating neutral-shift dV_N = Z_N(I_a+I_b+I_c) where EN 50160 (207–253 V) binds at just 45–65% thermal ampacity.
- **Quantified Impact:** Unlocks +40% to +90% PV/Opwek & +35% to +75% EV/HP Afname hosting capacity via RDT alone — and +75% to +120% combined with phase balancing (-60% to -85% neutral I_N^2*R_N losses) at 15–30% CAPEX and zero street excavation across 430 deferred Buurtaanpak neighborhoods (TNO-2025-R11978: EUR 4.5B–24.5B national grid CAPEX savings).
- **Target Enexis Bottleneck:** 430 deferred Buurtaanpak LV neighborhoods & long rural 400 V feeders (>350 m)
- **Authoritative Source:** [Phase to Phase Regelbare Distributietrafo & TNO-2025-R11978 Decentrale Energiesystemen](https://www.phasetophase.nl/kennis-over-netten/ontwerpen-en-bedrijfsvoering/regelbare-distributietrafo/)

### `RND-08` — MV Soft Open Points (Back-to-Back SiC VSC at Netopeningen) & NPR 9090 Bipolar +/-350/700V DC Hubs
- **Domain & Voltage Scope:** `MV Power Electronics & DC Microgrids` • **Active Window:** `v2.1 Power-Electronics Lead (TU Delft Green Village / NEN NPR 9090, 2025–2026)`
- **Engineering / Market Mechanism:** Upgrades mechanical MS netopeningen (RND-01) to 1–5 MVA back-to-back SiC converters transferring continuous active P across asynchronous TenneT 110/150 kV phase angles (d_A != d_B) while injecting independent dual-bus STATCOM Q and blocking fault currents in <2 ms, paired with NPR 9090 bipolar +/-350/700 V DC business-park microgrids directly linking PV, BESS, and EV/MCS chargers.
- **Quantified Impact:** SiC SOP sized at 10–20% of feeder MVA unlocks +30% to +70% MVA feeder hosting capacity and cuts I^2R losses by 15–35%; bipolar DC microgrids eliminate DC-AC-DC stages (-8% to -10% energy loss) and save up to 50–75% copper on lighting/industrial corridors.
- **Target Enexis Bottleneck:** 48,400 km 10/20 kV MS rings across asynchronous HS/MS pockets & 31,400 km OV lighting cables
- **Authoritative Source:** [TU Delft The Green Village DC Opportunities (+/-350/700 V DC & Nieuw Reijerwaard)](https://thegreenvillage.tudelftcampus.nl/projecten/dc-opportunities)

### `RND-09` — Bivalent Hybrid Electrification (Groengas / Hynetwork) & Heavy-Duty E-Truck 'Charging Energy Hubs'
- **Domain & Voltage Scope:** `Multi-Carrier & Heavy E-Freight` • **Active Window:** `v2.1 Multi-Carrier & E-Logistics Lead (ElaadNL Jan 2026 & Hynetwork Sept 2026)`
- **Engineering / Market Mechanism:** Two high-leverage peak-shaving architectures: (1) sizing industrial e-boilers/MVR heat pumps to 25–45% of peak thermal load (85–95% annual MWh_th electrified under TDTR >=85% firm hours) while covering the 150–400 h/yr winter cold tail via Enexis groengas (139 Mm3/yr) or Gasunie Hynetwork/HyStock (960 GWh Zuidwending); and (2) steering 16:00 e-truck arrivals + MCS fast-charging behind local PV/BESS + 00:00–06:00 Blokstroom.
- **Quantified Impact:** Bivalent hybrid sizing eliminates 55% to 80% of incremental industrial electrical GTV (MW); ElaadNL (28 Jan 2026) proves Charging Energy Hubs cut peak-hour grid loading by nearly 60% (57% peak shift, +55% local PV/wind match) across ~500 prime Dutch business parks (75% of 17–20 TWh/yr freight load).
- **Target Enexis Bottleneck:** +880 MW Enexis_MS_Primary (+785 MW pure Enexis MS + +95 MW Enexis/RENDO) industrial heat pipeline & Brabant/Limburg/Overijssel A67/A2/A58/A1 logistics parks
- **Authoritative Source:** [ElaadNL Charging Energy Hubs (28 jan 2026) & Gasunie Hynetwork / HyStock](https://elaad.nl/onderzoek-combineren-van-logistieke-laadvraag-met-lokale-opwek-en-opslag-heeft-potentie/)
