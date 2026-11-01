# Independent skeptic review

Review date: 2026-10-30. Scope: the highest-consequence conclusions in the original 76-entry ledger, reading series, solution catalog, industrial CSV and topology models. Original assertions are preserved in `claims-before.json`; findings below describe those assertions and source code inspected during correction work, not necessarily the final corrected build. Primary sources were inspected before consulting the two first-pass reports. Only this report was edited by this reviewer. The coordinating agent owns source corrections, rebuilding and the mandatory quality gate.

The project has a useful documentary foundation, but several headline conclusions exceed that foundation. The most serious problems are converting annual planning quantities into operational guarantees, calling authored simulations measured pilot outcomes, and presenting internally consistent estimates as independently verified industrial data. An unavailable source is not evidence of falsity. Unsupported details should be removed or explicitly qualified rather than replaced with invented certainty.

## Decisions with the greatest consequence

| Original claim or conclusion | Skeptic verdict | Required treatment |
|---|---|---|
| CNG-02: 75.98 GW gross queues imply 12–16 GW net physical demand after deduplication | Inference not established; cross-operator overlap premise contradicted by map publisher | Retain separate directional/operator queue totals with dates. Remove the claimed net physical deduction. |
| CNG-04 and portfolio: equivalent hours prove multi-day scarcity and a 52% non-copper ceiling | Invalid inference; classification implementation also mixes years | Retain an explicitly defined derived intensity statistic, with its scope limitations. A 52% cap can only be a declared scenario input. |
| AUD-22–24: 2,408 MW baseline, +9,640 MW additions and emissions correction are a verified industrial dataset | Row-level derivation absent; correction audit is circular | Label authored cluster estimates and assumptions. Require source records and a forward calculation before claiming external validation. |
| CNG-25: TNO/Green Village proved 112.8%→67.5% feeder relief | Citation contradicted; numerical output is a local synthetic model | Correct report title/date and label benchmark as illustrative. |
| CNG-27/28: pilots verified 156.2°C→77.3°C, 248.8 V and <3% annual loss | Specific numerical outcomes not supported by cited pilots | Separate documented pilot outcomes from local scenario outputs. |
| AUD-13: geocoding/point-in-polygon establishes 0.0 m physical parcel error | Validation does not establish this accuracy | Keep provenance and administrative containment checks; remove zero-error survey claim. |

## Annual equivalent hours do not identify event duration or battery feasibility

The [Enexis definitive IP2026 PDF](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf), printed p.64, describes flex need as theoretical hourly energy that cannot be transported. Annex 10.6, printed p.134, says its annual MWh already account for planned investment and are not a feasibility assessment; technical/financial limits are not applied. Annex 10.2, printed p.85, also warns that first-year MW can describe an individual MS installation while 2035 MW describe a whole station. These scopes must be reconciled before treating MWh/MW as an exact operational duration. The same plan supports the general need for reinforcement, but does not supply a universal 52% flexibility ceiling.

Mathematical counterexample, not an empirical claim: a 1 MW peak deficit lasting 1,000 consecutive hours and 250 separate four-hour deficits both have 1,000 MWh and 1,000 equivalent full-load hours. A 4 MWh battery with sufficient power and recharge opportunities behaves very differently in those cases. Equivalent hours alone specify neither chronology, overnight recharge headroom, resource availability nor network location. Therefore “>400 hours means sustained multi-day deficit”, “4h BESS saturates on day one”, and “all <=100.7-hour feed-in need is solvable” do not follow from the ratio.

There is a separate implementation issue in `src/visual_problem_and_market_figures.py`, function `build_fig16_heq_regimes_and_lorenz`: it selects every positive first-year demand-MW row and divides 2026 MWh by that MW, including rows whose first deficit is later than 2026 and rows with zero 2026 MWh. Read-only recalculation from the current CSV gave:

| Selection | <50 equivalent hours | 50–400 | >400 |
|---|---:|---:|---:|
| Existing figure loop: any positive first-year MW | 54 | 36 | 13 |
| Additionally require positive 2026 MWh | 18 | 36 | 13 |
| Additionally require first deficit year = 2026 | 18 | 36 | 12 |

The final row matches the manuscript's 66-record selection. Its >400 group totals 461,891 MWh against the full 586,180 MWh demand-flex total. Emmen Weerdinge has 227 MWh in 2026 but a first-year 2030 deficit of 0.5 MW; dividing those gives 454 hours and creates the extra thirteenth record. This is a scope mismatch requiring investigation, not permission to alter the source numbers. The 36 zero-energy rows cannot support statements about actual short peaks.

Decision: define the selection and denominator in code and caption, use neutral “equivalent-hour bands,” and remove operational conclusions unless supported by chronological station profiles and a dispatch model. An assertion that hardcoded output equals 52% only tests the implementation; it does not validate the physical premise.

## Industrial estimates are not independently reconstructed from the cited registries

`data/enexis_grootverbruikers_industrial_clusters.csv` contains authored cluster MW values, uncertainty ranges, process fractions and fuel factors. It does not contain plant-level emissions, reporting years, source table/page references, SDE project IDs, operating hours, COPs or a project-by-project accounting ledger. Source cells mostly name broad institutions or programs. A sum agreeing with 9,640 MW demonstrates arithmetic consistency, not that CES/MIDDEN publishes that sum for these 20 custom clusters.

More importantly, `audit_industrial_clusters_triangulation` in `src/enexis_graph_topology_pipeline.py` starts with the CSV's already-entered `electrification_add_mw_2030_2035`, then calculates:

```text
correction_factor = ((1 - psi) * 56.6) / fuel_ef
naive_equivalent_mw = entered_additional_mw / correction_factor
```

The reported avoided CO2-conversion bias is the difference between this invented inverse estimate and its input. It is not an independent forward reconstruction from verified emissions. Applying this operation across electrolyzers, data centers, charging and thermal-process demand also assumes an unjustified common origin in combustion emissions. The separate forward-calculation helper is potentially useful, but its existence does not prove it generated the CSV.

The [PBL CES3.0 reflection](https://www.pbl.nl/downloads/pbl-2024-reflectie-op-cluster-energiestrategieen-2024-ces30-5312pdf), dated 5 December 2024, printed pp.6–7, says most planned emissions reduction is early-stage and timely delivery is unlikely. Its pp.36–37 say concrete flexibility capacities are generally missing; provincial CES detail is outside this reflection's scope, and the flexibility data worksheet was not shared with the researchers. These are plans, not delivered loads or a validated forecast of these 20 repository clusters. A separate useful datum is its p.36 Chemelot discussion of a 22 MW e-boiler investment and conditional further flexibility; it does not validate the repository's blanket industrial savings percentages.

The [official Emissieregistratie description](https://www.emissieregistratie.nl/over-emissieregistratie) identifies the RIVM/CBS/PBL/Wageningen/Deltares partnership and includes both measured and calculated emissions. Calling it simply “RVO PRTR” is inaccurate. [NEa's participation criteria](https://www.emissieautoriteit.nl/regelgeving/eu-ets-stationair/deelnamecriteria) include production thresholds and specified activities as well as >20 MW thermal input; that threshold is not a universal definition of all ETS facilities.

Decision: keep 2,408 MW, 9,640 MW, the domain split and process fractions only as explicit author estimates pending a row-level derivation. Distinguish baseline versus peak MW, proposed versus committed versus operational projects, and direct DSO loads versus upstream/private-grid loads. Do not call arbitrary range endpoints confidence intervals. Generic privacy restrictions explain a data gap but do not validate a replacement estimate. The [Enexis dataset metadata](https://data.overheid.nl/communities/energie/dataset/enexis-verbruiksdata) supports aggregating at least ten small-user connections; it does not establish a universal statutory 10/20 rule or make all k>=10 outputs privacy compliant.

The claim that industrial heating sized at 25–45% of peak delivers 85–95% of annual heat also needs a load-duration curve. For constant process demand, the installed thermal capacity supplies at most that 25–45% energy share without another source. An 85%-of-hours transport right supplies no missing load-shape evidence. Remove a universal 55–80% eliminated-GTV effect.

## Field results and synthetic results must remain separate

| Claim | Primary evidence actually found | Decision |
|---|---|---|
| CNG-25; 112.8%→67.5% ring loading | The exact [TNO-2026-18185 PDF](https://publications.tno.nl/publication/34646828/8KUunOcm/TNO-2026-18185.pdf) is *Flexibiliteitsrelevante assetbase van het Nederlandse bedrijfsleven*, dated 1 October 2026. Cover and pp.3–6 describe a business asset inventory and conditional flexibility potential; economic and realizable potential are not quantified. | The claimed February SOP/DC demonstration title is wrong. Repository output cannot be attributed to this report. |
| CNG-27; transformer overheating/burnout avoided | [Enexis Dalen release, 27 November 2025](https://www.enexisgroep.nl/nieuws/slimme-aansturing-van-hybride-warmtepompen-biedt-oplossing-tegen-netcongestie-op-het-laagspanningsnet-pilot-dacs-hw-in-dalen-toont-het-potentieel-aan/), results paragraphs: 100 hybrid pumps, approximately 40% participation, 10–25% evening-peak reduction, expressly specific to the neighborhood/test setup, with reported comfort preservation and opt-out. | Retain those bounded outcomes. No 72-hour frost test, 156.2°C→77.3°C measurement or proved transformer-burnout prevention is established. |
| CNG-28; HomeWizard proves voltage ceiling | [Enexis HomeWizard page](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/homewizard), research and FAQ sections: Limburg plug-in battery investigation; registration through 1 October 2026; Enexis does not control the batteries. | No measured 248.8 V ceiling, autonomous P(U) experiment or <3% annual-yield result is reported. |
| Zonnedimmer as autonomous no-cloud droop | [Pilot page](https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/zonnedimmer), completion section: pilot 20 May–30 June 2025, selected Helmond/Waalwijk households, online remote dimming and compensation. [2 June 2026 rollout](https://www.enexisgroep.nl/nieuws/enexis-zet-zonnedimmer-breder-in-om-stroomnet-op-piekmomenten-te-ontlasten/) describes dimming after an Enexis call and approximately 55,000 households invited. | Keep the documented remote-curtailment mechanism; do not equate it to local autonomous voltage droop or invent a measured annual-loss guarantee. |
| AUD-15/CNG-15; 3.25×/69% or 53.9% compression | [26 November 2025 Pannenweg release](https://www.enexisgroep.nl/nieuws/enexis-sluit-eerste-groepstransportovereenkomst-met-14-bedrijven-op-bedrijvenpark-pannenweg-mijlpaal-voor-slim-en-duurzaam-stroomverbruik/) confirms 14 firms under EHP-P, Enexis's first GTO and real-time monitoring. It explicitly says the agreement creates no extra physical grid capacity. | 1,600 kW, 493 kW and universal compression ratios are absent. Retain event; qualify or remove those numerical assertions pending another source. |
| AUD-17; operational 14.7 MW cap plus 20 MW BESS | [CEURZ projects page](https://www.ceurz.nl/projecten), implementation and expansion sections, confirms STELLAR monitoring/control, but describes batteries and electrolysis as technologies being investigated. | General hub supported; exact cap, commissioned battery and co-operational electrolyzer not established. Future study is not commissioned equipment. |

The local model provenance is directly inspectable. `run_enexis_ms_reconfiguration_benchmark` assigns N1–N5 loads and cable lengths as literals. Its docstring calls the ring stylized and acknowledges 8.363 km between real root coordinates while the authored path totals only 7.30 km, less than their straight-line separation. Those lengths cannot describe a real connecting route. `simulate_iec60076_dunkelflaute_aging` prescribes the untreated load curve at 1.18/1.42/1.72 p.u. and the hybrid curve at 0.52/0.68/0.78 p.u.; it does not derive those reductions from Dalen participants, gas availability or a coupled heat-demand simulation. Reproducible output under those assumptions is an educational illustration, not site validation or a safety assurance.

## Queue and map counterevidence

The [capacity-map publisher's FAQ](https://capaciteitskaart.netbeheernederland.nl/info/faq/), sections on queue relationship and colors, explicitly separates TenneT's direct customers from regional-operator customers with no overlap. Red denotes congestion/a queue and is not a categorical statement that every new request is impossible. Feed areas can contain lower-level constraints with different geographical extent. A postcode percentage is not a fraction of customers denied service, an outage probability or proof of identical conditions at every connection.

There is genuine historical evidence for duplicate applications, but not the proposed deduction: [LAN April 2026](https://www.tweedekamer.nl/downloads/document?id=2026D15801), printed p.50, says pre-2025 TenneT applicants sometimes applied at several HV stations. It also says TenneT cleaned the list in 2025 and roughly half the end-2024 applications were honored or cancelled. That cannot be used to subtract a guessed percentage again from H1 2026 totals. Demand and generation applications represent different directions and cannot simply be netted into simultaneous physical demand. A desired future battery fleet is not an identifier-level duplicate ledger.

The date-specific national/provincial postcode percentages remain an unverified historical snapshot while the raw export cannot be recovered/reproduced (HTTP 403 reported by the coordinating reviewer). Do not label them false solely for that reason. Preserve the limitation, denominator, status coding and snapshot date; restore verification only with the raw input and reproducible aggregation.

## Zero-meter precision is not established

The [PDOK Locatieserver](https://www.pdok.nl/pdok-locatieserver) is a geocoding service over government registrations, returning locations for addresses, streets, parcels and other features. A street anchor can locate an industrial cluster approximately; it does not establish its electrical connection topology. [OpenStreetMap's own description](https://www.openstreetmap.org/copyright) identifies community-maintained mapping; it is not a cadastral survey certificate.

`tests/test_adversarial_quality_gate.py::test_gate_1_spatial_point_in_polygon_and_pdok_coords` checks coordinate ranges, provenance strings, and provincial containment with a 150 m tolerance. It does not compare each station with an independently surveyed physical location or verify zero distance to a separately retrieved OSM parcel. Even perfect agreement with a source centroid measures copying/transform consistency, not positional accuracy of the asset on the ground.

Decision: describe points as mapped switchyard/industrial anchors with named provenance and dates. “119/119 administrative containment checks pass, allowing the stated tolerance” is defensible if the gate passes; “0.0 m parcel error” is not established. Separately validate electrical adjacency: nearby coordinates or membership of one province do not prove feeder connectivity.

## Closing review condition

The corrected deliverable should distinguish source-reported observations, planning scenarios, repository-derived aggregates and authored simulations at the point of use. Broad homepage links and HTTP 200 checks do not substantiate a precise number. Preserve supported pilot events and planning tables; withdraw only the unsupported extrapolations. No additional build or test suite was run by this parallel reviewer, as directed by the coordinator; its final build and all 12 quality gates remain required.
