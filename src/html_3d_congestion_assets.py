"""
Narrative Chapters, Stakeholder Impact Profiles, Trilingual (`nl` | `en` | `en-nl`) Copy,
and Glassmorphic Studio HUD Styles for `grid_congestion_3d.html`.
"""

from __future__ import annotations

CHAPTERS_DATA = [
    {
        "id": "ch1",
        "num": "01",
        "hour": 18.5,
        "solar": 10,
        "demand": 54,
        "ghostGtv": False,
        "mitigations": {"distflow": False, "tdtr": False, "gtoBess": False, "spitsstrook": False},
        "cam": {"theta": -0.62, "phi": 0.62, "radius": 66.0, "tx": 0.0, "ty": 1.5, "tz": 1.0},
        "title": {
            "en-nl": "Classic One-Way Grid (Pre-2018 Design)",
            "en": "Classic One-Way Grid (Pre-2018 Design)",
            "nl": "Klassiek Eenrichtingsnet (Ontwerp vóór 2018)",
        },
        "tag": {"en-nl": "48% Load • Fase 0", "en": "48% Load • Phase 0", "nl": "48% Belasting • Fase 0"},
        "explain": {
            "en-nl": (
                "Historically, power flowed strictly top-down from central gas/coal plants via TenneT 380/150 kV "
                "through Enexis HS/MS transformers to passive homes (~1.2 kW diversified peak). Low coincidence "
                "(<em>gelijktijdigheid</em>) meant cables and N-1 transformers operated comfortably around 48%."
            ),
            "en": (
                "Historically, electricity flowed strictly top-down from central thermal plants via 380/150 kV "
                "transmission through HV/MV substations to passive homes (~1.2 kW diversified peak). Low demand "
                "coincidence kept cables and N-1 transformers comfortably around 48%."
            ),
            "nl": (
                "Decennialang stroomde elektriciteit uitsluitend van boven naar beneden: van centrale gas- en "
                "kolencentrales via TenneT (380/150 kV) en HS/MS-stations naar passieve wijken (~1,2 kW gelijktijdige "
                "piek per woning). Door lage <em>gelijktijdigheid</em> bleven kabels en N-1-trafo's rond 48%."
            ),
        },
    },
    {
        "id": "ch2",
        "num": "02",
        "hour": 13.0,
        "solar": 140,
        "demand": 44,
        "ghostGtv": False,
        "mitigations": {"distflow": False, "tdtr": False, "gtoBess": False, "spitsstrook": False},
        "cam": {"theta": 0.35, "phi": 0.56, "radius": 58.0, "tx": 4.0, "ty": 1.5, "tz": -2.0},
        "title": {
            "en-nl": "Midday Solar Tsunami (Reverse Opwek Lock)",
            "en": "Midday Solar Tsunami (Reverse Feed-In Lock)",
            "nl": "Zomerse Zonpiek (Teruglever- & Opwekcongestie)",
        },
        "tag": {"en-nl": "129% Opwek ↑ • >253 V", "en": "129% Feed-In ↑ • >253 V", "nl": "129% Opwek ↑ • >253 V"},
        "explain": {
            "en-nl": (
                "At 13:00 on a clear spring/summer day, <strong>100% coincidence</strong> hits: every solar park "
                "(<em>zonneweide</em>) and 1.24M Enexis PV rooftops inject peak power simultaneously while local demand "
                "is low. Current surges <strong>backward</strong> into MS/HS transformers (72.14% of NL postcodes &amp; "
                "98.6% in Enexis locked for <em>Opwek</em>), pushing street voltage past <strong>253 V</strong> so home inverters trip."
            ),
            "en": (
                "At 13:00 on a sunny day, <strong>100% generation coincidence</strong> hits: utility solar parks and "
                "1.24M rooftop PV systems export maximum power simultaneously while local demand is low. Current surges "
                "<strong>backward</strong> into MV/HV transformers (72.14% of Dutch postcodes locked for feed-in), "
                "driving street voltage above <strong>253 V</strong> and tripping residential inverters."
            ),
            "nl": (
                "Om 13:00 uur op een zonnige lentedag treedt <strong>100% gelijktijdigheid</strong> op: alle zonneweides "
                "én 1,24 miljoen zonnedaken leveren tegelijk vol vermogen terug terwijl het buurtverbruik laag is. De stroom "
                "stroomt <strong>omgekeerd omhoog</strong> naar de HS/MS-trafo's (98,6% van Enexis-postcodes op slot voor "
                "<em>opwek</em>) en duwt de wijkspanning boven <strong>253 V</strong>, waardoor omvormers uitvallen."
            ),
        },
    },
    {
        "id": "ch3",
        "num": "03",
        "hour": 18.5,
        "solar": 0,
        "demand": 144,
        "ghostGtv": False,
        "mitigations": {"distflow": False, "tdtr": False, "gtoBess": False, "spitsstrook": False},
        "cam": {"theta": -0.35, "phi": 0.54, "radius": 58.0, "tx": -2.0, "ty": 1.8, "tz": 4.0},
        "title": {
            "en-nl": "Winter Evening Crunch (Afname Overload)",
            "en": "Winter Evening Crunch (Demand Overload)",
            "nl": "Winteravondpiek (Afname-overbelasting)",
        },
        "tag": {"en-nl": "138% Afname ↓ • Fase 2/3", "en": "138% Demand ↓ • Phase 2/3", "nl": "138% Afname ↓ • Fase 2/3"},
        "explain": {
            "en-nl": (
                "At 18:30 on a freezing winter evening (<em>Dunkelflaute</em>: 0% solar, low wind), commuters plug in EVs "
                "(11 kW), all-electric heat pumps ramp up, cooking peaks, and industrial e-boilers run. Simultaneous "
                "<em>Afname</em> reaches <strong>138%</strong> of N-1 firm capacity (sagging LV street voltage below <strong>207 V</strong>) "
                "— locking <strong>93.96% of all 462,940 Dutch postcodes</strong> (434,989 PC6) and stalling <strong>11,128 GV requests</strong>."
            ),
            "en": (
                "At 18:30 on a freezing winter evening (zero solar, low wind), commuters plug in 11 kW EVs, residential "
                "heat pumps ramp up, and industrial e-boilers draw baseload power. Simultaneous demand hits <strong>138%</strong> "
                "of N-1 firm capacity (sagging LV voltage below <strong>207 V</strong>) — locking <strong>93.96% of all 462,940 Dutch postcodes</strong>."
            ),
            "nl": (
                "Om 18:30 uur op een koude winteravond (<em>Dunkelflaute</em>: geen zon, weinig wind) pluggen forenzen "
                "hun EV in (11 kW), draaien warmtepompen op vollast en vragen industriële e-boilers vermogen. Gelijktijdige "
                "<em>afname</em> bereikt <strong>138%</strong> van de N-1-trafogrens (wijkspanning zakt onder <strong>207 V</strong>) — "
                "waardoor <strong>93,96% van alle 462.940 postcodes</strong> (434.989 PC6) op slot zit."
            ),
        },
    },
    {
        "id": "ch4",
        "num": "04",
        "hour": 17.5,
        "solar": 8,
        "demand": 74,
        "ghostGtv": True,
        "mitigations": {"distflow": False, "tdtr": False, "gtoBess": False, "spitsstrook": False},
        "cam": {"theta": -0.85, "phi": 0.48, "radius": 44.0, "tx": -2.0, "ty": 3.0, "tz": -1.5},
        "title": {
            "en-nl": "Ghost Capacity & 47.3% TSO+DSO Double Lock",
            "en": "Ghost Capacity & 47.3% TSO+DSO Double Lock",
            "nl": "Spookcapaciteit & 47,3% Dubbel Slot (TSO+RNB)",
        },
        "tag": {"en-nl": "64% Real vs 105% GTV", "en": "64% Real vs 105% Contract", "nl": "64% Fysiek vs 105% GTV"},
        "explain": {
            "en-nl": (
                "Why is a station locked when physical meters read ~64%? Grid operators must guarantee 100% of "
                "<strong>contracted transport capacity (<em>GTV</em>)</strong> simultaneously (amber cage on substation = 105%), "
                "even if firms only use their peak 20 hours/year. Worse, <strong>82 of 83 Enexis Fase 0 stations</strong> "
                "are blocked upstream by TenneT 150/380 kV scarcity — creating a <strong>47.30% (218,981 PC6) national double lock</strong>."
            ),
            "en": (
                "Why is a substation locked when physical load is ~64%? Operators must legally reserve 100% of "
                "<strong>contracted transport rights</strong> simultaneously (amber cage = 105%), even when "
                "companies rarely use their peak allocation. Worse, <strong>82 of 83 locally open Enexis stations</strong> "
                "are blocked upstream by TenneT 150/380 kV scarcity — a <strong>47.30% (218,981 PC6) double lock</strong>."
            ),
            "nl": (
                "Waarom zit een station op slot terwijl het fysiek ~64% belast is? Netbeheerders moeten het volledige "
                "<strong>gecontracteerde transportvermogen (<em>GTV</em>)</strong> garanderen (amberkleurige kooi = 105%), "
                "ook als bedrijven hun piek zelden benutten. Bovendien worden <strong>82 van de 83 lokaal vrije Enexis-stations</strong> "
                "bovenliggend geblokkeerd door TenneT (<strong>47,30% / 218.981 PC6 dubbel op slot</strong>)."
            ),
        },
    },
    {
        "id": "ch5",
        "num": "05",
        "hour": 18.5,
        "solar": 8,
        "demand": 144,
        "ghostGtv": False,
        "mitigations": {"distflow": True, "tdtr": True, "gtoBess": True, "spitsstrook": True},
        "cam": {"theta": -0.52, "phi": 0.58, "radius": 64.0, "tx": 1.0, "ty": 1.8, "tz": 2.0},
        "title": {
            "en-nl": "Unlocking the Queue: DistFlow + Smart Flex",
            "en": "Unlocking the Queue: DistFlow + Smart Flex",
            "nl": "Wachtrij Vrijspelen: DistFlow + Slimme Flex",
        },
        "tag": {"en-nl": "138% → 79% • Illustrative Queue", "en": "138% → 79% • Illustrative Queue", "nl": "138% → 79% • Illustratieve Wachtrij"},
        "explain": {
            "en-nl": (
                "Building new HV substations takes <strong>5&ndash;10 years</strong> (permitting, nitrogen, technician "
                "shortage). In this illustrative scenario, 4 assumed levers reduce loading from <strong>138% &rarr; 79%</strong>: "
                "<strong>feeder transfer</strong> (separate synthetic DistFlow benchmark: &minus;45.3 pp), <strong>TDTR/Blokstroom</strong> "
                "off-peak rights (~9.1 GW), <strong>GTO Energy Hubs + 48 MWh BESS</strong>, and <strong>Spitsstrook</strong> dynamic N-1 (+1.3 GW) "
                "— watch the queued homes, school &amp; factory light up!"
            ),
            "en": (
                "Building greenfield HV substations takes <strong>5&ndash;10 years</strong>. Before new copper arrives, "
                "four assumed levers illustrate loading from <strong>138% &rarr; 79%</strong>: <strong>feeder-transfer "
                "scenario</strong> (separate synthetic DistFlow benchmark: &minus;45.3 pp), <strong>TDTR off-peak contracts</strong> (~9.1 GW), "
                "<strong>group energy hubs + 48 MWh BESS</strong>, and <strong>dynamic N-1 reserve release</strong> (+1.3 GW) "
                "— materializing the queued housing, school &amp; factory in 3D!"
            ),
            "nl": (
                "Nieuwe HS/MS-stations bouwen duurt <strong>5&ndash;10 jaar</strong> (vergunningen, stikstof, tekort aan "
                "monteurs). Vier aangenomen interventies illustreren een piek van <strong>138% &rarr; 79%</strong>: "
                "<strong>illustratieve lastoverdracht</strong> (afzonderlijke synthetische DistFlow-proef: &minus;45,3 pp), <strong>TDTR/Blokstroom</strong> (~9,1 GW), "
                "<strong>Groeps-TO + 48 MWh batterijhub</strong> en <strong>Spitsstrook</strong> dynamische N-1 (+1,3 GW) "
                "— zie hoe de wachtende woonwijk, school en e-boiler direct aansluiten!"
            ),
        },
    },
]

ZONES_DATA = [
    {
        "id": "hs_ms_substation",
        "cat": "GRID",
        "pos": [-2.0, 2.8, -1.5],
        "radius": 6.5,
        "cam": {"theta": -0.78, "phi": 0.48, "radius": 38.0, "tx": -2.0, "ty": 2.4, "tz": -1.5},
        "badge": "150 / 20 kV",
        "shortName": {"en-nl": "HS/MS Substation", "en": "HV/MV Substation", "nl": "HS/MS-Station"},
        "name": {
            "en-nl": "Enexis HS/MS Primary Substation",
            "en": "Enexis HV/MV Primary Substation",
            "nl": "Enexis HS/MS-Hoofdstation",
        },
        "who": {
            "en-nl": "DSO Core Bottleneck • 119 Assessment Records (118 Sites)",
            "en": "DSO Core Bottleneck • 119 Assessment Records (118 Sites)",
            "nl": "RNB Kernknelpunt • 119 Beoordelingsrecords (118 Locaties)",
        },
        "how": {
            "en-nl": (
                "Steps 150/110 kV down to 20/10 kV. N-1 capability depends on station design and operating limits; "
                "the 2.5 h thermal time constant here is assumed. IP2026 sums <strong>1,252.6 MW</strong> Afname scarcity in 2026 "
                "(growing to <strong>2,852.8 MW</strong> by 2035) and <strong>596,385 MWh</strong> flexibility need."
            ),
            "en": (
                "Steps 150/110 kV down to 20/10 kV. N-1 capability depends on station design and operating limits; "
                "the 2.5 h thermal time constant here is assumed. IP2026 sums <strong>1,252.6 MW</strong> 2026 demand deficit "
                "(rising to <strong>2,852.8 MW</strong> by 2035) and <strong>596,385 MWh</strong> annual flex need."
            ),
            "nl": (
                "Transformeert 150/110 kV naar 20/10 kV. N-1-vermogen hangt af van stationsontwerp en bedrijfsgrenzen; "
                "de thermische tijdconstante van 2,5 u is hier aangenomen. IP2026 telt <strong>1.252,6 MW</strong> afnametekort in 2026 "
                "(oplopend naar <strong>2.852,8 MW</strong> in 2035) en <strong>596.385 MWh</strong> flexbehoefte."
            ),
        },
        "fix": {
            "en-nl": "Spitsstrook, asset-specific dynamic thermal rating assessment, and grid expansion; local capacity gains require engineering studies.",
            "en": "Reserve-release arrangements, asset-specific dynamic thermal rating assessment, and grid expansion; capacity gains require engineering studies.",
            "nl": "Spitsstrook, trafo-specifieke beoordeling van dynamische belastbaarheid en netuitbreiding; lokale winst vereist technisch onderzoek.",
        },
    },
    {
        "id": "tennet_ehv",
        "cat": "GRID",
        "pos": [-19.0, 7.5, -14.0],
        "radius": 8.0,
        "cam": {"theta": -0.45, "phi": 0.50, "radius": 46.0, "tx": -17.0, "ty": 5.0, "tz": -12.0},
        "badge": "380 / 150 kV",
        "shortName": {"en-nl": "TenneT 380/150 kV", "en": "TenneT 380/150 kV", "nl": "TenneT 380/150 kV"},
        "name": {
            "en-nl": "TenneT Backbone & Wind Corridor",
            "en": "TenneT EHV Backbone & Wind Corridor",
            "nl": "TenneT 380/150 kV Hoogspanningsrug & Wind",
        },
        "who": {
            "en-nl": "TSO & Offshore/Onshore Generators • 271 HV Pockets",
            "en": "TSO & Offshore/Onshore Generators • 271 HV Pockets",
            "nl": "TSO & Windproducenten • 271 Deelnetten",
        },
        "how": {
            "en-nl": (
                "Even where Enexis has local transformer room, <strong>115 of 119 Enexis stations</strong> sit behind "
                "TenneT <em>Fase 2 met CM</em> upstream bottlenecks (FGU, Brabant, Limburg) as North Sea wind and heavy "
                "electrification saturate 150/380 kV corridors (<strong>79.9%</strong> national TSO demand lock)."
            ),
            "en": (
                "Even where local distribution transformers have spare capacity, <strong>115 of 119 Enexis stations</strong> "
                "are blocked upstream by TenneT high-voltage bottlenecks as offshore wind landings and electrification "
                "saturate 150/380 kV corridors (<strong>79.9%</strong> national TSO demand lock)."
            ),
            "nl": (
                "Zelfs waar Enexis lokaal nog ruimte heeft, zitten <strong>115 van de 119 Enexis-stations</strong> achter "
                "bovenliggende TenneT <em>Fase 2 met CM</em>-knelpunten doordat wind op zee en elektrificatie de "
                "150/380 kV-lijnen vullen (<strong>79,9%</strong> landelijk TenneT-afnameslot)."
            ),
        },
        "fix": {
            "en-nl": "ACM TDTR (85%-time off-peak contracts unlocking ~9.1 GW), GOPACS intraday redispatch & 380 kV station upgrades.",
            "en": "Time-bound 85%-time off-peak TSO contracts (~9.1 GW potential), GOPACS intraday redispatch & 380 kV upgrades.",
            "nl": "ACM TDTR (85%-tijd dalurencontracten, ~9,1 GW potentieel), GOPACS-redispatch & 380 kV-verzwaringen.",
        },
    },
    {
        "id": "housing_queue",
        "cat": "CIVIC",
        "pos": [17.5, 2.2, 13.5],
        "radius": 6.8,
        "cam": {"theta": 0.42, "phi": 0.48, "radius": 40.0, "tx": 16.5, "ty": 2.0, "tz": 12.5},
        "badge": "BLOCKED QUEUE",
        "shortName": {"en-nl": "Queue: 85k Homes", "en": "Queue: 85k Homes", "nl": "Wachtrij: 85k Woningen"},
        "name": {
            "en-nl": "Queued New Housing, School & Clinic",
            "en": "Queued New Housing, School & Clinic",
            "nl": "Wachtende Nieuwbouwwijk, School & Zorg",
        },
        "who": {
            "en-nl": "Homebuyers, Municipalities, Schools & Hospitals (>85k Homes Delayed)",
            "en": "Homebuyers, Municipalities, Schools & Hospitals (>85k Homes Delayed)",
            "nl": "Woningzoekenden, Gemeenten, Scholen & Ziekenhuizen (>85.000 Woningen)",
        },
        "how": {
            "en-nl": (
                "All-electric gas-free housing districts, new schools, and hospital wings require new MV/LV <em>E-ruimtes</em> "
                "and firm capacity. When peak exceeds 100%, projects enter multi-year waiting lists — contributing to "
                "<strong>€10&ndash;40B/yr</strong> in Dutch societal economic damage."
            ),
            "en": (
                "Gas-free residential developments, schools, and hospital extensions require new MV/LV neighborhood "
                "transformers and firm transport rights. When substation peak exceeds 100%, projects stall in multi-year "
                "queues — driving <strong>€10&ndash;40B/yr</strong> in national economic losses."
            ),
            "nl": (
                "Aardgasvrije nieuwbouwwijken, scholen en ziekenhuisuitbreidingen vereisen nieuwe <em>E-ruimtes</em> en "
                "transportruimte. Bij overschrijding van 100% piekbelasting belanden bouwprojecten jarenlang op de "
                "wachtlijst — goed voor <strong>€10&ndash;40 mrd/jr</strong> maatschappelijke schade."
            ),
        },
        "fix": {
            "en-nl": "ACM Prioriteringskader (fast-tracks security, healthcare, schools & grids) + Buurtbatterij / Cable Pooling.",
            "en": "ACM Priority Framework (fast-tracks healthcare, schools, housing & security) + neighborhood flex.",
            "nl": "ACM Prioriteringskader (voorrang voor zorg, scholen, veiligheid & woningbouw) + buurtflexibiliteit.",
        },
    },
    {
        "id": "neighborhood",
        "cat": "CIVIC",
        "pos": [4.5, 2.0, 14.5],
        "radius": 6.8,
        "cam": {"theta": 0.12, "phi": 0.46, "radius": 38.0, "tx": 4.5, "ty": 1.8, "tz": 14.0},
        "badge": "0.4 kV LS",
        "shortName": {"en-nl": "Neighborhood 0.4kV", "en": "Neighborhood 0.4kV", "nl": "Woonwijk 0,4 kV"},
        "name": {
            "en-nl": "Existing Neighborhood, PV & Heat Pumps",
            "en": "Existing Neighborhood, PV & Heat Pumps",
            "nl": "Bestaande Woonwijk, Zonnedaken & Warmtepompen",
        },
        "who": {
            "en-nl": "2.99M Enexis Connections • 1.24M PV Homes • 39,150 E-ruimtes",
            "en": "2.99M Enexis Connections • 1.24M PV Homes • 39,150 LV Kiosks",
            "nl": "2,99 Mln Aansluitingen • 1,24 Mln Zonnedaken • 39.150 E-ruimtes",
        },
        "how": {
            "en-nl": (
                "Households experience congestion two ways: (1) on sunny afternoons, local 0.4 kV cables hit <strong>&gt;253 V</strong>, "
                "shutting off rooftop solar inverters and cutting revenue; (2) in winter at 18:30, heat pumps + EVs sag voltage "
                "below <strong>207 V</strong> and overload street cables."
            ),
            "en": (
                "Households feel congestion twice: (1) on sunny afternoons, 0.4 kV street cables exceed <strong>253 V</strong>, "
                "tripping solar inverters offline; (2) on freezing evenings, simultaneous heat pumps and home EV chargers "
                "sag voltage below <strong>207 V</strong> and overload neighborhood transformers."
            ),
            "nl": (
                "Huishoudens merken congestie dubbel: (1) op zonnige middagen loopt de wijkspanning op boven <strong>253 V</strong> "
                "waardoor zonnepaneelomvormers afschakelen; (2) op koude avonden zakt de spanning onder <strong>207 V</strong> "
                "en overbelasten warmtepompen en thuisladers de <em>E-ruimte</em>."
            ),
        },
        "fix": {
            "en-nl": "Dynamic 15-min tariffs (Allocatie 2.0), smart heat-pump pre-heating, RDT voltage control & Buurtaanpak.",
            "en": "15-min dynamic tariffs (Allocation 2.0), thermal pre-heating, on-load tap changers (RDT) & street upgrades.",
            "nl": "Dynamische kwartiertarieven (Allocatie 2.0), voorverwarmen, regelbare distributietrafo (RDT) & Buurtaanpak.",
        },
    },
    {
        "id": "sme_hub",
        "cat": "BIZ",
        "pos": [15.5, 2.5, -1.5],
        "radius": 6.5,
        "cam": {"theta": 0.72, "phi": 0.50, "radius": 40.0, "tx": 15.0, "ty": 2.0, "tz": -1.5},
        "badge": "10 / 20 kV MS",
        "shortName": {"en-nl": "SME + GTO BESS", "en": "SME + Group BESS", "nl": "MKB + GTO-Batterij"},
        "name": {
            "en-nl": "Business Park, SMEs & GTO Battery Hub",
            "en": "Business Park, SMEs & Group Battery Hub",
            "nl": "Bedrijventerrein, MKB & GTO-Batterijhub",
        },
        "who": {
            "en-nl": "Bakeries, Supermarkets, Cold Storage & Logistics (11,128 Queue)",
            "en": "Bakeries, Supermarkets, Cold Storage & Logistics (11,128 Queue)",
            "nl": "Bakkerijen, Supermarkten, Koelhuizen & Logistiek (11.128 Wachtrij)",
        },
        "how": {
            "en-nl": (
                "Any business needing &gt;3&times;80 A (<em>grootverbruik</em>) to electrify ovens, refrigeration, or "
                "delivery trucks hits the transport stop (<em>het net zit vol</em>). Many resort to diesel generators or "
                "pause expansion while neighbouring roofs curtail solar."
            ),
            "en": (
                "Any SME needing &gt;3&times;80 A to electrify ovens, cold storage, or delivery vans hits the regional "
                "transport freeze. Without grid access, businesses delay expansion or rent temporary diesel gensets."
            ),
            "nl": (
                "Elk MKB-bedrijf dat &gt;3&times;80 A (<em>grootverbruik</em>) aanvraagt voor elektrische ovens, koeling of "
                "bestelbussen loopt tegen een transportstop aan. Zonder oplossing vallen bedrijven terug op noodaggregaten "
                "of zetten groei stil."
            ),
        },
        "fix": {
            "en-nl": "Groeps-TO (GTO Energy Hub: neighbours pool GTV behind one virtual cap) + 48 MWh energy-balanced BESS.",
            "en": "Group Transport Agreements (Energy Hubs pooling capacity across neighbors) + 48 MWh shared BESS storage.",
            "nl": "Groepstransportovereenkomst (GTO-energiehub: buren delen gezamenlijk GTV) + 48 MWh gedeelde batterij.",
        },
    },
    {
        "id": "industrial_cluster",
        "cat": "BIZ",
        "pos": [-18.5, 3.8, 8.0],
        "radius": 7.2,
        "cam": {"theta": -1.15, "phi": 0.50, "radius": 44.0, "tx": -17.5, "ty": 2.8, "tz": 7.5},
        "badge": "+9,640 MW PIPE",
        "shortName": {"en-nl": "Heavy Industry", "en": "Heavy Industry", "nl": "Zware Industrie"},
        "name": {
            "en-nl": "Heavy Industrial Cluster & E-Boilers",
            "en": "Heavy Industrial Cluster & E-Boilers",
            "nl": "Zwaar Industriecluster & E-Boilers",
        },
        "who": {
            "en-nl": "20 Enexis-Region Clusters (Chemelot, Moerdijk, Eemshaven, Delfzijl)",
            "en": "20 Regional Industrial Clusters (Chemicals, Food, Paper, Ports)",
            "nl": "20 Regionale Industrieclusters (Chemelot, Moerdijk, Eemshaven, Delfzijl)",
        },
        "how": {
            "en-nl": (
                "Replacing natural-gas steam boilers with electric boilers and high-temp heat pumps adds <strong>+9,640 MW</strong> "
                "across 20 Enexis-region clusters (on top of 2,408 MW triangulated baseload; part of <strong>75.98 GW gross</strong> queue). "
                "Blocked connections stall CO₂ reductions."
            ),
            "en": (
                "Replacing fossil gas boilers with electric steam boilers adds <strong>+9,640 MW</strong> across 20 regional "
                "clusters (on top of 2,408 MW triangulated baseload; within the <strong>75.98 GW gross</strong> national backlog). "
                "Delayed connections stall industrial decarbonization."
            ),
            "nl": (
                "Het vervangen van gasgestookte stoomketels door e-boilers vraagt <strong>+9.640 MW</strong> in 20 regionale "
                "clusters (bovenop 2.408 MW getrianguleerde basislast; onderdeel van <strong>75,98 GW bruto</strong> wachtrij). "
                "Netcongestie vertraagt CO₂-reductie."
            ),
        },
        "fix": {
            "en-nl": "Hybrid gas/e-boiler dual-firing (bivalent flex during negative prices) + Blokstroom night-only TDTR.",
            "en": "Bivalent hybrid gas/electric boilers running off-peak + night-block TDTR transport contracts.",
            "nl": "Bivalente hybride e-boilers (draaien bij zon/windoverschot) + Blokstroom nachtcontracten.",
        },
    },
    {
        "id": "solar_park",
        "cat": "BIZ",
        "pos": [15.0, 1.5, -15.5],
        "radius": 7.2,
        "cam": {"theta": 0.85, "phi": 0.52, "radius": 42.0, "tx": 14.5, "ty": 1.2, "tz": -14.5},
        "badge": "15.36 GW PV/WIND",
        "shortName": {"en-nl": "Solar Park (PV)", "en": "Solar Park (PV)", "nl": "Zonneweide (PV)"},
        "name": {
            "en-nl": "Utility-Scale Solar Park (Zonneweide)",
            "en": "Utility-Scale Solar Park",
            "nl": "Grootschalige Zonneweide",
        },
        "who": {
            "en-nl": "Renewable Developers & Energy Cooperatives (98.6% Enexis Opwek Lock)",
            "en": "Renewable Developers & Cooperatives (98.6% Enexis Feed-In Lock)",
            "nl": "Zon-ontwikkelaars & Energiecoöperaties (98,6% Enexis Opwek-slot)",
        },
        "how": {
            "en-nl": (
                "Rural provinces (Drenthe, Groningen, Overijssel) built gigawatts of solar fields on thin agricultural MS "
                "rings originally sized for sparse farms. All panels peak at 13:00 simultaneously, saturating transformers "
                "while sitting at <strong>0 MW</strong> at night."
            ),
            "en": (
                "Rural provinces added gigawatts of utility solar on thin agricultural MV feeders built for sparse farms. "
                "Every panel peaks simultaneously around 13:00, saturating transformers while generating <strong>0 MW</strong> at night."
            ),
            "nl": (
                "Landelijke provincies (Drenthe, Groningen, Overijssel) kregen gigawatts aan zonneparken op dunne plattelandsnetten. "
                "Om 13:00 uur piekt alles tegelijk terwijl de zonneweide 's nachts op <strong>0 MW</strong> staat."
            ),
        },
        "fix": {
            "en-nl": "Energiewet Art. 3.109 Cable Pooling (co-locating solar + wind + BESS on 1 cable) & CBC peak shaving (cap at 50–70%).",
            "en": "Energy Act Art. 3.109 Cable Pooling (sharing one cable across solar + wind + BESS) & 50–70% peak shaving.",
            "nl": "Energiewet art. 3.109 Cable Pooling (zon + wind + batterij op 1 aansluiting) & CBC-aftopping op 50–70%.",
        },
    },
    {
        "id": "ev_plaza",
        "cat": "CIVIC",
        "pos": [-13.5, 1.8, 16.5],
        "radius": 6.2,
        "cam": {"theta": -0.58, "phi": 0.46, "radius": 38.0, "tx": -13.0, "ty": 1.5, "tz": 16.0},
        "badge": "150–400 kW DC",
        "shortName": {"en-nl": "EV Fast-Chargers", "en": "EV Fast-Chargers", "nl": "EV-Snelladers"},
        "name": {
            "en-nl": "Highway EV Fast-Charging & Fleet Plaza",
            "en": "Highway EV Fast-Charging & Fleet Plaza",
            "nl": "Snelweg Laadplein & E-Logistiek",
        },
        "who": {
            "en-nl": "EV Drivers, Charge-Point Operators & Zero-Emission Trucks",
            "en": "EV Drivers, Charge-Point Operators & Electric Freight",
            "nl": "EV-rijders, Laadpaalexploitanten & Zero-Emissie Vrachtverkeer",
        },
        "how": {
            "en-nl": (
                "Zero-emission city zones (2025+) require megawatt truck chargers and highway DC hubs, yet charging naturally "
                "clusters between 17:00 and 20:00 right on top of the residential heat-pump peak."
            ),
            "en": (
                "Zero-emission freight zones require megawatt truck hubs and highway DC fast chargers, yet unconstrained "
                "charging clusters at 17:00–20:00 directly on top of the household evening peak."
            ),
            "nl": (
                "Zero-emissiezones vragen om megawatt-truckladers en snellaadpleinen, terwijl ongestuurd laden precies "
                "tussen 17:00 en 20:00 uur samenvalt met de huishoudelijke avondpiek."
            ),
        },
        "fix": {
            "en-nl": "Netbewust Laden (automatic power step-down 17:00–21:00) + buffer batteries at highway plazas (~60% peak cut).",
            "en": "Grid-conscious smart charging (17:00–21:00 power throttling) + local DC buffer batteries (~60% peak cut).",
            "nl": "Netbewust laden (automatisch dimmen tussen 17:00 en 21:00 uur) + lokale bufferbatterijen (~60% piekverlaging).",
        },
    },
    {
        "id": "ms_ring_switch",
        "cat": "GRID",
        "pos": [4.5, 1.2, 2.5],
        "radius": 5.5,
        "cam": {"theta": 0.25, "phi": 0.42, "radius": 32.0, "tx": 4.5, "ty": 1.0, "tz": 2.5},
        "badge": "NETOPENING",
        "shortName": {"en-nl": "MS Netopening", "en": "MV Tie-Switch", "nl": "MS-Netopening"},
        "name": {
            "en-nl": "10/20 kV MS Underground Ring & Tie-Switch",
            "en": "10/20 kV MV Underground Ring & Tie-Switch",
            "nl": "10/20 kV MS-Kabelring & Netopening",
        },
        "who": {
            "en-nl": "Grid Operations & Automation (48,400 km Enexis MS Cables)",
            "en": "Grid Operations & Automation (48,400 km MV Underground Rings)",
            "nl": "Netbedrijfsvoering & Automatisering (48.400 km MS-kabels)",
        },
        "how": {
            "en-nl": (
                "Dutch MV cables are laid in physical loops between substations but operated <strong>radially</strong> via an "
                "open switch (<em>netopening</em>) for fault protection. A static open point can leave one feeder at "
                "<strong>112.8%</strong> overload while the adjacent substation feeder sits half-empty!"
            ),
            "en": (
                "Dutch MV underground cables form physical rings but operate <strong>radially</strong> via a normally-open "
                "tie-switch for protection. A static switch position can leave one cable at <strong>112.8%</strong> overload "
                "while the neighbouring feeder has spare room!"
            ),
            "nl": (
                "Nederlandse MS-kabels liggen fysiek in ringen maar worden <strong>radiaal</strong> bedreven via één open "
                "schakelaar (<em>netopening</em>). Een vaste netopening kan één streng tot <strong>112,8%</strong> "
                "overbelasten terwijl de buurstreng nog ruimte heeft!"
            ),
        },
        "fix": {
            "en-nl": "Synthetic DistFlow example with ZLH–ZLF labels: 112.8% → 67.5% loading, −53.4% I²R losses. No real Zwolle feeder validation.",
            "en": "Synthetic DistFlow example with ZLH–ZLF labels: 112.8% → 67.5% loading, −53.4% I²R losses. No real Zwolle feeder validation.",
            "nl": "Synthetisch DistFlow-voorbeeld met ZLH–ZLF-labels: 112,8% → 67,5% belasting, −53,4% verlies. Geen validatie van een echte Zwolse kabelring.",
        },
    },
]

UI_STRINGS_3D = {
    "en-nl": {
        "brandName": "NL & Enexis Grid",
        "brandSub": "• 3D Congestion Digital Twin",
        "navStart": "← Start Portal",
        "navAtlas": "10-Tab GIS Atlas",
        "navMarket": "NL Market",
        "navCongestion": "Congestion & Top 5",
        "searchPlaceholder": "Search 3D zones, chapters...",
        "filterPlaceholder": "Filter 9 zones...",
        "btnOrbit": "Auto-Orbit",
        "btnResetCam": "Reset View",
        "btnCinema": "Cinema",
        "btnCinemaOn": "Exit Cinema",
        "btnSurprise": "Random",
        "btnExport": "Export",
        "btnCopy": "Copy",
        "zcatAll": "All (9)",
        "zcatGrid": "Grid (3)",
        "zcatBiz": "Biz (3)",
        "zcatCivic": "Civic (3)",
        "leftKicker": "How Grid Congestion Happens",
        "leftTitle": "Interactive 3D Story & Physics Controls",
        "slidersHead": "Illustrative Grid Stress & Diurnal Controls",
        "lblHour": "Time of Day (24h Cycle)",
        "btnPlay": "Play 24h",
        "btnPause": "Pause",
        "lblSolar": "Solar PV & Wind Output",
        "lblDemand": "EVs, Heat Pumps & Industry",
        "mitHead": "Grid Mitigation & Contract Levers (Click to Toggle)",
        "mit1": "Assumed Feeder Transfer (11.5%)",
        "mit2": "TDTR / Blokstroom + Netbewust EV (−17 pp)",
        "mit3": "GTO Energy Hub + 48 MWh BESS (−15 pp)",
        "mit4": "Spitsstrook N-1 + CBC Peak Cap (+15% cap)",
        "mitGhost": "Contracted GTV Lock / Spookcapaciteit (105% Booked)",
        "rightKicker": "Simulated Station Values & Who It Affects",
        "kpiLoadLbl": "HS/MS Transformer Peak",
        "kpiTempLbl": "Model Top-Oil / LV Voltage",
        "voltOver": ">253V Model Comparison Level",
        "voltUnder": "<207V Model Comparison Level",
        "voltNominal": "Model Reference Range (207–253 V)",
        "queueLocked": "LOCKED • 11,128 GV + >85k Homes Queued",
        "queueOpen": "ILLUSTRATIVE QUEUE RELEASE • 3D Scenario",
        "chartLbl": "Scrubbable 24h Envelope (Click/Drag Time)",
        "whoHead": "Who It Affects — Click Any Actor or 3D Zone",
        "whoHowLbl": "How Congestion Hits:",
        "whoFixLbl": "Candidate Intervention:",
        "hintBar": "Drag Orbit • Right-Drag Pan • Scroll Zoom • Drag 24h Chart to Scrub • Keys: 1–5 Chapters, Space Play, H Cinema, R Random, E Export, ? Help",
    },
    "en": {
        "brandName": "NL & Enexis Grid",
        "brandSub": "• 3D Congestion Digital Twin",
        "navStart": "← Start Portal",
        "navAtlas": "10-Tab GIS Atlas",
        "navMarket": "NL Market",
        "navCongestion": "Congestion & Top 5",
        "searchPlaceholder": "Search 3D zones, chapters...",
        "filterPlaceholder": "Filter 9 zones...",
        "btnOrbit": "Auto-Orbit",
        "btnResetCam": "Reset View",
        "btnCinema": "Cinema",
        "btnCinemaOn": "Exit Cinema",
        "btnSurprise": "Random",
        "btnExport": "Export",
        "btnCopy": "Copy",
        "zcatAll": "All (9)",
        "zcatGrid": "Grid (3)",
        "zcatBiz": "Biz (3)",
        "zcatCivic": "Civic (3)",
        "leftKicker": "How Grid Congestion Happens",
        "leftTitle": "Interactive 3D Story & Physics Controls",
        "slidersHead": "Illustrative Grid Stress & Diurnal Controls",
        "lblHour": "Time of Day (24h Cycle)",
        "btnPlay": "Play 24h",
        "btnPause": "Pause",
        "lblSolar": "Solar PV & Wind Output",
        "lblDemand": "EVs, Heat Pumps & Industry",
        "mitHead": "Non-Wires Mitigation & Contract Levers",
        "mit1": "Assumed Feeder Transfer (11.5%)",
        "mit2": "Time-Bound Tariffs + Smart EV (−17 pp)",
        "mit3": "Group Energy Hub + 48 MWh BESS (−15 pp)",
        "mit4": "Dynamic N-1 Reserve + Solar Cap (+15% cap)",
        "mitGhost": "Contracted GTV Reservation Lock (105% Booked)",
        "rightKicker": "Simulated Station Values & Who It Affects",
        "kpiLoadLbl": "HV/MV Transformer Peak",
        "kpiTempLbl": "Model Top-Oil / LV Voltage",
        "voltOver": ">253V Model Comparison Level",
        "voltUnder": "<207V Model Comparison Level",
        "voltNominal": "Model Reference Range (207–253 V)",
        "queueLocked": "LOCKED • 11,128 Firms + >85k Homes Queued",
        "queueOpen": "ILLUSTRATIVE QUEUE RELEASE • 3D Scenario",
        "chartLbl": "Scrubbable 24h Envelope (Click/Drag Time)",
        "whoHead": "Who It Affects — Click Any Actor or 3D Zone",
        "whoHowLbl": "How Congestion Hits:",
        "whoFixLbl": "Candidate Intervention:",
        "hintBar": "Drag Orbit • Right-Drag Pan • Scroll Zoom • Drag 24h Chart to Scrub • Keys: 1–5 Chapters, Space Play, H Cinema, R Random, E Export, ? Help",
    },
    "nl": {
        "brandName": "NL & Enexis Net",
        "brandSub": "• 3D Netcongestie Digital Twin",
        "navStart": "← Startportaal",
        "navAtlas": "10-Tab GIS-Atlas",
        "navMarket": "NL Markt",
        "navCongestion": "Netcongestie & Top 5",
        "searchPlaceholder": "Zoek 3D-zones, hoofdstukken...",
        "filterPlaceholder": "Filter 9 zones...",
        "btnOrbit": "Auto-Rotatie",
        "btnResetCam": "Reset Camera",
        "btnCinema": "Bioscoop",
        "btnCinemaOn": "Sluit Bioscoop",
        "btnSurprise": "Verras",
        "btnExport": "Exporteer",
        "btnCopy": "Kopieer",
        "zcatAll": "Alle (9)",
        "zcatGrid": "Net (3)",
        "zcatBiz": "Bedrijf (3)",
        "zcatCivic": "Wijk (3)",
        "leftKicker": "Hoe Netcongestie Ontstaat",
        "leftTitle": "Interactief 3D-Verhaal & Fysica-Regelaars",
        "slidersHead": "Illustratieve Netbelasting & Dagritme (24u)",
        "lblHour": "Tijdstip op de Dag (24u-cyclus)",
        "btnPlay": "Speel 24u",
        "btnPause": "Pauze",
        "lblSolar": "Zon-PV & Windproductie",
        "lblDemand": "EV's, Warmtepompen & Industrie",
        "mitHead": "Netoplossingen & Contractknoppen (Klik aan/uit)",
        "mit1": "Aangenomen Lastoverdracht (11,5%)",
        "mit2": "TDTR / Blokstroom + Netbewust Laden (−17 pp)",
        "mit3": "Groeps-TO Energiehub + 48 MWh BESS (−15 pp)",
        "mit4": "Spitsstrook N-1 + CBC Aftopping (+15% ruimte)",
        "mitGhost": "Gecontracteerd GTV-Slot / Spookcapaciteit (105%)",
        "rightKicker": "Gesimuleerde Stationswaarden & Gevolgen",
        "kpiLoadLbl": "HS/MS-Transformatorpiek",
        "kpiTempLbl": "Model Olietemp / Wijkspanning",
        "voltOver": ">253V Modelvergelijkingsniveau",
        "voltUnder": "<207V Modelvergelijkingsniveau",
        "voltNominal": "Modelreferentie (207–253 V)",
        "queueLocked": "OP SLOT • 11.128 GV + >85k Woningen in Wachtrij",
        "queueOpen": "ILLUSTRATIEVE VRIJGAVE • 3D-scenario",
        "chartLbl": "24-Uurs Profiel (Klik/Sleep Tijd op Grafiek)",
        "whoHead": "Wie Wordt Geraakt — Klik op Doelgroep of 3D-Object",
        "whoHowLbl": "Impact van Congestie:",
        "whoFixLbl": "Oplossingsrichting:",
        "hintBar": "Sleep 3D-Rotatie • Rechts-sleep Pan • Scroll Zoom • Sleep 24u-Grafiek • Toetsen: 1–5 Hoofdstukken, Spatie, H Bioscoop, R Verras, E Export, ? Hulp",
    },
}

CONGESTION_3D_CSS = """
/* ==========================================================================
   5-THEME GLASSMORPHIC HUD TOKENS (ZERO :root CLOBBERING — WCAG AA/AAA SAFE)
   ========================================================================== */
:root {
  --topbar-offset: 66px;
}

/* Default & Dark Studio Themes */
html:not([data-studio-theme]),
[data-studio-theme="control-dark"] {
  --bg: #0f131a;
  --fg: #f1f5f9;
  --fg-soft: #cbd5e1;
  --card: rgba(18, 22, 30, 0.84);
  --card-elev: rgba(26, 32, 44, 0.94);
  --subcard: rgba(13, 17, 24, 0.76);
  --border: rgba(148, 163, 184, 0.18);
  --border-strong: rgba(148, 163, 184, 0.34);
  --muted: #94a3b8;
  --link: #60a5fa;
  --blue: #3b82f6;
  --red: #ef4444;
  --amber: #f59e0b;
  --emerald: #10b981;
  --red-text: #fca5a5;
  --amber-text: #fcd34d;
  --emerald-text: #6ee7b7;
  --blue-text: #93c5fd;
  --track: rgba(148, 163, 184, 0.18);
}

[data-studio-theme="nordic-slate"] {
  --bg: #0b1220;
  --fg: #f1f5f9;
  --fg-soft: #cbd5e1;
  --card: rgba(15, 25, 44, 0.84);
  --card-elev: rgba(22, 36, 62, 0.94);
  --subcard: rgba(11, 19, 34, 0.76);
  --border: rgba(148, 163, 184, 0.20);
  --border-strong: rgba(148, 163, 184, 0.36);
  --muted: #94a3b8;
  --link: #60a5fa;
  --blue: #3b82f6;
  --red: #ef4444;
  --amber: #f59e0b;
  --emerald: #10b981;
  --red-text: #fca5a5;
  --amber-text: #fcd34d;
  --emerald-text: #6ee7b7;
  --blue-text: #93c5fd;
  --track: rgba(148, 163, 184, 0.18);
}

[data-studio-theme="midnight-oled"] {
  --bg: #05070b;
  --fg: #f8fafc;
  --fg-soft: #e2e8f0;
  --card: rgba(9, 12, 18, 0.88);
  --card-elev: rgba(16, 21, 30, 0.96);
  --subcard: rgba(6, 9, 14, 0.84);
  --border: rgba(148, 163, 184, 0.24);
  --border-strong: rgba(148, 163, 184, 0.44);
  --muted: #cbd5e1;
  --link: #60a5fa;
  --blue: #3b82f6;
  --red: #ef4444;
  --amber: #f59e0b;
  --emerald: #10b981;
  --red-text: #fecaca;
  --amber-text: #fde68a;
  --emerald-text: #a7f3d0;
  --blue-text: #bfdbfe;
  --track: rgba(148, 163, 184, 0.22);
}

/* Daylight Studio Themes — High-Contrast Ink on Frosted Daylight Glass */
[data-studio-theme="academic-light"] {
  --bg: #e8eef6;
  --fg: #0f172a;
  --fg-soft: #1e293b;
  --card: rgba(255, 255, 255, 0.88);
  --card-elev: rgba(255, 255, 255, 0.96);
  --subcard: rgba(241, 245, 249, 0.90);
  --border: rgba(15, 23, 42, 0.13);
  --border-strong: rgba(15, 23, 42, 0.26);
  --muted: #475569;
  --link: #1d4ed8;
  --blue: #1d4ed8;
  --red: #dc2626;
  --amber: #d97706;
  --emerald: #059669;
  --red-text: #991b1b;
  --amber-text: #92400e;
  --emerald-text: #065f46;
  --blue-text: #1e40af;
  --track: rgba(15, 23, 42, 0.09);
}

[data-studio-theme="solar-paper"] {
  --bg: #efeae0;
  --fg: #1c1917;
  --fg-soft: #292524;
  --card: rgba(255, 253, 248, 0.90);
  --card-elev: rgba(255, 254, 250, 0.97);
  --subcard: rgba(245, 240, 230, 0.90);
  --border: rgba(28, 25, 23, 0.14);
  --border-strong: rgba(28, 25, 23, 0.28);
  --muted: #57534e;
  --link: #1e40af;
  --blue: #1e40af;
  --red: #b91c1c;
  --amber: #b45309;
  --emerald: #047857;
  --red-text: #991b1b;
  --amber-text: #92400e;
  --emerald-text: #065f46;
  --blue-text: #1e3a8a;
  --track: rgba(28, 25, 23, 0.09);
}

* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  width: 100%;
  height: 100%;
  overflow: hidden;
  background: var(--bg);
  color: var(--fg);
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
  font-size: 13px;
  line-height: 1.45;
  font-variant-numeric: tabular-nums;
  -webkit-font-smoothing: antialiased;
}

#viewport-shell {
  position: fixed;
  inset: 0;
  width: 100vw;
  height: 100vh;
  overflow: hidden;
}

#gl-canvas {
  display: block;
  width: 100%;
  height: 100%;
  cursor: grab;
  touch-action: none;
}
#gl-canvas.is-hover-zone { cursor: pointer; }
#gl-canvas:active { cursor: grabbing; }

/* Keep Toast Stack Top-Center so #actor-dossier-card in Bottom-Right is Never Covered */
#toast-stack {
  top: calc(var(--topbar-offset, 66px) + 8px) !important;
  bottom: auto !important;
  right: auto !important;
  left: 50% !important;
  transform: translateX(-50%);
}

/* Projected 3D Callout Pins (Two-Line Localized Zone Name + Live Feeder Metric) */
#pins-layer {
  position: absolute;
  inset: 0;
  pointer-events: none;
  overflow: hidden;
  z-index: 14;
}
.pin-3d {
  position: absolute;
  left: 0;
  top: 0;
  transform: translate(-50%, -100%);
  pointer-events: auto;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 3.5px 9px;
  border-radius: 9px;
  background: var(--card-elev);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border: 1px solid var(--border-strong);
  color: var(--fg);
  font-size: 10.8px;
  font-weight: 650;
  white-space: nowrap;
  cursor: pointer;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.22);
  transition:
    opacity var(--dur-fast) ease,
    border-color var(--dur-fast) ease,
    box-shadow var(--dur-fast) ease;
}
/* Leader line: the engine sets --stem-x/--stem-h so it still reaches the anchor after a label is nudged or clamped. */
.pin-3d::after {
  content: "";
  position: absolute;
  left: var(--stem-x, 50%);
  top: 100%;
  width: 1.5px;
  height: var(--stem-h, 8px);
  transform: translateX(-50%);
  background: var(--border-strong);
  pointer-events: none;
}
.pin-3d:hover,
.pin-3d.is-selected {
  border-color: var(--blue);
  box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.34), 0 8px 20px rgba(0, 0, 0, 0.30);
  z-index: 90 !important;
}
.pin-3d.is-overload {
  border-color: var(--red);
}
.pin-3d.is-occluded,
.pin-3d.is-crowded {
  opacity: 0 !important;
  pointer-events: none !important;
}
.pin-3d.is-filtered-out {
  opacity: 0.22;
}
.pin-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--emerald);
  flex-shrink: 0;
}
.pin-lbl-stack {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  line-height: 1.18;
}
.pin-lbl {
  font-size: 10.8px;
  font-weight: 700;
  color: var(--fg);
}
.pin-tele {
  font-size: 9.8px;
  font-weight: 650;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  color: var(--muted);
}

/* Floating 3D Canvas Hover Tooltip */
#hover-3d-tooltip {
  position: fixed;
  z-index: 32;
  pointer-events: none;
  padding: 5px 9px;
  border-radius: 8px;
  background: var(--card-elev);
  border: 1px solid var(--blue);
  color: var(--fg);
  font-size: 11px;
  font-weight: 600;
  box-shadow: 0 8px 22px rgba(0, 0, 0, 0.28);
  white-space: nowrap;
  transform: translate(12px, -14px);
}

/* Top Glass Navigation Bar */
.hud-topbar {
  position: fixed;
  top: 10px;
  left: 14px;
  right: 14px;
  z-index: 30;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 6px 10px;
  padding: 7px 12px;
  border-radius: 12px;
  background: var(--card);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid var(--border);
  box-shadow: 0 8px 28px rgba(0, 0, 0, 0.20);
}
/* Site navigation in the HUD (src/site_nav_ui.py): the bar is this page's global header. The --sitenav-* tokens
   follow the five studio themes, so the chapters, the "All pages" menu and the Next card match the HUD glass. */
.hud-topbar, .hud-side-panel {
  --sitenav-bg: transparent;
  --sitenav-surface: var(--card-elev);
  --sitenav-fg: var(--fg);
  --sitenav-muted: var(--muted);
  --sitenav-line: var(--border-strong);
  --sitenav-hover: color-mix(in srgb, var(--fg) 9%, transparent);
  --sitenav-accent: var(--emerald);
  --sitenav-on-accent: #04120c;
  --sitenav-soft: color-mix(in srgb, var(--emerald) 20%, transparent);
  --sitenav-focus: var(--link);
  --sitenav-shadow: 0 22px 48px -20px rgba(0, 0, 0, 0.75);
}
:is([data-studio-theme="academic-light"], [data-studio-theme="solar-paper"]) :is(.hud-topbar, .hud-side-panel) {
  --sitenav-accent: var(--emerald-text);
  --sitenav-on-accent: #ffffff;
  --sitenav-soft: color-mix(in srgb, var(--emerald) 16%, transparent);
  --sitenav-shadow: 0 22px 48px -24px rgba(15, 23, 42, 0.35);
}
.hud-brand-wrap { display: flex; align-items: center; gap: 8px; flex: none; }
body.readable-ui .hud-topbar .hud-site-brand {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  flex: 0 0 auto;
  color: var(--fg);
  font-weight: 700;
  letter-spacing: -0.01em;
  text-decoration: none;
  white-space: nowrap;
}
.hud-site-brand .sitenav-mark { width: 26px; height: 26px; }
.hud-topbar > .sitenav--compact { flex: 1 1 auto; min-width: 0; font-size: 13px; }
.hud-topbar .sitenav__step { min-height: 38px; padding: 4px 10px; }
.hud-topbar .sitenav__toggle { min-height: 38px; padding: 4px 12px; background: var(--subcard); }
.hud-topbar .sitenav--compact .sitenav__panel {
  top: calc(100% + 8px);
  max-height: calc(100vh - var(--topbar-offset, 66px) - 24px);
  /* Glass tint over the opaque page colour, so the panels underneath never show through the menu. */
  background: linear-gradient(var(--card-elev), var(--card-elev)), var(--bg);
}
/* Mid widths: the chapter strip gives way to "1.2 · 3D grid model" beside the menu. */
@media (max-width: 1320px) and (min-width: 961px) {
  .hud-topbar .sitenav__steps { display: none; }
  .hud-topbar .sitenav__here { display: block; max-width: 220px; }
}
/* Cinema mode and phones: the bar keeps only brand, search and "Menu & tools"; the menu flows in that drawer. */
/* The drawer copy carries the .sitenav class for the navigation's own resets, without the header's bar styling. */
.hud-sitenav-drawer.sitenav { display: none; position: static; z-index: auto; flex-basis: 100%; padding-bottom: 12px;
  background: transparent; border: 0; border-bottom: 1px solid var(--border); font-size: 14px; }
.hud-sitenav-drawer .sitenav__menu--inline .sitenav__panel { max-height: min(52vh, 460px); overflow: auto; }
/* Inside "Menu & tools" the toggle keeps its full name; "Menu" would repeat the drawer's own label. */
.hud-sitenav-drawer .sitenav__toggle-wide { display: inline; }
.hud-sitenav-drawer .sitenav__toggle-narrow { display: none; }
body.hud-cinema .hud-topbar > .sitenav--compact { display: none; }
body.hud-cinema .hud-sitenav-drawer.sitenav { display: block; }
@media (max-width: 960px) {
  .hud-topbar > .sitenav--compact { display: none; }
  .hud-sitenav-drawer.sitenav { display: block; }
}
.hud-side-panel .sitenav-next { margin: 4px 0 2px; padding: 0; gap: 6px; }
.hud-side-panel .sitenav-next__main { padding: 14px 16px; border-radius: 12px; background: var(--subcard); }
.hud-side-panel .sitenav-next__title { font-size: 18px; }
.hud-side-panel .sitenav-next__teaser { font-size: 13px; }
.hud-side-panel .sitenav-next__go { min-height: 38px; padding: 7px 14px; font-size: 14px; }

/* Left & Right Floating Glass Panels + Collapsible / Cinema Mode */
.hud-side-panel {
  position: fixed;
  top: var(--topbar-offset, 66px);
  bottom: 38px;
  width: 344px;
  z-index: 25;
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 11px 12px;
  border-radius: 14px;
  background: var(--card);
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  border: 1px solid var(--border);
  box-shadow: 0 14px 38px rgba(0, 0, 0, 0.24);
  overflow-y: auto;
  transition:
    transform var(--dur-med) var(--ease-out-expo),
    opacity var(--dur-med) var(--ease-out-expo);
}
#panel-left { left: 14px; }
#panel-right { right: 14px; width: 358px; }

body.left-collapsed #panel-left,
body.hud-cinema #panel-left {
  transform: translate3d(calc(-100% - 24px), 0, 0);
  opacity: 0;
  pointer-events: none;
}
body.right-collapsed #panel-right,
body.hud-cinema #panel-right {
  transform: translate3d(calc(100% + 24px), 0, 0);
  opacity: 0;
  pointer-events: none;
}

/* Edge Drawer Collapse / Expand Handles */
.drawer-edge-btn {
  position: fixed;
  top: calc(var(--topbar-offset, 66px) + 12px);
  z-index: 27;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
  padding: 5px 8px;
  border-radius: 8px;
  background: var(--card-elev);
  border: 1px solid var(--border-strong);
  color: var(--fg-soft);
  font-size: 11px;
  font-weight: 700;
  cursor: pointer;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.22);
  transition: all var(--dur-fast) ease;
}
.drawer-edge-btn:hover {
  border-color: var(--blue);
  color: var(--fg);
}
#btn-drawer-left { left: 14px; opacity: 0; pointer-events: none; }
#btn-drawer-right { right: 14px; opacity: 0; pointer-events: none; }
body.left-collapsed #btn-drawer-left,
body.hud-cinema #btn-drawer-left {
  opacity: 1;
  pointer-events: auto;
}
body.right-collapsed #btn-drawer-right,
body.hud-cinema #btn-drawer-right {
  opacity: 1;
  pointer-events: auto;
}

/* Compact Floating Telemetry Pill When Cinema / Collapsed Mode Is Active */
#cinema-telemetry-pill {
  position: fixed;
  top: calc(var(--topbar-offset, 66px) + 10px);
  left: 50%;
  transform: translateX(-50%);
  z-index: 26;
  display: none;
  align-items: center;
  gap: 10px;
  padding: 6px 14px;
  border-radius: 999px;
  background: var(--card-elev);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border: 1px solid var(--border-strong);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.26);
  font-size: 11.5px;
  font-weight: 650;
}
body.hud-cinema #cinema-telemetry-pill,
body.right-collapsed #cinema-telemetry-pill {
  display: inline-flex;
}

.hud-kicker {
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--blue-text);
}
.hud-h2 {
  margin: 1px 0 0 0;
  font-size: 14.5px;
  font-weight: 800;
  letter-spacing: -0.02em;
}

/* Chapter Cards */
.chapter-list {
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.chapter-btn {
  width: 100%;
  text-align: left;
  padding: 6px 8px;
  border-radius: 8px;
  border: 1px solid var(--border);
  background: var(--subcard);
  color: var(--fg);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
  transition: border-color var(--dur-fast) ease, background var(--dur-fast) ease, transform var(--dur-fast) ease;
}
.chapter-btn:hover {
  border-color: var(--border-strong);
}
.chapter-btn.is-active {
  border-color: var(--blue);
  background: rgba(59, 130, 246, 0.14);
  box-shadow: inset 3px 0 0 var(--blue), 0 4px 12px -4px rgba(59, 130, 246, 0.24);
}
.ch-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 19px;
  height: 19px;
  border-radius: 5px;
  background: rgba(59, 130, 246, 0.18);
  color: var(--blue-text);
  font-size: 10px;
  font-weight: 700;
  flex-shrink: 0;
}
.ch-title {
  font-size: 11.5px;
  font-weight: 650;
  flex: 1;
  line-height: 1.25;
}
.ch-tag {
  font-size: 10px;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 999px;
  background: var(--track);
  color: var(--fg-soft);
  white-space: nowrap;
}

.chapter-narrative {
  padding: 8px 9px;
  border-radius: 8px;
  background: var(--subcard);
  border-left: 3px solid var(--blue);
  font-size: 11.6px;
  line-height: 1.44;
  color: var(--fg-soft);
}
.chapter-narrative strong { color: var(--fg); }

/* Sliders & Mitigation Toggles */
.ctrl-block {
  padding: 8px 9px;
  border-radius: 10px;
  background: var(--subcard);
  border: 1px solid var(--border);
}
.slider-row { margin-top: 6px; }
.slider-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 11.2px;
  font-weight: 600;
  margin-bottom: 2px;
}
input[type="range"].sim-range {
  width: 100%;
  height: 5px;
  border-radius: 999px;
  accent-color: var(--blue);
  cursor: pointer;
  margin: 2px 0 0 0;
}

.mit-list {
  display: flex;
  flex-direction: column;
  gap: 4px;
  margin-top: 5px;
}
.mit-toggle {
  width: 100%;
  display: flex;
  align-items: center;
  gap: 7px;
  padding: 5.5px 8px;
  border-radius: 7px;
  border: 1px solid var(--border);
  background: transparent;
  color: var(--fg-soft);
  font-size: 11.3px;
  font-weight: 600;
  text-align: left;
  cursor: pointer;
  transition: all var(--dur-fast) ease;
}
.mit-toggle:hover { border-color: var(--border-strong); color: var(--fg); }
.mit-toggle.is-on {
  border-color: var(--emerald);
  background: rgba(16, 185, 129, 0.14);
  color: var(--fg);
}
.mit-toggle.mit-ghost.is-on {
  border-color: var(--amber);
  background: rgba(245, 158, 11, 0.15);
  color: var(--fg);
}
.mit-check {
  width: 14px;
  height: 14px;
  border-radius: 4px;
  border: 1.5px solid var(--border-strong);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 9.5px;
  font-weight: 800;
  flex-shrink: 0;
}
.mit-toggle.is-on .mit-check {
  background: var(--emerald);
  border-color: var(--emerald);
  color: #ffffff;
}
.mit-toggle.mit-ghost.is-on .mit-check {
  background: var(--amber);
  border-color: var(--amber);
  color: #111827;
}

/* Right Telemetry & Stakeholder Cards */
.telemetry-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 7px;
}
.tel-box {
  padding: 7px 9px;
  border-radius: 9px;
  background: var(--subcard);
  border: 1px solid var(--border);
}
.tel-lbl {
  font-size: 10px;
  font-weight: 650;
  color: var(--muted);
}
.tel-val {
  font-size: 18.5px;
  font-weight: 800;
  letter-spacing: -0.025em;
  margin-top: 1px;
}
.tel-sub {
  font-size: 10.6px;
  color: var(--muted);
  margin-top: 1px;
}
.tel-meter-track {
  position: relative;
  width: 100%;
  height: 4.5px;
  border-radius: 999px;
  background: var(--track);
  overflow: hidden;
  margin-top: 5px;
}
.tel-meter-fill {
  width: 100%;
  height: 100%;
  border-radius: 999px;
  transform-origin: 0% 50%;
  transform: scaleX(0.92);
  background: var(--red);
  transition: background-color 0.2s ease;
}
.tel-meter-limit {
  position: absolute;
  left: 66.67%;
  top: 0;
  bottom: 0;
  width: 1.5px;
  background: var(--fg);
  opacity: 0.72;
  pointer-events: none;
}

#diurnal-svg {
  cursor: ew-resize;
  touch-action: none;
  user-select: none;
}

.queue-banner {
  padding: 6px 9px;
  border-radius: 8px;
  font-size: 11.4px;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 7px;
  border: 1px solid rgba(239, 68, 68, 0.42);
  background: rgba(239, 68, 68, 0.14);
  color: var(--red-text);
}
.queue-banner.is-unlocked {
  border-color: rgba(16, 185, 129, 0.45);
  background: rgba(16, 185, 129, 0.15);
  color: var(--emerald-text);
}

.actor-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 4px;
  margin-top: 5px;
}
.actor-chip {
  padding: 5px 5px;
  border-radius: 7px;
  border: 1px solid var(--border);
  background: var(--subcard);
  color: var(--fg-soft);
  font-size: 10.6px;
  font-weight: 650;
  cursor: pointer;
  text-align: center;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  transition: all var(--dur-fast) ease;
}
.actor-chip:hover { border-color: var(--border-strong); color: var(--fg); }
.actor-chip.is-active {
  border-color: var(--blue);
  background: rgba(59, 130, 246, 0.16);
  color: var(--fg);
}

.actor-dossier {
  padding: 9px 10px;
  border-radius: 10px;
  background: var(--subcard);
  border: 1px solid var(--border-strong);
  font-size: 11.8px;
  line-height: 1.45;
}

.hud-bottom-hint {
  position: fixed;
  bottom: 7px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 22;
  padding: 4px 13px;
  border-radius: 999px;
  background: var(--card);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid var(--border);
  color: var(--muted);
  font-size: 10.8px;
  white-space: nowrap;
  max-width: calc(100vw - 28px);
  overflow: hidden;
  text-overflow: ellipsis;
}

/* Real Viewport Width Media Queries + Working @container hud-panel Rule */
.hud-side-panel {
  container-type: inline-size;
  container-name: hud-panel;
  scrollbar-width: thin;
  scrollbar-color: var(--border-strong) transparent;
}
@container hud-panel (max-width: 310px) {
  .telemetry-grid { grid-template-columns: 1fr; }
  .actor-grid { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 1440px) and (min-width: 961px) {
  .hud-side-panel { width: 312px; padding: 9px 10px; gap: 7px; }
  #panel-right { width: 326px; }
}
@media (max-width: 1180px) and (min-width: 961px) {
  .hud-side-panel { width: 286px; }
  #panel-right { width: 298px; }
  .actor-grid { grid-template-columns: repeat(2, 1fr); }
}

.flex { display: flex; }
.flex-wrap { flex-wrap: wrap; }
.items-center { align-items: center; }
.justify-between { justify-content: space-between; }
.gap-1 { gap: 6px; }
.gap-2 { gap: 10px; }
.mono { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-variant-numeric: tabular-nums; }
.hidden { display: none !important; }

@media (max-width: 960px) {
  html, body { overflow: auto; height: auto; }
  #viewport-shell { position: relative; height: 58vh; min-height: 360px; }
  .hud-topbar {
    position: sticky;
    top: 0;
    left: 0;
    right: 0;
    margin: 6px;
    padding: 6px 8px;
    gap: 5px;
  }
  .hud-topbar-actions {
    display: flex;
    flex-wrap: nowrap !important;
    overflow-x: auto;
    max-width: 100%;
    padding-bottom: 2px;
  }
  .hud-side-panel {
    position: relative;
    top: auto !important;
    bottom: auto !important;
    left: auto !important;
    right: auto !important;
    width: calc(100% - 12px) !important;
    margin: 6px;
    max-height: none;
    transform: none !important;
    opacity: 1 !important;
    pointer-events: auto !important;
  }
  .drawer-edge-btn,
  #cinema-telemetry-pill,
  .hud-bottom-hint { display: none !important; }
  .grid-2 { grid-template-columns: 1fr; }
}

/* ==========================================================================
   CINEMATIC HUD LAYER: slim layered glass so the 3D scene leads.
   body.readable-ui outranks the shared readability layer; text stays at 12 px or more.
   ========================================================================== */
body.readable-ui .hud-side-panel {
  width: 318px;
  padding: 14px 14px 16px;
  gap: 12px;
  border-radius: 18px;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.06), rgba(255, 255, 255, 0) 140px), var(--card);
  background-color: color-mix(in srgb, var(--card) 80%, transparent);
  border: 1px solid var(--border);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.07), 0 28px 64px -28px rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(22px) saturate(1.35);
  -webkit-backdrop-filter: blur(22px) saturate(1.35);
}
body.readable-ui #panel-right { width: 328px; }
body.readable-ui .hud-topbar {
  border-radius: 16px;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.05), rgba(255, 255, 255, 0)), var(--card);
  background-color: color-mix(in srgb, var(--card) 80%, transparent);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 20px 48px -24px rgba(0, 0, 0, 0.65);
  backdrop-filter: blur(22px) saturate(1.35);
  -webkit-backdrop-filter: blur(22px) saturate(1.35);
}
body.readable-ui .hud-kicker { font-size: 12px; font-weight: 700; letter-spacing: 0.14em; }
body.readable-ui .hud-h2 { font-size: 18px; font-weight: 650; letter-spacing: -0.015em; line-height: 1.22; }

body.readable-ui .chapter-list { gap: 2px; }
body.readable-ui .chapter-btn {
  grid-template-columns: 26px minmax(0, 1fr);
  padding: 9px 10px;
  gap: 3px 10px;
  border: 1px solid transparent;
  border-radius: 11px;
  background: transparent;
}
body.readable-ui .chapter-btn:hover { background: rgba(148, 163, 184, 0.08); border-color: var(--border); }
body.readable-ui .chapter-btn.is-active {
  background: linear-gradient(90deg, rgba(59, 130, 246, 0.24), rgba(59, 130, 246, 0.03));
  border-color: rgba(96, 165, 250, 0.45);
  box-shadow: inset 3px 0 0 var(--blue), 0 0 26px -10px rgba(59, 130, 246, 0.75);
}
body.readable-ui .ch-num {
  grid-row: span 2;
  align-self: start;
  width: 26px;
  height: 26px;
  border-radius: 8px;
  font-size: 12px;
  background: rgba(148, 163, 184, 0.12);
  color: var(--fg-soft);
}
body.readable-ui .chapter-btn.is-active .ch-num { background: var(--blue); color: #ffffff; box-shadow: 0 0 16px rgba(59, 130, 246, 0.75); }
body.readable-ui .ch-title { font-size: 13.5px; font-weight: 600; line-height: 1.35; }
body.readable-ui .ch-tag { justify-self: start; padding: 0; background: transparent; font-size: 12px; font-weight: 600; color: var(--muted); }
body.readable-ui .chapter-btn.is-active .ch-tag { color: var(--blue-text); }
body.readable-ui .chapter-narrative {
  padding: 12px 14px;
  border-radius: 12px;
  border-left: 2px solid var(--blue);
  background: rgba(148, 163, 184, 0.07);
  font-size: 13.5px;
  line-height: 1.6;
}

body.readable-ui .ctrl-block { padding: 12px; border-radius: 13px; border-color: rgba(148, 163, 184, 0.14); background: rgba(148, 163, 184, 0.06); }
body.readable-ui .mit-toggle { padding: 8px 10px; border-radius: 10px; font-size: 13px; }
body.readable-ui .mit-toggle.is-on { box-shadow: 0 0 20px -8px rgba(16, 185, 129, 0.8); }

body.readable-ui .telemetry-grid { gap: 8px; }
body.readable-ui .tel-box { padding: 11px 12px; border-radius: 13px; border-color: rgba(148, 163, 184, 0.14); background: rgba(148, 163, 184, 0.07); }
body.readable-ui .tel-val { font-size: 26px; font-weight: 700; letter-spacing: -0.03em; font-variant-numeric: tabular-nums; }
body.readable-ui .tel-meter-track { height: 6px; }
body.readable-ui .queue-banner { padding: 10px 12px; border-radius: 11px; font-size: 13px; letter-spacing: 0.01em; }
body.readable-ui .actor-chip { padding: 6px 10px; border-radius: 999px; font-size: 12.5px; background: rgba(148, 163, 184, 0.08); }
body.readable-ui .actor-dossier { border-radius: 13px; }
body.readable-ui .hud-bottom-hint { font-size: 12px; opacity: 0.82; }

body.readable-ui .pin-3d {
  border-radius: 10px;
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  box-shadow: 0 12px 30px -14px rgba(0, 0, 0, 0.75);
}
body.readable-ui .pin-3d.is-overload {
  border-color: rgba(239, 68, 68, 0.7);
  box-shadow: 0 0 0 1px rgba(239, 68, 68, 0.35), 0 0 28px -6px rgba(239, 68, 68, 0.75);
}

/* Dark studios: status numbers glow in their own colour, like instrument readouts. */
:is(html:not([data-studio-theme]), [data-studio-theme="control-dark"], [data-studio-theme="nordic-slate"], [data-studio-theme="midnight-oled"]) body.readable-ui .tel-val {
  text-shadow: 0 0 22px color-mix(in srgb, currentColor 45%, transparent);
}

@media (max-width: 1180px) and (min-width: 961px) {
  body.readable-ui .hud-side-panel { width: 284px; }
  body.readable-ui #panel-right { width: 292px; }
}

/* D-40: Print-Ready Executive Briefing Stylesheet */
@media print {
  html, body {
    overflow: visible !important;
    height: auto !important;
    background: #ffffff !important;
    color: #0f172a !important;
  }
  #viewport-shell,
  .hud-topbar,
  .drawer-edge-btn,
  #cinema-telemetry-pill,
  .hud-bottom-hint,
  #toast-stack,
  .modal-backdrop,
  #scrollProgressBar {
    display: none !important;
  }
  .hud-side-panel {
    position: static !important;
    width: 100% !important;
    max-height: none !important;
    overflow: visible !important;
    background: #ffffff !important;
    color: #0f172a !important;
    border: 1px solid #cbd5e1 !important;
    box-shadow: none !important;
    margin: 0 0 14px 0 !important;
    transform: none !important;
    opacity: 1 !important;
    page-break-inside: avoid;
  }
}
"""
