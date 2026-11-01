# The Dutch Energy Industry: Market Architecture, EDSN, Grid Operators, Suppliers, Producers & Market Shares

> **Companion Reference Monograph (`v2.2.0`)**  
> **Interactive Views:** [Standalone Market Guide (`pages/energy_market_nl.html`)](../pages/energy_market_nl.html) • [PowerUp Drenthe & RENDO/Enexis DON-Regio (`pages/powerup_drenthe.html`)](../pages/powerup_drenthe.html) • [Main 10-Tab Enexis Grid Congestion Atlas (`index.html`, Tab 09)](../index.html)  
> **Illustrated Print Edition & JSON:** [Vol 02 PDF (`02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf`)](./reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf) • [Machine-Readable Dataset (`data/nl_energy_market_and_edsn.json`)](../data/nl_energy_market_and_edsn.json)

---

## 1. Executive Summary & Statutory Architecture (*Wet VET* & 2026 *Energiewet*)

The Dutch electricity and gas sector is governed by strict statutory ownership unbundling (*Splitsingswet / Wet onafhankelijk netbeheer*, 2006) and, since **1 January 2026**, by the unified **Dutch Energy Act (*Energiewet*)**, which replaced the *Elektriciteitswet 1998* and *Gaswet 2000*.

To understand how electricity moves, is priced, and encounters physical grid congestion in the Netherlands, three parallel but decoupled layers must be distinguished:

1. **Physical Electron & Molecule Layer (100% Public Regulated Monopolies):**
   - **National Transmission System Operators (TSOs):** **TenneT Holding B.V.** (100% Dutch State) operates all high-voltage and extra-high-voltage electricity grids ($\ge 110\text{ kV}$ onshore plus the 2 GW HVDC offshore *Net op Zee* grid) and maintains 50.00 Hz system balance. **Gasunie Transport Services B.V. (GTS)** (100% Dutch State) operates the national high-pressure gas transmission backbone.
   - **Regional Distribution System Operators (*Regionale Netbeheerders*, DSOs):** Six geographically franchised public utilities owned 100% by Dutch provinces and municipalities (**Liander**, **Enexis Netbeheer**, **Stedin**, **Westland Infra**, **Coteq Netbeheer**, and **N.V. RENDO**) build and operate medium- and low-voltage grids ($0.4\text{ kV}$ to $50\text{ kV}$) across ~8.95 million electricity connections. Under Dutch law, grid operators may **never** generate, trade, or supply energy.
2. **Commercial Wholesale, Balancing & Retail Layer (Liberalized Private & Foreign-State Competition):**
   - **Electricity Producers (*Producenten*):** Merchant thermal operators (**RWE**, **Vattenfall**, **EP NL**, **Uniper**, **ENGIE**, **EPZ**), offshore wind consortia, industrial CHP (*WKK*), and >2.8 million solar PV prosumers generate power (**132.0 TWh** national record in 2025 per CBS).
   - **Wholesale Exchanges & BRPs (*Programmaverantwoordelijken*, PVs):** Power is traded long-term on **ICE Endex** / bilateral PPAs and cleared Day-Ahead and Intraday (15-min) on **EPEX SPOT**. Every connection must be covered by an accredited **BRP (*PV*)** that submits daily *E-programma's* to TenneT and pays imbalance prices (*onbalansverrekening*) for deviations.
   - **Retail Energy Suppliers (*Energieleveranciers*):** ~58 ACM-licensed retail suppliers (**Essent**, **Eneco**, **Vattenfall**, **Budget Energie**, **Greenchoice**, **ANWB Energie**, **Zonneplan**, **Tibber**, etc.) contract households and businesses.
3. **Central Digital & Settlement Spine (**EDSN** & **MFFBAS**):**
   - **EDSN (*Energie Data Services Nederland B.V.*)**, 100% jointly owned by TenneT, GTS, and the regional DSOs, operates the national B2B clearinghouse connecting all market roles across **>16.4 million EAN-18** electricity and gas points.

```mermaid
flowchart LR
    subgraph GEN["1. Producers (132.0 TWh)"]
        G1["Thermal CCGT / Nuclear (RWE, EP NL, Vattenfall, Uniper, EPZ)"]
        G2["Offshore & Onshore Wind (Vattenfall, Eneco, Orsted, Shell)"]
        G3["2.8M+ Rooftop PV & Glastuinbouw WKK"]
    end

    subgraph TSO["2. National TSO (100% State)"]
        T1["TenneT TSO (380/220/150/110 kV & Offshore HVDC)"]
    end

    subgraph DSO["3. Regional DSOs (100% Prov./Muni)"]
        D1["Liander (37.6%) • Enexis (33.6%) • Stedin (26.4%)"]
        D2["Westland • Coteq • RENDO (2.4%)"]
    end

    subgraph COM["Commercial & Data Spine"]
        E1["EPEX SPOT / ICE Endex & BRPs (PVs)"]
        E2["EDSN & MFFBAS (C-AR, Allocatie 2.0, P4/MV, GOPACS)"]
        E3["~58 ACM-Licensed Suppliers (Essent, Eneco, Vattenfall, Challengers)"]
    end

    subgraph END["4. End-Users (~8.95M E-EANs)"]
        U1["Kleinverbruik <= 3x80 A (~8.75M Homes/SMEs)"]
        U2["Grootverbruik > 3x80 A (~180k Commercial/Industrial)"]
    end

    GEN -->|"Physical 50 Hz"| TSO -->|"HS/MS Substations"| DSO -->|"MS/LS Cables"| END
    GEN -.->|"Wholesale / PPA"| E1 -.->|"Imbalance & Spot"| E3 -.->|"Leveranciersmodel Bill"| END
    TSO <-->|"Metering & Allocation"| E2
    DSO <-->|"EAN-18 & P4 Data"| E2
    E3 <-->|"Switches & cSMA"| E2
```

### *Kleinverbruik* ($\le 3\times 80\text{ A}$) vs. *Grootverbruik* ($>3\times 80\text{ A}$)

| Dimension | *Kleinverbruik* (KV, $\le 3\times 80\text{ A}$) | *Grootverbruik* (GV, $>3\times 80\text{ A}$) |
| :--- | :--- | :--- |
| **Population** | ~8.75 million households & small businesses | ~180,000 commercial, utility, PV/wind & industrial sites (~18,000 in Enexis MS/HS) |
| **Billing Model** | ***Leveranciersmodel***: single combined invoice from retail supplier (includes fixed capacitive DSO tariff) | **Split billing**: separate direct transport contract (*GTV* in kW/MW) with DSO/TSO + wholesale/B2B supply contract |
| **Metering** | DSO-owned smart meter read via EDSN **P4 port** (or local **P1 port** dongle) | Mandatory ACM-certified ***Meetverantwoordelijke* (MV)** (*Kenter, Fudura, TUMS*) |
| **Grid Congestion Regime** | Exempt from *Fase 2* connection queues; residential net-metering (*salderingsregeling*) ends **1 Jan 2027** | Subject to *Fase 2* transport queues, *Blokstroom* / *TDTR* (85% hours), *GTO* group contracts, and $>1\text{ MW}$ GOPACS duty |

---

## 2. Deep Dive: EDSN (*Energie Data Services Nederland*) & MFFBAS

Founded by the Dutch grid operators to eliminate bilateral IT fragmentation, **EDSN B.V.** (headquartered in Amersfoort) is the central digital nervous system of the Dutch energy market. Governance is anchored in **MFFBAS** (*Marktfaciliteringsforum & Beheerder Afsprakenstelsel*), the statutory forum under the 2026 *Energiewet* where grid operators, suppliers, BRPs (*PVs*), and metering companies (*MVs*) agree on binding B2B message standards and release calendars.

| Platform / Module | Scale / Milestone | Operational Role in the Dutch Energy Market |
| :--- | :--- | :--- |
| **`C-AR`** | 16.4M+ EAN-18 | **C-AR — Centraal Aansluitingen Register** — Authoritative national master register of all ~8.95M electricity and ~7.45M gas 18-digit EAN connection points, recording physical grid operator, contracted supplier, BRP (PV), metering company (MV), and allocation method. |
| **`Allocatie 2.0`** | 1 May 2026 Tranche 4 | **Allocatie 2.0 & cSMA (15-Min Smart-Meter Settlement)** — Multi-tranche market overhaul culminating in Tranche 4 (1 May 2026): migrates ~6.9M smart-metered Kleinverbruik connections from synthetic profile curves to actual 15-minute interval allocation, cutting financial reconciliation from 21 months to 4 months. Allocation supports settlement; access to household data or device control requires a separate lawful basis and authorisation. |
| **`MFFBAS`** | Energiewet Forum | **MFFBAS — Market Facilitation Forum & Code Governance** — Statutory governance body under the 2026 Energiewet uniting Netbeheerders, suppliers, BRPs, and metering firms to define B2B message standards and release calendars. Each use of personal data still needs an appropriate legal basis, purpose limitation and authorised access. |
| **`P4 / MV Spine`** | Authorised data access | **P4 Smart-Meter Gateway & Grootverbruik MV Clearing** — P4 supports authorised access to consumption readings; statutory DSO processing and consent-based third-party access have different legal bases. Technical voltage/asymmetry data for Slim Netbeheer require approved use cases, privacy assessment and controlled access. No public P4 voltage feed is established here; aggregation at k>=10 alone does not establish anonymity or permission. Commercial metering follows its own authorised data processes. |
| **`CER & Switching`** | 2.7M+ Switches / Yr | **CER (Contract Einde Register) & Automated Switching** — Executes >2.7M seamless supplier switches, move-ins, and move-outs per year under the 'leveranciersmodel' (single combined bill for retail energy + DSO transport tariffs), checking notice dates and early-termination fees via CER. |
| **`GOPACS & MLOEA`** | EAN Flexibility | **GOPACS EAN Routing, MLOEA & Cable-Pooling Administration** — Links physical EAN-18 substation topology to commercial flexibility: enables MLOEA (multiple suppliers/BRPs on one connection for EV/BESS/solar), Energiewet Art. 3.109 Cable Pooling, and GOPACS intraday congestion redispatch. |

```mermaid
sequenceDiagram
    participant SM as Smart Meter / MV (>3x80A)
    participant DSO as Regional DSO (Enexis / Liander / Stedin)
    participant EDSN as EDSN Clearinghouse (C-AR & cSMA)
    participant SUP as Supplier & BRP (PV)
    participant TSO as TenneT TSO & GOPACS

    SM->>DSO: 15-min interval kWh registers (P4 / MV telemetry)
    DSO->>EDSN: Validated EAN-18 interval data & grid topology
    EDSN->>EDSN: C-AR lookup + Allocatie 2.0 (cSMA 15-min aggregation)
    EDSN->>SUP: 15-min BRP allocation & customer billing volumes
    EDSN->>TSO: Aggregated BRP (PV) positions vs. E-programma
    SUP->>TSO: Intraday / GOPACS congestion spread (IDCONS) bids
```

### Why *Allocatie 2.0* (Tranche 4 — 1 May 2026) Transforms Congestion & Retail Competition

Historically, small-consumer (*Kleinverbruik*) electricity settlement relied on synthetic national standard load profiles (*profielallocatie*), meaning a supplier whose customers shifted EV charging or home-battery imports away from the 17:00–20:00 evening peak was still settled on the average national profile until reconciliation 21 months later. With **Allocatie 2.0 Tranche 4** going live on **1 May 2026**, EDSN's central smart-meter allocation engine (**cSMA**) settles ~6.9 million smart-metered small-consumer connections on **actual 15-minute readings** and compresses financial reconciliation from **21 months to 4 months** — unlocking direct wholesale value for dynamic tariffs, home batteries, and *Netbewust Laden*.

---

## 3. Market-Share Distributions Across the Dutch Energy Value Chain

### 3.1 Regulated Regional Electricity DSOs (~8.95 Million Electricity EANs)

| Regional DSO (*Netbeheerder*) | Electricity Connections | National Share | Primary Concession Territory |
| :--- | :---: | :---: | :--- |
| **Liander N.V. (Alliander)** | 3.36 M | **37.6%** | Noord-Holland, Gelderland, Flevoland, Friesland, parts of Zuid-Holland |
| **Enexis Netbeheer B.V.** | 2.99 M | **33.6%** | Groningen, Drenthe, Overijssel, Noord-Brabant, Limburg |
| **Stedin Netbeheer B.V.** | 2.36 M | **26.4%** | Zuid-Holland (Randstad), Utrecht, Zeeland, parts of Noord-Holland/Friesland |
| **Westland Infra, Coteq, N.V. RENDO & Private GDS** | 0.22 M | **2.4%** | Westland/Midden-Delfland (0.8%), Almelo/Oldenzaal (0.7%), S-Drenthe/N-Overijssel (0.5%), Industrial GDS (0.4%) |

> **National TSOs:** **TenneT** holds 100% of onshore $\ge 110\text{ kV}$ and offshore HVDC transmission; **Gasunie Transport Services (GTS)** holds 100% of national gas transmission. Together, the "Big Three" regional DSOs (**Liander**, **Enexis**, **Stedin**) serve **97.6%** of all Dutch regional electricity connections.

### 3.2 Retail Energy Suppliers (*Energieleveranciers* — Parent-Group Consolidation)

Across ~58 ACM-licensed retail suppliers, three multi-brand parent groups (***De Grote Drie***) serve approximately **72.0%** of Dutch retail electricity and gas connections, followed by independent challengers and fast-growing dynamic EPEX spot suppliers:

| Parent Supplier Group | Dutch Retail Brands | Est. NL Share | Customer Scale | Ultimate Shareholder(s) |
| :--- | :--- | :---: | :--- | :--- |
| **Essent Group (E.ON SE)** | Essent, Energiedirect, Vandebron, Powerhouse | **29.0%** | ~3.3M contracts (NL #1) | E.ON SE (Essen, DE) |
| **Eneco Group** | Eneco, Oxxio, AgroEnergy | **22.0%** | ~2.1M customers | Mitsubishi Corp. 80% & Chubu Electric 20% (JP) |
| **Vattenfall Nederland** | Vattenfall (ex-Nuon), DELTA Energie, Powerpeers | **21.0%** | ~2.0M customers | Kingdom of Sweden 100% (SE) |
| **Budget Energie (Nuts Groep)** | Budget Energie | **8.5%** | ~0.85M customers | Nuts Groep B.V. (Amsterdam, NL) |
| **Greenchoice** | Greenchoice, KiesZon | **7.5%** | ~0.70M customers | Energie Concurrent B.V. 70% / Eneco Consumenten B.V. 30% (Rotterdam, NL) |
| **ENGIE NL & UnitedConsumers** | ENGIE, UnitedConsumers | **4.0%** | ~0.40M customers | ENGIE S.A. (Paris, FR) / UC (NL) |
| **Dynamic EPEX & 45+ Challengers** | ANWB Energie, Zonneplan, Tibber, Frank Energie, NextEnergy, Coolblue, Pure Energie | **8.0%** | ~0.80M+ (fastest-growing hourly/15-min segment) | 55–60 ACM-licensed suppliers total |

#### Retail Contract Modality Split (ACM Retail Monitor Synthesis)

| Contract Type | Share of Small Consumers |
| :--- | :---: |
| **Fixed Contracts (1–3 Yr)** | **49.0%** |
| **Variable Tariffs (Model/Periodic)** | **39.0%** |
| **Dynamic Spot (EPEX Hourly/15-min)** | **12.0%** |

### 3.3 National Electricity Generation Mix — CBS 2025 Record (**132.0 TWh**, +10% YoY)

Per Statistics Netherlands (**CBS StatLine**, 2025 full-year balance published March 2026), Dutch net electricity production rose 10% in 2025 to an all-time record of **132.0 billion kWh (132.0 TWh)** (~49% renewable), driven by +17% solar PV growth, new offshore wind capacity, and strong flexible thermal export dispatch to Germany and Belgium:

| Generation Source | Share of 2025 Output | 2025 Volume (TWh) |
| :--- | :---: | :---: |
| **Natural Gas (CCGT & WKK CHP)** | **36.5%** | 48.2 TWh |
| **Wind Power (Offshore 4.7+ GW & Onshore)** | **26.5%** | 35.0 TWh |
| **Solar PV (2.8M+ Rooftops & Solar Parks)** | **18.5%** | 24.4 TWh |
| **Hard Coal Dispatch (Export & Wind-Dip Backup)** | **6.5%** | 8.6 TWh |
| **Biomass & Waste-to-Energy (AVI)** | **5.5%** | 7.3 TWh |
| **Nuclear Power (Borssele 485 MW)** | **3.4%** | 4.5 TWh |
| **Industrial Gas, Hydro & Other** | **3.1%** | 4.0 TWh |

### 3.4 Major Electricity Producers (*Producenten*) & Fleet Ownership Share

| Producer / Fleet Segment | Est. NL Fleet Share | Key Dutch Power Plants, Wind Farms & Decentralized Assets |
| :--- | :---: | :--- |
| **RWE Generation NL** | **18.0%** | Eemshaven (1.56 GW), Magnum CCGT (1.4 GW, ex-Vattenfall), Claus C Maasbracht (1.3 GW), Amer 9, Offshore/Onshore Wind |
| **Decentralized Prosumers, Glastuinbouw WKK & Co-ops** | **18.0%** | 2.8M+ residential/SME solar rooftops (>25 GWp PV) + ~3.5 GW horticultural CHP (WKK) & wind cooperatives |
| **Vattenfall Nederland** | **15.0%** | Hollandse Kust Zuid (1.5 GW offshore wind), Diemen, Velsen & IJmond CCGTs, Prinses Alexia & onshore wind |
| **Eneco (incl. CrossWind / Ecowende JVs)** | **12.0%** | Enecogen 50% (870 MW CCGT), Borssele III/IV, Hollandse Kust Noord (759 MW w/ Shell), Luchterduinen |
| **Offshore Wind Consortia (Ørsted, Shell, Northland)** | **10.0%** | Borssele I & II (752 MW Ørsted), Gemini (600 MW Northland), Blauwwind, Hollandse Kust West |
| **TTEP Netherlands (formerly EP NL; TotalEnergies / EPH)** | **9.0%** | Sloecentrale (870 MW), Rijnmond (800 MW), MaasStroom (426 MW), Enecogen 50% (~2.6 GW flexible gas fleet) |
| **Uniper Benelux** | **8.0%** | Maasvlakte MPP3 (1,070 MW coal/biomass), Leiden, Den Haag & Roosendaal CCGT/district-heat units |
| **ENGIE Energie Nederland** | **6.0%** | Maxima Centrale Lelystad (880 MW CCGT), Eemscentrale units, industrial CHP & solar parks |
| **N.V. EPZ (Kerncentrale Borssele)** | **4.0%** | Borssele PWR nuclear station (485 MW net; ZEH Energy B.V. 70% / Energy Resources Holding B.V. [RWE] 30%; proposed state acquisition of ZEH Energy still conditional at 30 Oct 2026) |

---

## 4. Complete Institutional & Corporate Directory (24 Verified Entities)

| ID | Organization | Market Layer | Shareholders / Ownership | NL Share / Scale | Congestion & Settlement Role | Primary Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MKT-01` | **TenneT Holding B.V. (TenneT TSO)** | TSO & DSO | 100% Dutch State (Ministry of Finance) | **100% National EHV/HV TSO (110–380 kV + Offshore)** | System balance (50 Hz) & upstream bottleneck on 115 of 119 Enexis HS/MS station records (Fase 2 met CM). | [Official Portal](https://capaciteitskaart.netbeheernederland.nl/) |
| `MKT-02` | **N.V. Nederlandse Gasunie / GTS** | TSO & DSO | 100% Dutch State (Ministry of Finance) | **100% National Gas TSO (>12,000 km) & $\text{H}_2$ Backbone** | Co-owner of EDSN; Hynetwork hydrogen conversion relieves GW-scale industrial electric-heating peaks in coastal & CES 3.0 clusters. | [Official Portal](https://www.gasunietransportservices.nl/) |
| `MKT-03` | **Liander N.V. (Alliander N.V.)** | TSO & DSO | 100% Public (75+ Provinces & Municipalities: Gelderland 44.7%, Friesland, Noord-Holland, Amsterdam) | **37.6% NL Electricity DSO (#1 — ~3.36M E-connections)** | Co-founder of GOPACS & EDSN; pioneered time-bound transport rights and smart-meter LV load monitoring across Amsterdam & Flevopolder. | [Official Portal](https://www.alliander.com/nl/) |
| `MKT-04` | **Enexis Netbeheer B.V. (Enexis Groep)** | TSO & DSO | 100% Public (Provinces of NB 30.8%, OV 19.7%, LB 16.1%, GR 6.6%, DR 2.4% + 85+ Municipalities) | **33.6% NL Electricity DSO (#2 — 2.99M E-connections)** | Subject of this Atlas: 1,252.6 MW '26 Afname deficit, 596.4 GWh flex need, €6.91B '26–'28 CAPEX, Blokstroom, FUN (542 MW) & Enexis first GTO. | [Official Portal](https://www.enexisgroep.nl/) |
| `MKT-05` | **Stedin Netbeheer B.V. (Stedin Groep)** | TSO & DSO | 100% Public (42 Municipalities incl. Rotterdam, Den Haag, Utrecht + Dutch State 11.9% stake) | **26.4% NL Electricity DSO (#3 — ~2.36M E-connections)** | Severe structural TenneT/Stedin scarcity in Utrecht and Zeeland; co-leads EV smart-charging ('Netbewust Laden') with Enexis & Liander. | [Official Portal](https://www.stedin.net/) |
| `MKT-06` | **Westland Infra Netbeheer B.V.** | TSO & DSO | 100% Public (Municipalities of Westland & Midden-Delfland via Juva) | **0.8% NL Connections (~68k E-EANs; High MW Density)** | Extreme bidirectional power density from horticultural CHP (WKK), LED assimilation lighting, e-boilers, and geothermal heat pumps. | [Official Portal](https://www.westlandinfra.nl/) |
| `MKT-07` | **Coteq Netbeheer B.V.** | TSO & DSO | 100% Public (Twente Municipalities via Cogas Holding) | **0.7% NL Electricity (~60k E-EANs + ~145k Gas)** | Directly interfaces with TenneT/Enexis Twente 110 kV pocket (Almelo Mosterdpot / Tusveld & Hengelo substations). | [Official Portal](https://www.coteqnetbeheer.nl/) |
| `MKT-08` | **N.V. RENDO** | TSO & DSO | 100% Public (9 Municipalities in South Drenthe & North Overijssel) | **0.5% NL Electricity (~36k E-EANs + ~105k Gas)** | Coupled upstream to TenneT 110 kV Regio Noord (Hoogeveen & Meppel corridors) alongside Enexis Drenthe/Overijssel. | [Official Portal](https://www.rendonetwerken.nl/) |
| `MKT-09` | **EDSN B.V. (Energie Data Services Nederland)** | Data & Market Hub | 100% Jointly Owned by TenneT, GTS & the Regional DSOs | **100% National Clearinghouse (16.4M+ EANs • 9.3B+ msgs/yr)** | Supports 15-min smart-meter allocation (Tranche 4 live 1 May 2026), MLOEA and EAN validation. Settlement data do not confer public access to household voltage telemetry or device control; each use requires appropriate authorisation and privacy assessment. | [Official Portal](https://www.edsn.nl/) |
| `MKT-10` | **MFFBAS & Netbeheer Nederland** | Data & Market Hub | Statutory Sector Governance (MFFBAS) & Association of All 8 Grid Operators (NBNL) | **Statutory Market Rulebook & Landelijke Capaciteitskaart** | Standardizes GTO contracts, TDTR/TBTR tariffs, Netbewust Laden, and uniform national scarcity phase definitions (Fase 0 / 1 / 2 / 3). | [Official Portal](https://www.mffbas.nl/) |
| `MKT-11` | **ACM (Autoriteit Consument & Markt)** | Data & Market Hub | Independent Crown Regulator (Ministry of Economic Affairs & Climate) | **National Energy Regulator (x-factor WACC, Netcode & ~58 Licenses)** | Enacted $> 1\text{ MW}$ CM participation duty (ACM/UIT/626951), Blokstroom/TDTR (619367), GTOs (636594), and societal prioritization (652233). | [Official Portal](https://www.acm.nl/nl/energie) |
| `MKT-12` | **EPEX SPOT, ICE Endex & GOPACS** | Data & Market Hub | EPEX SPOT: EEX Group 51% / HGRT (TSOs) 49%; ICE Endex: Intercontinental Exchange 100%; GOPACS: Dutch grid operators | **Day-Ahead / 15-min Intraday Spot, TTF/Power Futures & IDCONS** | EPEX hourly/15-min prices drive ~12% dynamic retail contracts; GOPACS settles locational Intraday Congestion Spreads (IDCONS) without national imbalance. | [Official Portal](https://www.gopacs.eu/) |
| `MKT-13` | **Essent N.V. (incl. Energiedirect, Vandebron & Powerhouse)** | Supplier | 100% E.ON SE (Essen, Germany; HQ 's-Hertogenbosch) | **~29.0% NL Retail Share (#1 — ~3.3M Customer Contracts)** | Major BRP (PV) & CSP; Vandebron and Powerhouse actively curtail wind/solar and steer EV/BESS fleets during negative EPEX & GOPACS congestion hours. | [Official Portal](https://www.essent.nl/) |
| `MKT-14` | **Eneco Groep (incl. Oxxio & AgroEnergy)** | Supplier | Mitsubishi Corporation (80%) & Chubu Electric Power (20%) (HQ Rotterdam) | **~22.0% NL Retail Share (#2) + ~12% NL Generation Fleet** | Operates giant virtual power plant (CrowdNett / e-boilers / industrial BESS / offshore wind curtailment) and accredits CSPs across Enexis & Stedin. | [Official Portal](https://www.eneco.nl/) |
| `MKT-15` | **Vattenfall N.V. (ex-Nuon; incl. DELTA Energie & Powerpeers)** | Supplier | 100% Kingdom of Sweden (HQ Amsterdam) | **~21.0% NL Retail Share (#3) + ~15% NL Generation Fleet** | Pioneered subsidy-free 1.5 GW Hollandse Kust Zuid offshore wind (coupled to industrial off-take) and smart public EV peak-shaving. | [Official Portal](https://www.vattenfall.nl/) |
| `MKT-16` | **Budget Energie (Nuts Groep B.V.)** | Supplier | Independent Dutch Private Group (Nuts Groep, Amsterdam) | **~8.5% NL Retail Share (#4 — Largest Non-Big-3 Challenger)** | Introduced off-peak/free-weekend solar hours encouraging residential load shifting into midday PV surplus windows. | [Official Portal](https://www.budgetthuis.nl/energie/) |
| `MKT-17` | **Greenchoice** | Supplier | Energie Concurrent B.V. 70% / Eneco Consumenten B.V. 30% (2025 annual accounts) | **~7.5% NL Retail Share (#5 — ~700k Green Customers)** | Active partner in Enexis residential flexibility & home-battery/inverter curtailment pilots to relieve 0.4 kV LS voltage rise. | [Official Portal](https://jaarverslag.greenchoice.nl/jaarverslag-2025/onze-jaarcijfers/toelichting-op-de-enkelvoudige-balans-per-31-december-2025/eigen-vermogen) |
| `MKT-18` | **Dynamic EPEX Suppliers (ANWB Energie, Zonneplan, Tibber, Frank, NextEnergy)** | Supplier | Dutch Mobility Association (ANWB), Solar/Tech Specialists & European Scale-ups | **~8.0% Combined Retail Share (~12% of KV on Dynamic Tariffs)** | Allocatie 2.0 (1 May 2026) supports settlement using measured electricity flows. Access to household readings and EV/battery control requires its own lawful basis and authorisation; settlement is not a public control feed. | [Official Portal](https://www.epexspot.com/en) |
| `MKT-19` | **RWE Generation NL B.V.** | Producer | 100% RWE AG (Essen, Germany; NL Hub Geertruidenberg) | **~18.0% NL Generation Share (#1 Dispatchable + Wind Fleet)** | Anchors 380 kV voltage/inertia at Enexis's core EHV nodes (Eemshaven, Maasbracht, Geertruidenberg, Moerdijk) and develops $\text{H}_2$ electrolyzers. | [Official Portal](https://www.rwe.com/en/) |
| `MKT-20` | **TTEP Netherlands B.V. (formerly EP NL)** | Producer | TTEP: TotalEnergies 50% / EPH 50%; transaction completed 29 April 2026 | **~9.0% NL Generation Share (~2.6 GW Flexible Gas CCGTs)** | Provides rapid ramp-up dispatch during Dunkelflaute wind dips and 2025 exports (30.355 TWh gross nationally; CBS preliminary), including Germany and Belgium. | [Official Portal](https://ttep.nl/ep-nl-wordt-ttep/) |
| `MKT-21` | **Uniper Benelux N.V.** | Producer | Federal Republic of Germany (~99% state-stabilized parent Uniper SE; HQ Rotterdam) | **~8.0% NL Generation Share (~1.6 GW Thermal & District CHP)** | Supplies Maasvlakte 380 kV backbone and local MS/HS industrial steam-electricity nodes (including Roosendaal in Noord-Brabant). | [Official Portal](https://www.emissieautoriteit.nl/) |
| `MKT-22` | **ENGIE Energie Nederland N.V.** | Producer | 100% ENGIE S.A. (Paris, France; NL Hub Zwolle / Rotterdam) | **~6.0% NL Generation Share + ~4% B2C/B2B Supply** | Major B2B congestion-service provider (CSP) and co-located battery developer at Eemshaven and Flevoland/Overijssel corridors. | [Official Portal](https://www.engie.nl/) |
| `MKT-23` | **N.V. EPZ (Kerncentrale Borssele)** | Producer | ZEH Energy B.V. 70% / Energy Resources Holding B.V. (RWE) 30%; proposed state acquisition of ZEH Energy remained conditional at 30 October 2026 | **~3.4%–4.0% NL Electricity (~4.0–4.5 TWh $\text{CO}_2$-Free Baseload)** | Shares the Borssele 380 kV TenneT hub with >1.5 GW offshore wind farms, requiring tight TenneT/Stedin Zeeland export corridor management. | [Official Portal](https://www.epz.nl/wie-wij-zijn/over-ons/bestuur/) |
| `MKT-24` | **Offshore Wind Consortia & 2.8M+ Decentralized Prosumers** | Producer | Ørsted, Shell, Northland Power, TotalEnergies + >2.8M Dutch Households, Farmers & Horticulturists | **~28.0% Combined Generation (~10% Offshore Consortia + ~18% Prosumers/WKK)** | Primary driver of reverse-power Opwek congestion (2,228.3 MW Enexis '35 Opwek deficit) and midday negative EPEX prices. | [Official Portal](https://www.cbs.nl/nl-nl) |
