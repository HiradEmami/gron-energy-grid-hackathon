"""
Audited National & Regional Network Congestion Economics, Affected Sectors,
and Institutional Actor Levers for the Kingdom of the Netherlands (`v2.2.0`).

Conforms strictly to `schemas/congestion-economics.schema.json` (Draft 2020-12).
"""

from __future__ import annotations

from typing import Any, Dict, List

CONGESTION_DATASET_META: Dict[str, str] = {
    "dataset_id": "nl_grid_congestion_economics_and_solutions",
    "version": "2.2.0",
    "reference_date": "2026-10-25",
}

NATIONAL_KPIS: Dict[str, Any] = {
    "annual_macro_damage_eur_bn_min": 10.0,
    "annual_macro_damage_eur_bn_max": 40.0,
    "gross_unserved_cost_eur_per_mwh": 3500.0,
    "net_mitigated_cost_eur_per_mwh": 2500.0,
    "accelerated_build_benefit_eur_bn_min": 8.0,
    "accelerated_build_benefit_eur_bn_max": 30.0,
    "ibo_2040_cumulative_grid_cost_eur_bn": 195.0,
    "pc6_afname_locked_pct": 93.96,
    "pc6_opwek_locked_pct": 72.14,
    "dso_afname_queue_requests_h1_2026": 15106,
    "dso_afname_queue_gw_h1_2026": 9.99,
    "tennet_hv_afname_queue_gw_h1_2026": 34.2,
    "tennet_hv_opwek_queue_gw_h1_2026": 26.1,
    "enexis_2026_afname_deficit_mw": 1252.6,
    "enexis_2026_flex_need_mwh": 596385,
}

ECONOMIC_DAMAGE_CHANNELS: List[Dict[str, Any]] = [
    {
        "id": "CHN-01",
        "share_pct": 44.0,
        "eur_bn_range": "€4.4B – €17.6B / yr",
        "label_ennl": "Deferred Industrial & Commercial Expansion (GVA Foregone)",
        "label_nl": "Uitgestelde Industriële & Zakelijke Uitbreiding (Misgelopen Btw/Bbp)",
        "label_en": "Deferred Industrial & Commercial Expansion (Foregone Value Added)",
        "detail_ennl": (
            "15,106 RNB grootverbruik requests (9.99 GW) plus 34.2 GW TenneT HV demand sit in queues; "
            "even after CPB/IBO full-employment labor reallocation adjustments, high-productivity clusters "
            "(Brainport, Chemelot, ports) suffer severe deferred Gross Value Added."
        ),
        "detail_nl": (
            "15.106 RNB-grootverbruikaanvragen (9,99 GW) plus 34,2 GW bij TenneT staan in de wachtrij; "
            "zelfs na CPB/IBO-arbeidsmarktcorrectie lijden hoogproductieve clusters (Brainport, Chemelot, havens) "
            "aanzienlijk verlies aan toegevoegde waarde."
        ),
        "detail_en": (
            "15,106 regional DSO large-user requests (9.99 GW) plus 34.2 GW on TenneT HV sit in queues; "
            "even after full-employment labor reallocation adjustments, high-productivity clusters suffer "
            "substantial foregone Gross Value Added."
        ),
        "color": "#dc2626",
    },
    {
        "id": "CHN-02",
        "share_pct": 24.0,
        "eur_bn_range": "€2.4B – €9.6B / yr",
        "label_ennl": "Stalled Housing Construction & LV Buurtaanpak Delays",
        "label_nl": "Vertraagde Woningbouw & Laagspannings-Buurtaanpak",
        "label_en": "Stalled Residential Housing & Neighborhood Grid Delays",
        "detail_ennl": (
            "Over 85,000 new-build homes in Enexis (>180,000 nationally) face connection delays, compounded by "
            "the 1 July 2026 Greater Utrecht kleinverbruik freeze and 48.4% technician deferral across LV upgrades."
        ),
        "detail_nl": (
            "Ruim 85.000 nieuwbouwwoningen bij Enexis (>180.000 landelijk) lopen vertraging op, versterkt door "
            "de kleinverbruik-aansluitstop in regio Utrecht per 1 juli 2026 en 48,4% uitstel in de LV-Buurtaanpak."
        ),
        "detail_en": (
            "Over 85,000 new-build homes in Enexis (>180,000 nationally) face grid connection delays, compounded by "
            "the July 2026 Greater Utrecht small-connection pause and 48.4% technician deferral across LV upgrades."
        ),
        "color": "#d97706",
    },
    {
        "id": "CHN-03",
        "share_pct": 19.0,
        "eur_bn_range": "€1.9B – €7.6B / yr",
        "label_ennl": "Renewable Curtailment, Redispatch & Negative-EPEX Erosion",
        "label_nl": "Afregeling Duurzame Opwek, Redispatch & Negatieve EPEX-Uren",
        "label_en": "Renewable Curtailment, Redispatch & Negative Wholesale Hours",
        "detail_ennl": (
            "72.14% PC6 Opwek lock (333,960 postcodes), 31.79 GW gross feed-in queues, 584 negative-EPEX hours, "
            "rural >253 V inverter cutouts, and slipped offshore wind-to-industry synchronization."
        ),
        "detail_nl": (
            "72,14% PC6-invoedingsslot (333.960 postcodes), 31,79 GW bruto opwekwachtrij, 584 negatieve EPEX-uren, "
            "landelijke >253 V omvormeruitval en vertraagde koppeling tussen wind op zee en industrie."
        ),
        "detail_en": (
            "72.14% postcode feed-in lock (333,960 postcodes), 31.79 GW gross generation queues, 584 negative spot hours, "
            "rural >253 V inverter trips, and delayed offshore-wind-to-industry coupling."
        ),
        "color": "#2563eb",
    },
    {
        "id": "CHN-04",
        "share_pct": 13.0,
        "eur_bn_range": "€1.3B – €5.2B / yr",
        "label_ennl": "Diesel Genset Workarounds, Fossil Lock-In & CO2/NOx Costs",
        "label_nl": "Dieselaggregaten, Fossiele Insluiting & CO2/Stikstofschade",
        "label_en": "Diesel Workarounds, Fossil Lock-In & Emission Penalties",
        "detail_ennl": (
            "Blocked factories, logistics depots, and construction sites burn diesel gensets or retain natural gas "
            "boilers, incurring €2,500–€3,500/MWh welfare loss (Ecorys), EU-ETS/CO2-heffing costs, and Nitrogen limits."
        ),
        "detail_nl": (
            "Geblokkeerde bedrijven, laaddepots en bouwplaatsen draaien op dieselaggregaten of aardgasketels tegen "
            "€2.500–€3.500/MWh welvaartsverlies (Ecorys), extra CO2-heffing en stikstofbelemmeringen."
        ),
        "detail_en": (
            "Blocked factories, depots, and construction sites rely on diesel generators or gas boilers, incurring "
            "€2,500–€3,500/MWh mitigated welfare loss (Ecorys), carbon costs, and nitrogen permitting friction."
        ),
        "color": "#7c3aed",
    },
]

AFFECTED_SECTORS: List[Dict[str, str]] = [
    {
        "id": "SEC-01",
        "severity": "CRITICAL",
        "kpi": ">180k NL / >85k Enexis homes",
        "title_ennl": "Households, Social Housing & Prosumers (Kleinverbruik <=3x80 A)",
        "title_nl": "Huishoudens, Woningcorporaties & Prosumenten (<=3x80 A)",
        "title_en": "Households, Social Housing & Prosumers (<=3x80 A)",
        "body_ennl": (
            "New housing developments stall behind unified LV/MV queues (incl. FGU Utrecht 1 Jul 2026 pause), "
            "while 2.9M solar households face >253 V noon inverter trips and the 1 Jan 2027 saldering-repeal cliff."
        ),
        "body_nl": (
            "Nieuwbouwwijken lopen vast in wachtrijen (waaronder de Utrechtse aansluitpauze per 1 juli 2026), "
            "terwijl 2,9 mln zonnepaneelhuishoudens kampen met >253 V uitval en het einde van salderen in 2027."
        ),
        "body_en": (
            "New residential projects stall behind distribution queues (including the July 2026 Utrecht connection pause), "
            "while 2.9M rooftop-PV homes face >253 V noon inverter trips and the 2027 net-metering repeal cliff."
        ),
    },
    {
        "id": "SEC-02",
        "severity": "CRITICAL",
        "kpi": "15,106 DSO requests (9.99 GW)",
        "title_ennl": "SMEs, Business Parks & Supermarkets (Grootverbruik >3x80 A)",
        "title_nl": "MKB, Bedrijventerreinen & Retail (Grootverbruik >3x80 A)",
        "title_en": "SMEs, Commercial Estates & Retail (>3x80 A)",
        "body_ennl": (
            "Bakeries, cold-storage hubs, supermarkets, and machining SMEs cannot expand GTV above 3x80 A until "
            "2030–2035 (84% of Enexis stations commission >=2030), forcing off-grid BESS+diesel microgrids."
        ),
        "body_nl": (
            "Bakkerijen, koelhuizen, supermarkten en maakbedrijven krijgen geen extra GTV boven 3x80 A vóór "
            "2030–2035 (84% van de Enexis-stations is pas >=2030 gereed), met dure diesel/batterij-noodoplossingen."
        ),
        "body_en": (
            "Bakeries, cold storage, supermarkets, and manufacturing SMEs cannot expand grid capacity above 3x80 A "
            "until 2030–2035 (84% of Enexis stations commission >=2030), forcing costly BESS+diesel workarounds."
        ),
    },
    {
        "id": "SEC-03",
        "severity": "HIGH",
        "kpi": "34.2 GW HV + 4.78 GW MC peak",
        "title_ennl": "Heavy Industry, Chemicals & Agro-Food Clusters (6 CES + Cluster 6)",
        "title_nl": "Zware Industrie, Chemie & Agrofood (6 CES-Clusters + Cluster 6)",
        "title_en": "Heavy Industry, Chemicals & Agro-Food Clusters",
        "body_ennl": (
            "E-boilers, industrial heat pumps, and electrolyzers across Moerdijk, Chemelot, Zeeuws-Vlaanderen, "
            "Rotterdam, and Delfzijl face 12 chronic (>400 h) substation bottlenecks and negative-EPEX herding."
        ),
        "body_nl": (
            "E-boilers, industriële warmtepompen en elektrolysers in Moerdijk, Chemelot, Zeeuws-Vlaanderen, "
            "Rotterdam en Delfzijl stuiten op 12 chronische (>400 u) knelpuntstations en EPEX-piekgedrag."
        ),
        "body_en": (
            "Electric boilers, heat pumps, and electrolyzers across Moerdijk, Chemelot, Zeeland, Rotterdam, and "
            "Delfzijl face 12 chronic (>400 h) substation bottlenecks and synchronized negative-price spikes."
        ),
    },
    {
        "id": "SEC-04",
        "severity": "HIGH",
        "kpi": "2.02M e-cars + ~20 ZES-zones",
        "title_ennl": "Zero-Emission Freight Depots, Public Transit & EV Charging",
        "title_nl": "Zero-Emissie Stadslogistiek (ZES), OV-Remises & EV-Laadinfra",
        "title_en": "Zero-Emission Freight, Transit Depots & EV Charging",
        "body_ennl": (
            "Municipal zero-emission freight zones (post-2025) require 1–10 MW overnight depot connections on "
            "saturated 10/20 kV rings, while 2.02M passenger e-cars stack onto the 17:00–20:00 LV residential peak."
        ),
        "body_nl": (
            "Gemeentelijke ZES-zones vereisen 1–10 MW nachtelijke laadaansluitingen op volle 10/20 kV-ringen, "
            "terwijl 2,02 mln elektrische auto's samenvallen met de 17:00–20:00 avondpiek in woonwijken."
        ),
        "body_en": (
            "Municipal zero-emission freight zones require 1–10 MW depot connections on saturated 10/20 kV rings, "
            "while 2.02M electric cars compound the 17:00–20:00 residential distribution peak."
        ),
    },
    {
        "id": "SEC-05",
        "severity": "HIGH",
        "kpi": "31.79 GW Opwek queue • 72.1% PC6",
        "title_ennl": "Solar, Onshore/Offshore Wind & Standalone BESS Developers",
        "title_nl": "Zon-, Wind- & Grootschalige Batterijontwikkelaars (BESS)",
        "title_en": "Solar, Wind & Utility Battery Storage Developers",
        "body_ennl": (
            "Utility PV and wind face 72.14% PC6 Opwek lock and 584 negative-EPEX hours, while >70 GW of speculative "
            "BESS applications crowd TenneT queues (>87% duplication vs. 8.6 GW 2030 system need)."
        ),
        "body_nl": (
            "Zonneparken en windprojecten stuiten op 72,14% PC6-invoedingsslot en 584 negatieve EPEX-uren, terwijl "
            ">70 GW aan speculatieve BESS-aanvragen de TenneT-wachtrij verstopt (>87% overlap t.o.v. 8,6 GW behoefte)."
        ),
        "body_en": (
            "Solar and wind projects face 72.14% postcode export locks and 584 negative spot hours, while >70 GW "
            "of speculative BESS applications clog HV queues (>87% duplication vs. 8.6 GW 2030 need)."
        ),
    },
    {
        "id": "SEC-06",
        "severity": "ELEVATED",
        "kpi": "ACM 2026 Cat 1–3 Priority",
        "title_ennl": "Hospitals, Schools, Water Boards, Defense & Data Centers",
        "title_nl": "Ziekenhuizen, Scholen, Waterschappen, Defensie & Datacenters",
        "title_en": "Hospitals, Schools, Water Boards, Defense & Data Centers",
        "body_ennl": (
            "Hospitals, polder pumping stations, schools, and barracks suffered queue blocks after CBb annulled "
            "the 2024 priority code (repaired in 2026), while hyperscale data centers (5.1 TWh) face national caps."
        ),
        "body_nl": (
            "Ziekenhuizen, gemalen, scholen en kazernes liepen vast nadat het CBb het prioriteringskader uit 2024 "
            "vernietigde (hersteld in 2026), terwijl hyperscale datacenters (5,1 TWh) onder een landelijk moratorium vallen."
        ),
        "body_en": (
            "Hospitals, water-pumping stations, schools, and defense sites faced queue blocks after the 2024 priority "
            "framework annulment (repaired in 2026), while hyperscale data centers (5.1 TWh) face national restrictions."
        ),
    },
]

REGIONAL_DAMAGE_PROFILES: List[Dict[str, str]] = [
    {
        "id": "REG-FGU",
        "region": "FGU Crisis Pocket (Flevoland, Gelderland, Utrecht)",
        "operators": "TenneT + Liander + Stedin",
        "pc6_lock_summary": "99.3% FGU HV/MV Afname lock • 104,640 PC6",
        "headline_metric": "1.93 GW DSO Afname queue + Jul '26 Utrecht KV pause",
        "damage_drivers_ennl": (
            "Most acute multi-layer stability bottleneck in NL: dynamic voltage / MVAr collapse risk (FIDVR) forced "
            "the historic 1 July 2026 Greater Utrecht kleinverbruik pause, 5-zone FGU busbar splitting, and emergency gas tenders."
        ),
        "damage_drivers_nl": (
            "Zwaarste meerlaagse stabiliteitsknelpunt van NL: risico op dynamische spanningsinstabiliteit (MVAr/FIDVR) "
            "leidde tot de kleinverbruik-pauze in regio Utrecht (1 juli 2026), het opknippen van FGU en noodvermogen."
        ),
        "damage_drivers_en": (
            "Most acute stability bottleneck in NL: dynamic voltage and reactive-power limits forced the July 2026 "
            "Greater Utrecht small-user connection pause, 5-subzone FGU topological splitting, and peaking gas tenders."
        ),
    },
    {
        "id": "REG-SOUTH",
        "region": "Southern High-Tech & Chemical Belt (Noord-Brabant, Limburg)",
        "operators": "TenneT + Enexis Netbeheer",
        "pc6_lock_summary": "97,637 PC6 • 100% TenneT 150 kV Fase 2 met CM",
        "headline_metric": "947.7 MW ('26) = 75.7% of Enexis Afname deficit • 493.9 GWh flex",
        "damage_drivers_ennl": (
            "Concentrates 10 of Enexis's 12 chronic (>400 h) baseload stations (Moerdijk 1,884 h, Roosendaal 1,234 h), "
            "Brainport ASML/semiconductor expansion, Tilburg/Venlo logistics hubs, and Chemelot transition."
        ),
        "damage_drivers_nl": (
            "Bevat 10 van de 12 chronische (>400 u) Enexis-stations (Moerdijk 1.884 u, Roosendaal 1.234 u), "
            "de schaalsprong van Brainport/ASML, logistieke hubs in Tilburg/Venlo en de verduurzaming van Chemelot."
        ),
        "damage_drivers_en": (
            "Concentrates 10 of Enexis's 12 chronic (>400 h) baseload stations (Moerdijk 1,884 h, Roosendaal 1,234 h), "
            "Brainport semiconductor growth, Tilburg/Venlo logistics electrification, and Chemelot chemical transition."
        ),
    },
    {
        "id": "REG-RANDSTAD",
        "region": "Western Metro, Port & Data-Center Belt (Noord- & Zuid-Holland)",
        "operators": "TenneT + Liander + Stedin + Westland Infra",
        "pc6_lock_summary": "157,279 PC6 • NH 86.7% / ZH 56.4% DSO Afname lock",
        "headline_metric": "1.94 GW DSO Afname queue + 3.0 GW NH HV data-center queue",
        "damage_drivers_ennl": (
            "Amsterdam/Haarlemmermeer 2N data-center GTV hoarding, Schiphol/port electrification, Maasvlakte H2/e-boilers, "
            "and the Westland WKK paradox (0.0% Afname lock today, but +2.5–4.5 GW winter flip risk if CHP retires)."
        ),
        "damage_drivers_nl": (
            "2N-GTV-reserveringen van datacenters rond Amsterdam/Haarlemmermeer, elektrificatie van Schiphol/Rotterdam, "
            "Maasvlakte-elektrolysers en de Westlandse WKK-paradox (nu 0,0% afnameslot, maar groot winterrisico bij WKK-uitfasering)."
        ),
        "damage_drivers_en": (
            "Amsterdam/Haarlemmermeer 2N data-center reservations, Schiphol and Port of Rotterdam electrification, "
            "and the Westland greenhouse CHP paradox (0.0% demand lock today, but severe winter flip risk if gas-CHP retires)."
        ),
    },
    {
        "id": "REG-NORTH",
        "region": "Northern Renewable Export & E-Boiler Hub (Groningen, Drenthe, Friesland)",
        "operators": "TenneT + Enexis + Liander + N.V. RENDO",
        "pc6_lock_summary": "55,279 PC6 • Highest rural PV density (3.13–3.69 kWp/cap)",
        "headline_metric": "162.5 MW Enexis GR+DR '26 deficit + 916.5 MW DSO Opwek queue",
        "damage_drivers_ennl": (
            "Extreme inverse density-solar ratio drives rural LV/MV >253 V cutouts, Eemshaven 8+ GW North Sea landing "
            "vs. Delfzijl chemical e-boilers, seasonal Cosun/Avebe agro peaks, and RENDO Hoogeveen (+95 MW) enclave limits."
        ),
        "damage_drivers_nl": (
            "Hoogste zon-PV per inwoner veroorzaakt >253 V spanningsklachten op het platteland, naast 8+ GW aanlanding "
            "in Eemshaven, Delfzijlse e-boilers, Cosun/Avebe-campagnepieken en het RENDO-enclaveknelpunt in Hoogeveen."
        ),
        "damage_drivers_en": (
            "Highest per-capita solar PV drives rural >253 V voltage trips, alongside Eemshaven 8+ GW offshore landings, "
            "Delfzijl e-boilers, seasonal sugar/starch campaign peaks, and RENDO Hoogeveen (+95 MW) enclave constraints."
        ),
    },
    {
        "id": "REG-EAST",
        "region": "Eastern Twente–Salland–IJsselvallei Corridor (Overijssel)",
        "operators": "TenneT + Enexis + Coteq Netbeheer",
        "pc6_lock_summary": "33,309 PC6 • 59.4% DSO Afname lock + Red Zwolle West TSO",
        "headline_metric": "142.4 MW ('26) -> 601.5 MW ('35) Enexis OV Afname deficit (+322%)",
        "damage_drivers_ennl": (
            "Fastest 2026–2035 relative Afname growth in Enexis (+322%), constrained 110 kV TenneT Hessenweg/Zwolle West "
            "rings (128.7% loaded), Twente manufacturing estates, and Coteq Almelo/Oldenzaal net-op-net enclaves."
        ),
        "damage_drivers_nl": (
            "Snelste relatieve groei van het Enexis-afnametekort richting 2035 (+322%), begrensde 110 kV TenneT-ringen "
            "rond Zwolle West (128,7% belast), Twentse maakindustrie en Coteq-enclaves in Almelo en Oldenzaal."
        ),
        "damage_drivers_en": (
            "Fastest 2026–2035 relative demand-deficit surge in Enexis (+322%), constrained 110 kV TenneT Zwolle rings "
            "(128.7% loaded), Twente manufacturing parks, and Coteq Almelo/Oldenzaal nested DSO enclaves."
        ),
    },
    {
        "id": "REG-DELTA",
        "region": "Southwest Offshore Wind & Scheldt Chemical Hub (Zeeland)",
        "operators": "TenneT + Stedin",
        "pc6_lock_summary": "14,421 PC6 • 24.1x Afname-to-Opwek DSO queue asymmetry",
        "headline_metric": "594.2 MW DSO Afname queue vs. 24.6 MW Opwek queue",
        "damage_drivers_ennl": (
            "Borssele offshore wind landings saturate 380 kV transit while Dow Terneuzen, Yara Sluiskil, and Zeeland "
            "Refinery drive NL's sharpest industrial demand-to-export DSO queue ratio (24.1x) across river/estuary crossings."
        ),
        "damage_drivers_nl": (
            "Aanlanding van windpark Borssele vult de 380 kV-as terwijl Dow Terneuzen, Yara Sluiskil en Zeeland Refinery "
            "zorgen voor de scherpste afname/opwek-wachtrijverhouding (24,1x) over de Wester- en Oosterschelde."
        ),
        "damage_drivers_en": (
            "Borssele offshore wind saturates 380 kV transit while Dow Terneuzen, Yara Sluiskil, and Zeeland Refinery "
            "drive NL's steepest industrial demand-to-export DSO queue ratio (24.1x) across estuary crossings."
        ),
    },
]

ACTOR_LEVERS: List[Dict[str, str]] = [
    {
        "id": "ACT-01",
        "actor_ennl": "TenneT TSO (110/150/220/380 kV National Transmission)",
        "actor_nl": "TenneT TSO (110/150/220/380 kV Landelijk Hoogspanningsnet)",
        "actor_en": "TenneT TSO (110–380 kV National Transmission Operator)",
        "horizon": "0–10 yrs",
        "primary_levers_ennl": "€100B+ HV buildout, ATR85 off-peak contracts (~9.1 GW), DTR line ratings, FGU pocket splitting, STATCOM/MVAr & Grid Boosters.",
        "primary_levers_nl": "€100+ mrd HS-uitbreiding, ATR85-dalurencontracten (~9,1 GW), DTR-lijnverruiming, opknippen FGU, STATCOM/MVAr en Grid Boosters.",
        "primary_levers_en": "€100B+ HV expansion, ATR85 off-peak contracts (~9.1 GW), dynamic line ratings, FGU busbar splitting, STATCOMs, and Grid Boosters.",
        "structural_limit_ennl": "8–12 year permitting, Natura 2000 nitrogen rulings, and global 380 kV transformer/GIS switchgear lead times.",
        "structural_limit_nl": "8–12 jaar doorlooptijd door vergunningen, Natura 2000/stikstof en wereldwijde levertijden van 380 kV-transformatoren.",
        "structural_limit_en": "8–12 year permitting, Natura 2000 nitrogen caps, and global 380 kV transformer and switchgear lead times.",
    },
    {
        "id": "ACT-02",
        "actor_ennl": "Regional DSOs (Enexis, Liander, Stedin + 3 Enclaves)",
        "actor_nl": "Regionale Netbeheerders (Enexis, Liander, Stedin + 3 Enclaves)",
        "actor_en": "Regional DSOs (Enexis, Liander, Stedin + 3 Specialist Enclaves)",
        "horizon": "0–8 yrs",
        "primary_levers_ennl": "Prefab modular substations (FUN), 10->20 kV upgrades, GTO energy hubs, Blokstroom TBTR, AC DistFlow switching & LV Buurtaanpak.",
        "primary_levers_nl": "Modulaire stationsbouw (FUN), 10->20 kV-ombouw, GTO-energiehubs, Blokstroom (TBTR), AC DistFlow-schakelen en LV-Buurtaanpak.",
        "primary_levers_en": "Prefab modular substations, 10->20 kV upgrades, GTO energy hubs, time-block contracts, AC DistFlow switching, and LV upgrades.",
        "structural_limit_ennl": "Technician shortage (~48% LV Buurtaanpak deferral in Enexis) and 115/119 Enexis stations blocked upstream by TenneT.",
        "structural_limit_nl": "Tekort aan monteurs (~48% uitstel in Enexis Buurtaanpak) en 115 van de 119 Enexis-stations geblokkeerd door TenneT.",
        "structural_limit_en": "Skilled technician shortage (~48% LV neighborhood deferral) and 115/119 Enexis stations blocked upstream by TenneT.",
    },
    {
        "id": "ACT-03",
        "actor_ennl": "Regulator ACM (Autoriteit Consument & Markt)",
        "actor_nl": "Toezichthouder ACM (Autoriteit Consument & Markt)",
        "actor_en": "Energy Regulator ACM (Authority for Consumers & Markets)",
        "horizon": "0–3 yrs",
        "primary_levers_ennl": "GOTORK unused-GTV clawback, Codebesluit GTV overrun ban, 2026 Cat 1–3 priority framework, time-of-use LV tariffs & P(U) inverter codes.",
        "primary_levers_nl": "GOTORK-terugvordering onbenut GTV, Codebesluit GTV, hersteld prioriteringskader 2026, tijdsafhankelijke nettarieven en P(U)-eisen.",
        "primary_levers_en": "GOTORK unused-capacity clawback, GTV overrun ban, 2026 societal priority code, time-of-use tariffs, and mandatory P(U) inverter codes.",
        "structural_limit_ennl": "Bound by EU non-discrimination law and CBb judicial review (ECLI:NL:CBB:2025:145); rules cannot create physical MVA on >400 h stations.",
        "structural_limit_nl": "Gebonden aan EU-non-discriminatierecht en CBb-toetsing (ECLI:NL:CBB:2025:145); regels creëren geen koper op >400 u knelpuntstations.",
        "structural_limit_en": "Bound by EU non-discrimination law and judicial review (CBb 2025); tariff codes cannot create physical MVA on >400 h stations.",
    },
    {
        "id": "ACT-04",
        "actor_ennl": "Ministry of KGG, Provinces & Municipalities (LAN / pMIEK)",
        "actor_nl": "Ministerie van KGG, Provincies & Gemeenten (LAN / pMIEK)",
        "actor_en": "Ministry of Climate & Green Growth, Provinces & Municipalities",
        "horizon": "1–6 yrs",
        "primary_levers_ennl": "2026 Energiewet implementation, Versnellingswet spatial fast-tracking, pMIEK project triage, AMvB Spitsstrook/Cable Pooling & Flex-e grants.",
        "primary_levers_nl": "Uitvoering Energiewet 2026, ruimtelijke versnellingswetgeving, pMIEK-prioritering, AMvB Spitsstrook/Cable Pooling en Flex-e-subsidies.",
        "primary_levers_en": "2026 Energy Act rollout, fast-track spatial permitting, provincial pMIEK triage, cable-pooling decrees, and Flex-e subsidies.",
        "structural_limit_ennl": "Municipal land-acquisition delays, nitrogen space scarcity, and political resistance to higher household peak tariffs.",
        "structural_limit_nl": "Trage gemeentelijke grondverwerving, gebrek aan stikstofruimte en politieke gevoeligheid rond hogere piektarieven.",
        "structural_limit_en": "Municipal land-acquisition delays, nitrogen deposition caps, and political sensitivity around household tariff reform.",
    },
    {
        "id": "ACT-05",
        "actor_ennl": "EDSN, MFFBAS & GOPACS (Digital Settlement & Redispatch Spine)",
        "actor_nl": "EDSN, MFFBAS & GOPACS (Digitale Markt- & Congestieruggengraat)",
        "actor_en": "EDSN, MFFBAS & GOPACS (National Data & Redispatch Clearinghouse)",
        "horizon": "0–2 yrs",
        "primary_levers_ennl": "Allocatie 2.0 15-min smart-meter settlement (>16.4M EANs), C-AR registry, GOPACS intraday + MVAr orders & DOE API standardization.",
        "primary_levers_nl": "Allocatie 2.0 kwartierverrekening (>16,4 mln EAN's), C-AR-register, GOPACS intraday/MVAr-orders en standaardisatie van DOE-API's.",
        "primary_levers_en": "Allocation 2.0 15-minute settlement (>16.4M EANs), C-AR registry, GOPACS intraday/reactive orders, and DOE API standards.",
        "structural_limit_ennl": "IT release governance across 70+ market parties and thin GOPACS orderbooks inside single-customer radial MS pockets.",
        "structural_limit_nl": "Complexe IT-ketenreleases over 70+ marktpartijen en beperkte GOPACS-liquiditeit in radiale MS-deelnetten met één aanbieder.",
        "structural_limit_en": "Complex IT release coordination across 70+ market parties and thin GOPACS liquidity in radial single-bidder MV pockets.",
    },
    {
        "id": "ACT-06",
        "actor_ennl": "Industrial Consortia & Business-Park GTO Energy Hubs",
        "actor_nl": "Industrieclusters & Bedrijventerrein-Energiehubs (GTO)",
        "actor_en": "Industrial Consortia & Business-Park GTO Energy Hubs",
        "horizon": "0.5–3 yrs",
        "primary_levers_ennl": "Shared group GTV contracts (45%–54% peak diversity gain), behind-the-meter LFP BESS/PV pooling, and dual-fuel hybrid boiler cutover.",
        "primary_levers_nl": "Gezamenlijk groeps-GTV (45%–54% gelijktijdigheidswinst), gedeelde batterij/zon-pooling en hybride e-boiler/gas-omschakeling.",
        "primary_levers_en": "Shared group GTV envelopes (45%–54% diversity gain), co-located BESS/PV pooling, and bivalent hybrid boiler cutover.",
        "structural_limit_ennl": "Requires <1 s hardware-interlocked EMS, multi-firm liability governance, and fails if process heat is 100% non-curtailable baseload.",
        "structural_limit_nl": "Vereist <1 s hardware-verankerd EMS, onderlinge aansprakelijkheidsafspraken en werkt niet bij vlakke 24/7 basislast.",
        "structural_limit_en": "Requires <1 s hardware-interlocked EMS, multi-firm liability contracts, and cannot solve flat 24/7 baseload deficits.",
    },
    {
        "id": "ACT-07",
        "actor_ennl": "Suppliers, BRPs, CSPs & VPP Aggregators (~58 Retail Suppliers)",
        "actor_nl": "Leveranciers, PV's, CSP's & VPP-Aggregatoren (~58 Leveranciers)",
        "actor_en": "Retail Suppliers, BRPs, CSPs & VPP Aggregators",
        "horizon": "0–2 yrs",
        "primary_levers_ennl": "Dynamic spot contracts (~13% share -> 35%+), automated off-peak EV/HP scheduling, and congestion-aware GOPACS/CSP bidding.",
        "primary_levers_nl": "Dynamische uur/kwartiercontracten (~13% -> 35%+), slim daluren-laden/verwarmen en netbewuste GOPACS/CSP-biedingen.",
        "primary_levers_en": "Dynamic 15-min/hourly retail tariffs, automated off-peak EV/heat-pump shifting, and congestion-aware CSP dispatch.",
        "structural_limit_ennl": "Without local DSO operating envelopes, national EPEX/onbalans price optimization causes synchronized feeder overloads (272.8 V).",
        "structural_limit_nl": "Zonder lokale netgrenzen veroorzaakt landelijke EPEX/onbalans-sturing juist gelijktijdige wijkoverbelasting (tot 272,8 V).",
        "structural_limit_en": "Without local DSO operating envelopes, national spot/imbalance optimization triggers synchronized feeder surges (272.8 V).",
    },
    {
        "id": "ACT-08",
        "actor_ennl": "Households, Fleet Operators & Building Owners (HEMS / P1)",
        "actor_nl": "Huishoudens, Wagenparkbeheerders & Gebouweigenaren (HEMS / P1)",
        "actor_en": "Households, Fleet Operators & Building Owners (HEMS / P1)",
        "horizon": "0–3 yrs",
        "primary_levers_ennl": "P1-dongle HEMS load balancing, daytime/overnight EV shifting, T < -2°C hybrid heat-pump gas cutover & 2.55 kW PV battery shaving.",
        "primary_levers_nl": "P1-HEMS load-balancing, netbewust EV-laden, hybride warmtepomp gas-overschakeling onder -2°C en 2,55 kW PV-aftopping.",
        "primary_levers_en": "P1-port HEMS load balancing, off-peak EV charging, T < -2°C hybrid heat-pump switchover, and 2.55 kW solar export shaving.",
        "structural_limit_ennl": "Flat annual connection tariffs mute financial urgency until 2028, and greedy morning battery charging fills by 10:45 without P(U) droop.",
        "structural_limit_nl": "Vaste aansluittarieven dempen de financiële prikkel tot 2028, en ongestuurde thuisbatterijen zitten al om 10:45 vol zonder P(U)-regeling.",
        "structural_limit_en": "Flat annual connection fees mute price signals until 2028, and unsteered home batteries saturate by 10:45 without P(U) droop.",
    },
]
