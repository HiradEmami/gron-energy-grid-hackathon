# Volume 04: Root Causes — Industrial Electrification, *Dunkelflaute* Aging & Post-*Saldering* Herding

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 04 of 07)**  
> **Scope:** 20 Industrial Clusters (+9,640 MW), Process-CO₂ Triangulation, 72h IEC 60076-7 Dunkelflaute ODE, 2027 Saldering Repeal & 8 Empirical Laws  
> **Matching Print Edition:** [`04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.pdf`](./04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.pdf) • **Interactive Companions:** [Main Atlas Tab 03 (`index.html`)](../../index.html) • [Congestion & Simulators (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Technical Monograph (`docs/Enexis_Grid_Congestion_Technical_Report.md`)](../../docs/Enexis_Grid_Congestion_Technical_Report.md)  
> **Series Navigation:** [← Vol 03](./03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.md) | [README Index](../../README.md) | [Vol 05 →](./05_Network_Topology_AC_DistFlow_and_Power_Electronics.md)


---

## 1. Nine Interlocking Drivers of Dutch Distribution Congestion

Distribution scarcity across Enexis's five provinces is driven not by a single shock, but by **nine simultaneous supply, demand, physical, and market shifts**:
1. **Distributed Solar PV Surge (`~29.4 GWp` DC nationally; `1.24M` Enexis rooftops):** Installed on rural `10 kV` feeders and `0.4 kV` residential streets originally sized for `1.2 kW` load, creating `0.85–1.00` midday export coincidence.
2. **Industrial Heat & Feedstock Electrification (`+9,640 MW` pipeline across `20` regional clusters):** E-boilers, mechanical vapor recompression (`MVR`) heat pumps, electric glass/mineral-wool furnaces, and `H₂` electrolyzers replacing natural gas.
3. **Residential & Commercial Heat Pumps (`~3.05M` units incl. `71.5%` Unregistered Air-to-Air *Airco's*):** Roughly `2.18 million` split-unit air conditioners operate as unregistered space heaters in winter—invisible to DSO asset registers until cold-snap `COP` collapse triggers synchronized feeder spikes!
4. **Passenger EV & Heavy-Duty E-Truck Synchronization:** Unmanaged `11 kW` AC home charging at `17:30–20:00` plus `350–1,000 kW` `MCS` logistics depots along the `A67`, `A16`, `A73`, `A2`, and `A1` corridors.
5. **Hyperscale Data Centers, Cold-Stores & Agro-Food Campaigns:** High-load-factor digital loads plus seasonal `3,200 h/yr` autumn-winter sugar-beet and potato-starch processing peaks (*Cosun Vierverlaten*, *Avebe*).
6. **Upstream TenneT `110/150/380 kV` Cascading Lock (`115/119` Enexis stations):** Regional `HS/MS` headroom is unusable for firm `GTV` until TenneT completes `2030–2035` backbone upgrades.
7. **Static `GTV` Hoarding (*Spookcapaciteit*) & Switchgear Bay Shortages (`12` `Tekort MS velden` stations).**
8. **Permitting, Nitrogen & Technician Bottlenecks (*Maakbaarheidsgat*):** Deferring `~430` *Buurtaanpak* neighborhood reinforcements in 2025 alone.
9. **Post-2027 *Salderingsregeling* Repeal & Dynamic-Tariff `VPP` Battery Herding:** Turning price-chasing home batteries into artificial `1.00`-coincidence feeder spikes unless local voltage-droop controls are mandated.

---

## 2. Industrial Electrification (`20` Clusters) & Process-$\text{CO}_2$ Triangulation Physics

Under the Dutch statutory **`10/20-regel`** privacy rule, grid operators cannot publish individual corporate `EAN` meter loads when `<10` connections or a dominant (`>20%`) customer occupies an aggregate. To prevent conflating TenneT `150/380 kV` chemical complexes with Enexis `10/20 kV` distribution feeders—and to avoid overestimating electrical demand from raw `EU-ETS` $\text{CO}_2$ filings—our pipeline (`src/enexis_graph_topology_pipeline.py`) enforces two strict engineering corrections across all **`20` audited industrial clusters**:

$$\hat{P}_{\text{elec,add},k} = \frac{E_{\text{CO}_2,k} \cdot (1 - \psi_{\text{proc},k})}{\text{EF}_{\text{fuel},k}} \cdot \frac{\eta_{\text{boiler},k}}{\text{COP}_{\text{process},k} \cdot H_{\text{op},k} \cdot 3.6 \times 10^{-3}}$$

1. **Operator Domain Separation (`+9,640.0 MW` Total Pipeline):** Only **`+880.0 MW`** (`+785.0 MW` pure Enexis `10/20 kV` MS + `+95.0 MW` Enexis/`N.V. RENDO` Hoogeveen corridor) lands directly on primary regional `MS` feeders, whereas **`+8,760.0 MW`** lands on TenneT `EHV/HS`, private `GDS` (*Chemelot USG*, *Chemport*, *EMMTEC*), or mixed `TSO+DSO` estates!
2. **Deducting Non-Energetic Process $\text{CO}_2$ ($\psi_{\text{proc},k}$ Saves `1,975.2 MW` Error):** Carbonate calcination in mineral wool/glass (*Rockwool Roermond*: `220 kt CO₂`, $\psi = 0.26$, coke `74 kg/GJ` → avoids a **`49.8 MW_e`** overestimation!), silicon-carbide petcoke reaction (*ESD-SIC*), and ammonia/cracker feedstock emissions cannot be converted as `56.6 kg/GJ` natural-gas boiler fuel. Conversely, green $\text{H}_2$ electrolyzers enforce $\text{COP} \ge 0.50$ (`η_LHV ≈ 65%`), and **autumn/winter agro-campaigns (`3,200 h/yr` vs `8,000 h/yr`)** add **`+450.0 MW`** of winter peak coincidence (`2.50×` multiplier).
3. **2024–2026 De-Industrialization Reality Check:** High European energy/network tariffs and congestion delays triggered concrete plant closures documented in our ledger—including *SABIC Olefins 3* (Apr 2024), *Fuenix Ecogy* bankruptcy (Jul 2025), and *Fibrant*'s 3-plant closure (Oct 2025) at **Chemelot**, *BioMCN* divestment at **Delfzijl**, and *Apollo Vredestein* closure in **Enschede** (Summer 2026).

![Figure 13 — 20 Industrial Clusters: Operator Domain Split (+9,640 MW) & Process-CO₂ Bias Correction](../../assets/figures/fig13_industrial_20clusters_domain_and_co2_bias.svg)

### Complete 20-Cluster Industrial Electrification & Attribution Matrix

| Industrial Cluster (`Province`) | Operator Domain | Est. Existing Load | `2030–2035` Add | $\psi_{\text{proc}}$ | Primary Decarbonization Tech |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Chemport Europe - Delfzijl (Oosterhorn)** (Groningen) | `Private_GDS_TenneT_Coupled` | `190-250 MW` | **`+850 MW`** | `0.22` | MVR heat pumps, H2 electrolyzers (DeltaNor/D |
| **Eemshaven & Oostpolder Hub** (Groningen) | `TenneT_EHV_HS_Direct` | `200-300 MW` | **`+3,500 MW`** | `0.02` | GW-scale PEM/Alkaline Electrolyzers, hypersc |
| **Groningen West Agro-Industry** (Groningen) | `Mixed_TenneT_HS_and_Enexis_MS` | `35-55 MW` | **`+110 MW`** | `0.08` | MVR evaporators, industrial heat pumps, biog |
| **East Groningen Paper/Board & Starch Cluster** (Groningen) | `Mixed_TenneT_HS_and_Enexis_MS` | `70-100 MW` | **`+190 MW`** | `0.05` | E-boilers (15-50 MW), high-temp heat pumps,  |
| **EMMTEC Industry & Business Park (GETEC Park.Emmen)** (Drenthe) | `Private_GDS_TenneT_Coupled` | `55-75 MW` | **`+180 MW`** | `0.04` | Transition from gas CHP to 110kV grid import |
| **Central Drenthe Dairy & Circular Hub** (Drenthe) | `Mixed_TenneT_HS_and_Enexis_MS` | `45-65 MW` | **`+130 MW`** | `0.35` | Spray-drying e-boilers, MVR heat pumps, gree |
| **South-West Drenthe Industrial Estates** (Drenthe) | `Enexis_MS_Primary` | `30-50 MW` | **`+95 MW`** | `0.03` | E-boilers, electric paint/curing ovens, heav |
| **Twente Salt, Defense & Circular Cluster** (Overijssel) | `Mixed_TenneT_HS_and_Enexis_MS` | `95-125 MW` | **`+160 MW`** | `0.28` | Salt MVR electrification, membrane electroly |
| **Almelo Enrichment & XL Businesspark Hub** (Overijssel) | `Mixed_TenneT_HS_and_Enexis_MS` | `65-85 MW` | **`+115 MW`** | `0.02` | Centrifuge cascades, GTO collective EMS + BE |
| **Enschede Brewing, High-Tech & Brownfield Cluster** (Overijssel) | `Enexis_MS_Primary` | `30-45 MW` | **`+75 MW`** | `0.04` | Brewery e-boilers & MVR heat pumps, high-tec |
| **Regio Zwolle & Hessenpoort Smart Energy Hub** (Overijssel) | `Enexis_MS_Primary` | `75-105 MW` | **`+190 MW`** | `0.03` | 20 MW BESS + H2-GO electrolyzer + CEURZ EMS, |
| **Port of Moerdijk & Chemical Cluster** (Noord-Brabant) | `Mixed_TenneT_HS_and_Enexis_MS` | `180-240 MW` | **`+950 MW`** | `0.18` | Electric steam cracker furnaces, motor-drive |
| **Brainport Eindhoven High-Tech & Automotive** (Noord-Brabant) | `Mixed_TenneT_HS_and_Enexis_MS` | `165-215 MW` | **`+650 MW`** | `0.02` | EUV cleanroom fabs (+150 MW), e-truck assemb |
| **Kempen Industrial Hubs & Budel Zinc Cluster** (Noord-Brabant) | `Mixed_TenneT_HS_and_Enexis_MS` | `170-215 MW` | **`+180 MW`** | `0.12` | Flexible zinc electrolysis (~160 MW dynamic  |
| **Noordoost-Brabant Agro-Food & Pharma Cluster** (Noord-Brabant) | `Enexis_MS_Primary` | `115-155 MW` | **`+280 MW`** | `0.04` | E-boilers, high-temp heat pumps, multi-commo |
| **West- & Midden-Brabant Manufacturing & Logistics** (Noord-Brabant) | `Mixed_TenneT_HS_and_Enexis_MS` | `135-185 MW` | **`+390 MW`** | `0.14` | Electric glass-wool melters, e-boilers, logi |
| **Chemelot Industrial Park** (Limburg) | `Private_GDS_TenneT_Coupled` | `150-190 MW` | **`+1,000 MW`** | `0.38` | Electric naphtha crackers (Olefins 4), mecha |
| **Central Limburg Mineral Wool & Paper Cluster** (Limburg) | `Mixed_TenneT_HS_and_Enexis_MS` | `80-110 MW` | **`+210 MW`** | `0.26` | Submerged-arc electric stone-wool melting fu |
| **Noord-Limburg Greenport & Logistics Hub** (Limburg) | `Enexis_MS_Primary` | `90-130 MW` | **`+240 MW`** | `0.03` | All-electric greenhouse heat pumps & LED ass |
| **Zuid-Limburg Paper, Glass & Materials Cluster** (Limburg) | `Mixed_TenneT_HS_and_Enexis_MS` | `55-85 MW` | **`+145 MW`** | `0.16` | 20+ MW e-boiler (Sappi), hybrid/electric gla |

---

## 3. Winter *Dunkelflaute* Transformer Physics (`IEC 60076-7` `72 h` `-10 °C` ODE)

During a mild `+5 °C` winter evening, `IEC 60076-7` Dynamic Transformer Rating (`DTR`) safely rides through a `2–3 hour` residential peak because mineral oil has a `~3 hour` thermal time constant ($\tau_{\text{oil}} = 180\text{ min}$). However, integrating the two-time-constant `IEC 60076-7` ODE ($\tau_{\text{oil}} = 180\text{ min}$, $\tau_w = 7\text{ min}$, enclosed Dutch concrete *compactstation* solar/ventilation penalty $\Delta T_{\text{enc}} = +12\text{ K}$) across a **`72-hour`, `-10 °C` windless *Dunkelflaute*** exposes a critical dielectric failure mode:

- **Unmitigated All-Electric + Resistive *Bijstook* (`1.18 p.u.` frost baseload, `1.72 p.u.` evening peak):** Top-oil temperature fails to cool overnight (`72.5 °C` pre-evening oil on Day 3), driving peak winding hot-spot temperature $\theta_{\text{hs}}$ to **`163.15 °C`** and holding windings above the **`140 °C` free-gas bubble-evolution dielectric flashover threshold for `9.75 hours`**, destroying **`344.1 equivalent days`** of Kraft-paper insulation life in just three days!
- **Bivalent Hybrid Gas Cutover (`T_amb ≤ -2 °C`):** Automatically switching hybrid heat pumps to *groengas*/natural-gas boilers during extreme frost caps transformer loading at `0.78 p.u.`, holding peak $\theta_{\text{hs}}$ at a benign **`53.97 °C`** (`0.00 hours > 140 °C`; **`0.01 days`** aging).

![Figure 14 — 72-Hour (-10 °C) Transformer Hot-Spot Ratcheting vs. Bivalent Hybrid Gas Peak-Shaving](../../assets/figures/fig14_iec60076_72h_dunkelflaute_thermal_curve.svg)

---

## 4. 1 Jan 2027 *Salderingsregeling* Repeal & Dynamic-Tariff `VPP` Battery Herding

Statutory termination of residential net-metering (*salderingsregeling*) on **1 January 2027** accelerates household adoption of `5–15 kWh` behind-the-meter batteries. Without local grid-voltage control, two severe failure modes emerge on `400 V` feeders:
1. **The `10:15` Morning Saturation Cliff:** Greedy self-consumption firmware charges home batteries between `08:00` and `10:15` on sunny days; by `13:00` solar noon, every battery is `100%` full (`SoC`), snapping feeder export right back to the unmitigated `>253 V` inverter-trip ceiling!
2. **Wholesale / Imbalance `VPP` Synchronization (`272.8 V` Spike):** When TenneT imbalance prices spike (`+€1,800/MWh`) or `EPEX` Day-Ahead prices hit `€0.00/MWh`, cloud-aggregated Virtual Power Plants (`VPP`s) command every battery and EV on a street to discharge or charge at **`1.00` simultaneity**—driving terminal voltage to `272.8 V` (`298%` $I^2R$ loss surge). Mandating autonomous **`P(U)` / `Q(U)` inverter voltage-droop curves (`NEN-EN 50549-1`)** + dynamic DSO `kW` envelopes caps street voltage at **`248.8 V`** (`2.87%` loss) with zero cloud latency.

![Figure 15 — Home-Battery Saturation Cliffs & Dynamic-Tariff VPP Herding vs. Autonomous P(U)/Q(U) Droop](../../assets/figures/fig15_post2027_saldering_vpp_herding_vs_droop.svg)

---

## 5. Empirical Laws of Grid Scarcity: Bimodal $H_{\text{eq}}$ Regimes & Lorenz Concentration

Defining **Equivalent Congestion Hours** $H_{\text{eq},s} = E_{\text{flex},s} / \Delta P_s$ (`MWh / MW`) across Enexis's constrained stations reveals why one-size-fits-all battery policies fail, alongside extreme Pareto concentration (`Gini = 0.711` for MW deficits vs. **`Gini = 0.880` in 2026 → `0.983` in 2035** for MWh flexibility):

- **Regime A — Needle-Peak (`H_eq < 50 h/yr`):** Rare winter/solar spikes; solved cheaply via **`TDTR` (`85%` firm hours)**, **`GOPACS IDCONS`**, and mild-weather **`DTR`**.
- **Regime B — Diurnal Cyclic (`50 ≤ H_eq ≤ 400 h/yr`):** Daily `3–5 h` peaks; ideal sweet spot for **`4-hour BESS`**, **`Blokstroom` (`00:00–06:00`)**, and **`GTO` Energy Hubs**.
- **Regime C — Chronic Structural (`H_eq > 400 h/yr`, accounting for `78.8%` of all Enexis MWh!):** Multi-day sustained deficits (e.g., `Moerdijk` `1,884 h/yr`, `Roosendaal` `1,234 h/yr`) where `4-hour` batteries cannot recharge overnight—requiring **`AMvB Spitsstrook` (`N-1` bridge)**, **modular prefab substations**, and **multi-carrier gas/$\text{H}_2$ infrastructure**.

![Figure 16 — Bimodal Equivalent Congestion Hours (H_eq) & Lorenz Pareto Concentration (Gini 0.71–0.98)](../../assets/figures/fig16_heq_regimes_and_lorenz_gini_curves.svg)
