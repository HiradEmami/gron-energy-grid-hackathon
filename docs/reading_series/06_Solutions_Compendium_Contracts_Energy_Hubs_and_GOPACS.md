# Volume 06: Solutions Compendium — International Benchmarks, MCDA Top-5 & 33 Interventions

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 06 of 07)**  
> **Scope:** Regime-Matched Triage, 6-Country Benchmarks, MCDA Top-5 Portfolio, TDTR/Blokstroom, GTO Energy Hubs, GOPACS & All 33 Interventions  
> **Matching Print Edition:** [`06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf`](./06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf) • **Interactive Companions:** [Congestion & Top-5 (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Main Atlas Tab 06 (`index.html`)](../../index.html) • [3D Twin (`pages/grid_congestion_3d.html`)](../../pages/grid_congestion_3d.html) • [Solutions Doc (`docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`)](../../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md)  
> **Series Navigation:** [← Vol 05](./05_Network_Topology_AC_DistFlow_and_Power_Electronics.md) | [README Index](../../README.md) | [Vol 07 →](./07_Data_Governance_65_Column_Schema_Audit_and_Glossary.md)
> **Evidence review (30 October 2026):** [Findings and limitations](../fact-check/FINAL_REPORT.md). Source observations, study estimates and authored scenarios are different evidence classes. Postcode percentages and unsourced market-share estimates remain unverified; simulations are not field results.


---

## 1. Strategic Triage Principle: Matching Interventions to Station $H_{\text{eq}}$ Regimes

Scheduled reinforcement can leave a period requiring contractual and operational measures. The appropriate portfolio depends on the physical constraint and chronological operating profiles; annual equivalent-hour ratios alone cannot select storage duration or prove feasibility.

| Bottleneck Regime | Physical Signature (`Bijlage 10.2 / 10.6`) | What Fails (Anti-Pattern) | High-Yield Solution Stack |
| :--- | :--- | :--- | :--- |
| **Switchgear Bay Shortage** (`12` stations) | `Tekort MS velden`; physical bay constraint | `GOPACS` redispatch or `TDTR` alone cannot create physical breaker cells | Standardized **Prefab `HS/MS` Skid Bays (`TRL-02`)**, **Eligible cable pooling**, **`GTO` behind existing bays** |
| **Low equivalent-hours band** ($H_{\text{eq}} < 50\text{ h/yr}$) | Low annual-energy-to-deficit ratio; chronology unknown | Inferring event length from annual totals | Investigate load profiles and contractual flexibility |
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
S_{\text{MCDA},i} = s_{i,\text{cap}}^{(30)} + s_{i,\text{spd}}^{(25)} + s_{i,\text{cost}}^{(20)} + s_{i,\text{fit}}^{(15)} + s_{i,\text{eq}}^{(10)} \in [0, 100]
$$

> [!IMPORTANT]
> **Scenario assumption, not a physical ceiling:** The interactive portfolio model uses an authored **52% non-copper relief cap** to limit its illustrative outputs. Neither the annual MWh concentration nor equivalent congestion hours derive that percentage. Real achievable relief requires chronological network and dispatch studies, and overlapping measures must not be counted twice. MCDA weights and rankings are editorial judgements, not measured effectiveness.

![Figure 28 — 6-Country International Benchmarks & 5-Criteria MCDA Top-5 Dutch Solutions Portfolio](../../assets/figures/fig28_international_benchmarks_and_mcda_top5.svg)

### Six International Grid Scarcity Benchmarks & Dutch 2026 *Energiewet* Transferability

| Jurisdiction | NL Fit Tier | Benchmark Mechanism | Key Dutch Advantage (`Pro`) | Recommended NL Adoption Verdict |
| :--- | :---: | :--- | :--- | :--- |
| **Germany (DE)** | `HIGH FIT` | **§14a EnWG 'Steuern statt Sperren' (4.2 kW LV Dimming Guarantee) + Redispatch 2.0** | Eligible controllable LV devices can receive connection protection in exchange for temporary load limitation and reduced network fees. | Explore a Dutch adaptation after network, legal and consumer-impact assessment. ([Ref](https://www.bundesnetzagentur.de/DE/Vportal/Energie/SteuerbareVBE/artikel.html)) |
| **Australia (SA / ARENA)** | `HIGH FIT` | **SA Power Networks 'Flexible Exports' — IEEE 2030.5 Dynamic Operating Envelopes (DOE)** | Dynamic export limits can make more use of spare network capacity; SAPN reports 98.1% average duration of full export against agreed limits in 2025. | Evaluate dynamic export envelopes with local fail-safe controls and measured energy outcomes. ([Ref](https://www.sapowernetworks.com.au/public/download/?id=336294)) |
| **United Kingdom (NESO / Ofgem)** | `HIGH FIT` | **TMO 4+ 'First-Ready, First-Connected' Gate 1 / Gate 2 Queue Purge** | NESO assessed readiness and strategic alignment and announced 283 GW generation/storage in its prioritised pipeline in December 2025. | Consider transparent readiness milestones; assess legal protection and proportionality before transfer. ([Ref](https://www.neso.energy/neso-implements-electricity-grid-connection-reforms-unlock-investment-great-britain)) |
| **Belgium — Flanders (Fluvius)** | `MODERATE-HIGH FIT` | **Measured 15-Minute Monthly Peak Tariff (Capaciteitstarief, 2.5 kW Floor)** | Measured quarter-hour monthly peaks create an incentive to reduce an individual customer's peak demand. | Compare designs using distributional and network-impact analysis; no automatic transfer result is assumed. ([Ref](https://www.fluvius.be/nl/factuur-en-tarieven/capaciteitstarief)) |
| **Sweden (Svenska kraftnät)** | `SELECTIVE FIT` | **SE 1–SE 4 Wholesale Bidding-Zone Split + Local DSO Flex Markets (sthlmflex / Effektmarknad)** | Sweden's four bidding areas reflect transmission constraints and have operated since November 2011. | Study bidding zones and local flexibility as different instruments with different geographic scopes. ([Ref](https://www.svk.se/4ab5cd/siteassets/om-oss/organisation/finansiell-information/en-version/annual_report_2011.pdf)) |
| **United States (PJM / ERCOT / FERC)** | `PARTIAL FIT` | **FERC Order 2023 Cluster Studies and Readiness Requirements** | FERC Order 2023 introduced cluster studies and financial/readiness requirements intended to reduce generator interconnection backlogs. | Assess readiness and coordinated studies for Dutch applicability without assuming identical market arrangements. ([Ref](https://ferc.gov/explainer-interconnection-final-rule)) |

### 5-Criteria MCDA Top-5 Ranked Solutions Portfolio for the Netherlands (`/100`)

| Rank & ID | Score (`Cap/Spd/Cost/Fit/Eq`) | Integrated Action Package | Why Ranked in Top 5 | Concrete Dutch Rollout Path (`2026–2032`) |
| :--- | :---: | :--- | :--- | :--- |
| **`#1 TOP-01`** | **`92/100`** (`28/23/19/14/8`) | **Readiness review and flexible transport contracts** | Editorial priority for administrative speed and low capital requirements. No measured $> 50\%$ queue purge, 9.1 GW release or 2,986 MW gain is assumed. | Proposed: assess lawful readiness milestones, flexible access and local deliverability. |
| **`#2 TOP-02`** | **`89/100`** (`25/23/17/14/10`) | **Controllable devices and local export limits** | Editorial priority for small-user access; German and Australian examples motivate investigation but do not prove Dutch connection freezes can be ended. | Proposed: evaluate legal scope, minimum service, controls and representative feeder pilots. |
| **`#3 TOP-03`** | **`86/100`** (`26/20/16/15/9`) | **Group transport contracts and local flexibility** | Editorial priority based on documented Dutch hub agreements. 53.9% capacity compression and universal battery contingency benefits are not verified outcomes. | Proposed: standardise workable contracts and test response against measured local constraints. |
| **`#4 TOP-04`** | **`83/100`** (`22/22/19/13/7`) | **Network operation, switching and dynamic rating** | Editorial priority for use of existing infrastructure. Repository ring improvements are illustrative; they do not prove all solar queues clear within 101 hours. | Proposed: validate network models, protection, communication and site-specific investment cases. |
| **`#5 TOP-05`** | **`80/100`** (`29/12/14/15/10`) | **Reinforcement, tariff design and hybrid heating** | Editorial priority for structural capacity and coordinated demand. No universal 60–75% irreducible deficit or 52% non-copper limit is established. | Proposed: coordinate reinforcement and heating pilots; household volume/time tariffs target 2029, regional large-user tariffs 2028. |

### Editorial Assessment of 12 Dutch Interventions — Evidence Scope Varies

| ID | Verdict | Dutch Policy / Technical Intervention (`Scale KPI`) | Source-Based Context and Editorial Interpretation |
| :--- | :---: | :--- | :--- |
| **`NLT-01`** | `PROMISING` | **Collective Groepstransportovereenkomst (GTO) Industrial Energy Hubs** (18-company agreement, May 2024) | Potential depends on measured load diversity and contracts; 53.9% compression and sub-second control were not established by this source. |
| **`NLT-02`** | `PROMISING` | **Non-Firm Off-Peak Contracts: TenneT ATR 85 (TDTR) & Enexis Blokstroom (TBTR)** (85% annual-hour transport right) | Availability depends on network and contract terms; the code does not itself substantiate 9.1 GW national potential. |
| **`NLT-03`** | `PROMISING` | **AMvB Cable Pooling & Spitsstrook (50%–70% AC/DC Solar Overplanting)** (Project-specific clipping and pooling) | Equivalent full-load hours do not prove chronological duration or a universal $< 3\%$ energy loss; calculate from actual time series. |
| **`NLT-04`** | `PROMISING` | **Dynamic Thermal Line Rating (DTR) & Standardized Modular Substations (FUN)** (Engineering and construction options) | Capacity and construction-time gains are site-specific; the repository has not verified universal 10–30% and 35% figures. |
| **`NLT-05`** | `CONDITIONAL` | **ACM GOTORK Unused GTV Clawback & Dynamic Reserve Buffer Release** (Conditional rights/reserve release) | Contract reductions and physical capacity are different; do not count unreconciled national MW as already available. |
| **`NLT-06`** | `CONDITIONAL` | **GOPACS Intraday Congestion Redispatch & 2026 MVAr Reactive Pilot** (Location-specific congestion management) | Market-based flexibility needs deliverable response at the constrained network location. |
| **`NLT-07`** | `CONDITIONAL` | **Mandatory Congestion Management Participation ($> 1\text{ MW}$ / $> 60\text{ MW}$)** (Participation subject to code conditions) | A 400-equivalent-hour threshold does not establish that participation fails at every classified station. |
| **`NLT-08`** | `CONDITIONAL` | **Netbewust Laden (Public AC EV Throttling) & RVO Flex-e Subsidies** (Grid-aware charging and Flex-e) | National 30–55% peak reductions and € 62 M awarded grants are not verified by the cited pilot page. |
| **`NLT-09`** | `CONCERNS` | **2024 ACM Societal Prioriteringskader (Struck Down by CBb Court)** (Replacement effective 31-Dec-2025) | Do not claim a 12-month cessation of priority handling: the earlier framework's effects continued during the transition. |
| **`NLT-10`** | `CONCERNS` | **Prolonged 100% Retail Net-Metering (Salderingsregeling Through Dec 2026)** (Retail incentives: policy versus scenario) | A 10:45 battery saturation or 257.1 Vnoon surge is a repository scenario, not an observed nationwide consequence. |
| **`NLT-11`** | `CONCERNS` | **Zero-Deposit FCFS Queueing + Flat Annual Household Connection Tariffs** (Queue design and tariff incentives) | Application MW exceeding modeled system need does not prove duplicate or fraudulent applications. |
| **`NLT-12`** | `CONCERNS` | **Grid-Blind VPP Imbalance (Onbalans) & Negative-EPEX E-Boiler Herding** (Local constraints need coordination) | 272.8 Vand 95% coincidence are repository scenario inputs/results, not national measurements. |

---

## 5. Tier 1 Catalog — 12 Reported Products and Measures; Availability Varies (`SOL-01` .. `SOL-12`)

### `SOL-01` — FUN Program (Flexibel Uitnutten Net — Dynamic & Non-Firm Capacity Release)
- **Domain & Voltage Scope:** Grid Operations & Capacity Release • **Source / Scenario Date:** `2025 – H1 2026 (Reported 2026-07-30)`
- **Engineering / Market Mechanism:** Strategic Enexis KPI combining probabilistic load-diversity analysis, dynamic thermal headroom, and non-firm/time-bound contracts to issue transport capacity ahead of multi-year copper/transformer buildouts.
- **Effect and Evidence Scope:** Enexis reports 542 MW FUN capacity in 2025 and 219 MW in H1 2026. The separate 1,150 MVA H1 gross-realization KPI is not directly additive to MW or attributable solely to FUN.
- **Target Enexis Bottleneck:** HS/MS Primary Substations & MS-T rings across all 5 provinces
- **Source or Background Reference:** [Enexis Holding N.V. Halfjaarbericht 2026 — Doelstellingen en prestaties](https://publicaties.enexis.nl/halfjaarbericht/doelstellingen-en-prestaties)

### `SOL-02` — TBTR 'Blokstroom' Night-Block Transport Right (00:00–06:00)
- **Domain & Voltage Scope:** Contracts & Tariffs • **Source / Scenario Date:** `Codebesluit 2024-07-11 / Active Enexis Product 2025–2026`
- **Engineering / Market Mechanism:** Enexis time-block transport product for contracted capacity from 00:00 to 06:00, subject to local availability and agreement. A 75% credit applies to the contracted-power tariff component, not the complete bill.
- **Effect and Evidence Scope:** May accommodate suitable night-time processes, depot charging or storage within the contracted window; neither immediate queue bypass nor capacity for every applicant is guaranteed.
- **Target Enexis Bottleneck:** Grootverbruik ($> 3\times 80\text{ A}$) Afname waiting queue (11,128 requests)
- **Source or Background Reference:** [Enexis Alternatieve Transportrechten: Blokstroom & ACM/UIT/619367](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/blokstroom)

### `SOL-03` — Groepstransportovereenkomst (GTO, ACM/UIT/636594) & Industrial Smart Energy Hubs
- **Domain & Voltage Scope:** Contracts & Energy Hubs • **Source / Scenario Date:** `2025-11-26 (1st Regular GTO) – 2026`
- **Engineering / Market Mechanism:** A GTO lets an eligible group share a collective transport envelope, with enforceable monitoring and control. The permissible grouping and network constraints require operator assessment.
- **Effect and Evidence Scope:** Enexis signed its first GTO with 14 EHP-P firms at Pannenweg II on 26 November 2025. The release gives no 1,600/493 kW ratio, universal compression percentage or extra physical grid capacity.
- **Target Enexis Bottleneck:** Business parks (bedrijventerreinen) on congested MS-T/MS-D feeders
- **Source or Background Reference:** [Enexis Groep: Eerste GTO met 14 bedrijven op Bedrijvenpark Pannenweg](https://www.enexisgroep.nl/nieuws/enexis-sluit-eerste-groepstransportovereenkomst-met-14-bedrijven-op-bedrijvenpark-pannenweg-mijlpaal-voor-slim-en-duurzaam-stroomverbruik/)

### `SOL-04` — AMvB 'Spitsstrook' Exemption (Vrijstelling enkelvoudige storingsreserve voor Opwek)
- **Domain & Voltage Scope:** Grid Operations & Regulation • **Source / Scenario Date:** `IP 2026 Peildatum 2026-01-01 / Published 2026-04-23`
- **Engineering / Market Mechanism:** Statutory exemption allowing DSOs/TSO to load redundant N-1 reserve HS/MS transformers with curtailable renewable solar/wind feed-in under automated trip protection during contingencies.
- **Effect and Evidence Scope:** Conditional use of reserve capacity can increase renewable feed-in opportunities. The cited plan contextualizes the measure; a universal 1,300 MW delivered effect is not established here.
- **Target Enexis Bottleneck:** HS/MS Substation Opwek bottlenecks (Groningen, Drenthe, Noord-Brabant, Limburg)
- **Source or Background Reference:** [Enexis Definitief Investeringsplan 2026-2035 (Section 3.2.1, p. 23)](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf)

### `SOL-05` — GOPACS Intraday Congestion Spreads (IDCONS), CSC & MLOEA Coupling
- **Domain & Voltage Scope:** GOPACS & Market Redispatch • **Source / Scenario Date:** `Upgraded 2026-09-24 through 2026-10-21`
- **Engineering / Market Mechanism:** Joint TSO-DSO congestion platform matching upward/downward intraday location-tagged bids (IDCONS) and activating Capaciteitssturingscontracten (CSC). Upgraded in Oct 2026 to link CSC, TDTR, and VVTR contracts directly with MLOEA (multiple suppliers on one connection).
- **Effect and Evidence Scope:** GOPACS coordinates eligible redispatch and contract activations. Enexis’s 596,385 MWh 2026 planning flex need is not a GOPACS procurement commitment or achieved delivered volume.
- **Target Enexis Bottleneck:** 115 TenneT Fase 2 + 36 Enexis scarcity HS/MS stations
- **Source or Background Reference:** [GOPACS Product Release Notes (Sept–Oct 2026: CSC, TDTR/VVTR & MLOEA)](https://www.gopacs.eu/product-release-notes/)

### `SOL-06` — Multi-Asset Cable Pooling and Shared Connection Concepts
- **Domain & Voltage Scope:** Contracts & Tariffs • **Source / Scenario Date:** `Effective 2026-01-01`
- **Engineering / Market Mechanism:** Eligible assets may share a physical connection under applicable agreements and code conditions. Check the current legal form, participant eligibility, metering and network capacity for each project.
- **Effect and Evidence Scope:** Co-location may reduce connection requirements where profiles complement each other; neither peak reduction nor elimination of feeder bays is automatic.
- **Target Enexis Bottleneck:** MS-T / HS connections with low single-asset load factor ($< 25\%$)
- **Source or Background Reference:** [Enexis flexibility products — group transport context; cable pooling requires its own applicable terms](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/groepstransportovereenkomst)

### `SOL-07` — $10\text{ kV} \to 20\text{ kV}$ Distribution Uprating & Modular 'Bouwsteen' Substations
- **Domain & Voltage Scope:** Grid Hardware & Reinforcements • **Source / Scenario Date:** `2026–2035 Plan (Published 2026-04-23)`
- **Engineering / Market Mechanism:** Voltage uprating and modular stations are reinforcement options. For equal apparent power, resistance and power factor, doubling voltage halves current and quarters conductor $I^2R$ loss; insulation, equipment and protection must also permit uprating.
- **Effect and Evidence Scope:** The IP2026 investment program forecasts lower residual demand deficits after planned construction. Its portfolio totals are planning quantities, not benefits caused solely by 10-to-20 kV conversion.
- **Target Enexis Bottleneck:** All 5 provinces (HS/MS, MS-T/MS-D 48,400 km, LS 69,400 km)
- **Source or Background Reference:** [Enexis Definitief Investeringsplan 2026-2035 (Chapters 4, 6 & 8)](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf)

### `SOL-08` — Societal Prioritization and Municipal 'Eerder aanvragen'
- **Domain & Voltage Scope:** Regulation & Queue Governance • **Source / Scenario Date:** `2026-10-01 (earlier applications); staged capacity release from October 2026`
- **Engineering / Market Mechanism:** The repaired priority framework distinguishes congestion relievers, safety and basic needs, subject to eligibility. Municipal earlier applications support planning up to ten years ahead; they do not guarantee capacity.
- **Effect and Evidence Scope:** October 2026 map: phased allocation of up to 195 MW for about 2,500 priority applications (south up to 97 MW/1,200; north up to 98 MW/1,300). These are planned maxima, not completed allocations. The former 101-station count is unsupported. Source: https://www.enexisgroep.nl/media/arahmaos/landkaart-vrijgave-capaciteit-v1.pdf
- **Target Enexis Bottleneck:** Merged kleinverbruik/grootverbruik societal waiting queue (>85,000 blocked homes)
- **Source or Background Reference:** [Enexis — Ruimte vrij op het stroomnet voor klanten op de wachtlijst](https://www.enexis.nl/nieuws/2026/10/ruimte-vrij-op-het-stroomnet-voor-klanten-op-de-wachtlijst)

### `SOL-09` — ACM 'GOTORK' Unused Transport Rights Procedure
- **Domain & Voltage Scope:** Regulation & Queue Governance • **Source / Scenario Date:** `Codebesluit 2024-04-16 / Enexis Enforcement Nov 2024 – 2026`
- **Engineering / Market Mechanism:** The GOTORK procedure can reduce unused contracted capacity in congested areas subject to usage thresholds, notice, consultation and reasonable prospective-use safeguards; it is not automatic confiscation of idle rights.
- **Effect and Evidence Scope:** Enexis reports approaching 14 customers in its 2025 pilot; six reductions released over 26 MW of contracted rights. Reduction of rights is not necessarily an equal increase in physical network capacity.
- **Target Enexis Bottleneck:** Underutilized Grootverbruik GTV allocations across congested MS/HS substations
- **Source or Background Reference:** [ACM Codebesluit GOTORK (ACM/UIT/612014) & Enexis Jaarverslag 2025](https://www.acm.nl/nl/publicaties/codebesluit-niet-gebruikte-transportrechten-gotork)

### `SOL-10` — Enexis 'ZonBalans', Congestion-Neutral Batteries and RTI
- **Domain & Voltage Scope:** Contracts & Grid Operations • **Source / Scenario Date:** `Active Enexis Operational Products (2025–2026)`
- **Engineering / Market Mechanism:** Product-specific transport restrictions and interfaces can align generation or battery operation with local constraints. Eligibility, offered windows and control requirements must be checked against current Enexis terms.
- **Effect and Evidence Scope:** Potential access depends on the local network and contract. The cited page does not establish a universal 70% export entitlement or an unconditional zero-congestion guarantee for batteries.
- **Target Enexis Bottleneck:** 4–10 yr commercial Opwek & BESS queues on saturated MS feeders and HS/MS stations
- **Source or Background Reference:** [Enexis Zakelijk Flexibiliteitsoplossingen: ZonBalans, Congestieneutrale Batterij & RTI](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/zonbalans)

### `SOL-11` — Upstream TenneT Flexibility and Staged Capacity Release
- **Domain & Voltage Scope:** TSO–DSO Upstream Relief • **Source / Scenario Date:** `Apr 2025 (9.1 GW TDTR) – Apr/Jun 2026 (966 MW & Sequoia)`
- **Engineering / Market Mechanism:** Time-duration transport rights, operational limits and appropriately contracted storage may improve upstream network utilization. Quantified headroom requires the relevant network study and contract.
- **Effect and Evidence Scope:** The April 2026 Enexis announcement comprised 70 MW in Limburg and 264 MW in Brabant immediately, plus 632 MW conditional on a station expected at end-2026; customer offers were expected later. It was not 966 MW already delivered in April.
- **Target Enexis Bottleneck:** 115 TenneT Fase 2 met CM upstream-locked HS/MS substations across all 5 provinces
- **Source or Background Reference:** [Enexis & TenneT: Bijna 1.000 MW transportcapaciteit vrijgegeven in Brabant en Limburg](https://www.enexis.nl/nieuws/2026/04/bijna-1000-megawatt-transportcapaciteit-vrijgegeven)

### `SOL-12` — RVO Flex-e and Energy-Hub / Charging Support Programs
- **Domain & Voltage Scope:** Subsidies & Hub Co-Financing • **Source / Scenario Date:** `May–Oct 2026 (Flex-e) & 2026-10-01 to 2027-05-01 (EHUB)`
- **Engineering / Market Mechanism:** Flex-e supports eligible scans, feasibility studies and flexibility measures. Other hub and charging programs have separate eligibility, budgets and application windows; participation is not a grant award.
- **Effect and Evidence Scope:** The 2026 Flex-e measures tier offered 40% support, normally EUR 25,000–300,000 per project, with a EUR 16.15M budget. About EUR 35.48M granted plus pending by mid-October is subscription, not all awarded or installed capacity.
- **Target Enexis Bottleneck:** CAPEX barrier for Grootverbruikers ($> 3\times 80\text{ A}$), GTO Energy Hubs & e-truck depots
- **Source or Background Reference:** [RVO Subsidieregelingen Flex-e (Stcrt. 2026, 25389), EHUB & Stimuleringsprogramma Energiehubs](https://www.rvo.nl/subsidies-financiering/flex-e)

## 6. Tier 2 Catalog — 12 Pilot and Development Reports; Status Varies (`TRL-01` .. `TRL-12`)

### `TRL-01` — NO-GIZMOS Smart Neighborhood Home Batteries (Ansen, Drenthe)
- **Domain & Voltage Scope:** BTM EV, Heat Pump & Home Battery • **Source / Scenario Date:** `2024 – 2026 Pilot & Evaluation Report`
- **Engineering / Market Mechanism:** Enexis field trial in village Ansen (Drenthe) operating 9 smart batteries (iwell) across 8 households and the village hall (dorpshuis) steered via CGI Energy Islands software to actively damp local MS/LS solar and evening peaks instead of amplifying market-price spikes.
- **Effect and Evidence Scope:** The Ansen pilot uses nine batteries across eight homes and the village hall. Enexis reports a local average 5% MV peak reduction; this is not a national performance guarantee.
- **Target Enexis Bottleneck:** Rural MS/LS E-ruimtes & 400 V LV feeders with high PV/heat-pump penetration
- **Source or Background Reference:** [Enexis Innovatieproject NO-GIZMOS: Slimme thuisbatterijen in Ansen (Drenthe)](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/no-gizmos)

### `TRL-02` — HomeWizard Plug-in Home Battery ('Stekkerbatterij') Grid-Aware Pilot in Limburg
- **Domain & Voltage Scope:** BTM EV, Heat Pump & Home Battery • **Source / Scenario Date:** `Launched Aug 2026 (Reg. cutoff 2026-10-01; runs into 2027)`
- **Engineering / Market Mechanism:** Enexis and HomeWizard investigate plug-in home batteries in Limburg. HomeWizard and user settings control operation; Enexis says it does not directly control participants’ batteries.
- **Effect and Evidence Scope:** The page describes research into local peak effects and registration through 1 October 2026. It reports no voltage ceiling, annual-yield loss or verified 2027 completion date.
- **Target Enexis Bottleneck:** Limburg 400 V LV residential feeders with dense rooftop PV
- **Source or Background Reference:** [Enexis Innovatieproject: Impact van plug-in thuisbatterijen onderzoeken met HomeWizard](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/homewizard)

### `TRL-03` — Pilot 'Dim een beetje mee!' Residential Solar PV Curtailment (Zonnedimmer)
- **Domain & Voltage Scope:** BTM EV, Heat Pump & Home Battery • **Source / Scenario Date:** `Completed Enexis Pilot (Evaluated 2025–2026)`
- **Engineering / Market Mechanism:** The completed 20 May–30 June 2025 pilot remotely dimmed participating solar inverters after Enexis calls in selected Helmond/Waalwijk neighborhoods and compensated curtailed kWh.
- **Effect and Evidence Scope:** Enexis expanded targeted Zonnedimmer invitations in 2026. The pilot supports remote curtailment feasibility, not a measured avoided-outage count, 248.8 V ceiling or autonomous $P(U)$ control result.
- **Target Enexis Bottleneck:** 39,150 MS/LS E-ruimtes & 400 V solar-saturated street cables
- **Source or Background Reference:** [Enexis Innovatieproject Zonnedimmer: Pilot 'Dim een beetje mee!'](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/zonnedimmer)

### `TRL-04` — Netbewust Thuisladen & Publiek Laden (NBL) + GOPACS Integration
- **Domain & Voltage Scope:** BTM EV, Heat Pump & Home Battery • **Source / Scenario Date:** `Winter 2025 Pilot -> GOPACS Live Support 2026-09-24`
- **Engineering / Market Mechanism:** Netbewust thuisladen tests shifting home EV charging away from winter evening peaks. Public charging and GOPACS controllable-device features are separate initiatives and should not be treated as the same measured deployment.
- **Effect and Evidence Scope:** Enexis reports up to 68% lower evening consumption for a fixed-tariff household subgroup in its pilot; effects depend on participants and controls, and are not a universal charging-peak reduction.
- **Target Enexis Bottleneck:** 27 critical winter-peak HS/MS stations & urban LV charging feeders
- **Source or Background Reference:** [Enexis Innovatieproject: Netbewust thuisladen & NBNL/GOPACS NBL](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/netbewust-thuisladen)

### `TRL-05` — Multi-Supplier BTM Device Steering & Hybrid Heat Pump Switch-Over
- **Domain & Voltage Scope:** BTM EV, Heat Pump & Home Battery • **Source / Scenario Date:** `Active 2025–2026 Winter Seasons`
- **Engineering / Market Mechanism:** Enexis describes voluntary cooperation with energy suppliers on flexible household devices in selected areas. Device availability and enrollment vary by supplier and initiative.
- **Effect and Evidence Scope:** The supplier-cooperation page does not establish a universal peak-reduction percentage. Dalen’s separate 10–25% result belongs to its specific heat-pump pilot (TRL-11).
- **Target Enexis Bottleneck:** Winter evening LV/MS residential heating peaks (incl. Noord-Brabant)
- **Source or Background Reference:** [Enexis: Samenwerken met energieleveranciers om meer ruimte te maken op het stroomnet](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/samenwerken-met-energieleveranciers)

### `TRL-06` — BuurtNet App and Loaned P1 Dongle for Neighborhood Advice
- **Domain & Voltage Scope:** BTM EV, Heat Pump & Home Battery • **Source / Scenario Date:** `Phase 2 Pilot: Dec 2025 – Apr 2026`
- **Engineering / Market Mechanism:** The developing BuurtNet service offers 48-hour local advice and household insights. Pilot participants can borrow a dongle without charge; this is not free ownership.
- **Effect and Evidence Scope:** The pilot investigates behavioral changes and local grid awareness; a guaranteed transformer-capacity gain is not established.
- **Target Enexis Bottleneck:** Congested LS neighborhoods awaiting Buurtaanpak reinforcement
- **Source or Background Reference:** [Enexis Innovatieproject: Pilot BuurtNet](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/buurtnet)

### `TRL-07` — LV-NExT Challenge and 'Rooibot' Cable-Extraction Prototype
- **Domain & Voltage Scope:** Grid Hardware & Robotics • **Source / Scenario Date:** `Sept 2025 – 2026 Open-Hardware Release`
- **Engineering / Market Mechanism:** Enexis shares information on a tested cable-extraction prototype for further development, testing and certification. Open innovation does not establish an open-source hardware/software license.
- **Effect and Evidence Scope:** Potential ergonomic and delivery benefits remain subject to deployment. The 458/888 neighborhood planning comparison is a feasibility plan, not an executed-neighborhood rate caused by this prototype.
- **Target Enexis Bottleneck:** Technician shortage & 69,400 km LS / 48,400 km MS cable replacement rate
- **Source or Background Reference:** [Enexis Innovatieproject: Slimmer kabels rooien met de Rooibot](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/rooibot)

### `TRL-08` — GOPACS Active Reactive Power ('Blindvermogen') Pilot & Joule4Joule Neighborhood Storage
- **Domain & Voltage Scope:** GOPACS & Multi-Carrier Storage • **Source / Scenario Date:** `2025-04-28 (GOPACS Q-Pilot) – 2026`
- **Engineering / Market Mechanism:** Research lead combining reactive-power services with electricity/heat storage concepts. Source access and project-specific operating evidence remain incomplete; no integrated deployment is established here.
- **Effect and Evidence Scope:** Reactive support can change current and voltage subject to network conditions. The cited pilot does not establish a measured seasonal-storage benefit or guaranteed additional MW.
- **Target Enexis Bottleneck:** Inductive MS feeders with poor power factor & all-electric districts
- **Source or Background Reference:** [GOPACS Pilot compensatie blindvermogen & Enexis Joule4Joule](https://www.gopacs.eu/nieuws/pilot-blindvermogen/)

### `TRL-09` — Prefab Transport Distribution Stations and Standardized Construction
- **Domain & Voltage Scope:** Execution & Modular Build • **Source / Scenario Date:** `Jan 2025 – H1 2026 Rollout`
- **Engineering / Market Mechanism:** Enexis announced a standardized construction approach and plans for 800 transport distribution stations over eight years. Other connector, tender and refurbishment initiatives need their own evidence.
- **Effect and Evidence Scope:** The stated goal is 100–120 stations annually versus roughly ten previously, with up to a year shorter construction. These are targets; H1 2026 gross MVA realization does not prove causality or the target annual rate.
- **Target Enexis Bottleneck:** Technician & civil execution bottleneck across MS transport stations and 39,150 E-ruimtes
- **Source or Background Reference:** [Enexis Groep: Nieuwe bouwmethode versnelt transportverdeelstations van 10 naar 120 per jaar](https://www.enexisgroep.nl/nieuws/nieuwe-bouwmethode-enexis-zorgt-voor-grote-versnelling-in-bouwtijd-van-transportverdeelstations/)

### `TRL-10` — Mobile Winter-Peak Battery in Oudleusen (1.272 MVA / 1.688 MWh)
- **Domain & Voltage Scope:** Grid Hardware & Telemetry • **Source / Scenario Date:** `2025-11-26 (Oudleusen BESS) & FY 2025 Telemetry Rollout`
- **Engineering / Market Mechanism:** Enexis announced four temporary battery containers in Oudleusen, each 318 kVA and 422 kWh, for expected winter peak relief.
- **Effect and Evidence Scope:** The installation was intended to reduce preventive outages. The announcement is not a completed-winter effectiveness study or evidence of a four-hour N-1 reserve, STATCOM or signed-PTDF control outcome.
- **Target Enexis Bottleneck:** Winter frost-peak MV pockets (Station Ommen Dante) & unmonitored MS/LS substations
- **Source or Background Reference:** [Enexis Groep: Mobiele batterij in Oudleusen (1,27 MVA) & Jaarverslag 2025 Dynamisch Systeembeheer](https://www.enexisgroep.nl/nieuws/enexis-plaatst-mobiele-batterij-in-oudleusen-om-winterse-stroompieken-op-te-vangen/)

### `TRL-11` — DACS-HW Hybrid Heat-Pump Pilot in Dalen
- **Domain & Voltage Scope:** BTM Heat & Multi-Carrier Storage • **Source / Scenario Date:** `2025-04-09 (Joule4Joule MOOI) & 2025-11-27 (DACS-HW Dalen Results)`
- **Engineering / Market Mechanism:** The consortium centrally steered 100 hybrid heat pumps in Dalen, with approximately 40% neighborhood participation and residents able to opt out for comfort.
- **Effect and Evidence Scope:** Enexis reports 10–25% evening-peak reduction for this neighborhood and test setup, with comfort preserved. It does not report the repository’s synthetic thermal temperatures, a 72-hour frost test or proved transformer-burnout prevention.
- **Target Enexis Bottleneck:** Winter LV heating peaks & summer PV backfeed across residential neighborhoods
- **Source or Background Reference:** [Enexis Groep — DACS-HW pilot Dalen results, 27 November 2025](https://www.enexisgroep.nl/nieuws/slimme-aansturing-van-hybride-warmtepompen-biedt-oplossing-tegen-netcongestie-op-het-laagspanningsnet-pilot-dacs-hw-in-dalen-toont-het-potentieel-aan/)

### `TRL-12` — Enexis 'Groengasboosters' (Eursinge, Tilburg, Mill — $139\text{ Mm}^3/\text{yr}$) & Smart DBS Pressure Stations
- **Domain & Voltage Scope:** Multi-Carrier Green Gas Relief • **Source / Scenario Date:** `2024 – Aug 2026 (Eursinge, Tilburg, Mill & DBS Pilot)`
- **Engineering / Market Mechanism:** Gas boosters can move local biomethane into higher-pressure networks when regional acceptance is constrained. Specific locations, availability and future expansion require project records.
- **Effect and Evidence Scope:** Enexis reports $139\text{ million m}^3$ green-gas injection in 2025. This annual total does not establish dedicated winter backup, savings per booster or the asserted national share.
- **Target Enexis Bottleneck:** Rural biomethane curtailment & winter molecular backup for hybrid industrial/residential heating
- **Source or Background Reference:** [Enexis Innovatieproject: Groen gas booster & Jaarverslag 2025 ($139\text{ Mm}^3$ groengas)](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/groen-gas-booster)

## 7. Tier 3 Catalog — 9 Research Proposals; Benefits Not Established (`RND-01` .. `RND-09`)

### `RND-01` — Research: Dynamic Normally Open Point Reconfiguration
- **Domain & Voltage Scope:** Algorithmic & Multi-Carrier R&D • **Source / Scenario Date:** `Authored synthetic benchmark (2026)`
- **Engineering / Market Mechanism:** Research proposal for remotely controlled radial reconfiguration, subject to upstream capacity, protection, switching and voltage constraints. The repository evaluates a small candidate sweep, not an implemented MISOCP control system.
- **Effect and Evidence Scope:** Synthetic 7.30 km benchmark: 112.8% to 67.5% peak loading and 204.0 to 95.0 kW losses under authored inputs. It is not actual Zwolle feeder data, a TNO field result or a deployable switching instruction.
- **Target Enexis Bottleneck:** Asymmetrically loaded adjacent HS/MS stations (e.g., ZLH/ZLF, EHVW/EHVN, HTN/OS)
- **Source or Background Reference:** [Repository synthetic branch-flow benchmark; Enexis open-data portal is background only](https://www.enexis.nl/over-ons/waar-staan-wij-voor/open-data)

### `RND-02` — Research: Weather-Informed Dynamic Transformer Rating
- **Domain & Voltage Scope:** Algorithmic & Multi-Carrier R&D • **Source / Scenario Date:** `v2.0 Engineering Lead (2026)`
- **Engineering / Market Mechanism:** Proposal to combine weather observations with calibrated transformer thermal models. The current repository uses assumed temperature and load profiles and does not ingest KNMI weather or field telemetry.
- **Effect and Evidence Scope:** No site-specific MVA headroom or safe aging bound is established. Equipment parameters, enclosure effects, loading history and contingency requirements need validation.
- **Target Enexis Bottleneck:** 27 critical winter-peak HS/MS watchlist stations (e.g., 's-Hertogenbosch Noord)
- **Source or Background Reference:** [KNMI Open Data Platform + Enexis Update Netcapaciteit September 2026](https://dataplatform.knmi.nl/)

### `RND-03` — Signed-PTDF 'Congestieverzachter' BESS Siting with Anti-Gaming SoC Envelopes
- **Domain & Voltage Scope:** Algorithmic & Multi-Carrier R&D • **Source / Scenario Date:** `v2.0 Optimization Lead (2026)`
- **Engineering / Market Mechanism:** Research proposal to locate and dispatch storage using directional network sensitivities and state-of-charge constraints. Eligibility for priority and actual congestion relief require operator assessment.
- **Effect and Evidence Scope:** The four listed Brabant stations account for about 52.8% of combined theoretical 2026 flex MWh. This concentration does not establish achievable storage relief or chronological charging opportunities.
- **Target Enexis Bottleneck:** Top Bijlage 10.6 MWh flexibility stations & ACM Category 1 fast-track queue
- **Source or Background Reference:** [ACM Codebesluit Prioriteringsruimte 2025 (ACM/UIT/652233) & Enexis IP 2026 Bijlage 10.6](https://www.acm.nl/nl/publicaties/codebesluit-prioriteringsruimte-transportverzoeken-2025)

### `RND-04` — Industrial 'Blokstroom' + High-Pressure Steam / PCM Thermal Accumulators
- **Domain & Voltage Scope:** Algorithmic & Multi-Carrier R&D • **Source / Scenario Date:** `v2.0 Multi-Carrier Lead (2026)`
- **Engineering / Market Mechanism:** Research proposal to combine suitable industrial electric heating with thermal storage and available off-peak transport windows. Charge power, usable heat capacity, losses and process continuity must be sized together.
- **Effect and Evidence Scope:** The authored +880 MW MS-domain cluster estimate is not verified flexible heat demand. No universal 18-hour bridge, zero daytime demand or fixed steam-accumulator duration is established.
- **Target Enexis Bottleneck:** Agro-food, dairy, starch & paper clusters on Enexis 10/20 kV MS-T feeders
- **Source or Background Reference:** [PBL/TNO MIDDEN Industrial Decarbonisation Database & RVO SDE++](https://www.pbl.nl/en/middenweb)

### `RND-05` — Research: LV State Estimation from Available Network and Weather Data
- **Domain & Voltage Scope:** Algorithmic & Multi-Carrier R&D • **Source / Scenario Date:** `v2.0 Data-Science Lead (2026)`
- **Engineering / Market Mechanism:** Proposal to combine permissioned network data, aggregated consumption and weather with state estimation. These inputs and a trained validated model are not implemented by the illustrative repository figures.
- **Effect and Evidence Scope:** Potential prioritization benefit is unquantified. The 430-neighborhood planning difference is not a measured deployment backlog; aggregation rules alone do not certify privacy compliance.
- **Target Enexis Bottleneck:** 39,150 MS/LS transformer houses & 69,400 km unmetered 400 V LV street cables
- **Source or Background Reference:** [Enexis open-data and energy-data portals — potential inputs; dataset-specific access and privacy assessment required](https://energiedatawijzer.nl/)

### `RND-06` — ACM Time-Differentiated Network Tariffs (GV 2028 & KV 2029) with Randomized EMS Anti-Rebound
- **Domain & Voltage Scope:** Tariff Design & Anti-Rebound Control • **Source / Scenario Date:** `ACM Draft Decisions Published 2026-10-08 (Target Entry: 2028 GV / 2029 KV)`
- **Engineering / Market Mechanism:** Research proposal linked to ACM’s October 2026 tariff consultation: regional large users targeted for 2028 and small users for 2029. Randomized device start times are an additional proposed control measure, not a proved elimination of rebound.
- **Effect and Evidence Scope:** Published expected household peak effects are modeling estimates, not observed connections. A universal industrial reduction or achieved 700,000-home capacity release is not established.
- **Target Enexis Bottleneck:** Coincident 17:00–22:00 residential LV winter peaks & time-blind industrial kWmax tariffs
- **Source or Background Reference:** [ACM Ontwerp-codebesluiten Tijdsafhankelijke Nettarieven Klein- & Grootverbruik (8 okt 2026)](https://www.acm.nl/nl/publicaties/acm-publiceert-voorstel-voor-tijdsafhankelijke-nettarieven-voor-huishoudens-die-ruimte-op-het-elektriciteitsnet-moeten-vergroten)

### `RND-07` — On-Load Regulated Distribution Transformers (RDT / LV OLTC) + 4-Leg Active Phase Balancers
- **Domain & Voltage Scope:** LV Power Electronics & Voltage Control • **Source / Scenario Date:** `v2.1 LV Hardware Lead (Phase to Phase / TNO-2025-R11978, Feb 2026)`
- **Engineering / Market Mechanism:** Research proposal for regulated distribution transformers and phase balancing on voltage-constrained feeders. Ratings, tap steps, protection and neutral-current effects depend on equipment and site conditions.
- **Effect and Evidence Scope:** No universal +75–120% hosting-capacity gain, fixed CAPEX fraction or zero-excavation installation time is established. Broad TNO investment-potential estimates do not validate this hardware design.
- **Target Enexis Bottleneck:** Voltage-constrained LV feeders; the 430-neighborhood planning difference is not an executed backlog count
- **Source or Background Reference:** [Phase to Phase — regulated distribution transformers (technical background)](https://www.phasetophase.nl/kennis-over-netten/ontwerpen-en-bedrijfsvoering/regelbare-distributietrafo/)

### `RND-08` — MV Soft Open Points (Back-to-Back SiC VSC at Netopeningen) & NPR 9090 Bipolar $\pm 350/700\text{ V}$ DC Hubs
- **Domain & Voltage Scope:** MV Power Electronics & DC Microgrids • **Source / Scenario Date:** `v2.1 Power-Electronics Lead (TU Delft Green Village / NEN NPR 9090, 2025–2026)`
- **Engineering / Market Mechanism:** Research proposal for controlled power-electronic links and DC hubs joining compatible generation, storage and loads. Converter rating, isolation, fault response, protection and grid interfaces require detailed design.
- **Effect and Evidence Scope:** Hosting-capacity, conversion-loss and copper savings are site-dependent and unverified here. The Green Village background does not establish the former universal percentage ranges.
- **Target Enexis Bottleneck:** 48,400 km 10/20 kV MS rings across asynchronous HS/MS pockets & 31,400 km OV lighting cables
- **Source or Background Reference:** [TU Delft The Green Village DC Opportunities — project background, not validation of repository percentages](https://thegreenvillage.tudelftcampus.nl/projecten/dc-opportunities)

### `RND-09` — Bivalent Hybrid Electrification (Groengas / Hynetwork) & Heavy-Duty E-Truck 'Charging Energy Hubs'
- **Domain & Voltage Scope:** Multi-Carrier & Heavy E-Freight • **Source / Scenario Date:** `v2.1 Multi-Carrier & E-Logistics Lead (ElaadNL Jan 2026 & Hynetwork Sept 2026)`
- **Engineering / Market Mechanism:** Research proposal to size hybrid industrial heat against its load-duration curve and coordinate freight charging with local generation, storage and transport windows. An 85%-of-hours right does not imply 85–95% annual heat electrification.
- **Effect and Evidence Scope:** ElaadNL’s January 2026 simulations indicate nearly 60% peak-hour reduction potential and identify about 500 promising locations; these are not measured deployments. No universal 55–80% industrial GTV reduction is established.
- **Target Enexis Bottleneck:** Potential industrial heat and freight-charging constraints; the repository MS-domain MW allocation remains an authored estimate.
- **Source or Background Reference:** [ElaadNL Charging Energy Hubs (28 jan 2026) & Gasunie Hynetwork / HyStock](https://elaad.nl/onderzoek-combineren-van-logistieke-laadvraag-met-lokale-opwek-en-opslag-heeft-potentie/)
