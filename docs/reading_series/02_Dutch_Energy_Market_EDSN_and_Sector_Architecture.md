# Volume 02: The Dutch Energy Industry, Market Unbundling & EDSN Digital Spine

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 02 of 07)**  
> **Scope:** Statutory Unbundling (Wet VET & 2026 Energiewet), EDSN / MFFBAS Clearinghouse, Allocatie 2.0, Market Shares & 24-Entity Directory  
> **Matching Print Edition:** [`02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf`](./02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf) • **Interactive Companions:** [Standalone Market Guide (`pages/energy_market_nl.html`)](../../pages/energy_market_nl.html) • [PowerUp Drenthe (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Main Atlas Tab 09 (`index.html`)](../../index.html) • [JSON Dataset (`data/nl_energy_market_and_edsn.json`)](../../data/nl_energy_market_and_edsn.json)  
> **Series Navigation:** [← Vol 01](./01_Problem_Description_and_National_Grid_Scarcity.md) | [README Index](../../README.md) | [Vol 03 →](./03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.md)


---

## 1. Statutory Unbundling: *Splitsingswet* (2006) & The 1 January 2026 *Energiewet*

Effective congestion mitigation in the Netherlands is impossible without understanding the legal boundary between **regulated public grid infrastructure** and **competitive commercial energy markets**. Under the Dutch *Wet onafhankelijk netbeheer* (*Splitsingswet*, 2006) and the unified **Dutch Energy Act (*Energiewet*)**—which entered into force on **1 January 2026**, replacing both the *Elektriciteitswet 1998* and *Gaswet 2000*—no grid operator may generate, trade, or supply electricity or gas, nor belong to a commercial holding group that does.

The **1 January 2026 *Energiewet*** modernized four pillars directly relevant to grid congestion:
1. **Broadened Cable Pooling (*Energiedelen op één aansluiting*, `Art. 3.109`):** No longer restricted solely to wind + solar parks; industrial enterprises, solar parks, batteries, and commercial neighbours (`≥100 kVA`) can now legally share a single physical connection and `GTV` envelope.
2. **Codified Data & Digital Clearinghouse Governance (*Gegevensuitwisseling*):** Elevates data exchange, smart-meter privacy, automated `Contract Einde Register (CER)` switching, and decentralized asset registration to statutory duties executed via **EDSN** and **MFFBAS**.
3. **Active Customer, Aggregator (`CSP`) & Sub-Metering Rights (`MLOEA`):** Grants households and businesses an explicit legal right to contract an independent aggregator/flexibility provider alongside their primary retail supplier on a single physical connection.
4. **Flexible & Non-Firm Access Instruments:** Embeds time-bound (`TDTR`), group (`GTO`), and congestion-management obligations directly into primary legislation overseen by the **Authority for Consumers & Markets (`ACM`)**.

![Figure 05 — Geography of the Six Dutch Regional DSOs (RNBs), Net-op-Net Enclaves & Industrial GDS](../../assets/figures/fig05_nl_dso_concession_geography_map.svg)

---

## 2. Physical 50 Hz Infrastructure vs. Commercial Wholesale & Retail Value Chain

As depicted in Figure 06, every kilowatt-hour consumed in the Netherlands travels simultaneously along two decoupled pathways:

- **Pathway A — Regulated Physical Delivery (`50.00 Hz` Monopolies):**
  - **TenneT Holding B.V. (`100%` Ministry of Finance):** Operates onshore `110 / 150 / 220 / 380 kV` grids (`271` areas), cross-border interconnectors (`NorNed`, `COBRAcable`, `BritNed`, DE/BE ties), and the `2 GW` HVDC offshore *Net op Zee* grid, maintaining real-time `50.00 Hz` Area Control Error (`ACE`) via `FCR`, `aFRR`, and `mFRR` reserves.
  - **Six Regional DSOs (`100%` Provincial & Municipal Shareholders):** **Liander (`37.6%`)**, **Enexis Netbeheer (`33.6%`)**, **Stedin (`26.4%`)**, **Westland Infra (`0.8%`)**, **Coteq Netbeheer (`0.7%`)**, and **N.V. RENDO (`0.5%`, `~42,000` electricity connections across South Drenthe & North Overijssel)** operate `0.4–50 kV` networks. Crucially, `Coteq` (Almelo/Oldenzaal/Goor) and `RENDO` (Hoogeveen/Steenwijk) operate **embedded *net-op-net* enclaves** electrically fed through Enexis `HS/MS` switchyards—forming the institutional core of the *Drents Overijsselse Netversterking (`DON-regio`)* modeled in [`pages/powerup_drenthe.html`](../../pages/powerup_drenthe.html)!
- **Pathway B — Liberalized Commercial Trading, `BRP` Balancing & Retail Billing:**
  - **Wholesale Markets:** Multi-year forwards clear on **ICE Endex** (Amsterdam); Day-Ahead (`SDAC`) and continuous `15-minute` Intraday (`SIDC`) orderbooks clear on **EPEX SPOT** and **ETPA**.
  - **Balance Responsible Parties (*Programmaverantwoordelijken*, `BRP` / `PV`):** Every `EAN-18` connection is assigned to an accredited `BRP` that submits daily `15-minute` *E-programma's* (`PTU`s) to TenneT. Deviations settle at TenneT's single/dual imbalance price (*onbalansprijs*, which can swing from `-€500` to `>+€1,800/MWh`).
  - **Retail Suppliers (*Energieleveranciers*) & `CSP`s:** Roughly `58` ACM-licensed suppliers bill households and SMEs, while **Congestion Service Providers (`CSP`s)** bid flexible industrial/battery MW onto **GOPACS**.

![Figure 06 — Statutory Ownership Unbundling: Physical 50 Hz Grid vs. Commercial Wholesale & Retail](../../assets/figures/fig06_dutch_energy_value_chain_architecture.svg)

### Structural Split: *Kleinverbruik* (`≤ 3×80 A`) vs. *Grootverbruik* (`> 3×80 A`)

| Structural Dimension | *Kleinverbruik* (`KV`, `≤ 3×80 A` at `230/400 V`) | *Grootverbruik* (`GV`, `> 3×80 A` — `MS` & `HS`) |
| :--- | :--- | :--- |
| **Connection Count** | `~8.75 million` households, shops & small offices | `~180,000` utility, SME, industrial & PV/wind sites (`~18,000` in Enexis) |
| **Invoicing Model** | ***Leveranciersmodel***: 1 unified bill from retail supplier (passes through DSO fixed capacitive tariff) | **Split Billing**: direct `GTV` transport contract with Enexis/DSO + separate B2B supply/spot contract |
| **Tariff Basis (2026 → 2028/29)** | Flat annual connection/fuse tier (`3×25 A` vs `3×35 A`); ACM **ToU bands arrive 2028** | Contracted `kW_contracted` (`GTV`) + peak `kW_max/month`; ACM **amortization/ToU reform 2029** |
| **Metering Regime** | DSO smart meter read via EDSN **`P4`** (`D+1`) or local user **`P1`** port (`1 s` real-time) | Mandatory ACM-certified ***Meetverantwoordelijke* (`MV`)** (*Kenter*, *Fudura*, *TUMS*) |
| **Congestion Queue Exposure** | Exempt from individual `Fase 2` `GTV` queues; residential *saldering* ends **1 Jan 2027** | Subject to `Fase 2/3` transport queues, `TDTR`, `Blokstroom`, `GTO`, `GOTORK` & `≥1 MW` GOPACS duty |

---

## 3. Deep Dive: EDSN (*Energie Data Services Nederland*) & MFFBAS Spine

Operated jointly (`100%` owned) by TenneT, Gasunie Transport Services (`GTS`), and the six regional DSOs, **EDSN** and the **MFFBAS (*Marktfacilitair Forum / Basissysteem*)** governance body run the central digital nervous system of the Dutch energy transition across **`>16.4 million` active electricity and gas connections** (`18.3M` registered `EAN-18` master records).

![Figure 07 — EDSN & MFFBAS Clearinghouse Architecture: C-AR, Allocatie 2.0 (cSMA), MLOEA & GOPACS](../../assets/figures/fig07_edsn_mffbas_allocatie20_spine.svg)

### Six Core EDSN & MFFBAS Platforms Enabling Flexibility

| Platform Code | Official System Name | Operational Scale | Engineering & Market Role in Congestion Mitigation |
| :--- | :--- | :--- | :--- |
| **`C-AR`** | **C-AR — Centraal Aansluitingen Register** | `16.4M+ EAN-18` | Authoritative national master register of all ~8.95M electricity and ~7.45M gas 18-digit EAN connection points, recording physical grid operator, contracted supplier, BRP (PV), metering company (MV), and allocation method. |
| **`Allocatie 2.0`** | **Allocatie 2.0 & cSMA (15-Min Smart-Meter Settlement)** | `1 May 2026 Tranche 4` | Multi-tranche market overhaul culminating in Tranche 4 (1 May 2026): migrates ~6.9M smart-metered Kleinverbruik connections from synthetic profile curves to actual 15-minute interval allocation, cutting financial reconciliation from 21 months to 4 months. |
| **`MFFBAS`** | **MFFBAS — Market Facilitation Forum & Code Governance** | `Energiewet Forum` | Statutory governance body under the 2026 Energiewet uniting Netbeheerders, suppliers, BRPs, and metering firms to define binding B2B message standards (SOAP/REST/XML), release calendars, and privacy-compliant data exchange. |
| **`P4 / MV Spine`** | **P4 Smart-Meter Gateway & Grootverbruik MV Clearing** | `9.3B+ Msgs / Yr` | Routes >9.3 billion encrypted market messages annually: DSOs collect Kleinverbruik smart-meter intervals via the P4 port (with explicit customer consent) while ACM-certified Meetverantwoordelijken (MVs) submit telemetry for >3x80 A Grootverbruikers. |
| **`CER & Switching`** | **CER (Contract Einde Register) & Automated Switching** | `2.7M+ Switches / Yr` | Executes >2.7M seamless supplier switches, move-ins, and move-outs per year under the 'leveranciersmodel' (single combined bill for retail energy + DSO transport tariffs), checking notice dates and early-termination fees via CER. |
| **`GOPACS & MLOEA`** | **GOPACS EAN Routing, MLOEA & Cable-Pooling Administration** | `EAN Flexibility` | Links physical EAN-18 substation topology to commercial flexibility: enables MLOEA (multiple suppliers/BRPs on one connection for EV/BESS/solar), Energiewet Art. 3.109 Cable Pooling, and GOPACS intraday congestion redispatch. |

> [!NOTE]
> **Why 1 May 2026 (`Allocatie 2.0` / `cSMA`) Is a Watershed Moment:** Prior to `Allocatie 2.0`, residential smart-meter flexibility could not be rewarded accurately by wholesale `BRP`s unless the household switched to a dynamic hourly supplier, because legacy settlement smeared *kleinverbruik* volumes across synthetic national standard profiles (*profielafnemers*). Under `cSMA`, EDSN aggregates actual `15-minute` smart-meter intervals per `BRP` and supplier across every grid area—unlocking mass-market heat-pump, EV, and home-battery demand response.

---

## 4. Audited Market Shares, `132.0 TWh` Generation Balance & 24-Entity Directory

Consolidating CBS *StatLine* final 2025 electricity balances, ACM *Energiemonitor* retail concentration disclosures, and corporate annual reports reveals a market characterized by **three foreign-owned/state-backed retail parent groups (`72%` combined share)** alongside a rapidly growing cohort of **dynamic spot-tariff challengers (`12.0%` of contracts)** and a **record `45.0%` wind-and-solar generation share (`59.4 TWh`; `>50%` total renewables)**.

![Figure 08 — Dutch Retail Supplier Groups, CBS 2025 132.0 TWh Generation Mix & Contract Modalities](../../assets/figures/fig08_nl_market_shares_and_132twh_mix.svg)

### Retail Electricity Supplier Parent Groups (2025/2026 Synthesis)

| Parent Group | Active Dutch Retail Brands | Market Share | Customer Base | Ultimate Ownership |
| :--- | :--- | :---: | :--- | :--- |
| **Essent Group (E.ON SE)** | Essent, Energiedirect, Vandebron, Powerhouse | `29.0%` | ~3.3M contracts (NL #1) | E.ON SE (Essen, DE) |
| **Eneco Group** | Eneco, Oxxio, AgroEnergy | `22.0%` | ~2.1M customers | Mitsubishi Corp. 80% & Chubu Electric 20% (JP) |
| **Vattenfall Nederland** | Vattenfall (ex-Nuon), DELTA Energie, Powerpeers | `21.0%` | ~2.0M customers | Kingdom of Sweden 100% (SE) |
| **Budget Energie (Nuts Groep)** | Budget Energie | `8.5%` | ~0.85M customers | Nuts Groep B.V. (Amsterdam, NL) |
| **Greenchoice** | Greenchoice, KiesZon | `7.5%` | ~0.70M customers | Coöperatie / Eneco 30% minority (Rotterdam, NL) |
| **ENGIE NL & UnitedConsumers** | ENGIE, UnitedConsumers | `4.0%` | ~0.40M customers | ENGIE S.A. (Paris, FR) / UC (NL) |
| **Dynamic EPEX & 45+ Challengers** | ANWB Energie, Zonneplan, Tibber, Frank Energie, NextEnergy, Coolblue, Pure Energie | `8.0%` | ~0.80M+ (fastest-growing hourly/15-min segment) | 55–60 ACM-licensed suppliers total |

### CBS 2025 National Electricity Generation Mix (`132.0 TWh` Record)

| Generation Source | 2025 Output | Share (`%`) | Structural & Grid Congestion Role |
| :--- | :---: | :---: | :--- |
| **Natural Gas (CCGT & WKK CHP)** | `48.2 TWh` | `36.5%` | *Aardgas (STEG-centrales & WKK)* |
| **Wind Power (Offshore 4.7+ GW & Onshore)** | `35.0 TWh` | `26.5%` | *Windenergie (Wind op zee & op land)* |
| **Solar PV (2.8M+ Rooftops & Solar Parks)** | `24.4 TWh` | `18.5%` | *Zonnestroom (2,8 mln+ daken & zonneparken)* |
| **Hard Coal Dispatch (Export & Wind-Dip Backup)** | `8.6 TWh` | `6.5%` | *Steenkool (Eemshaven, MPP3, Amer)* |
| **Biomass & Waste-to-Energy (AVI)** | `7.3 TWh` | `5.5%` | *Biomassa & Afvalverbranding (AVI)* |
| **Nuclear Power (Borssele 485 MW)** | `4.5 TWh` | `3.4%` | *Kernenergie (Borssele 485 MW)* |
| **Industrial Gas, Hydro & Other** | `4.0 TWh` | `3.1%` | *Restgassen, waterkracht & overig* |

### Complete 24-Entity Dutch Energy Ecosystem Directory

| Institution / Company | Market Role | Ownership | Operational Scale | Verified Scope & Portal |
| :--- | :--- | :--- | :--- | :--- |
| **TenneT Holding B.V. (TenneT TSO)** | `TSO & DSO` | 100% Dutch State (Ministry of Finance) | `100% National EHV/HV TSO (110–380 kV + Offshore)` | System balance (50 Hz) & upstream bottleneck on 115 of 119 Enexis HS/MS station records (Fase 2 met CM). ([Portal](https://capaciteitskaart.netbeheernederland.nl/)) |
| **N.V. Nederlandse Gasunie / GTS** | `TSO & DSO` | 100% Dutch State (Ministry of Finance) | `100% National Gas TSO (>12,000 km) & H2 Backbone` | Co-owner of EDSN; Hynetwork hydrogen conversion relieves GW-scale industrial electric-heating peaks in coastal & CES 3.0 clusters. ([Portal](https://www.gasunietransportservices.nl/)) |
| **Liander N.V. (Alliander N.V.)** | `TSO & DSO` | 100% Public (75+ Provinces & Municipalities: Gelderland 44.7%, Friesland, Noord-Holland, Amsterdam) | `37.6% NL Electricity DSO (#1 — ~3.36M E-connections)` | Co-founder of GOPACS & EDSN; pioneered time-bound transport rights and smart-meter LV load monitoring across Amsterdam & Flevopolder. ([Portal](https://www.alliander.com/nl/)) |
| **Enexis Netbeheer B.V. (Enexis Groep)** | `TSO & DSO` | 100% Public (Provinces of NB 30.8%, OV 19.7%, LB 16.1%, GR 6.6%, DR 2.4% + 85+ Municipalities) | `33.6% NL Electricity DSO (#2 — 2.99M E-connections)` | Subject of this Atlas: 1,252.6 MW '26 Afname deficit, 596.4 GWh flex need, €6.91B '26–'28 CAPEX, Blokstroom, FUN (542 MW) & 1st NL regular GTO. ([Portal](https://www.enexisgroep.nl/)) |
| **Stedin Netbeheer B.V. (Stedin Groep)** | `TSO & DSO` | 100% Public (42 Municipalities incl. Rotterdam, Den Haag, Utrecht + Dutch State 11.9% stake) | `26.4% NL Electricity DSO (#3 — ~2.36M E-connections)` | Severe structural TenneT/Stedin scarcity in Utrecht and Zeeland; co-leads EV smart-charging ('Netbewust Laden') with Enexis & Liander. ([Portal](https://www.stedin.net/)) |
| **Westland Infra Netbeheer B.V.** | `TSO & DSO` | 100% Public (Municipalities of Westland & Midden-Delfland via Juva) | `0.8% NL Connections (~68k E-EANs; High MW Density)` | Extreme bidirectional power density from horticultural CHP (WKK), LED assimilation lighting, e-boilers, and geothermal heat pumps. ([Portal](https://www.westlandinfra.nl/)) |
| **Coteq Netbeheer B.V.** | `TSO & DSO` | 100% Public (Twente Municipalities via Cogas Holding) | `0.7% NL Electricity (~60k E-EANs + ~145k Gas)` | Directly interfaces with TenneT/Enexis Twente 110 kV pocket (Almelo Mosterdpot / Tusveld & Hengelo substations). ([Portal](https://www.coteqnetbeheer.nl/)) |
| **N.V. RENDO** | `TSO & DSO` | 100% Public (9 Municipalities in South Drenthe & North Overijssel) | `0.5% NL Electricity (~36k E-EANs + ~105k Gas)` | Coupled upstream to TenneT 110 kV Regio Noord (Hoogeveen & Meppel corridors) alongside Enexis Drenthe/Overijssel. ([Portal](https://www.rendonetwerken.nl/)) |
| **EDSN B.V. (Energie Data Services Nederland)** | `Data & Market Hub` | 100% Jointly Owned by TenneT, GTS & the Regional DSOs | `100% National Clearinghouse (16.4M+ EANs • 9.3B+ msgs/yr)` | Delivers 15-min smart-meter allocation (Tranche 4 live 1 May 2026), MLOEA multi-supplier routing, and GOPACS EAN validation. ([Portal](https://www.edsn.nl/)) |
| **MFFBAS & Netbeheer Nederland** | `Data & Market Hub` | Statutory Sector Governance (MFFBAS) & Association of All 8 Grid Operators (NBNL) | `Statutory Market Rulebook & Landelijke Capaciteitskaart` | Standardizes GTO contracts, TDTR/TBTR tariffs, Netbewust Laden, and uniform national scarcity phase definitions (Fase 0 / 1 / 2 / 3). ([Portal](https://www.mffbas.nl/)) |
| **ACM (Autoriteit Consument & Markt)** | `Data & Market Hub` | Independent Crown Regulator (Ministry of Economic Affairs & Climate) | `National Energy Regulator (x-factor WACC, Netcode & ~58 Licenses)` | Enacted >1 MW CM participation duty (ACM/UIT/626951), Blokstroom/TDTR (619367), GTOs (636594), and societal prioritization (652233). ([Portal](https://www.acm.nl/nl/energie)) |
| **EPEX SPOT, ICE Endex & GOPACS** | `Data & Market Hub` | Euronext / EEX Group (PEX) & Joint NL Grid Operators (GOPACS) | `Day-Ahead / 15-min Intraday Spot, TTF/Power Futures & IDCONS` | EPEX hourly/15-min prices drive ~12% dynamic retail contracts; GOPACS settles locational Intraday Congestion Spreads (IDCONS) without national imbalance. ([Portal](https://www.gopacs.eu/)) |
| **Essent N.V. (incl. Energiedirect, Vandebron & Powerhouse)** | `Supplier` | 100% E.ON SE (Essen, Germany; HQ 's-Hertogenbosch) | `~29.0% NL Retail Share (#1 — ~3.3M Customer Contracts)` | Major BRP (PV) & CSP; Vandebron and Powerhouse actively curtail wind/solar and steer EV/BESS fleets during negative EPEX & GOPACS congestion hours. ([Portal](https://www.essent.nl/)) |
| **Eneco Groep (incl. Oxxio & AgroEnergy)** | `Supplier` | Mitsubishi Corporation (80%) & Chubu Electric Power (20%) (HQ Rotterdam) | `~22.0% NL Retail Share (#2) + ~12% NL Generation Fleet` | Operates giant virtual power plant (CrowdNett / e-boilers / industrial BESS / offshore wind curtailment) and accredits CSPs across Enexis & Stedin. ([Portal](https://www.eneco.nl/)) |
| **Vattenfall N.V. (ex-Nuon; incl. DELTA Energie & Powerpeers)** | `Supplier` | 100% Kingdom of Sweden (HQ Amsterdam) | `~21.0% NL Retail Share (#3) + ~15% NL Generation Fleet` | Pioneered subsidy-free 1.5 GW Hollandse Kust Zuid offshore wind (coupled to industrial off-take) and smart public EV peak-shaving. ([Portal](https://www.vattenfall.nl/)) |
| **Budget Energie (Nuts Groep B.V.)** | `Supplier` | Independent Dutch Private Group (Nuts Groep, Amsterdam) | `~8.5% NL Retail Share (#4 — Largest Non-Big-3 Challenger)` | Introduced off-peak/free-weekend solar hours encouraging residential load shifting into midday PV surplus windows. ([Portal](https://www.budgetthuis.nl/energie/)) |
| **Greenchoice** | `Supplier` | 70% Energie Beheer Nederland Cooperatives / Founders & 30% Eneco (Rotterdam) | `~7.5% NL Retail Share (#5 — ~700k Green Customers)` | Active partner in Enexis residential flexibility & home-battery/inverter curtailment pilots to relieve 0.4 kV LS voltage rise. ([Portal](https://www.greenchoice.nl/)) |
| **Dynamic EPEX Suppliers (ANWB Energie, Zonneplan, Tibber, Frank, NextEnergy)** | `Supplier` | Dutch Mobility Association (ANWB), Solar/Tech Specialists & European Scale-ups | `~8.0% Combined Retail Share (~12% of KV on Dynamic Tariffs)` | Fastest-growing ACM segment; Allocatie 2.0 (1 May 2026) allows dynamic BRPs to settle actual 15-min household EV & battery steering directly. ([Portal](https://www.epexspot.com/en)) |
| **RWE Generation NL B.V.** | `Producer` | 100% RWE AG (Essen, Germany; NL Hub Geertruidenberg) | `~18.0% NL Generation Share (#1 Dispatchable + Wind Fleet)` | Anchors 380 kV voltage/inertia at Enexis's core EHV nodes (Eemshaven, Maasbracht, Geertruidenberg, Moerdijk) and develops H2 electrolyzers. ([Portal](https://www.rwe.com/en/)) |
| **EP Netherlands B.V. (EP NL / EPH Group)** | `Producer` | Energetický a průmyslový holding (EPH, Czechia) | `~9.0% NL Generation Share (~2.6 GW Flexible Gas CCGTs)` | Provides rapid ramp-up dispatch during Dunkelflaute wind dips and 2025's record 132 TWh export surges to Germany & Belgium. ([Portal](https://epnl.nl/)) |
| **Uniper Benelux N.V.** | `Producer` | Federal Republic of Germany (~99% state-stabilized parent Uniper SE; HQ Rotterdam) | `~8.0% NL Generation Share (~1.6 GW Thermal & District CHP)` | Supplies Maasvlakte 380 kV backbone and local MS/HS industrial steam-electricity nodes (including Roosendaal in Noord-Brabant). ([Portal](https://www.emissieautoriteit.nl/)) |
| **ENGIE Energie Nederland N.V.** | `Producer` | 100% ENGIE S.A. (Paris, France; NL Hub Zwolle / Rotterdam) | `~6.0% NL Generation Share + ~4% B2C/B2B Supply` | Major B2B congestion-service provider (CSP) and co-located battery developer at Eemshaven and Flevoland/Overijssel corridors. ([Portal](https://www.engie.nl/)) |
| **EPZ N.V. / PZEM (Kerncentrale Borssele)** | `Producer` | 70% PZEM Energy Company B.V. & 30% Essent / E.ON (Zeeland) | `~3.4%–4.0% NL Electricity (~4.0–4.5 TWh CO2-Free Baseload)` | Shares the Borssele 380 kV TenneT hub with >1.5 GW offshore wind farms, requiring tight TenneT/Stedin Zeeland export corridor management. ([Portal](https://epz.nl/)) |
| **Offshore Wind Consortia & 2.8M+ Decentralized Prosumers** | `Producer` | Ørsted, Shell, Northland Power, TotalEnergies + >2.8M Dutch Households, Farmers & Horticulturists | `~28.0% Combined Generation (~10% Offshore Consortia + ~18% Prosumers/WKK)` | Primary driver of reverse-power Opwek congestion (2,228.3 MW Enexis '35 Opwek deficit) and midday negative EPEX prices. ([Portal](https://www.cbs.nl/nl-nl)) |
