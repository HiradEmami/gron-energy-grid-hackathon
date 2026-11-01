"""
28-Entry Primary-Source Evidence Ledger (`CNG-01` .. `CNG-28`) & Dataset Builder
for `data/nl_grid_congestion_economics_and_solutions.json` (`v2.2.0`).

Claim-level evidence qualifications reviewed 2026-10-30; URL reachability is not validation.
"""

from __future__ import annotations

from typing import Any, Dict, List

from congestion_benchmarks_and_top5 import (
    INNOVATIVE_SOLUTIONS,
    INTERNATIONAL_BENCHMARKS,
    NL_TRIED_SCORECARD,
    TOP_5_RANKED_SOLUTIONS,
)
from congestion_economics_data import (
    ACTOR_LEVERS,
    AFFECTED_SECTORS,
    CONGESTION_DATASET_META,
    ECONOMIC_DAMAGE_CHANNELS,
    NATIONAL_KPIS,
    REGIONAL_DAMAGE_PROFILES,
)

CONGESTION_EVIDENCE_LEDGER = [{'id': 'CNG-01',
  'category': 'Physics & Queues',
  'date': '2026-10',
  'metric': 'Unverified PC6 snapshot aggregation',
  'claim': 'The repository reports 93.96% demand and 72.14% feed-in scarcity in a historical PC6 aggregation. The '
           'exact snapshot has not been independently reproduced; the map concerns new or heavier large-user '
           'connections, not existing electricity service.',
  'claim_nl': 'De repository vermeldt 93,96% afname- en 72,14% invoedingsschaarste uit een historische PC6-bewerking. '
              'De exacte momentopname is niet onafhankelijk gereproduceerd; de kaart betreft nieuwe of zwaardere '
              'grootverbruikaansluitingen, niet de bestaande stroomlevering.',
  'source_title': 'Netbeheer Nederland — Capaciteitskaart Brondata (PC6 & TenneT)',
  'url': 'https://capaciteitskaart.netbeheernederland.nl/info/faq/',
  'evidence_status': 'ambiguous',
  'evidence_note': 'Raw inputs, retrieval date, join rules and hashes are required. Map colours are indicative; red '
                   'does not exclude every possible connection.'},
 {'id': 'CNG-02',
  'category': 'Physics & Queues',
  'date': '2026-10',
  'metric': 'H1 2026 queues by operator and direction',
  'claim': 'LAN reports H1 2026 regional demand queues of 15,498 requests and 9,986 MW, plus TenneT demand 34.2 GW and '
           'feed-in 26.1 GW. Gross request capacity is not a coincident physical deficit; no verified 12–16 GW net '
           'backlog is available.',
  'claim_nl': 'LAN rapporteert voor H1 2026 bij regionale netbeheerders 15.498 afnameverzoeken en 9.986 MW, plus bij '
              'TenneT 34,2 GW afname en 26,1 GW invoeding. Aangevraagd vermogen is geen gelijktijdig fysiek tekort; '
              'een nettoachterstand van 12–16 GW is niet vastgesteld.',
  'source_title': 'RVO / LAN — Voortgangsrapportage & Stand van de Uitvoering 2026',
  'url': 'https://www.tweedekamer.nl/downloads/document?id=2026D48719',
  'evidence_status': 'partially_supported',
  'evidence_note': 'LAN October 2026 pp21–23. NBNL FAQ says TenneT and regional queues do not overlap; battery system '
                   'need does not establish duplicate requests.'},
 {'id': 'CNG-03',
  'category': 'Physics & Queues',
  'date': '2026-04',
  'metric': 'Enexis investment-plan aggregation',
  'claim': 'Independent reconciliation against the official IP 2026 appendices reproduces 1,252.6 MW non-coincident '
           'demand deficit and 596,385 MWh theoretical flexibility for 2026. Flexibility already accounts for planned '
           'investments and is not necessarily procurable. The source has 118 scarcity entries; the local 119th '
           'inherits Vierverlaten 10 status.',
  'claim_nl': 'Onafhankelijke vergelijking met IP 2026 bevestigt 1.252,6 MW niet-gelijktijdig afnametekort en 596.385 '
              'MWh theoretische flexibiliteit in 2026. Investeringen zijn meegenomen; realiseerbaarheid is niet '
              'gegarandeerd. De bron telt 118 schaarsterecords; het lokale 119e erft de status van Vierverlaten 10.',
  'source_title': 'Enexis Netbeheer — Definitief Investeringsplan 2026–2035',
  'url': 'https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf',
  'evidence_status': 'supported_with_scope',
  'evidence_note': 'Official PDF: 714 capacity fields, 714 flexibility fields and 472 scarcity fields reconciled; see '
                   'engineering evidence. These are planning scenarios, not live telemetry.'},
 {'id': 'CNG-04',
  'category': 'Physics & Queues',
  'date': '2026-10',
  'metric': 'Equivalent full-load duration classification',
  'claim': 'The repository classifies 12 demand records above 400 equivalent full-load hours and attributes 78.79% of '
           'modeled deficit energy to them. MWh divided by peak MW does not establish chronological congestion '
           'duration or a universal flexibility ceiling.',
  'claim_nl': 'De repository classificeert 12 afnamerecords boven 400 equivalente vollasturen en kent daaraan 78,79% '
              'van de gemodelleerde tekortenergie toe. MWh gedeeld door piek-MW bepaalt niet de werkelijke '
              'congestieduur of een algemene flexibiliteitsgrens.',
  'source_title': 'Enexis Netbeheer — Ons Investeringsplan & Knelpuntenanalyse',
  'url': 'https://www.enexis.nl/over-ons/wie-zijn-wij/ons-investeringsplan',
  'evidence_status': 'derived_with_scope',
  'evidence_note': 'Selection: first demand-deficit year 2026, positive MW and positive 2026 demand MWh. Groups '
                   '18/36/12; upper band 461,891/586,180 MWh = 78.797%. Different investment assumptions prevent '
                   'interpreting this ratio as event duration.'},
 {'id': 'CNG-05',
  'category': 'Physics & Queues',
  'date': '2026-07',
  'metric': 'July 2026 connection pause in part of Utrecht',
  'claim': 'Stedin describes a pause from 1 July 2026 for new or heavier connections in part of Utrecht. The cited '
           'public information does not establish a specific FIDVR mechanism or a 99.3% regional postcode statistic.',
  'claim_nl': 'Stedin beschrijft vanaf 1 juli 2026 een pauze voor nieuwe of zwaardere aansluitingen in een deel van '
              'Utrecht. De openbare bron onderbouwt geen specifiek FIDVR-mechanisme of een regionale PC6-statistiek '
              'van 99,3%.',
  'source_title': 'Stedin — Hoogspanningsstation Utrecht-Haarrijn',
  'url': 'https://www.stedin.net/over-stedin/wat-doet-stedin/projecten-in-uw-regio/elektriciteitsstation-utrecht-haarrijn',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Scope is part of Utrecht; engineering-cause and postcode claims need separate evidence.'},
 {'id': 'CNG-06',
  'category': 'Physics & Queues',
  'date': '2026-04',
  'metric': '1,218,375 plug-in passenger cars, 1 Jan 2026',
  'claim': 'CBS records 694,602 fully electric, 523,773 plug-in hybrid and 804,962 non-plug hybrid passenger cars on 1 '
           'January 2026. Only the first two categories contribute to the 1,218,375 plug-in-car population; PV and '
           'heat-pump statistics require separate reference periods and definitions.',
  'claim_nl': 'CBS telt op 1 januari 2026 694.602 volledig elektrische, 523.773 plug-inhybride en 804.962 '
              "niet-oplaadbare hybride personenauto's. Alleen de eerste twee groepen vormen de 1.218.375 "
              "stekkerauto's; zon- en warmtepompcijfers hebben eigen peildata en definities.",
  'source_title': "CBS — Bijna kwart meer auto's met elektromotor",
  'url': 'https://www.cbs.nl/nl-nl/nieuws/2026/15/bijna-kwart-meer-auto-s-met-elektromotor',
  'evidence_status': 'partially_supported',
  'evidence_note': 'CBS table, 10 April 2026; 2,023,337 includes vehicles that cannot charge from the grid.'},
 {'id': 'CNG-07',
  'category': 'Economic Damage',
  'date': '2024-09',
  'metric': 'BCG 2024: €10–40bn/year estimated potential',
  'claim': 'BCG estimated in September 2024 that resolving low- and medium-voltage congestion could deliver roughly '
           '€10–40bn annually. This estimate excludes dependencies between effects and substitution or adaptation; it '
           'is not measured 2026 net welfare loss.',
  'claim_nl': 'BCG raamde in september 2024 dat het oplossen van laag- en middenspanningscongestie jaarlijks circa '
              '€10–40 mrd kan opleveren. Afhankelijkheden, substitutie en adaptatie zijn niet meegenomen; dit is geen '
              'gemeten netto welvaartsverlies in 2026.',
  'source_title': 'BCG — Haal de kink uit de kabel (12 September 2024)',
  'url': 'https://web-assets.bcg.com/00/c6/cb4bfa6246329d11e9b49a2de51c/haal-de-kink-uit-de-kabel.pdf',
  'evidence_status': 'partially_supported',
  'evidence_note': 'BCG p8. Repository channel shares and annual trajectories are illustrative assumptions. Separate '
                   'Ecorys 2024 study p18 estimates EUR 8–30bn/year average benefit from accelerated network '
                   'investment under scenario assumptions; '
                   'https://www.ecorys.com/app/uploads/2019/02/Eindresultaten-maatschappelijke-waarde-netinvesteringen-TenneT-20-11-2024_toev.pdf '
                   '.'},
 {'id': 'CNG-08',
  'category': 'Economic Damage',
  'date': '2025-2026',
  'metric': 'Ecorys mitigation estimate; historical IBO forecast',
  'claim': 'Ecorys reports a modeled average reduction from about €3,500 gross to €2,500 net per unserved MWh. These '
           'averages combine foregone value-added and decarbonisation costs across current and future energy-use '
           'scenarios. €195bn is the historical 2025 IBO investment forecast for 2024–2040, not actual outlays.',
  'claim_nl': 'Ecorys rapporteert een gemodelleerde gemiddelde daling van circa €3.500 bruto naar €2.500 netto per '
              'ongeleverde MWh. Dit combineert misgelopen toegevoegde waarde en verduurzamingsbaten in huidige en '
              "toekomstige verbruiksscenario's. €195 mrd is de historische IBO-raming uit 2025 voor 2024–2040, geen "
              'gerealiseerde uitgave.',
  'source_title': 'Ecorys — De netto maatschappelijke kostprijs van netcongestie',
  'url': 'https://www.tweedekamer.nl/downloads/document?id=2025D43505',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Ecorys p5/footnote2: model averages, not diesel operating costs or universal lost-load values. '
                   'Voorjaarsnota2026 updates the forecast to €212bn for 2026–2040 at30GW offshore, 2026 prices.'},
 {'id': 'CNG-09',
  'category': 'Economic Damage',
  'date': '2025-2026',
  'metric': 'General-equilibrium caution, not quantified evidence',
  'claim': 'Gross foregone activity need not equal net national welfare loss if labour and capital can be reallocated. '
           'This is an analytical caution; the claimed CPB attribution, 3.7% unemployment calibration and precise '
           'sector concentration were not verified.',
  'claim_nl': 'Bruto misgelopen activiteit is niet automatisch netto nationaal welvaartsverlies als arbeid en kapitaal '
              'elders worden ingezet. Dit is een analytische kanttekening; de CPB-toeschrijving, 3,7% werkloosheid en '
              'precieze sectorverdeling zijn niet geverifieerd.',
  'source_title': 'Centraal Planbureau (CPB) — Macro-Economische & Netcongestie Duiding',
  'url': 'https://www.cpb.nl/',
  'evidence_status': 'unsupported',
  'evidence_note': 'No specific CPB congestion study was supplied; do not present this as a quantified CPB result.'},
 {'id': 'CNG-10',
  'category': 'Economic Damage',
  'date': '2026-08',
  'metric': '11,128 H1 requests; >85,000 homes in September',
  'claim': 'Enexis reported 11,128 queued customer requests at mid-2026. Separately, its 17 September 2026 housing '
           'update said over 85,000 registered new-build homes lacked immediately available network capacity.',
  'claim_nl': 'Enexis rapporteerde halverwege 2026 11.128 klantaanvragen op de wachtlijst. Afzonderlijk meldde Enexis '
              'op 17 september 2026 dat voor ruim 85.000 aangemelde nieuwbouwwoningen niet direct netcapaciteit '
              'beschikbaar was.',
  'source_title': 'Enexis Holding N.V. — Halfjaarbericht 2026 Doelstellingen & Prestaties',
  'url': 'https://publicaties.enexis.nl/halfjaarbericht/doelstellingen-en-prestaties',
  'evidence_status': 'partially_supported',
  'evidence_note': "Separate dates/populations. The half-year report's68% is customer satisfaction with connection "
                   'timing.48.4% technician deferral is unverified.'},
 {'id': 'CNG-11',
  'category': 'Economic Damage',
  'date': '2024-12',
  'metric': 'CES 3.0: project maturity remains uncertain',
  'claim': "PBL's December 2024 CES 3.0 assessment says more than 60% of anticipated emission reductions concern "
           'early-stage projects. It does not establish sevenfold hydrogen queue inflation or causes of later '
           'individual plant closures.',
  'claim_nl': 'PBL meldt in de CES 3.0-reflectie van december 2024 dat ruim 60% van de voorziene emissiereductie '
              'projecten in de beginfase betreft. Daarmee zijn een zevenvoudige waterstofwachtrij-inflatie of oorzaken '
              'van latere fabriekssluitingen niet vastgesteld.',
  'source_title': 'PBL — Reflectie op Cluster Energiestrategieën (CES 3.0)',
  'url': 'https://www.pbl.nl/publicaties/reflectie-op-cluster-energiestrategieen-2024-ces-30',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Separate project plans from final investment decisions; remove unsupported closure causality.'},
 {'id': 'CNG-12',
  'category': 'Dutch Policy & Pilots',
  'date': '2024-04',
  'metric': 'GOTORK unused-rights reduction',
  'claim': "ACM's April 2024 GOTORK decision permits unused contracted transport rights to be reduced under "
           'conditions. This does not demonstrate a nationally releasable 2,986 MW pool or equivalent new physical '
           'capacity.',
  'claim_nl': 'Het GOTORK-besluit van ACM uit april 2024 maakt vermindering van ongebruikte transportrechten onder '
              'voorwaarden mogelijk. Daarmee is geen landelijk vrij te geven voorraad van 2.986 MW of evenveel nieuwe '
              'fysieke capaciteit aangetoond.',
  'source_title': 'ACM — Codebesluit Niet-Gebruikte Transportrechten (GOTORK)',
  'url': 'https://www.acm.nl/nl/publicaties/codebesluit-niet-gebruikte-transportrechten-gotork',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Decision16-Apr-2024/published18-Apr. Contract headroom and actual simultaneous loading differ.'},
 {'id': 'CNG-13',
  'category': 'Dutch Policy & Pilots',
  'date': '2026-10',
  'metric': 'Up to 195 MW planned priority allocation',
  'claim': 'The October Enexis map gives about 1,200 priority applications and up to 97 MW south, and about 1,300 and '
           'up to 98 MW north. These indicative allocation maxima sum to 195 MW; they are not completed connections or '
           'a verified 101-station count.',
  'claim_nl': 'De oktoberkaart van Enexis noemt circa 1.200 prioriteitsaanvragen en maximaal 97 MW Zuid, plus circa '
              '1.300 en maximaal 98 MW Noord. Samen is dat maximaal 195 MW indicatieve verdeling, geen voltooide '
              'aansluitingen of geverifieerd aantal van 101 stations.',
  'source_title': 'Enexis — Landkaart vrijgave capaciteit, October 2026',
  'url': 'https://www.enexisgroep.nl/media/arahmaos/landkaart-vrijgave-capaciteit-v1.pdf',
  'evidence_status': 'supported_with_scope',
  'evidence_note': 'Both map pages visually inspected by critic and judge; allocation and connection dates remain '
                   'conditional.'},
 {'id': 'CNG-14',
  'category': 'Dutch Policy & Pilots',
  'date': '2025-12',
  'metric': 'Revised priority framework effective 31 Dec 2025',
  'claim': 'After the CBb annulled the earlier framework, ACM adopted a replacement priority code. Its corrected '
           'effective date is 31 December 2025; eligible congestion relievers, safety functions and basic needs '
           'receive priority when transport capacity is available.',
  'claim_nl': 'Na vernietiging van het eerdere kader door het CBb stelde ACM een vervangend prioriteringsbesluit vast. '
              'De gerectificeerde ingangsdatum is 31 december 2025; kwalificerende congestieverzachters, '
              'veiligheidsfuncties en basisbehoeften krijgen voorrang zodra capaciteit beschikbaar is.',
  'source_title': 'ACM — Codebesluit Prioriteringsruimte Transportverzoeken',
  'url': 'https://zoek.officielebekendmakingen.nl/stcrt-2025-42323-n1.pdf',
  'evidence_status': 'supported',
  'evidence_note': 'The annulment did not immediately suspend all priority processing.'},
 {'id': 'CNG-15',
  'category': 'Dutch Policy & Pilots',
  'date': '2024-05',
  'metric': 'Kempisch Bedrijvenpark: 18-company pilot',
  'claim': 'Enexis reported an energy-hub cooperation agreement with 18 Kempisch Bedrijvenpark companies on 7 May '
           '2024. That announcement does not report a measured 53.9% GTV reduction or a sub-second control '
           'requirement.',
  'claim_nl': 'Enexis meldde op 7 mei 2024 een samenwerkingsovereenkomst voor een energiehub met 18 bedrijven op '
              'Kempisch Bedrijvenpark. Dit bericht rapporteert geen gemeten GTV-daling van 53,9% of vereiste regeling '
              'binnen één seconde.',
  'source_title': 'Enexis Groep — Energiehub Kempisch Bedrijvenpark (18 Bedrijven)',
  'url': 'https://www.enexisgroep.nl/nieuws/energiehub-kempisch-bedrijvenpark-garandeert-stroom-voor-18-bedrijven/',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Agreement/pilot evidence is not a quantified performance evaluation.'},
 {'id': 'CNG-16',
  'category': 'Dutch Policy & Pilots',
  'date': '2024-07',
  'metric': 'Time-duration and time-block transport rights',
  'claim': "ACM's July 2024 alternative-transport-rights decision introduced time-duration rights covering at least "
           '85% of annual hours on the national network and agreed time blocks on regional networks. No national 9.1 '
           'GW headroom estimate is established by that code.',
  'claim_nl': 'Het ACM-besluit alternatieve transportrechten van juli 2024 introduceerde tijdsduurgebonden rechten '
              'voor ten minste 85% van de jaaruren op het landelijke net en afgesproken tijdsblokken op regionale '
              'netten. Het besluit onderbouwt geen landelijke ruimte van 9,1 GW.',
  'source_title': 'ACM — Alternatieve transportrechten, Staatscourant 2024, 23594',
  'url': 'https://zoek.officielebekendmakingen.nl/stcrt-2024-23594.pdf',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Correct reference is Stcrt2024,23594;27562 instead concerns congestion-management participation. '
                   'Identified TDTR potential of 9.1 GW is separately supported by the October 2025 LAN report; '
                   'identified potential is not realized firm capacity.'},
 {'id': 'CNG-17',
  'category': 'Dutch Policy & Pilots',
  'date': '2026-10',
  'metric': 'Household tariff proposal: target 1 Jan 2029',
  'claim': "ACM's 8 October 2026 proposal targets volume- and time-dependent transport tariffs for small users from 1 "
           'January 2029. Regional large-user time-dependent tariffs are targeted for 1 January 2028; these were '
           'proposals as of this review.',
  'claim_nl': 'Het ACM-voorstel van 8 oktober 2026 beoogt volume- en tijdsafhankelijke transporttarieven voor '
              'kleinverbruikers per 1 januari 2029. Voor regionale grootverbruikers is 1 januari 2028 beoogd; bij deze '
              'controle waren dit voorstellen.',
  'source_title': 'ACM — Voorstel Tijdsafhankelijke Nettarieven voor Huishoudens',
  'url': 'https://www.acm.nl/nl/publicaties/acm-publiceert-voorstel-voor-tijdsafhankelijke-nettarieven-voor-huishoudens-die-ruimte-op-het-elektriciteitsnet-moeten-vergroten',
  'evidence_status': 'supported',
  'evidence_note': 'Do not confuse the large-user2028 date with household2029 or describe proposal as final law.'},
 {'id': 'CNG-18',
  'category': 'Dutch Policy & Pilots',
  'date': '2026-05',
  'metric': 'Allocatie 2.0 final tranche live 1 May 2026',
  'claim': 'EDSN reports that the final Allocatie 2.0 tranche went live on 1 May 2026, enabling quarter-hour '
           'smart-meter electricity allocation and faster settlement. This does not imply that all 16.4 million EAN '
           'registrations are live electricity control points.',
  'claim_nl': 'EDSN meldt dat de laatste tranche Allocatie 2.0 op 1 mei 2026 live ging, met kwartierallocatie op basis '
              'van slimme elektriciteitsmeters en snellere verrekening. Dit betekent niet dat alle 16,4 miljoen '
              'EAN-registraties live regelpunten voor elektriciteit zijn.',
  'source_title': 'EDSN — Allocatie 2.0 Successfully Live',
  'url': 'https://www.edsn.nl/nieuws/mijlpaal-bereikt-allocatie-2-0-succesvol-live-gegaan/',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Settlement data is not equivalent to real-time feeder telemetry.'},
 {'id': 'CNG-19',
  'category': 'Dutch Policy & Pilots',
  'date': '2025-2026',
  'metric': 'Flex-e: scans, studies and eligible measures',
  'claim': "RVO's Flex-e programme supports flexibility scans, feasibility studies and qualifying flexibility measures "
           'for organisations with large electricity connections. Subsidy eligibility and any congestion-management '
           'contract requirement depend on the measure.',
  'claim_nl': 'RVO ondersteunt met Flex-e flexibiliteitsscans, haalbaarheidsstudies en kwalificerende '
              'flexibiliteitsmaatregelen voor organisaties met een grootverbruikaansluiting. Voorwaarden en eventuele '
              'congestiemanagementcontracten hangen af van de maatregel.',
  'source_title': 'RVO — Subsidieregeling Flex-e voor Zakelijke Netcongestie',
  'url': 'https://www.rvo.nl/subsidies-financiering/flex-e',
  'evidence_status': 'supported',
  'evidence_note': 'Do not label an undated budget as awarded grants or assume every battery qualifies.'},
 {'id': 'CNG-20',
  'category': 'International Benchmarks',
  'date': '2024-2026',
  'metric': 'German §14a: controllable LV devices',
  'claim': "Germany's §14a framework covers eligible controllable low-voltage devices above 4.2 kW. Operators cannot "
           'refuse them solely for possible local overload and may temporarily limit consumption, subject to '
           'minimum-power and aggregation rules, in exchange for network-fee reductions.',
  'claim_nl': 'De Duitse §14a-regeling geldt voor kwalificerende regelbare laagspanningsapparaten boven 4,2 kW. '
              'Beheerders mogen deze niet uitsluitend wegens mogelijke lokale overbelasting weigeren en mogen '
              'tijdelijk verbruik begrenzen, met minimumvermogens- en groepsregels, tegen netkorting.',
  'source_title': 'Bundesnetzagentur — Integration of Controllable Devices (§14a EnWG)',
  'url': 'https://www.bundesnetzagentur.de/DE/Vportal/Energie/SteuerbareVBE/artikel.html',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Not an unconditional new-house connection guarantee; Dutch upstream constraints require separate '
                   'assessment.'},
 {'id': 'CNG-21',
  'category': 'International Benchmarks',
  'date': '2023-2026',
  'metric': 'Flexible Exports: availability is not annual yield',
  'claim': 'SA Power Networks offers dynamic export limits. Its 2025 sustainability report records 98.1% average '
           'duration of full export against the agreed limit; this is not a guarantee that more than 98% of annual '
           'solar energy is retained.',
  'claim_nl': 'SA Power Networks biedt dynamische teruglevergrenzen. Het duurzaamheidsverslag 2025 meldt gemiddeld '
              '98,1% duur van volledige teruglevering ten opzichte van de afgesproken grens; dit garandeert geen '
              'behoud van meer dan 98% van de jaarlijkse zonne-energie.',
  'source_title': 'SA Power Networks — Sustainability Report 2025',
  'url': 'https://www.sapowernetworks.com.au/public/download/?id=336294',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Separate time availability, instantaneous export limits and annual energy yield.'},
 {'id': 'CNG-22',
  'category': 'International Benchmarks',
  'date': '2025-12',
  'metric': 'NESO reform: 283 GW prioritised generation/storage',
  'claim': 'NESO announced in December 2025 a prioritised pipeline of 283 GW generation/storage plus 99 GW '
           'transmission demand, after assessing a previous generation/storage queue exceeding 700 GW. Readiness and '
           'strategic alignment replace simple arrival order.',
  'claim_nl': 'NESO meldde in december 2025 een geprioriteerde pijplijn van 283 GW opwek/opslag plus 99 GW '
              'hoogspanningsafname, na beoordeling van een eerdere opwek-/opslagwachtrij boven 700 GW. Gereedheid en '
              'strategische passendheid vervangen alleen aanmeldvolgorde.',
  'source_title': 'National Energy System Operator (NESO) — Connections Reform (TMO4+)',
  'url': 'https://www.neso.energy/neso-implements-electricity-grid-connection-reforms-unlock-investment-great-britain',
  'evidence_status': 'partially_supported',
  'evidence_note': 'The entire700GW queue was not fake or removed; no Dutch duplication percentage follows.'},
 {'id': 'CNG-23',
  'category': 'International Benchmarks',
  'date': '2023-2026',
  'metric': 'Flemish capacity tariff',
  'claim': "Flanders' capacity tariff uses measured quarter-hour monthly peaks for digitally metered households and "
           'small businesses, with a 2.5 kW minimum. It encourages individual peak reduction; this alone does not '
           'demonstrate lower coincident network peaks.',
  'claim_nl': 'Het Vlaamse capaciteitstarief gebruikt gemeten maandelijkse kwartierpieken voor huishoudens en kleine '
              'bedrijven met een digitale meter, met een minimum van 2,5 kW. Het stimuleert individuele piekverlaging; '
              'dit bewijst op zichzelf geen lagere gelijktijdige netpiek.',
  'source_title': 'Fluvius — Vlaams Capaciteitstarief & Kwartierpiekmeting',
  'url': 'https://www.fluvius.be/nl/factuur-en-tarieven/capaciteitstarief',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Specify fixed quarter-hour measurement and averaging rules; avoid causal outcome claims.'},
 {'id': 'CNG-24',
  'category': 'International Benchmarks',
  'date': '2024-2026',
  'metric': 'Swedish bidding zones and US queue reforms',
  'claim': 'Sweden introduced four bidding areas in November 2011 to reflect transmission constraints. FERC Order 2023 '
           'introduced cluster studies and readiness requirements intended to reduce interconnection backlogs; their '
           'existence does not prove all speculative queues are eliminated.',
  'claim_nl': 'Zweden voerde in november 2011 vier biedgebieden in om transportbeperkingen te weerspiegelen. FERC '
              'Order 2023 introduceerde clusterstudies en gereedheidseisen om aansluitachterstanden te verminderen; '
              'het bestaan ervan bewijst niet dat speculatieve wachtrijen verdwijnen.',
  'source_title': 'FERC — Explainer on the Interconnection Final Rule',
  'url': 'https://ferc.gov/explainer-interconnection-final-rule',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Mechanisms are supported; quantitative Dutch transfer outcomes are proposals.'},
 {'id': 'CNG-25',
  'category': 'Frontier Innovation',
  'date': '2026-10',
  'metric': 'TNO 2026-18185: business flexibility asset inventory',
  'claim': 'TNO-2026-18185, dated 1 October 2026, inventories business assets relevant to flexibility. It is not a '
           "February SOP/DistFlow field demonstration and does not substantiate the repository's 112.8% to 67.5% "
           'ring-loading scenario.',
  'claim_nl': 'TNO-2026-18185 van 1 oktober 2026 inventariseert bedrijfsassets die relevant zijn voor flexibiliteit. '
              'Het is geen SOP/DistFlow-praktijkproef uit februari en onderbouwt niet het ringscenario van 112,8% naar '
              '67,5% in de repository.',
  'source_title': 'TNO — Flexibiliteitsrelevante assetbase van het Nederlandse bedrijfsleven',
  'url': 'https://publications.tno.nl/publication/34646828/8KUunOcm/TNO-2026-18185.pdf',
  'evidence_status': 'contradicted',
  'evidence_note': 'Original source title/date and result attribution were incorrect.'},
 {'id': 'CNG-26',
  'category': 'Frontier Innovation',
  'date': '2025-11',
  'metric': 'Oudleusen mobile storage deployment',
  'claim': 'Enexis installed four mobile battery containers in Oudleusen in November 2025, each rated 318 kVA/422 kWh, '
           'to reduce expected winter peaks around Ommen Dante. This announcement does not validate a general '
           'four-hour grid-forming N-1 booster.',
  'claim_nl': 'Enexis plaatste in november 2025 vier mobiele batterijcontainers in Oudleusen van elk 318 kVA/422 kWh '
              'voor verwachte winterpieken rond Ommen Dante. Dit bericht valideert geen algemeen vieruurs netvormend '
              'N-1-systeem.',
  'source_title': 'Enexis Groep — Mobiele Batterij Oudleusen Vangt Winterpieken Op',
  'url': 'https://www.enexisgroep.nl/nieuws/enexis-plaatst-mobiele-batterij-in-oudleusen-om-winterse-stroompieken-op-te-vangen/',
  'evidence_status': 'partially_supported',
  'evidence_note': 'Installation and intended local effect; no published signed-PTDF/STATCOM result.'},
 {'id': 'CNG-27',
  'category': 'Frontier Innovation',
  'date': '2025-11',
  'metric': 'Dalen pilot: 10–25% evening-peak reduction',
  'claim': 'Enexis reports 10–25% evening-peak reduction in the Dalen pilot with 100 centrally controlled hybrid heat '
           'pumps and about 40% household participation. Results are specific to that neighbourhood and test; no '
           'transformer burnout-temperature result is reported.',
  'claim_nl': 'Enexis rapporteert in de proef in Dalen 10–25% avondpiekverlaging met 100 centraal gestuurde hybride '
              'warmtepompen en circa 40% deelnemende huishoudens. De uitkomst is wijk- en proefspecifiek; er is geen '
              'resultaat over trafo-doorbrandtemperaturen gerapporteerd.',
  'source_title': 'Enexis Groep — Slimme Aansturing Hybride Warmtepompen (Pilot Dalen)',
  'url': 'https://www.enexisgroep.nl/nieuws/slimme-aansturing-van-hybride-warmtepompen-biedt-oplossing-tegen-netcongestie-op-het-laagspanningsnet-pilot-dacs-hw-in-dalen-toont-het-potentieel-aan/',
  'evidence_status': 'partially_supported',
  'evidence_note': '156.2/77.3°C, 72 h, 1842x aging and <4% fuel are not established by this pilot source.'},
 {'id': 'CNG-28',
  'category': 'Frontier Innovation',
  'date': '2025-2026',
  'metric': 'HomeWizard: ongoing plug-in battery investigation',
  'claim': 'Enexis describes a Limburg pilot investigating whether HomeWizard plug-in batteries reduce local peaks. '
           'The cited page reports no 248.8 V maximum, autonomous inverter-droop result or below-3% annual solar-yield '
           'loss.',
  'claim_nl': 'Enexis beschrijft een Limburgse proef naar de mogelijke piekverlaging door '
              'HomeWizard-stekkerbatterijen. De bron rapporteert geen maximum van 248,8 V, resultaat van autonome '
              'omvormerregeling of jaarlijks opwekverlies onder 3%.',
  'source_title': 'Enexis — HomeWizard Plug-in Battery Investigation',
  'url': 'https://www.enexis.nl/over-ons/wat-doen-wij/onze-innovaties/homewizard',
  'evidence_status': 'unsupported',
  'evidence_note': 'Investigation is not a measured validation; Enexis says it does not control participant '
                   'batteries.'}]


def build_congestion_json_payload() -> Dict[str, Any]:
    """Returns the complete schema-compliant JSON dictionary (`congestion-economics.schema.json`)."""
    return {
        "dataset_id": CONGESTION_DATASET_META["dataset_id"],
        "version": CONGESTION_DATASET_META["version"],
        "reference_date": CONGESTION_DATASET_META["reference_date"],
        "national_kpis": NATIONAL_KPIS,
        "economic_damage_channels": ECONOMIC_DAMAGE_CHANNELS,
        "affected_sectors": AFFECTED_SECTORS,
        "regional_damage_profiles": REGIONAL_DAMAGE_PROFILES,
        "actor_levers": ACTOR_LEVERS,
        "international_benchmarks": INTERNATIONAL_BENCHMARKS,
        "nl_tried_scorecard": NL_TRIED_SCORECARD,
        "innovative_solutions": INNOVATIVE_SOLUTIONS,
        "top_5_ranked_solutions": TOP_5_RANKED_SOLUTIONS,
        "evidence_ledger": CONGESTION_EVIDENCE_LEDGER,
    }
