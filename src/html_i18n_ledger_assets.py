"""
Full Dutch (`nl`) and Pure-English (`en`) Content Localization Tables for:
  - All 36 Primary-Source Audit Ledger records (`AUD-01` .. `AUD-36`)
  - All 20 Regional Industrial Cluster profiles (`DS-02`)
  - All 4 Dataset Metadata headers & 65 Column Semantics (`DS-01` .. `DS-04`)
"""

from __future__ import annotations

from typing import Any, Dict, List

# ==============================================================================
# 1. FULL DUTCH TRANSLATIONS FOR ALL 36 PRIMARY-SOURCE AUDIT RECORDS
# ==============================================================================
AUDIT_NL = {
    "AUD-01": {
        "category": "Verzorgingsgebied & CODATA-areaal",
        "claim": "Enexis rapporteert voor 2025 2,990 miljoen elektriciteits- en 2,246 miljoen gasaansluitingen. De lokale dataset bevat 119 knelpuntrecords; dit zijn geen aantallen klanten of alle transformatorruimten.",
        "validity": "Broncontrole 2026-10-30: partially supported. 2025 annual report; electricity plus gas equals 5.236 million connections. Other asset-category and CODATA restatements are not certified by this review."
    },
    "AUD-02": {
        "category": "Scenariokader (KM vs. EV)",
        "claim": "IP 2026 gebruikt KM voor knelpunttiming en EV voor dimensionering. Tabel 5.3 raamt industrie/nieuwe bedrijven op 3,6 GW in 2025, 5,3/5,7 GW in 2030 en 5,8/6,4 GW in 2035 (KM/EV). Datacenters staan apart.",
        "validity": "Broncontrole 2026-10-30: supported with scope. IP 2026 p.43; scenario projections, not observed future demand."
    },
    "AUD-03": {
        "category": "Stationsknelpunten (119 Records / 118 Locaties)",
        "claim": "De officiële bijlage sluit aan op 1.252,6 MW afnametekort in 2026 en 2.852,8 MW in 2035, en 248,7/2.228,3 MW invoedingstekort. De sommen zijn niet gelijktijdig. Eerstejaarswaarden kunnen MS-installaties betreffen; 2035 betreft stations.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Reconciled 238 directional capacity rows and 714 KM fields against IP 2026 pp.85 onward. Do not interpret the sum as a simultaneous national power shortage."
    },
    "AUD-04": {
        "category": "Richtinggebonden Flexibiliteitsbehoefte (Bijlage 10.6)",
        "claim": "Bijlage 10.6 telt 596.385 MWh theoretische flexibiliteit in 2026 (586.180 afname + 10.205 invoeding), 505.820 MWh in 2030 en 90.192 MWh in 2035. Geplande investeringen zijn meegenomen; dit is geen gecontracteerd volume.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Reconciled all 238 directional rows and 714 year fields; IP 2026 p.134 explains the investment assumptions."
    },
    "AUD-05": {
        "category": "Koppeling TSO- vs. DSO-schaarste (Bijlage 10.4)",
        "claim": "Bijlage 10.4 bevat 118 stations, waarvan 114 met TenneT-fase 2 voor afname. Lokaal erft Vierverlaten 20 de status van Vierverlaten 10, zodat 115/119 ontstaat; die extra classificatie is afgeleid. Eemshaven Midden heeft lokaal fase 0 en bij TenneT fase 1.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Reconciled 236 directional source rows; inherited VVL20 is not an additional published scarcity entry."
    },
    "AUD-06": {
        "category": "Wachtrijen & Realisatie H1 2026",
        "claim": "Enexis rapporteert 11.128 wachtende klantaanvragen op 30 juni 2026 tegenover 10.394 eind 2025 (1.150 instroom, 416 uitstroom). Het werkpakket bedraagt EUR 1.165 miljoen, bruto gerealiseerd transformatorvermogen 1.150 MVA en FUN-vrijgave 219 MW.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Use the interim report's KPI definitions; work-package progress is not automatically accounting CAPEX or only commissioned HS/MS capacity."
    },
    "AUD-07": {
        "category": "Samenvoeging KV/GV-wachtrij & Winter-aandachtsgebieden",
        "claim": "Enexis voegde per 1 juli 2026 de wachtlijsten voor klein- en grootverbruik samen. Het septemberbericht meldt ruim 200.000 aanvragen vóór de overgang en ruim 85.000 nieuwbouwwoningen zonder directe aansluitruimte.",
        "validity": "Broncontrole 2026-10-30: partially supported. Separate the July operational transition from the legal code's effective date. A 22-to-27 winter-watchlist comparison was not independently established."
    },
    "AUD-08": {
        "category": "195 MW Capaciteitsvrijgave (Categorie 2 & 3)",
        "claim": "De Enexis-kaart van oktober 2026 noemt circa 1.200 prioriteitsaanvragen in Zuid (maximaal 97 MW) en circa 1.300 in Noord (maximaal 98 MW): samen maximaal 195 MW. De verdeling is gefaseerd; dit zijn geen voltooide aansluitingen.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Primary two-page allocation map, independently read by critic and judge. The map does not substantiate 101/120 station counts."
    },
    "AUD-09": {
        "category": "Landkaart Vrijgave 195 MW & Oktober-update",
        "claim": "De officiële capaciteitskaart van oktober ondersteunt indicatieve maxima van 97 MW Zuid en 98 MW Noord. Plaatsnamen zijn geen stationsaantallen; de eerdere 101 stations en 19 zonder vrijgave zijn niet onderbouwd.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Map pages 1–2; these are maximum requested volumes within a planned priority allocation, not measured delivered capacity."
    },
    "AUD-10": {
        "category": "549 Congestieonderzoeken & Ingetrokken Studies",
        "claim": "Enexis publiceert congestieonderzoeken en intrekkingen. Het genoemde aantal van 549 en verklaringen per station vereisen een gedateerde portaalexport en de onderliggende besluiten.",
        "validity": "Broncontrole 2026-10-30: unverified. A live portal link alone does not verify historic counts or why an investigation was withdrawn."
    },
    "AUD-11": {
        "category": "Doorlooptijden, Maakbaarheidsgat & LV-NExT Challenge",
        "claim": "Tabel 4.1 geeft circa EUR 520 miljoen verschil tussen nodig en haalbaar capaciteits-/kwaliteitswerk in 2026–2028 (7.370 min 6.850 miljoen). Over die drie jaren zijn 458 van 888 benodigde buurten uitvoerbaar. Doorlooptijden zijn ramingen.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Former EUR 514 million mixed independently rounded totals. The 458/888 ratio is not a measured 2025 technician-deferral rate."
    },
    "AUD-12": {
        "category": "Open GIS-liggingsgegevens & Congestietijdreeksen",
        "claim": "Enexis publiceert liggingsgegevens en voorbeeldprofielen voor congestie. Geometrie bewijst geen volledige elektrische topologie, componentparameters, schakelstanden of gemeten operationele kwartierreeksen.",
        "validity": "Broncontrole 2026-10-30: partially supported. The historical data passport explicitly omits some connections, cables and component details."
    },
    "AUD-13": {
        "category": "Officiële Provinciegrenzen & Fysieke HS/MS-schakelterreinen (OSM + PDOK)",
        "claim": "De repository gebruikt provinciepolygonen en puntcoördinaten van stations en clusters. Punt-in-polygoontests controleren provincie en coördinatenconsistentie, maar bewijzen geen landmeetkundige nauwkeurigheid of nul meter perceelfout.",
        "validity": "Broncontrole 2026-10-30: partially supported. The former 0.0 m / 100% parcel-accuracy claim is withdrawn. Retain points as approximate reference locations."
    },
    "AUD-14": {
        "category": "Landelijke Capaciteitskaart (Netbeheer Nederland)",
        "claim": "De NBNL-capaciteitskaart onderscheidt regionale en TenneT-congestie voor afname en invoeding. Het is een indicatieve momentopname voor nieuwe of zwaardere grootverbruikaansluitingen; kleur betekent niet dat iedereen zonder stroom of mogelijkheden zit.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Official map general information and FAQ; red is a queue/congestion indication, not an individual connection decision."
    },
    "AUD-15": {
        "category": "Pannenweg II Nederweert GTO (1e Reguliere GTO van Enexis)",
        "claim": "Enexis meldde op 26 november 2025 de eerste reguliere groepstransportovereenkomst met 14 Pannenweg-bedrijven in EHP-P. Het bericht vermeldt uitdrukkelijk dat geen extra fysieke netcapaciteit ontstaat.",
        "validity": "Broncontrole 2026-10-30: supported with scope. The release does not substantiate 1,600/493 kW or a 3.25x capacity gain; those ratios are withdrawn as field results."
    },
    "AUD-16": {
        "category": "Energiehubs Kempisch Bedrijvenpark (Hapert) & XL Businesspark (Almelo)",
        "claim": "Enexis kondigde op 7 mei 2024 een energiehubsamenwerking met 18 bedrijven op Kempisch Bedrijvenpark aan. Oprichtingsdata en de aparte overeenkomst op XL Businesspark vereisen afzonderlijke bronnen.",
        "validity": "Broncontrole 2026-10-30: partially supported. An agreement establishes a pilot, not a quantified achieved peak reduction."
    },
    "AUD-17": {
        "category": "Smart Energy Hub Hessenpoort Zwolle (CEURZ)",
        "claim": "CEURZ beschrijft de Smart Energy Hub Hessenpoort met realtime coördinatie via STELLAR van Spectral. De bekeken projectpagina onderbouwt geen operationele batterij van 20 MW of groepslimiet van 14,7 MW.",
        "validity": "Broncontrole 2026-10-30: partially supported. Station demand/capacity and equipment ratings need separate dated congestion and commissioning documents."
    },
    "AUD-18": {
        "category": "ACM Congestiemanagement & Deelnameplicht >1 MW",
        "claim": "Het congestiemanagementbesluit van 2024 wijzigde voorwaarden voor verplichte deelname. De bestaande code kende al verplichtingen vanaf 1 MW; bij 1–60 MW zijn congestieaanwijzing en het netbeheerdersbesluit relevant. Het was geen nieuwe landelijke plicht voor elke aansluiting.",
        "validity": "Broncontrole 2026-10-30: corrected. Stcrt 2024-27562 explanatory paragraphs 2–5 and 60–61; capacity-limitation-only CSP exceptions exist."
    },
    "AUD-19": {
        "category": "Alternatieve Transportrechten (TDTR 85% & Enexis Blokstroom)",
        "claim": "TDTR geeft toegang gedurende minstens 85% van de jaaruren. Beschikbaarheid van TBTR vanaf april 2025 en generieke invoering van TDTR uiterlijk oktober 2025 zijn verschillend. Blokstroom biedt waar mogelijk 00:00–06:00; 75% korting betreft de gecontracteerd-vermogenscomponent.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Stcrt 2024-23594 article 7.6 and paragraph 107; 85% hours is not 85% firm MW and the credit is not 75% off the whole bill."
    },
    "AUD-20": {
        "category": "GOPACS Intraday-redispatch (IDCONS)",
        "claim": "GOPACS coördineert locatieafhankelijke redispatch via marktorders. Gekoppelde tegenacties beogen de energiebalans te behouden; dat bewijst geen universele biedgrens, nul onbalans voor iedere BRP of nul netverlies.",
        "validity": "Broncontrole 2026-10-30: partially supported. Exact bid thresholds and settlement terms require current product specifications; previous absolute neutrality wording is withdrawn."
    },
    "AUD-21": {
        "category": "Maatschappelijk Prioriteren, CBb-uitspraak & 'Eerder Aanvragen'",
        "claim": "Het herstelde ACM-prioriteringskader geldt sinds 31 december 2025. Onderwijs en wonen vallen in categorie 3 basisbehoeften. Sinds 1 oktober 2026 kunnen gemeenten bij Enexis voor passende projecten tot tien jaar vooruit aanvragen; dit garandeert geen capaciteit.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Stcrt 2025-42323 rectification and Enexis Eerder aanvragen; eligibility remains conditional."
    },
    "AUD-22": {
        "category": "Triangulatie Industrielast (10/20-regel) & MIDDEN / CES 3.0",
        "claim": "De 2.408 MW bestaande en 9.640 MW aanvullende belasting in de 20-clusterdataset zijn projectsramingen. Het zijn geen onafhankelijk gemeten bedrijfstotalen of volledig onderbouwde vastgelegde investeringen.",
        "validity": "Broncontrole 2026-10-30: illustrative. Row-level emissions, operating hours, conversion assumptions and project identifiers are not supplied. Aggregation rules do not prove GDPR compliance."
    },
    "AUD-23": {
        "category": "EU-ETS & PRTR Thermische Triangulatie met Proces-CO₂-correctie",
        "claim": "Ramingen van brandstofgebruik moeten verbrandings- en procesemissies scheiden. De bedrijfsspecifieke procesfracties en MW-correcties in deze repository zijn aannamen, geen onafhankelijk gevalideerde NEa-metingen.",
        "validity": "Broncontrole 2026-10-30: illustrative. The current calculation transforms authored add_mw values; it does not reconstruct them independently from facility emissions and operating hours."
    },
    "AUD-24": {
        "category": "SDE++-elektrificatiesubsidies & CBS-sectorstatistiek",
        "claim": "CBS 82538NED beschrijft jaarlijks geleverde energie per sector/regio, geen gecontracteerde MW per bedrijf. CBS 83882NED is een stopgezette huishoudelijke reeks per bewoner over 2012–2019 en valideert geen industriële capaciteit. SDE-projectvermogen vereist eveneens broninterpretatie.",
        "validity": "Broncontrole 2026-10-30: corrected. Primary CBS OData TableInfos/DataProperties contradict the original metric/source pairing."
    },
    "AUD-25": {
        "category": "Audit Fabriekssluitingen & Herstructureringen 2024–2026",
        "claim": "Eigendom en sluitingen in industrieprofielen vereisen gedateerde bedrijfs- of mededingingsberichten. Een PBL-CES-rapport uit 2024 onderbouwt geen latere transacties uit 2025–2026 en bewijst geen causaal verband met congestie.",
        "validity": "Broncontrole 2026-10-30: unverified. Corporate details remain unverified unless separately cited; do not use them to validate scenario load totals."
    },
    "AUD-26": {
        "category": "Innovatieportfolio Enexis",
        "claim": "Enexis onderscheidt Duurzame moleculen in ons net, Verduurzaming van bedrijven, Klimaatneutrale woonwijken en Operatie van de toekomst. Het portaal beschrijft hypothesen, proeven en lessen, geen certificering van elk voorstel.",
        "validity": "Broncontrole 2026-10-30: corrected. Current innovation portfolio headings inspected 2026-10-30."
    },
    "AUD-27": {
        "category": "Praktijkpilot: NO-GIZMOS Thuisbatterijen",
        "claim": "NO-GIZMOS in Ansen test negen iwell-thuisbatterijen bij acht huishoudens en het dorpshuis, gecoördineerd via CGI Energy Islands. Enexis rapporteert lokale proefresultaten, geen gegarandeerd landelijk effect.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Pilot page configuration and results; use only within its local test conditions."
    },
    "AUD-28": {
        "category": "Praktijkpilot: HomeWizard Stekkerbatterijen Limburg",
        "claim": "De Limburgse HomeWizard-proef onderzoekt effecten van stekkerbatterijen; aanmelden kon tot 1 oktober 2026. Enexis stelt uitdrukkelijk de batterijen in deze proef niet aan te sturen.",
        "validity": "Broncontrole 2026-10-30: supported with scope. No measured 248.8 V ceiling, annual yield-loss bound or 2027 endpoint established by this source."
    },
    "AUD-29": {
        "category": "Praktijkpilot: Zonnedimmer ('Dim een beetje mee!')",
        "claim": "De Zonnedimmer-proef liep van 20 mei tot 30 juni 2025 in geselecteerde buurten in Helmond en Waalwijk, met vergoeding voor afgeregelde zonnestroom. Overbelasting voorkomen was het doel; de pagina kwantificeert geen vermeden uitval.",
        "validity": "Broncontrole 2026-10-30: corrected. Completed pilot dates and scope from Enexis pilot page."
    },
    "AUD-30": {
        "category": "Praktijkpilot: Netbewust Laden (NBL)",
        "claim": "Netbewust Thuisladen testte in winter 2025 langzamer thuisladen tussen 16:00 en 21:00 met Enexis, Liander en laadpartners. Subgroepresultaten en ervaringen gelden niet automatisch voor alle bestuurders of publieke laadpalen.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Source supports the home-charging pilot; separate public-charging outcome claims need their own study."
    },
    "AUD-31": {
        "category": "Praktijkpilot: Sturing met Energieleveranciers",
        "claim": "Enexis beschrijft samenwerking met Essent, Eneco, Vattenfall, Zonneplan en Frank Energie voor vrijwillige huishoudelijke flexibiliteit in geselecteerde regio’s. Een initiatief bewijst geen volledige deelname of gerealiseerde capaciteitsvrijgave.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Supplier cooperation page; distinguish availability, participation and measured results."
    },
    "AUD-32": {
        "category": "Praktijkpilot: BuurtNet-app & P1-dongle",
        "claim": "BuurtNet fase 2 liep van december 2025 tot april 2026 en bood 48-uursbuurtadvies met een gratis geleende meter-dongle. Ontwikkeling en voorgenomen uitrol zijn geen afgeronde invoering.",
        "validity": "Broncontrole 2026-10-30: supported with scope. A loan is not free ownership; future rollout dates remain intentions."
    },
    "AUD-33": {
        "category": "Praktijkpilot: Rooibot Kabelrobotica",
        "claim": "Rooibot is een getest kabelverwijderingsprototype dat via open innovatie wordt gedeeld. Verdere ontwikkeling, praktijktesten, certificering en productie zijn nog nodig.",
        "validity": "Broncontrole 2026-10-30: corrected. The inspected page does not establish an open-source license or a certified deployed product."
    },
    "AUD-34": {
        "category": "GOPACS-releases Okt 2026 & MLOEA-koppeling",
        "claim": "GOPACS-releaseberichten noemen afroepen voor Stuurbare Apparaten op 24 september 2026, CSC–MLOEA op 9 oktober en TDTR/VVTR–MLOEA op 19 oktober. Het septemberbericht betreft niet specifiek publiek laden.",
        "validity": "Broncontrole 2026-10-30: corrected. Product-release notes inspected; software support alone is not measured grid impact."
    },
    "AUD-35": {
        "category": "Praktijkpilot: GOPACS Blindvermogen",
        "claim": "De genoemde GOPACS-blindvermogenproef is een onderzoeksbron. Datum, vergoeding en gerealiseerd capaciteitsvoordeel zijn in deze controle niet onafhankelijk vastgesteld.",
        "validity": "Broncontrole 2026-10-30: unverified. Source retrieval was rate-limited; lack of access is not evidence of falsity."
    },
    "AUD-36": {
        "category": "Geodetische & Meteorologische Referentiebronnen",
        "claim": "Provinciepolygonen ondersteunen lokale coördinatencontroles. De thermische simulatie gebruikt een zelfgekozen temperatuurprofiel en leest geen KNMI-waarnemingen in. KNMI is hier een mogelijke bron, niet de herkomst van de getoonde curve.",
        "validity": "Broncontrole 2026-10-30: corrected. Inspect the simulator inputs; distinguish a data-source lead from actual data lineage."
    },
    "AUD-37": {
        "category": "TenneT 9,1 GW TDTR, MaxLimit & 966 MW Vrijgave",
        "claim": "Het Enexis-bericht van april 2026 noemt 966 MW invoedingsruimte: 70 MW Limburg en 264 MW Brabant direct, 632 MW afhankelijk van verwachte ingebruikname eind dat jaar. LAN 2025 noemt apart 9,1 GW TDTR-potentieel; potentieel is geen gerealiseerde vaste capaciteit.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Customer offers and local constraints have separate timing; other regional totals require individual sources."
    },
    "AUD-38": {
        "category": "1e Cat-1 Batterij NL: Sequoia Oosterhout (200 MW)",
        "claim": "NP RES beschrijft in juni 2026 de geplande Sequoia-batterij in Oosterhout van 200 MW / 800 MWh met een congestieverzachtingscontract. Contractering is geen bewijs van ingebruikname of gemeten resultaat.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Planning, contracting and commissioning are separate milestones."
    },
    "AUD-39": {
        "category": "LAN Voortgangsrapportage Najaar 2026 (9,986 GW)",
        "claim": "Het LAN-najaarsrapport 2026 noemt 15.498 regionale afnameverzoeken en 9.986 MW in H1 2026. De afzonderlijke TenneT-wachtrij bevat 34,2 GW afname en 26,1 GW invoeding. Aangevraagde rechten zijn geen gelijktijdig gemeten verbruik.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Primary parliamentary PDF pp.21–23; corrects the former 15,106 regional count."
    },
    "AUD-40": {
        "category": "ACM GOTORK & >26 MW Teruggehaald GTV bij Enexis",
        "claim": "De GOTORK-proef van Enexis in 2025 benaderde 14 klanten en verlaagde bij zes klanten ongebruikte rechten, samen ruim 26 MW. De code kent voorwaarden, overleg en toetsing van redelijk toekomstig gebruik; verlaging levert niet automatisch fysieke capaciteit op.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Annual report and Stcrt 2024-13531 article 7.13. The former 2.99 GW pilot claim was incorrect."
    },
    "AUD-41": {
        "category": "ACM Ontwerp-besluiten Tijdsafhankelijke Nettarieven",
        "claim": "De ACM-voorstellen van 8 oktober 2026 richten zich op regionale grootverbruikers vanaf 1 januari 2028 en kleinverbruikers vanaf 1 januari 2029. Piekreductie en woningcapaciteit zijn verwachtingen, geen gerealiseerde effecten.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Proposal status as of the audit date; not a statement that final decisions are already enacted."
    },
    "AUD-42": {
        "category": "RVO Subsidies Flex-e, EHUB & SPRILA 2026",
        "claim": "Flex-e flexibiliteitsmaatregelen 2026 bood 40% van subsidiabele investeringen, doorgaans EUR 25.000–300.000, met extra voorwaarden en een lager landbouwmaximum. Budget en toegekende plus lopende aanvragen zijn niet hetzelfde als uitbetaalde subsidie.",
        "validity": "Broncontrole 2026-10-30: partially supported. RVO status dated 16 October 2026; EUR 16,150,573 measures budget. EHUB/SPRILA totals in the original compound entry remain unverified."
    },
    "AUD-43": {
        "category": "TNO Flex-Assetbase & €4,5–24,5 mld CAPEX-besparing",
        "claim": "TNO-2026-18185 van 1 oktober 2026 inventariseert flexibiliteitsrelevante bedrijfsassets. Het rapport demonstreert niet de ringschakel- of transformatorresultaten van deze repository; realiseerbaar potentieel vereist verdere analyse.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Correct report title: Flexibiliteitsrelevante assetbase van het Nederlandse bedrijfsleven. Avoided-CAPEX estimates belong to a different study."
    },
    "AUD-44": {
        "category": "ElaadNL E-Trucks & Charging Energy Hubs (-60% Piek)",
        "claim": "ElaadNL modelleerde in januari 2026 bijna 60% piekreductie door logistiek laden met lokale opwek en opslag en vond circa 500 kansrijke locaties. Dit zijn simulaties en ruimtelijke kansen, geen 500 gemeten implementaties.",
        "validity": "Broncontrole 2026-10-30: corrected. Primary article explicitly says simulations; freight-demand horizons require separate evidence."
    },
    "AUD-45": {
        "category": "Uitvoeringsversnelling Enexis (120 Stations/jr)",
        "claim": "Enexis kondigde 800 modulaire transportverdeelstations in acht jaar aan, met 100–120 per jaar als doel tegenover circa tien voorheen en maximaal twaalf maanden kortere bouw. Dit zijn doelen en verwachte procesverbeteringen.",
        "validity": "Broncontrole 2026-10-30: supported with scope. January 2025 release does not establish that the target annual rate was already achieved or validate all other construction numbers in the former compound claim."
    },
    "AUD-46": {
        "category": "ZonBalans, Mobiele BESS Oudleusen & >30k Telemetrie",
        "claim": "De tijdelijke winterinstallatie in Oudleusen bestaat uit vier containers van 318 kVA / 422 kWh, samen 1.272 kVA / 1.688 kWh. Het bericht beschrijft verwacht lokaal piekvoordeel, geen bewezen landelijke vieruurs- of N-1-oplossing.",
        "validity": "Broncontrole 2026-10-30: supported with scope. Other ZonBalans, RTI and digitized-room assertions require separate product sources."
    },
    "AUD-47": {
        "category": "Praktijkpilot: DACS-HW Dalen & Joule4Joule",
        "claim": "DACS-HW in Dalen omvatte 100 hybride warmtepompen en circa 40% deelname, met 10–25% lagere avondpieken in deze wijk en testopzet. Deelnemers konden afzien van sturing; het resultaat garandeert geen universele temperatuur of comfort.",
        "validity": "Broncontrole 2026-10-30: supported with scope. The field pilot did not validate the project's 72-hour transformer-failure or 156.2-to-77.3 degree simulation."
    },
    "AUD-48": {
        "category": "Groengasboosters (139 Mm³) & Gasunie Hynetwork",
        "claim": "Enexis rapporteert 139 miljoen kubieke meter groen gas in 2025. Het onderzoeksplan voor Waterstofnetwerk Limburg lag van 4 september tot 15 oktober 2026 ter inzage. Toekomstige net- en caverneplanning is geen operationele infrastructuur.",
        "validity": "Broncontrole 2026-10-30: partially supported. The national 41.4% comparison, per-booster savings and HyStock energy/date claims were not independently reconciled here."
    }
}

# ==============================================================================
# 2. FULL DUTCH LOCALIZATION FOR ALL 20 REGIONAL INDUSTRIAL CLUSTERS
# ==============================================================================
CLUSTERS_NL: Dict[str, Dict[str, str]] = {
    "Chemport Europe - Delfzijl (Oosterhorn)": {
        "sector": "C20 Chemie / C23 Niet-metaalhoudende mineralen",
        "tech": "MVR-warmtepompen, H2-elektrolysers (DeltaNor/Djewels), e-boilers, Acheson-weerstandsovens (ESD-SIC)",
        "notes": "Biomethanolproductie BioMCN stilgelegd jul 2021 en in 2025 verkocht aan Methanex; groene e-methanolpijplijn geleid door DeltaNor; petcokes-kwartsreactie bij ESD-SIC bevat ~35% proces-CO₂.",
    },
    "Eemshaven & Oostpolder Hub": {
        "sector": "J63 Datacenters / D35 Energie / C20 Waterstof",
        "tech": "GW-schaal PEM/alkalische elektrolysers, uitbreiding hyperscale datacenters, aanlanding wind op zee (4,7–5,7 GW)",
        "notes": "Actieve hyperscale datacenter- en offshore windhub; Oostpolder bestemd voor GW-schaal waterstofelektrolyse en zware industrievestiging.",
    },
    "Groningen West Agro-Industry": {
        "sector": "C10 Voeding & Suiker / Zuivel",
        "tech": "MVR-indampers, industriële warmtepompen, biogasopwerking, e-boilers",
        "notes": "Vierverlaten 10 kV blok MS70 heeft 86 MW gevraagd tegenover 86 MW beschikbaar (100% vergeven in getekende offertes; verzwaring 2029); beperkte kalkovencalcinatie-CO₂ bij suikerraffinage.",
    },
    "East Groningen Paper/Board & Starch Cluster": {
        "sector": "C17 Papier & Karton / C10 Zetmeel / C20 Zout",
        "tech": "E-boilers (15–50 MW), hogetemperatuurwarmtepompen, MVR-droging",
        "notes": "Actief agro-industrieel en kartoncluster; Kropswolde (KWD-a/o) heeft 4,2 MW 1e-jaars afnametekort (2026) en 1,8 MW opwektekort (2032) in Bijlage 10.2, terwijl Stadskanaal (SKN-a) 27,5 MW afnametekort kent.",
    },
    "EMMTEC Industry & Business Park (GETEC Park.Emmen)": {
        "sector": "C20 Chemie & Synthetische Vezels",
        "tech": "Transitie van gas-WKK naar 110 kV-netinvoer, e-boilers, mechanische stoomrecompressie, GZI Next-elektrolyser",
        "notes": "Actief chemie- en polymeercluster; Veenoord (VO-a) kent 15,8 MW direct afnametekort in 2026 (29,7 MW in 2035), terwijl Emmen Weerdinge (EMW-a/o) 0,5 MW afnametekort in 2030 (11,0 MW in 2035) en 7,7→65,3 MW opwektekort heeft.",
    },
    "Central Drenthe Dairy & Circular Hub": {
        "sector": "C10 Zuivel & Zetmeel / E38 Afval-naar-energie",
        "tech": "Sproeidroog-e-boilers, MVR-warmtepompen, groengas & H2-elektrolyse",
        "notes": "Attero Wijster omvat biogene en niet-aardgasgebonden afvalverbrandings-CO₂ die via ψ_proc wordt afgetrokken vóór thermische keteltriangulatie.",
    },
    "South-West Drenthe Industrial Estates": {
        "sector": "C17 Karton / C25 Metaal / C29 Automotive",
        "tech": "E-boilers, elektrische lak-/moffelovens, zwaar elektrisch vrachtladen",
        "notes": "Hoogeveen Buitenvaart (Trivium Packaging, Fokker/GKN) ligt in enclave-netbeheerder N.V. RENDO (OS Riegmeer net-op-net achter Enexis/TenneT HGV), terwijl Coevorden (Solidus) en Meppel (Scania) op Enexis MS liggen (+880 MW Enexis_MS_Primary = +785 MW zuiver Enexis MS + +95 MW Enexis/RENDO-corridor).",
    },
    "Twente Salt, Defense & Circular Cluster": {
        "sector": "C20 Chemie / E38 Afval & Energie / C26 Elektronica",
        "tech": "Zout-MVR-elektrificatie, membraanelektrolyse, CCU-aminevangst & waterstof",
        "notes": "Afvalenergiecentrale Twence heeft een hoge biogene/afvalfractie; Hengelo Weideweg (HGLW-a) kent 6,3 MW 1e-jaars afnametekort in 2026 oplopend naar 35,5 MW in 2035 (Hengelo Bolderhoek HGLB-a: 7,6→16,3 MW).",
    },
    "Almelo Enrichment & XL Businesspark Hub": {
        "sector": "C20 Splijtstofverrijking / H52 Logistiek / C27 Elektrotechniek",
        "tech": "Centrifugecascades, GTO collectief EMS + BESS, zwaar e-truckladen & gedeelde zon-PV",
        "notes": "Enexis-congestieonderzoek Almelo Mosterdpot blok MS00-MS40 is ingetrokken (16-05-2024) wegens overdracht van het HS-knelpunt aan TenneT, terwijl lokaal MST Netdeel 1, 2 en 3 (Loopt) en blok MS01 (Afgerond) actief blijven.",
    },
    "Enschede Brewing, High-Tech & Brownfield Cluster": {
        "sector": "C11 Brouwerij / C26-28 Hightech / C22 Herontwikkeling",
        "tech": "Brouwerij-e-boilers & MVR-warmtepompen, hightech cleanrooms, herontwikkeling bedrijventerrein",
        "notes": "Apollo Vredestein sloot de bandenproductie in Enschede definitief in zomer 2026 (aangekondigd apr 2025; ~500 banen; R&D/kantoor blijft); locatie valt onder gemeentelijk voorkeursrecht terwijl Grolsch en Marssteden MS-ruimte benutten.",
    },
    "Regio Zwolle & Hessenpoort Smart Energy Hub": {
        "sector": "H52 Logistiek / C29 Vrachtwagens / C22 Kunststoffen",
        "tech": "20 MW BESS + H2-GO-elektrolyser + CEURZ EMS, megawattladen e-trucks, kunststofextrusie",
        "notes": "Zwolle Hessenweg blok MS00/MS01 heeft 134,0 MW gevraagd tegenover 91,4 MW beschikbaar (42,6 MW tekort; verzwaring 2035); CEURZ-energiehub opereert binnen een collectief plafond van 14,7 MW.",
    },
    "Port of Moerdijk & Chemical Cluster": {
        "sector": "C20 Petrochemie / C23 Glas / C10 Suiker",
        "tech": "Elektrische kraakovens, motoraangedreven compressoren, e-boilers, elektrische glassmeltovens",
        "notes": "IP2026 Zienswijze #80 voegde een apart Enexis 20 kV-station op Moerdijk toe; carbonaatcalcinatie bij Ardagh Glass en stookgas bij Shell vereisen ψ_proc = 0,18 en EF = 62,0 kg/GJ.",
    },
    "Brainport Eindhoven High-Tech & Automotive": {
        "sector": "C28 Halfgeleiderlithografie / C29 Automotive",
        "tech": "EUV-cleanroomfabrieken (+150 MW), assemblage & testen e-trucks, warmtenetten & NOVEX-woningbouw",
        "notes": "Eindhoven West* (EHVW-a) kent 46,9 MW 1e-jaars afnametekort (101,5 MW in 2035) en Eindhoven Oost (EHVO-a) 10,9 MW (59,1 MW in 2035); Project Beethoven en pMIEK Noord-Brabant 2.0 geven prioriteit aan ASML en Brainport.",
    },
    "Kempen Industrial Hubs & Budel Zinc Cluster": {
        "sector": "C24 Non-ferrometalen / C25-28 Maakindustrie",
        "tech": "Flexibele zinkelektrolyse (~160 MW dynamisch afregelbaar), GTO collectieve capaciteitsdeling + BESS + EMS",
        "notes": "Nyrstar stond jan–mei 2024 in onderhoudsstop en startte sep 2026 een strategische heroverweging door hoge HS-nettarieven en afschaffing IKC; Hapert blok A en B is op 19-10-2026 ingetrokken na oplevering HPT-i1* (wachtrij door TenneT 150 kV).",
    },
    "Noordoost-Brabant Agro-Food & Pharma Cluster": {
        "sector": "C10 Voeding & Zuivel / C21 Farmacie / C17 Papier",
        "tech": "E-boilers, hogetemperatuurwarmtepompen, multi-commodity GTO-energiehub, MCS-vrachtladen",
        "notes": "'s-Hertogenbosch Noord (HTN-a) is 1 van de 22 kritieke winterstations in 2025/26 (27 in 2026/27) en 1 van de 4 stations met deelnameplicht CM (Zienswijze #152; 19,2 MW afnametekort in 2026 oplopend naar 107,6 MW in 2035).",
    },
    "West- & Midden-Brabant Manufacturing & Logistics": {
        "sector": "C20 Kunststoffen / C23 Glaswol / C10 Voeding / H52 Logistiek",
        "tech": "Elektrische glaswolsmeltovens, e-boilers, logistieke BESS & grootschalige dak-PV",
        "notes": "SABIC Bergen op Zoom Engineering Thermoplastics is verkocht aan Mutares en op 4 aug 2026 hernoemd tot NexPoint Materials; Saint-Gobain Isover glaswol kent ~15% carbonaat-proces-CO₂.",
    },
    "Chemelot Industrial Park": {
        "sector": "C20 Petrochemie, Kunstmest & Polymeren",
        "tech": "Elektrische naftakrakers (Olefins 4), elektrische compressoraandrijvingen, e-boilers, H2-integratie",
        "notes": "SABIC Olefins 3 definitief gesloten apr 2024; Fuenix Ecogy failliet verklaard jul 2025; Fibrant sloot 3 fabrieken definitief okt 2025; Olefins 4 & polymeren verkocht aan AEQUITA (sep 2026); OCI Nitrogen 50% naar Agrofert (jun 2026); SMR-ammoniaksynthese heeft hoge grondstof-proces-CO₂ (ψ_proc = 0,38).",
    },
    "Central Limburg Mineral Wool & Paper Cluster": {
        "sector": "C23 Steenwol / C17 Papier & Karton / C25 Maakindustrie",
        "tech": "Elektrische vlamboog-steenwolsmeltovens (+100 MW), papierfabriek-e-boilers, 1e reguliere Enexis-GTO op Pannenweg II Nederweert (Station Weert, 26 nov 2025: 14 bedrijven binnen 493 kW GTV)",
        "notes": "Rockwool koepelovens stoken gietcokes (EF = 94–107 kg/GJ) met basalt-/dolomietcalcinatie (gecombineerd ψ_proc = 0,26, EF = 74,0); Roermond systeem X heeft 37,0 MW gevraagd vs. 37 MW beschikbaar (start 19-10-2026, verzwaring 2035).",
    },
    "Noord-Limburg Greenport & Logistics Hub": {
        "sector": "A01 Glastuinbouw / H52 Logistiek / C10 Agro-food",
        "tech": "All-electric kaswarmtepompen & LED-belichting, e-boilers, logistieke dak-PV + BESS",
        "notes": "IP2026 Zienswijze #124 schrapte het €120 mln zonne-/windproject Energielandgoed Wells Meer om maatschappelijke desinvestering te voorkomen; Venray (VENR-o) blijft Limburgs grootste opwek-flexstation in 2035 (48.313 MWh/jr).",
    },
    "Zuid-Limburg Paper, Glass & Materials Cluster": {
        "sector": "C17 Papier / C23 Holglas & Keramiek",
        "tech": "20+ MW e-boiler (Sappi), hybride/elektrische glasovenboosting (O-I), elektrische keramiekovens (Mosa)",
        "notes": "Limmel systeem Noord heeft 48 MW gevraagd tegenover 43 MW beschikbaar (5 MW tekort; start 19-10-2026, verzwaring 2029); O-I holglas en Mosa keramiek hebben ~16% carbonaatcalcinatie-CO₂.",
    },
}

CLUSTER_METHOD_NOTE_NL = "Eigen scenario-inschattingen; bedrijfsinvoer, procesfracties, brandstoffactoren en afleiding zijn niet onafhankelijk gevalideerd. Institutionele bronverwijzingen zijn achtergrond. De 10/20-regel is geen universele wettelijke privacygarantie en rechtvaardigt geen vervangende schattingen."
CLUSTER_METHOD_NOTE_EN = "Authored scenario estimates; plant inputs, process fractions, fuel factors and derivation are not independently validated. Institutional source tags are background. The 10/20 rule is not a universal statutory privacy guarantee and does not validate substituted estimates."

# ==============================================================================
# 3. FULL DUTCH LOCALIZATION FOR ALL 4 DATASETS & 65 SCHEMA COLUMNS
# ==============================================================================
SCHEMAS_NL: Dict[str, Dict[str, Any]] = {
    "stations_matrix": {
        "title": "Enexis HS/MS-onderstations Knelpunten-, Schaarste- & Investeringsmatrix",
        "record_granularity": "119 capaciteitsrecords; Bijlage 10.4 bevat 118 schaarste-entiteiten, met VVL20-status lokaal geërfd van VVL10. De 118 opgeslagen kaartankers zijn coördinatendeduplicatie, geen onafhankelijke terreintelling.",
        "reference_date": "Peildatum 2026-01-01 (Bijlage 10.4 schaarste-opname 2025-09-01) / Gepubliceerd 2026-04-23",
        "primary_source": "Enexis Netbeheer Definitief Investeringsplan 2026–2035 (Bijlage 10.2, 10.3, 10.4 & 10.6) + PDOK Locatieserver v3.1",
        "cols": [
            "Enexis-provincie: Groningen (15), Drenthe (12), Overijssel (31), Noord-Brabant (34) of Limburg (27).",
            "Officiële Enexis HS/MS-stationsnaam. Sterretje '*' duidt op gezamenlijke TenneT-naamgeving of grensstation in IP 2026.",
            "Secundaire Enexis middenspanningsrail(s): 10kV, 20kV, 10/20kV, 10/30kV of 10/50kV.",
            "Unieke Enexis-code voor afnameknelpunt (<STATIONSCODE>-a, bijv. ZLH-a, MDK-a, BUGG-a).",
            "Unieke Enexis-code voor invoedings-/opwekknelpunt (<STATIONSCODE>-o, bijv. ZLH-o, VENR-o).",
            "Eerste kalenderjaar waarin een afnametekort optreedt onder Koersvaste Middenweg (KM), of 'n.v.t.' t/m 2040.",
            "Eerste kalenderjaar waarin een opwektekort optreedt onder KM, of 'n.v.t.'.",
            "Onverzwaard afnametekort in het 1e jaar van optreden (niet-gelijktijdige som = 1.295,5 MW; deel 2026 = 1.252,6 MW).",
            "Onverzwaard opwektekort in het 1e jaar van optreden (niet-gelijktijdige som = 398,1 MW; deel 2026 = 248,7 MW).",
            "Onverzwaard afnametekort op stationsniveau in 2035 onder KM vóór geplande uitbreidingen (som = 2.852,8 MW).",
            "Onverzwaard opwektekort op stationsniveau in 2035 onder KM vóór geplande uitbreidingen (som = 2.228,3 MW).",
            "Lokale Enexis HS/MS-schaarstestatus voor afname: Fase 0 (83), Fase 1 (2), Fase 1a (7), Fase 2 zonder CM (1), Fase 2 met CM (26). Deze lokale telling omvat de van VVL10 geërfde VVL20-status.",
            "Lokale Enexis HS/MS-schaarstestatus voor opwek: Fase 0, Fase 1, Fase 1a, Fase 2 zonder CM of Fase 2 met CM.",
            "Bovenliggende TenneT 110/150 kV-schaarstestatus voor afname: 115/119 stations zitten in 'Fase 2 met CM'. Deze lokale telling omvat de van VVL10 geërfde VVL20-status.",
            "Bovenliggende TenneT 110/150 kV-schaarstestatus voor opwek (invoeding).",
            "Theoretisch jaarlijks benodigd flexibel afnamevolume op dit station in 2026 (som = 586.180 MWh).",
            "Theoretisch jaarlijks benodigd flexibel opwekvolume in 2026 (som = 10.205 MWh; totaal 2026 = 596.385 MWh).",
            "Theoretisch jaarlijks flexibel afnamevolume in 2030 (som = 467.396 MWh).",
            "Theoretisch jaarlijks flexibel opwekvolume in 2030 (som = 38.424 MWh; totaal 2030 = 505.820 MWh).",
            "Resterend jaarlijks flexibel afnamevolume in 2035 na geplande netverzwaringen (som = 521 MWh).",
            "Resterend jaarlijks flexibel opwekvolume in 2035 (som = 89.671 MWh; gedomineerd door Venray en Hapert).",
            "Door schuine streep gescheiden Enexis-uitbreidingscodes (<CODE>-i1) en/of nieuwbouwstations (NB-<CODE>-i1).",
            "Uitvoeringsfase van het investeringsproject: Verkenning, Studie, Opdracht of combinaties.",
            "Geplande gezamenlijke inbedrijfname (IBN) van Enexis en TenneT (bijv. '2029', '2030 / >2035').",
            "Fysieke uitbreidingsmaatregel (HS-veld, HS/MS-trafo, MS-installatie of nieuwbouwstation incl. NB-MSK-i1 okt 2026), inclusief expliciete markering van alle 12 'Tekort MS velden'-stations, VVL20-klantrail en 6 Coteq/RENDO-enclavestations.",
            "WGS84-breedtegraad van opgeslagen OSM-stationsanker; geen bewezen nulmeter- of perceelprecisie.",
            "WGS84-lengtegraad van opgeslagen OSM-stationsanker; provinciale consistentie is geen landmeetkundige verificatie.",
            "RD-X van het opgeslagen anker in meters; geen onafhankelijk ingemeten aansluitpunt.",
            "RD-Y van het opgeslagen anker in meters; geen onafhankelijk ingemeten aansluitpunt.",
            "Opgeslagen OSM-object-ID en naam als herkomst; transformatiecontrole bewijst geen fysieke of elektrische juistheid.",
        ],
    },
    "industrial_clusters": {
        "title": "Industrieclusters en eigen belasting- en elektrificatiescenario’s",
        "record_granularity": "1 rij per belangrijk regionaal industrie-, logistiek- of glastuinbouwcluster in de 5 Enexis-provincies (20 clusters totaal).",
        "reference_date": "Scenarioversie 2024–2026; individuele bedrijfsstatus en transacties vereisen gedateerde broncontrole.",
        "primary_source": "Eigen scenario-invoer met PBL/TNO, NEa, RVO en CES/pMIEK als achtergrond. Plantinvoer en afleiding zijn niet onafhankelijk gevalideerd; geen universele 10/20-privacygarantie.",
        "cols": [
            "Enexis-provincie waarin het industriecluster ligt (Groningen 4, Drenthe 3, Overijssel 4, Noord-Brabant 5, Limburg 4).",
            "Officiële naam van het bedrijventerrein, havencluster of Smart Energy Hub.",
            "Nederlandse vestigingsgemeente(n).",
            "Genoemde bedrijven en transactienotities; identiteit, eigendom en operationele status vereisen individuele gedateerde broncontrole.",
            "CBS Standaard Bedrijfsindeling (SBI 2008, bijv. C20 Chemie, C10 Voeding/Zuivel, C23 Glas/Steenwol, J63 Datacenters).",
            "Fysiek spanningsniveau van de netaansluiting(en): TenneT EHV/HS, particulier GDS en/of Enexis MS-T / MS-D.",
            "Eigen bestaande-belastingsscenario’s met som 2.408 MW; geen gemeten of gevalideerde gelijktijdige basis-/pieklast.",
            "Eigen extra-vraagscenario’s met som 9.640 MW; geen geverifieerde projecten, transportcontracten of gelijktijdige netvraag.",
            "Aangenomen proces-CO₂-fractie voor gevoeligheidsanalyse; plantvalidatie ontbreekt. Biogene verbranding is niet per definitie niet-energetisch.",
            "Aangenomen brandstofemissiefactor voor gevoeligheidsanalyse; bedrijfsmix en gewichten zijn niet gevalideerd.",
            "Kandidaattechnologieën binnen het scenario; geen bevestigde aanschaf of gerealiseerde inzet.",
            "Aangenomen stationsassociaties; naam- en kaartcontrole bewijst geen elektrische connectiviteit.",
            "Eigen status- en transactienotities die afzonderlijke gedateerde primaire broncontrole vereisen.",
            "Institutionele achtergrondtags; geen vervanging voor rijgebonden broncitaten en invoerrecords.",
            "Scheidt expliciet TenneT_EHV_HS_Direct (1), Private_GDS_TenneT_Coupled (3), Mixed_TenneT_HS_and_Enexis_MS (11) en Enexis_MS_Primary (5).",
            "Eigen bandbreedte rond existing_load_mw_est; geen statistisch betrouwbaarheidsinterval of gevalideerde slimme-meterschatting.",
            "Historische methodenotitie; invoer en voorwaartse afleiding moeten nog worden geverifieerd. Privacybeperkingen valideren geen vervangende schattingen.",
            "Gegeocodeerde breedtegraad van illustratief park-/fabrieksanker; geen elektrisch aansluitpunt.",
            "Gegeocodeerde lengtegraad van illustratief park-/fabrieksanker; geen elektrisch aansluitpunt.",
            "Nederlandse Rijksdriehoeks-X-coördinaat in meters.",
            "Nederlandse Rijksdriehoeks-Y-coördinaat in meters.",
            "Officiële Kadaster/PDOK-objectcode en straat-/parknaam.",
        ],
    },
    "province_polygons": {
        "title": "Officiële Kadaster / CBS Nederlandse Provinciegrenzen MultiPolygonen (2024)",
        "record_granularity": "12 Nederlandse provincies (5 Enexis-verzorgingsprovincies + 7 omliggende contextprovincies).",
        "reference_date": "2024-01-01 (CBS/Kadaster Gebiedsindelingen 2024)",
        "primary_source": "PDOK / Kadaster / CBS WFS gebiedsindelingen:provincie_gegeneraliseerd",
        "cols": [
            "Coördinatenreferentiesysteem ('EPSG:4326').",
            "Officiële datasettitel ('Kadaster / CBS Gebiedsindelingen 2024 WFS (provincie_gegeneraliseerd)').",
            "Directe GetCapabilities WFS-service-URL.",
            "Koppeling van alle 12 provincienamen aan gesloten polygoonringen voor vormgetrouwe SVG-projectie en punt-in-polygoon controle.",
        ],
    },
    "audit_and_solutions_ledgers": {
        "title": "Primair Bronverificatieregister (48 Bronnen) & Oplossingencatalogus in 3 Niveaus (33 Items)",
        "record_granularity": "1 record per geverifieerde kwantitatieve claim/bron (AUD-01..AUD-48) en 1 record per oplossing/pilot/R&D-spoor (SOL-01..12, TRL-01..12, RND-01..09).",
        "reference_date": "Live geverifieerd op 2026-10-25",
        "primary_source": "Enexis Netbeheer, Enexis Groep, TenneT, ACM, Staatscourant, GOPACS, Netbeheer Nederland, RVO, LAN, ElaadNL, Gasunie/Hynetwork, PBL/TNO, NEa, CBS, Kadaster/PDOK, KNMI",
        "cols": [
            "Unieke sleutel: AUD-01..AUD-48 voor bronverificatie; SOL-01..12, TRL-01..12, RND-01..09 voor de oplossingencatalogus.",
            "Volwassenheidsniveau ('Operationeel op schaal', 'In praktijkpilot', 'Kansrijk R&D-spoor') en vakdomein.",
            "Exact werkingsmechanisme of kwantitatieve claim zonder ongefundeerde extrapolatie.",
            "Gemeten of fysisch gesimuleerd effect (bijv. '542 MW in 2025 + 219 MW H1 2026', '~1.300 MW opwek', '112,8% → 67,5% kabelbelasting').",
            "Specifiek Enexis-spanningsniveau (HS/MS, MS-T/MS-D, MS/LS, LS 400 V) en geadresseerde wachtrij/knelpuntstations.",
            "Exacte ondertekenings-, publicatie-, peil- of pilotdatum.",
            "Verificatiestatus die primaire brongetrouwheid en HTTP 200-bereikbaarheid bevestigt.",
            "Exacte documenttitel, Bijlage-/Tabel-/paginanummer of innovatieprojectpagina.",
            "Directe institutionele primaire URL zonder gebroken verwijzingen.",
        ],
    },
}
