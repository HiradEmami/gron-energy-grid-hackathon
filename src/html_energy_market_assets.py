"""
Dutch Energy Industry Architecture, EDSN Clearinghouse & Market-Share Assets (`v2.1.0`).

Single source of truth for:
  1. Tab `09` (`#tab-market` — "NL Energy Market") inside `index.html`.
  2. Standalone 1-page interactive atlas `energy_market_nl.html` (`/market`).
  3. Companion Markdown monograph `docs/Dutch_Energy_Industry_and_Market_Structure.md`.
  4. Read-only JSON API endpoint `/api/market` on `scripts/dev_server.mjs` and `server.py`.

Sources include official Dutch statutory, statistical,
regulatory, and grid-operator portals (`cbs.nl`, `acm.nl`, `edsn.nl`, `mffbas.nl`,
`netbeheernederland.nl`, `capaciteitskaart.netbeheernederland.nl`, `gopacs.eu`, `epexspot.com`).
"""

from __future__ import annotations

import html
import json
import math
from typing import Any, Dict, List, Tuple

from link_policy import source_link_html

# Cartographic projection matching `build_interactive_html_demo.py` (phi_0 = 52.145 deg N)
_LAT_MIN, _LAT_MAX = 50.72, 53.57
_LON_MIN, _LON_MAX = 3.30, 7.26
_COS_PHI0 = math.cos(math.radians(52.145))
_PX_PER_DEG_LAT = 430.0 / (_LAT_MAX - _LAT_MIN)
_SVG_X0 = 24.0
_SVG_Y_BOTTOM = 456.0


def _project_dso_map(lat: float, lon: float) -> Tuple[float, float]:
    x = _SVG_X0 + (lon - _LON_MIN) * _COS_PHI0 * _PX_PER_DEG_LAT
    y = _SVG_Y_BOTTOM - (lat - _LAT_MIN) * _PX_PER_DEG_LAT
    return round(x, 1), round(y, 1)


def _rings_to_path(rings: List[List[List[float]]]) -> str:
    parts: List[str] = []
    for ring in rings:
        if not ring:
            continue
        pts = [_project_dso_map(pt[1], pt[0]) for pt in ring]
        cmd = f"M{pts[0][0]},{pts[0][1]} " + " ".join(f"L{x},{y}" for x, y in pts[1:]) + " Z"
        parts.append(cmd)
    return " ".join(parts)


# ==============================================================================
# 1. AUDITED MARKET-SHARE DISTRIBUTIONS (2025 / 2026 SYNTHESIS)
# ==============================================================================

DSO_MARKET_SHARE: List[Dict[str, Any]] = [
    {
        "id": "liander",
        "name": "Liander N.V. (Alliander)",
        "share_pct": 37.6,
        "connections_m": 3.36,
        "total_ean_m": 5.90,
        "provinces": "Noord-Holland, Gelderland, Flevoland, Friesland, parts of Zuid-Holland",
        "provinces_nl": "Noord-Holland, Gelderland, Flevoland, Friesland, deel Zuid-Holland",
        "color": "#059669",
    },
    {
        "id": "enexis",
        "name": "Enexis Netbeheer B.V.",
        "share_pct": 33.6,
        "connections_m": 2.99,
        "total_ean_m": 5.236,
        "provinces": "Groningen, Drenthe, Overijssel, Noord-Brabant, Limburg",
        "provinces_nl": "Groningen, Drenthe, Overijssel, Noord-Brabant, Limburg",
        "color": "#1d4ed8",
    },
    {
        "id": "stedin",
        "name": "Stedin Netbeheer B.V.",
        "share_pct": 26.4,
        "connections_m": 2.36,
        "total_ean_m": 4.55,
        "provinces": "Zuid-Holland (Randstad), Utrecht, Zeeland, parts of Noord-Holland/Friesland",
        "provinces_nl": "Zuid-Holland (Randstad), Utrecht, Zeeland, delen NH/FR",
        "color": "#d97706",
    },
    {
        "id": "regional_dso",
        "name": "Westland Infra, Coteq, N.V. RENDO & Private GDS",
        "share_pct": 2.4,
        "connections_m": 0.22,
        "total_ean_m": 0.62,
        "provinces": "Westland/Midden-Delfland (0.8%), Almelo/Oldenzaal (0.7%), S-Drenthe/N-Overijssel (0.5%), Industrial GDS (0.4%)",
        "provinces_nl": "Westland/Midden-Delfland (0.8%), Almelo/Oldenzaal (0.7%), Z-Drenthe/N-Overijssel (0.5%), GDS (0.4%)",
        "color": "#64748b",
    },
]

SUPPLIER_MARKET_SHARE: List[Dict[str, Any]] = [
    {
        "id": "essent_group",
        "name": "Essent Group (E.ON SE)",
        "brands": "Essent, Energiedirect, Vandebron, Powerhouse",
        "share_pct": 29.0,
        "customers_est": "~3.3M contracts (NL #1)",
        "hq_owner": "E.ON SE (Essen, DE)",
        "color": "#dc2626",
    },
    {
        "id": "eneco_group",
        "name": "Eneco Group",
        "brands": "Eneco, Oxxio, AgroEnergy",
        "share_pct": 22.0,
        "customers_est": "~2.1M customers",
        "hq_owner": "Mitsubishi Corp. 80% & Chubu Electric 20% (JP)",
        "color": "#1d4ed8",
    },
    {
        "id": "vattenfall_group",
        "name": "Vattenfall Nederland",
        "brands": "Vattenfall (ex-Nuon), DELTA Energie, Powerpeers",
        "share_pct": 21.0,
        "customers_est": "~2.0M customers",
        "hq_owner": "Kingdom of Sweden 100% (SE)",
        "color": "#d97706",
    },
    {
        "id": "budget_energie",
        "name": "Budget Energie (Nuts Groep)",
        "brands": "Budget Energie",
        "share_pct": 8.5,
        "customers_est": "~0.85M customers",
        "hq_owner": "Nuts Groep B.V. (Amsterdam, NL)",
        "color": "#059669",
    },
    {
        "id": "greenchoice",
        "name": "Greenchoice",
        "brands": "Greenchoice, KiesZon",
        "share_pct": 7.5,
        "customers_est": "~0.70M customers",
        "hq_owner": "Energie Concurrent B.V. 70% / Eneco Consumenten B.V. 30% (Rotterdam, NL)",
        "color": "#0f766e",
    },
    {
        "id": "engie_uc",
        "name": "ENGIE NL & UnitedConsumers",
        "brands": "ENGIE, UnitedConsumers",
        "share_pct": 4.0,
        "customers_est": "~0.40M customers",
        "hq_owner": "ENGIE S.A. (Paris, FR) / UC (NL)",
        "color": "#4338ca",
    },
    {
        "id": "dynamic_challengers",
        "name": "Dynamic EPEX & 45+ Challengers",
        "brands": "ANWB Energie, Zonneplan, Tibber, Frank Energie, NextEnergy, Coolblue, Pure Energie",
        "share_pct": 8.0,
        "customers_est": "~0.80M+ (fastest-growing hourly/15-min segment)",
        "hq_owner": "55–60 ACM-licensed suppliers total",
        "color": "#64748b",
    },
]

CONTRACT_MODALITY_SHARE: List[Dict[str, Any]] = [
    {"label_ennl": "Fixed Contracts (1–3 Yr)", "label_nl": "Vaste contracten (1–3 jr)", "label_en": "Fixed-Term Contracts (1–3 Yr)", "pct": 49.0, "color": "#1d4ed8"},
    {"label_ennl": "Variable Tariffs (Model/Periodic)", "label_nl": "Variabele contracten", "label_en": "Variable Tariffs", "pct": 39.0, "color": "#d97706"},
    {"label_ennl": "Dynamic Spot (EPEX Hourly/15-min)", "label_nl": "Dynamische uur-/kwartierprijzen", "label_en": "Dynamic Spot Contracts", "pct": 12.0, "color": "#059669"},
]

GENERATION_MIX_2025: List[Dict[str, Any]] = [
    {
        "source_ennl": "Natural Gas (CCGT & WKK CHP)",
        "source_nl": "Aardgas (STEG-centrales & WKK)",
        "source_en": "Natural Gas (CCGT & CHP)",
        "share_pct": 36.5,
        "twh": 48.2,
        "color": "#d97706",
    },
    {
        "source_ennl": "Wind Power (Offshore 4.7+ GW & Onshore)",
        "source_nl": "Windenergie (Wind op zee & op land)",
        "source_en": "Wind Power (Offshore & Onshore)",
        "share_pct": 26.5,
        "twh": 35.0,
        "color": "#059669",
    },
    {
        "source_ennl": "Solar PV (2.8M+ Rooftops & Solar Parks)",
        "source_nl": "Zonnestroom (2,8 mln+ daken & zonneparken)",
        "source_en": "Solar PV (Rooftop & Utility Scale)",
        "share_pct": 18.5,
        "twh": 24.4,
        "color": "#eab308",
    },
    {
        "source_ennl": "Hard Coal Dispatch (Export & Wind-Dip Backup)",
        "source_nl": "Steenkool (Eemshaven, MPP3, Amer)",
        "source_en": "Hard Coal Thermal Dispatch",
        "share_pct": 6.5,
        "twh": 8.6,
        "color": "#475569",
    },
    {
        "source_ennl": "Biomass & Waste-to-Energy (AVI)",
        "source_nl": "Biomassa & Afvalverbranding (AVI)",
        "source_en": "Biomass & Waste-to-Energy",
        "share_pct": 5.5,
        "twh": 7.3,
        "color": "#0f766e",
    },
    {
        "source_ennl": "Nuclear Power (Borssele 485 MW)",
        "source_nl": "Kernenergie (Borssele 485 MW)",
        "source_en": "Nuclear Power (Borssele 485 MW)",
        "share_pct": 3.4,
        "twh": 4.5,
        "color": "#4338ca",
    },
    {
        "source_ennl": "Industrial Gas, Hydro & Other",
        "source_nl": "Restgassen, waterkracht & overig",
        "source_en": "Industrial Gas, Hydro & Other",
        "share_pct": 3.1,
        "twh": 4.0,
        "color": "#94a3b8",
    },
]

PRODUCER_FLEET_SHARE: List[Dict[str, Any]] = [
    {
        "id": "rwe_nl",
        "name": "RWE Generation NL",
        "share_pct": 18.0,
        "assets": "Eemshaven (1.56 GW), Magnum CCGT (1.4 GW, ex-Vattenfall), Claus C Maasbracht (1.3 GW), Amer 9, Offshore/Onshore Wind",
        "color": "#1d4ed8",
    },
    {
        "id": "prosumers_wkk",
        "name": "Decentralized Prosumers, Glastuinbouw WKK & Co-ops",
        "share_pct": 18.0,
        "assets": "2.8M+ residential/SME solar rooftops (>25 GWp PV) + ~3.5 GW horticultural CHP (WKK) & wind cooperatives",
        "color": "#059669",
    },
    {
        "id": "vattenfall_prod",
        "name": "Vattenfall Nederland",
        "share_pct": 15.0,
        "assets": "Hollandse Kust Zuid (1.5 GW offshore wind), Diemen, Velsen & IJmond CCGTs, Prinses Alexia & onshore wind",
        "color": "#d97706",
    },
    {
        "id": "eneco_prod",
        "name": "Eneco (incl. CrossWind / Ecowende JVs)",
        "share_pct": 12.0,
        "assets": "Enecogen 50% (870 MW CCGT), Borssele III/IV, Hollandse Kust Noord (759 MW w/ Shell), Luchterduinen",
        "color": "#0f766e",
    },
    {
        "id": "offshore_consortia",
        "name": "Offshore Wind Consortia (Ørsted, Shell, Northland)",
        "share_pct": 10.0,
        "assets": "Borssele I & II (752 MW Ørsted), Gemini (600 MW Northland), Blauwwind, Hollandse Kust West",
        "color": "#0284c7",
    },
    {
        "id": "ep_nl",
        "name": "TTEP Netherlands (formerly EP NL; TotalEnergies / EPH)",
        "share_pct": 9.0,
        "assets": "Sloecentrale (870 MW), Rijnmond (800 MW), MaasStroom (426 MW), Enecogen 50% (~2.6 GW flexible gas fleet)",
        "color": "#dc2626",
    },
    {
        "id": "uniper_nl",
        "name": "Uniper Benelux",
        "share_pct": 8.0,
        "assets": "Maasvlakte MPP3 (1,070 MW coal/biomass), Leiden, Den Haag & Roosendaal CCGT/district-heat units",
        "color": "#4338ca",
    },
    {
        "id": "engie_prod",
        "name": "ENGIE Energie Nederland",
        "share_pct": 6.0,
        "assets": "Maxima Centrale Lelystad (880 MW CCGT), Eemscentrale units, industrial CHP & solar parks",
        "color": "#7c3aed",
    },
    {
        "id": "epz_borssele",
        "name": "N.V. EPZ (Kerncentrale Borssele)",
        "share_pct": 4.0,
        "assets": "Borssele PWR nuclear station (485 MW net; ZEH Energy B.V. 70% / Energy Resources Holding B.V. [RWE] 30%; proposed state acquisition of ZEH Energy still conditional at 30 Oct 2026)",
        "color": "#64748b",
    },
]


# ==============================================================================
# 2. EDSN (ENERGIE DATA SERVICES NEDERLAND) & MFFBAS CORE ARCHITECTURE MODULES
# ==============================================================================

EDSN_PLATFORMS: List[Dict[str, str]] = [
    {
        "code": "C-AR",
        "badge": "16.4M+ EAN-18",
        "title_ennl": "C-AR — Centraal Aansluitingen Register",
        "title_nl": "C-AR — Centraal Aansluitingen Register",
        "title_en": "C-AR — Central Connection Registry",
        "body_ennl": "Authoritative national master register of all ~8.95M electricity and ~7.45M gas 18-digit EAN connection points, recording physical grid operator, contracted supplier, BRP (PV), metering company (MV), and allocation method.",
        "body_nl": "Het wettelijke landelijke stamregister van alle ~8,95 mln elektriciteits- en ~7,45 mln gasaansluitingen (EAN-18), met vastlegging van netbeheerder, leverancier, programmaverantwoordelijke (PV), meetverantwoordelijke (MV) en allocatiemethode.",
        "body_en": "Authoritative national master registry of all ~8.95M electricity and ~7.45M gas 18-digit EAN connection points, tracking grid operator, retail supplier, balance responsible party (BRP), metering company, and settlement method.",
    },
    {
        "code": "Allocatie 2.0",
        "badge": "1 May 2026 Tranche 4",
        "title_ennl": "Allocatie 2.0 & cSMA (15-Min Smart-Meter Settlement)",
        "title_nl": "Allocatie 2.0 & cSMA (Kwartierallocatie Slimme Meter)",
        "title_en": "Allocation 2.0 & cSMA (15-Min Smart-Meter Settlement)",
        "body_ennl": "Multi-tranche market overhaul culminating in Tranche 4 (1 May 2026): migrates ~6.9M smart-metered Kleinverbruik connections from synthetic profile curves to actual 15-minute interval allocation, cutting financial reconciliation from 21 months to 4 months. Allocation supports settlement; access to household data or device control requires a separate lawful basis and authorisation.",
        "body_nl": "Gefaseerde marktherziening met Tranche 4 live op 1 mei 2026: zet ~6,9 mln slim-bemeten kleinverbruikaansluitingen over van statische profielen naar werkelijke kwartierstanden (cSMA) en verkort de financiële reconciliatie van 21 naar 4 maanden. Allocatie dient de verrekening; toegang tot huishoudelijke gegevens of apparaatsturing vereist een eigen grondslag en bevoegdheid.",
        "body_en": "Multi-stage settlement reform culminating in Tranche 4 (1 May 2026): migrates ~6.9M smart-metered small-consumer connections from synthetic load profiles to actual 15-minute smart-meter readings, shortening financial reconciliation from 21 to 4 months. Allocation supports settlement; access to household data or device control requires a separate lawful basis and authorisation.",
    },
    {
        "code": "MFFBAS",
        "badge": "Energiewet Forum",
        "title_ennl": "MFFBAS — Market Facilitation Forum & Code Governance",
        "title_nl": "MFFBAS — Marktfaciliteringsforum & Beheerder Afsprakenstelsel",
        "title_en": "MFFBAS — Market Facilitation Forum & Data Governance",
        "body_ennl": "Statutory governance body under the 2026 Energiewet uniting Netbeheerders, suppliers, BRPs, and metering firms to define B2B message standards and release calendars. Each use of personal data still needs an appropriate legal basis, purpose limitation and authorised access.",
        "body_nl": "Wettelijk samenwerkingsorgaan onder de Energiewet (2026) waarin netbeheerders, leveranciers, PV's en MV's afspraken maken over berichtstandaarden en ketenreleases. Elk gebruik van persoonsgegevens vereist een passende grondslag, doelbinding en bevoegde toegang.",
        "body_en": "Statutory governance body under the 2026 Energy Act uniting grid operators, suppliers, BRPs, and metering companies to govern B2B message standards and sector IT releases. Each use of personal data still needs an appropriate legal basis, purpose limitation and authorised access.",
    },
    {
        "code": "P4 / MV Spine",
        "badge": "Authorised data access",
        "title_ennl": "P4 Smart-Meter Gateway & Grootverbruik MV Clearing",
        "title_nl": "P4 Slimme-Meterpoort & Grootverbruik-Meetketen (MV)",
        "title_en": "P4 Smart-Meter Gateway & Commercial Metering Spine",
        "body_ennl": "P4 supports authorised access to consumption readings; statutory DSO processing and consent-based third-party access have different legal bases. Technical voltage/asymmetry data for Slim Netbeheer require approved use cases, privacy assessment and controlled access. No public P4 voltage feed is established here; aggregation at k>=10 alone does not establish anonymity or permission. Commercial metering follows its own authorised data processes.",
        "body_nl": "P4 ondersteunt bevoegde toegang tot verbruiksstanden; wettelijke verwerking door netbeheerders en toegang door derden met toestemming hebben verschillende grondslagen. Technische spannings- en asymmetriegegevens voor Slim Netbeheer vereisen goedgekeurde usecases, een privacytoets en toegangsbeheer. Een openbare P4-spanningsfeed is hier niet aangetoond; aggregatie bij k>=10 bewijst op zichzelf geen anonimiteit of toestemming. Grootverbruikmeting kent eigen bevoegde gegevensprocessen.",
        "body_en": "P4 supports authorised access to consumption readings; statutory DSO processing and consent-based third-party access have different legal bases. Technical voltage/asymmetry data for grid management require approved use cases, privacy assessment and controlled access. No public P4 voltage feed is established here; aggregation at k>=10 alone does not establish anonymity or permission. Commercial metering follows its own authorised data processes.",
    },
    {
        "code": "CER & Switching",
        "badge": "2.7M+ Switches / Yr",
        "title_ennl": "CER (Contract Einde Register) & Automated Switching",
        "title_nl": "CER (Contract Einde Register) & Leveranciersswitch",
        "title_en": "CER (Contract End Registry) & Supplier Switching",
        "body_ennl": "Executes >2.7M seamless supplier switches, move-ins, and move-outs per year under the 'leveranciersmodel' (single combined bill for retail energy + DSO transport tariffs), checking notice dates and early-termination fees via CER.",
        "body_nl": "Faciliteert jaarlijks >2,7 mln foutloze leveranciersswitches en verhuizingen binnen het leveranciersmodel (één gecombineerde factuur voor levering én netbeheertarieven), inclusief einddatumcontrole via het Contract Einde Register (CER).",
        "body_en": "Executes >2.7M automated supplier switches and move-ins/outs annually under the Dutch supplier-hub billing model (single combined invoice covering both retail energy and DSO network charges), verifying contract end dates via CER.",
    },
    {
        "code": "GOPACS & MLOEA",
        "badge": "EAN Flexibility",
        "title_ennl": "GOPACS EAN Routing, MLOEA & Cable-Pooling Administration",
        "title_nl": "GOPACS EAN-routering, MLOEA & Cable Pooling",
        "title_en": "GOPACS EAN Routing, Sub-Metering & Cable Pooling",
        "body_ennl": "Links physical EAN-18 substation topology to commercial flexibility: enables MLOEA (multiple suppliers/BRPs on one connection for EV/BESS/solar), Energiewet Art. 3.109 Cable Pooling, and GOPACS intraday congestion redispatch.",
        "body_nl": "Koppelt fysieke EAN-18-nettopologie aan marktflexibiliteit: ondersteunt MLOEA (meerdere leveranciers op één aansluiting voor laadpalen/batterijen), Cable Pooling (Energiewet art. 3.109) en GOPACS-congestiebiedingen zonder onbalansverstoring.",
        "body_en": "Bridges physical EAN-18 substation topology with market flexibility: enables multi-supplier allocation Points (MLOEA) for EV/BESS assets, Energy Act Art. 3.109 Cable Pooling, and balance-neutral GOPACS congestion redispatch.",
    },
]


# ==============================================================================
# 3. 24 KEY DUTCH ENERGY ENTITIES REGISTER (4 FILTERABLE ROLE CATEGORIES)
# ==============================================================================

MARKET_ENTITIES: List[Dict[str, str]] = [
    # --- TSO & DSO (8) ---
    {
        "id": "MKT-01",
        "role": "TSO & DSO",
        "name": "TenneT Holding B.V. (TenneT TSO)",
        "ownership": "100% Dutch State (Ministry of Finance)",
        "ownership_nl": "100% Nederlandse Staat (Ministerie van Financiën)",
        "share_metric": "100% National EHV/HV TSO (110–380 kV + Offshore)",
        "share_metric_nl": "100% Landelijke TSO (110–380 kV + Net op Zee)",
        "footprint": "~11,000+ km HV/EHV circuits; cross-border interconnectors (NorNed, BritNed, COBRAcable, DE/BE); 2 GW offshore HVDC program.",
        "footprint_nl": "~11.000+ km HS/EHS-verbindingen; landsgrensoverschrijdende interconnectoren (NorNed, BritNed, COBRAcable, DE/BE) en 2 GW HVDC Net op Zee.",
        "congestion_role": "System balance (50 Hz) & upstream bottleneck on 115 of 119 Enexis HS/MS station records (Fase 2 met CM).",
        "congestion_role_nl": "Systeembalanshandhaving (50 Hz) & bovenliggend knelpunt op 115 van de 119 Enexis HS/MS-stationrecords (Fase 2 met CM).",
        "url": "https://capaciteitskaart.netbeheernederland.nl/",
    },
    {
        "id": "MKT-02",
        "role": "TSO & DSO",
        "name": "N.V. Nederlandse Gasunie / GTS",
        "ownership": "100% Dutch State (Ministry of Finance)",
        "ownership_nl": "100% Nederlandse Staat (Ministerie van Financiën)",
        "share_metric": "100% National Gas TSO (>12,000 km) & H2 Backbone",
        "share_metric_nl": "100% Landelijke Gas-TSO (>12.000 km) & Waterstofnet",
        "footprint": "Operates Gasunie Transport Services (GTS) high-pressure gas grid, Eemshaven/Gate LNG links, and Hynetwork Services national hydrogen backbone.",
        "footprint_nl": "Beheert via GTS het landelijke hogedrukgasnet, LNG-koppelingen (Eemshaven/Gate) en via Hynetwork Services het landelijke waterstofnetwerk.",
        "congestion_role": "Co-owner of EDSN; Hynetwork hydrogen conversion relieves GW-scale industrial electric-heating peaks in coastal & CES 3.0 clusters.",
        "congestion_role_nl": "Mede-eigenaar van EDSN; het waterstofnet ontlast het elektriciteitsnet van GW-pieken bij verduurzaming van de zware industrie.",
        "url": "https://www.gasunietransportservices.nl/",
    },
    {
        "id": "MKT-03",
        "role": "TSO & DSO",
        "name": "Liander N.V. (Alliander N.V.)",
        "ownership": "100% Public (75+ Provinces & Municipalities: Gelderland 44.7%, Friesland, Noord-Holland, Amsterdam)",
        "ownership_nl": "100% Publiek (provincies & gemeenten, o.a. Gelderland 44,7%, Friesland, Noord-Holland, Amsterdam)",
        "share_metric": "37.6% NL Electricity DSO (#1 — ~3.36M E-connections)",
        "share_metric_nl": "37,6% NL Elektriciteits-DSO (#1 — ~3,36 mln E-aansl.)",
        "footprint": "Largest regional DSO (~5.9M E+G EANs) serving Noord-Holland, Gelderland, Flevoland, Friesland, and parts of Zuid-Holland.",
        "footprint_nl": "Grootste regionale netbeheerder (~5,9 mln E+G EAN's) in Noord-Holland, Gelderland, Flevoland, Friesland en delen van Zuid-Holland.",
        "congestion_role": "Co-founder of GOPACS & EDSN; pioneered time-bound transport rights and smart-meter LV load monitoring across Amsterdam & Flevopolder.",
        "congestion_role_nl": "Medeoprichter van GOPACS & EDSN; koploper met tijdsduurgebonden contracten en LS-monitoring in o.a. Amsterdam en de Flevopolder.",
        "url": "https://www.alliander.com/nl/",
    },
    {
        "id": "MKT-04",
        "role": "TSO & DSO",
        "name": "Enexis Netbeheer B.V. (Enexis Groep)",
        "ownership": "100% Public (Provinces of NB 30.8%, OV 19.7%, LB 16.1%, GR 6.6%, DR 2.4% + 85+ Municipalities)",
        "ownership_nl": "100% Publiek (provincies NB 30,8%, OV 19,7%, LB 16,1%, GR 6,6%, DR 2,4% + >85 gemeenten)",
        "share_metric": "33.6% NL Electricity DSO (#2 — 2.99M E-connections)",
        "share_metric_nl": "33,6% NL Elektriciteits-DSO (#2 — 2,99 mln E-aansl.)",
        "footprint": "117,900 km active electricity grid (48,400 km MS + 69,400 km LS + 100 km TS), 118 physical HS/MS sites, ~5.24M E+G (2025) EANs across 5 provinces.",
        "footprint_nl": "117.900 km elektriciteitsnet (48.400 km MS + 69.400 km LS + 100 km TS), 118 fysieke HS/MS-locaties en ~5,24 mln E+G (2025) EAN's in 5 provincies.",
        "congestion_role": "Subject of this Atlas: 1,252.6 MW '26 Afname deficit, 596.4 GWh flex need, €6.91B '26–'28 CAPEX, Blokstroom, FUN (542 MW) & Enexis first GTO.",
        "congestion_role_nl": "Kernobject van deze Atlas: 1.252,6 MW afnametekort ('26), 596,4 GWh flexbehoefte, €6,91 mrd investeringsplan '26–'28, Blokstroom, FUN en eerste GTO van Enexis.",
        "url": "https://www.enexisgroep.nl/",
    },
    {
        "id": "MKT-05",
        "role": "TSO & DSO",
        "name": "Stedin Netbeheer B.V. (Stedin Groep)",
        "ownership": "100% Public (42 Municipalities incl. Rotterdam, Den Haag, Utrecht + Dutch State 11.9% stake)",
        "ownership_nl": "100% Publiek (42 gemeenten waaronder Rotterdam, Den Haag, Utrecht + Nederlandse Staat 11,9%)",
        "share_metric": "26.4% NL Electricity DSO (#3 — ~2.36M E-connections)",
        "share_metric_nl": "26,4% NL Elektriciteits-DSO (#3 — ~2,36 mln E-aansl.)",
        "footprint": "Serves dense urban Randstad (Zuid-Holland, Utrecht), Port of Rotterdam MS distribution, and Zeeland (~4.55M E+G EANs).",
        "footprint_nl": "Bedient de dichtbebouwde Zuidvleugel/Randstad (Zuid-Holland, Utrecht), het Rotterdamse havengebied (MS) en Zeeland (~4,55 mln E+G EAN's).",
        "congestion_role": "Severe structural TenneT/Stedin scarcity in Utrecht and Zeeland; co-leads EV smart-charging ('Netbewust Laden') with Enexis & Liander.",
        "congestion_role_nl": "Zware structurele schaarste in provincie Utrecht en Zeeland; trekt samen met Enexis en Liander 'Netbewust Laden' voor publieke laadpalen.",
        "url": "https://www.stedin.net/",
    },
    {
        "id": "MKT-06",
        "role": "TSO & DSO",
        "name": "Westland Infra Netbeheer B.V.",
        "ownership": "100% Public (Municipalities of Westland & Midden-Delfland via Juva)",
        "ownership_nl": "100% Publiek (gemeenten Westland & Midden-Delfland via N.V. Juva)",
        "share_metric": "0.8% NL Connections (~68k E-EANs; High MW Density)",
        "share_metric_nl": "0,8% NL Aansluitingen (~68k E-EAN's; hoge MW-dichtheid)",
        "footprint": "Specialized regional DSO for Europe's densest greenhouse horticulture cluster (Westland & Midden-Delfland).",
        "footprint_nl": "Gespecialiseerde regionale netbeheerder voor het glastuinbouwcluster in Westland en Midden-Delfland.",
        "congestion_role": "Extreme bidirectional power density from horticultural CHP (WKK), LED assimilation lighting, e-boilers, and geothermal heat pumps.",
        "congestion_role_nl": "Uitzonderlijk hoge tweerichtingsbelasting door tuinders-WKK's, LED-groeibelichting, e-boilers en geothermie.",
        "url": "https://www.westlandinfra.nl/",
    },
    {
        "id": "MKT-07",
        "role": "TSO & DSO",
        "name": "Coteq Netbeheer B.V.",
        "ownership": "100% Public (Twente Municipalities via Cogas Holding)",
        "ownership_nl": "100% Publiek (Twentse gemeenten via Cogas Holding)",
        "share_metric": "0.7% NL Electricity (~60k E-EANs + ~145k Gas)",
        "share_metric_nl": "0,7% NL Elektriciteit (~60k E-EAN's + ~145k gas)",
        "footprint": "Operates urban electricity grids in Almelo, Oldenzaal, and Goor (surrounded by Enexis Overijssel territory) plus Twente gas grids.",
        "footprint_nl": "Beheert elektriciteitsnetten in Almelo, Oldenzaal en Goor (ingesloten door Enexis Overijssel) en gasnetten in Twente/Salland.",
        "congestion_role": "Directly interfaces with TenneT/Enexis Twente 110 kV pocket (Almelo Mosterdpot / Tusveld & Hengelo substations).",
        "congestion_role_nl": "Direct gekoppeld aan de TenneT/Enexis 110 kV-pocket in Twente (stations Almelo Mosterdpot, Tusveld en Hengelo).",
        "url": "https://www.coteqnetbeheer.nl/",
    },
    {
        "id": "MKT-08",
        "role": "TSO & DSO",
        "name": "N.V. RENDO",
        "ownership": "100% Public (9 Municipalities in South Drenthe & North Overijssel)",
        "ownership_nl": "100% Publiek (9 gemeenten in Zuid-Drenthe en Noord-Overijssel)",
        "share_metric": "0.5% NL Electricity (~36k E-EANs + ~105k Gas)",
        "share_metric_nl": "0,5% NL Elektriciteit (~36k E-EAN's + ~105k gas)",
        "footprint": "Regional electricity & gas DSO serving Hoogeveen, Meppel, Steenwijkerland, and Westerveld enclaves.",
        "footprint_nl": "Regionale elektriciteits- en gasnetbeheerder in o.a. Hoogeveen, Meppel, Steenwijkerland en Westerveld.",
        "congestion_role": "Coupled upstream to TenneT 110 kV Regio Noord (Hoogeveen & Meppel corridors) alongside Enexis Drenthe/Overijssel.",
        "congestion_role_nl": "Bovenliggend gekoppeld aan het TenneT 110 kV-net in Regio Noord (Hoogeveen/Meppel) grenzend aan Enexis Drenthe/Overijssel.",
        "url": "https://www.rendonetwerken.nl/",
    },
    # --- DATA, GOVERNANCE & MARKET HUBS (4) ---
    {
        "id": "MKT-09",
        "role": "Data & Market Hub",
        "name": "EDSN B.V. (Energie Data Services Nederland)",
        "ownership": "100% Jointly Owned by TenneT, GTS & the Regional DSOs",
        "ownership_nl": "100% Gezamenlijk eigendom van TenneT, GTS en de regionale netbeheerders",
        "share_metric": "100% National Clearinghouse (16.4M+ EANs • 9.3B+ msgs/yr)",
        "share_metric_nl": "100% Landelijk dataknooppunt (16,4 mln+ EAN's • 9,3 mrd+ ber./jr)",
        "footprint": "Central IT & data backbone (Amersfoort): operates C-AR, CER, P4 smart-meter gateway, switching hub (>2.7M/yr), and Allocatie 2.0 (cSMA).",
        "footprint_nl": "Centrale IT- en datruggengraat (Amersfoort): beheert C-AR, CER, P4-poort, switchverkeer (>2,7 mln/jr) en Allocatie 2.0 (cSMA).",
        "congestion_role": "Supports 15-min smart-meter allocation (Tranche 4 live 1 May 2026), MLOEA and EAN validation. Settlement data do not confer public access to household voltage telemetry or device control; each use requires appropriate authorisation and privacy assessment.",
        "congestion_role_nl": "Ondersteunt kwartierallocatie (Tranche 4 per 1 mei 2026), MLOEA en EAN-validatie. Verrekengegevens geven geen openbare toegang tot huishoudelijke spanningstelemetrie of apparaatsturing; elk gebruik vereist passende bevoegdheid en privacytoetsing.",
        "url": "https://www.edsn.nl/",
    },
    {
        "id": "MKT-10",
        "role": "Data & Market Hub",
        "name": "MFFBAS & Netbeheer Nederland",
        "ownership": "Statutory Sector Governance (MFFBAS) & Association of All 8 Grid Operators (NBNL)",
        "ownership_nl": "Wettelijk Marktfaciliteringsforum (MFFBAS) & Koepel van alle 8 netbeheerders (NBNL)",
        "share_metric": "Statutory Market Rulebook & Landelijke Capaciteitskaart",
        "share_metric_nl": "Wettelijk Afsprakenstelsel & Landelijke Capaciteitskaart",
        "footprint": "MFFBAS governs market processes under the 2026 Energiewet; Netbeheer Nederland coordinates grid investment scenarios (II3050) and the national Capacity Map.",
        "footprint_nl": "MFFBAS beheert het afsprakenstelsel onder de Energiewet; Netbeheer Nederland coördineert II3050-scenario's en de landelijke Capaciteitskaart.",
        "congestion_role": "Standardizes GTO contracts, TDTR/TBTR tariffs, Netbewust Laden, and uniform national scarcity phase definitions (Fase 0 / 1 / 2 / 3).",
        "congestion_role_nl": "Standaardiseert GTO-contracten, TDTR/TBTR, Netbewust Laden en de uniforme kleurcodes op de landelijke Capaciteitskaart.",
        "url": "https://www.mffbas.nl/",
    },
    {
        "id": "MKT-11",
        "role": "Data & Market Hub",
        "name": "ACM (Autoriteit Consument & Markt)",
        "ownership": "Independent Crown Regulator (Ministry of Economic Affairs & Climate)",
        "ownership_nl": "Onafhankelijke markttoezichthouder (ZBO onder EZ / KGG)",
        "share_metric": "National Energy Regulator (x-factor WACC, Netcode & ~58 Licenses)",
        "share_metric_nl": "Nationale Energietoezichthouder (tarieven, Netcode & ~58 vergunningen)",
        "footprint": "Sets DSO allowed revenues, approves Netcode elektriciteit code decisions, licenses retail suppliers, and publishes the Retail Energy Monitor.",
        "footprint_nl": "Stelt toegestane netbeheerinkomsten vast, wijzigt de Netcode elektriciteit, verleent leveringsvergunningen en publiceert de Energiemonitor.",
        "congestion_role": "Enacted >1 MW CM participation duty (ACM/UIT/626951), Blokstroom/TDTR (619367), GTOs (636594), and societal prioritization (652233).",
        "congestion_role_nl": "Stelde de >1 MW deelnameplicht (626951), alternatieve transportrechten (619367), GTO's (636594) en maatschappelijk prioriteren (652233) vast.",
        "url": "https://www.acm.nl/nl/energie",
    },
    {
        "id": "MKT-12",
        "role": "Data & Market Hub",
        "name": "EPEX SPOT, ICE Endex & GOPACS",
        "ownership": "EPEX SPOT: EEX Group 51% / HGRT (TSOs) 49%; ICE Endex: Intercontinental Exchange 100%; GOPACS: Dutch grid operators",
        "ownership_nl": "EPEX SPOT: EEX Group 51% / HGRT (TSO's) 49%; ICE Endex: Intercontinental Exchange 100%; GOPACS: Nederlandse netbeheerders",
        "share_metric": "Day-Ahead / 15-min Intraday Spot, TTF/Power Futures & IDCONS",
        "share_metric_nl": "Day-Ahead / Intraday spotbeurs, futures & GOPACS IDCONS",
        "footprint": "EPEX SPOT clears Dutch Day-Ahead & Intraday electricity (coupled across EU SDAC/SIDC); ICE Endex (Amsterdam) clears power & TTF futures; GOPACS links intraday orders to EAN grid zones.",
        "footprint_nl": "EPEX SPOT vormt de Nederlandse Day-Ahead en Intraday stroomprijs; ICE Endex (Amsterdam) verhandelt futures; GOPACS koppelt orders aan EAN-congestiezones.",
        "congestion_role": "EPEX hourly/15-min prices drive ~12% dynamic retail contracts; GOPACS settles locational Intraday Congestion Spreads (IDCONS) without national imbalance.",
        "congestion_role_nl": "EPEX-prijzen sturen ~12% dynamische klantcontracten; GOPACS verrekent locatiegebonden congestiespreads (IDCONS) met behoud van landelijke balans.",
        "url": "https://www.gopacs.eu/",
    },
    # --- RETAIL ENERGY SUPPLIERS (6) ---
    {
        "id": "MKT-13",
        "role": "Supplier",
        "name": "Essent N.V. (incl. Energiedirect, Vandebron & Powerhouse)",
        "ownership": "100% E.ON SE (Essen, Germany; HQ 's-Hertogenbosch)",
        "ownership_nl": "100% E.ON SE (Duitsland; hoofdkantoor 's-Hertogenbosch)",
        "share_metric": "~29.0% NL Retail Share (#1 — ~3.3M Customer Contracts)",
        "share_metric_nl": "~29,0% NL Retail-marktaandeel (#1 — ~3,3 mln klantcontracten)",
        "footprint": "Largest Dutch retail supplier group; operates mass-market Essent, digital challenger Energiedirect, green P2P platform Vandebron, and B2B Powerhouse.",
        "footprint_nl": "Grootste Nederlandse energieleverancier; voert de merken Essent, Energiedirect, Vandebron (groene stroom/curtailment) en B2B-platform Powerhouse.",
        "congestion_role": "Major BRP (PV) & CSP; Vandebron and Powerhouse actively curtail wind/solar and steer EV/BESS fleets during negative EPEX & GOPACS congestion hours.",
        "congestion_role_nl": "Grote PV en CSP; Vandebron en Powerhouse sturen wind/zon-afschakeling en slim laden actief op negatieve EPEX-prijzen en GOPACS.",
        "url": "https://www.essent.nl/",
    },
    {
        "id": "MKT-14",
        "role": "Supplier",
        "name": "Eneco Groep (incl. Oxxio & AgroEnergy)",
        "ownership": "Mitsubishi Corporation (80%) & Chubu Electric Power (20%) (HQ Rotterdam)",
        "ownership_nl": "Mitsubishi Corporation (80%) & Chubu Electric Power (20%) (HQ Rotterdam)",
        "share_metric": "~22.0% NL Retail Share (#2) + ~12% NL Generation Fleet",
        "share_metric_nl": "~22,0% NL Retail-marktaandeel (#2) + ~12% NL Productievloot",
        "footprint": "Integrated clean-energy supplier, producer, and district-heating operator (~2.1M NL customers); AgroEnergy is market leader in greenhouse WKK trading.",
        "footprint_nl": "Geïntegreerd energie- en warmtebedrijf (~2,1 mln klanten); dochter AgroEnergy is marktleider in glastuinbouw-WKK en e-boiler optimalisatie.",
        "congestion_role": "Operates giant virtual power plant (CrowdNett / e-boilers / industrial BESS / offshore wind curtailment) and accredits CSPs across Enexis & Stedin.",
        "congestion_role_nl": "Beheert een grote virtuele centrale (e-boilers, batterijen, glastuinbouw-WKK en windcurtailment) als CSP in congestiegebieden.",
        "url": "https://www.eneco.nl/",
    },
    {
        "id": "MKT-15",
        "role": "Supplier",
        "name": "Vattenfall N.V. (ex-Nuon; incl. DELTA Energie & Powerpeers)",
        "ownership": "100% Kingdom of Sweden (HQ Amsterdam)",
        "ownership_nl": "100% Zweedse Staat (hoofdkantoor Amsterdam)",
        "share_metric": "~21.0% NL Retail Share (#3) + ~15% NL Generation Fleet",
        "share_metric_nl": "~21,0% NL Retail-marktaandeel (#3) + ~15% NL Productievloot",
        "footprint": "Integrated retail supplier (~2.0M customers), largest Dutch district-heating operator, public EV charging network (InCharge), and #2 Dutch power producer.",
        "footprint_nl": "Geïntegreerde leverancier (~2,0 mln klanten), grootste stadsverwarmingsbeheerder, publiek laadnetwerk (InCharge) en top-2 stroomproducent.",
        "congestion_role": "Pioneered subsidy-free 1.5 GW Hollandse Kust Zuid offshore wind (coupled to industrial off-take) and smart public EV peak-shaving.",
        "congestion_role_nl": "Bouwde het subsidievrije windpark Hollandse Kust Zuid (1,5 GW) en past grootschalig 'Netbewust Laden' toe op duizenden publieke laadpunten.",
        "url": "https://www.vattenfall.nl/",
    },
    {
        "id": "MKT-16",
        "role": "Supplier",
        "name": "Budget Energie (Nuts Groep B.V.)",
        "ownership": "Independent Dutch Private Group (Nuts Groep, Amsterdam)",
        "ownership_nl": "Onafhankelijke Nederlandse groep (Nuts Groep B.V., Amsterdam)",
        "share_metric": "~8.5% NL Retail Share (#4 — Largest Non-Big-3 Challenger)",
        "share_metric_nl": "~8,5% NL Retail-marktaandeel (#4 — grootste uitdager na Grote Drie)",
        "footprint": "Bundles electricity, gas, and telecom/fiber for ~850k+ Dutch households with low-overhead digital operations.",
        "footprint_nl": "Combineert elektriciteit, gas en telecom voor ruim 850.000 Nederlandse huishoudens via een efficiënt digitaal platform.",
        "congestion_role": "Introduced off-peak/free-weekend solar hours encouraging residential load shifting into midday PV surplus windows.",
        "congestion_role_nl": "Introduceerde dal- en gratis-stroomuren in het weekend om huishoudelijk verbruik naar zonnige middagpieken te verschuiven.",
        "url": "https://www.budgetthuis.nl/energie/",
    },
    {
        "id": "MKT-17",
        "role": "Supplier",
        "name": "Greenchoice",
        "ownership": "Energie Concurrent B.V. 70% / Eneco Consumenten B.V. 30% (2025 annual accounts)",
        "ownership_nl": "Energie Concurrent B.V. 70% / Eneco Consumenten B.V. 30% (jaarrekening 2025)",
        "share_metric": "~7.5% NL Retail Share (#5 — ~700k Green Customers)",
        "share_metric_nl": "~7,5% NL Retail-marktaandeel (#5 — ~700k groene klanten)",
        "footprint": "100% renewable-focused supplier partnering with >130 local Dutch citizen energy cooperatives (*energiecoöperaties*) and home-battery programs.",
        "footprint_nl": "100% groene leverancier en partner van >130 lokale burger-energiecoöperaties, zonneparken en thuisbatterijprojecten.",
        "congestion_role": "Active partner in Enexis residential flexibility & home-battery/inverter curtailment pilots to relieve 0.4 kV LS voltage rise.",
        "congestion_role_nl": "Actieve partner in Enexis-pilots met thuisbatterijen en slimme omvormers tegen spanningsopdrijving op het 0,4 kV LS-net.",
        "url": "https://jaarverslag.greenchoice.nl/jaarverslag-2025/onze-jaarcijfers/toelichting-op-de-enkelvoudige-balans-per-31-december-2025/eigen-vermogen",
    },
    {
        "id": "MKT-18",
        "role": "Supplier",
        "name": "Dynamic EPEX Suppliers (ANWB Energie, Zonneplan, Tibber, Frank, NextEnergy)",
        "ownership": "Dutch Mobility Association (ANWB), Solar/Tech Specialists & European Scale-ups",
        "ownership_nl": "ANWB (EnergyZero), Nederlandse zon-/techbedrijven (Zonneplan) & Europese scale-ups",
        "share_metric": "~8.0% Combined Retail Share (~12% of KV on Dynamic Tariffs)",
        "share_metric_nl": "~8,0% Gezamenlijk aandeel (~12% KV op dynamische contracten)",
        "footprint": "Pass through direct EPEX SPOT hourly/15-min wholesale prices + fixed procurement fee, paired with P1 dongles, EV apps, and home batteries.",
        "footprint_nl": "Berekenen directe EPEX SPOT uur-/kwartierprijzen door zonder risicomarge voor vaste contracten, gekoppeld aan P1-dongles, laadapps en thuisaccu's.",
        "congestion_role": "Allocatie 2.0 (1 May 2026) supports settlement using measured electricity flows. Access to household readings and EV/battery control requires its own lawful basis and authorisation; settlement is not a public control feed.",
        "congestion_role_nl": "Allocatie 2.0 (1 mei 2026) ondersteunt verrekening op basis van gemeten elektriciteitsstromen. Toegang tot huishoudelijke standen en EV-/batterijsturing vereist een eigen grondslag en bevoegdheid; allocatie is geen openbare stuurfeed.",
        "url": "https://www.epexspot.com/en",
    },
    # --- ELECTRICITY PRODUCERS & FLEET OPERATORS (6) ---
    {
        "id": "MKT-19",
        "role": "Producer",
        "name": "RWE Generation NL B.V.",
        "ownership": "100% RWE AG (Essen, Germany; NL Hub Geertruidenberg)",
        "ownership_nl": "100% RWE AG (Essen, Duitsland; NL-hoofdkantoor Geertruidenberg)",
        "share_metric": "~18.0% NL Generation Share (#1 Dispatchable + Wind Fleet)",
        "share_metric_nl": "~18,0% NL Productieaandeel (#1 Regelbare + Windvloot)",
        "footprint": "Operates Eemshaven (1,560 MW coal/biomass), Magnum Eemshaven (1,410 MW H2-ready CCGT acquired from Vattenfall), Claus C Maasbracht (1,304 MW CCGT), Amer 9 (biomass), Moerdijk, and OranjeWind (795 MW offshore).",
        "footprint_nl": "Exploiteert Eemshaven (1.560 MW), Magnum Eemshaven (1.410 MW H2-ready STEG overgenomen van Vattenfall), Claus C Maasbracht (1.304 MW), Amer 9 en OranjeWind.",
        "congestion_role": "Anchors 380 kV voltage/inertia at Enexis's core EHV nodes (Eemshaven, Maasbracht, Geertruidenberg, Moerdijk) and develops H2 electrolyzers.",
        "congestion_role_nl": "Verankert 380 kV-spanning en regelvermogen op cruciale Enexis/TenneT-knooppunten (Eemshaven, Maasbracht, Geertruidenberg, Moerdijk).",
        "url": "https://www.rwe.com/en/",
    },
    {
        "id": "MKT-20",
        "role": "Producer",
        "name": "TTEP Netherlands B.V. (formerly EP NL)",
        "ownership": "TTEP: TotalEnergies 50% / EPH 50%; transaction completed 29 April 2026",
        "ownership_nl": "TTEP: TotalEnergies 50% / EPH 50%; transactie afgerond op 29 april 2026",
        "share_metric": "~9.0% NL Generation Share (~2.6 GW Flexible Gas CCGTs)",
        "share_metric_nl": "~9,0% NL Productieaandeel (~2,6 GW flexibele STEG-gasvloot)",
        "footprint": "Second-largest gas-fired operator in NL following 2023–2024 acquisitions: Sloecentrale (870 MW, Zeeland), Rijnmond (800 MW), MaasStroom (426 MW), and 50% of Enecogen (870 MW).",
        "footprint_nl": "Op één na grootste gasproducent in NL met Sloecentrale (870 MW), Rijnmond Energie (800 MW), MaasStroom (426 MW) en 50% van Enecogen (870 MW).",
        "congestion_role": "Provides rapid ramp-up dispatch during Dunkelflaute wind dips and 2025 exports (30.355 TWh gross nationally; CBS preliminary), including Germany and Belgium.",
        "congestion_role_nl": "Levert snel opregelbaar gasvermogen tijdens windluwe periodes (Dunkelflaute) en de recordexport van 2025 (132 TWh nationale productie).",
        "url": "https://ttep.nl/ep-nl-wordt-ttep/",
    },
    {
        "id": "MKT-21",
        "role": "Producer",
        "name": "Uniper Benelux N.V.",
        "ownership": "Federal Republic of Germany (~99% state-stabilized parent Uniper SE; HQ Rotterdam)",
        "ownership_nl": "Bondsrepubliek Duitsland (~99% moederbedrijf Uniper SE; HQ Rotterdam)",
        "share_metric": "~8.0% NL Generation Share (~1.6 GW Thermal & District CHP)",
        "share_metric_nl": "~8,0% NL Productieaandeel (~1,6 GW thermisch & warmte-WKK)",
        "footprint": "Operates Maasvlakte Power Plant 3 (MPP3, 1,070 MW ultra-supercritical coal/biomass) plus urban/industrial CHP & CCGT plants in Leiden, Den Haag, and Roosendaal.",
        "footprint_nl": "Exploiteert Maasvlakte Centrale MPP3 (1.070 MW kolen/biomassa) plus stadsverwarmings- en industriële WKK/STEG-eenheden in Leiden, Den Haag en Roosendaal.",
        "congestion_role": "Supplies Maasvlakte 380 kV backbone and local MS/HS industrial steam-electricity nodes (including Roosendaal in Noord-Brabant).",
        "congestion_role_nl": "Voedt het 380 kV-knooppunt Maasvlakte en regionale warmte/kracht-netten (waaronder Roosendaal in Noord-Brabant).",
        "url": "https://www.emissieautoriteit.nl/",
    },
    {
        "id": "MKT-22",
        "role": "Producer",
        "name": "ENGIE Energie Nederland N.V.",
        "ownership": "100% ENGIE S.A. (Paris, France; NL Hub Zwolle / Rotterdam)",
        "ownership_nl": "100% ENGIE S.A. (Frankrijk; NL-vestigingen o.a. Zwolle / Rotterdam)",
        "share_metric": "~6.0% NL Generation Share + ~4% B2C/B2B Supply",
        "share_metric_nl": "~6,0% NL Productieaandeel + ~4% B2C/B2B Levering",
        "footprint": "Operates Maxima Centrale Lelystad (880 MW gas CCGT), Eemscentrale units, industrial utility services, and onshore solar/wind + BESS.",
        "footprint_nl": "Exploiteert de Maxima Centrale in Lelystad (880 MW STEG), eenheden op de Eemscentrale, industriële energievoorziening en zonne-/batterijparken.",
        "congestion_role": "Major B2B congestion-service provider (CSP) and co-located battery developer at Eemshaven and Flevoland/Overijssel corridors.",
        "congestion_role_nl": "Grote zakelijke CSP en ontwikkelaar van grootschalige batterijopslag bij o.a. Eemshaven en Lelystad.",
        "url": "https://www.engie.nl/",
    },
    {
        "id": "MKT-23",
        "role": "Producer",
        "name": "N.V. EPZ (Kerncentrale Borssele)",
        "ownership": "ZEH Energy B.V. 70% / Energy Resources Holding B.V. (RWE) 30%; proposed state acquisition of ZEH Energy remained conditional at 30 October 2026",
        "ownership_nl": "ZEH Energy B.V. 70% / Energy Resources Holding B.V. (RWE) 30%; voorgenomen staatsovername van ZEH Energy was op 30 oktober 2026 nog voorwaardelijk",
        "share_metric": "~3.4%–4.0% NL Electricity (~4.0–4.5 TWh CO2-Free Baseload)",
        "share_metric_nl": "~3,4%–4,0% NL Stroomproductie (~4,0–4,5 TWh CO2-vrije basislast)",
        "footprint": "Operates the Netherlands' sole commercial nuclear power plant at Borssele (485 MW net PWR, operating license extension & two new 1+ GW reactor studies underway).",
        "footprint_nl": "Exploiteert de enige commerciële kerncentrale van Nederland in Borssele (485 MW netto drukwaterreactor; bedrijfsduurverlenging & nieuwbouwstudies lopen).",
        "congestion_role": "Shares the Borssele 380 kV TenneT hub with >1.5 GW offshore wind farms, requiring tight TenneT/Stedin Zeeland export corridor management.",
        "congestion_role_nl": "Deelt het 380 kV-station Borssele met >1,5 GW wind op zee, cruciaal voor het congestiebeheer op de Zeeuwse/Brabantse 380 kV-corridor.",
        "url": "https://www.epz.nl/wie-wij-zijn/over-ons/bestuur/",
    },
    {
        "id": "MKT-24",
        "role": "Producer",
        "name": "Offshore Wind Consortia & 2.8M+ Decentralized Prosumers",
        "ownership": "Ørsted, Shell, Northland Power, TotalEnergies + >2.8M Dutch Households, Farmers & Horticulturists",
        "ownership_nl": "Ørsted, Shell, Northland Power, TotalEnergies + >2,8 mln huishoudens, agrariërs & tuinders",
        "share_metric": "~28.0% Combined Generation (~10% Offshore Consortia + ~18% Prosumers/WKK)",
        "share_metric_nl": "~28,0% Gezamenlijk aandeel (~10% Noordzee-consortia + ~18% decentraal/WKK)",
        "footprint": "4.7+ GW operational North Sea wind (scaling toward 21 GW) plus >25 GWp distributed solar PV (1.24M PV rooftops in Enexis alone) and ~3.5 GW greenhouse CHP.",
        "footprint_nl": "4,7+ GW operationele wind op zee (groeiend richting 21 GW) plus >25 GWp decentrale zon-PV (waarvan 1,24 mln daken bij Enexis) en ~3,5 GW tuinders-WKK.",
        "congestion_role": "Primary driver of reverse-power Opwek congestion (2,228.3 MW Enexis '35 Opwek deficit) and midday negative EPEX prices.",
        "congestion_role_nl": "Hoofdoorzaak van teruglevercongestie (2.228,3 MW Enexis opwektekort in 2035) en negatieve EPEX-middagprijzen.",
        "url": "https://www.cbs.nl/nl-nl",
    },
]


# ==============================================================================
# 4. PURE INLINE SVG GRAPHICAL GENERATORS (THEME-AWARE, ZERO CDN)
# ==============================================================================

def build_svg_donut(
    segments: List[Tuple[str, float, str]],
    center_top: str,
    center_sub: str,
    aria_label: str,
    size: int = 176,
) -> str:
    """Renders a crisp, gap-separated institutional SVG ring-donut chart."""
    cx = cy = size / 2.0
    r = 62.0
    circumference = 2.0 * math.pi * r
    offset_pct = 0.0
    circles: List[str] = []
    gap_px = 2.2

    for label, pct, color in segments:
        seg_len = max(0.5, (pct / 100.0) * circumference - gap_px)
        dash_offset = -((offset_pct / 100.0) * circumference)
        safe_lbl = html.escape(f"{label}: {pct:.1f}%")
        circles.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" '
            f'stroke="{color}" stroke-width="20" '
            f'stroke-dasharray="{seg_len:.2f} {circumference:.2f}" '
            f'stroke-dashoffset="{dash_offset:.2f}" '
            f'transform="rotate(-90 {cx:.1f} {cy:.1f})">'
            f"<title>{safe_lbl}</title></circle>"
        )
        offset_pct += pct

    return (
        f'<svg viewBox="0 0 {size} {size}" style="width:{size}px; height:{size}px; flex-shrink:0; display:block;" '
        f'role="img" aria-label="{html.escape(aria_label)}">'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="var(--track)" stroke-width="20" />'
        + "".join(circles)
        + f'<text x="{cx:.1f}" y="{cy - 3:.1f}" fill="var(--fg)" font-size="16" font-weight="700" text-anchor="middle">{html.escape(center_top)}</text>'
        + f'<text x="{cx:.1f}" y="{cy + 14:.1f}" fill="var(--muted)" font-size="10" font-weight="600" text-anchor="middle">{html.escape(center_sub)}</text>'
        + "</svg>"
    )


def build_dso_territory_svg(prov_geo: Dict[str, Any]) -> str:
    """Renders an official Kadaster/CBS 12-province map color-coded by Dutch regional DSO concession."""
    enexis_provs = {"Groningen", "Drenthe", "Overijssel", "Noord-Brabant", "Limburg"}
    liander_provs = {"Friesland", "Noord-Holland", "Flevoland", "Gelderland"}
    # Stedin primary: Zuid-Holland, Utrecht, Zeeland

    poly_parts: List[str] = []
    label_parts: List[str] = []
    for pname, rings in prov_geo.items():
        path_d = _rings_to_path(rings)
        pts = [_project_dso_map(pt[1], pt[0]) for ring in rings for pt in ring]
        cx = round((min(p[0] for p in pts) + max(p[0] for p in pts)) / 2.0, 1)
        cy = round((min(p[1] for p in pts) + max(p[1] for p in pts)) / 2.0, 1)
        if pname == "Limburg":
            cy += 12.0
        elif pname == "Noord-Holland":
            cy += 8.0

        if pname in enexis_provs:
            fill, dso_short = "#1d4ed8", "Enexis"
            fill_op = "0.26"
        elif pname in liander_provs:
            fill, dso_short = "#059669", "Liander"
            fill_op = "0.24"
        else:
            fill, dso_short = "#d97706", "Stedin"
            fill_op = "0.24"

        short_prov = {
            "Noord-Brabant": "NB",
            "Noord-Holland": "NH",
            "Zuid-Holland": "ZH",
            "Overijssel": "OV",
            "Gelderland": "GD",
            "Groningen": "GR",
            "Friesland": "FR",
            "Flevoland": "FL",
            "Drenthe": "DR",
            "Utrecht": "UT",
            "Limburg": "LB",
            "Zeeland": "ZL",
        }.get(pname, pname[:2].upper())

        poly_parts.append(
            f'<path d="{path_d}" fill="{fill}" fill-opacity="{fill_op}" stroke="var(--map-enexis-stroke)" stroke-width="1.1" '
            f'style="cursor:pointer;" data-action="filter-dso-map" data-dso-query="{dso_short}" data-prov-name="{html.escape(pname)}">'
            f"<title>{html.escape(pname)} — Primary DSO: {dso_short} (Click to filter directory)</title></path>"
        )
        label_parts.append(
            f'<text x="{cx}" y="{cy}" fill="var(--map-label)" stroke="var(--map-label-halo)" stroke-width="2.4" '
            f'style="paint-order:stroke;" font-size="9.5" font-weight="650" text-anchor="middle" pointer-events="none">'
            f"{short_prov}</text>"
        )

    # Regional specialist DSO enclave pins: Westland Infra (51.99N, 4.22E), Coteq Almelo (52.36N, 6.66E), RENDO Hoogeveen (52.72N, 6.48E)
    enclaves = [
        (51.99, 4.22, "Westland Infra (0.8%)", -8, 12),
        (52.36, 6.66, "Coteq (0.7%)", -6, 13),
        (52.72, 6.48, "RENDO (0.5%)", -6, -7),
    ]
    pin_parts: List[str] = []
    for lat, lon, lbl, dx, dy in enclaves:
        px, py = _project_dso_map(lat, lon)
        pin_parts.append(
            f'<circle cx="{px}" cy="{py}" r="4.8" fill="#64748b" stroke="var(--map-marker-stroke)" stroke-width="1.3" '
            f'style="cursor:pointer;" data-action="filter-dso-map" data-dso-query="{html.escape(lbl.split(" ")[0])}">'
            f"<title>{html.escape(lbl)} — Click to filter directory</title></circle>"
            f'<text x="{px + dx:.1f}" y="{py + dy:.1f}" fill="var(--fg-soft)" stroke="var(--map-label-halo)" stroke-width="2.2" '
            f'style="paint-order:stroke;" font-size="8.2" font-weight="600" text-anchor="middle" pointer-events="none">{html.escape(lbl.split(" ")[0])}</text>'
        )

    return (
        '<svg id="nl-dso-concession-svg" viewBox="0 0 412 476" style="width:100%; max-width:255px; height:auto; display:block; background:var(--map-sea); '
        'border:1px solid var(--border); border-radius:8px;" role="img" '
        'aria-label="Netherlands Regional Electricity DSO Service Territories Map (PDOK CBS Boundaries)">'
        + "".join(poly_parts)
        + "".join(pin_parts)
        + "".join(label_parts)
        + '<g transform="translate(10, 14)">'
        '<rect x="0" y="0" width="128" height="68" rx="5" fill="var(--card)" fill-opacity="0.92" stroke="var(--border)" />'
        '<circle cx="11" cy="14" r="4" fill="#059669" /><text x="20" y="17.5" fill="var(--fg)" font-size="8.8" font-weight="600">Liander (37.6%)</text>'
        '<circle cx="11" cy="29" r="4" fill="#1d4ed8" /><text x="20" y="32.5" fill="var(--fg)" font-size="8.8" font-weight="600">Enexis (33.6%)</text>'
        '<circle cx="11" cy="44" r="4" fill="#d97706" /><text x="20" y="47.5" fill="var(--fg)" font-size="8.8" font-weight="600">Stedin (26.4%)</text>'
        '<circle cx="11" cy="58" r="4" fill="#64748b" /><text x="20" y="61.5" fill="var(--muted)" font-size="8.4">3 Enclaves (2.4%)</text>'
        "</g></svg>"
    )


def build_value_chain_svg() -> str:
    """
    Wide institutional architecture diagram (`viewBox="0 0 1060 324"`):
    Shows Physical 50 Hz Power Flow, Commercial/BRP Market Flow, and the EDSN Data Clearinghouse Spine.
    Uses semantic CSS custom properties so all 5 Studio Themes render with crisp contrast.
    """
    return """<svg id="nl-value-chain-svg" viewBox="0 0 1060 324" style="width:100%; height:auto; display:block;" role="img" aria-label="Architecture of the Dutch Electricity Market: Physical Flow, Commercial Balancing Flow, and EDSN Data Clearinghouse">
  <!-- Track Labels on Left Margin -->
  <rect x="10" y="14" width="1040" height="92" rx="8" fill="var(--subcard)" stroke="var(--border)" stroke-width="1" />
  <rect x="10" y="118" width="1040" height="92" rx="8" fill="var(--subcard)" stroke="var(--border)" stroke-width="1" />
  <rect x="10" y="224" width="1040" height="88" rx="8" fill="var(--card)" stroke="var(--blue)" stroke-width="1.4" />

  <text x="24" y="31" fill="var(--blue-text)" font-size="9.5" font-weight="700" letter-spacing="0.06em">1. PHYSICAL 50 Hz ELECTRON FLOW (UNBUNDLED PUBLIC MONOPOLY GRIDS — SPLITSINGSWET &amp; 2026 ENERGIEWET)</text>
  <text x="24" y="135" fill="var(--amber-text)" font-size="9.5" font-weight="700" letter-spacing="0.06em">2. COMMERCIAL WHOLESALE, BALANCING (BRP / PV) &amp; RETAIL SUPPLY FLOW (COMPETITIVE MARKET)</text>
  <text x="24" y="242" fill="var(--fg)" font-size="9.5" font-weight="700" letter-spacing="0.06em">3. EDSN &amp; MFFBAS NATIONAL DATA CLEARINGHOUSE SPINE (16.4M+ EAN-18 • 9.3B+ MESSAGES/YR • ALLOCATIE 2.0)</text>

  <!-- TRACK 1: PHYSICAL NODES -->
  <line x1="238" y1="68" x2="824" y2="68" stroke="var(--blue)" stroke-width="2.2" />
  <polygon points="264,68 256,64 256,72" fill="var(--blue)" />
  <polygon points="528,68 520,64 520,72" fill="var(--blue)" />
  <polygon points="802,68 794,64 794,72" fill="var(--emerald)" />
  <polygon points="782,68 790,64 790,72" fill="var(--emerald)" />

  <rect x="24" y="40" width="214" height="56" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
  <rect x="24" y="40" width="214" height="3" rx="1.5" fill="var(--amber)" />
  <text x="131" y="57" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">Producers (132 TWh in 2025)</text>
  <text x="131" y="71" fill="var(--muted)" font-size="9.5" text-anchor="middle">RWE, Vattenfall, Eneco, EP NL, Uniper</text>
  <text x="131" y="84" fill="var(--muted)" font-size="9" text-anchor="middle">CCGT (36.5%) • Wind (26.5%) • PV (18.5%)</text>

  <rect x="268" y="40" width="234" height="56" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
  <rect x="268" y="40" width="234" height="3" rx="1.5" fill="var(--blue)" />
  <text x="385" y="57" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">National TSO: TenneT (&amp; GTS Gas)</text>
  <text x="385" y="71" fill="var(--muted)" font-size="9.5" text-anchor="middle">380 / 220 / 150 / 110 kV + Net op Zee</text>
  <text x="385" y="84" fill="var(--red-text)" font-size="9" font-weight="600" text-anchor="middle">100% Dutch State • 50 Hz System Balance</text>

  <rect x="532" y="40" width="244" height="56" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
  <rect x="532" y="40" width="244" height="3" rx="1.5" fill="var(--blue)" />
  <text x="654" y="57" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">6 Regional DSOs (Netbeheerders)</text>
  <text x="654" y="71" fill="var(--muted)" font-size="9.5" text-anchor="middle">Liander (37.6%) • Enexis (33.6%) • Stedin (26.4%)</text>
  <text x="654" y="84" fill="var(--muted)" font-size="9" text-anchor="middle">+ Westland, Coteq, RENDO (HS/MS → 0.4 kV)</text>

  <rect x="806" y="40" width="230" height="56" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
  <rect x="806" y="40" width="230" height="3" rx="1.5" fill="var(--emerald)" />
  <text x="921" y="57" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">End-Users &amp; Prosumers (8.95M E-EAN)</text>
  <text x="921" y="71" fill="var(--muted)" font-size="9.5" text-anchor="middle">KV ≤ 3×80 A (Households/SME, 2.8M PV)</text>
  <text x="921" y="84" fill="var(--emerald-text)" font-size="9" font-weight="600" text-anchor="middle">GV &gt; 3×80 A (GTV Contract + Certified MV)</text>

  <!-- TRACK 2: COMMERCIAL NODES -->
  <line x1="238" y1="172" x2="806" y2="172" stroke="var(--amber)" stroke-width="1.8" stroke-dasharray="5,3" />

  <rect x="24" y="144" width="214" height="56" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
  <text x="131" y="161" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">Wholesale Exchanges (PEX / OTC)</text>
  <text x="131" y="175" fill="var(--muted)" font-size="9.5" text-anchor="middle">EPEX SPOT (Day-Ahead &amp; 15m Intraday)</text>
  <text x="131" y="188" fill="var(--muted)" font-size="9" text-anchor="middle">ICE Endex Amsterdam (Futures &amp; TTF)</text>

  <rect x="268" y="144" width="234" height="56" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
  <text x="385" y="161" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">BRPs (Programmaverantwoordelijken)</text>
  <text x="385" y="175" fill="var(--muted)" font-size="9.5" text-anchor="middle">Submit daily 15-min E-programmes to TenneT</text>
  <text x="385" y="188" fill="var(--amber-text)" font-size="9" font-weight="600" text-anchor="middle">Financially liable for 15-min imbalance</text>

  <rect x="532" y="144" width="244" height="56" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
  <text x="654" y="161" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">CSPs, Aggregators &amp; GOPACS</text>
  <text x="654" y="175" fill="var(--muted)" font-size="9.5" text-anchor="middle">Mandatory &gt;1 MW congestion bidding (CSP)</text>
  <text x="654" y="188" fill="var(--muted)" font-size="9" text-anchor="middle">IDCONS locational spread • MLOEA / GTO</text>

  <rect x="806" y="144" width="230" height="56" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
  <text x="921" y="161" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">~58 Licensed Retail Suppliers</text>
  <text x="921" y="175" fill="var(--muted)" font-size="9.5" text-anchor="middle">Big 3 (~72%): Essent • Eneco • Vattenfall</text>
  <text x="921" y="188" fill="var(--muted)" font-size="9" text-anchor="middle">Leveranciersmodel: bills energy + DSO tariff</text>

  <!-- VERTICAL DATA BUSES INTO EDSN SPINE -->
  <line x1="385" y1="200" x2="385" y2="252" stroke="var(--border-strong)" stroke-width="1.4" stroke-dasharray="3,3" />
  <line x1="654" y1="96" x2="654" y2="144" stroke="var(--border-strong)" stroke-width="1.3" stroke-dasharray="3,3" />
  <line x1="654" y1="200" x2="654" y2="252" stroke="var(--border-strong)" stroke-width="1.4" stroke-dasharray="3,3" />
  <line x1="921" y1="96" x2="921" y2="144" stroke="var(--border-strong)" stroke-width="1.3" stroke-dasharray="3,3" />
  <line x1="921" y1="200" x2="921" y2="252" stroke="var(--border-strong)" stroke-width="1.4" stroke-dasharray="3,3" />

  <!-- TRACK 3: EDSN MODULES -->
  <rect x="24" y="252" width="240" height="48" rx="6" fill="var(--subcard)" stroke="var(--border-strong)" stroke-width="1.1" />
  <text x="144" y="271" fill="var(--fg)" font-size="10.5" font-weight="650" text-anchor="middle">C-AR Master Registry &amp; CER</text>
  <text x="144" y="286" fill="var(--muted)" font-size="9.2" text-anchor="middle">16.4M+ E&amp;G EANs • &gt;2.7M switches/yr</text>

  <rect x="280" y="252" width="250" height="48" rx="6" fill="var(--subcard)" stroke="var(--border-strong)" stroke-width="1.1" />
  <text x="405" y="271" fill="var(--fg)" font-size="10.5" font-weight="650" text-anchor="middle">Allocatie 2.0 (cSMA — 1 May 2026)</text>
  <text x="405" y="286" fill="var(--blue-text)" font-size="9.2" font-weight="600" text-anchor="middle">6.9M KV on 15-min smart meter • 21→4 mo</text>

  <rect x="546" y="252" width="244" height="48" rx="6" fill="var(--subcard)" stroke="var(--border-strong)" stroke-width="1.1" />
  <text x="668" y="271" fill="var(--fg)" font-size="10.5" font-weight="650" text-anchor="middle">Authorised Meter-Data Exchange</text>
  <text x="668" y="286" fill="var(--muted)" font-size="9.2" text-anchor="middle">P4 consumption / separate grid-data access</text>

  <rect x="806" y="252" width="230" height="48" rx="6" fill="var(--subcard)" stroke="var(--border-strong)" stroke-width="1.1" />
  <text x="921" y="271" fill="var(--fg)" font-size="10.5" font-weight="650" text-anchor="middle">MFFBAS &amp; Energie Datahub</text>
  <text x="921" y="286" fill="var(--muted)" font-size="9.2" text-anchor="middle">Owned by TenneT + GTS + 6 Regional DSOs</text>
</svg>"""


def _render_share_rows_html(rows: List[Tuple[str, str, float, str]]) -> str:
    """Helper to render crisp tabular market-share bars (`name, subtitle, pct, color`)."""
    out: List[str] = []
    for name, sub, pct, col in rows:
        w = max(2.0, min(100.0, pct))
        out.append(
            f'<div style="margin-bottom:9px;">'
            f'<div class="flex items-center justify-between text-xs">'
            f'<span class="font-semibold"><span style="display:inline-block;width:8px;height:8px;border-radius:2px;background:{col};margin-right:6px;"></span>{html.escape(name)}</span>'
            f'<span class="font-bold mono">{pct:.1f}%</span>'
            f"</div>"
            f'<div class="text-muted" style="font-size:11px; margin:1px 0 3px 14px;">{html.escape(sub)}</div>'
            f'<div class="spark-track" style="height:5px;"><div class="spark-fill" style="width:{w:.1f}%; background:{col};"></div></div>'
            f"</div>"
        )
    return "".join(out)


def build_market_section_html(prov_geo: Dict[str, Any], standalone: bool = False) -> str:
    """
    Builds the complete inner HTML for the Dutch Energy Industry, EDSN & Market-Share Atlas.
    Used identically inside `<section id="tab-market">` of `index.html` and inside standalone `energy_market_nl.html`.
    """
    value_chain_svg = build_value_chain_svg()
    dso_map_svg = build_dso_territory_svg(prov_geo)

    dso_donut = build_svg_donut(
        [(r["name"], r["share_pct"], r["color"]) for r in DSO_MARKET_SHARE],
        "8.95M",
        "Est. E-Connections",
        "Dutch Regional DSO Electricity Connection Market Share Donut",
    )
    sup_donut = build_svg_donut(
        [(r["name"], r["share_pct"], r["color"]) for r in SUPPLIER_MARKET_SHARE],
        "72.0%",
        "Illustrative Share",
        "Dutch Retail Energy Suppliers Market Share Donut",
    )
    prod_donut = build_svg_donut(
        [(r["name"], r["share_pct"], r["color"]) for r in PRODUCER_FLEET_SHARE],
        "132 TWh",
        "CBS '25 Output",
        "Dutch Electricity Producers Fleet & Generation Share Donut",
    )

    dso_bars = _render_share_rows_html(
        [
            (
                r["name"],
                f"~{r['connections_m']:.2f}M E-EANs (~{r['total_ean_m']:.2f}M E+G) • {r['provinces']}",
                r["share_pct"],
                r["color"],
            )
            for r in DSO_MARKET_SHARE
        ]
    )

    sup_bars = _render_share_rows_html(
        [
            (
                r["name"],
                f"{r['brands']} • {r['customers_est']}",
                r["share_pct"],
                r["color"],
            )
            for r in SUPPLIER_MARKET_SHARE
        ]
    )

    prod_bars = _render_share_rows_html(
        [
            (
                r["name"],
                r["assets"],
                r["share_pct"],
                r["color"],
            )
            for r in PRODUCER_FLEET_SHARE
        ]
    )

    # Stacked horizontal spectrum bar for 2025 CBS 132 TWh generation mix
    gen_segments_svg = []
    cur_x = 0.0
    for g in GENERATION_MIX_2025:
        seg_w = round(g["share_pct"] * 6.0, 2)
        gen_segments_svg.append(
            f'<rect x="{cur_x:.2f}" y="0" width="{max(1.0, seg_w - 1.2):.2f}" height="22" rx="3" fill="{g["color"]}">'
            f'<title>{html.escape(g["source_ennl"])}: {g["share_pct"]:.1f}% (~{g["twh"]:.1f} TWh)</title></rect>'
        )
        cur_x += seg_w
    gen_bar_svg = (
        '<svg viewBox="0 0 600 22" style="width:100%; height:22px; display:block; border-radius:5px; overflow:hidden;" '
        'role="img" aria-label="2025 Dutch Electricity Generation Mix Spectrum (132 TWh Total)">'
        + "".join(gen_segments_svg)
        + "</svg>"
    )

    gen_legend_rows = _render_share_rows_html(
        [
            (
                g["source_ennl"],
                f"~{g['twh']:.1f} TWh in 2025 (CBS StatLine synthesis)",
                g["share_pct"],
                g["color"],
            )
            for g in GENERATION_MIX_2025
        ]
    )

    # Contract modality stacked bar (ACM Retail Monitor)
    cm_x = 0.0
    cm_rects = []
    for cm in CONTRACT_MODALITY_SHARE:
        w = round(cm["pct"] * 5.0, 2)
        cm_rects.append(
            f'<rect x="{cm_x:.2f}" y="0" width="{max(1.0, w - 1.5):.2f}" height="16" rx="3" fill="{cm["color"]}">'
            f'<title>{html.escape(cm["label_ennl"])}: {cm["pct"]:.0f}%</title></rect>'
        )
        cm_x += w
    contract_svg = (
        '<svg viewBox="0 0 500 16" style="width:100%; height:16px; display:block; border-radius:4px; overflow:hidden;" '
        'role="img" aria-label="ACM Retail Contract Structure Split: Fixed 49%, Variable 39%, Dynamic 12%">'
        + "".join(cm_rects)
        + "</svg>"
    )

    cross_link_html = (
        '<a href="../index.html" class="btn-chip" title="Open full 10-Tab Enexis Substation Congestion &amp; DistFlow Atlas">'
        "&larr; <span data-i18n=\"mktBtnBackAtlas\">Congestion Atlas (119 Stations)</span></a>"
        if standalone
        else '<a href="pages/energy_market_nl.html" class="btn-chip" title="Open dedicated standalone 1-page Dutch Energy Market &amp; EDSN reference">'
        "<span data-i18n=\"mktBtnStandalone\">Standalone Page</span> &nearr;</a>"
    )

    return f"""
    <!-- PART 1: EXECUTIVE ARCHITECTURE & VALUE CHAIN -->
    <div id="sec-arch" class="card mb-4">
{'<h2><span class="ui-en">From generation to your meter</span><span class="ui-nl">Van opwekking tot je meter</span></h2><details class="reading-details market-context"><summary><span class="ui-en">Sector context &amp; key figures</span><span class="ui-nl">Sectorcontext &amp; kerncijfers</span></summary>' if standalone else ''}
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="mktKicker">Dutch Power Sector Reference &bull; Energiewet (1 Jan 2026), EDSN, ACM &amp; CBS</div>
          <h2 data-i18n="mktTitle">Dutch Energy Industry Architecture, EDSN Clearinghouse &amp; Market-Share Distributions</h2>
          <p class="text-xs text-muted" data-i18n-html="mktSubHtml">
            Complete structural guide to how electricity is produced, traded, transported, metered, and settled in the Netherlands &mdash; separating <strong>100% public regulated grid monopolies</strong> (<em>Splitsingswet</em>) from <strong>competitive generation &amp; retail supply</strong>, linked via <strong>EDSN</strong>.
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <span class="badge badge-blue" data-i18n="mktStatBadge">Energiewet 2026 &bull; Allocatie 2.0</span>
          {cross_link_html}
        </div>
      </div>

      <!-- 4-COLUMN INDUSTRY KPI STRIP -->
      <p class="section-description">Evidence note / Bronstatus: CBS 2025 output is preliminary. DSO, supplier, contract and producer shares are illustrative estimates with unmatched definitions/as-of dates, not an audited market census. Corporate directory counts require dated sources. / Marktverdelingen zijn illustratieve schattingen, geen geverifieerde telling.</p>
      <div class="hero-kpi-strip mb-4" style="margin-top:8px; padding-top:16px;">
        <div class="kpi-card">
          <div class="kpi-label" data-i18n="mktKpi1Lbl">NL Electricity Output (2025)</div>
          <div class="kpi-figure">132.0 <span class="kpi-unit">TWh</span></div>
          <div class="kpi-sub" data-i18n="mktKpi1Sub">CBS record (+10% YoY) &bull; ~49% renewable &bull; record DE/BE exports</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label" data-i18n="mktKpi2Lbl">EDSN Central Registry (C-AR)</div>
          <div class="kpi-figure">16.4M+ <span class="kpi-unit">EAN-18</span></div>
          <div class="kpi-sub" data-i18n="mktKpi2Sub">~8.95M electricity + ~7.45M gas &bull; 9.3B+ market msgs/yr</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label" data-i18n="mktKpi3Lbl">Public Grid Concentration</div>
          <div class="kpi-figure">97.6% <span class="kpi-unit">Top 3 DSOs</span></div>
          <div class="kpi-sub" data-i18n="mktKpi3Sub">Liander (37.6%), Enexis (33.6%), Stedin (26.4%) + 3 enclaves</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label" data-i18n="mktKpi4Lbl">Retail Supply Concentration</div>
          <div class="kpi-figure">~72.0% <span class="kpi-unit">Big 3 Groups</span></div>
          <div class="kpi-sub" data-i18n="mktKpi4Sub">Essent (29%), Eneco (22%), Vattenfall (21%) across ~58 licenses</div>
        </div>
      </div>

      <!-- WIDE ARCHITECTURAL SVG: 3 PARALLEL FLOWS -->
{'</details>' if standalone else ''}
      <div class="subcard mb-3" style="padding:14px 16px;">
        {value_chain_svg}
      </div>

      <!-- 4 STATUTORY ROLE PILLARS (UNBUNDLING & ENERGIEWET 2026) -->
      <div class="grid-2 text-xs">
        <div class="subcard">
          <div class="section-kicker" data-i18n="mktPil1Kicker">Statutory Unbundling &bull; Wet VET / Splitsingswet (2006) &amp; Energiewet (2026)</div>
          <div class="font-bold text-sm mb-1" data-i18n="mktPil1Title">Strict Separation of Public Grids vs. Commercial Energy</div>
          <p class="text-muted" data-i18n-html="mktPil1BodyHtml">
            Under Dutch unbundling law, <strong>grid operators (<em>Netbeheerders</em>)</strong> are regulated natural monopolies 100% owned by the Dutch State, provinces, and municipalities; they may never generate, trade, or supply electricity. Former integrated utilities split into network vs. commercial arms (e.g., <em>Essent</em> &rarr; <strong>Enexis</strong> [grid] + Essent [E.ON]; <em>Nuon</em> &rarr; <strong>Alliander/Liander</strong> [grid] + Vattenfall; <em>Eneco</em> &rarr; <strong>Stedin</strong> [grid] + Eneco). On <strong>1 January 2026</strong>, the unified <em>Energiewet</em> replaced the 1998 Electricity &amp; 2000 Gas Acts, codifying Cable Pooling, energy sharing, MLOEA, and data governance.
          </p>
        </div>
        <div class="subcard">
          <div class="section-kicker" data-i18n="mktPil2Kicker">Connection Boundary &bull; Kleinverbruik (&le;3&times;80 A) vs. Grootverbruik (&gt;3&times;80 A)</div>
          <div class="font-bold text-sm mb-1" data-i18n="mktPil2Title">Two Distinct Legal, Metering &amp; Congestion Regimes</div>
          <p class="text-muted" data-i18n-html="mktPil2BodyHtml">
            <strong><em>Kleinverbruik</em> (KV, &le;3&times;80 A — ~8.75M households &amp; SMEs):</strong> Billed via the <em>leveranciersmodel</em> (your chosen retail supplier collects both energy and fixed/capacitive DSO tariffs on one invoice), metered by the DSO's smart meter (P4/P1), and protected from transport-queue denial. <strong><em>Grootverbruik</em> (GV, &gt;3&times;80 A — ~180k commercial/industrial connections):</strong> Contracts transport capacity (<em>GTV</em> in kW/MW) directly with the DSO/TSO, appoints an ACM-certified <em>Meetverantwoordelijke (MV)</em>, and is subject to <em>Fase 2</em> queues, <em>Blokstroom</em>, GTOs, and mandatory &gt;1 MW GOPACS bidding.
          </p>
        </div>
      </div>
    </div>

    <!-- PART 2: EDSN, MFFBAS & INTERACTIVE ALLOCATIE 2.0 (cSMA) SIMULATOR -->
    <div id="sec-edsn" class="card mb-4" data-scroll-reveal>
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="edsnKicker">Central Digital Infrastructure &bull; Energie Data Services Nederland B.V.</div>
          <h2 data-i18n="edsnTitle">EDSN &amp; MFFBAS: How the Dutch Energy Market Exchanges Data &amp; Settles Every 15 Minutes</h2>
          <p class="text-xs text-muted" data-i18n-html="edsnSubHtml">
            Jointly owned by <strong>TenneT</strong>, <strong>Gasunie Transport Services (GTS)</strong>, and the <strong>regional DSOs</strong>, EDSN operates the non-profit national clearinghouse that keeps ~58 suppliers, ~90+ BRPs (<em>PV's</em>), certified metering companies (<em>MV's</em>), and 8 grid operators synchronized across &gt;16.4 million EAN-18 connections.
          </p>
        </div>
        <div class="flex items-center gap-1">
          {source_link_html("https://www.edsn.nl/", "edsn.nl", 'class="btn-chip"')}
          {source_link_html("https://www.mffbas.nl/", "mffbas.nl", 'class="btn-chip"')}
        </div>
      </div>

      <div id="edsn-modules-grid" class="grid-3 text-xs mb-4"></div>

      <!-- INTERACTIVE ALLOCATIE 2.0 (cSMA) & DYNAMIC TARIFF FLEXIBILITY SIMULATOR -->
      <div id="allocatie2-sim-panel" class="subcard" style="padding:16px 18px;" data-spotlight>
        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div>
            <div class="section-kicker" data-i18n="mktSimKicker">Interactive Settlement &amp; Peak-Shaving Physics &bull; EDSN Allocatie 2.0 (cSMA — 1 May 2026)</div>
            <h3 style="margin:2px 0 3px 0; font-size:15px;" data-i18n="mktSimTitle">Allocatie 2.0, Dynamic Spot &amp; Post-Saldering National Peak Simulator</h3>
            <p class="text-xs text-muted" style="margin:0;" data-i18n="mktSimSub">
              Adjust Dynamic EPEX Spot adoption, Smart EV/Heat-Pump HEMS response, and Prosumer BESS/PV buffering across 8.95M connections to quantify 15-minute BRP settlement gains and evening grid relief.
            </p>
          </div>
          <div class="flex flex-wrap items-center gap-1" role="group" aria-label="Allocatie 2.0 Scenario Presets">
            <button type="button" id="mktsim-preset-legacy" class="btn-chip" data-action="set-mkt-preset" data-preset="legacy">2024 Legacy Profile</button>
            <button type="button" id="mktsim-preset-live2026" class="btn-chip active" data-action="set-mkt-preset" data-preset="live2026">2026 Allocatie 2.0 Live</button>
            <button type="button" id="mktsim-preset-smart2028" class="btn-chip" data-action="set-mkt-preset" data-preset="smart2028">2028 Post-Saldering Flex</button>
          </div>
        </div>

        <div class="grid-2" style="grid-template-columns: minmax(260px, 1fr) minmax(300px, 1.35fr); gap:18px; align-items:center;">
          <div class="text-xs" style="display:flex; flex-direction:column; gap:10px;">
            <div>
              <div class="flex justify-between font-semibold mb-1">
                <label for="mkt-sim-dynamic" data-i18n="mktSimLblDyn">Dynamic EPEX Spot &amp; ToU Tariff Share</label>
                <span id="mkt-val-dynamic" class="mono font-bold">12%</span>
              </div>
              <input id="mkt-sim-dynamic" type="range" min="4" max="65" step="1" value="12" style="width:100%; accent-color:var(--blue);" />
            </div>
            <div>
              <div class="flex justify-between font-semibold mb-1">
                <label for="mkt-sim-hems" data-i18n="mktSimLblHems">Smart EV / Heat-Pump Peak-Shift (Netbewust / S2)</label>
                <span id="mkt-val-hems" class="mono font-bold">22%</span>
              </div>
              <input id="mkt-sim-hems" type="range" min="0" max="80" step="2" value="22" style="width:100%; accent-color:var(--emerald);" />
            </div>
            <div>
              <div class="flex justify-between font-semibold mb-1">
                <label for="mkt-sim-bess" data-i18n="mktSimLblBess">Prosumer &amp; Neighbourhood BESS / PV Absorption</label>
                <span id="mkt-val-bess" class="mono font-bold">14%</span>
              </div>
              <input id="mkt-sim-bess" type="range" min="0" max="70" step="2" value="14" style="width:100%; accent-color:var(--amber);" />
            </div>

            <div class="grid-2" style="gap:8px; margin-top:4px;">
              <div class="card" style="padding:8px 10px;">
                <div class="text-muted" style="font-size:10.5px; font-weight:700; text-transform:uppercase;">Evening Peak Shave</div>
                <div id="mkt-kpi-shave" class="font-bold mono" style="font-size:15px; color:var(--emerald-text);">-1.12 GW (-5.8%)</div>
              </div>
              <div class="card" style="padding:8px 10px;">
                <div class="text-muted" style="font-size:10.5px; font-weight:700; text-transform:uppercase;">Midday Opwek Relief</div>
                <div id="mkt-kpi-opwek" class="font-bold mono" style="font-size:15px; color:var(--blue-text);">-1.38 GW PV Spike</div>
              </div>
              <div class="card" style="padding:8px 10px;">
                <div class="text-muted" style="font-size:10.5px; font-weight:700; text-transform:uppercase;">BRP &amp; Grid Value</div>
                <div id="mkt-kpi-imbalance" class="font-bold mono" style="font-size:15px; color:var(--amber-text);">&#8364;485M / yr</div>
              </div>
              <div class="card" style="padding:8px 10px;">
                <div class="text-muted" style="font-size:10.5px; font-weight:700; text-transform:uppercase;">cSMA Settlement</div>
                <div id="mkt-kpi-settle" class="font-bold mono" style="font-size:15px;">6.9M KV &bull; 4 mo</div>
              </div>
            </div>
          </div>

          <div>
            <div class="flex flex-wrap items-center justify-between text-xs text-muted mb-1">
              <span class="font-semibold">National 24h Distribution Envelope (GW across 8.95M E-EANs)</span>
              <span><strong style="color:#ef4444;">---</strong> Unmanaged Profile &nbsp;&bull;&nbsp; <strong style="color:#10b981;">&mdash;</strong> Allocatie 2.0 + Flex</span>
            </div>
            <svg id="mkt-allocatie-svg" viewBox="0 0 620 176" style="width:100%; height:auto; display:block; background:var(--card); border:1px solid var(--border); border-radius:8px;" role="img" aria-label="24-hour comparison of legacy unmanaged profile settlement versus EDSN Allocatie 2.0 15-minute physical curve"></svg>
          </div>
        </div>
      </div>
    </div>

    <!-- PART 3: GRAPHICAL MARKET-SHARE DISTRIBUTIONS (DSOs, SUPPLIERS, PRODUCERS & MIX) -->
    <div id="sec-shares" class="grid-2 mb-4" style="grid-template-columns: repeat(auto-fit, minmax(min(100%, 540px), 1fr)); gap:20px;">

      <!-- CHART CARD A: REGULATED GRID OPERATORS (DSOs) -->
      <div class="card" data-scroll-reveal>
        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div>
            <div class="section-kicker" data-i18n="chartDsoKicker">Layer 1 &bull; Regulated Infrastructure Providers (100% Public)</div>
            <h3 data-i18n="chartDsoTitle">Regional Electricity DSOs: Concession Map &amp; Connection Share</h3>
          </div>
          <span class="badge badge-emerald">~8.95M E-EANs</span>
        </div>
        <div class="flex flex-wrap items-center gap-4 mb-3" style="justify-content:center;">
          {dso_map_svg}
          {dso_donut}
        </div>
        <div>{dso_bars}</div>
        <p class="text-xs text-muted mt-2" data-i18n-html="chartDsoFootHtml">
          <strong>National TSOs:</strong> TenneT operates 100% of &ge;110 kV electricity transmission; GTS operates 100% of national gas transmission. Regional DSO boundaries are geographically fixed concessions &mdash; end-users choose their <em>energieleverancier</em>, never their <em>netbeheerder</em>.
        </p>
      </div>

      <!-- CHART CARD B: RETAIL ENERGY SUPPLIERS -->
      <div class="card" data-scroll-reveal>
        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div>
            <div class="section-kicker" data-i18n="chartSupKicker">Layer 2 &bull; Competitive Retail Market (ACM Retail Monitor)</div>
            <h3 data-i18n="chartSupTitle">Retail Energy Suppliers (Energieleveranciers): Parent-Group Share</h3>
          </div>
          <span class="badge badge-amber">~58 ACM Licenses</span>
        </div>
        <div class="flex flex-wrap items-center gap-4 mb-3">
          {sup_donut}
          <div style="flex:1; min-width:220px;" class="subcard text-xs">
            <div class="font-bold mb-1" data-i18n="chartContractTitle">Consumer Contract Structure (ACM Synthesis)</div>
            {contract_svg}
            <div class="flex flex-wrap justify-between gap-1 mt-2 text-muted" style="font-size:11px;">
              <span><strong style="color:#1d4ed8;">&#9632;</strong> Fixed: <strong>49%</strong></span>
              <span><strong style="color:#d97706;">&#9632;</strong> Variable: <strong>39%</strong></span>
              <span><strong style="color:#059669;">&#9632;</strong> Dynamic EPEX: <strong>12%</strong></span>
            </div>
            <p class="text-muted mt-2" style="font-size:11.5px;" data-i18n-html="chartContractNoteHtml">
              <strong>De Grote Drie</strong> (Essent/E.ON, Eneco, Vattenfall) hold ~72% via multi-brand portfolios. Dynamic hourly/15-min contracts (ANWB, Zonneplan, Tibber, Frank) are growing rapidly ahead of the <strong>1 Jan 2027</strong> end of residential net-metering (<em>salderingsregeling</em>).
            </p>
          </div>
        </div>
        <div>{sup_bars}</div>
      </div>

      <!-- CHART CARD C: 2025 GENERATION MIX (CBS 132 TWh) -->
      <div class="card" data-scroll-reveal>
        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div>
            <div class="section-kicker" data-i18n="chartMixKicker">Layer 3A &bull; National Power Balance (CBS StatLine 2025)</div>
            <h3 data-i18n="chartMixTitle">2025 Dutch Electricity Generation Mix (Record 132.0 TWh, +10% YoY)</h3>
          </div>
          <span class="badge badge-blue">~49% Renewable</span>
        </div>
        <div class="subcard mb-3">
          <div class="text-xs font-semibold mb-1" data-i18n="chartMixBarLbl">Share of 132.0 Billion kWh National Production (CBS 2025)</div>
          {gen_bar_svg}
        </div>
        <div>{gen_legend_rows}</div>
        <p class="text-xs text-muted mt-2" data-i18n-html="chartMixFootHtml">
          Per <strong>CBS (2025/2026)</strong>, solar PV surged ~17% in 2025 while new North Sea wind farms offset calmer inland winds; strong export demand from Germany and Belgium drove flexible Dutch gas CCGTs and coal units to lift total output to an all-time record of <strong>132 TWh</strong>.
        </p>
      </div>

      <!-- CHART CARD D: ELECTRICITY PRODUCERS & FLEET SHARE -->
      <div class="card" data-scroll-reveal>
        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div>
            <div class="section-kicker" data-i18n="chartProdKicker">Layer 3B &bull; Wholesale Generation &amp; Asset Ownership</div>
            <h3 data-i18n="chartProdTitle">Major Electricity Producers (Producenten) &amp; Fleet Distribution</h3>
          </div>
          <span class="badge badge-purple">Central + 2.8M Prosumers</span>
        </div>
        <div class="flex flex-wrap items-center gap-4 mb-3">
          {prod_donut}
          <div style="flex:1; min-width:220px;" class="subcard text-xs">
            <div class="font-bold mb-1" data-i18n="chartProdNoteTitle">Structural Fleet Shift (2023&ndash;2026)</div>
            <p class="text-muted" style="font-size:11.5px;" data-i18n-html="chartProdNoteHtml">
              Unlike retail supply, Dutch generation is highly diversified: <strong>RWE</strong> (incl. ex-Vattenfall <em>Magnum</em>) and <strong>EP NL</strong> (<em>Sloe, Rijnmond, MaasStroom, Enecogen 50%</em>) anchor thermal flexibility, <strong>Vattenfall, Eneco, &Oslash;rsted &amp; Shell</strong> lead North Sea wind, and <strong>2.8M+ solar prosumers &amp; greenhouse <em>WKK</em></strong> generate ~18% of national power.
            </p>
          </div>
        </div>
        <div>{prod_bars}</div>
      </div>

    </div>

    <!-- PART 4: INTERACTIVE FILTERABLE DIRECTORY OF 24 KEY DUTCH ENERGY ENTITIES -->
    <div id="sec-dir" class="card" data-scroll-reveal>
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="mktDirKicker">Institutional &amp; Corporate Directory &bull; Source-linked; quantitative estimates identified below</div>
          <h2 data-i18n="mktDirTitle">Major Dutch Energy Actors: TSOs, DSOs, EDSN, Suppliers &amp; Producers (24)</h2>
          <p class="text-xs text-muted" data-i18n-html="mktDirSubHtml">
            Filter by market layer, search any company, brand (<em>Vandebron, Oxxio, Magnum, Sloe, C-AR</em>), or shareholder, use <code>Click / Shift+Click / Alt+Click</code> to copy citations, or export the full CSV.
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <label for="market-search" class="sr-only">Search Dutch Energy Entities</label>
          <input id="market-search" type="text" class="ctrl-input" style="min-width:235px;"
                 data-i18n-placeholder="mktSearchPlaceholder"
                 placeholder="Search EDSN, Essent, RWE, Liander, EP NL..." />
          <span id="market-count-badge" class="badge badge-blue">Showing 24 of 24 entities</span>
          <button type="button" class="btn-chip" data-action="export-market-csv" data-i18n="btnExportMarket">&#10515; Export Market CSV</button>
        </div>
      </div>

      <div class="flex flex-wrap gap-1 mb-3" data-flip-group="market-roles" role="group" aria-label="Filter Dutch Energy Entities by Role">
        <button type="button" class="btn-chip active" tabindex="0" id="mktrole-ALL" data-action="set-market-role" data-role="ALL" data-i18n="mktRoleAll">All Actors (24)</button>
        <button type="button" class="btn-chip" tabindex="-1" id="mktrole-TSO & DSO" data-action="set-market-role" data-role="TSO & DSO" data-i18n="mktRoleDso">TSOs &amp; Regional DSOs (8)</button>
        <button type="button" class="btn-chip" tabindex="-1" id="mktrole-Data & Market Hub" data-action="set-market-role" data-role="Data & Market Hub" data-i18n="mktRoleHub">EDSN, Regulator &amp; Exchanges (4)</button>
        <button type="button" class="btn-chip" tabindex="-1" id="mktrole-Supplier" data-action="set-market-role" data-role="Supplier" data-i18n="mktRoleSup">Energy Suppliers (6)</button>
        <button type="button" class="btn-chip" tabindex="-1" id="mktrole-Producer" data-action="set-market-role" data-role="Producer" data-i18n="mktRoleProd">Electricity Producers (6)</button>
      </div>

      <div id="market-empty-wrap"></div>
      <div class="table-wrap" style="max-height:660px; overflow-y:auto;">
        <table>
          <thead id="market-table-head">
            <tr>
              <th style="min-width:190px;" data-i18n="thMktEntity">Organization &amp; Role</th>
              <th style="min-width:175px;" data-i18n="thMktOwner">Shareholders / Ownership</th>
              <th style="min-width:175px;" data-i18n="thMktShare">NL Market Share / Scale</th>
              <th data-i18n="thMktFoot">Dutch Assets, Brands &amp; Operational Footprint</th>
              <th data-i18n="thMktCong">Role in Grid Congestion &amp; Settlement</th>
              <th style="min-width:115px;" data-i18n="thMktSrc">Source &amp; Copy</th>
            </tr>
          </thead>
          <tbody id="market-table-body"></tbody>
        </table>
      </div>
    </div>
"""


def get_market_api_payload() -> Dict[str, Any]:
    """Serializable JSON payload for `/api/market` and data provenance."""
    return {
        "reference_framework": "Dutch Energiewet (effective 1 Jan 2026), EDSN Allocatie 2.0 Tranche 4 (1 May 2026), ACM Retail Monitor & CBS 2025 Electricity Balance (132 TWh)",
        "evidence_status": "mixed_primary_statistics_and_unverified_market_estimates",
        "share_methodology": "Illustrative shares: no matched-date audited denominator. Do not treat supplier customer counts, EAN connections, generation and fleet capacity as interchangeable.",
        "dso_market_share": DSO_MARKET_SHARE,
        "supplier_market_share": SUPPLIER_MARKET_SHARE,
        "contract_modality_share": CONTRACT_MODALITY_SHARE,
        "generation_mix_2025": GENERATION_MIX_2025,
        "producer_fleet_share": PRODUCER_FLEET_SHARE,
        "edsn_platforms": EDSN_PLATFORMS,
        "entities": MARKET_ENTITIES,
    }


__all__ = [
    "CONTRACT_MODALITY_SHARE",
    "DSO_MARKET_SHARE",
    "EDSN_PLATFORMS",
    "GENERATION_MIX_2025",
    "MARKET_ENTITIES",
    "PRODUCER_FLEET_SHARE",
    "SUPPLIER_MARKET_SHARE",
    "build_dso_territory_svg",
    "build_market_section_html",
    "build_svg_donut",
    "build_value_chain_svg",
    "get_market_api_payload",
]
