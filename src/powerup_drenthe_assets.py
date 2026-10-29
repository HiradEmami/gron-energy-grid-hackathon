"""
Audited Datasets, CSS Design Tokens, PDOK DON-Regio Cartography & 3-Mode Localization
for the PowerUp Drenthe Netcongestie Hackathon (12 & 13 November 2026) Interactive Page
(`pages/powerup_drenthe.html` & `data/powerup_drenthe_hackathon_tracks.json`).

Sources:
  - Official Participant Hub: https://www.powerup-drenthe.nl/deelnemers
  - Official 12-Page HackPack PDF (v0.8): https://www.powerup-drenthe.nl/deelnemers/deelnemers.pdf
  - Official Main Portal: https://www.powerup-drenthe.nl/
  - Enexis Netbeheer Definitief Investeringsplan 2026-2035 (Bijlage 10.2-10.6)
  - N.V. RENDO & TenneT DON-regio (Drents Overijsselse Netversterking) filings
  - Kadaster / CBS Gebiedsindelingen 2024 WFS (EPSG:4326 / EPSG:28992)
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Any

# DON-regio core HS/MS station codes (All 12 Drenthe + 9 Noord-Overijssel / Regio Zwolle stations)
DON_CORE_STATION_CODES = {
    # All 12 Drenthe HS/MS records
    "BGMR",
    "BL",
    "CVD",
    "EMW",
    "GLTK",
    "HGV",
    "KZVZ",
    "MAK",
    "MP",
    "MSKZ",
    "VO",
    "ZYV",
    # 9 Noord-Overijssel / Kop van Overijssel / Vechtdal / Zwolle DON-corridor records
    "SW",
    "VLH",
    "ZS",
    "DDV",
    "HDB",
    "OMD",
    "ZLF",
    "ZLH",
    "ZLW",
}

RENDO_BORDER_CODES = {"HGV", "SW", "MP", "CVD", "DDV"}

# Equirectangular projection calibrated to Drenthe + Overijssel (phi_0 = 52.67 deg N)
DON_LAT_MIN, DON_LAT_MAX = 52.10, 53.24
DON_LON_MIN, DON_LON_MAX = 5.76, 7.14
DON_COS_PHI0 = math.cos(math.radians(52.67))
DON_PX_PER_LAT = 468.0 / (DON_LAT_MAX - DON_LAT_MIN)
DON_SVG_X0 = 92.0
DON_SVG_Y_BOT = 514.0


def project_don_lat_lon(lat: float, lon: float) -> tuple[float, float]:
    """Project WGS84 (lat, lon) onto the 540x548 Drenthe + Overijssel SVG stage."""
    x = DON_SVG_X0 + (lon - DON_LON_MIN) * DON_COS_PHI0 * DON_PX_PER_LAT
    y = DON_SVG_Y_BOT - (lat - DON_LAT_MIN) * DON_PX_PER_LAT
    return round(x, 1), round(y, 1)


def rings_to_don_svg_path(rings: list[list[list[float]]]) -> str:
    parts: list[str] = []
    for ring in rings:
        if not ring:
            continue
        pts = [project_don_lat_lon(pt[1], pt[0]) for pt in ring]
        cmd = f"M{pts[0][0]},{pts[0][1]} " + " ".join(f"L{x},{y}" for x, y in pts[1:]) + " Z"
        parts.append(cmd)
    return " ".join(parts)


EVENT_METADATA: dict[str, Any] = {
    "event_name": "PowerUp Drenthe — Netcongestie Hackathon 2026",
    "start_iso": "2026-11-12T10:00:00+01:00",
    "deadline_iso": "2026-11-13T16:00:00+01:00",
    "finale_iso": "2026-11-13T18:00:00+01:00",
    "duration_hours": 30,
    "format": "30-hour online hackathon + live TV studio broadcast (09:00 Thu 12 Nov – 21:00 Fri 13 Nov 2026)",
    "ip_policy": "100% Intellectual Property retained by participating teams (HackPack v0.8)",
    "total_cash_prizes_eur": 3250,
    "weighted_repo_coverage_pct": 68.4,
    "prizes": [
        {"id": "PRZ-01", "eur": 1000, "label_nl": "Overall Winnaar", "label_en": "Overall Winner"},
        {"id": "PRZ-02", "eur": 1000, "label_nl": "Beste Studententeam", "label_en": "Best Student Team"},
        {"id": "PRZ-03", "eur": 500, "label_nl": "Beste Design", "label_en": "Best Design"},
        {"id": "PRZ-04", "eur": 500, "label_nl": "Meeste Impact", "label_en": "Most Impactful"},
        {"id": "PRZ-05", "eur": 250, "label_nl": "Publieksprijs (Online Stemmen)", "label_en": "Public Audience Award"},
    ],
    "partners": [
        {"name": "Provincie Drenthe", "role": "Host Province & Track 3 + Track 4 Owner"},
        {"name": "TenneT TSO", "role": "National EHV/HV TSO & Track 2 Owner"},
        {"name": "Enexis Netbeheer", "role": "Regional DSO (Drenthe/Overijssel) & Track 5 Co-Owner"},
        {"name": "N.V. RENDO", "role": "Regional Enclave DSO (Zuid-Drenthe/Noord-Overijssel) & Track 5 Co-Owner"},
        {"name": "Netbeheer Nederland", "role": "National Grid Operators Association & Track 1 Owner"},
        {"name": "What The Hackathon", "role": "Hackathon Producer & Live Broadcast Studio"},
    ],
    "official_links": {
        "portal": "https://www.powerup-drenthe.nl/",
        "participants": "https://www.powerup-drenthe.nl/deelnemers",
        "hackpack_pdf": "https://www.powerup-drenthe.nl/deelnemers/deelnemers.pdf",
        "discord": "https://discord.gg/powerup-drenthe",
        "youtube": "https://www.youtube.com/@powerup-drenthe",
        "email": "mailto:info@powerup-drenthe.nl",
    },
}

JURY_CRITERIA: list[dict[str, str]] = [
    {
        "id": "JURY-01",
        "weight_label": "Pillar 1 / 3",
        "title_nl": "1. Specifiek Knelpunt & Probleemdefinitie",
        "title_en": "1. Specific Bottleneck Addressed",
        "title_ennl": "1. Specific Grid Bottleneck (Knelpunt)",
        "desc_nl": "Welk exact technisch, contractueel of ruimtelijk knelpunt in het elektriciteitsnet los je op en voor welke doelgroep?",
        "desc_en": "Which exact physical, contractual, or spatial electricity-grid bottleneck does your solution unlock, and for whom?",
        "desc_ennl": "Pinpoints the exact thermal N-1, GTV paper lock, voltage, or permitting knelpunt and affected stakeholder tier.",
    },
    {
        "id": "JURY-02",
        "weight_label": "Pillar 2 / 3",
        "title_nl": "2. Technologische & Organisatorische Uitwerking",
        "title_en": "2. Technical & Organizational Architecture",
        "title_ennl": "2. Tech, Data-Flow & Governance Architecture",
        "desc_nl": "Hoe zit de oplossing technisch en organisatorisch in elkaar (architectuur, datastromen, marktrollen, procesmodel)?",
        "desc_en": "How is the solution structured technically and organizationally (system architecture, data flows, governance/process model)?",
        "desc_ennl": "Concrete architecture, EDSN/GOPACS/EMS data flows, Energiewet 2026 compliance, and multi-actor governance model.",
    },
    {
        "id": "JURY-03",
        "weight_label": "Pillar 3 / 3",
        "title_nl": "3. Kwantitatieve Impact op het Net & Schaalbaarheid",
        "title_en": "3. Quantified Grid Impact & Scalability",
        "title_ennl": "3. Quantified MW/MWh Impact & Scalability",
        "desc_nl": "Hoeveel netruimte (MW/MWh), tijdwinst of maatschappelijke waarde levert het op, en hoe schaalbaar is het naar andere regio's?",
        "desc_en": "How much firm/flexible grid capacity (MW/MWh), lead-time reduction, or welfare gain does it deliver, and how does it scale nationally?",
        "desc_ennl": "Audited MW peak relief, €/kW cost-effectiveness, technician-hour efficiency, and replication across all 12 Dutch provinces.",
    },
]

CHALLENGE_TRACKS: list[dict[str, Any]] = [
    {
        "id": "TRK-01",
        "track_num": 1,
        "owner": "Netbeheer Nederland",
        "coverage_pct": 70,
        "readiness_tier": "STRONG_CORE",
        "title_nl": "Herontwerp het Nederlandse elektriciteitsnet",
        "title_en": "Redesign the Dutch Electricity Grid",
        "title_ennl": "Redesign the Dutch Electricity Grid (Herontwerp NL Net)",
        "prompt_nl": "Ontwerp vanaf een wit vel hoe het Nederlandse hoog- en middenspanningsnet eruit moet zien voor duurzame opwek, elektrificatie en regionale verschillen — inclusief een concreet transitiepad vanaf het huidige net.",
        "prompt_en": "Design from a clean sheet how the Dutch HV and MV electricity grid should look for renewable generation, electrification, and regional diversity—plus a concrete transition pathway from today's grid.",
        "prompt_ennl": "Clean-sheet redesign of the Dutch HV + MV (HS/MS) grid for decentralized Opwek, industrial/residential electrification, and regional diversity—plus a pragmatic brownfield transition path.",
        "covered_evidence_nl": "Volledige 5-laags netarchitectuur (380 kV t/m 0,4 kV), exacte Farivar-Low AC DistFlow solver (112,8% naar 67,5% kabelbelasting via netopeningen, -53,4% I2R-verliezen), vermogenselektronica (SST, MVDC, STATCOM), Energiewet 2026 en EDSN Allocatie 2.0 (15-min cSMA).",
        "covered_evidence_en": "Complete 5-tier topology (380 kV to 0.4 kV), exact Farivar-Low AC DistFlow solver (112.8% to 67.5% loading via tie-switch reconfiguration, -53.4% I2R losses), solid-state transformers (SST) & MVDC links, 2026 Energiewet, and EDSN Allocatie 2.0 15-min settlement.",
        "covered_evidence_ennl": "Full 5-tier topology (380 kV to 0.4 kV), exact Farivar-Low AC DistFlow solver (112.8% -> 67.5% loading via Netopeningen, -53.4% I2R losses), SST/MVDC power electronics, 2026 Energiewet, and EDSN Allocatie 2.0 (15-min cSMA).",
        "gap_delta_nl": "Voeg een expliciete 2050 'cellulaire AC/MVDC doelarchitectuur' toe met een 3-stappen migratiepad (2026-2030 Spitsstrook/DistFlow -> 2030-2040 hybride MVDC/energiehubs -> 2040-2050 autonome deelnetten).",
        "gap_delta_en": "Package an explicit 2050 cellular AC/MVDC target architecture paired with a 3-horizon brownfield migration blueprint (2026-2030 Spitsstrook/DistFlow -> 2030-2040 hybrid MVDC/hubs -> 2040-2050 cellular autonomy).",
        "gap_delta_ennl": "Synthesize a clean-sheet 2050 cellular AC/MVDC target grid diagram + 3-horizon brownfield migration blueprint (2026-2030 dynamic Netopeningen -> 2030-2040 hybrid MVDC/GTO rings -> 2040-2050 autonomous cells).",
        "criteria_scores": {"bottleneck": 90, "architecture": 75, "impact": 65},
        "repo_links": [
            {"label": "Tab 02: AC DistFlow Solver", "href": "../index.html?tab=tab-network"},
            {"label": "NL Energy Market & EDSN", "href": "energy_market_nl.html"},
            {"label": "Vol 05 PDF: Topology & DistFlow", "href": "../docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf"},
            {"label": "Vol 02 PDF: Market & EDSN", "href": "../docs/reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf"},
        ],
    },
    {
        "id": "TRK-02",
        "track_num": 2,
        "owner": "TenneT TSO",
        "coverage_pct": 92,
        "readiness_tier": "READY_NOW",
        "title_nl": "De regionale maatregelkaart van Nederland",
        "title_en": "The Regional Intervention Map of the Netherlands",
        "title_ennl": "Regional Intervention Map of NL (Regionale Maatregelkaart)",
        "prompt_nl": "Bouw een interactieve kaart die per regio inzichtelijk maakt welke maatregelen (netverzwaring, opslag, flexibiliteit, ruimtelijke keuzes) waar de grootste impact hebben.",
        "prompt_en": "Build an interactive regional map demonstrating which interventions (grid reinforcement, storage, flexibility, spatial planning choices) achieve the highest impact in each region.",
        "prompt_ennl": "Interactive regional map showing which intervention mix (netverzwaring, BESS storage, flexibility contracts, spatial siting) delivers the highest MW/€ impact per Dutch region.",
        "covered_evidence_nl": "Direct aanwezig! Officiele Kadaster/CBS 12-provinciekaart, alle 7 netbeheerders, 119 Enexis HS/MS-stations (MW-tekort & MWh-flex 2026/2030/2035), 20 industrieclusters, 33 gecatalogiseerde maatregelen en interactieve Top-5 MCDA-simulator.",
        "covered_evidence_en": "Turnkey ready in our suite: official Kadaster/CBS 12-province GIS map, all 7 DSOs/TSO, 119 Enexis HS/MS substations (2026-2035 MW deficit & MWh flex), 20 industrial clusters, 33 cataloged interventions, and Top-5 MCDA portfolio simulator.",
        "covered_evidence_ennl": "92% turnkey in our suite: official Kadaster/CBS 12-province GIS map, all 7 operators, 119 Enexis HS/MS stations (MW deficit & MWh flex '26-'35), 20 industrial clusters, 33 cataloged solutions, and Top-5 MCDA simulator.",
        "gap_delta_nl": "Koppel een directe 'Beste Maatregelmix per Regio-Archetype' aan elke provincie/station (bijv. Cable Pooling + E-boiler in landelijk Drenthe/Groningen vs. GTO + TDTR + BESS in Brainport/Zwolle).",
        "gap_delta_en": "Add a 1-click 'Recommended Regional Intervention Prescription' overlay auto-matching each province/station archetype (rural solar Opwek vs. urban/industrial Afname vs. voltage-locked FGU) to its highest-ROI measure mix.",
        "gap_delta_ennl": "Bind a 1-click 'Regional Measure Prescription' badge per station archetype (e.g., Curtailment + Cable Pooling in Drenthe Opwek zones vs. GTO + TDTR + BESS in Brainport/Zwolle Afname hubs).",
        "criteria_scores": {"bottleneck": 96, "architecture": 90, "impact": 92},
        "repo_links": [
            {"label": "Tab 01: 119-Station GIS Atlas", "href": "../index.html?tab=tab-map"},
            {"label": "Congestion & Top-5 Simulators", "href": "grid_congestion_nl.html"},
            {"label": "Cost & Scale Bento (€25B/yr)", "href": "congestion_scale_dashboard.html"},
            {"label": "Vol 03 PDF: Regional GIS Atlas", "href": "../docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf"},
        ],
    },
    {
        "id": "TRK-03",
        "track_num": 3,
        "owner": "Provincie Drenthe",
        "coverage_pct": 75,
        "readiness_tier": "STRONG_CORE",
        "title_nl": "Het bedrijventerrein van de toekomst",
        "title_en": "The Business Park of the Future",
        "title_ennl": "Business Park of the Future (Bedrijventerrein v/d Toekomst)",
        "prompt_nl": "Ontwerp een nieuw én bestaand Drents bedrijventerrein dat maximaal groeit en verduurzaamt binnen bestaande netcapaciteit, met energiesynergie tussen bedrijven en maatschappelijke waarde voor de omgeving.",
        "prompt_en": "Design both a greenfield and brownfield Drenthe business park maximizing growth and sustainability within existing grid GTV capacity, inter-company synergy, community value from surplus energy, and financial feasibility.",
        "prompt_ennl": "Greenfield + brownfield Drenthe bedrijventerrein maximizing growth within fixed GTV via inter-company synergy, surplus-energy community spillover, and technical/legal/financial feasibility.",
        "covered_evidence_nl": "3 geauditeerde Drentse clusters (EMMTEC Emmen, Midden-Drenthe Beilen/Wijster, ZW-Drenthe Buitenvaart Hoogeveen [RENDO enclave] / Meppel / Coevorden), bewezen GTO-cases (Pannenweg II: 14 bedrijven met 1.600 kW piek binnen 493 kW GTV; KBP Hapert; Hessenpoort CEURZ) en onze 3D Digital Twin.",
        "covered_evidence_en": "3 audited Drenthe industrial clusters (EMMTEC Emmen, Central Drenthe Beilen/Wijster, SW Drenthe Buitenvaart Hoogeveen [RENDO enclave] / Meppel / Coevorden), empirical GTO benchmarks (Pannenweg II: 14 firms running 1,600 kW inside 493 kW GTV; KBP Hapert; Hessenpoort CEURZ), and 3D Digital Twin.",
        "covered_evidence_ennl": "3 audited Drenthe clusters (EMMTEC Emmen, Beilen/Wijster, Buitenvaart Hoogeveen [RENDO enclave] / Meppel / Coevorden), real GTO proofs (Pannenweg II: 1,600 kW peak inside 493 kW GTV = 3.2x; Hessenpoort CEURZ), and 3D Twin.",
        "gap_delta_nl": "Werk een expliciete Drentse Greenfield vs. Brownfield blauwdruk uit (bijv. Buitenvaart Hoogeveen + warmtelevering restwarmte/zon-overschot aan aangrenzende woonwijk tegen energiearmoede + coöperatief GTO-stichtingsmodel).",
        "gap_delta_en": "Add a side-by-side Greenfield vs. Brownfield Drenthe park financial/legal template exporting midday PV & industrial waste heat to adjacent residential neighborhoods (social heat/EV charging).",
        "gap_delta_ennl": "Pair a Drenthe Brownfield (Buitenvaart Hoogeveen / EMMTEC) vs. Greenfield blueprint with a neighborhood heat/PV spillover loop and cooperative GTO SPV governance sheet.",
        "criteria_scores": {"bottleneck": 88, "architecture": 74, "impact": 72},
        "repo_links": [
            {"label": "3D Substation & Hub Twin", "href": "grid_congestion_3d.html"},
            {"label": "Tab 03: 20 Industrial Clusters", "href": "../index.html?tab=tab-contributors"},
            {"label": "Tab 06: GTO & Energy Hub Pilots", "href": "../index.html?tab=tab-solutions"},
            {"label": "Vol 06 PDF: Energy Hubs & GTO", "href": "../docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf"},
        ],
    },
    {
        "id": "TRK-04",
        "track_num": 4,
        "owner": "Provincie Drenthe",
        "coverage_pct": 20,
        "readiness_tier": "ECOLOGY_GAP",
        "title_nl": "Sneller bouwen met draagvlak én natuurwinst",
        "title_en": "Faster Grid Buildout with Public Support & Nature Gain",
        "title_ennl": "Faster Buildout with Draagvlak & Natuurwinst (Natura 2000)",
        "prompt_nl": "Hoe versnellen we de aanleg van netinfrastructuur (waar vergunningen en procedures nu 5 tot 7 jaar duren) op een manier die draagvlak creëert én de natuur versterkt — zelfs bij een kabeltracé door Natura 2000?",
        "prompt_en": "How can we accelerate physical grid construction (where permitting currently takes 5-7 years) while earning local community support and creating net-positive nature restoration—even across Natura 2000 corridors?",
        "prompt_ennl": "Accelerating grid buildout (cutting 5–7 yr permitting delays) while generating citizen draagvlak and net-positive biodiversity—e.g. ecological cable corridors across Drenthe Natura 2000.",
        "covered_evidence_nl": "Doorlooptijd-analyse (8-12 jaar totaal waarvan 5-7 jaar vergunningen/procedures vs. 2-3 jaar bouw), IBO-versnellingswaarde (€8B-€30B/jr welvaartswinst) en exacte PDOK RD-coördinaten van alle Drentse stations.",
        "covered_evidence_en": "Permitting timeline decomposition (8-12 yr total HV buildout: 5-7 yr permitting/spatial appeals vs. 2-3 yr physical construction), IBO fast-build macro value (€8B-€30B/yr), and exact PDOK RD coordinates of all Drenthe stations.",
        "covered_evidence_ennl": "Lead-time diagnosis (5–7 yr permitting vs. 2–3 yr build; €8B–€30B/yr IBO acceleration value) and exact PDOK RD coordinates of Drenthe HS/MS stations.",
        "gap_delta_nl": "Grootste kans voor nieuw onderzoek: integreer PDOK Natura 2000-kaartlagen in Drenthe (Dwingelderveld, Bargerveen, Drentsche Aa), emissieloze elektrische HDD-boorstraten (0,00 mol/ha/jr stikstof) en biodivers 'heide- & bijenlint' boven kabeltracés + burgerparticipatie.",
        "gap_delta_en": "Biggest greenfield gap: integrate PDOK Drenthe Natura 2000 polygons (Dwingelderveld, Bargerveen, Drentsche Aa), zero-nitrogen electric HDD drilling (AERIUS-exempt), biodiverse heather/pollinator cable-right-of-way strips, and citizen co-design.",
        "gap_delta_ennl": "Add PDOK Drenthe Natura 2000 layers (Dwingelderveld, Bargerveen, Drentsche Aa), zero-emission electric HDD trenching (AERIUS stikstof = 0), ecological heather/pollinator cable corridors, and citizen omgevingsparticipatie.",
        "criteria_scores": {"bottleneck": 45, "architecture": 15, "impact": 20},
        "repo_links": [
            {"label": "Starting Portal: 12-Prov Map", "href": "start.html"},
            {"label": "Vol 01 PDF: Permitting & Cliff", "href": "../docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.pdf"},
        ],
    },
    {
        "id": "TRK-05",
        "track_num": 5,
        "owner": "N.V. RENDO & Enexis Netbeheer",
        "coverage_pct": 85,
        "readiness_tier": "READY_NOW",
        "title_nl": "Het beslismodel voor slimme prioritering (DON-regio)",
        "title_en": "Smart Prioritization Decision Model (DON-Regio)",
        "title_ennl": "Smart Prioritization Beslismodel — DON-Regio (RENDO + Enexis)",
        "prompt_nl": "Ontwikkel voor de DON-regio (Drents Overijsselse Netversterking: Zuid-Drenthe & Noord-Overijssel) een beslismodel op wijk- en gemeenteniveau dat technische impact, kosten, uitvoerbaarheid (monteursschaarste) en maatschappelijke waarde weegt — met prioriteitenkaart, MKBA en fasering 2027-2035.",
        "prompt_en": "Develop a neighborhood- and municipality-level decision model for the DON-regio (South Drenthe & North Overijssel) weighing technical impact, cost, technician execution feasibility, and societal value—outputting a priority map, CBA, and 2027-2035 roadmap.",
        "prompt_ennl": "Wijk- & gemeente-level beslismodel for the DON-regio (Zuid-Drenthe & Noord-Overijssel: TenneT + Enexis + N.V. RENDO) combining technical MW impact, cost, monteurs scarcity & ACM societal value into a priority map, CBA & 2027–2035 roadmap.",
        "covered_evidence_nl": "85% gedekt — en hieronder LIVE gebouwd! Alle 12 Drentse + 9 Noord-Overijsselse HS/MS-stations (incl. N.V. RENDO net-op-net enclaves Hoogeveen & Steenwijk) uit Bijlage 10.2-10.6 zitten met exacte MW-tekorten, MWh-flex, IBN-jaren en ACM 2026 prioriteringskader in onze database.",
        "covered_evidence_en": "85% covered in data—and interactively closed right below on this page! All 12 Drenthe + 9 North-Overijssel HS/MS stations (including N.V. RENDO net-op-net enclaves at Hoogeveen & Steenwijk) are in our CSV with exact MW deficits, MWh flex, IBN years, and ACM 2026 societal tiers.",
        "covered_evidence_ennl": "85% in canonical CSVs + LIVE simulator built in Section 3 below! Covers all 21 DON-corridor stations (incl. N.V. RENDO enclaves Hoogeveen HGV & Steenwijk SW), exact IP2026 MW/MWh deficits, IBN years & ACM Cat 1–3 societal weights.",
        "gap_delta_nl": "Verfijn op CBS wijk-/buurtcode (WK/BU) met echte aantallen warmtepompen/laadpalen per RENDO/Enexis MS/LS-wijkstation om van 85% naar een 100% operationele DSO-cockpit te gaan.",
        "gap_delta_en": "Add granular CBS neighborhood (wijk/buurt) LV transformer loading & municipal Woondeal housing schedules per street feeder to take the live Section 3 DON simulator from 85% to 100% production DSO deployment.",
        "gap_delta_ennl": "Attach granular CBS wijk/buurt LV compactstation telemetry & municipal Woondeal schedules on top of the interactive Section 3 DON-Regio Beslismodel below.",
        "criteria_scores": {"bottleneck": 95, "architecture": 86, "impact": 88},
        "repo_links": [
            {"label": "Jump to Live DON Beslismodel ↓", "href": "#pu-sec-don"},
            {"label": "Tab 04: 119 Stations Register", "href": "../index.html?tab=tab-stations"},
            {"label": "Vol 03 PDF: Drenthe & Overijssel", "href": "../docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf"},
            {"label": "Stations CSV (IP2026 Matrix)", "href": "../data/enexis_hs_ms_stations_ip2026_matrix.csv"},
        ],
    },
]

# 10 Concrete Municipality / Wijk Work-Packages for the Track 5 DON-Regio Beslismodel (2027-2035)
DON_WORK_PACKAGES: list[dict[str, Any]] = [
    {
        "id": "DON-01",
        "municipality": "Hoogeveen (Buitenvaart & Krakeel)",
        "dso_zone": "N.V. RENDO + Enexis (Enclave HGV)",
        "station_codes": ["HGV"],
        "title_nl": "OS Riegmeer RENDO-Enclave GTO + Buitenvaart 12 MWh BESS & Wijk-Warmtepomp Sturing",
        "title_en": "OS Riegmeer RENDO-Enclave GTO + Buitenvaart 12 MWh BESS & District HP Dimming",
        "title_ennl": "Hoogeveen OS Riegmeer (RENDO Enclave) GTO + 12 MWh BESS & Krakeel Wijk Flex",
        "acm_category": "Cat 1 (Congestieverzachter) + Cat 3 (Woningbouw)",
        "mw_unlocked": 18.5,
        "homes_eq": 2400,
        "capex_eur_m": 8.4,
        "avoided_damage_eur_m": 31.2,
        "fte_months": 14,
        "earliest_year": 2027,
        "ibn_anchor": "HGV-i1 (2027) / NB-WT-i1 (2029)",
        "scores": {"tech": 88, "cost": 91, "exec": 89, "soc": 90},
    },
    {
        "id": "DON-02",
        "municipality": "Meppel (Nieuwveense Landen & Oevers)",
        "dso_zone": "Enexis + N.V. RENDO Warmte/Net",
        "station_codes": ["MP"],
        "title_nl": "Meppel Westerstouwe / Noord (NB-MPN-i1) Woningbouw-Buffer + Scania MCS TDTR",
        "title_en": "Meppel Westerstouwe / Noord (NB-MPN-i1) All-Electric Housing Buffer + E-Truck TDTR",
        "title_ennl": "Meppel Nieuwveense Landen (3,200 Homes) Thermal Buffer + Scania MCS TDTR",
        "acm_category": "Cat 2 (Zorg/Scholen) + Cat 3 (Woningbouw)",
        "mw_unlocked": 22.0,
        "homes_eq": 3200,
        "capex_eur_m": 11.2,
        "avoided_damage_eur_m": 38.5,
        "fte_months": 18,
        "earliest_year": 2027,
        "ibn_anchor": "MP-i1 (2027) / NB-MPN-i1 (2028)",
        "scores": {"tech": 92, "cost": 84, "exec": 82, "soc": 96},
    },
    {
        "id": "DON-03",
        "municipality": "Steenwijkerland (Steenwijk, Vollenhove & Zwartsluis)",
        "dso_zone": "N.V. RENDO + Enexis (Enclave SW)",
        "station_codes": ["SW", "VLH", "ZS"],
        "title_nl": "Steenwijk RENDO 100% Opwek-Slot Ontgrendeling: Cable Pooling + Groot Verlaat E-Boiler",
        "title_en": "Steenwijk RENDO 100% Feed-In Unlock: Cable Pooling + Groot Verlaat Power-to-Heat",
        "title_ennl": "Steenwijk (RENDO Enclave SW) Cable Pooling + Groot Verlaat Power-to-Heat",
        "acm_category": "Cat 2 (Zorg) + Cat 3 (Woningbouw)",
        "mw_unlocked": 11.4,
        "homes_eq": 1650,
        "capex_eur_m": 4.9,
        "avoided_damage_eur_m": 19.8,
        "fte_months": 9,
        "earliest_year": 2027,
        "ibn_anchor": "ZS-i1 (2029) / SW-i1 (2031) / VLH-i1 (2032)",
        "scores": {"tech": 74, "cost": 93, "exec": 94, "soc": 87},
    },
    {
        "id": "DON-04",
        "municipality": "Emmen (EMMTEC, Bargermeer & Veenoord)",
        "dso_zone": "Enexis + GETEC GDS + TenneT",
        "station_codes": ["VO", "EMW", "BGMR", "KZVZ"],
        "title_nl": "EMMTEC & Veenoord (VO-a 15,8 MW) Chemie-GTO + GZI Next Elektrolyser Opwek-Absorptie",
        "title_en": "EMMTEC & Veenoord (VO-a 15.8 MW) Chemical GTO + GZI Next Electrolyzer PV Absorption",
        "title_ennl": "EMMTEC Emmen & Veenoord (VO/EMW) Industrial GTO + GZI Next H2 Flex",
        "acm_category": "Cat 1 (Systeembijdrage / Elektrolyse)",
        "mw_unlocked": 28.0,
        "homes_eq": 1100,
        "capex_eur_m": 16.5,
        "avoided_damage_eur_m": 44.0,
        "fte_months": 22,
        "earliest_year": 2029,
        "ibn_anchor": "BGMR-i1 (2029) / VO-i1 & EMW-i1 (2030–2031)",
        "scores": {"tech": 95, "cost": 79, "exec": 74, "soc": 76},
    },
    {
        "id": "DON-05",
        "municipality": "Hardenberg & Dedemsvaart (Vechtdal)",
        "dso_zone": "Enexis Netbeheer (HDB & DDV)",
        "station_codes": ["HDB", "DDV"],
        "title_nl": "Hardenberg Haardijk Blokstroom (Wavin) + Dedemsvaart Glastuinbouw-WKK Wintersteun",
        "title_en": "Hardenberg Haardijk Blokstroom (Wavin) + Dedemsvaart CHP Dunkelflaute Dispatch",
        "title_ennl": "Hardenberg Blokstroom Shift + Dedemsvaart WKK Winter Dunkelflaute Support",
        "acm_category": "Cat 1 (Winterpiek) + Cat 3 (Woningbouw)",
        "mw_unlocked": 14.8,
        "homes_eq": 1850,
        "capex_eur_m": 6.8,
        "avoided_damage_eur_m": 25.4,
        "fte_months": 12,
        "earliest_year": 2028,
        "ibn_anchor": "HDB-i1 (2027) / DDV-i1 (2029) / NB-HDB-i1 (>2035)",
        "scores": {"tech": 82, "cost": 89, "exec": 88, "soc": 83},
    },
    {
        "id": "DON-06",
        "municipality": "Ommen (Ommen Dante MS-Ring)",
        "dso_zone": "Enexis Netbeheer (OMD)",
        "station_codes": ["OMD"],
        "title_nl": "Ommen Dante (20,8 MW tekort / 8.958 MWh flex) Dynamisch MS-Net Omzwaaien + Agro-BESS",
        "title_en": "Ommen Dante (20.8 MW deficit / 8,958 MWh flex) Dynamic AC DistFlow Tie-Switch + Agro-BESS",
        "title_ennl": "Ommen Dante (8,958 MWh Flex) Automated MS-Net Omzwaaien + Agro-BESS",
        "acm_category": "Cat 1 (Netverzwaring & Flex)",
        "mw_unlocked": 16.2,
        "homes_eq": 1900,
        "capex_eur_m": 4.2,
        "avoided_damage_eur_m": 27.6,
        "fte_months": 8,
        "earliest_year": 2027,
        "ibn_anchor": "OMD-i1 (2028)",
        "scores": {"tech": 86, "cost": 97, "exec": 95, "soc": 80},
    },
    {
        "id": "DON-07",
        "municipality": "Coevorden (Europark & Leeuwerikenveld)",
        "dso_zone": "Enexis + Cross-Border Rail Hub (CVD)",
        "station_codes": ["CVD"],
        "title_nl": "Overbrugging Coevorden >2035 IBN-Kloof: Thermische Stoomaccu (Solidus) + Groen-Gas WKK",
        "title_en": "Bridging Coevorden >2035 IBN Cliff: Thermal Steam Accumulator (Solidus) + Biogas Flex",
        "title_ennl": "Coevorden (>2035 IBN Cliff Bridge) Thermal Steam Battery + Biogas Flex",
        "acm_category": "Cat 1 + Cat 3 (Krimp-/Grensregio Leefbaarheid)",
        "mw_unlocked": 13.5,
        "homes_eq": 1250,
        "capex_eur_m": 7.6,
        "avoided_damage_eur_m": 22.1,
        "fte_months": 13,
        "earliest_year": 2029,
        "ibn_anchor": "NB-CVD-i1 (>2035 — critical 9-yr bridge)",
        "scores": {"tech": 79, "cost": 83, "exec": 84, "soc": 85},
    },
    {
        "id": "DON-08",
        "municipality": "Midden-Drenthe (Beilen & Wijster)",
        "dso_zone": "Enexis + TenneT 110/220 kV (BL / NB-WT-i1)",
        "station_codes": ["BL", "GLTK"],
        "title_nl": "Nieuw HS/MS-Station Wijster (NB-WT-i1) + Attero/FrieslandCampina MVR Warmte-Koppeling",
        "title_en": "New Wijster HS/MS Substation (NB-WT-i1) + Attero/FrieslandCampina MVR Coupling",
        "title_ennl": "Wijster (NB-WT-i1) Substation + Attero/FrieslandCampina Circular MVR Hub",
        "acm_category": "Cat 1 (Structurele Netverzwaring Noord-Zuid)",
        "mw_unlocked": 19.4,
        "homes_eq": 1500,
        "capex_eur_m": 12.8,
        "avoided_damage_eur_m": 30.8,
        "fte_months": 20,
        "earliest_year": 2029,
        "ibn_anchor": "GLTK-i1 (2029) / NB-WT-i1 (2029) / BL-i1 (2030)",
        "scores": {"tech": 89, "cost": 77, "exec": 72, "soc": 79},
    },
    {
        "id": "DON-09",
        "municipality": "Assen (Marsdijk, Zeyerveen & Kloosterveen III)",
        "dso_zone": "Enexis Netbeheer (MAK & ZYV)",
        "station_codes": ["MAK", "ZYV"],
        "title_nl": "Assen Acute Zorg & Defensie Prioriteit (ACM Cat 2) + Kloosterveen III Netbewust Laden",
        "title_en": "Assen Acute Care & Defence Priority (ACM Cat 2) + Kloosterveen III Smart EV Charging",
        "title_ennl": "Assen Acute Care/Security Priority (ACM Cat 2) + Kloosterveen III Smart EV",
        "acm_category": "Cat 2 (Acute Zorg & Veiligheid) + Cat 3 (Woningbouw)",
        "mw_unlocked": 17.0,
        "homes_eq": 2950,
        "capex_eur_m": 9.1,
        "avoided_damage_eur_m": 32.0,
        "fte_months": 15,
        "earliest_year": 2028,
        "ibn_anchor": "ZYV-i1 (Oct 2026) / MAK-i1 (2031) / NB-ASN-i1* (2035)",
        "scores": {"tech": 84, "cost": 85, "exec": 83, "soc": 98},
    },
    {
        "id": "DON-10",
        "municipality": "Zwolle (Hessenpoort CEURZ & Stadshagen)",
        "dso_zone": "Enexis + TenneT 380/110 kV (ZLH / ZLF / ZLW)",
        "station_codes": ["ZLH", "ZLF", "ZLW"],
        "title_nl": "Opschaling CEURZ Hessenpoort (20 MW BESS + H2-GO) & Nieuw Station Berkummerbroekweg",
        "title_en": "Scaling CEURZ Hessenpoort (20 MW BESS + H2-GO) & New Berkummerbroekweg Substation",
        "title_ennl": "Zwolle Hessenpoort CEURZ (20 MW BESS + H2-GO) & Berkummerbroekweg Spine",
        "acm_category": "Cat 1 + Cat 3 (NOVEX Grootschalige Woningbouw)",
        "mw_unlocked": 31.5,
        "homes_eq": 4100,
        "capex_eur_m": 18.4,
        "avoided_damage_eur_m": 54.6,
        "fte_months": 26,
        "earliest_year": 2030,
        "ibn_anchor": "ZLF-i2 (2029) / ZLH-i1 (2030) / NB-ZLB-i1 (2032)",
        "scores": {"tech": 97, "cost": 81, "exec": 68, "soc": 94},
    },
]

TIMETABLE_SLOTS: list[dict[str, Any]] = [
    {
        "id": "TT-01",
        "day": "THU",
        "date_label": "Do 12 nov 2026",
        "time": "09:00",
        "tag": "LIVESTREAM",
        "mandatory": False,
        "title_nl": "Pre-start-show (YouTube Livestream)",
        "title_en": "Pre-Start Studio Show (YouTube Live)",
        "detail_nl": "Warming-up vanuit de studio met partners Provincie Drenthe, TenneT, Enexis, RENDO en NBNL.",
        "detail_en": "Live studio warm-up featuring partners Provincie Drenthe, TenneT, Enexis, RENDO, and NBNL.",
    },
    {
        "id": "TT-02",
        "day": "THU",
        "date_label": "Do 12 nov 2026",
        "time": "10:00",
        "tag": "START 30H",
        "mandatory": True,
        "title_nl": "Officieel Startschot (30-uurs klok start)",
        "title_en": "Official Kickoff (30-Hour Sprint Clock Starts)",
        "detail_nl": "Officiële opening van de 30-uur durende online hackathon via YouTube & Discord.",
        "detail_en": "Official start of the 30-hour online hackathon sprint across YouTube and Discord.",
    },
    {
        "id": "TT-03",
        "day": "THU",
        "date_label": "Do 12 nov 2026",
        "time": "10:15",
        "tag": "VERPLICHT",
        "mandatory": True,
        "title_nl": "Uitleg door de Challenge-owners (per track)",
        "title_en": "Mandatory Challenge-Owner Briefing (per Track)",
        "detail_nl": "VERPLICHT in het videokanaal van jullie gekozen Challenge op Discord: directe Q&A met de opdrachtgever.",
        "detail_en": "MANDATORY inside your Track's Discord video channel: deep-dive scope & direct Q&A with Challenge-owner.",
    },
    {
        "id": "TT-04",
        "day": "THU",
        "date_label": "Do 12 nov 2026",
        "time": "11:30",
        "tag": "POWERBOOST",
        "mandatory": False,
        "title_nl": "Powerboost: Ideation",
        "title_en": "Powerboost Workshop: Ideation",
        "detail_nl": "Korte inspiratiesessie om snel van probleemdiagnose naar scherpe oplossingsrichting te komen.",
        "detail_en": "Rapid ideation methodology session to sharpen problem-solution fit before the afternoon pre-pitch.",
    },
    {
        "id": "TT-05",
        "day": "THU",
        "date_label": "Do 12 nov 2026",
        "time": "14:00",
        "tag": "VERPLICHT",
        "mandatory": True,
        "title_nl": "Pre-Pitches ('Versie 0.0001' — 5 min per team)",
        "title_en": "Mandatory Pre-Pitches ('Version 0.0001' — 5 min)",
        "detail_nl": "VERPLICHT feedbackmoment van 5 minuten bij Challenge-owner & experts om richting en data te valideren.",
        "detail_en": "MANDATORY 5-minute validation pitch with Challenge-owner and domain experts to verify direction early.",
    },
    {
        "id": "TT-06",
        "day": "THU",
        "date_label": "Do 12 nov 2026",
        "time": "16:00",
        "tag": "POWERBOOST",
        "mandatory": False,
        "title_nl": "Powerboost: AI bij een Hackathon",
        "title_en": "Powerboost Workshop: AI in a Hackathon",
        "detail_nl": "Praktische tips voor prototyping, simulaties en validatie met AI-tools binnen 30 uur.",
        "detail_en": "Practical workflows for rapid prototyping, simulation, and verification during a 30-hour sprint.",
    },
    {
        "id": "TT-07",
        "day": "THU",
        "date_label": "Do 12 nov 2026",
        "time": "17:00",
        "tag": "POWERBOOST",
        "mandatory": False,
        "title_nl": "Powerboost: Pitch-cursus",
        "title_en": "Powerboost Workshop: Winning 120s Pitch",
        "detail_nl": "Hoe structureer je knelpunt, architectuur en gekwantificeerde impact strak in maximaal 2 minuten?",
        "detail_en": "Structuring bottleneck, technical/governance architecture, and quantified impact inside a 120-second pitch.",
    },
    {
        "id": "TT-08",
        "day": "THU",
        "date_label": "Do 12 nov 2026",
        "time": "20:00",
        "tag": "GOLDEN TICKET",
        "mandatory": False,
        "title_nl": "De Grote Netcongestie Pubquiz (30 vragen)",
        "title_en": "Netcongestie Pubquiz (30 MCQs — Golden Ticket!)",
        "detail_nl": "30 meerkeuzevragen op snelheid én juistheid. De winnaar krijgt een GOLDEN TICKET rechtstreeks naar de Finale!",
        "detail_en": "30 multiple-choice questions on grid congestion & energy; winner earns a GOLDEN TICKET straight to the Finale!",
    },
    {
        "id": "TT-09",
        "day": "FRI",
        "date_label": "Vr 13 nov 2026",
        "time": "09:00",
        "tag": "DAGSTART",
        "mandatory": False,
        "title_nl": "Dag-start: 'Rondje langs de velden'",
        "title_en": "Day 2 Kickoff: 'Rondje langs de velden'",
        "detail_nl": "Ochtendupdate vanuit de studio met tussenstand bij de teams en laatste expert-slots op Discord.",
        "detail_en": "Morning studio check-in across participating teams and final Discord expert coaching windows.",
    },
    {
        "id": "TT-10",
        "day": "FRI",
        "date_label": "Vr 13 nov 2026",
        "time": "10:00",
        "tag": "POWERBOOST",
        "mandatory": False,
        "title_nl": "Powerboost: Video produceren (.MP4)",
        "title_en": "Powerboost: Producing Your 120s .MP4 Video",
        "detail_nl": "Montage, audio, schermopnames en rechtenvrije muziek voor een strakke inlevervideo vóór 16:00.",
        "detail_en": "Screen-capture, voiceover, pacing, and royalty-free music checklist ahead of the 16:00 upload cut-off.",
    },
    {
        "id": "TT-11",
        "day": "FRI",
        "date_label": "Vr 13 nov 2026",
        "time": "11:00",
        "tag": "POWERBOOST",
        "mandatory": False,
        "title_nl": "Powerboost: [Verdiepingssessie]",
        "title_en": "Powerboost: [Domain Deep-Dive Slot]",
        "detail_nl": "Extra inhoudelijke sessie vanuit de organisatie tijdens de laatste sprint-uren.",
        "detail_en": "Bonus thematic session hosted by partners during the final build hours.",
    },
    {
        "id": "TT-12",
        "day": "FRI",
        "date_label": "Vr 13 nov 2026",
        "time": "13:00",
        "tag": "STUDIO",
        "mandatory": False,
        "title_nl": "Live Studio Interviews met Teams & Experts",
        "title_en": "Live Studio Interviews with Teams & Experts",
        "detail_nl": "Laatste 3 uur op de klok; live schakelingen vanuit de uitzendstudio.",
        "detail_en": "Final 3 hours on the sprint clock; live check-ins from the broadcast studio.",
    },
    {
        "id": "TT-13",
        "day": "FRI",
        "date_label": "Vr 13 nov 2026",
        "time": "16:00",
        "tag": "DEADLINE",
        "mandatory": True,
        "title_nl": "HARDE DEADLINE: Upload max 2 min (.MP4) Pitchvideo",
        "title_en": "HARD DEADLINE: Upload Max 2-Min (120s) .MP4 Pitch",
        "detail_nl": "Upload via link in #algemeen op Discord (alleen rechtenvrije muziek!). Challenge-owners nomineren 2 teams per track (10 + Golden Ticket).",
        "detail_en": "Upload via Discord #algemeen link (royalty-free music only!). Challenge-owners nominate 2 teams per track (10 + Pubquiz Golden Ticket).",
    },
    {
        "id": "TT-14",
        "day": "FRI",
        "date_label": "Vr 13 nov 2026",
        "time": "18:00",
        "tag": "FINALE",
        "mandatory": True,
        "title_nl": "Start Live Finale (2 min video + 4 min Jury Q&A)",
        "title_en": "Grand Finale Live Show (2m Video + 4m Live Q&A)",
        "detail_nl": "Finalisten pitchen live via Microsoft Teams aan de 4-koppige studiojury (2 min video + 4 min scherpe Q&A).",
        "detail_en": "Finalists join live via Microsoft Teams before the 4-member studio jury (2m video + 4m live Q&A).",
    },
    {
        "id": "TT-15",
        "day": "FRI",
        "date_label": "Vr 13 nov 2026",
        "time": "20:00–21:00",
        "tag": "PRIJZEN",
        "mandatory": False,
        "title_nl": "Juryberaad, Online Publieksstemmen & Prijsuitreiking",
        "title_en": "Jury Deliberation, Public Vote & €3,250 Awards (21:00)",
        "detail_nl": "20:00 publieksstemming voor de Publieksprijs (€250); 21:00 bekendmaking van alle winnaars (€3.250 + vervolgtraject).",
        "detail_en": "20:00 online audience vote (€250 Publieksprijs); 21:00 official ceremony crowning €3,250 winners + partner follow-up.",
    },
]

BASELINE_RECONCILIATION: list[dict[str, str]] = [
    {
        "id": "REC-01",
        "metric_nl": "Regionale wachtrij grootverbruik Afname",
        "metric_en": "Regional DSO Large-User Demand Queue (Afname)",
        "hackpack_val": ">14.000 unieke aanvragen (~9.130 MW)",
        "repo_val": "15.106 DSO aanvragen (9,99 GW) in H1-2026; 11.128 GV-wachtenden incl. opwek bij Enexis",
        "reconciliation_nl": "HackPack p. 5 citeert de landelijke eind-2025/begin-2026 NBNL-stand (>14k / 9,13 GW); in H1-2026 groeide dit door naar 15.106 DSO-afnameverzoeken (9,99 GW).",
        "reconciliation_en": "HackPack p. 5 cites the end-2025/early-2026 NBNL snapshot (>14k / 9.13 GW); by H1-2026 NBNL recorded 15,106 regional DSO demand requests (9.99 GW).",
    },
    {
        "id": "REC-02",
        "metric_nl": "Regionale wachtrij grootverbruik Invoeding (Opwek)",
        "metric_en": "Regional DSO Feed-In Queue (Invoeding / Opwek)",
        "hackpack_val": ">8.500 unieke aanvragen (~4.590 MW)",
        "repo_val": "72,14% PC6 opwek-slot (98,6% bij Enexis); 75,98 GW bruto totaalwachtrij incl. TenneT HS/BESS",
        "reconciliation_nl": "Regionale DSO-wachtrij (>8.500 / 4,59 GW) komt bovenop tientallen GW's bij TenneT (samen 75,98 GW bruto, ~12-16 GW netto fysiek na ontdubbeling).",
        "reconciliation_en": "Regional DSO feed-in queue (>8,500 / 4.59 GW) sits alongside tens of GW queued directly on TenneT HV/EHV (75.98 GW gross combined; ~12-16 GW net physical).",
    },
    {
        "id": "REC-03",
        "metric_nl": "Jaarlijkse netinvesteringen & 2040 systeemopgave",
        "metric_en": "Annual Grid CapEx & 2040 System Investment",
        "hackpack_val": ">€8 miljard per jaar door netbeheerders",
        "repo_val": ">€8B–€9B/jr nu; €195B–€206B cumulatief t/m 2040 (IBO); >€22B Enexis IP 2026–2035",
        "reconciliation_nl": "100% consistent: de gezamenlijke DSO+TSO jaaruitgaven passeren >€8 mrd/jr en cumuleren volgens het IBO-rapport naar €195 mrd t/m 2040.",
        "reconciliation_en": "100% aligned: combined TenneT + DSO annual CapEx exceeds €8B/yr today and totals €195B cumulative to 2040 per the Dutch government IBO study.",
    },
    {
        "id": "REC-04",
        "metric_nl": "Doorlooptijd vergunningen & netuitbreiding",
        "metric_en": "Permitting vs. Physical Construction Lead Time",
        "hackpack_val": "5 tot 7 jaar aan procedures vóór de schop de grond in gaat",
        "repo_val": "8–12 jaar totale HS/MS doorlooptijd (5–7 jr ruimtelijk/stikstof/bezwaar + 2–3 jr bouw); 84% IBN >= 2030",
        "reconciliation_nl": "Verklaart direct Track 4 én de '2030 IBN-klif': ruimtelijke inpassing en Natura 2000/stikstof duren 2x zo lang als het fysieke bouwen zelf.",
        "reconciliation_en": "Directly explains Track 4 and the 2030 IBN cliff: spatial zoning, nitrogen (AERIUS), and appeals consume 5-7 years before 2-3 years of physical assembly.",
    },
    {
        "id": "REC-05",
        "metric_nl": "Maatschappelijke schade per MWh & per jaar",
        "metric_en": "Economic Welfare Loss (€/MWh & €B/yr)",
        "hackpack_val": "Ecorys: duizenden euro's welvaartsverlies per niet-geleverde MWh (IT, hightech, zakelijke dienstverlening)",
        "repo_val": "Ecorys/VNO-NCW: €1.400–€3.800/MWh gemitigeerd; BCG/TNO/NBNL: €10B–€40B/jr (~€25B/jr midden)",
        "reconciliation_nl": "Noem in elke pitch zowel de micro-eenheidswaarde van Ecorys (duizenden €/MWh gemiste toegevoegde waarde) als de macro-schade (€10-40 mrd/jr).",
        "reconciliation_en": "Cite both Ecorys's micro unit-welfare loss (thousands of €/MWh in high-tech/IT/services) and the €10B-€40B/yr national macro damage range.",
    },
    {
        "id": "REC-06",
        "metric_nl": "ACM Maatschappelijk Prioriteringskader (medio 2026)",
        "metric_en": "ACM Societal Prioritization Framework (Mid-2026)",
        "hackpack_val": "Van 'wie het eerst komt, wie het eerst maalt' naar voorrang voor acute zorg, veiligheid en basale woningbouw",
        "repo_val": "ACM Prioriteringskader 2026: Cat 1 Congestieverzachters, Cat 2 Veiligheid/Zorg/Scholen, Cat 3 Woningbouw",
        "reconciliation_nl": "Cruciaal fundament onder Track 5 (DON-beslismodel): na vernietiging van het 2024-besluit door het CBb treedt medio 2026 het herziene ACM-kader in werking.",
        "reconciliation_en": "Foundational legal pillar for Track 5: following the CBb annulment of the 2024 draft, ACM's revised mid-2026 framework prioritizes grid-relievers, acute care/security, and housing.",
    },
    {
        "id": "REC-07",
        "metric_nl": "DON-regio netbeheerders & net-op-net enclaves",
        "metric_en": "DON-Regio Operators & Net-op-Net Enclaves",
        "hackpack_val": "DON-regio (Zuid-Drenthe & Noord-Overijssel): samenwerking TenneT, Enexis en N.V. RENDO",
        "repo_val": "21 DON-corridor HS/MS-stations (12 Drenthe + 9 Noord-OV) incl. RENDO-enclaves Hoogeveen (HGV) & Steenwijk (SW)",
        "reconciliation_nl": "N.V. RENDO beheert ~42.000 elektriciteitsaansluitingen (58,7% afname-slot, 100% opwek-slot) als net-op-net enclave achter Enexis/TenneT Hoogeveen en Steenwijk.",
        "reconciliation_en": "N.V. RENDO operates ~42,000 electricity connections (58.7% demand lock, 100% feed-in lock) as a net-op-net enclave fed via Enexis/TenneT Hoogeveen and Steenwijk.",
    },
    {
        "id": "REC-08",
        "metric_nl": "Spookcapaciteit (GOTORK) vs. Fysieke N-1 Piek",
        "metric_en": "Paper GTV Hoarding (GOTORK) vs. Physical Peak",
        "hackpack_val": "Gecontracteerd vermogen (GTV) op papier volledig vergeven terwijl kabels gemiddeld deels onbenut zijn",
        "repo_val": "25%–45% gem. jaarbelasting vs. >100% piek; ACM GOTORK maakte al 2.986 MW onbenut GTV vrij",
        "reconciliation_nl": "GOTORK ('use-it-or-lose-it') en GTO-groepscontracten (zoals Pannenweg II: 3,2x benutting) lossen papieren schaarste direct op zonder graafwerk.",
        "reconciliation_en": "ACM GOTORK ('use-it-or-lose-it', 2,986 MW reclaimed) and GTO group contracts (3.2x GTV utilization at Pannenweg II) unlock paper scarcity without digging.",
    },
]

PUBQUIZ_QUESTIONS: list[dict[str, Any]] = [
    {
        "id": "PQ-01",
        "q_nl": "Welke 3 netbeheerders werken samen in de DON-regio (Drents Overijsselse Netversterking) uit Track 5?",
        "q_en": "Which 3 grid operators collaborate in the DON-regio (Drents Overijsselse Netversterking) featured in Track 5?",
        "options_nl": [
            "TenneT, Liander en Stedin",
            "TenneT, Enexis Netbeheer en N.V. RENDO",
            "Enexis, Coteq Netbeheer en Westland Infra",
            "Gasunie, TenneT en Liander",
        ],
        "options_en": [
            "TenneT, Liander, and Stedin",
            "TenneT, Enexis Netbeheer, and N.V. RENDO",
            "Enexis, Coteq Netbeheer, and Westland Infra",
            "Gasunie, TenneT, and Liander",
        ],
        "correct_idx": 1,
        "explain_nl": "DON staat voor Drents Overijsselse Netversterking: de gezamenlijke netaanpak van TSO TenneT en regionale DSO's Enexis en N.V. RENDO in Zuid-Drenthe en Noord-Overijssel.",
        "explain_en": "DON (Drents Overijsselse Netversterking) unites TSO TenneT with regional DSOs Enexis Netbeheer and N.V. RENDO across South Drenthe and North Overijssel.",
    },
    {
        "id": "PQ-02",
        "q_nl": "Hoeveel unieke regionale DSO-wachtrijverzoeken voor afname en invoeding noemt het officiële PowerUp HackPack (p. 5)?",
        "q_en": "How many unique regional DSO queue requests for demand (afname) and feed-in (invoeding) are cited in HackPack p. 5?",
        "options_nl": [
            ">14.000 afname (~9.130 MW) & >8.500 invoeding (~4.590 MW)",
            ">3.500 afname (~1.200 MW) & >2.000 invoeding (~900 MW)",
            ">50.000 afname (~25.000 MW) & >30.000 invoeding (~18.000 MW)",
            ">8.500 afname (~4.590 MW) & >14.000 invoeding (~9.130 MW)",
        ],
        "options_en": [
            ">14,000 demand (~9,130 MW) & >8,500 feed-in (~4,590 MW)",
            ">3,500 demand (~1,200 MW) & >2,000 feed-in (~900 MW)",
            ">50,000 demand (~25,000 MW) & >30,000 feed-in (~18,000 MW)",
            ">8,500 demand (~4,590 MW) & >14,000 feed-in (~9,130 MW)",
        ],
        "correct_idx": 0,
        "explain_nl": "HackPack p. 5 vermeldt >14.000 regionale afname-aanvragen (~9.130 MW) en >8.500 invoedingsaanvragen (~4.590 MW), exclusief tientallen GW's bij TenneT.",
        "explain_en": "HackPack p. 5 cites >14,000 regional DSO demand requests (~9,130 MW) and >8,500 feed-in requests (~4,590 MW), plus tens of GW directly at TenneT.",
    },
    {
        "id": "PQ-03",
        "q_nl": "Op welke twee Enexis/TenneT HS/MS-stations voedt N.V. RENDO zijn elektriciteitsnet als 'net-op-net enclave'?",
        "q_en": "Behind which two Enexis/TenneT HS/MS substations does N.V. RENDO operate as a 'net-op-net' electricity enclave?",
        "options_nl": [
            "Assen Marsdijk en Emmen Weerdinge",
            "Hoogeveen (OS Riegmeer) en Steenwijk",
            "Almelo Mosterdpot en Oldenzaal",
            "Zwolle Hessenweg en Kampen",
        ],
        "options_en": [
            "Assen Marsdijk and Emmen Weerdinge",
            "Hoogeveen (OS Riegmeer) and Steenwijk",
            "Almelo Mosterdpot and Oldenzaal",
            "Zwolle Hessenweg and Kampen",
        ],
        "correct_idx": 1,
        "explain_nl": "N.V. RENDO is gekoppeld als net-op-net enclave op station Hoogeveen (HGV, OS Riegmeer) en station Steenwijk (SW); Almelo/Goor/Oldenzaal zijn Coteq-enclaves.",
        "explain_en": "N.V. RENDO connects via net-op-net enclaves at Hoogeveen (HGV, OS Riegmeer) and Steenwijk (SW), whereas Almelo/Goor/Oldenzaal belong to Coteq Netbeheer.",
    },
    {
        "id": "PQ-04",
        "q_nl": "Hoe lang duren ruimtelijke & vergunningsprocedures bij grote netprojecten volgens het HackPack voordat de bouw start?",
        "q_en": "According to the HackPack, how long do spatial and permitting procedures take before physical grid construction starts?",
        "options_nl": [
            "6 tot 12 maanden",
            "1 tot 2 jaar",
            "5 tot 7 jaar",
            "15 tot 20 jaar",
        ],
        "options_en": [
            "6 to 12 months",
            "1 to 2 years",
            "5 to 7 years",
            "15 to 20 years",
        ],
        "correct_idx": 2,
        "explain_nl": "Procedures, grondverwerving, stikstof en bezwaren kosten nu 5 tot 7 jaar bovenop 2 tot 3 jaar fysieke bouwtijd (samen 8–12 jaar).",
        "explain_en": "Permitting, land acquisition, nitrogen rules, and appeals take 5 to 7 years ahead of 2 to 3 years of physical construction (8–12 years total).",
    },
    {
        "id": "PQ-05",
        "q_nl": "Wat betekent een tijdsduurgebonden transportrecht (TDTR / Blokstroom) op het regionale of landelijke net?",
        "q_en": "What does a Time-Bound Transport Right (TDTR / Blokstroom) guarantee under ACM code decisions?",
        "options_nl": [
            "100% vast transportrecht gedurende alle 8.760 uur per jaar zonder korting",
            "Transportcapaciteit gedurende minimaal 85% van de uren per jaar (buiten piekuren) met tariefkorting",
            "Alleen recht om zonnestroom terug te leveren tussen 11:00 en 15:00",
            "Vrijstelling van energiebelasting voor huishoudens",
        ],
        "options_en": [
            "100% firm capacity across all 8,760 hours/yr with zero tariff discount",
            "Firm transport during at least 85% of annual hours (curtailed only in peak windows) with tariff discount",
            "Solar export permission strictly between 11:00 and 15:00",
            "Residential energy-tax exemption",
        ],
        "correct_idx": 1,
        "explain_nl": "Onder ACM TDTR (TenneT >=85% uren/jr) en regionale Blokstroom benut een grootverbruiker de ruime dal- en nachturen met forse transporttariefkorting.",
        "explain_en": "Under ACM TDTR (>=85% of hours/yr) and DSO Blokstroom contracts, large users access abundant off-peak grid headroom in exchange for peak-window curtailment.",
    },
    {
        "id": "PQ-06",
        "q_nl": "Welke wet verving op 1 januari 2026 de Elektriciteitswet 1998 en Gaswet 2000 en verankert energiegemeenschappen & cable pooling?",
        "q_en": "Which unified Dutch statute replaced the Electricity Act 1998 and Gas Act 2000 on 1 January 2026?",
        "options_nl": [
            "De Splitsingswet 2.0",
            "De nieuwe Energiewet",
            "De Warmtewet 2026",
            "Het Klimaatakkoord Besluit",
        ],
        "options_en": [
            "The Unbundling Act 2.0 (Splitsingswet)",
            "The unified Dutch Energy Act (Energiewet)",
            "The Collective Heat Act (WcW)",
            "The National Climate Decree",
        ],
        "correct_idx": 1,
        "explain_nl": "Sinds 1 januari 2026 bundelt de nieuwe Energiewet elektriciteit en gas, verbreedt cable pooling (vanaf 100 kVA voor alle partijen) en faciliteert GTO's en 15-min data.",
        "explain_en": "Effective 1 January 2026, the unified Energiewet modernized Dutch grid law, expanding cable pooling (>=100 kVA), group GTO contracts, and 15-minute data sharing.",
    },
    {
        "id": "PQ-07",
        "q_nl": "Wat doet het platform GOPACS in de Nederlandse elektriciteitsmarkt?",
        "q_en": "What is the exact operational function of GOPACS in the Dutch electricity system?",
        "options_nl": [
            "Het keurt zonnepanelen voor consumenten",
            "Gezamenlijk congestiemanagement-platform van TSO/DSO's dat locatiegebonden intraday-biedingen matcht zonder onbalans",
            "Het berekent de jaarlijkse onroerendezaakbelasting van hoogspanningsmasten",
            "Het verdeelt SDE++-subsidies namens RVO",
        ],
        "options_en": [
            "Certifies residential rooftop solar inverters",
            "Joint TSO/DSO congestion-management platform matching locational intraday counter-bids while keeping 50 Hz balance neutral",
            "Calculates municipal property taxes on pylons",
            "Awards RVO SDE++ renewable subsidies",
        ],
        "correct_idx": 1,
        "explain_nl": "GOPACS koppelt een afregelbod in een congestiegebied aan een tegengesteld opregelbod elders in Nederland (IDCONS), zodat het lokale knelpunt verdwijnt én de 50 Hz balans behouden blijft.",
        "explain_en": "GOPACS pairs a downward flexibility bid inside a congested pocket with an equal upward bid outside the pocket (IDCONS), relieving local overload without disturbing national 50 Hz balance.",
    },
    {
        "id": "PQ-08",
        "q_nl": "Hoeveel onbenut 'spookvermogen' (GTV) maakten netbeheerders vrij via ACM's GOTORK ('use-it-or-lose-it') aanpak?",
        "q_en": "Roughly how much unused 'ghost GTV' paper capacity has been reclaimed via ACM's GOTORK ('use-it-or-lose-it') rules?",
        "options_nl": [
            "Circa 120 MW",
            "Circa 2.986 MW (~3 GW)",
            "Circa 45.000 MW",
            "0 MW (GOTORK is verboden)",
        ],
        "options_en": [
            "Roughly 120 MW",
            "Roughly 2,986 MW (~3 GW)",
            "Roughly 45,000 MW",
            "0 MW (GOTORK was prohibited)",
        ],
        "correct_idx": 1,
        "explain_nl": "Via GOTORK (Gebruik Op Tijd Of Raak Kwijt) is landelijk circa 2.986 MW aan langdurig onbenut gecontracteerd transportvermogen teruggehaald voor wachtende partijen.",
        "explain_en": "Through ACM's GOTORK ('use-it-or-lose-it') enforcement, Dutch grid operators reclaimed ~2,986 MW of hoarded paper GTV headroom for queued customers.",
    },
    {
        "id": "PQ-09",
        "q_nl": "Welke 3 maatschappelijke categorieën krijgen voorrang in het nieuwe ACM Prioriteringskader (medio 2026)?",
        "q_en": "Which 3 societal categories receive queue priority under ACM's mid-2026 Prioritization Framework?",
        "options_nl": [
            "Datacenters, cryptominers en snelladers langs snelwegen",
            "1) Congestieverzachters, 2) Veiligheid / acute zorg / onderwijs, 3) Basale woningbouw & warmtenetten",
            "Uitsluitend windparken op zee en kolencentrales",
            "Wie het hoogste aansluittarief biedt op een veiling",
        ],
        "options_en": [
            "Hyperscale data centers, crypto-mining, and highway chargers",
            "1) Congestion-relievers, 2) National security / acute healthcare / schools, 3) Essential housing & heat grids",
            "Exclusively offshore wind and thermal power plants",
            "Highest bidder in a commercial connection auction",
        ],
        "correct_idx": 1,
        "explain_nl": "Het ACM-kader vervangt puur 'wie het eerst komt, wie het eerst maalt' door 3 objectieve voorrangscategorieën: congestieverzachters, veiligheid/zorg/onderwijs en woningbouw.",
        "explain_en": "ACM's mid-2026 framework replaces pure first-come-first-served queuing with 3 priority tiers: congestion-relievers, security/healthcare/schools, and housing.",
    },
    {
        "id": "PQ-10",
        "q_nl": "Wat wint het beste team tijdens de PowerUp Drenthe Pubquiz op donderdagavond 12 november om 20:00?",
        "q_en": "What special prize does the winning team earn in the Thursday 20:00 PowerUp Drenthe Pubquiz?",
        "options_nl": [
            "Extra 6 uur inlevertijd op vrijdag",
            "Een Golden Ticket rechtstreeks naar de Live Finale op vrijdagavond!",
            "Vrijstelling van de Pre-Pitch",
            "Een eigen 110 kV transformator",
        ],
        "options_en": [
            "An extra 6 hours past Friday's upload deadline",
            "A Golden Ticket directly into Friday evening's Live Finale!",
            "Exemption from Thursday's Pre-Pitch",
            "A personal 110 kV power transformer",
        ],
        "correct_idx": 1,
        "explain_nl": "Naast de 2 genomineerden per track (10 teams) verdient de winnaar van de 30-vragen Pubquiz op donderdag 20:00 een directe finaleplaats (Golden Ticket)!",
        "explain_en": "Alongside the 2 Challenge-owner nominees per track (10 teams), Thursday's 30-question Pubquiz champion wins a direct Golden Ticket into Friday's Grand Finale!",
    },
]

POWERUP_CSS = r"""
/* ==========================================================================
   POWERUP DRENTHE 2026 MISSION CONTROL, 5-TRACK MATRIX & DON BESLISMODEL CSS
   ========================================================================== */
.pu-hero-card {
  position: relative;
  overflow: hidden;
  border-radius: 16px;
  padding: 28px 30px;
  background: var(--card);
  border: 1px solid var(--border);
  box-shadow: var(--shadow);
}
.pu-hero-ribbon {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4.5px;
  display: flex;
}
.pu-hero-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(0, 0.95fr);
  gap: 24px;
  align-items: stretch;
}
@media (max-width: 1024px) {
  .pu-hero-grid { grid-template-columns: 1fr; }
}
.pu-countdown-box {
  background: var(--subcard);
  border: 1px solid var(--border-strong);
  border-radius: 12px;
  padding: 16px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
}
.pu-clock-cells {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 8px;
}
.pu-clock-cell {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 8px 6px;
  text-align: center;
}
.pu-clock-num {
  font-size: 22px;
  font-weight: 800;
  font-variant-numeric: tabular-nums;
  line-height: 1.1;
  color: var(--blue-text);
}
.pu-clock-lbl {
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--muted);
  margin-top: 3px;
}
.pu-jury-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin-top: 16px;
}
@media (max-width: 880px) {
  .pu-jury-grid { grid-template-columns: 1fr; }
}

.pu-tracks-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.05fr) minmax(0, 1.15fr);
  gap: 18px;
  align-items: start;
}
@media (max-width: 1040px) {
  .pu-tracks-layout { grid-template-columns: 1fr; }
}
.pu-track-card {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 11px;
  padding: 13px 15px;
  cursor: pointer;
  text-align: left;
  width: 100%;
  transition: border-color 0.18s ease, background 0.18s ease, box-shadow 0.18s ease;
}
.pu-track-card:hover {
  border-color: var(--border-strong);
  background: var(--card-elev);
}
.pu-track-card.active {
  border-color: var(--blue);
  background: var(--card);
  box-shadow: 0 0 0 1px var(--blue), var(--shadow);
}
.pu-meter-rail {
  width: 100%;
  height: 8px;
  border-radius: 999px;
  background: var(--track);
  overflow: hidden;
  border: 1px solid var(--border);
}
.pu-meter-fill {
  height: 100%;
  border-radius: 999px;
  transition: width 0.35s cubic-bezier(0.22, 1, 0.36, 1);
}

.pu-don-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.02fr) minmax(0, 1.18fr);
  gap: 18px;
  align-items: start;
}
@media (max-width: 1080px) {
  .pu-don-layout { grid-template-columns: 1fr; }
}
.pu-map-stage {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 10px;
  position: relative;
}
.pu-don-prov {
  fill: var(--map-enexis-fill);
  stroke: var(--blue);
  stroke-width: 1.25;
  transition: fill-opacity 0.2s ease;
}
.pu-don-prov-ov {
  fill: var(--map-non-enexis);
  fill-opacity: 0.78;
  stroke: var(--border-strong);
  stroke-width: 1.15;
}
.pu-st-node {
  cursor: pointer;
  transition: transform 0.16s ease, opacity 0.18s ease;
}
.pu-st-node.dimmed {
  opacity: 0.22;
}
.pu-wp-row {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 10px 12px;
  transition: border-color 0.18s ease, background 0.18s ease;
}
.pu-wp-row:hover {
  border-color: var(--border-strong);
  background: var(--card-elev);
}
.pu-phase-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10px;
}
@media (max-width: 780px) {
  .pu-phase-grid { grid-template-columns: 1fr; }
}

.pu-tt-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 10px;
}
@media (max-width: 980px) {
  .pu-tt-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 640px) {
  .pu-tt-grid { grid-template-columns: 1fr; }
}
.pu-tt-card {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 11px 13px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 6px;
}
.pu-tt-card.is-mandatory {
  border-left: 3.5px solid var(--red);
}
.pu-tt-card.is-golden {
  border-left: 3.5px solid var(--amber);
}

.pu-quiz-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.95fr);
  gap: 18px;
  align-items: start;
}
@media (max-width: 1024px) {
  .pu-quiz-layout { grid-template-columns: 1fr; }
}
.pu-quiz-opt {
  display: flex;
  align-items: flex-start;
  gap: 9px;
  width: 100%;
  text-align: left;
  padding: 10px 12px;
  border-radius: 9px;
  border: 1px solid var(--border);
  background: var(--subcard);
  font-size: 12.5px;
  font-weight: 550;
  cursor: pointer;
  transition: border-color 0.16s ease, background 0.16s ease;
}
.pu-quiz-opt:hover {
  border-color: var(--blue);
  background: var(--card-elev);
}
.pu-quiz-opt.is-correct {
  border-color: var(--emerald);
  background: rgba(16, 185, 129, 0.14);
  color: var(--emerald-text);
  font-weight: 650;
}
.pu-quiz-opt.is-wrong {
  border-color: var(--red);
  background: rgba(239, 68, 68, 0.13);
  color: var(--red-text);
}
"""

POWERUP_UI_STRINGS: dict[str, dict[str, str]] = {
    "en-nl": {
        "puBrand": "PowerUp Drenthe '26",
        "puBrandSub": "• 5 Tracks & DON-Regio",
        "puBackAtlas": "← 10-Tab Grid Atlas",
        "puNavScale": "Cost & Scale Bento",
        "puNavCongestion": "Congestion & Top-5",
        "puNavMarket": "NL Energy Market",
        "puNav3d": "3D Twin",
        "puJump1": "1. Mission Control",
        "puJump2": "2. 5 Tracks & Coverage (68%)",
        "puJump3": "3. Live DON-Regio Beslismodel",
        "puJump4": "4. 30h Timetable",
        "puJump5": "5. HackPack & Pubquiz Trainer",
        "puKicker": "Official Participant Readiness & DON-Regio Decision Suite • 12 & 13 Nov 2026",
        "puHeroTitle": "PowerUp Drenthe Netcongestie Hackathon: 5-Track Research Coverage & Live DON-Regio Beslismodel",
        "puHeroLead": "Complete engineering alignment between the official PowerUp Drenthe HackPack (Versie 0.8 — Provincie Drenthe, TenneT, Enexis, N.V. RENDO & Netbeheer Nederland) and our audited Dutch Grid Congestion research suite. Inspect exact coverage across all 5 Challenge Tracks (up to 92% turnkey), explore the interactive Drenthe + Noord-Overijssel (DON-regio) enclave substation map & 2027–2035 prioritization simulator, track mandatory 30-hour sprint checkpoints, and rehearse for Thursday's Golden-Ticket Pubquiz.",
        "puSec2Kicker": "02 • Challenge Alignment & Gap-Closure Matrix (HackPack p. 9)",
        "puSec2Title": "How Much of PowerUp Drenthe Do We Already Cover? (5 Official Tracks)",
        "puSec3Kicker": "03 • Track 5 & Track 3 Live Decision Workbench (TenneT + Enexis + N.V. RENDO)",
        "puSec3Title": "Interactive DON-Regio Substation Map, Wijk/Gemeente Priority Ranker & 2027–2035 Roadmap",
        "puSec4Kicker": "04 • 30-Hour Sprint Choreography (Thu 12 Nov 09:00 – Fri 13 Nov 21:00)",
        "puSec4Title": "Official Timetable, Mandatory Checkpoints & 120-Second .MP4 Pitch Rules",
        "puSec5Kicker": "05 • Jury Fact Alignment (HackPack p. 5 vs. H1-2026 Census) & Golden-Ticket Trainer",
        "puSec5Title": "Baseline Stat Reconciliation & Interactive 10-Question Pubquiz Practice",
    },
    "nl": {
        "puBrand": "PowerUp Drenthe '26",
        "puBrandSub": "• 5 Tracks & DON-Regio",
        "puBackAtlas": "← 10-Tab Netatlas",
        "puNavScale": "Kosten & Schaal Bento",
        "puNavCongestion": "Congestie & Top-5",
        "puNavMarket": "NL Energiemarkt",
        "puNav3d": "3D Twin",
        "puJump1": "1. Missiecontrole",
        "puJump2": "2. 5 Tracks & Dekking (68%)",
        "puJump3": "3. Live DON-Regio Beslismodel",
        "puJump4": "4. 30u Tijdschema",
        "puJump5": "5. HackPack & Pubquiz Trainer",
        "puKicker": "Officiële Deelnemers-Readiness & DON-Regio Besliscockpit • 12 & 13 nov 2026",
        "puHeroTitle": "PowerUp Drenthe Netcongestie Hackathon: 5-Track Onderzoeksdekking & Live DON-Regio Beslismodel",
        "puHeroLead": "Volledige koppeling tussen het officiële PowerUp Drenthe HackPack (Versie 0.8 — Provincie Drenthe, TenneT, Enexis, N.V. RENDO & Netbeheer Nederland) en onze geauditeerde onderzoeks- en simulatiesuite. Bekijk per Challenge Track wat al kant-en-klaar in onze repo zit (tot 92%), bestuur het interactieve DON-regio (Zuid-Drenthe & Noord-Overijssel) prioriteringsmodel (2027–2035), bewaak alle verplichte 30-uurs deadlines en oefen voor het Golden Ticket bij de Pubquiz.",
        "puSec2Kicker": "02 • Challenge-Dekking & Gap-Analyse (HackPack p. 9)",
        "puSec2Title": "Welke PowerUp Drenthe Challenges Dekken We Al in Ons Onderzoek? (Alle 5 Tracks)",
        "puSec3Kicker": "03 • Track 5 & Track 3 Live Beslismodel (TenneT + Enexis + N.V. RENDO)",
        "puSec3Title": "Interactieve DON-Regio Stationskaart, Wijk/Gemeente Prioriteringsmodel & Fasering 2027–2035",
        "puSec4Kicker": "04 • 30-Uurs Hackathon Tijdschema (do 12 nov 09:00 – vr 13 nov 21:00)",
        "puSec4Title": "Officieel Programma, Verplichte Checkpoints & 120-Seconden .MP4 Eisen",
        "puSec5Kicker": "05 • Jury-Cijfervergelijking (HackPack p. 5 vs. H1-2026) & Golden-Ticket Trainer",
        "puSec5Title": "Bronreconciliatie & Interactieve 10-Vragen Netcongestie Pubquiz Trainer",
    },
    "en": {
        "puBrand": "PowerUp Drenthe '26",
        "puBrandSub": "• 5 Tracks & DON Region",
        "puBackAtlas": "← 10-Tab Grid Atlas",
        "puNavScale": "Cost & Scale Bento",
        "puNavCongestion": "Congestion & Top-5",
        "puNavMarket": "NL Energy Market",
        "puNav3d": "3D Twin",
        "puJump1": "1. Mission Control",
        "puJump2": "2. 5 Tracks & Coverage (68%)",
        "puJump3": "3. Live DON Decision Model",
        "puJump4": "4. 30h Timetable",
        "puJump5": "5. HackPack & Quiz Trainer",
        "puKicker": "Official Hackathon Readiness & Regional Prioritization Suite • 12 & 13 Nov 2026",
        "puHeroTitle": "PowerUp Drenthe Grid Congestion Hackathon: 5-Track Coverage Matrix & Live DON Decision Model",
        "puHeroLead": "End-to-end engineering alignment between the official PowerUp Drenthe HackPack (v0.8 — Province of Drenthe, TenneT, Enexis, N.V. RENDO & Netbeheer Nederland) and our audited Dutch Grid Congestion research suite. Inspect coverage across all 5 Challenge Tracks (up to 92% ready), run the live South-Drenthe & North-Overijssel (DON) substation & neighborhood prioritization simulator (2027–2035), track mandatory sprint milestones, and practice for Thursday's Golden-Ticket Pubquiz.",
        "puSec2Kicker": "02 • Challenge Coverage & Gap-Closure Matrix (HackPack p. 9)",
        "puSec2Title": "Which PowerUp Drenthe Challenges Are Already Covered in Our Research? (5 Tracks)",
        "puSec3Kicker": "03 • Track 5 & Track 3 Live Decision Workbench (TenneT + Enexis + N.V. RENDO)",
        "puSec3Title": "Interactive DON-Region Substation Map, Municipal Priority Ranker & 2027–2035 Roadmap",
        "puSec4Kicker": "04 • 30-Hour Sprint Timetable (Thu 12 Nov 09:00 – Fri 13 Nov 21:00)",
        "puSec4Title": "Official Schedule, Mandatory Briefings & 120-Second .MP4 Submission Rules",
        "puSec5Kicker": "05 • Jury Fact Alignment (HackPack p. 5 vs. H1-2026 Census) & Golden-Ticket Trainer",
        "puSec5Title": "Baseline Stat Reconciliation & Interactive 10-Question Pubquiz Practice",
    },
}


def build_powerup_drenthe_payload(base_dir: Path) -> tuple[dict[str, Any], dict[str, str]]:
    """Build the JSON-schema-validated PowerUp Drenthe dataset + pre-projected SVG layers."""
    stations_csv = base_dir / "data" / "enexis_hs_ms_stations_ip2026_matrix.csv"
    clusters_csv = base_dir / "data" / "enexis_grootverbruikers_industrial_clusters.csv"
    provinces_json = base_dir / "data" / "nl_provinces_pdok_cbs_2024.json"

    with stations_csv.open("r", encoding="utf-8") as f:
        st_rows = list(csv.DictReader(f))
    with clusters_csv.open("r", encoding="utf-8") as f:
        cl_rows = list(csv.DictReader(f))
    with provinces_json.open("r", encoding="utf-8") as f:
        prov_geo = json.load(f)["provinces"]

    don_stations: list[dict[str, Any]] = []
    for r in st_rows:
        if r["province"] not in ("Drenthe", "Overijssel"):
            continue
        code = r["bottleneck_id_afname"].split("-")[0]
        lat = float(r["lat_wgs84"])
        lon = float(r["lon_wgs84"])
        sx, sy = project_don_lat_lon(lat, lon)
        # Displace Zeyerveen slightly from Marsdijk Assen so both co-located switchyards are clickable
        if code == "ZYV":
            sx = round(sx - 9.0, 1)
            sy = round(sy + 6.0, 1)

        def26_a = float(r["deficit_1st_yr_km_afname_mw"]) if r["first_year_km_afname"] == "2026" else 0.0
        def26_o = float(r["deficit_1st_yr_km_opwek_mw"]) if r["first_year_km_opwek"] == "2026" else 0.0
        flex26 = int(r["flex_need_2026_afname_mwh"]) + int(r["flex_need_2026_opwek_mwh"])
        flex30 = int(r["flex_need_2030_afname_mwh"]) + int(r["flex_need_2030_opwek_mwh"])

        don_stations.append(
            {
                "station_name": r["station_name"],
                "province": r["province"],
                "voltage_kv": r["voltage_kv"],
                "code": code,
                "is_don_core": code in DON_CORE_STATION_CODES,
                "is_rendo_enclave": "N.V. RENDO" in r["planned_measure"],
                "is_coteq_enclave": "Coteq" in r["planned_measure"],
                "is_rendo_border": code in RENDO_BORDER_CODES,
                "deficit_1st_afname_mw": float(r["deficit_1st_yr_km_afname_mw"]),
                "deficit_2026_afname_mw": def26_a,
                "deficit_2035_afname_mw": float(r["deficit_2035_km_afname_mw"]),
                "deficit_2026_opwek_mw": def26_o,
                "deficit_2035_opwek_mw": float(r["deficit_2035_km_opwek_mw"]),
                "flex_2026_mwh": flex26,
                "flex_2030_mwh": flex30,
                "enexis_afname": r["enexis_scarcity_afname"],
                "enexis_opwek": r["enexis_scarcity_opwek"],
                "tennet_afname": r["tennet_scarcity_afname"],
                "tennet_opwek": r["tennet_scarcity_opwek"],
                "investment_ids": r["investment_ids"],
                "investment_status": r["investment_status"],
                "joint_ibn_year": r["joint_ibn_year"],
                "planned_measure": r["planned_measure"],
                "lat": lat,
                "lon": lon,
                "rd_x": float(r["rd_x_m"]),
                "rd_y": float(r["rd_y_m"]),
                "svg_x": sx,
                "svg_y": sy,
            }
        )

    don_clusters: list[dict[str, Any]] = []
    for c in cl_rows:
        if c["province"] not in ("Drenthe", "Overijssel"):
            continue
        lat = float(c["lat_wgs84"])
        lon = float(c["lon_wgs84"])
        cx, cy = project_don_lat_lon(lat, lon)
        don_clusters.append(
            {
                "name": c["cluster_or_park_name"],
                "province": c["province"],
                "municipality": c["municipality"],
                "facilities": c["key_industrial_facilities"],
                "exist_mw": float(c["existing_load_mw_est"]),
                "add_mw": float(c["electrification_add_mw_2030_2035"]),
                "domain": c["grid_operator_domain"],
                "stations": c["coupled_enexis_tennet_stations"],
                "lat": lat,
                "lon": lon,
                "svg_x": cx,
                "svg_y": cy,
            }
        )

    drenthe_path = rings_to_don_svg_path(prov_geo["Drenthe"])
    overijssel_path = rings_to_don_svg_path(prov_geo["Overijssel"])

    by_code = {s["code"]: s for s in don_stations}
    hv_corridors = [
        ("MAK", "BL"),
        ("BL", "HGV"),
        ("HGV", "MP"),
        ("MP", "ZLH"),
        ("SW", "MP"),
        ("SW", "VLH"),
        ("VLH", "ZS"),
        ("ZS", "ZLF"),
        ("ZLF", "ZLH"),
        ("ZLH", "ZLW"),
        ("GLTK", "EMW"),
        ("EMW", "BGMR"),
        ("BGMR", "KZVZ"),
        ("BGMR", "VO"),
        ("VO", "CVD"),
        ("HGV", "DDV"),
        ("DDV", "HDB"),
        ("CVD", "HDB"),
        ("HDB", "OMD"),
        ("OMD", "ZLH"),
    ]
    hv_lines_svg = "\n".join(
        f'<line x1="{by_code[a]["svg_x"]}" y1="{by_code[a]["svg_y"]}" '
        f'x2="{by_code[b]["svg_x"]}" y2="{by_code[b]["svg_y"]}" '
        f'stroke="var(--map-corridor)" stroke-width="1.35" stroke-dasharray="4,3" opacity="0.68" pointer-events="none" />'
        for a, b in hv_corridors
        if a in by_code and b in by_code
    )

    # Bounding polygon highlighting the DON-regio (Zuid-Drenthe & Noord-Overijssel collaboration envelope)
    don_envelope_pts = [
        project_don_lat_lon(52.93, 6.08),
        project_don_lat_lon(52.90, 7.05),
        project_don_lat_lon(52.62, 7.04),
        project_don_lat_lon(52.47, 6.66),
        project_don_lat_lon(52.46, 6.00),
        project_don_lat_lon(52.72, 5.88),
    ]
    don_env_str = " ".join(f"{x},{y}" for x, y in don_envelope_pts)

    payload: dict[str, Any] = {
        "dataset_id": "powerup_drenthe_hackathon_tracks",
        "version": "2.2.0",
        "reference_date": "2026-10-28",
        "event_metadata": EVENT_METADATA,
        "jury_criteria": JURY_CRITERIA,
        "challenge_tracks": CHALLENGE_TRACKS,
        "don_regio_stations": don_stations,
        "don_regio_clusters": don_clusters,
        "don_work_packages": DON_WORK_PACKAGES,
        "timetable": TIMETABLE_SLOTS,
        "baseline_reconciliation": BASELINE_RECONCILIATION,
        "pubquiz_questions": PUBQUIZ_QUESTIONS,
    }

    svg_layers = {
        "drenthe_path": drenthe_path,
        "overijssel_path": overijssel_path,
        "hv_lines_svg": hv_lines_svg,
        "don_envelope_points": don_env_str,
    }
    return payload, svg_layers
