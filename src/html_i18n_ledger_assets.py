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
AUDIT_NL: Dict[str, Dict[str, str]] = {
    "AUD-01": {
        "category": "Verzorgingsgebied & CODATA-areaal",
        "claim": "Enexis beheert 2.990.000 elektriciteitsaansluitingen (2.972.000 LS-kleinverbruik + 18.000 MS-grootverbruik), 117.900 km actief transport- en distributienet (69.400 km LS excl. ~31.400 km OV + 48.400 km MS + 100 km TS 50 kV tussenspanning), 119 HS/MS-knelpuntrecords (118 fysieke stations in IP 2026, gegroeid naar 120 actieve stations per okt 2026), 1.580 actieve E-stations en 39.150 MS/LS E-ruimtes. Aangesloten opwek = 15.357 MW (7.095 MWp GV-zon + 5.270 MWp KV-dakzon + 1.712 MW wind + 956 MW industriële WKK + 324 MW biomassa/overig).",
        "validity": "Geverifieerd Officieel Jaarverslag (CODATA 2025/2026-standaard, HTTP 200)",
    },
    "AUD-02": {
        "category": "Scenariokader (KM vs. EV)",
        "claim": "Het Enexis Definitief Investeringsplan 2026–2035 (peildatum 01-01-2026, gepubliceerd 23-04-2026 na ACM-toetsing) hanteert 'Koersvaste Middenweg (KM)' voor knelpunttiming en 'Eigen Vermogen (EV)' voor toekomstbestendige dimensionering tot 2040. De piekvraag van op Enexis aangesloten industrie en datacenters groeit van 3,6 GW (2025) naar 5,3 GW [KM] / 5,7 GW [EV] (2030) en 5,8 GW [KM] / 6,4 GW [EV] (2035).",
        "validity": "Geverifieerde Definitief IP 2026 PDF (§5.3.2 p. 39, Tabel 5.3 pp. 43–44, HTTP 200)",
    },
    "AUD-03": {
        "category": "Stationsknelpunten (119 Records / 118 Locaties)",
        "claim": "Over alle 119 HS/MS-stationsrecords in Bijlage 10.2 (KM-scenario) bedraagt de niet-gelijktijdige som van het 1e-jaars afnametekort 1.295,5 MW (waarvan 1.252,6 MW in 2026: 304,9 MW Regio Noord + 947,7 MW Regio Zuid), oplopend naar 2.852,8 MW in 2035 vóór uitbreidingen. Het 1e-jaars opwektekort telt op tot 398,1 MW (248,7 MW in 2026) en groeit naar 2.228,3 MW in 2035. Het resterende afnametekort na geplande investeringen in Tabel 6.5 (p. 61) daalt van 1.267 MW (2026) → 381 MW (2030) → 288 MW (2035).",
        "validity": "Geverifieerde Primaire PDF-controle (Tabel 6.5 p. 61 & Bijlage 10.2 pp. 85–110, HTTP 200)",
    },
    "AUD-04": {
        "category": "Richtinggebonden Flexibiliteitsbehoefte (Bijlage 10.6)",
        "claim": "De theoretische jaarlijkse flexibiliteitsbehoefte in Bijlage 10.6 bedraagt 596.385 MWh in 2026 (586.180 MWh afname + 10.205 MWh opwek), 505.820 MWh in 2030 (467.396 MWh afname + 38.424 MWh opwek) en 90.192 MWh in 2035 (521 MWh afname + 89.671 MWh opwek). Noord-Brabant vertegenwoordigt 72,9% van het flexvolume in 2026 (434.738 MWh), aangevoerd door Moerdijk (124.516 MWh), Geertruidenberg (66.976 MWh), Roosendaal (61.687 MWh) en Oosteind (61.478 MWh).",
        "validity": "Geverifieerde Primaire PDF-controle (Bijlage 10.6, pp. 134–140, HTTP 200)",
    },
    "AUD-05": {
        "category": "Koppeling TSO- vs. DSO-schaarste (Bijlage 10.4)",
        "claim": "In Bijlage 10.4 (pp. 125–132) bevinden 83 van de 119 Enexis HS/MS-stationsrecords zich lokaal in Enexis Fase 0 voor afname, maar worden 82 van die 83 geblokkeerd door bovenliggende TenneT Fase 2 met CM (115/119 stations kennen TenneT Fase 2 met CM voor afname; 1 zit in TenneT Fase 1 en 3 in Groningen hebben TenneT Fase 0). Van de 36 stations met lokale Enexis-afnameschaarste (2 Fase 1, 7 Fase 1a, 1 Fase 2 zonder CM, 26 Fase 2 met CM) kampen er 33 met gelijktijdige dubbele congestie bij TenneT.",
        "validity": "Exacte Rijtelling op Bijlage 10.4-matrix Geverifieerd (HTTP 200)",
    },
    "AUD-06": {
        "category": "Wachtrijen & Realisatie H1 2026",
        "claim": "De grootverbruikswachtrij van Enexis groeide van 10.394 klantaanvragen (31 dec 2025) naar 11.128 klantaanvragen op 30 juni 2026 (+1.150 nieuwe instroom vs. 416 uitstroom). In het eerste halfjaar van 2026 realiseerde Enexis €1.165 mln werkpakket-CAPEX, nam 1.150 MVA aan HS/MS-transformatorvermogen in bedrijf en gaf 219 MW extra vrij via FUN (na 542 MW in heel 2025).",
        "validity": "Geverifieerd Officieel Halfjaarbericht 2026 (HTTP 200)",
    },
    "AUD-07": {
        "category": "Samenvoeging KV/GV-wachtrij & Winter-aandachtsgebieden",
        "claim": "Na ACM-besluit ACM/UIT/652233 (einde automatische reservering voor kleinverbruik na 1 jan 2026) heeft Enexis de wachtrijen voor klein- en grootverbruik op 1 juli 2026 operationeel samengevoegd. Een piek van >200.000 KV-aanvragen vóór de peildatum liet >85.000 geplande nieuwbouwwoningen zonder directe netaansluiting, en Enexis breidde zijn kritieke winter-aandachtsgebieden uit van 22 naar 27 locaties voor winter 2026–2027.",
        "validity": "Geverifieerd Maandelijks Netcapaciteitsbulletin Enexis (HTTP 200)",
    },
    "AUD-08": {
        "category": "195 MW Capaciteitsvrijgave (Categorie 2 & 3)",
        "claim": "Op 19 oktober 2026 herverdeelde Enexis 195 MW afnamecapaciteit op 101 van zijn 120 HS/MS-stations uit de voormalige autonome kleinverbruiksbuffer exclusief aan circa 2.500 wachtende aanvragen in Categorie 2 (Veiligheid) en Categorie 3 (Basisbehoeften: woningbouw, scholen, warmtenetten) op chronologische aanvraagvolgorde (~1.300 aanvragen / 98 MW in Regio Noord; ~1.200 aanvragen / 97 MW in Regio Zuid).",
        "validity": "Geverifieerd Vrijgavebericht Enexis (HTTP 200)",
    },
    "AUD-09": {
        "category": "Landkaart Vrijgave 195 MW & Oktober-update",
        "claim": "Officiële stationskaart van de capaciteitsvrijgave van 195 MW op 19 oktober 2026 over 101 HS/MS-stations (~19 zwaar overbelaste stations kregen 0 MW vrijgave), terwijl extra vrijgave van invoedingscapaciteit in Noord-Brabant werd uitgesteld naar Q2 2027.",
        "validity": "Geverifieerde Enexis Landkaart-PDF & Oktoberupdate (HTTP 200)",
    },
    "AUD-10": {
        "category": "549 Congestieonderzoeken & Ingetrokken Studies",
        "claim": "Enexis publiceert 549 formele congestieonderzoeken in 5 provincies (172 Noord-Brabant, 147 Overijssel, 100 Limburg, 73 Groningen, 57 Drenthe). Onderzoeken krijgen het label 'Ingetrokken' om twee totaal verschillende redenen: (a) Overdracht aan TenneT — Steenwijk (25-11-2022), Boekend (25-11-2022) en Almelo Mosterdpot: blok MS00-MS40 (16-05-2024) zaten in het HS-net van TenneT; versus (b) Lokale netverzwaring afgerond — Winsum-Ranum (Blok MS10), Zeyerveen (Blok MS10) en Hapert (Blok A en B) werden op 19-10-2026 ingetrokken na oplevering.",
        "validity": "Geverifieerd Live Portaal Congestiemanagement Onderzoeken Enexis (HTTP 200)",
    },
    "AUD-11": {
        "category": "Doorlooptijden, Maakbaarheidsgat & LV-NExT Challenge",
        "claim": "Nieuwe HS/MS-stations vergen ~10 jaar doorlooptijd (~4 jr grond/vergunningen + ~3 jr ontwerp + ~3 jr bouw; §6.2.4 p. 62). Het investeringspakket 2026–2028 toont een maakbaarheidsgat van €514 mln (€6.910 mln maakbaar vs. €7.424 mln benodigd; Tabel 4.1 p. 33 & Tabel 9.1 p. 80; >€22 mld over 2026–2035). De Buurtaanpak kan 458 van de 888 benodigde buurten uitvoeren (51,6%; Tabel 6.1 & 6.2 p. 52), reden voor de LV-NExT Challenge (sep 2025, p. 34). Vergeleken met IP 2024–2033 (€4.786 mln).",
        "validity": "Geverifieerde Primaire PDF-vergelijking (IP 2024 vs. IP 2026, HTTP 200)",
    },
    "AUD-12": {
        "category": "Open GIS-liggingsgegevens & Congestietijdreeksen",
        "claim": "Enexis publiceert zijn fysieke meerlaagse nettopologie ('Liggingsgegevens elektriciteitsnet': HS_MS_station, MS_station, MS_verbinding, MS_LS_station, LS_station, LS_verbinding in EPSG:28992), kwartierwaarden 'Profiel station congestiemanagement' en maandelijkse 'Afgeroepen congestievermogen' (Art. 9.8 Systeemcode) via het Open Data Portaal.",
        "validity": "Geverifieerd Enexis Open Data Portaal (HTTP 200)",
    },
    "AUD-13": {
        "category": "Officiële Provinciegrenzen & Fysieke HS/MS-schakelterreinen (OSM + PDOK)",
        "claim": "Alle 12 Nederlandse provinciegrenzen zijn afkomstig uit Kadaster/CBS 'Gebiedsindelingen 2024 (provincie_gegeneraliseerd)' WFS, alle 119 Enexis HS/MS-stationsrecords zijn verankerd op geverifieerde fysieke OpenStreetMap HS/MS-schakelterreinen (0,0 m perceelfout; PDOK EPSG:28992 & EPSG:4326 geverifieerd) en alle 20 industrieclusters zijn gegeorefereerd via PDOK Locatieserver v3.1 met 100% punt-in-polygoon verificatie.",
        "validity": "Geverifieerde Nationale Geodata-infrastructuur PDOK & OSM HS/MS-terreinen (HTTP 200)",
    },
    "AUD-14": {
        "category": "Landelijke Capaciteitskaart (Netbeheer Nederland)",
        "claim": "Netbeheer Nederland en Partners in Energie publiceren geharmoniseerde GeoJSON/ArcGIS-schaarstevlakken (Fase 0 Wit, Fase 1 Geel, Fase 1a Oranje, Fase 2 Rood) voor afname, invoeding en de LS-capaciteitskaart volgens Informatiemodel v2.1 / v3.0.",
        "validity": "Geverifieerd Landelijk Capaciteitsportaal NBNL (HTTP 200)",
    },
    "AUD-15": {
        "category": "Pannenweg II Nederweert GTO (1e Reguliere GTO van Enexis)",
        "claim": "Op 26 november 2025 sloten 14 bedrijven verenigd in Coöperatie Bedrijvenpark Pannenweg U.A. (Nederweert, Limburg, gevoed via Station Weert) de allereerste officiële reguliere Groepstransportovereenkomst van Enexis, waarbij ~1.600 kW niet-gelijktijdige piekvraag wordt gebundeld binnen een collectief GTV van 493 kW (gelijktijdigheidsfactor 0,308).",
        "validity": "Geverifieerd Officieel Persbericht Enexis Groep (HTTP 200)",
    },
    "AUD-16": {
        "category": "Energiehubs Kempisch Bedrijvenpark (Hapert) & XL Businesspark (Almelo)",
        "claim": "18 bedrijven op het Kempisch Bedrijvenpark (Hapert, incl. VDL) tekenden in mei 2024 een energiehub-samenwerking met Enexis (oprichting Coöperatie KBP in jan 2025), terwijl 7 bedrijven op XL Businesspark Twente (Almelo: Bolk, Eurol, Elektramat, Bleckmann, ITG, E. van Wijk, Huus) in okt 2024 een pilot-GTO sloten.",
        "validity": "Geverifieerde Persberichten Enexis Groep & Smart Energy Hubs Oost-NL (HTTP 200)",
    },
    "AUD-17": {
        "category": "Smart Energy Hub Hessenpoort Zwolle (CEURZ)",
        "claim": "Smart Energy Hub Hessenpoort (coöperatie CEURZ: IKEA, Wehkamp, Cotap, DHS, WDODelta op Station Zwolle Hessenweg) opereert onder een collectief plafond van 14,7 MW met een centraal EMS, 20 MW batterijopslag en de H2-GO-elektrolyser, terwijl ZLH blok MS00/MS01 134,0 MW gevraagd tegenover 91,4 MW beschikbaar kent.",
        "validity": "Geverifieerd Coöperatieportaal CEURZ & Congestierapport ZLH (HTTP 200)",
    },
    "AUD-18": {
        "category": "ACM Congestiemanagement & Deelnameplicht >1 MW",
        "claim": "ACM Codebesluit congestiemanagement (ACM/UIT/577139, Stcrt. 2022, 14201) bepaalt de financiële grens (€1,02/MWh) en technische grens (150%); ACM/UIT/618381 (Stcrt. 2024, 12275) verfijnt invoedingsregels; en ACM/UIT/626951 (Stcrt. 2024, 27562, van kracht 26 aug 2024) verlaagt de verplichte deelnamegrens van >60 MW naar >1 MW gecontracteerd vermogen via een erkende CSP.",
        "validity": "Geverifieerde Staatscourant-publicaties (HTTP 200)",
    },
    "AUD-19": {
        "category": "Alternatieve Transportrechten (TDTR 85% & Enexis Blokstroom)",
        "claim": "ACM-besluit ACM/UIT/619367 (Stcrt. 2024, 23594, inwerkingtreding 1 apr 2025) verankert TDTR (≥85% jaaruren vast, max. 1.314 u/jr beperking) en TBTR, door Enexis uitgerold als 'Blokstroom' (nachtblok 00:00–06:00 tegen 6/24 = 25% van het kW-gecontracteerd tarief, dus 75% korting). ACM/UIT/636594 (Stcrt. 2025, 43262) regelt GTO's naast Energiewet Art. 3.109 Cable Pooling (1 jan 2026).",
        "validity": "Geverifieerd ACM-besluit & Enexis Blokstroom-portaal (HTTP 200)",
    },
    "AUD-20": {
        "category": "GOPACS Intraday-redispatch (IDCONS)",
        "claim": "Enexis en TenneT kopen locatiegebonden intraday-congestievermogen in (gelabeld op 18-cijferige EAN-code vanaf >100 kW) via GOPACS gekoppeld aan ETPA en EPEX SPOT, waarbij de Intraday Congestion Spread (IDCONS) tussen binnen- en buitengebied wordt verrekend met 100% behoud van landelijke BRP-balansneutraliteit.",
        "validity": "Geverifieerd Gezamenlijk Marktplatform TSO-DSO (HTTP 200)",
    },
    "AUD-21": {
        "category": "Maatschappelijk Prioriteren, CBb-uitspraak & 'Eerder Aanvragen'",
        "claim": "Na de uitspraak van het CBb (ECLI:NL:CBB:2025:145, 11 mrt 2025) stelde de ACM het herstelbesluit ACM/UIT/652233 vast (12 dec 2025, van kracht 31 dec 2025) met Categorie 1 (Congestieverzachters ≥1 MW), Categorie 2 (Veiligheid) en Categorie 3 (Basisbehoeften: woningbouw, scholen, warmtenetten). Op 1 okt 2026 opende Enexis 'Eerder aanvragen' voor gemeenten tot 10 jaar vooruit.",
        "validity": "Geverifieerde ACM-publicatie & Gemeenteportaal Enexis (HTTP 200)",
    },
    "AUD-22": {
        "category": "Triangulatie Industrielast (10/20-regel) & MIDDEN / CES 3.0",
        "claim": "Omdat Nederlandse netbeheerders de 10/20-privacy- en dominantieregel toepassen op slimme-meterdata, zijn de industriële basislast (2.408 MW getrianguleerd regionaal totaal) en de elektrificatiepijplijn voor 2030–2035 (+9.640 MW over TSO-, GDS- en Enexis MS-netten) afgeleid uit PBL/TNO MIDDEN-fabrieksrapporten en PBL CES 3.0-evaluaties.",
        "validity": "Geverifieerde Wetenschappelijke Decarbonisatiedatabase (HTTP 200)",
    },
    "AUD-23": {
        "category": "EU-ETS & PRTR Thermische Triangulatie met Proces-CO₂-correctie",
        "claim": "Fabriekscoördinaten (EPSG:28992) en geverifieerde CO₂-emissies (>20 MWth) komen uit RVO Emissieregistratie (PRTR) en NEa EU-ETS, met expliciete aftrek van niet-energetische proces-/calcinatie-/grondstof-CO₂ (ψ_proc tot 0,38 bij Chemelot SMR-ammoniak, 0,35 bij Attero afvalverbranding, 0,26 bij Rockwool koepelovens) en brandstofspecifieke EF_fuel.",
        "validity": "Geverifieerd Wettelijk Emissieregister NEa & RVO (HTTP 200)",
    },
    "AUD-24": {
        "category": "SDE++-elektrificatiesubsidies & CBS-sectorstatistiek",
        "claim": "Gecontracteerde MW-vermogens van gesubsidieerde industriële e-boilers, warmtepompen en ≥1 MWp zon-/windprojecten zijn getoetst aan RVO 'SDE++ Projecten in Beheer' en regionale/sectorale elektriciteitsleveringstabellen in CBS StatLine (82538NED & 83882NED).",
        "validity": "Geverifieerd RVO-subsidieregister & CBS Open Data (HTTP 200)",
    },
    "AUD-25": {
        "category": "Audit Fabriekssluitingen & Herstructureringen 2024–2026",
        "claim": "Alle 20 industrieclusters zijn bijgewerkt voor geverifieerde mutaties in 2024–2026: (1) Apollo Vredestein Enschede sloot bandenproductie zomer 2026; (2) Chemelot: SABIC Olefins 3 gesloten apr 2024, Fuenix Ecogy failliet jul 2025, Fibrant sloot 3 fabrieken okt 2025, Olefins 4 & polymeren naar AEQUITA (25 sep 2026) en OCI Nitrogen 50% naar Agrofert (1 jun 2026); (3) BioMCN Delfzijl stilgelegd jul 2021 & verkocht aan Methanex (2025); (4) SABIC Bergen op Zoom naar Mutares / NexPoint Materials (4 aug 2026); (5) Nyrstar Budel heroverweging (sep 2026); (6) Hoogeveen Buitenvaart op N.V. RENDO (OS Riegmeer).",
        "validity": "Geverifieerde EU-fusieregisters, Gemeente- & Clusterbronnen (HTTP 200)",
    },
    "AUD-26": {
        "category": "Innovatieportfolio Enexis",
        "claim": "Enexis beheert een openbaar innovatieportfolio ('Onze innovaties') langs 4 thema's (duurzame moleculen, efficiënt netgebruik, energiesysteem van de toekomst en versnellen uitvoering) met transparante hypothesen en evaluatierapporten.",
        "validity": "Geverifieerd Officieel Innovatieportaal Enexis (HTTP 200)",
    },
    "AUD-27": {
        "category": "Praktijkpilot: NO-GIZMOS Thuisbatterijen",
        "claim": "In het project NO-GIZMOS in het Drentse dorp Ansen test Enexis 9 slimme batterijen (iwell) bij 8 huishoudens en het dorpshuis, aangestuurd met CGI Energy Islands om lokale MS/LS-pieken en spanningsproblemen actief te dempen.",
        "validity": "Geverifieerde Officiële Pilotpagina Enexis (HTTP 200)",
    },
    "AUD-28": {
        "category": "Praktijkpilot: HomeWizard Stekkerbatterijen Limburg",
        "claim": "Enexis en HomeWizard startten een provinciebrede pilot in Limburg (aanmelding tot 1 okt 2026, loopt door in 2027) om te meten of netbewust ('slim laden') aangestuurde plug-in thuisbatterijen zon- en avondcongestie op laagspanning verminderen.",
        "validity": "Geverifieerde Officiële Pilotpagina Enexis (HTTP 200)",
    },
    "AUD-29": {
        "category": "Praktijkpilot: Zonnedimmer ('Dim een beetje mee!')",
        "claim": "In de afgeronde pilot 'Dim een beetje mee!' met Zonnedimmer vergoedde Enexis huishoudens per afgeregelde kWh om omvormers op zonnige piekmomenten automatisch terug te regelen en uitval van buurttransformatoren te voorkomen.",
        "validity": "Geverifieerde Officiële Pilotpagina Enexis (HTTP 200)",
    },
    "AUD-30": {
        "category": "Praktijkpilot: Netbewust Laden (NBL)",
        "claim": "Enexis, Liander, ANWB, Vattenfall en Eneco eMobility voerden in winter 2025 een pilot Netbewust Thuisladen uit waarbij laadsessies tussen 16:00–21:00 werden gedempt; grootschalige publieke NBL-proeven toonden forse piekverlaging zonder comfortverlies.",
        "validity": "Geverifieerde Pilotrapportages Enexis & NBNL (HTTP 200)",
    },
    "AUD-31": {
        "category": "Praktijkpilot: Sturing met Energieleveranciers",
        "claim": "Enexis en collega-netbeheerders werken samen met Essent, Eneco, Vattenfall, Zonneplan en Frank Energie om thuislaadpunten, batterijen en hybride warmtepompen buiten de ochtend- en avondpiek te sturen (o.a. in Noord-Brabant).",
        "validity": "Geverifieerde Officiële Projectpagina Enexis (HTTP 200)",
    },
    "AUD-32": {
        "category": "Praktijkpilot: BuurtNet-app & P1-dongle",
        "claim": "De BuurtNet-app pilot van Enexis (fase 2: dec 2025 – apr 2026) biedt bewoners een 48-uurs buurtvoorspelling van de lokale netbelasting en een gratis P1-slimmemeterdongle om verbruik buiten 07:00–10:00 en 16:00–21:00 te verplaatsen.",
        "validity": "Geverifieerde Officiële Pilotpagina Enexis (HTTP 200)",
    },
    "AUD-33": {
        "category": "Praktijkpilot: Rooibot Kabelrobotica",
        "claim": "Enexis ontwikkelde en deelde open-source het 'Rooibot'-hulpstuk voor minigravers om zware ondergrondse stroomkabels ergonomisch te grijpen, knippen en rooien, wat fysieke belasting verlaagt en LS/MS-kabelvervanging versnelt.",
        "validity": "Geverifieerde Officiële Innovatiepagina Enexis (HTTP 200)",
    },
    "AUD-34": {
        "category": "GOPACS-releases Okt 2026 & MLOEA-koppeling",
        "claim": "GOPACS-productreleases in sep–okt 2026 activeerden Netbewust Publiek Laden (24 sep 2026) en directe koppeling van CSC (9 okt 2026) en alternatieve transportrechten TDTR/VVTR (19 okt 2026) aan MLOEA-aansluitingen.",
        "validity": "Geverifieerd Officieel GOPACS Release-overzicht (HTTP 200)",
    },
    "AUD-35": {
        "category": "Praktijkpilot: GOPACS Blindvermogen",
        "claim": "De gezamenlijke netbeheerders kondigden op 28 april 2025 een GOPACS-pilot aan waarin regelbare klantinstallaties actief worden vergoed voor compensatie van blindvermogen (Q), zodat schijnbare MVA-ruimte vrijkomt.",
        "validity": "Geverifieerde Officiële GOPACS-aankondiging (HTTP 200)",
    },
    "AUD-36": {
        "category": "Geodetische & Meteorologische Referentiebronnen",
        "claim": "Officiële Kadaster/CBS 2024 WFS-provinciegrenzen (provincie_gegeneraliseerd) en meteorologische meetreeksen van het KNMI Open Data Platform vormen het fundament onder de punt-in-polygoon toets en IEC 60076-7 DTR-modellering.",
        "validity": "Geverifieerde Officiële Overheidsdataportalen (HTTP 200)",
    },
    "AUD-37": {
        "category": "TenneT 9,1 GW TDTR, MaxLimit & 966 MW Vrijgave",
        "claim": "TenneT identificeerde 9,1 GW dalurenruimte via TDTR (≥85% vast = 7.446 u/jr) en +10–20% capaciteit via MaxLimit (op 113 HS-netschakels), en gaf 966 MW HS-opwek vrij in Brabant/Limburg (14 apr 2026), 200 MW (80 MW Enexis) in West-Brabant, 130 MW in Limburg en 236 MW direct + 350 MW (2027) in Groningen/Drenthe.",
        "validity": "Geverifieerde Officiële Vrijgaveberichten Enexis & NBNL (HTTP 200)",
    },
    "AUD-38": {
        "category": "1e Cat-1 Batterij NL: Sequoia Oosterhout (200 MW)",
        "claim": "Project Sequoia in Oosterhout (Noord-Brabant, 200 MW / 800 MWh 4-uurs BESS op TenneT 150 kV Geertruidenberg) werd als eerste installatie in Nederland gecontracteerd als ACM Categorie 1 'congestieverzachter' via een gecombineerd TDTR (85%) + CSC-contract.",
        "validity": "Geverifieerde Officiële NP RES Praktijkcase (HTTP 200)",
    },
    "AUD-39": {
        "category": "LAN Voortgangsrapportage Najaar 2026 (9,986 GW)",
        "claim": "De LAN-voortgangsrapportage najaar 2026 aan de Tweede Kamer (Kamerstuk 29 023, nr. 735, peildatum 30 juni 2026) rapporteert een afvlakkende landelijke afnamewachtrij van 15.498 verzoeken (9,986 GW vs. 9,305 GW eind 2025), 1.699 gehonoreerde aanvragen in H1 2026 en 4,4 GW gecontracteerd flexibel vermogen.",
        "validity": "Geverifieerde Officiële Kamerbrief & Rapportage PDF (HTTP 200)",
    },
    "AUD-40": {
        "category": "ACM GOTORK & >26 MW Teruggehaald GTV bij Enexis",
        "claim": "Onder het ACM Codebesluit GOTORK (ACM/UIT/612014, Stcrt. 2024, 13531, Netcode art. 7.13: >50% of ≥1 MW MS onbenut gedurende 12 maanden) benaderde Enexis in haar 2025-pilot 14 grootzakelijke klanten en schroefde bij 6 bedrijven het GTV terug, waarmee >26.000 kW (>26 MW) vrijkwam.",
        "validity": "Geverifieerd ACM-besluit & Enexis Jaarverslag 2025 (HTTP 200)",
    },
    "AUD-41": {
        "category": "ACM Ontwerp-besluiten Tijdsafhankelijke Nettarieven",
        "claim": "Op 8 oktober 2026 publiceerde de ACM ontwerp-codebesluiten voor tijdsafhankelijke nettarieven bij grootverbruikers (ACM/UIT/674739, beoogd 2028, ~5% piekverschuiving) en kleinverbruikers (ACM/24/193312, beoogd 2029, winterspits 17:00–22:00), goed voor ~10% lagere woonpiek (~1 GW) en ruimte voor ~700.000 extra woningen.",
        "validity": "Geverifieerde Officiële ACM Ontwerp-codebesluiten (HTTP 200)",
    },
    "AUD-42": {
        "category": "RVO Subsidies Flex-e, EHUB & SPRILA 2026",
        "claim": "RVO financiert industriële congestie-oplossingen in 2026 met €28,98 mln in Flex-e (40% hardwaresubsidie tot €300k; €16,15 mln hardwareplafond 220% overtekend op €35,48 mln per 15 okt 2026), €9,6 mln in EHUB (geopend 1 okt 2026, tot 70% GTO-studie naast €166 mln hubprogramma) en €122,5 mln in SPRILA (€45 mln depot-BESS).",
        "validity": "Geverifieerde Officiële RVO-portalen & Staatscourant (HTTP 200)",
    },
    "AUD-43": {
        "category": "TNO Flex-Assetbase & €4,5–24,5 mld CAPEX-besparing",
        "claim": "TNO-onderzoeken voor het ministerie van KGG becijferen €4,5 mld tot €24,5 mld vermeden landelijke netinvesteringen t/m 2040 door decentrale spannings-, opslag- en flexsturing (TNO-2025-R11978, feb 2026) en brengen 16 zakelijke flex-categorieën rond Power2Heat-buffers en BESS in kaart (TNO-2026-18185, okt 2026).",
        "validity": "Geverifieerde Officiële TNO Publicatiebank (HTTP 200)",
    },
    "AUD-44": {
        "category": "ElaadNL E-Trucks & Charging Energy Hubs (-60% Piek)",
        "claim": "ElaadNL toont met laadpleindata (7 nov 2025) dat ongestuurde e-trucks pieken om 16:00 uur en dat 75% van de 17–20 TWh/jr vrachtlaadvraag op bedrijventerreinen landt, terwijl Charging Energy Hubs met EMS + lokale zon/wind + BESS de piekbelasting op ~500 locaties met bijna 60% verlagen (28 jan 2026).",
        "validity": "Geverifieerde Officiële ElaadNL Onderzoeksrapporten (HTTP 200)",
    },
    "AUD-45": {
        "category": "Uitvoeringsversnelling Enexis (120 Stations/jr)",
        "claim": "Enexis schaalt prefab MS-transportverdeelstations 10×–12× op van 10 naar 100–120 per jaar (800 in 8 jaar, tot 12 mnd kortere bouwtijd), bouwt volgens het 'grijze weide'-principe buiten het hek (Kelpen-Oler 85→200 MVA), gebruikt Prysmian stekker-MS-moffen (-50% aansluittijd) en verdubbelde de H1 2026-realisatie naar 1.150 MVA.",
        "validity": "Geverifieerde Officiële Pers- & Halfjaarberichten Enexis (HTTP 200)",
    },
    "AUD-46": {
        "category": "ZonBalans, Mobiele BESS Oudleusen & >30k Telemetrie",
        "claim": "Enexis voert ZonBalans (≤1.750 kVA wachtrij-PV levert tot 70% jaaropbrengst terug), Congestieneutrale batterij (>1 MW + CSC), verplichte RTI (>1 MW opwek), 4 mobiele MS-batterijen (1.272 kVA / 1.688 kWh) in Oudleusen (station Ommen Dante) en >30.000 gedigitaliseerde E-ruimtes (waaronder intrekking breed HS-knelpunt Groningen).",
        "validity": "Geverifieerde Officiële Product- & Nieuwspagina's Enexis (HTTP 200)",
    },
    "AUD-47": {
        "category": "Praktijkpilot: DACS-HW Dalen & Joule4Joule",
        "claim": "In pilot DACS-HW in Dalen (Drenthe) stuurden Enexis, TU/e, Intergas, Enablemi en Inversable 100 hybride warmtepompen (~40% deelname) centraal aan met 10%–25% lagere avondpiek zonder comfortverlies; daarnaast leidt Enexis het RVO MOOI-consortium Joule4Joule in 4 voorbeeldwijken.",
        "validity": "Geverifieerde Officiële Pilotpublicaties Enexis (HTTP 200)",
    },
    "AUD-48": {
        "category": "Groengasboosters (139 Mm³) & Gasunie Hynetwork",
        "claim": "Enexis voedde in 2025 139 miljoen m³ groen gas in (41,4% van de 336 Mm³ landelijke productie) en plaatst groengasboosters (~2 Mm³/jr winst per stuk in Eursinge, Tilburg en Mill richting ~20 in 2030), naast Gasunie HyStock Zuidwending (~960 GWh, 1e caverne ~2028) en Waterstofnetwerk Limburg (cNRD Ravenstein–Chemelot sep–okt 2026 voor 2031–2033).",
        "validity": "Geverifieerde Officiële Portalen Enexis & Gasunie/Hynetwork (HTTP 200)",
    },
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

CLUSTER_METHOD_NOTE_NL = (
    "Getrianguleerde schatting (10/20-regel privacybeperking): afgeleid uit PBL/TNO MIDDEN-fabrieksprofielen, "
    "NEa EU-ETS geverifieerde CO₂ (gecorrigeerd voor ψ_proc & EF_fuel), RVO SDE++-beschikkingen en CES 3.0 / pMIEK-dossiers."
)
CLUSTER_METHOD_NOTE_EN = (
    "Triangulated Estimate (10/20 statistical confidentiality rule): derived from PBL/TNO MIDDEN plant profiles, "
    "NEa EU-ETS verified CO2 (corrected for psi_proc & EF_fuel), RVO SDE++ MW awards, and CES 3.0 / pMIEK filings."
)

# ==============================================================================
# 3. FULL DUTCH LOCALIZATION FOR ALL 4 DATASETS & 65 SCHEMA COLUMNS
# ==============================================================================
SCHEMAS_NL: Dict[str, Dict[str, Any]] = {
    "stations_matrix": {
        "title": "Enexis HS/MS-onderstations Knelpunten-, Schaarste- & Investeringsmatrix",
        "record_granularity": "1 rij per HS/MS-stationsbeoordeling in Enexis IP 2026–2035 (119 records over 118 fysieke stationslocaties; Vierverlaten 10 kV en 20 kV delen één terrein).",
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
            "Lokale Enexis HS/MS-schaarstestatus voor afname: Fase 0 (83), Fase 1 (2), Fase 1a (7), Fase 2 zonder CM (1), Fase 2 met CM (26).",
            "Lokale Enexis HS/MS-schaarstestatus voor opwek: Fase 0, Fase 1, Fase 1a, Fase 2 zonder CM of Fase 2 met CM.",
            "Bovenliggende TenneT 110/150 kV-schaarstestatus voor afname: 115/119 stations zitten in 'Fase 2 met CM'.",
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
            "Geverifieerde WGS84-breedtegraad van het fysieke OpenStreetMap HS/MS-schakelterrein (119/119 = 100% perceelprecisie).",
            "Geverifieerde WGS84-lengtegraad van het fysieke OpenStreetMap HS/MS-schakelterrein (119/119 = 100% perceelprecisie).",
            "Nederlandse Rijksdriehoeks-X-coördinaat (oostwaarde in meters) op het fysieke onderstationsterrein.",
            "Nederlandse Rijksdriehoeks-Y-coördinaat (noordwaarde in meters) op het fysieke onderstationsterrein.",
            "Exacte OpenStreetMap HS/MS-schakelterrein-ID en naam met Kadaster PDOK EPSG:28992-verificatie.",
        ],
    },
    "industrial_clusters": {
        "title": "Getrianguleerde Grootverbruikers (>3x80A) & EHV/GDS Industrieclustermatrix",
        "record_granularity": "1 rij per belangrijk regionaal industrie-, logistiek- of glastuinbouwcluster in de 5 Enexis-provincies (20 clusters totaal).",
        "reference_date": "2024–2026 (inclusief bedrijfssluitingen en overnames t/m oktober 2026)",
        "primary_source": "Getrianguleerd uit PBL/TNO MIDDEN, NEa EU-ETS, RVO PRTR, RVO SDE++, CES 3.0 / pMIEK, PDOK IBIS en Enexis Congestieonderzoeken (wegens de 10/20-regel).",
        "cols": [
            "Enexis-provincie waarin het industriecluster ligt (Groningen 4, Drenthe 3, Overijssel 4, Noord-Brabant 5, Limburg 4).",
            "Officiële naam van het bedrijventerrein, havencluster of Smart Energy Hub.",
            "Nederlandse vestigingsgemeente(n).",
            "Belangrijkste grootverbruikers bijgewerkt voor sluitingen & overnames 2024–2026 (o.a. Apollo Vredestein, AEQUITA, NexPoint Materials, Methanex).",
            "CBS Standaard Bedrijfsindeling (SBI 2008, bijv. C20 Chemie, C10 Voeding/Zuivel, C23 Glas/Steenwol, J63 Datacenters).",
            "Fysiek spanningsniveau van de netaansluiting(en): TenneT EHV/HS, particulier GDS en/of Enexis MS-T / MS-D.",
            "Centrale getrianguleerde schatting van bestaande elektrische basis-/pieklast (som = 2.408 MW; onderworpen aan 10/20-regel).",
            "Geprojecteerde extra elektrificatievraag 2030–2035 uit e-boilers, MVR-warmtepompen, krakers, H2 en e-trucks (som = +9.640 MW).",
            "Niet-energetisch proces-/calcinatie-/biogeen CO₂-aandeel ψ_proc dat vóór thermische ketelconversie wordt afgetrokken.",
            "Clustergewogen verbrandings-emissiefactor EF_fuel (56,6 kg CO₂/GJ standaard aardgas; 61,5–75,0 kg/GJ bij cokes/stookgas/afval).",
            "Concrete verduurzamings- en flexibiliteitstechnologieën (MVR-indampers, e-boilers, vlamboogovens, GTO EMS + BESS).",
            "Gekoppelde Enexis HS/MS-onderstations (`Naam (CODE)`), geplande nieuwbouwstations (`[New: NB-...]`) en TenneT-knooppunten.",
            "Geverifieerde operationele status, congestieonderzoeken (incl. reden 'Ingetrokken') en M&A-mutaties 2024–2026.",
            "Primaire institutionele bronnen waarmee de clusterrij is getrianguleerd.",
            "Scheidt expliciet TenneT_EHV_HS_Direct (1), Private_GDS_TenneT_Coupled (3), Mixed_TenneT_HS_and_Enexis_MS (11) en Enexis_MS_Primary (5).",
            "Onzekerheidsbandbreedte rond existing_load_mw_est vanwege geanonimiseerde slimmemeterdata onder de 10/20-regel.",
            "Toelichting waarom open triangulatie vereist is onder de 10/20-regel en hoe ψ_proc en EF_fuel zijn toegepast.",
            "Geverifieerde WGS84-breedtegraad van het bedrijventerrein/fabrieksanker.",
            "Geverifieerde WGS84-lengtegraad van het bedrijventerrein/fabrieksanker.",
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
