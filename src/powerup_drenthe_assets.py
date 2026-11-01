"""
Evidence-qualified datasets, CSS tokens, DON-region context maps and localization
for the PowerUp Drenthe Netcongestie Hackathon (12 & 13 November 2026) Interactive Page
(`pages/powerup_drenthe.html` & `data/powerup_drenthe_hackathon_tracks.json`).

Sources:
  - Official Participant Hub: https://www.powerup-drenthe.nl/deelnemers
  - Participant PDF link (contents and version unverified): https://www.powerup-drenthe.nl/deelnemers/deelnemers.pdf
  - Official Main Portal: https://www.powerup-drenthe.nl/
  - Enexis Netbeheer Definitief Investeringsplan 2026-2035 (Bijlage 10.2-10.6)
  - N.V. RENDO & TenneT DON-regio (Drents Overijsselse Netversterking) filings
  - Kadaster / CBS Gebiedsindelingen 2024 WFS (EPSG:4326 / EPSG:28992)
  - ACM categories, 12 December 2025, section 3 categorieen (checked 2026-10-30):
    https://www.acm.nl/nl/publicaties/acm-voorrang-maatschappelijke-projecten-blijft-mogelijk-met-nieuw-prioriteringskader
  - RVO TDTR scope (checked 2026-10-30): https://www.rvo.nl/onderwerpen/netcongestie/flexibel-contract
  - GOPACS redispatch direction and insufficient-flexibility limit (checked 2026-10-30):
    https://www.gopacs.eu/en/glossary/redispatch/
  - Prior reconciled planning/national evidence: docs/fact-check/FINAL_REPORT.md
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


EVENT_METADATA: dict[str, Any] = {'event_name': 'PowerUp Drenthe — Netcongestie Hackathon 2026',
 'start_iso': None,
 'deadline_iso': None,
 'finale_iso': None,
 'duration_hours': 30,
 'evidence_status': 'public_event_basics_supported; detailed_rules_unverified',
 'evidence_notes': 'Official homepage: 12–13 November 2026, 30 hours online, five public tracks, EUR 3250 cash '
                   'prizes, team IP retention and existing teams of 3–5. Province announcement: one challenge per '
                   'team and public YouTube viewing. Clock times, owner mapping, formal rubric, submission format '
                   'and pre-existing-work/AI eligibility are not established by inspected sources. Source review: '
                   'docs/fact-check/hackathon/requirements.md.',
 'format': '30-hour online hackathon, 12-13 November 2026; detailed broadcast timetable requires confirmation',
 'ip_policy': 'The official FAQ says teams retain their solution IP. Eligibility of pre-existing code and AI use '
              'remains unverified.',
 'total_cash_prizes_eur': 3250,
 'weighted_repo_coverage_pct': None,
 'prizes': [{'id': 'PRZ-01', 'eur': 1000, 'label_nl': 'Overall Winnaar', 'label_en': 'Overall Winner'},
            {'id': 'PRZ-02', 'eur': 1000, 'label_nl': 'Beste Studententeam', 'label_en': 'Best Student Team'},
            {'id': 'PRZ-03', 'eur': 500, 'label_nl': 'Beste Design', 'label_en': 'Best Design'},
            {'id': 'PRZ-04', 'eur': 500, 'label_nl': 'Meeste Impact', 'label_en': 'Most Impactful'},
            {'id': 'PRZ-05',
             'eur': 250,
             'label_nl': 'Publieksprijs (Online Stemmen)',
             'label_en': 'Public Audience Award'}],
 'partners': [{'name': 'Provincie Drenthe',
               'role': 'Publicly named event partner; individual track ownership not confirmed'},
              {'name': 'TenneT TSO',
               'role': 'Publicly named event partner; individual track ownership not confirmed'},
              {'name': 'Enexis Netbeheer',
               'role': 'Publicly named event partner; individual track ownership not confirmed'},
              {'name': 'N.V. RENDO',
               'role': 'Publicly named event partner; individual track ownership not confirmed'},
              {'name': 'Netbeheer Nederland',
               'role': 'Publicly named event partner; individual track ownership not confirmed'}],
 'official_links': {'portal': 'https://www.powerup-drenthe.nl/',
                    'registration': 'https://www.powerup-drenthe.nl/aanmelden',
                    'province': 'https://www.provincie.drenthe.nl/drenthedichtbij/@156715/slimme-denkers-gezocht-strijd-vol/',
                    'email': 'mailto:info@powerup-drenthe.nl'}}

JURY_CRITERIA: list[dict[str, str]] = [{'id': 'JURY-01',
  'weight_label': 'Authored preparation question',
  'title_nl': '1. Specifiek Knelpunt & Probleemdefinitie',
  'title_en': '1. Specific Bottleneck Addressed',
  'title_ennl': '1. Specific Grid Bottleneck (Knelpunt)',
  'desc_nl': 'Wie gebruikt het prototype en welke concrete beslissing helpt het nemen?',
  'desc_en': 'Who uses the prototype, and which concrete decision does it help them make?',
  'desc_ennl': 'Who uses the prototype, and which concrete decision does it help them make?',
  'evidence_status': 'editorial_not_official_jury_rubric'},
 {'id': 'JURY-02',
  'weight_label': 'Authored preparation question',
  'title_nl': '2. Technologische & Organisatorische Uitwerking',
  'title_en': '2. Technical & Organizational Architecture',
  'title_ennl': '2. Tech, Data-Flow & Governance Architecture',
  'desc_nl': 'Toon gegevens, aannames, berekening en ontbrekende toestemming. Een prototype bewijst geen '
             'wettelijke naleving.',
  'desc_en': 'Show the data, assumptions, calculation and missing permissions. A prototype does not prove legal '
             'compliance.',
  'desc_ennl': 'Show the data, assumptions, calculation and missing permissions. A prototype does not prove legal '
               'compliance.',
  'evidence_status': 'editorial_not_official_jury_rubric'},
 {'id': 'JURY-03',
  'weight_label': 'Authored preparation question',
  'title_nl': '3. Kwantitatieve Impact op het Net & Schaalbaarheid',
  'title_en': '3. Quantified Grid Impact & Scalability',
  'title_ennl': '3. Quantified MW/MWh Impact & Scalability',
  'desc_nl': 'Laat zien wat de demonstratie reproduceerbaar oplevert en welke effecten nog niet zijn aangetoond.',
  'desc_en': 'Show what the demonstration reproducibly establishes and which real-world effects remain unproven.',
  'desc_ennl': 'Show what the demonstration reproducibly establishes and which real-world effects remain '
               'unproven.',
  'evidence_status': 'editorial_not_official_jury_rubric'}]

CHALLENGE_TRACKS: list[dict[str, Any]] = [{'id': 'TRK-01',
  'track_num': 1,
  'owner': 'Track owner not publicly confirmed',
  'coverage_pct': None,
  'readiness_tier': 'AUTHOR_INTERPRETATION',
  'title_nl': 'Toekomstig energiesysteem',
  'title_en': 'Future energy infrastructure',
  'title_ennl': 'Future energy infrastructure',
  'prompt_nl': 'Hoe kan toekomstige infrastructuur de Nederlandse energiebehoefte ondersteunen?',
  'prompt_en': 'How can future infrastructure support Dutch energy needs?',
  'prompt_ennl': 'How can future infrastructure support Dutch energy needs?',
  'covered_evidence_nl': 'Het repository bevat educatieve netwerk- en warmtescenario’s; geen ontwerp voor een '
                         'operationeel toekomstig net.',
  'covered_evidence_en': 'The repository provides educational network and heat scenarios, not an operational '
                         'future-grid design.',
  'covered_evidence_ennl': 'The repository provides educational network and heat scenarios, not an operational '
                           'future-grid design.',
  'gap_delta_nl': 'Voorgestelde toepassing, geen officiële detailopdracht. Kies één klein prototype, toon '
                  'ontbrekende gegevens en bevestig de briefing bij de organisator.',
  'gap_delta_en': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                  'missing inputs and confirm the challenge briefing with the organizer.',
  'gap_delta_ennl': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                    'missing inputs and confirm the challenge briefing with the organizer.',
  'criteria_scores': {'bottleneck': None, 'architecture': None, 'impact': None},
  'repo_links': [{'label': 'Tab 02: AC DistFlow Solver', 'href': '../index.html?tab=tab-network'},
                 {'label': 'NL Energy Market & EDSN', 'href': 'energy_market_nl.html'},
                 {'label': 'Vol 05 PDF: Topology & DistFlow',
                  'href': '../docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf'},
                 {'label': 'Vol 02 PDF: Market & EDSN',
                  'href': '../docs/reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf'}],
  'evidence_status': 'public_track_paraphrase; repository_application_authored'},
 {'id': 'TRK-02',
  'track_num': 2,
  'owner': 'Track owner not publicly confirmed',
  'coverage_pct': None,
  'readiness_tier': 'AUTHOR_INTERPRETATION',
  'title_nl': 'Regionale keuzes',
  'title_en': 'Regional choices',
  'title_ennl': 'Regional choices',
  'prompt_nl': 'Welke regionale keuzes hebben het meeste effect?',
  'prompt_en': 'Which regional choices have the greatest effect?',
  'prompt_ennl': 'Which regional choices have the greatest effect?',
  'covered_evidence_nl': '119 stationsrecords met gepubliceerde planningsgegevens zijn beschikbaar. De kaart is '
                         'geen volledig elektrisch netmodel.',
  'covered_evidence_en': 'Published planning fields for 119 station records are available. The map is not a '
                         'complete electrical network model.',
  'covered_evidence_ennl': 'Published planning fields for 119 station records are available. The map is not a '
                           'complete electrical network model.',
  'gap_delta_nl': 'Voorgestelde toepassing, geen officiële detailopdracht. Kies één klein prototype, toon '
                  'ontbrekende gegevens en bevestig de briefing bij de organisator.',
  'gap_delta_en': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                  'missing inputs and confirm the challenge briefing with the organizer.',
  'gap_delta_ennl': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                    'missing inputs and confirm the challenge briefing with the organizer.',
  'criteria_scores': {'bottleneck': None, 'architecture': None, 'impact': None},
  'repo_links': [{'label': 'Tab 01: 119-Station GIS Atlas', 'href': '../index.html?tab=tab-map'},
                 {'label': 'Congestion & Top-5 Simulators', 'href': 'grid_congestion_nl.html'},
                 {'label': 'Cost & Scale Bento (€25B/yr)', 'href': 'congestion_scale_dashboard.html'},
                 {'label': 'Vol 03 PDF: Regional GIS Atlas',
                  'href': '../docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf'}],
  'evidence_status': 'public_track_paraphrase; repository_application_authored'},
 {'id': 'TRK-03',
  'track_num': 3,
  'owner': 'Track owner not publicly confirmed',
  'coverage_pct': None,
  'readiness_tier': 'AUTHOR_INTERPRETATION',
  'title_nl': 'Economische groei binnen grenzen',
  'title_en': 'Economic development within limits',
  'title_ennl': 'Economic development within limits',
  'prompt_nl': 'Hoe is economische ontwikkeling mogelijk bij een beperkt energiesysteem?',
  'prompt_en': 'How can economic development proceed within a constrained energy system?',
  'prompt_ennl': 'How can economic development proceed within a constrained energy system?',
  'covered_evidence_nl': 'Bedrijfsbelastingen zijn eigen schattingen. Een demonstratie kan synthetische '
                         'uurprofielen gebruiken; een echte GTO vereist afzonderlijke afspraken.',
  'covered_evidence_en': 'Company loads are authored estimates. A demonstration can use synthetic hourly '
                         'profiles; a real GTO requires separate agreements.',
  'covered_evidence_ennl': 'Company loads are authored estimates. A demonstration can use synthetic hourly '
                           'profiles; a real GTO requires separate agreements.',
  'gap_delta_nl': 'Voorgestelde toepassing, geen officiële detailopdracht. Kies één klein prototype, toon '
                  'ontbrekende gegevens en bevestig de briefing bij de organisator.',
  'gap_delta_en': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                  'missing inputs and confirm the challenge briefing with the organizer.',
  'gap_delta_ennl': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                    'missing inputs and confirm the challenge briefing with the organizer.',
  'criteria_scores': {'bottleneck': None, 'architecture': None, 'impact': None},
  'repo_links': [{'label': '3D Substation & Hub Twin', 'href': 'grid_congestion_3d.html'},
                 {'label': 'Tab 03: 20 Industrial Clusters', 'href': '../index.html?tab=tab-contributors'},
                 {'label': 'Tab 06: GTO & Energy Hub Pilots', 'href': '../index.html?tab=tab-solutions'},
                 {'label': 'Vol 06 PDF: Energy Hubs & GTO',
                  'href': '../docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf'}],
  'evidence_status': 'public_track_paraphrase; repository_application_authored'},
 {'id': 'TRK-04',
  'track_num': 4,
  'owner': 'Track owner not publicly confirmed',
  'coverage_pct': None,
  'readiness_tier': 'AUTHOR_INTERPRETATION',
  'title_nl': 'Versnellen met mens en natuur',
  'title_en': 'Faster development with people and nature',
  'title_ennl': 'Faster development with people and nature',
  'prompt_nl': 'Hoe kan energie-infrastructuur sneller worden gerealiseerd met aandacht voor mens en natuur?',
  'prompt_en': 'How can energy infrastructure progress faster while considering people and nature?',
  'prompt_ennl': 'How can energy infrastructure progress faster while considering people and nature?',
  'covered_evidence_nl': 'Publieke kaartlagen kunnen varianten helpen vergelijken. Vergunningen, geluid, ecologie '
                         'en stikstof vereisen eigen gegevens en onderzoek.',
  'covered_evidence_en': 'Public map layers can help compare alternatives. Permitting, acoustics, ecology and '
                         'nitrogen require their own data and assessments.',
  'covered_evidence_ennl': 'Public map layers can help compare alternatives. Permitting, acoustics, ecology and '
                           'nitrogen require their own data and assessments.',
  'gap_delta_nl': 'Voorgestelde toepassing, geen officiële detailopdracht. Kies één klein prototype, toon '
                  'ontbrekende gegevens en bevestig de briefing bij de organisator.',
  'gap_delta_en': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                  'missing inputs and confirm the challenge briefing with the organizer.',
  'gap_delta_ennl': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                    'missing inputs and confirm the challenge briefing with the organizer.',
  'criteria_scores': {'bottleneck': None, 'architecture': None, 'impact': None},
  'repo_links': [{'label': 'Starting Portal: 12-Prov Map', 'href': 'start.html'},
                 {'label': 'Vol 01 PDF: Permitting & Cliff',
                  'href': '../docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.pdf'}],
  'evidence_status': 'public_track_paraphrase; repository_application_authored'},
 {'id': 'TRK-05',
  'track_num': 5,
  'owner': 'Track owner not publicly confirmed',
  'coverage_pct': None,
  'readiness_tier': 'AUTHOR_INTERPRETATION',
  'title_nl': 'Maatregelen prioriteren',
  'title_en': 'Prioritizing measures',
  'title_ennl': 'Prioritizing measures',
  'prompt_nl': 'Hoe kies je de maatregelen die als eerste aandacht verdienen?',
  'prompt_en': 'How do you choose which measures deserve attention first?',
  'prompt_ennl': 'How do you choose which measures deserve attention first?',
  'covered_evidence_nl': '43 stations in Drenthe en Overijssel dienen als context; 21 records vormen een eigen '
                         'DON-selectie. Werkpakketten en gewichten zijn illustratief.',
  'covered_evidence_en': '43 Drenthe and Overijssel stations provide context; 21 records form an authored DON '
                         'selection. Work packages and weights are illustrative.',
  'covered_evidence_ennl': '43 Drenthe and Overijssel stations provide context; 21 records form an authored DON '
                           'selection. Work packages and weights are illustrative.',
  'gap_delta_nl': 'Voorgestelde toepassing, geen officiële detailopdracht. Kies één klein prototype, toon '
                  'ontbrekende gegevens en bevestig de briefing bij de organisator.',
  'gap_delta_en': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                  'missing inputs and confirm the challenge briefing with the organizer.',
  'gap_delta_ennl': 'Suggested application, not an official detailed brief. Choose one small prototype, expose '
                    'missing inputs and confirm the challenge briefing with the organizer.',
  'criteria_scores': {'bottleneck': None, 'architecture': None, 'impact': None},
  'repo_links': [{'label': 'Jump to Live DON Beslismodel ↓', 'href': '#pu-sec-don'},
                 {'label': 'Tab 04: 119 Stations Register', 'href': '../index.html?tab=tab-stations'},
                 {'label': 'Vol 03 PDF: Drenthe & Overijssel',
                  'href': '../docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf'},
                 {'label': 'Stations CSV (IP2026 Matrix)',
                  'href': '../data/enexis_hs_ms_stations_ip2026_matrix.csv'}],
  'evidence_status': 'public_track_paraphrase; repository_application_authored'}]

# Ten authored geographic work-package scenarios; not announced projects or statutory priorities
DON_WORK_PACKAGES: list[dict[str, Any]] = [{'id': 'DON-01',
  'municipality': 'Hoogeveen (Buitenvaart & Krakeel)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['HGV'],
  'title_nl': 'Hoogeveen: illustratieve groepsprofielen en warmtevraag',
  'title_en': 'Hoogeveen: illustrative group profiles and heat demand',
  'title_ennl': 'Hoogeveen: illustrative group profiles and heat demand',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 18.5,
  'homes_eq': 2400,
  'capex_eur_m': 8.4,
  'avoided_damage_eur_m': 31.2,
  'fte_months': 14,
  'earliest_year': 2027,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 88, 'cost': 91, 'exec': 89, 'soc': 90},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'},
 {'id': 'DON-02',
  'municipality': 'Meppel (Nieuwveense Landen & Oevers)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['MP'],
  'title_nl': 'Meppel: illustratieve woning- en laadprofielen',
  'title_en': 'Meppel: illustrative housing and charging profiles',
  'title_ennl': 'Meppel: illustrative housing and charging profiles',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 22.0,
  'homes_eq': 3200,
  'capex_eur_m': 11.2,
  'avoided_damage_eur_m': 38.5,
  'fte_months': 18,
  'earliest_year': 2027,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 92, 'cost': 84, 'exec': 82, 'soc': 96},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'},
 {'id': 'DON-03',
  'municipality': 'Steenwijkerland (Steenwijk, Vollenhove & Zwartsluis)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['SW', 'VLH', 'ZS'],
  'title_nl': 'Steenwijkerland: illustratieve productie en warmtevraag',
  'title_en': 'Steenwijkerland: illustrative generation and heat demand',
  'title_ennl': 'Steenwijkerland: illustrative generation and heat demand',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 11.4,
  'homes_eq': 1650,
  'capex_eur_m': 4.9,
  'avoided_damage_eur_m': 19.8,
  'fte_months': 9,
  'earliest_year': 2027,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 74, 'cost': 93, 'exec': 94, 'soc': 87},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'},
 {'id': 'DON-04',
  'municipality': 'Emmen (EMMTEC, Bargermeer & Veenoord)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['VO', 'EMW', 'BGMR', 'KZVZ'],
  'title_nl': 'Emmen: illustratieve industriële flexibiliteitsopties',
  'title_en': 'Emmen: illustrative industrial flexibility options',
  'title_ennl': 'Emmen: illustrative industrial flexibility options',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 28.0,
  'homes_eq': 1100,
  'capex_eur_m': 16.5,
  'avoided_damage_eur_m': 44.0,
  'fte_months': 22,
  'earliest_year': 2029,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 95, 'cost': 79, 'exec': 74, 'soc': 76},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'},
 {'id': 'DON-05',
  'municipality': 'Hardenberg & Dedemsvaart (Vechtdal)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['HDB', 'DDV'],
  'title_nl': 'Hardenberg en Dedemsvaart: illustratieve winterprofielen',
  'title_en': 'Hardenberg and Dedemsvaart: illustrative winter profiles',
  'title_ennl': 'Hardenberg and Dedemsvaart: illustrative winter profiles',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 14.8,
  'homes_eq': 1850,
  'capex_eur_m': 6.8,
  'avoided_damage_eur_m': 25.4,
  'fte_months': 12,
  'earliest_year': 2028,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 82, 'cost': 89, 'exec': 88, 'soc': 83},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'},
 {'id': 'DON-06',
  'municipality': 'Ommen (Ommen Dante MS-Ring)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['OMD'],
  'title_nl': 'Ommen: illustratieve opslag- en netwerkvragen',
  'title_en': 'Ommen: illustrative storage and network questions',
  'title_ennl': 'Ommen: illustrative storage and network questions',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 16.2,
  'homes_eq': 1900,
  'capex_eur_m': 4.2,
  'avoided_damage_eur_m': 27.6,
  'fte_months': 8,
  'earliest_year': 2027,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 86, 'cost': 97, 'exec': 95, 'soc': 80},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'},
 {'id': 'DON-07',
  'municipality': 'Coevorden (Europark & Leeuwerikenveld)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['CVD'],
  'title_nl': 'Coevorden: illustratieve warmteopslag en reservebrandstof',
  'title_en': 'Coevorden: illustrative heat storage and backup fuel',
  'title_ennl': 'Coevorden: illustrative heat storage and backup fuel',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 13.5,
  'homes_eq': 1250,
  'capex_eur_m': 7.6,
  'avoided_damage_eur_m': 22.1,
  'fte_months': 13,
  'earliest_year': 2029,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 79, 'cost': 83, 'exec': 84, 'soc': 85},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'},
 {'id': 'DON-08',
  'municipality': 'Midden-Drenthe (Beilen & Wijster)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['BL', 'GLTK'],
  'title_nl': 'Midden-Drenthe: illustratieve warmte- en investeringsafweging',
  'title_en': 'Midden-Drenthe: illustrative heat and investment comparison',
  'title_ennl': 'Midden-Drenthe: illustrative heat and investment comparison',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 19.4,
  'homes_eq': 1500,
  'capex_eur_m': 12.8,
  'avoided_damage_eur_m': 30.8,
  'fte_months': 20,
  'earliest_year': 2029,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 89, 'cost': 77, 'exec': 72, 'soc': 79},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'},
 {'id': 'DON-09',
  'municipality': 'Assen (Marsdijk, Zeyerveen & Kloosterveen III)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['MAK', 'ZYV'],
  'title_nl': 'Assen: illustratieve vraagprofielen en maatschappelijke voorkeuren',
  'title_en': 'Assen: illustrative demand profiles and social preferences',
  'title_ennl': 'Assen: illustrative demand profiles and social preferences',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 17.0,
  'homes_eq': 2950,
  'capex_eur_m': 9.1,
  'avoided_damage_eur_m': 32.0,
  'fte_months': 15,
  'earliest_year': 2028,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 84, 'cost': 85, 'exec': 83, 'soc': 98},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'},
 {'id': 'DON-10',
  'municipality': 'Zwolle (Hessenpoort CEURZ & Stadshagen)',
  'dso_zone': 'Geographic scenario context; electrical boundary not validated',
  'station_codes': ['ZLH', 'ZLF', 'ZLW'],
  'title_nl': 'Zwolle: illustratieve flexibiliteit en investeringsafhankelijkheden',
  'title_en': 'Zwolle: illustrative flexibility and investment dependencies',
  'title_ennl': 'Zwolle: illustrative flexibility and investment dependencies',
  'acm_category': 'Unassessed; no statutory priority assigned',
  'mw_unlocked': 31.5,
  'homes_eq': 4100,
  'capex_eur_m': 18.4,
  'avoided_damage_eur_m': 54.6,
  'fte_months': 26,
  'earliest_year': 2030,
  'ibn_anchor': 'Consult station planning records separately; not a project commitment',
  'scores': {'tech': 97, 'cost': 81, 'exec': 68, 'soc': 94},
  'model_status': 'authored_proposal_not_validated',
  'evidence_note': 'All MW, home equivalents, costs, avoided damage, FTE, years and scores are authored '
                   'scenario inputs. Any benefit/cost ratio is arithmetic on these inputs, not a measured or '
                   'validated economic result. No operator approval, contract access, funding, physical '
                   'capacity gain or statutory priority is established.'}]

# Work-package numbers are authored inputs; no approval or realized effect is implied.

TIMETABLE_SLOTS: list[dict[str, Any]] = [{'id': 'TT-01',
  'day': 'THU',
  'date_label': '12 November 2026',
  'time': 'Confirm time / Tijd bevestigen',
  'tag': 'PUBLIC PHASE',
  'mandatory': False,
  'title_nl': 'Kick-off en challenge-uitleg',
  'title_en': 'Kick-off and challenge briefing',
  'detail_nl': 'De openbare site noemt een kick-off. Details volgen bij de start; bevestig tijd en verplichte '
               'momenten.',
  'detail_en': 'The public site describes a kick-off. Details arrive at the start; confirm the time and required '
               'attendance.',
  'evidence_status': 'phase_supported; clock_unverified'},
 {'id': 'TT-02',
  'day': 'BOTH',
  'date_label': '12–13 November 2026',
  'time': '30-hour event / 30-uurs evenement',
  'tag': 'PUBLIC PHASE',
  'mandatory': False,
  'title_nl': 'Ontwikkelen, feedback en iteratie',
  'title_en': 'Development, feedback and iteration',
  'detail_nl': 'Werk aan één challenge met begeleiding. Continu ingelogd blijven is volgens de FAQ niet nodig.',
  'detail_en': 'Work on one challenge with mentorship. The FAQ does not require continuous online attendance.',
  'evidence_status': 'supported'},
 {'id': 'TT-03',
  'day': 'FRI',
  'date_label': '13 November 2026',
  'time': 'Confirm time / Tijd bevestigen',
  'tag': 'PUBLIC PHASE',
  'mandatory': False,
  'title_nl': 'Presentaties en jury',
  'title_en': 'Presentations and jury',
  'detail_nl': 'De openbare site noemt pitches en beoordeling. Uploadtijd, videoduur, bestandsformaat en '
               'finaleregels zijn nog niet geverifieerd.',
  'detail_en': 'The public site describes pitches and evaluation. Upload deadline, video duration, file format '
               'and finalist rules remain unverified.',
  'evidence_status': 'phase_supported; submission_details_unverified'}]

# Preserve per-phase evidence status; detailed times and rules remain separately unverified.

BASELINE_RECONCILIATION: list[dict[str, Any]] = [{'id': 'REC-01',
  'metric_nl': 'Regional demand queue / Regionale afnamewachtrij',
  'metric_en': 'Regional demand queue / Regionale afnamewachtrij',
  'hackpack_val': 'Unverified participant-pack attribution',
  'repo_val': 'H1 2026: 15,498 regional requests / 9,986 MW requested',
  'reconciliation_nl': 'De oude vergelijking met het deelnemerspakket is niet geverifieerd. De algemene '
                       'factcheck ondersteunt de afzonderlijk gedateerde H1-2026 regionale afnamereeks; '
                       'aangevraagd MW is geen gelijktijdige fysieke belasting.',
  'reconciliation_en': 'The former participant-pack comparison is unverified. The general fact check supports '
                       'the separately dated H1-2026 regional demand series; requested MW is not simultaneous '
                       'physical loading.',
  'evidence_status': 'historical_pack_comparison_unverified; qualified_context_only'},
 {'id': 'REC-02',
  'metric_nl': 'Queue scope / Wachtrijafbakening',
  'metric_en': 'Queue scope / Wachtrijafbakening',
  'hackpack_val': 'Unverified participant-pack attribution',
  'repo_val': 'Keep regional and TenneT customer groups, direction and date separate',
  'reconciliation_nl': 'De historische pakketvergelijking is niet vastgesteld. PC6-snapshots zijn '
                       'ongeverifieerd en geen fysieke capaciteitsmeting. Een nationale netto-GW-uitkomst '
                       'volgt niet uit aggregaten.',
  'reconciliation_en': 'The historical pack comparison is not established. PC6 snapshots are unverified and '
                       'are not physical capacity measurements. Aggregates do not establish national net GW.',
  'evidence_status': 'historical_pack_comparison_unverified; qualified_context_only'},
 {'id': 'REC-03',
  'metric_nl': 'Enexis investment planning / Investeringsplanning',
  'metric_en': 'Enexis investment planning / Investeringsplanning',
  'hackpack_val': 'Unverified participant-pack attribution',
  'repo_val': 'IP2026 Table 4.1: EUR 7,370m required vs EUR 6,850m feasible for 2026–2028',
  'reconciliation_nl': 'De pakketverwijzing is niet geverifieerd. De gereconcilieerde planningsbedragen geven '
                       'ongeveer EUR 520 miljoen verschil over 2026–2028; dit zijn geen gerealiseerde uitgaven '
                       'of baten van deze demo.',
  'reconciliation_en': 'The pack attribution is unverified. Reconciled planning amounts give an approximately '
                       'EUR 520m gap over 2026–2028; these are not realized expenditure or benefits of this '
                       'demo.',
  'evidence_status': 'historical_pack_comparison_unverified; qualified_context_only'},
 {'id': 'REC-04',
  'metric_nl': 'Project timing / Projectdoorlooptijd',
  'metric_en': 'Project timing / Projectdoorlooptijd',
  'hackpack_val': 'Unverified participant-pack attribution',
  'repo_val': 'Use the relevant project planning record and its status',
  'reconciliation_nl': 'De vroegere vaste verdeling tussen vergunningen en bouw is niet onderbouwd voor deze '
                       'projecten. Een plandatum bewijst geen vaste vergunningsduur of tijdwinst door een '
                       'hackathonvoorstel.',
  'reconciliation_en': 'The former fixed permitting/construction split is not established for these projects. '
                       'A planning date proves neither a fixed permitting duration nor time saved by a '
                       'hackathon proposal.',
  'evidence_status': 'historical_pack_comparison_unverified; qualified_context_only'},
 {'id': 'REC-05',
  'metric_nl': 'Economic study scope / Economische studies',
  'metric_en': 'Economic study scope / Economische studies',
  'hackpack_val': 'Unverified participant-pack attribution',
  'repo_val': 'BCG 2024: conditional EUR 10–40bn/year opportunity; not measured annual loss',
  'reconciliation_nl': 'De vergelijking met het pakket is niet geverifieerd. BCG en Ecorys hanteren '
                       'verschillende scenario’s en definities; tel de uitkomsten niet op en ken nationale '
                       'bedragen niet zonder projectmodel aan een station toe.',
  'reconciliation_en': 'The pack comparison is unverified. BCG and Ecorys use different scenarios and '
                       'definitions; do not add their results or allocate national amounts to a station '
                       'without a project model.',
  'evidence_status': 'historical_pack_comparison_unverified; qualified_context_only'},
 {'id': 'REC-06',
  'metric_nl': 'Priority framework / Prioriteringskader',
  'metric_en': 'Priority framework / Prioriteringskader',
  'hackpack_val': 'Unverified participant-pack attribution',
  'repo_val': 'Category 1: congestion relief; 2: safety; 3: basic needs including education and housing',
  'reconciliation_nl': 'De pakketverwijzing en vroegere ingangsdatum zijn hier niet als bewijs gebruikt. '
                       'Onderwijs valt in categorie 3. Voorwaarden en aanvraagbeoordeling blijven nodig; het '
                       'kader autoriseert geen eigen wijk- of investeringsrangschikking.',
  'reconciliation_en': 'The pack attribution and former effective-date claim are not used as evidence here. '
                       'Education belongs in Category 3. Eligibility conditions and application assessment '
                       'still apply; the framework does not authorize an authored neighborhood or investment '
                       'ranking.',
  'evidence_status': 'historical_pack_comparison_unverified; qualified_context_only'},
 {'id': 'REC-07',
  'metric_nl': 'Authored DON selection / Eigen DON-selectie',
  'metric_en': 'Authored DON selection / Eigen DON-selectie',
  'hackpack_val': 'Unverified participant-pack attribution',
  'repo_val': '43 Drenthe/Overijssel context records; 21 selected core records (12 Drenthe + 9 Overijssel)',
  'reconciliation_nl': 'Dit is de selectie in deze repository, geen volledig elektrisch DON-netmodel. Ligging '
                       'bewijst geen feederverbinding, toegangsrecht of actuele beschikbare capaciteit. De '
                       'vroegere pakkettoeschrijving is onbevestigd.',
  'reconciliation_en': 'This is the repository selection, not a complete electrical DON network model. '
                       'Geography establishes no feeder connection, access right or currently available '
                       'capacity. The former pack attribution is unconfirmed.',
  'evidence_status': 'historical_pack_comparison_unverified; qualified_context_only'},
 {'id': 'REC-08',
  'metric_nl': 'GOTORK pilot / GOTORK-proef',
  'metric_en': 'GOTORK pilot / GOTORK-proef',
  'hackpack_val': 'Unverified participant-pack attribution',
  'repo_val': 'Enexis 2025: over 26 MW contractual reduction across six of fourteen approached customers',
  'reconciliation_nl': 'Het gerapporteerde proefresultaat staat los van de onbevestigde pakketvergelijking. '
                       'Een voorwaardelijke contractuele verlaging is geen gegarandeerde fysieke netwinst of '
                       'bewijs van capaciteit bij andere klanten.',
  'reconciliation_en': 'The reported pilot result is separate from the unconfirmed pack comparison. A '
                       'conditional contractual reduction is not guaranteed physical network gain or evidence '
                       'of capacity at other customers.',
  'evidence_status': 'historical_pack_comparison_unverified; qualified_context_only'}]

PUBQUIZ_QUESTIONS: list[dict[str, Any]] = [{'id': 'PQ-01',
  'q_nl': 'Welke drie elektriciteitsnetbeheerders noemt de openbare evenementsite als partners?',
  'q_en': 'Which three electricity network operators does the public event site name as partners?',
  'options_nl': ['TenneT, Liander en Stedin',
                 'TenneT, Enexis en RENDO',
                 'Enexis, Coteq en Westland Infra',
                 'Gasunie, TenneT en Liander'],
  'options_en': ['TenneT, Liander and Stedin',
                 'TenneT, Enexis and RENDO',
                 'Enexis, Coteq and Westland Infra',
                 'Gasunie, TenneT and Liander'],
  'correct_idx': 1,
  'explain_nl': 'De openbare partnerlijst noemt TenneT, Enexis en RENDO, naast Provincie Drenthe en Netbeheer '
                'Nederland. Dit bewijst geen specifieke trackeigenaar.',
  'explain_en': 'The public partner list names TenneT, Enexis and RENDO alongside the Province of Drenthe and '
                'Netbeheer Nederland. This does not establish a specific track owner.'},
 {'id': 'PQ-02',
  'q_nl': 'Welke regionale afnamewachtrij is voor H1 2026 in de factcheck bevestigd?',
  'q_en': 'Which regional demand queue was confirmed for H1 2026 in the fact check?',
  'options_nl': ['15.498 verzoeken / 9.986 MW',
                 '9.986 verzoeken / 15.498 MW',
                 '15.498 reeds aangesloten klanten',
                 '9.986 MW gemeten gelijktijdige belasting'],
  'options_en': ['15,498 requests / 9,986 MW',
                 '9,986 requests / 15,498 MW',
                 '15,498 customers already connected',
                 '9,986 MW measured simultaneous load'],
  'correct_idx': 0,
  'explain_nl': 'Dit zijn regionale afnameverzoeken en aangevraagd vermogen in H1 2026; geen gerealiseerde '
                'aansluitingen of gemeten gelijktijdige belasting. De bron is de algemene factcheck, niet een '
                'geverifieerde HackPack-pagina.',
  'explain_en': 'These are regional demand requests and requested capacity in H1 2026, not delivered '
                'connections or measured simultaneous load. The source is the general fact check, not a '
                'verified HackPack page.'},
 {'id': 'PQ-03',
  'q_nl': 'Wat betekenen de 21 kernrecords in de DON-kaart van deze repository?',
  'q_en': 'What do the 21 core records in this repository’s DON map mean?',
  'options_nl': ['Een compleet elektrisch netmodel',
                 'Een eigen selectie van 12 Drentse en 9 Overijsselse records',
                 '21 reeds goedgekeurde nieuwe stations',
                 '21 beschikbare aansluitingen'],
  'options_en': ['A complete electrical network model',
                 'An authored selection of 12 Drenthe and 9 Overijssel records',
                 '21 approved new substations',
                 '21 available connections'],
  'correct_idx': 1,
  'explain_nl': 'De kaart bevat 43 stationsrecords voor Drenthe en Overijssel als context. De 21 kernrecords '
                'zijn een eigen selectie en leggen geen feederverbindingen vast.',
  'explain_en': 'The map contains 43 Drenthe and Overijssel station records as context. The 21 core records '
                'are an authored selection and establish no feeder connectivity.'},
 {'id': 'PQ-04',
  'q_nl': 'Wat is nodig om vergunningsduur voor een specifiek netproject te onderbouwen?',
  'q_en': 'What is needed to substantiate permitting time for a specific grid project?',
  'options_nl': ['Altijd precies vijf jaar aannemen',
                 'Alleen de afstand tot een natuurgebied',
                 'Projectplanning, procedures, status en onzekerheden',
                 'Een mooiere kaart'],
  'options_en': ['Always assume exactly five years',
                 'Only the distance to a protected area',
                 'Project schedule, procedures, status and uncertainties',
                 'A better-looking map'],
  'correct_idx': 2,
  'explain_nl': 'Doorlooptijden zijn projectspecifiek. De demo bewijst geen vaste verdeling tussen '
                'vergunningen en bouw en geen gegarandeerde versnelling.',
  'explain_en': 'Lead times are project-specific. The demo proves no fixed permitting/construction split or '
                'guaranteed acceleration.'},
 {'id': 'PQ-05',
  'q_nl': 'Voor welk net geldt het TDTR-product met minimaal 85% transporturen?',
  'q_en': 'Which network does the TDTR product with at least 85% transport hours apply to?',
  'options_nl': ['Iedere huishoudelijke aansluiting',
                 'Het hoogspanningsnet van TenneT, onder contractvoorwaarden',
                 'Automatisch elk regionaal middenspanningsnet',
                 'Alleen een warmtenet'],
  'options_en': ['Every household connection',
                 'TenneT’s high-voltage network, subject to contract conditions',
                 'Automatically every regional medium-voltage network',
                 'Only a heat network'],
  'correct_idx': 1,
  'explain_nl': 'TDTR betreft TenneT-aangeslotenen; regionale tijdsblokproducten zijn anders. Minimaal 85% '
                'uren garandeert geen vaste nachtvensters, laadenergie of nieuw contract op een gekozen '
                'locatie.',
  'explain_en': 'TDTR concerns TenneT-connected customers; regional time-block products differ. At least 85% '
                'hours guarantees no fixed night windows, charging energy or new contract at a chosen '
                'location.'},
 {'id': 'PQ-06',
  'q_nl': 'Welke wet bundelt sinds 1 januari 2026 de Nederlandse elektriciteits- en gaswetgeving?',
  'q_en': 'Which statute unifies Dutch electricity and gas legislation from 1 January 2026?',
  'options_nl': ['De Splitsingswet 2.0', 'De Energiewet', 'De Warmtewet 2026', 'Het Klimaatakkoord Besluit'],
  'options_en': ['The Unbundling Act 2.0',
                 'The Energy Act (Energiewet)',
                 'The Heat Act 2026',
                 'The National Climate Decree'],
  'correct_idx': 1,
  'explain_nl': 'De Energiewet bundelt elektriciteit en gas. Dat maakt niet elk contractproduct, datatoegang '
                'of samenwerkingsproject automatisch beschikbaar of toegestaan.',
  'explain_en': 'The Energiewet unifies electricity and gas legislation. This does not make every contract '
                'product, data access or cooperation project automatically available or permissible.'},
 {'id': 'PQ-07',
  'q_nl': 'Wat doet GOPACS bij redispatch?',
  'q_en': 'What does GOPACS do in redispatch?',
  'options_nl': ['Consumentenomvormers certificeren',
                 'Geschikte tegengestelde biedingen binnen en buiten een congestiegebied combineren',
                 'Subsidies toekennen',
                 'Garanderen dat elk knelpunt verdwijnt'],
  'options_en': ['Certify consumer inverters',
                 'Combine suitable opposite bids inside and outside a congestion area',
                 'Award grants',
                 'Guarantee every bottleneck disappears'],
  'correct_idx': 1,
  'explain_nl': 'De gewenste richting hangt af van afname- of invoedingscongestie. Tegengestelde biedingen '
                'houden de redispatch energieneutraal; onvoldoende flexibiliteit kan andere maatregelen '
                'noodzakelijk maken.',
  'explain_en': 'The required direction depends on demand or feed-in congestion. Opposite bids keep redispatch '
                'energy-neutral; insufficient flexibility can require other measures.'},
 {'id': 'PQ-08',
  'q_nl': 'Hoeveel GTV werd bij zes klanten verlaagd in de Enexis GOTORK-pilot van 2025?',
  'q_en': 'How much GTV was reduced across six customers in the Enexis 2025 GOTORK pilot?',
  'options_nl': ['Circa 120 MW',
                 'Ruim 26 MW in Enexis-pilot 2025',
                 'Circa 45.000 MW',
                 '0 MW (GOTORK is verboden)'],
  'options_en': ['Roughly 120 MW',
                 'Over 26 MW in Enexis 2025 pilot',
                 'Roughly 45,000 MW',
                 '0 MW (GOTORK was prohibited)'],
  'correct_idx': 1,
  'explain_nl': 'Enexis verlaagde in de GOTORK-pilot 2025 bij zes van veertien benaderde klanten samen ruim 26 '
                'MW. Dit is een voorwaardelijke contractuele verlaging; geen gegarandeerde fysieke netwinst.',
  'explain_en': 'Enexis reduced GTV by over 26 MW across six of fourteen approached customers in its 2025 '
                'GOTORK pilot. This is a conditional contractual reduction, not guaranteed physical capacity '
                'gain.'},
 {'id': 'PQ-09',
  'q_nl': 'Waar valt onderwijs in het ACM-prioriteringskader?',
  'q_en': 'Where does education belong in the ACM prioritization framework?',
  'options_nl': ['Categorie 1: congestieverzachters',
                 'Categorie 2: veiligheid',
                 'Categorie 3: basisbehoeften',
                 'Automatisch buiten alle voorwaarden'],
  'options_en': ['Category 1: congestion relief',
                 'Category 2: safety',
                 'Category 3: basic needs',
                 'Automatically exempt from all conditions'],
  'correct_idx': 2,
  'explain_nl': 'Onderwijs valt onder basisbehoeften, categorie 3. Categorie 1 betreft congestieverzachters en '
                'categorie 2 veiligheid. Een aanvraag moet aan de voorwaarden voldoen; dit is geen '
                'automatische projectgoedkeuring.',
  'explain_en': 'Education falls under basic needs, Category 3. Category 1 concerns congestion relief and '
                'Category 2 safety. An application must satisfy conditions; this is no automatic project '
                'approval.'},
 {'id': 'PQ-10',
  'q_nl': 'Wat is de totale geldprijzenpot volgens de officiële PowerUp Drenthe-homepage?',
  'q_en': 'What total cash prize pool does the official PowerUp Drenthe homepage advertise?',
  'options_nl': ['€1.000', '€3.250', '€10.000', 'Geen geldprijzen'],
  'options_en': ['EUR 1,000', 'EUR 3,250', 'EUR 10,000', 'No cash prizes'],
  'correct_idx': 1,
  'explain_nl': 'De officiële homepage noemt €3.250 totaal: €1.000 overall, €1.000 studententeam, €500 design, '
                '€500 impact en €250 publieksprijs.',
  'explain_en': 'The official homepage lists EUR 3,250 total: EUR 1,000 overall, EUR 1,000 student team, EUR '
                '500 design, EUR 500 impact and EUR 250 audience prize.'}]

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

POWERUP_UI_STRINGS: dict[str, dict[str, str]] = {'en-nl': {'puBrand': "PowerUp Drenthe '26",
           'puBrandSub': '• 5 Tracks & DON-Regio',
           'puBackAtlas': '← 10-Tab Grid Atlas',
           'puNavScale': 'Cost & Scale Bento',
           'puNavCongestion': 'Congestion & Top-5',
           'puNavMarket': 'NL Energy Market',
           'puNav3d': '3D Twin',
           'puJump1': '1. Mission Control',
           'puJump2': '2. Public tracks & available inputs',
           'puJump3': '3. Live DON-Regio Beslismodel',
           'puJump4': '4. Public program overview',
           'puJump5': '5. Evidence & practice quiz',
           'puKicker': 'Independent event preparation • 12–13 November 2026',
           'puHeroTitle': 'PowerUp Drenthe: public tracks, evidence and illustrative planning',
           'puHeroLead': 'The public event has five broad tracks and a 30-hour online format. Detailed rules, '
                         'track owners and eligibility of pre-existing work remain unverified. Repository models '
                         'and suggested applications are authored demonstrations.',
           'puSec2Kicker': '02 • Public track paraphrases and suggested applications',
           'puSec2Title': 'Five tracks: available inputs and remaining questions',
           'puSec3Kicker': '03 • Authored planning demonstration',
           'puSec3Title': 'Station context and illustrative work-package comparison',
           'puSec4Kicker': '04 • Verified public phases; exact times unconfirmed',
           'puSec4Title': 'Program overview and details to confirm',
           'puSec5Kicker': '05 • Evidence comparison and optional practice',
           'puSec5Title': 'Source notes and grid-knowledge practice quiz'},
 'nl': {'puBrand': "PowerUp Drenthe '26",
        'puBrandSub': '• 5 Tracks & DON-Regio',
        'puBackAtlas': '← 10-Tab Netatlas',
        'puNavScale': 'Kosten & Schaal Bento',
        'puNavCongestion': 'Congestie & Top-5',
        'puNavMarket': 'NL Energiemarkt',
        'puNav3d': '3D Twin',
        'puJump1': '1. Missiecontrole',
        'puJump2': '2. Publieke tracks en invoer',
        'puJump3': '3. Live DON-Regio Beslismodel',
        'puJump4': '4. Publiek programma',
        'puJump5': '5. Bronnen en oefenquiz',
        'puKicker': 'Onafhankelijke voorbereiding • 12–13 november 2026',
        'puHeroTitle': 'PowerUp Drenthe: publieke tracks, bronnen en illustratieve planning',
        'puHeroLead': 'Het openbare evenement heeft vijf brede tracks en een online programma van 30 uur. '
                      'Detailregels, trackeigenaren en toelating van bestaand werk zijn nog niet geverifieerd. '
                      'Modellen en toepassingen zijn eigen demonstraties.',
        'puSec2Kicker': '02 • Publieke tracks in eigen woorden',
        'puSec2Title': 'Vijf tracks: beschikbare invoer en open vragen',
        'puSec3Kicker': '03 • Eigen planningsdemonstratie',
        'puSec3Title': 'Stationscontext en illustratieve werkpakketten',
        'puSec4Kicker': '04 • Publieke fasen; exacte tijden onbevestigd',
        'puSec4Title': 'Programmaoverzicht en te bevestigen details',
        'puSec5Kicker': '05 • Bronvergelijking en optionele oefening',
        'puSec5Title': 'Bronnotities en netkennisquiz'},
 'en': {'puBrand': "PowerUp Drenthe '26",
        'puBrandSub': '• 5 Tracks & DON Region',
        'puBackAtlas': '← 10-Tab Grid Atlas',
        'puNavScale': 'Cost & Scale Bento',
        'puNavCongestion': 'Congestion & Top-5',
        'puNavMarket': 'NL Energy Market',
        'puNav3d': '3D Twin',
        'puJump1': '1. Mission Control',
        'puJump2': '2. Public tracks & available inputs',
        'puJump3': '3. Illustrative DON comparison',
        'puJump4': '4. Public program overview',
        'puJump5': '5. Evidence & practice quiz',
        'puKicker': 'Independent event preparation • 12–13 November 2026',
        'puHeroTitle': 'PowerUp Drenthe: public tracks, evidence and illustrative planning',
        'puHeroLead': 'The public event has five broad tracks and a 30-hour online format. Detailed rules, track '
                      'owners and eligibility of pre-existing work remain unverified. Repository models and '
                      'suggested applications are authored demonstrations.',
        'puSec2Kicker': '02 • Public track paraphrases and suggested applications',
        'puSec2Title': 'Five tracks: available inputs and remaining questions',
        'puSec3Kicker': '03 • Authored planning demonstration',
        'puSec3Title': 'Station context and illustrative work-package comparison',
        'puSec4Kicker': '04 • Verified public phases; exact times unconfirmed',
        'puSec4Title': 'Program overview and details to confirm',
        'puSec5Kicker': '05 • Evidence comparison and optional practice',
        'puSec5Title': 'Source notes and grid-knowledge practice quiz'}}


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
                "model_status": "authored_industrial_load_scenario_not_validated",
                "evidence_note": "Existing/additional MW are authored cluster assumptions, not measured load, contracted rights or a validated coincident forecast; electrical coupling requires operator confirmation.",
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
    # Authored visual links only; these are not validated electrical corridors.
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

    # Authored geographic highlight; not an official boundary or electrical service area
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
