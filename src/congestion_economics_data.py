"""Evidence-qualified claims and explicitly illustrative scenario inputs.
Reviewed 2026-10-30; see docs/fact-check/economics.md.
"""
from __future__ import annotations
from typing import Any, Dict, List

CONGESTION_DATASET_META = {
    "dataset_id": "nl_grid_congestion_economics_and_solutions",
    "version": "2.2.0",
    "reference_date": "2026-10-30"
}

NATIONAL_KPIS = {
    "annual_macro_damage_eur_bn_min": 10,
    "annual_macro_damage_eur_bn_max": 40,
    "gross_unserved_cost_eur_per_mwh": 3500,
    "net_mitigated_cost_eur_per_mwh": 2500,
    "accelerated_build_benefit_eur_bn_min": 8,
    "accelerated_build_benefit_eur_bn_max": 30,
    "ibo_2040_cumulative_grid_cost_eur_bn": 195,
    "pc6_afname_locked_pct": 93.96,
    "pc6_opwek_locked_pct": 72.14,
    "dso_afname_queue_requests_h1_2026": 15498,
    "dso_afname_queue_gw_h1_2026": 9.986,
    "tennet_hv_afname_queue_gw_h1_2026": 34.2,
    "tennet_hv_opwek_queue_gw_h1_2026": 26.1,
    "enexis_2026_afname_deficit_mw": 1252.6,
    "enexis_2026_flex_need_mwh": 596385,
    "evidence_note": "BCG range is a 2024 gross opportunity estimate. €195 bn is the historical 2025 IBO forecast. €3500/2500 are Ecorys model averages across two cost posts and current/future scenarios, not universal unit costs. Acceleration benefits, channel shares and simulator outcomes are illustrative. PC 6 snapshot and Enexis derived totals need source reconciliation; queue MW is not simultaneous physical load."
}

ECONOMIC_DAMAGE_CHANNELS = [
    {
        "id": "CHN-01",
        "share_pct": 44,
        "eur_bn_range": "€4.4 B – €17.6 B / yr (illustrative allocation)",
        "label_ennl": "Deferred business activity (illustrative share)",
        "label_nl": "Uitgestelde bedrijfsactiviteit (illustratief aandeel)",
        "label_en": "Deferred business activity (illustrative share)",
        "detail_ennl": "Illustrative 44% allocation of the BCG range, not a measured sector share. H1 2026 regional demand queues contain 15,498 requests/9,986 MW; TenneT demand is 34.2 GW. Queue capacity does not measure foregone national value added.",
        "detail_nl": "Illustratieve toedeling van 44% van de BCG-bandbreedte, geen gemeten sectoraandeel. H1 2026 telt regionaal 15.498 afnameverzoeken/9.986 MW en bij TenneT 34,2 GW. Wachtrijvermogen meet geen nationaal misgelopen toegevoegde waarde.",
        "detail_en": "Illustrative 44% allocation of the BCG range, not a measured sector share. H1 2026 regional demand queues contain 15,498 requests/9,986 MW; TenneT demand is 34.2 GW. Queue capacity does not measure foregone national value added.",
        "color": "#dc2626"
    },
    {
        "id": "CHN-02",
        "share_pct": 24,
        "eur_bn_range": "€2.4 B – €9.6 B / yr (illustrative allocation)",
        "label_ennl": "Housing and connection delays (illustrative share)",
        "label_nl": "Woningbouw en aansluitvertraging (illustratief aandeel)",
        "label_en": "Housing and connection delays (illustrative share)",
        "detail_ennl": "Illustrative 24% allocation, not a measured housing share. Enexis reported over 85,000 registered new-build homes without immediate capacity in September 2026. This is not a national count of completed homes without electricity.",
        "detail_nl": "Illustratieve toedeling van 24%, geen gemeten woningaandeel. Enexis meldde in september 2026 ruim 85.000 aangemelde nieuwbouwwoningen zonder direct beschikbare capaciteit. Dit is geen landelijke telling van opgeleverde woningen zonder stroom.",
        "detail_en": "Illustrative 24% allocation, not a measured housing share. Enexis reported over 85,000 registered new-build homes without immediate capacity in September 2026. This is not a national count of completed homes without electricity.",
        "color": "#d97706"
    },
    {
        "id": "CHN-03",
        "share_pct": 19,
        "eur_bn_range": "€1.9 B – €7.6 B / yr (illustrative allocation)",
        "label_ennl": "Renewables and system constraints (illustrative share)",
        "label_nl": "Duurzame opwek en systeembeperkingen (illustratief aandeel)",
        "label_en": "Renewables and system constraints (illustrative share)",
        "detail_ennl": "Illustrative 19% allocation. Feed-in constraints can delay generation projects. Negative wholesale prices and local congestion have different causes; neither directly measures the other's welfare cost.",
        "detail_nl": "Illustratieve toedeling van 19%. Invoedingsbeperkingen kunnen opwekprojecten vertragen. Negatieve groothandelsprijzen en lokale congestie hebben verschillende oorzaken; het ene meet niet de welvaartskosten van het andere.",
        "detail_en": "Illustrative 19% allocation. Feed-in constraints can delay generation projects. Negative wholesale prices and local congestion have different causes; neither directly measures the other's welfare cost.",
        "color": "#2563eb"
    },
    {
        "id": "CHN-04",
        "share_pct": 13,
        "eur_bn_range": "€1.3 B – €5.2 B / yr (illustrative allocation)",
        "label_ennl": "Mitigation costs and delayed electrification (illustrative share)",
        "label_nl": "Mitigatiekosten en vertraagde elektrificatie (illustratief aandeel)",
        "label_en": "Mitigation costs and delayed electrification (illustrative share)",
        "detail_ennl": "Illustrative 13% allocation. Backup generation, storage and demand shifting have project-specific costs. Ecorys's social valuation per unserved MWh is not the operating cost of a diesel generator.",
        "detail_nl": "Illustratieve toedeling van 13%. Noodopwek, opslag en vraagsturing hebben projectspecifieke kosten. De maatschappelijke waardering per ongeleverde MWh van Ecorys is niet de gebruikskost van een dieselaggregaat.",
        "detail_en": "Illustrative 13% allocation. Backup generation, storage and demand shifting have project-specific costs. Ecorys's social valuation per unserved MWh is not the operating cost of a diesel generator.",
        "color": "#7c3aed"
    }
]

AFFECTED_SECTORS = [
    {
        "id": "SEC-01",
        "severity": "CRITICAL",
        "kpi": ">85 k Enexis registered homes, Sep 2026",
        "title_ennl": "Households, Social Housing & Prosumers (Kleinverbruik <=3 x 80 A)",
        "title_nl": "Huishoudens, Woningcorporaties & Prosumenten (<=3 x 80 A)",
        "title_en": "Households, Social Housing & Prosumers (<=3 x 80 A)",
        "body_ennl": "Enexis reported that over 85,000 registered new-build homes lacked immediately available capacity. Local constraints and priority/transition rules determine connection timing; postcode map colours do not describe existing household supply.",
        "body_nl": "Enexis meldde voor ruim 85.000 aangemelde nieuwbouwwoningen geen direct beschikbare capaciteit. Lokale beperkingen en voorrangs-/overgangsregels bepalen de aansluiting; postcodekleuren beschrijven niet de bestaande stroomlevering.",
        "body_en": "Enexis reported that over 85,000 registered new-build homes lacked immediately available capacity. Local constraints and priority/transition rules determine connection timing; postcode map colours do not describe existing household supply."
    },
    {
        "id": "SEC-02",
        "severity": "CRITICAL",
        "kpi": "15,498 regional requests / 9,986 MW",
        "title_ennl": "SMEs, Business Parks & Supermarkets (Grootverbruik >3 x 80 A)",
        "title_nl": "MKB, Bedrijventerreinen & Retail (Grootverbruik >3 x 80 A)",
        "title_en": "SMEs, Commercial Estates & Retail (>3 x 80 A)",
        "body_ennl": "Business expansions can wait for transport capacity. Regional demand queue totals are reported for H1 2026; the delay for a particular business depends on local capacity, works and feasible flexible contracts.",
        "body_nl": "Bedrijfsuitbreidingen kunnen wachten op transportcapaciteit. Regionale afnametotalen gelden voor H1 2026; de wachttijd hangt af van lokale ruimte, werkzaamheden en passende flexibele contracten.",
        "body_en": "Business expansions can wait for transport capacity. Regional demand queue totals are reported for H1 2026; the delay for a particular business depends on local capacity, works and feasible flexible contracts."
    },
    {
        "id": "SEC-03",
        "severity": "HIGH",
        "kpi": "34.2 GW TenneT demand requests",
        "title_ennl": "Heavy Industry, Chemicals & Agro-Food Clusters (6 CES + Cluster 6)",
        "title_nl": "Zware Industrie, Chemie & Agrofood (6 CES-Clusters + Cluster 6)",
        "title_en": "Heavy Industry, Chemicals & Agro-Food Clusters",
        "body_ennl": "Industrial electrification requires reliable transport capacity. Plans and queue requests are not necessarily final investments or simultaneous demand; CES project maturity must be assessed separately.",
        "body_nl": "Industriële elektrificatie vereist betrouwbare transportcapaciteit. Plannen en aanvragen zijn niet noodzakelijk definitieve investeringen of gelijktijdige vraag; projectrijpheid moet apart worden beoordeeld.",
        "body_en": "Industrial electrification requires reliable transport capacity. Plans and queue requests are not necessarily final investments or simultaneous demand; CES project maturity must be assessed separately."
    },
    {
        "id": "SEC-04",
        "severity": "HIGH",
        "kpi": "1,218,375 FEV + PHEV cars, Jan 2026",
        "title_ennl": "Zero-Emission Freight Depots, Public Transit & EV Charging",
        "title_nl": "Zero-Emissie Stadslogistiek (ZES), OV-Remises & EV-Laadinfra",
        "title_en": "Zero-Emission Freight, Transit Depots & EV Charging",
        "body_ennl": "CBS records 694,602 fully electric and 523,773 plug-in hybrid passenger cars. Their charging loads depend on behaviour and control; the additional 804,962 ordinary hybrids do not charge from the grid.",
        "body_nl": "CBS telt 694.602 volledig elektrische en 523.773 plug-inhybride personenauto's. De laadlast hangt af van gedrag en sturing; de overige 804.962 gewone hybrides laden niet uit het net.",
        "body_en": "CBS records 694,602 fully electric and 523,773 plug-in hybrid passenger cars. Their charging loads depend on behaviour and control; the additional 804,962 ordinary hybrids do not charge from the grid."
    },
    {
        "id": "SEC-05",
        "severity": "HIGH",
        "kpi": "Generation and storage connection constraints",
        "title_ennl": "Solar, Onshore/Offshore Wind & Standalone BESS Developers",
        "title_nl": "Zon-, Wind- & Grootschalige Batterijontwikkelaars (BESS)",
        "title_en": "Solar, Wind & Utility Battery Storage Developers",
        "body_ennl": "Generation and storage projects require location-specific transport access. A gap between battery applications and modeled national storage need does not measure duplicate applications or establish a net physical backlog.",
        "body_nl": "Opwek- en opslagprojecten vereisen locatiegebonden transportruimte. Een verschil tussen batterijaanvragen en gemodelleerde opslagbehoefte meet geen dubbele aanvragen of netto fysiek tekort.",
        "body_en": "Generation and storage projects require location-specific transport access. A gap between battery applications and modeled national storage need does not measure duplicate applications or establish a net physical backlog."
    },
    {
        "id": "SEC-06",
        "severity": "ELEVATED",
        "kpi": "Conditional societal priority",
        "title_ennl": "Hospitals, Schools, Water Boards, Defense & Data Centers",
        "title_nl": "Ziekenhuizen, Scholen, Waterschappen, Defensie & Datacenters",
        "title_en": "Hospitals, Schools, Water Boards, Defense & Data Centers",
        "body_ennl": "Eligible safety and basic-needs functions may receive queue priority when capacity is available. Priority changes queue order; it does not create network capacity or establish an unconditional connection right.",
        "body_nl": "Kwalificerende veiligheids- en basisfuncties kunnen voorrang krijgen zodra capaciteit beschikbaar is. Voorrang verandert de volgorde, maar creëert geen netcapaciteit of onvoorwaardelijk aansluitrecht.",
        "body_en": "Eligible safety and basic-needs functions may receive queue priority when capacity is available. Priority changes queue order; it does not create network capacity or establish an unconditional connection right."
    }
]

REGIONAL_DAMAGE_PROFILES = [
    {
        "id": "REG-FGU",
        "region": "FGU Crisis Pocket (Flevoland, Gelderland, Utrecht)",
        "operators": "TenneT + Liander + Stedin",
        "pc6_lock_summary": "Historical repository PC 6 aggregation — not independently reproduced",
        "headline_metric": "Part of Utrecht: connection pause from July 2026",
        "damage_drivers_ennl": "Stedin describes a pause for new or heavier connections in part of Utrecht. Regional postcode percentages, exact MW and dynamic-stability mechanisms require separate dated evidence.",
        "damage_drivers_nl": "Stedin beschrijft een pauze voor nieuwe of zwaardere aansluitingen in een deel van Utrecht. Regionale postcodepercentages, exacte MW en dynamische stabiliteitsmechanismen vereisen afzonderlijke gedateerde bronnen.",
        "damage_drivers_en": "Stedin describes a pause for new or heavier connections in part of Utrecht. Regional postcode percentages, exact MW and dynamic-stability mechanisms require separate dated evidence."
    },
    {
        "id": "REG-SOUTH",
        "region": "Southern High-Tech & Chemical Belt (Noord-Brabant, Limburg)",
        "operators": "TenneT + Enexis Netbeheer",
        "pc6_lock_summary": "Historical repository PC 6 aggregation — not independently reproduced",
        "headline_metric": "Southern industry: planning-scenario constraints",
        "damage_drivers_ennl": "Enexis planning data identify demand and flexibility needs in southern stations. Repository regional sums are derived forecasts; they do not directly quantify economic loss or simultaneous regional demand.",
        "damage_drivers_nl": "Enexis-planningsdata tonen afname- en flexibiliteitsbehoeften bij zuidelijke stations. Regionale sommen zijn afgeleide prognoses; zij meten niet rechtstreeks economische schade of gelijktijdige regionale vraag.",
        "damage_drivers_en": "Enexis planning data identify demand and flexibility needs in southern stations. Repository regional sums are derived forecasts; they do not directly quantify economic loss or simultaneous regional demand."
    },
    {
        "id": "REG-RANDSTAD",
        "region": "Western Metro, Port & Data-Center Belt (Noord- & Zuid-Holland)",
        "operators": "TenneT + Liander + Stedin + Westland Infra",
        "pc6_lock_summary": "Historical repository PC 6 aggregation — not independently reproduced",
        "headline_metric": "Ports, urban growth and business demand",
        "damage_drivers_ennl": "Network constraints affect different projects and voltage levels across the western provinces. Data-centre reservations and greenhouse CHP retirement effects require project-level evidence rather than a single national multiplier.",
        "damage_drivers_nl": "Netbeperkingen raken verschillende projecten en spanningsniveaus in de westelijke provincies. Datacenterreserveringen en effecten van WKK-uitfasering vereisen projectspecifieke gegevens.",
        "damage_drivers_en": "Network constraints affect different projects and voltage levels across the western provinces. Data-centre reservations and greenhouse CHP retirement effects require project-level evidence rather than a single national multiplier."
    },
    {
        "id": "REG-NORTH",
        "region": "Northern Renewable Export & E-Boiler Hub (Groningen, Drenthe, Friesland)",
        "operators": "TenneT + Enexis + Liander + N. V. RENDO",
        "pc6_lock_summary": "Historical repository PC 6 aggregation — not independently reproduced",
        "headline_metric": "Northern generation and industrial demand",
        "damage_drivers_ennl": "Renewable feed-in and industrial electrification can face different local constraints. High solar capacity per resident alone does not establish voltage violations on a specific feeder.",
        "damage_drivers_nl": "Duurzame invoeding en industriële elektrificatie kunnen op verschillende lokale beperkingen stuiten. Veel zonvermogen per inwoner bewijst geen spanningsoverschrijding op een specifieke kabel.",
        "damage_drivers_en": "Renewable feed-in and industrial electrification can face different local constraints. High solar capacity per resident alone does not establish voltage violations on a specific feeder."
    },
    {
        "id": "REG-EAST",
        "region": "Eastern Twente–Salland–IJsselvallei Corridor (Overijssel)",
        "operators": "TenneT + Enexis + Coteq Netbeheer",
        "pc6_lock_summary": "Historical repository PC 6 aggregation — not independently reproduced",
        "headline_metric": "Overijssel: local planning and winter peaks",
        "damage_drivers_ennl": "Enexis's Oudleusen battery deployment addresses expected winter peaks near Ommen Dante. It is a local measure; broader commissioning dates and demand forecasts require source-specific interpretation.",
        "damage_drivers_nl": "De Enexis-batterij in Oudleusen richt zich op verwachte winterpieken rond Ommen Dante. Dit is een lokale maatregel; bredere opleverdata en vraagprognoses vereisen brongebonden interpretatie.",
        "damage_drivers_en": "Enexis's Oudleusen battery deployment addresses expected winter peaks near Ommen Dante. It is a local measure; broader commissioning dates and demand forecasts require source-specific interpretation."
    },
    {
        "id": "REG-DELTA",
        "region": "Southwest Offshore Wind & Scheldt Chemical Hub (Zeeland)",
        "operators": "TenneT + Stedin",
        "pc6_lock_summary": "Historical repository PC 6 aggregation — not independently reproduced",
        "headline_metric": "Delta region: location-specific capacity",
        "damage_drivers_ennl": "Port, industry and renewable projects require coordinated network capacity. Queue totals and economic impacts must retain their source dates, operators and directions.",
        "damage_drivers_nl": "Haven-, industrie- en opwekprojecten vragen om afgestemde netcapaciteit. Wachtrijtotalen en economische effecten moeten hun peildatum, beheerder en richting behouden.",
        "damage_drivers_en": "Port, industry and renewable projects require coordinated network capacity. Queue totals and economic impacts must retain their source dates, operators and directions."
    }
]

ACTOR_LEVERS = [
    {
        "id": "ACT-01",
        "actor_ennl": "TenneT TSO (110/150/220/380 kV National Transmission)",
        "actor_nl": "TenneT TSO (110/150/220/380 kV Landelijk Hoogspanningsnet)",
        "actor_en": "TenneT TSO (110–380 kV National Transmission Operator)",
        "horizon": "0–10 yrs",
        "primary_levers_ennl": "Network reinforcement, conditional flexible transport contracts and location-specific operational measures.",
        "primary_levers_nl": "Netuitbreiding, voorwaardelijke flexibele transportcontracten en locatiegebonden operationele maatregelen.",
        "primary_levers_en": "Network reinforcement, conditional flexible transport contracts and location-specific operational measures.",
        "structural_limit_ennl": "Physical, permitting and equipment constraints require project-specific assessment.",
        "structural_limit_nl": "Fysieke beperkingen, vergunningen en materieel vragen om projectgerichte beoordeling.",
        "structural_limit_en": "Physical, permitting and equipment constraints require project-specific assessment."
    },
    {
        "id": "ACT-02",
        "actor_ennl": "Regional DSOs (Enexis, Liander, Stedin + 3 Enclaves)",
        "actor_nl": "Regionale Netbeheerders (Enexis, Liander, Stedin + 3 Enclaves)",
        "actor_en": "Regional DSOs (Enexis, Liander, Stedin + 3 Specialist Enclaves)",
        "horizon": "0–8 yrs",
        "primary_levers_ennl": "Distribution reinforcement, group contracts, time-block contracts and neighbourhood upgrades.",
        "primary_levers_nl": "Distributienetverzwaring, groepscontracten, tijdsblokcontracten en wijkversterking.",
        "primary_levers_en": "Distribution reinforcement, group contracts, time-block contracts and neighbourhood upgrades.",
        "structural_limit_ennl": "Upstream and local constraints must both be checked; no verified 48% technician-deferral rate is available here.",
        "structural_limit_nl": "Bovenliggende en lokale beperkingen moeten beide worden onderzocht; een monteursuitstel van 48% is hier niet aangetoond.",
        "structural_limit_en": "Upstream and local constraints must both be checked; no verified 48% technician-deferral rate is available here."
    },
    {
        "id": "ACT-03",
        "actor_ennl": "Regulator ACM (Autoriteit Consument & Markt)",
        "actor_nl": "Toezichthouder ACM (Autoriteit Consument & Markt)",
        "actor_en": "Energy Regulator ACM (Authority for Consumers & Markets)",
        "horizon": "0–3 yrs",
        "primary_levers_ennl": "Transport codes, GOTORK, priority framework and consultation on time-dependent tariffs.",
        "primary_levers_nl": "Transportcodes, GOTORK, prioritering en consultatie over tijdsafhankelijke tarieven.",
        "primary_levers_en": "Transport codes, GOTORK, priority framework and consultation on time-dependent tariffs.",
        "structural_limit_ennl": "Regulatory measures do not by themselves create physical network capacity.",
        "structural_limit_nl": "Regelgeving creëert op zichzelf geen fysieke netcapaciteit.",
        "structural_limit_en": "Regulatory measures do not by themselves create physical network capacity."
    },
    {
        "id": "ACT-04",
        "actor_ennl": "Ministry of KGG, Provinces & Municipalities (LAN / pMIEK)",
        "actor_nl": "Ministerie van KGG, Provincies & Gemeenten (LAN / pMIEK)",
        "actor_en": "Ministry of Climate & Green Growth, Provinces & Municipalities",
        "horizon": "1–6 yrs",
        "primary_levers_ennl": "Spatial planning, infrastructure coordination and qualifying flexibility subsidies.",
        "primary_levers_nl": "Ruimtelijke planning, infrastructuurcoördinatie en passende flexibiliteitssubsidies.",
        "primary_levers_en": "Spatial planning, infrastructure coordination and qualifying flexibility subsidies.",
        "structural_limit_ennl": "Implementation depends on legal procedures, land, labour and project readiness.",
        "structural_limit_nl": "Uitvoering hangt af van procedures, grond, personeel en projectrijpheid.",
        "structural_limit_en": "Implementation depends on legal procedures, land, labour and project readiness."
    },
    {
        "id": "ACT-05",
        "actor_ennl": "EDSN, MFFBAS & GOPACS (Digital Settlement & Redispatch Spine)",
        "actor_nl": "EDSN, MFFBAS & GOPACS (Digitale Markt- & Congestieruggengraat)",
        "actor_en": "EDSN, MFFBAS & GOPACS (National Data & Redispatch Clearinghouse)",
        "horizon": "0–2 yrs",
        "primary_levers_ennl": "Quarter-hour electricity allocation, registries and congestion-management market coordination.",
        "primary_levers_nl": "Kwartierallocatie voor elektriciteit, registers en marktcoördinatie voor congestiemanagement.",
        "primary_levers_en": "Quarter-hour electricity allocation, registries and congestion-management market coordination.",
        "structural_limit_ennl": "Settlement and registry data are not equivalent to real-time transformer control.",
        "structural_limit_nl": "Verrekenings- en registerdata zijn niet gelijk aan realtime trafosturing.",
        "structural_limit_en": "Settlement and registry data are not equivalent to real-time transformer control."
    },
    {
        "id": "ACT-06",
        "actor_ennl": "Industrial Consortia & Business-Park GTO Energy Hubs",
        "actor_nl": "Industrieclusters & Bedrijventerrein-Energiehubs (GTO)",
        "actor_en": "Industrial Consortia & Business-Park GTO Energy Hubs",
        "horizon": "0.5–3 yrs",
        "primary_levers_ennl": "Joint transport arrangements, coordinated demand and project-specific storage or generation.",
        "primary_levers_nl": "Gezamenlijke transportafspraken, afgestemde vraag en projectspecifieke opslag of opwek.",
        "primary_levers_en": "Joint transport arrangements, coordinated demand and project-specific storage or generation.",
        "structural_limit_ennl": "Benefits depend on coincident profiles, network location and enforceable contracts; no universal 53.9% gain applies.",
        "structural_limit_nl": "Baten hangen af van gelijktijdige profielen, locatie en afdwingbare afspraken; geen algemene winst van 53,9% geldt.",
        "structural_limit_en": "Benefits depend on coincident profiles, network location and enforceable contracts; no universal 53.9% gain applies."
    },
    {
        "id": "ACT-07",
        "actor_ennl": "Suppliers, BRPs, CSPs & VPP Aggregators (~58 Retail Suppliers)",
        "actor_nl": "Leveranciers, PV's, CSP's & VPP-Aggregatoren (~58 Leveranciers)",
        "actor_en": "Retail Suppliers, BRPs, CSPs & VPP Aggregators",
        "horizon": "0–2 yrs",
        "primary_levers_ennl": "Retail pricing and automated flexibility coordinated with local network constraints.",
        "primary_levers_nl": "Leveringstarieven en automatische flexibiliteit afgestemd op lokale netbeperkingen.",
        "primary_levers_en": "Retail pricing and automated flexibility coordinated with local network constraints.",
        "structural_limit_ennl": "National market prices alone do not encode every local network constraint.",
        "structural_limit_nl": "Landelijke marktprijzen geven niet iedere lokale netbeperking weer.",
        "structural_limit_en": "National market prices alone do not encode every local network constraint."
    },
    {
        "id": "ACT-08",
        "actor_ennl": "Households, Fleet Operators & Building Owners (HEMS / P 1)",
        "actor_nl": "Huishoudens, Wagenparkbeheerders & Gebouweigenaren (HEMS / P 1)",
        "actor_en": "Households, Fleet Operators & Building Owners (HEMS / P 1)",
        "horizon": "0–3 yrs",
        "primary_levers_ennl": "Monitor demand, coordinate charging and evaluate suitable heating or storage controls.",
        "primary_levers_nl": "Verbruik volgen, laden afstemmen en passende warmte- of opslagsturing onderzoeken.",
        "primary_levers_en": "Monitor demand, coordinate charging and evaluate suitable heating or storage controls.",
        "structural_limit_ennl": "Small-user volume/time tariffs are proposed for 2029; a particular 10:45 battery saturation time is only a scenario.",
        "structural_limit_nl": "Volume-/tijdtarieven voor kleinverbruik zijn beoogd voor 2029; batterijverzadiging om 10:45 is slechts een scenario.",
        "structural_limit_en": "Small-user volume/time tariffs are proposed for 2029; a particular 10:45 battery saturation time is only a scenario."
    }
]
