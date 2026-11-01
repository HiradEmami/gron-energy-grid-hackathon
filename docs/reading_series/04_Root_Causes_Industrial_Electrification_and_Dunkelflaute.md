# Volume 04: Illustrative Industrial, Thermal and Battery-Control Scenarios

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 04 of 07)**  
> **Scope:** 20 Authored Cluster Estimates, Synthetic Thermal and Voltage Models, Policy Context and Derived Planning Ratios  
> **Matching Print Edition:** [`04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.pdf`](./04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.pdf) • **Interactive Companions:** [Main Atlas Tab 03 (`index.html`)](../../index.html) • [Congestion & Simulators (`pages/grid_congestion_nl.html`)](../../pages/grid_congestion_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Technical Monograph (`docs/Enexis_Grid_Congestion_Technical_Report.md`)](../../docs/Enexis_Grid_Congestion_Technical_Report.md)  
> **Series Navigation:** [← Vol 03](./03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.md) | [README Index](../../README.md) | [Vol 05 →](./05_Network_Topology_AC_DistFlow_and_Power_Electronics.md)
> **Evidence review (30 October 2026):** [Findings and limitations](../fact-check/FINAL_REPORT.md). Source observations, study estimates and authored scenarios are different evidence classes. Postcode percentages and unsourced market-share estimates remain unverified; simulations are not field results.


---

## 1. Nine Interlocking Drivers of Dutch Distribution Congestion

Distribution scarcity across Enexis's five provinces is driven not by a single shock, but by **nine simultaneous supply, demand, physical, and market shifts**:
1. **Distributed solar:** Export can stress rural MV and residential LV networks. The repository's selected coincidence factors are modeling assumptions, not measured simultaneity for all national PV installations.
2. **Industrial heat and feedstock electrification:** Candidate technologies include e-boilers, heat pumps, furnaces and electrolysis. The repository's 9,640 MW across 20 clusters is an authored scenario, not a verified investment pipeline.
3. **Residential and commercial heat pumps:** Installed-unit statistics include multiple technologies and uses. Air-to-air equipment counts do not establish that every unit supplies winter heating, is unregistered with a DSO or switches simultaneously. Peak demand requires operating profiles and temperature-dependent performance.
4. **Passenger EV & Heavy-Duty E-Truck Synchronization:** Unmanaged `11 kW` AC home charging at `17:30–20:00` plus `350–1,000 kW` `MCS` logistics depots along the `A67`, `A16`, `A73`, `A2`, and `A1` corridors.
5. **Hyperscale Data Centers, Cold-Stores & Agro-Food Campaigns:** High-load-factor digital loads plus seasonal `3,200 h/yr` autumn-winter sugar-beet and potato-starch processing peaks (*Cosun Vierverlaten*, *Avebe*).
6. **Upstream TenneT constraints:** The local matrix has 115/119 phase-2 demand classifications including one inherited co-located record. This does not prove every downstream request is impossible until 2030–2035.
7. **Static `GTV` Hoarding (*Spookcapaciteit*) & Switchgear Bay Shortages (`12` `Tekort MS velden` stations).**
8. **Delivery constraints:** Permitting, land, staffing and equipment can constrain reinforcement; the 430-neighborhood planning difference is not a count of 2025 execution deferrals.
9. **Post-2027 net-metering change and control incentives:** Common price signals can synchronize flexible devices. The extent depends on controls and profiles; unity coincidence and mandatory local droop are not established.

---

## 2. Industrial Electrification (`20` Clusters) & Illustrative Process-$\text{CO}_2$ Sensitivity

The **20 industrial cluster profiles are authored scenarios**. Their 2,408 MW existing and 9,640 MW additional loads are not independently reconstructed from facility emissions, operating hours or committed project identifiers. The pipeline groups these input estimates by operator domain and demonstrates sensitivity to assumed process-emission fractions. Its back-calculation does not validate the inputs. Statistical disclosure rules are dataset-specific and do not establish general legal permission or GDPR compliance.

$$
\hat{P}_{\text{elec,add},k} = \frac{E_{\text{CO}_2,k} \cdot (1 - \psi_{\text{proc},k})}{\text{EF}_{\text{fuel},k}} \cdot \frac{\eta_{\text{boiler},k}}{\text{COP}_{\text{process},k} \cdot H_{\text{op},k} \cdot 3.6 \times 10^{-3}}
$$

**Units and provenance:** In this illustrative equation, $E_{\text{CO}_2,k}$ is in **tonnes $\text{CO}_2$ per year**, the fuel factor is in **kg $\text{CO}_2$/GJ**, and operating hours are in **h/year**; efficiency and COP are dimensionless. The factor $3.6 \times 10^{-3}$ combines 3.6 GJ/MWh with the tonne-to-kilogram conversion. If emissions were entered in kg, this factor would instead be 3.6. The repository derives its comparison from assumed MW inputs; it does not independently ingest facility emissions, operating hours and efficiencies to validate those MW.

1. **Illustrative operator-domain allocation:** The authored 9,640 MW additional-load scenario is split across TenneT, private GDS, mixed sites and regional networks. This classification does not establish committed projects or the connection point of each actual facility.
2. **Sensitivity to process emissions:** The model illustrates why combustion and process emissions differ. Its process fractions and fuel factors are assumptions; back-calculating from an already assumed MW input is not independent evidence of an avoided error. Plant-specific energy balances, operating hours and technology efficiencies would be needed.
3. **Corporate context:** Closures, ownership and project decisions require dated company or authority announcements. The source leads in the cluster dataset do not establish every listed transaction, and do not prove congestion caused a closure.

![Figure 13 — 20 Industrial Clusters: Operator Domain Split (+9,640 MW) & Authored Process-$\text{CO}_2$ Sensitivity](../../assets/figures/fig13_industrial_20clusters_domain_and_co2_bias.svg)

### Authored 20-Cluster Scenario Matrix — Source Derivations Unverified

| Cluster (`Province`) | Assumed Domain | Authored Existing Range | Authored Additional MW | Assumed Process Fraction | Candidate Technology |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Chemport Europe - Delfzijl (Oosterhorn)** (Groningen) | `Private_GDS_TenneT_Coupled` | `190-250 MW` | **`+850 MW`** | $0.22$ | MVR heat pumps, $\text{H}_2$ electrolyzers (DeltaNor/D |
| **Eemshaven & Oostpolder Hub** (Groningen) | `TenneT_EHV_HS_Direct` | `200-300 MW` | **`+3,500 MW`** | $0.02$ | GW-scale PEM/Alkaline Electrolyzers, hypersc |
| **Groningen West Agro-Industry** (Groningen) | `Mixed_TenneT_HS_and_Enexis_MS` | `35-55 MW` | **`+110 MW`** | $0.08$ | MVR evaporators, industrial heat pumps, biog |
| **East Groningen Paper/Board & Starch Cluster** (Groningen) | `Mixed_TenneT_HS_and_Enexis_MS` | `70-100 MW` | **`+190 MW`** | $0.05$ | E-boilers (15-50 MW), high-temp heat pumps,  |
| **EMMTEC Industry & Business Park (GETEC Park.Emmen)** (Drenthe) | `Private_GDS_TenneT_Coupled` | `55-75 MW` | **`+180 MW`** | $0.04$ | Transition from gas CHP to 110kV grid import |
| **Central Drenthe Dairy & Circular Hub** (Drenthe) | `Mixed_TenneT_HS_and_Enexis_MS` | `45-65 MW` | **`+130 MW`** | $0.35$ | Spray-drying e-boilers, MVR heat pumps, gree |
| **South-West Drenthe Industrial Estates** (Drenthe) | `Enexis_MS_Primary` | `30-50 MW` | **`+95 MW`** | $0.03$ | E-boilers, electric paint/curing ovens, heav |
| **Twente Salt, Defense & Circular Cluster** (Overijssel) | `Mixed_TenneT_HS_and_Enexis_MS` | `95-125 MW` | **`+160 MW`** | $0.28$ | Salt MVR electrification, membrane electroly |
| **Almelo Enrichment & XL Businesspark Hub** (Overijssel) | `Mixed_TenneT_HS_and_Enexis_MS` | `65-85 MW` | **`+115 MW`** | $0.02$ | Centrifuge cascades, GTO collective EMS + BE |
| **Enschede Brewing, High-Tech & Brownfield Cluster** (Overijssel) | `Enexis_MS_Primary` | `30-45 MW` | **`+75 MW`** | $0.04$ | Brewery e-boilers & MVR heat pumps, high-tec |
| **Regio Zwolle & Hessenpoort Smart Energy Hub** (Overijssel) | `Enexis_MS_Primary` | `75-105 MW` | **`+190 MW`** | $0.03$ | 20 MW BESS + $\text{H}_2$-GO electrolyzer + CEURZ EMS, |
| **Port of Moerdijk & Chemical Cluster** (Noord-Brabant) | `Mixed_TenneT_HS_and_Enexis_MS` | `180-240 MW` | **`+950 MW`** | $0.18$ | Electric steam cracker furnaces, motor-drive |
| **Brainport Eindhoven High-Tech & Automotive** (Noord-Brabant) | `Mixed_TenneT_HS_and_Enexis_MS` | `165-215 MW` | **`+650 MW`** | $0.02$ | EUV cleanroom fabs (+150 MW), e-truck assemb |
| **Kempen Industrial Hubs & Budel Zinc Cluster** (Noord-Brabant) | `Mixed_TenneT_HS_and_Enexis_MS` | `170-215 MW` | **`+180 MW`** | $0.12$ | Flexible zinc electrolysis (~160 MW dynamic  |
| **Noordoost-Brabant Agro-Food & Pharma Cluster** (Noord-Brabant) | `Enexis_MS_Primary` | `115-155 MW` | **`+280 MW`** | $0.04$ | E-boilers, high-temp heat pumps, multi-commo |
| **West- & Midden-Brabant Manufacturing & Logistics** (Noord-Brabant) | `Mixed_TenneT_HS_and_Enexis_MS` | `135-185 MW` | **`+390 MW`** | $0.14$ | Electric glass-wool melters, e-boilers, logi |
| **Chemelot Industrial Park** (Limburg) | `Private_GDS_TenneT_Coupled` | `150-190 MW` | **`+1,000 MW`** | $0.38$ | Electric naphtha crackers (Olefins 4), mecha |
| **Central Limburg Mineral Wool & Paper Cluster** (Limburg) | `Mixed_TenneT_HS_and_Enexis_MS` | `80-110 MW` | **`+210 MW`** | $0.26$ | Submerged-arc electric stone-wool melting fu |
| **Noord-Limburg Greenport & Logistics Hub** (Limburg) | `Enexis_MS_Primary` | `90-130 MW` | **`+240 MW`** | $0.03$ | All-electric greenhouse heat pumps & LED ass |
| **Zuid-Limburg Paper, Glass & Materials Cluster** (Limburg) | `Mixed_TenneT_HS_and_Enexis_MS` | `55-85 MW` | **`+145 MW`** | $0.16$ | 20+ MW e-boiler (Sappi), hybrid/electric gla |

---

## 3. Winter *Dunkelflaute* Transformer Physics (`IEC 60076-7` `72 h` $-10\,^\circ\text{C}$ ODE)

This **illustrative thermal scenario** uses a 72-hour, $-10\,^\circ\text{C}$ ambient profile, a 180-minute oil time constant, a 7-minute winding time constant and an assumed +12 K enclosure increment. These parameters are project assumptions, not measured Dutch transformer characteristics or KNMI observations. The simplified model illustrates sensitivity to loading; it cannot certify safe operation or predict a transformer failure.

$$
\tau_{\text{oil}} \frac{d\theta_{\text{oil}}}{dt} = \Delta\theta_{\text{oil,R}} \left(\frac{1 + R_{\text{loss}} K(t)^2}{1 + R_{\text{loss}}}\right)^{x} - \bigl(\theta_{\text{oil}}(t) - \theta_{\text{amb}}(t) - \Delta T_{\text{enc}}\bigr)
$$

- **Unmitigated model case:** Assumed loading of `1.18 p.u.` outside the evening peak and `1.72 p.u.` at the peak gives a modeled hot spot of **`163.15 °C`**, with **`9.75 hours` above the selected $140\,^\circ\text{C}$ screening reference**. The model's relative-aging integral is `344.1` equivalent reference days; this is not measured remaining life or evidence of inevitable flashover. Bubble formation also depends on insulation moisture, gas content and pressure.
- **Hybrid model case:** An assumed `0.78 p.u.` load cap gives **`53.97 °C`** and `0.01` equivalent reference days. The separate Dalen field trial reported a local 10–25% evening electricity-peak reduction at approximately 40% participation; it did not validate these transformer temperatures or a universal frost cutover threshold.

![Figure 14 — 72-Hour ($-10\,^\circ\text{C}$) Transformer Hot-Spot Ratcheting vs. Bivalent Hybrid Gas Peak-Shaving](../../assets/figures/fig14_iec60076_72h_dunkelflaute_thermal_curve.svg)

---

## 4. 1 Jan 2027 *Salderingsregeling* Repeal & Dynamic-Tariff `VPP` Battery Herding

Residential net-metering ends on 1 January 2027. Household battery adoption and operating responses remain uncertain. The following authored scenarios illustrate possible saturation and synchronization effects; they do not establish inevitable feeder failures.
1. **Battery saturation scenario:** A small battery may fill before the solar peak, reducing its ability to absorb later exports. Saturation time depends on capacity, state of charge, weather and control policy; the figure's `10:15` time is an authored example.
2. **Synchronized-control scenario:** Common price signals can align charging or discharging and worsen a local constraint. The figure's `272.8 V` and `248.8 V` values are illustrative feeder-model outputs, not measured HomeWizard/Zonnedimmer results or guaranteed voltage limits. Local inverter control can help, subject to network parameters, device capability and applicable settings.

![Figure 15 — Home-Battery Saturation Cliffs & Dynamic-Tariff VPP Herding vs. Autonomous $P(U)/Q(U)$ Droop](../../assets/figures/fig15_post2027_saldering_vpp_herding_vs_droop.svg)

---

## 5. Derived Equivalent-Hour Ratios and Energy Concentration

The ratio below is a screening statistic. Here, records require a first demand-deficit year of 2026 and positive 2026 demand-flex energy and MW. The two source tables use different investment assumptions, so the ratio cannot establish a chronological event length or a battery recharge window.

$$
H_{\text{eq},s} = \frac{E_{\text{flex},s}}{\Delta P_s} \quad \left[\frac{\text{MWh/yr}}{\text{MW}} = \text{h/yr}\right]
$$

- **Low equivalent-hours band** ($H_{\text{eq}} < 50\text{ h/yr}$): A screening ratio only; the timing and height of individual events are unknown.
- **Middle equivalent-hours band** ($50 \le H_{\text{eq}} \le 400\text{ h/yr}$): Does not establish a daily cycle or suitability for four-hour storage.
- **High equivalent-hours band** ($H_{\text{eq}} > 400\text{ h/yr}$): The selected 12 records hold approximately 78.8% of the dataset's 2026 demand-flex energy. This does **not** establish contiguous multi-day congestion or absence of overnight recharge. The numerator includes planned investments while the deficit series has different assumptions; use matched chronological profiles before sizing flexibility or reinforcement.

![Figure 16 — Derived Equivalent-Hour Bands and Planning-Data Concentration](../../assets/figures/fig16_heq_regimes_and_lorenz_gini_curves.svg)
