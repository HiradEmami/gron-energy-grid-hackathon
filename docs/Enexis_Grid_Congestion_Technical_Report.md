# Enexis grid congestion: source findings, model scope and potential interventions

Revised 30 October 2026. This report supersedes the earlier version's claims of universal verification, surveyed coordinate precision, operationally validated simulations and guaranteed mitigation effects. It distinguishes source-reported planning figures, repository-derived aggregates, observed pilot results and authored scenarios. Detailed evidence and unresolved claims are recorded in the [engineering review](fact-check/engineering.md), [market/policy review](fact-check/market-policy.md), [economics review](fact-check/economics.md), [independent critic](fact-check/critic.md) and [skeptic review](fact-check/skeptic.md).

## 1. Source data and reconciled quantities

The principal engineering source is the [Enexis final investment plan 2026–2035](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf). The audit retained the [row reconciliation](fact-check/evidence/ip2026-reconciliation.json); the PDF copy and text extraction it was built from are not redistributed here ([how to recreate them](fact-check/evidence/README.md)). The reconciliation matched 714 capacity fields, 714 flexibility fields and 472 scarcity fields after documented normalization. Source `n.v.t.` values normalized to zero for comparison are not measured zero deficits. The duplicated `ODZ-a` identifier on printed page 127 labels an Opwek row; the local normalization to `ODZ-o` is documented.

| Quantity | Reconciled figure | Meaning and limitation |
|---|---:|---|
| Capacity assessment records, appendix 10.2 | 119 | 238 directional demand/feed-in records; not 119 surveyed physical compounds |
| Direct scarcity entities, appendix 10.4 | 118 | Local VVL20 record inherits VVL10 status rather than adding a verbatim source row |
| Direct-source TenneT Fase 2 demand / locally Fase 0 | 114 / 82 | Local inherited-row totals become 115 / 83 |
| Stored distinct station anchors | 118 | Coordinate deduplication of VVL10/VVL20; not an independent asset census |
| First-occurrence demand deficit, all first years | 1,295.5 MW | Non-coincident installation-level sum |
| First-occurrence demand deficit, first year 2026 only | 1,252.6 MW | Not the same basis as post-investment residual station capacity |
| Demand deficit in 2035, appendix 10.2 | 2,852.8 MW | Source planning scenario, station-level 2035 definition |
| First-occurrence feed-in deficit, all first years / 2026 only | 398.1 / 248.7 MW | Non-coincident planning values |
| Feed-in deficit in 2035 | 2,228.3 MW | Source planning scenario |
| Theoretical annual flexibility, 2026 / 2030 / 2035 | 596,385 / 505,820 / 90,192 MWh | Appendix 10.6 includes planned investments; not delivered or necessarily procurable flexibility |
| Demand/feed-in flexibility in 2026 | 586,180 / 10,205 MWh | Preserve direction when comparing with a capacity constraint |
| Demand/feed-in flexibility in 2030 | 467,396 / 38,424 MWh | Planning estimates |
| Demand/feed-in flexibility in 2035 | 521 / 89,671 MWh | Planning estimates |
| Investment-aware residual demand, table 6.5, 2026 / 2030 / 2035 | 1,267 / 381 / 288 MW | Distinct source series; do not substitute appendix first-occurrence sums |

The investment plan's table 2.1 reports 119 HS/MS stations under its asset definition at 31 December 2024. This is distinct from the local map's 118 coordinate anchors and appendix 10.4's 118 scarcity entities. The local scarcity-derived statement that 82 of 83 locally clear records face upstream Fase 2 includes the explicitly inherited VVL20 row. The sole locally Fase 0 record without upstream demand Fase 2 is Eemshaven Midden, whose TenneT demand state is Fase 1. Eemshaven Oost, Meeden and Weiwerd have upstream demand Fase 0 while locally scarce.

Table 5.3 gives industry/new-enterprise demand of 3.6 GW in 2025, 5.3/5.7 GW in the KM/EV scenarios in 2030 and 5.8/6.4 GW in 2035. Datacenters are a separate row (0.03, 0.04/0.05, 0.05/0.06 GW). These are scenarios, not observed realized industrial demand. Mixed solar MWp and other generation MW in asset tables must not be treated as coincident AC export capacity.

### Work-package feasibility and construction

The like-for-like execution gap is approximately **EUR 520 million**, not EUR 514 million. Table 4.1 gives required expenditure of 2,390+2,480+2,500 = EUR 7,370 million and feasible expenditure of 2,150+2,370+2,330 = EUR 6,850 million in 2026–2028. Adding the same EUR 54 million net-related category to both gives EUR 7,424 versus 6,904 million. Subtracting table 9.1's separately rounded EUR 6,910 million from the former mixes bases and produces the spurious EUR 514 million.

Tables 6.1/6.2 show 458 feasible neighborhood interventions against 888 required in **2026–2028**, a 430-neighborhood planning gap. This is not a count of neighborhoods cancelled in 2025. Long lead times reflect permitting, land, design, procurement and construction; one project's schedule is not a universal lead-time guarantee.

Enexis' [January 2025 modular-station announcement](https://www.enexisgroep.nl/nieuws/nieuwe-bouwmethode-enexis-zorgt-voor-grote-versnelling-in-bouwtijd-van-transportverdeelstations/) sets an ambition for 800 stations in eight years and 100–120 annually versus about ten previously, with up to twelve months shorter construction. It does not establish that this annual target had already been achieved. The [H1 2026 performance report](https://publicaties.enexis.nl/halfjaarbericht/doelstellingen-en-prestaties) separately reports EUR 1,165 million quantitative work-package progress, 1,150 MVA gross technically realized capacity and 219 MW created through FUN; causal attribution to a particular construction method is not established.

## 2. Queue quantities and allocation stages

Enexis' H1 2026 report records 10,394 queued applications at end-2025 and 11,128 at mid-2026, with 1,150 additions and 416 removals. These are application counts, not unique facilities or simultaneously measured power. The July 2026 operational change brought small connections into congested-area queues; the September bulletin reports more than 200,000 advance applications and more than 85,000 new homes without immediate connection availability.

The [October 2026 release map](https://www.enexisgroep.nl/media/arahmaos/landkaart-vrijgave-capaciteit-v1.pdf) describes about 1,200 priority applications in South, requesting at most 97 MW, and about 1,300 in North, requesting at most 98 MW: **about 2,500 applications and up to 195 MW** in staged allocation. Its city dots do not establish 101 participating stations, 19 zero-release stations or delivered connections. The [19 October announcement](https://www.enexis.nl/nieuws/2026/10/ruimte-vrij-op-het-stroomnet-voor-klanten-op-de-wachtlijst) distinguishes notifications, offers, local works and physical connection. A capacity allocation is not new installed capacity.

The [autumn 2026 LAN report](https://www.tweedekamer.nl/downloads/document?id=2026D48719), pages 21–23, gives 15,498 regional demand requests totaling 9,986 MW at H1 2026. TenneT's separate direct-customer queue gives 34.2 GW demand and 26.1 GW feed-in. The capacity-map publisher treats regional and direct-TenneT customer queues separately; it does not supply a measured national 60–70% duplicate-request correction. Distinct demand and generation directions cannot be netted into simultaneous consumption.

Red map status indicates congestion and a queue; it is not a universal connection ban, outage probability or measured proportion of denied customers. Historical postcode percentages require the original dated export, code interpretation, joins and denominator. Their source-data access limitation is not evidence that each percentage is false.

## 3. Spatial data, network graphs and industrial scenarios

### Coordinates and connectivity

Stored OSM switchyard anchors and PDOK/CBS boundaries support mapping and administrative consistency checks. Passing the local point-in-province check, which allows a stated tolerance, does not establish **zero-meter positional error**, surveyed parcel accuracy or correct electrical adjacency. The VVL10/VVL20 coordinate coincidence is a local deduplication result.

The Enexis geometry dataset describes station/cable subsets. Public geometry alone does not supply all electrical junctions, impedances, conductor types, operational switch states or protection settings. The repository graph builder is a prototype that snaps accepted line endpoints to station nodes and preserves parallel accepted edges. It does not reconstruct arbitrary cable splice/T-junction nodes, and worst-case linear-time planarization has not been established.

### Industrial estimates and privacy

The 20 industrial-cluster profiles contain an **authored 2,408 MW existing-load scenario and +9,640 MW electrification scenario**. They are not independently validated plant demand, contracted transport rights or a measured coincident Enexis demand forecast. TSO-direct, private-GDS, mixed and Enexis-MS domains must remain distinct. A plant closure, ownership transfer or redevelopment announcement does not establish that a particular station's queue or physical load fell by the assumed amount. Unsupported closure-driven causal narratives have therefore been removed from this report.

The model's CO2-to-electricity conversion, using kilograms CO2/year and kg CO2/GJ fuel, is:

\[
P_e = \frac{CO_2(1-\psi_{proc})\eta}{EF_{fuel}\,3.6\,H_{op}\,COP}.
\]

This yields an average electrical requirement over assumed operating hours, not automatically a peak or transport contract. A denominator using 3.6×10^-3 instead requires tonnes CO2, not kilograms. Process/feedstock CO2 subtraction and fuel-specific emission factors are necessary but do not validate chosen plant fractions. The repository's 1,975.2 MW correction and 450 MW campaign uplift reproduce authored assumptions; the latter is 300×(8000/3200−1). The audit does not ingest twenty independent measured plant CO2 observations. Hydrogen/feedstock substitution requires a material and energy balance.

CBS 82538NED reports aggregate annual energy deliveries, not individual contracted MW. CBS 83882NED is a discontinued household-delivery table by dwelling/resident characteristics, not an industrial capacity registry. Subsidized project MW, nameplate MW, annual MWh and contracted GTV must not be interchanged.

There is no established universal statutory **10/20 privacy safe harbor**. Different datasets use different disclosure and dominance rules: Stedin postcode consumption aggregation, CBS minimum observations and capacity-map suppression are not interchangeable. A count threshold alone proves neither anonymity nor permission. Smart-meter technical voltage data also requires purpose-specific access and processing authority; an open hackathon P4 voltage/asymmetry feed has not been established.

## 4. Executable models and engineering limits

### Synthetic radial branch-flow benchmark

The benchmark uses five authored loads and six segments totaling 7.30 km, with Zwolle place labels. The stored root-coordinate chord is already approximately 8.36 km, so the synthetic network must not be represented as a surveyed operational ZLH–ZLF ring. Reproduced balanced 10 kV results are:

| Internal scenario | Maximum current utilization | Resistive loss | Minimum voltage |
|---|---:|---:|---:|
| Baseline | 112.8322% | 203.9992 kW | 0.9585809 pu |
| Best enumerated switching choice | 67.5365% | 95.0088 kW | 0.9813147 pu |

These are internal simulation outputs, not an Enexis field trial, a TNO result or a switching authorization. The iterative solver uses unrelaxed radial branch-flow equations under balanced constant-power assumptions; it omits unbalance, shunts and many operational constraints. Six-switch enumeration is not an implemented global MISOCP optimization. Iteration limits and a squared-voltage floor limit conclusions about convergence/infeasibility.

The example's 128.7% upstream load, 4.2° phase angle and 1.32× route estimate are scenario inputs. The guardrail routine is not a short-circuit, synchronizing-current, protection-coordination or full security study. Nearby stations need not be safely interconnected.

### Voltage screening versus statutory voltage quality

The solver's **0.95 pu minimum is an authored engineering screening criterion**, not an EN 50160 statutory floor. Under the applicable conditions of **Systeemcode elektriciteit 2026 article 8.3**, low-voltage ten-minute aggregated values must remain within ±10% of nominal for 95% of the week, and within +10%/−15% for all such values. A single instantaneous sample does not by itself establish compliance or violation of that weekly statistical requirement. These conditions must not be replaced by an unqualified instantaneous 207–253 V rule.

### Transformer thermal scenario

The IEC-inspired model uses assumed load profiles, −10°C ambient, a +12 K enclosure increment, and 180/7 minute thermal time constants. It does **not ingest KNMI observations**. The reproduced scenario outputs are 163.15°C versus 53.97°C peak hotspot, 9.75 versus zero hours above a 140°C screening threshold, and 344.06 versus 0.01 equivalent reference-aging days. These are not field measurements or a proof of transformer failure, safety, comfort or annual fuel consumption.

The modeled aging expression is relative aging under selected assumptions, not measured remaining service life. Bubbling/failure behavior depends on material condition, moisture and loading history; 140°C is not a universal inevitable-flashover threshold. Selecting a lower load curve does not implement or validate a −2°C control policy. Older 156.2/77.3°C and 1842× figures describe different or stale scenarios and are not results of this reproduced function.

Dynamic rating requires equipment parameters, current condition, measurements, operating policy and protection review. The earlier universal winter headroom and safe overload percentages are withdrawn.

### Capacity interventions are conditional

At unchanged transferred apparent power and physical impedance, doubling voltage halves current and quarters resistive loss. This idealized relationship does not authorize energizing existing equipment at 20 kV: insulation, switchgear, transformers and protection require qualification. RDTs, phase balancers and soft open points may improve site performance, but fixed hosting gains, cost percentages and universal sub-2 ms fault-blocking guarantees were not validated here.

For a signed PTDF model, relief requires `sign(P_edge) * PTDF(edge,node) * delta_injection < 0`, under a stated slack convention, topology and contingency. Charging versus discharging changes the sign. State of charge, duration, thermal/protection constraints and upstream flows must also be evaluated.

Equivalent full-deficit hours `E/P` are not an hourly chronology, contiguous shortage duration or proof that overnight recharge is impossible. Numerator and denominator must first refer to compatible directions, years and investment assumptions. The former **52% universal non-copper relief ceiling is withdrawn as a physical law**: it was an inserted scenario parameter. The earlier **12–16 GW net shortage estimate is withdrawn** because no request-level reconciliation or defensible simultaneous-demand basis was established.

The 3D interface is an illustrative simulator using authored curves and simplified responses. Its phase/queue labels do not make administrative scarcity decisions or establish real connection availability.

## 5. Contracts, pilots and demonstrated scope

| Instrument or example | Supported statement | Boundary |
|---|---|---|
| Blokstroom | Eligible local demand capacity between 00:00 and 06:00; 75% credit on the Blokstroom GTV tariff component | Not 75% off the entire electricity bill; availability is location-dependent |
| TDTR/TBTR | The ACM decision defines duration/time-block rights; TDTR annual 85% access, generic implementation by October 2025; TBTR availability April 2025 | 9.1 GW identified TenneT potential in the 2025 LAN report is not delivered firm capacity everywhere |
| Congestion participation | Existing code already allowed operator-imposed obligations from 1 MW in designated conditions | The 2024 decision changed conditions, not a universal threshold from 60 to 1 MW; CSP exceptions exist |
| GOTORK | Enexis' 2025 pilot approached 14 customers, reduced rights at six, totaling over 26 MW | Not 2.99 GW; congestion, notice, consultation and reasonable future-use conditions apply |
| Pannenweg II | Enexis signed a GTO with 14 EHP-P firms on 26 November 2025 | No source-supported 493 kW ceiling, 12/3.7 MW ratio or universal 3.25× physical gain |
| Kempisch Bedrijvenpark | Eighteen firms signed an energy-hub cooperation in May 2024 | Agreement is not a measured deployment effect |
| DACS-HW Dalen | 100 hybrid heat pumps, around 40% participation; reported 10–25% evening peak reduction in that neighborhood/test setup | Opt-out existed; does not validate modeled transformer temperatures or a national comfort guarantee |
| Oudleusen mobile battery | Four 318 kVA/422 kWh containers, total 1,272 kVA/1,688 kWh, temporarily installed for winter peak risk | Announcement describes expected local relief, not national N−1 substitution |
| NO-GIZMOS | Nine batteries across eight homes and a village hall in Ansen; pilot-reported local results | Not a nationwide battery benefit guarantee |
| Zonnedimmer | Compensated curtailment trial, 20 May–30 June 2025 in selected Helmond/Waalwijk neighborhoods | Avoiding overload was purpose, not quantified avoided outages |
| HomeWizard | Limburg pilot investigating plug-in battery effects | HomeWizard/user settings control batteries; Enexis does not directly control them in this trial |
| Rooibot | Tested prototype shared through open innovation | Further practical testing, certification and production remain |
| ElaadNL charging hubs | Simulated nearly 60% peak reduction and identified about 500 promising locations | Not 500 measured operational deployments |

Enexis' April 2026 feed-in announcement comprised 70 MW Limburg plus 264 MW Brabant immediate headroom, with another 632 MW dependent on expected year-end commissioning. Local constraints and later customer offers remain relevant; all 966 MW was not delivered in April. Sequoia's 200 MW/800 MWh design and congestion-relief contract describe a planned project, not a commissioned measured benefit.

Municipal earlier applications began on 1 October 2026 for housing and education projects up to ten years ahead, without a capacity guarantee. Education belongs in priority Category 3. The ACM's October 2026 time-dependent-tariff proposals target regional large users in 2028 and small users in 2029; modeled peak reductions/housing opportunities are not observed outcomes. Flex-e 2026 offered up to 40% eligible support subject to conditions and award, not automatic 35% co-funding of any project. Net metering ends on 1 January 2027.

## 6. Economic interpretation and outstanding inputs

BCG's 2024 EUR 10–40 billion opportunity estimate and Ecorys' EUR 8–30 billion average annual benefit scenario for faster TenneT reinforcement are attributed study results with differing counterfactuals and assumptions. They must not be added as independent damage totals. Repository channel allocations, individual project savings, paybacks and benefit/cost rankings are authored scenarios unless supported by their own inputs. TNO asset inventories do not validate the synthetic ring, thermal curves or an individual converter deployment.

A deployment decision still requires measured chronological demand/generation, actual network/protection data, compatible source definitions, asset condition, lawful data access, contract eligibility, location-specific costs and operator approval. Future hydrogen networks/caverns and booster rollout ambitions must remain planning milestones; existing gas assets do not establish guaranteed green-gas supply or universal fuel substitution.

The complete claim-by-claim decisions reside in [audit resolutions](fact-check/audit-resolutions.json). Repository builds and quality gates check consistency and implementation; they are not external factual certification. Historical claims and earlier test outcomes remain available in the [superseded audit log](Adversarial_Audit_and_Revision_Log.md).
