"""
Generates the standalone, publication-grade Project Starting Page (`pages/start.html`):
  - `pages/start.html` (also served at `/start` and `/pages/start.html` on `scripts/dev_server.mjs` and `server.py`)

Provides a dedicated full-viewport editorial Hero, interactive 12-province Netherlands
congestion showcase map (Kadaster/CBS PDOK polygons + TenneT 380 kV backbone + 119 Enexis
HS/MS substations + 20 industrial clusters), 4-quadrant national postcode lock anatomy,
7-operator scarcity comparison, and 1-click deep-link launch cards into `../index.html`
(all interactive Atlas modules), `energy_market_nl.html`, `grid_congestion_nl.html`,
`grid_congestion_3d.html`, `/widget`, and primary monographs.

Maintains 100% visual, thematic (5 Studio Themes), and multilingual (`nl` | `en` | `en-nl`)
parity with `index.html` via shared `localStorage` state, zero external CDNs, and zero
inline event handlers.
"""

from __future__ import annotations

from html_readability import readable_page

import csv
import json
import math
from pathlib import Path

from html_delight_css import DELIGHT_CSS, HEAD_DELIGHT_TAGS_SUBPAGE
from html_standalone_delight_runtime import (
    STANDALONE_DELIGHT_CONTROLLER_JS,
    STANDALONE_DELIGHT_CORE_JS,
    STANDALONE_EXTRA_DELIGHT_CSS,
    build_standalone_modals_html,
)

OPERATORS_CATALOG = [
    {
        "id": "OP-ENEXIS",
        "name": "Enexis Netbeheer",
        "region": "GR • DR • OV • NB • LI",
        "provinces": ["Groningen", "Drenthe", "Overijssel", "Noord-Brabant", "Limburg"],
        "connections_m": 2.99,
        "afname_lock_pct": 81.7,
        "opwek_lock_pct": 98.6,
        "notes": "119 HS/MS assessment records; 1,252.6 MW '26 Afname deficit; 596,385 MWh flex need",
    },
    {
        "id": "OP-LIANDER",
        "name": "Liander / Alliander",
        "region": "NH • GE • FL • FR",
        "provinces": ["Noord-Holland", "Gelderland", "Flevoland", "Friesland"],
        "connections_m": 3.36,
        "afname_lock_pct": 98.0,
        "opwek_lock_pct": 71.1,
        "notes": "Largest DSO by connections; Flevoland & Gelderland FGU pocket double-locked",
    },
    {
        "id": "OP-STEDIN",
        "name": "Stedin",
        "region": "ZH • UT • ZE",
        "provinces": ["Zuid-Holland", "Utrecht", "Zeeland"],
        "connections_m": 2.40,
        "afname_lock_pct": 98.7,
        "opwek_lock_pct": 34.1,
        "notes": "Randstad urban & Port of Rotterdam electrification; Utrecht 100% PC6 demand lock",
    },
    {
        "id": "OP-TENNET",
        "name": "TenneT TSO",
        "region": "110–380 kV & Net op Zee (271 areas)",
        "provinces": ["Noord-Brabant", "Limburg", "Gelderland", "Flevoland", "Utrecht"],
        "connections_m": 0.001,
        "afname_lock_pct": 79.9,
        "opwek_lock_pct": 47.2,
        "notes": "National EHV/HV TSO; upstream Fase 2 met CM at 115 of 119 Enexis substations",
    },
    {
        "id": "OP-COTEQ",
        "name": "Coteq Netbeheer",
        "region": "Twente (Almelo / Oldenzaal / Goor)",
        "provinces": ["Overijssel"],
        "connections_m": 0.145,
        "afname_lock_pct": 100.0,
        "opwek_lock_pct": 100.0,
        "notes": "100% double-locked regional DSO embedded in Twente (Overijssel)",
    },
    {
        "id": "OP-RENDO",
        "name": "N.V. RENDO",
        "region": "Zuid-Drenthe & Noord-Overijssel",
        "provinces": ["Drenthe", "Overijssel"],
        "connections_m": 0.042,
        "afname_lock_pct": 58.7,
        "opwek_lock_pct": 100.0,
        "notes": "Regional DSO around Hoogeveen, Meppel & Steenwijkerland; 100% Opwek lock",
    },
    {
        "id": "OP-WESTLAND",
        "name": "Westland Infra",
        "region": "Greenhouse Horticulture WKK Cluster",
        "provinces": ["Zuid-Holland"],
        "connections_m": 0.066,
        "afname_lock_pct": 0.0,
        "opwek_lock_pct": 87.7,
        "notes": "0.0% Afname lock due to local WKK gas-CHP co-generation; 87.7% Opwek export scarcity",
    },
]

MODULES_CATALOG = [
    {"id": "mod1", "num": "01", "cat": "GIS", "href": "../index.html?tab=tab-map", "badge": "119 stations • 20 clusters", "title": "Provincial GIS Atlas & Inspector"},
    {"id": "mod2", "num": "02", "cat": "GIS", "href": "../index.html?tab=tab-network", "badge": "6 switches • 10/20 kV", "title": "Network Hierarchy & AC DistFlow"},
    {"id": "mod3", "num": "03", "cat": "GIS", "href": "../index.html?tab=tab-contributors", "badge": "+9,640 MW scenario", "title": "Demand Attribution & 20 Clusters"},
    {"id": "mod4", "num": "04", "cat": "DATA", "href": "../index.html?tab=tab-stations", "badge": "119 HS/MS records", "title": "119 HS/MS Substations Register"},
    {"id": "mod5", "num": "05", "cat": "DATA", "href": "../index.html?tab=tab-schema", "badge": "65 schema fields", "title": "65-Column Data Schema & Lineage"},
    {"id": "mod6", "num": "06", "cat": "DATA", "href": "../index.html?tab=tab-solutions", "badge": "33 interventions", "title": "Grid Solutions, Pilots & R&D"},
    {"id": "mod7", "num": "07", "cat": "GOV", "href": "../index.html?tab=tab-audit", "badge": "48 primary sources", "title": "Sources and Evidence Status"},
    {"id": "mod8", "num": "08", "cat": "GOV", "href": "../index.html?tab=tab-glossary", "badge": "112 trilingual terms", "title": "Trilingual Grid Glossary"},
    {"id": "mod9", "num": "09", "cat": "GOV", "href": "energy_market_nl.html", "badge": "24 entities • EDSN", "title": "Dutch Energy Market & EDSN Guide"},
    {"id": "mod10", "num": "10", "cat": "GOV", "href": "grid_congestion_nl.html", "badge": "Study estimates • Editorial Top-5", "title": "Network Congestion Economics & Top-5 Solutions"},
]

START_SHORTCUT_CARDS_HTML = """
        <div class="subcard">
          <div class="font-bold mb-2">Navigation &amp; Discovery</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Focus Global Search</span><span><kbd>/</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Jump to Module Card (01&ndash;10)</span><span><kbd>1</kbd> &ndash; <kbd>9</kbd>, <kbd>0</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Launch 3D Congestion Twin</span><span><kbd>3</kbd> (or CTA)</span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Step Pills / Provinces / Themes</span><span><kbd>&larr;</kbd> <kbd>&rarr;</kbd> <kbd>&uarr;</kbd> <kbd>&darr;</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Surprise Me (12 Provinces)</span><span><kbd>R</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Appearance, Diagnostics &amp; Export</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Language (NL / EN / EN+NL)</span><span><kbd>L</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Studio Theme / Picker</span><span><kbd>T</kbd> (or hold 420ms)</span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Open 6-Format Export Studio</span><span><kbd>E</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Contrast / Layout Grid Switch</span><span><kbd>D</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Modifier-Click Power Copy</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Copy Summary</span><span><kbd>Click</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Copy Markdown Row / Citation</span><span><kbd>Shift</kbd>+<kbd>Click</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Copy Structured JSON Record</span><span><kbd>Alt</kbd>+<kbd>Click</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Escape Stack &amp; Console API</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Popover &rarr; Modal &rarr; Input &rarr; Filters</span><span><kbd>Esc</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>DevTools CLI</span><span><code>window.StartPortalDev.help()</code></span></div>
        </div>
"""

ENEXIS_PROVINCES = {"Groningen", "Drenthe", "Overijssel", "Noord-Brabant", "Limburg"}

# Aspect-ratio-preserving Equirectangular projection centered at phi_0 = 52.145 deg N
LAT_MIN, LAT_MAX = 50.72, 53.57
LON_MIN, LON_MAX = 3.30, 7.26
COS_PHI0 = math.cos(math.radians(52.145))
PX_PER_DEG_LAT = 500.0 / (LAT_MAX - LAT_MIN)
SVG_X0 = 26.0
SVG_Y_BOTTOM = 526.0


def _project(lat: float, lon: float) -> tuple[float, float]:
    x = SVG_X0 + (lon - LON_MIN) * COS_PHI0 * PX_PER_DEG_LAT
    y = SVG_Y_BOTTOM - (lat - LAT_MIN) * PX_PER_DEG_LAT
    return round(x, 1), round(y, 1)


def _rings_to_path(rings: list[list[list[float]]]) -> str:
    parts: list[str] = []
    for ring in rings:
        if not ring:
            continue
        pts = [_project(pt[1], pt[0]) for pt in ring]
        cmd = f"M{pts[0][0]},{pts[0][1]} " + " ".join(f"L{x},{y}" for x, y in pts[1:]) + " Z"
        parts.append(cmd)
    return " ".join(parts)


PROVINCE_TELEMETRY = {
    "Noord-Brabant": {
        "dso": "Enexis Netbeheer",
        "is_enexis": True,
        "afname_pct": "100.0%",
        "opwek_pct": "100.0%",
        "detail_en": "34 HS/MS records • 725.0 MW '26 deficit • 434,738 MWh flex • Click to inspect in GIS Atlas →",
        "detail_nl": "34 HS/MS-records • 725,0 MW tekort '26 • 434.738 MWh flex • Klik voor GIS-Atlas →",
    },
    "Limburg": {
        "dso": "Enexis Netbeheer",
        "is_enexis": True,
        "afname_pct": "100.0%",
        "opwek_pct": "100.0%",
        "detail_en": "27 HS/MS records • 222.7 MW '26 deficit • 59,127 MWh flex (Buggenum 119.2 MW) • Click for GIS Atlas →",
        "detail_nl": "27 HS/MS-records • 222,7 MW tekort '26 • 59.127 MWh flex (Buggenum 119,2 MW) • Klik voor GIS-Atlas →",
    },
    "Overijssel": {
        "dso": "Enexis + Coteq + RENDO",
        "is_enexis": True,
        "afname_pct": "69.3%",
        "opwek_pct": "100.0%",
        "detail_en": "31 Enexis HS/MS records • 142.4 MW '26 deficit • 47,593 MWh flex • Zwolle DistFlow • Click for GIS Atlas →",
        "detail_nl": "31 Enexis HS/MS-records • 142,4 MW tekort '26 • 47.593 MWh flex • Zwolle DistFlow • Klik voor GIS-Atlas →",
    },
    "Groningen": {
        "dso": "Enexis Netbeheer",
        "is_enexis": True,
        "afname_pct": "29.3%",
        "opwek_pct": "87.9%",
        "detail_en": "15 HS/MS records (14 sites + NB-MSK-i1) • 110.4 MW '26 deficit • 43,006 MWh flex • Click for GIS Atlas →",
        "detail_nl": "15 HS/MS-records (14 locaties + NB-MSK-i1) • 110,4 MW tekort '26 • 43.006 MWh flex • Klik voor GIS-Atlas →",
    },
    "Drenthe": {
        "dso": "Enexis + RENDO",
        "is_enexis": True,
        "afname_pct": "52.9%",
        "opwek_pct": "100.0%",
        "detail_en": "12 Enexis HS/MS records • 52.1 MW '26 deficit • 11,921 MWh flex (RENDO Hoogeveen) • Click for GIS Atlas →",
        "detail_nl": "12 Enexis HS/MS-records • 52,1 MW tekort '26 • 11.921 MWh flex (RENDO Hoogeveen) • Klik voor GIS-Atlas →",
    },
    "Noord-Holland": {
        "dso": "Liander (Alliander)",
        "is_enexis": False,
        "afname_pct": "97.6%",
        "opwek_pct": "58.1%",
        "detail_en": "Liander concession • 97.6% PC6 demand-locked (Amsterdam/Schiphol/Noordzeekanaal) • View NL Market →",
        "detail_nl": "Liander-gebied • 97,6% PC6 op slot voor afname (Amsterdam/Schiphol/NZKG) • Bekijk Marktpagina →",
    },
    "Zuid-Holland": {
        "dso": "Stedin + Westland + Liander",
        "is_enexis": False,
        "afname_pct": "95.3%",
        "opwek_pct": "23.3%",
        "detail_en": "Stedin & Westland Infra • 95.3% PC6 demand-locked (Port of Rotterdam / Randstad) • View NL Market →",
        "detail_nl": "Stedin & Westland Infra • 95,3% PC6 afname op slot (Haven Rotterdam / Randstad) • Bekijk Marktpagina →",
    },
    "Utrecht": {
        "dso": "Stedin",
        "is_enexis": False,
        "afname_pct": "100.0%",
        "opwek_pct": "90.9%",
        "detail_en": "Stedin + TenneT • 100.0% PC6 demand-locked & mandatory time-conscious charging • View NL Market →",
        "detail_nl": "Stedin + TenneT • 100,0% PC6 op slot voor afname & netbewust laden • Bekijk Marktpagina →",
    },
    "Gelderland": {
        "dso": "Liander (Alliander)",
        "is_enexis": False,
        "afname_pct": "99.9%",
        "opwek_pct": "80.0%",
        "detail_en": "Liander + TenneT FGU pocket • 99.9% PC6 demand-locked • View NL Market →",
        "detail_nl": "Liander + TenneT FGU-deelnet • 99,9% PC6 op slot voor afname • Bekijk Marktpagina →",
    },
    "Flevoland": {
        "dso": "Liander (Alliander)",
        "is_enexis": False,
        "afname_pct": "100.0%",
        "opwek_pct": "100.0%",
        "detail_en": "Liander + TenneT FGU • 100.0% PC6 double-locked for both demand & feed-in • View NL Market →",
        "detail_nl": "Liander + TenneT FGU • 100,0% PC6 dubbel op slot voor afname én opwek • Bekijk Marktpagina →",
    },
    "Friesland": {
        "dso": "Liander (Alliander)",
        "is_enexis": False,
        "afname_pct": "95.8%",
        "opwek_pct": "74.3%",
        "detail_en": "Liander concession • 95.8% PC6 demand-locked & 74.3% feed-in-locked • View NL Market →",
        "detail_nl": "Liander-gebied • 95,8% PC6 afname op slot & 74,3% invoeding op slot • Bekijk Marktpagina →",
    },
    "Zeeland": {
        "dso": "Stedin (ex-Enduris)",
        "is_enexis": False,
        "afname_pct": "100.0%",
        "opwek_pct": "67.8%",
        "detail_en": "Stedin + Borssele 380 kV offshore landing • 100.0% PC6 demand-locked • View NL Market →",
        "detail_nl": "Stedin + Borssele 380 kV aanlanding wind op zee • 100,0% PC6 afname op slot • Bekijk Marktpagina →",
    },
}

START_I18N = {'en-nl': {'navBrand': 'NL & Enexis Grid Research',
           'navSub': '• Starting Portal (v2.2)',
           'navSec1': 'National Crisis',
           'navSec2': 'Suite Modules',
           'nav3d': '3D Congestion Twin',
           'navSec3': 'Monographs & Data',
           'navMarketTop': 'EDSN & Market',
           'navCongestionTop': 'Congestion & Top-5',
           'navOpenAtlas': 'Open Full Atlas →',
           'searchPlaceholder': 'Search provinces, operators, modules...',
           'modFilterPlaceholder': 'Filter 10 modules by keyword...',
           'btnSurprise': 'Random',
           'btnExport': 'Export',
           'btnCopy': 'Copy',
           'inspectOff': 'Inspect: Off',
           'inspectContrast': 'Inspect: Contrast',
           'inspectGrid': 'Inspect: Grid',
           'liveBadge': 'Source review • snapshot limits apply',
           'superKicker': 'All-Netherlands 7-Operator Evidence & Five-Province Enexis Engineering Reference',
           'heroTitleLine1': 'The Dutch Electricity Grid',
           'heroTitleAccent': 'At Physical Capacity.',
           'heroLeadHtml': 'Explore Dutch grid congestion through reconciled station data, attributed study '
                           'estimates and illustrative models. Postcode percentages are an unreproduced '
                           'snapshot; a net physical queue has not been established.',
           'ctaPrimary': 'Enter Interactive GIS Atlas',
           'cta3d': 'Launch 3D Congestion Twin',
           'ctaSolver': 'Run AC DistFlow Simulator',
           'ctaMarket': 'NL Energy Market & EDSN',
           'ctaCongestion': 'Congestion Economics & Top-5',
           'storyStripKicker': 'Interactive 3D Story Chapters (Direct Launch):',
           'proof1Lbl': 'PC6 snapshot — unverified',
           'proof1Sub': 'Counts not reproduced; not a household availability measure',
           'proof2Lbl': "Enexis '26 Afname Deficit",
           'proof2Sub': '119 HS/MS records • 2,852.8 MW by 2035',
           'proof3Lbl': '2026 Flexibility Need',
           'proof3Sub': '586.2 GWh Afname + 10.2 GWh Opwek (B10.6)',
           'proof4Lbl': 'Synthetic DistFlow peak change',
           'proof4Sub': '112.8% → 67.5% under authored inputs; not a field result',
           'mapCardKicker': 'Interactive 12-Province Scarcity Map • Click Any Province',
           'mapCardBadge': '5 Enexis + 7 National',
           'mapHudDefault': 'Hover or select any Dutch province to inspect operator & congestion telemetry, '
                            'or click to launch.',
           'mapLegendEnexis': 'Enexis (5 Prov.)',
           'mapLegendOther': 'Liander / Stedin (7 Prov.)',
           'sortDefault': 'Default',
           'sortAfname': 'Afname ↓',
           'sortOpwek': 'Opwek ↓',
           'sortConn': 'Connections ↓',
           'sec1Kicker': '01 • All-Netherlands Structural Diagnosis',
           'sec1Title': 'National transport scarcity: scope and uncertainty',
           'sec1Sub': 'The stored PC6 snapshot has not been reproduced. NBNL maps indicate conditions for '
                      'new or heavier connections above 3×80 A; red does not exclude every application.',
           'quadKicker': 'Multi-Tier Power-Flow Bottleneck & 4-Quadrant Lock',
           'quadTitle': 'Stored categories by network level — unverified',
           'quadLockLbl': 'PC6 snapshot; not live telemetry',
           'quadLockRight': '72.14% feed-in — unverified',
           'quadQ1Html': '47.30% both levels — unverified',
           'quadQ2Html': '32.61% TenneT — unverified',
           'quadQ3Html': '14.05% regional — unverified',
           'quadQ4Html': '6.04% other — unverified',
           'quadNoteHtml': 'Solar PV, e-boilers, EV hubs, and heat pumps deploy in <strong>6&ndash;24 '
                           'months</strong>, whereas HV/MV expansions require <strong>~5 years</strong> and '
                           'greenfield substations <strong>~10 years</strong> amid permitting, nitrogen, and '
                           'technician bottlenecks (<em>maakbaarheidsgat</em>).',
           'dsoKicker': 'All 7 Dutch Electricity Network Operators',
           'dsoTitle': 'National Operator Scarcity Comparison (Afname A / Opwek O)',
           'dsoFootHtml': 'Indicative postcode snapshot; regional percentages and causal explanations have '
                          'not been independently reproduced.',
           'sec2Kicker': '02 • Interactive Workbench Launchpad',
           'sec2Title': 'Jump Directly Into Any Module of the Suite',
           'sec2Sub': 'Every card opens the exact interactive workspace view with your active theme and '
                      'language preserved.',
           'mod1Title': 'Provincial GIS Atlas & Inspector',
           'mod1Desc': 'Zoomable Kadaster/CBS vector map of all 119 HS/MS substation records, 20 industrial '
                       'clusters, and TenneT 380 kV corridors.',
           'mod2Title': 'Network Hierarchy & AC DistFlow',
           'mod2Desc': 'Illustrative radial AC model with assumed loads and cable lengths; not a calibrated '
                       'Zwolle network.',
           'mod3Title': 'Demand Attribution & 20 Clusters',
           'mod3Desc': 'Twenty authored industrial scenarios, including the unvalidated +9,640 MW estimate, '
                       'alongside separately reported station planning.',
           'mod4Title': '119 HS/MS Substations Register',
           'mod4Desc': 'Searchable station values from Enexis planning appendices, with separately assembled '
                       'coordinates. Source parity is not location validation.',
           'mod5Title': '65-Column Data Schema & Lineage',
           'mod5Desc': 'Formal column dictionary, units, nullability rules, and Gate 7 automated schema '
                       'assertions across 4 primary datasets.',
           'mod6Title': 'Grid Solutions, Pilots & R&D',
           'mod6Desc': 'Solutions, pilots and research with distinct evidence status: reported results, '
                       'forecasts and proposals.',
           'mod7Title': 'Sources and Evidence Status',
           'mod7Desc': 'Source references and claim limitations. URL availability does not verify '
                       'substantive content.',
           'mod8Title': 'Trilingual Grid Glossary',
           'mod8Desc': 'Complete Dutch, pure English, and domain-preserved nomenclature reference with '
                       'side-by-side 3-mode comparison.',
           'mod9Title': 'Dutch Energy Market & EDSN Guide',
           'mod9Desc': 'Roles of network operators, suppliers and EDSN, with separate evidence status for '
                       'market and scale figures.',
           'mod10Title': 'Network Congestion Economics & Top-5 Solutions',
           'mod10Desc': 'Study estimates of economic effects, international examples and an editorial '
                        'ranking with adjustable scenario assumptions.',
           'sec3Kicker': '03 • Primary Monographs, Widget & Verbatim Datasets',
           'sec3Title': 'Offline-Ready Documentation & Machine-Readable Exports',
           'doc1Title': 'Enexis Grid Congestion Technical Monograph',
           'doc1Desc': 'Technical report on network physics, planning data, authored industrial scenarios '
                       'and research.',
           'doc2Title': 'Data Schema, Lineage & Solutions Reference',
           'doc2Desc': 'Data fields, provenance, solution catalog and source references with claim-level '
                       'limitations.',
           'doc3Title': 'Dutch Energy Industry & EDSN Monograph',
           'doc3Desc': 'Roles and data exchange in the energy market; check scope and reference date for '
                       'each claim.',
           'doc5Title': 'Network Congestion Economics & Top-5 Monograph',
           'doc5Desc': 'Comparative dossier with economic study estimates, international examples and an '
                       'editorial solutions overview.',
           'doc4Title': 'Embeddable GIS Widget & Raw CSV/JSON Data',
           'doc4Desc': 'Zero-:root standalone map widget plus 119-station & 20-cluster RFC-4180 CSV '
                       'datasets.',
           'footLeft': 'Netherlands & Enexis Grid Congestion Research Suite (v2.2) • 100% Offline-Capable • '
                       'Strict CSP • SHA-256 Verified',
           'footRightHtml': 'Shortcuts: <kbd>Enter</kbd> Open Atlas &bull; <kbd>L</kbd> Cycle Language '
                            '&bull; <kbd>T</kbd> Cycle Theme &bull; <kbd>D</kbd> Contrast Check'},
 'nl': {'navBrand': 'NL & Enexis Netonderzoek',
        'navSub': '• Startportaal (v2.2)',
        'navSec1': 'Landelijke Crisis',
        'navSec2': 'Modules',
        'nav3d': '3D Netcongestie Twin',
        'navSec3': 'Rapporten & Data',
        'navMarketTop': 'EDSN & Markt',
        'navCongestionTop': 'Congestie & Top-5',
        'navOpenAtlas': 'Open Volledige Atlas →',
        'searchPlaceholder': 'Zoek provincies, netbeheerders, modules...',
        'modFilterPlaceholder': 'Filter 10 modules op trefwoord...',
        'btnSurprise': 'Verras',
        'btnExport': 'Exporteer',
        'btnCopy': 'Kopieer',
        'inspectOff': 'Inspecteer: Uit',
        'inspectContrast': 'Inspecteer: Contrast',
        'inspectGrid': 'Inspecteer: Raster',
        'liveBadge': 'Bronbeoordeling • snapshotbeperkingen gelden',
        'superKicker': 'Landelijk Bewijs (7 Netbeheerders) & Enexis Vijf-Provincies Technisch Naslagwerk',
        'heroTitleLine1': 'Het Nederlandse Elektriciteitsnet',
        'heroTitleAccent': 'Op Fysieke Capaciteitsgrens.',
        'heroLeadHtml': 'Verken de Nederlandse netcongestie: geverifieerde stationsgegevens, brongebonden '
                        'ramingen en illustratieve modellen. Postcodepercentages zijn een '
                        'niet-gereproduceerde momentopname; een netto fysieke wachtrij is niet vastgesteld.',
        'ctaPrimary': 'Open Interactieve GIS-Atlas',
        'cta3d': 'Open 3D Netcongestie Twin',
        'ctaSolver': 'Start AC DistFlow-Simulator',
        'ctaMarket': 'NL Energiemarkt & EDSN',
        'ctaCongestion': 'Congestie-Economie & Top-5',
        'storyStripKicker': 'Interactieve 3D-Verhaalhoofdstukken (Direct Openen):',
        'proof1Lbl': 'PC6-snapshot — ongeverifieerd',
        'proof1Sub': 'Tellingen niet gereproduceerd; geen huishoudelijke beschikbaarheidsmaat',
        'proof2Lbl': "Enexis Afnametekort '26",
        'proof2Sub': '119 HS/MS-records • 2.852,8 MW in 2035',
        'proof3Lbl': 'Flexbehoefte 2026',
        'proof3Sub': '586,2 GWh Afname + 10,2 GWh Opwek (B10.6)',
        'proof4Lbl': 'Synthetische DistFlow-piekverandering',
        'proof4Sub': '112,8% → 67,5% bij auteursaannamen; geen praktijkresultaat',
        'mapCardKicker': 'Interactieve 12-Provincies Congestiekaart • Klik op een Provincie',
        'mapCardBadge': '5 Enexis + 7 Landelijk',
        'mapHudDefault': 'Beweeg over of klik op een Nederlandse provincie voor netbeheerder- en '
                         'congestiedata.',
        'mapLegendEnexis': 'Enexis (5 prov.)',
        'mapLegendOther': 'Liander / Stedin (7 prov.)',
        'sortDefault': 'Standaard',
        'sortAfname': 'Afname ↓',
        'sortOpwek': 'Opwek ↓',
        'sortConn': 'Aansluitingen ↓',
        'sec1Kicker': '01 • Landelijke Systeemdiagnose',
        'sec1Title': 'Landelijke transportschaarste: reikwijdte en onzekerheid',
        'sec1Sub': 'De opgeslagen PC6-snapshot is niet gereproduceerd. NBNL-kaarten zijn indicatief voor '
                   'nieuwe of zwaardere aansluitingen boven 3×80 A; rood sluit niet elke aanvraag uit.',
        'quadKicker': 'Meerlaags Knelpuntschema & 4-Kwadrantenblokkade',
        'quadTitle': 'Opgeslagen indeling naar netniveau — ongeverifieerd',
        'quadLockLbl': 'PC6-snapshot; geen live meting',
        'quadLockRight': '72,14% opwek — ongeverifieerd',
        'quadQ1Html': '47,30% beide niveaus — ongeverifieerd',
        'quadQ2Html': '32,61% TenneT — ongeverifieerd',
        'quadQ3Html': '14,05% regionaal — ongeverifieerd',
        'quadQ4Html': '6,04% overige — ongeverifieerd',
        'quadNoteHtml': 'Zonneparken, e-boilers, laadpleinen en warmtepompen zijn in <strong>6&ndash;24 '
                        'maanden</strong> gereed, terwijl HS/MS-uitbreidingen <strong>~5 jaar</strong> en '
                        'nieuwe stations <strong>~10 jaar</strong> vergen door vergunningen, stikstof en het '
                        '<em>maakbaarheidsgat</em>.',
        'dsoKicker': 'Alle 7 Nederlandse Elektriciteitsnetbeheerders',
        'dsoTitle': 'Landelijke Vergelijking Netbeheerders (Afname A / Opwek O)',
        'dsoFootHtml': '<strong>Westland Infra</strong> kent <strong>0,0% afnamecongestie</strong> dankzij '
                       'grootschalige glastuinbouw-<em>WKK</em>, maar heeft <strong>87,7% '
                       'invoedingsschaarste</strong> bij teruglevering.',
        'sec2Kicker': '02 • Interactieve Onderzoeksmodules',
        'sec2Title': 'Spring Direct naar Elke Module van het Platform',
        'sec2Sub': 'Elke kaart opent direct het juiste onderdeel met behoud van uw gekozen thema en '
                   'taalmodus.',
        'mod1Title': 'Provinciale GIS-Atlas & Inspecteur',
        'mod1Desc': 'Zoombare Kadaster/CBS-kaart met alle 119 HS/MS-stationsrecords, 20 industrieclusters en '
                    'TenneT 380 kV-lijnen.',
        'mod2Title': 'Netopbouw & AC DistFlow-Solver',
        'mod2Desc': 'Illustratief radiaal AC-model met aangenomen belastingen en kabellengten; geen '
                    'gekalibreerd Zwols net.',
        'mod3Title': 'Vraagattributie & 20 Clusters',
        'mod3Desc': 'Twintig industriële auteurscenario’s, inclusief de ongevalideerde +9.640 MW-raming, '
                    'naast afzonderlijk gerapporteerde stationsplanning.',
        'mod4Title': 'Register 119 HS/MS-Onderstations',
        'mod4Desc': 'Doorzoekbare stationswaarden uit Enexis-planningsbijlagen, met afzonderlijk '
                    'samengestelde coördinaten. Bronpariteit is geen locatievalidatie.',
        'mod5Title': '65-Koloms Datamodel & Herkomst',
        'mod5Desc': 'Formeel kolommenwoordenboek, eenheden en automatische validatieregels (Gate 7) over 4 '
                    'primaire datasets.',
        'mod6Title': 'Oplossingen, Pilots & R&D',
        'mod6Desc': 'Oplossingen, pilots en onderzoek met onderscheiden bewijsstatus: gerapporteerde '
                    'resultaten, voorspellingen en voorstellen.',
        'mod7Title': 'Bronnen en bewijsstatus',
        'mod7Desc': 'Bronverwijzingen en claimbeperkingen. Bereikbaarheid van een URL bewijst de inhoud '
                    'niet.',
        'mod8Title': 'Drie-Register Begrippenlijst',
        'mod8Desc': 'Compleet overzicht van vakbegrippen en afkortingen in Nederlands, Engels en Engels+NL '
                    'met 3-koloms vergelijking.',
        'mod9Title': 'NL Energiemarkt & EDSN-Gids',
        'mod9Desc': 'Rollen van netbeheerders, leveranciers en EDSN, met afzonderlijke bewijsstatus voor '
                    'markt- en schaalcijfers.',
        'mod10Title': 'Netcongestie-Economie & Top-5 Oplossingen',
        'mod10Desc': 'Studieramingen van economische gevolgen, internationale voorbeelden en een '
                     'redactionele rangschikking met instelbare scenario-aannamen.',
        'sec3Kicker': '03 • Primaire Monografieën, Widget & Datasets',
        'sec3Title': 'Offline Beschikbare Rapporten & Machineleesbare Data',
        'doc1Title': 'Technisch Hoofdrapport Enexis Netcongestie',
        'doc1Desc': 'Technisch rapport over netfysica, planningsdata, industriële auteurscenario’s en '
                    'onderzoek.',
        'doc2Title': 'Datamodel, Bronherkomst & Oplossingen',
        'doc2Desc': 'Datavelden, herkomst, oplossingscatalogus en bronverwijzingen met beperkingen per '
                    'claim.',
        'doc3Title': 'Monografie Nederlandse Energiesector & EDSN',
        'doc3Desc': 'Rollen en gegevensuitwisseling in de energiemarkt; controleer reikwijdte en peildatum '
                    'per claim.',
        'doc5Title': 'Monografie Netcongestie-Economie & Top-5',
        'doc5Desc': 'Vergelijkend dossier met economische studieramingen, internationale voorbeelden en een '
                    'redactioneel oplossingenoverzicht.',
        'doc4Title': 'Insluitbare Kaartwidget & Ruwe CSV/JSON',
        'doc4Desc': 'Zelfstandige kaartwidget zonder :root plus RFC-4180 CSV-datasets voor 119 stations en '
                    '20 clusters.',
        'footLeft': 'Nederland & Enexis Netcongestie Onderzoekssuite (v2.2) • 100% Offline • Strikte CSP • '
                    'SHA-256 Geverifieerd',
        'footRightHtml': 'Sneltoetsen: <kbd>Enter</kbd> Open Atlas &bull; <kbd>L</kbd> Taal &bull; '
                         '<kbd>T</kbd> Thema &bull; <kbd>D</kbd> Contrast'},
 'en': {'navBrand': 'NL & Enexis Grid Research',
        'navSub': '• Starting Portal (v2.2)',
        'navSec1': 'National Crisis',
        'navSec2': 'Suite Modules',
        'nav3d': '3D Congestion Twin',
        'navSec3': 'Monographs & Data',
        'navMarketTop': 'EDSN & Market',
        'navCongestionTop': 'Congestion & Top-5',
        'navOpenAtlas': 'Open Full Atlas →',
        'searchPlaceholder': 'Search provinces, operators, modules...',
        'modFilterPlaceholder': 'Filter 10 modules by keyword...',
        'btnSurprise': 'Random',
        'btnExport': 'Export',
        'btnCopy': 'Copy',
        'inspectOff': 'Inspect: Off',
        'inspectContrast': 'Inspect: Contrast',
        'inspectGrid': 'Inspect: Grid',
        'liveBadge': 'Source review • snapshot limits apply',
        'superKicker': 'All-Netherlands 7-Operator Evidence & Five-Province Enexis Engineering Reference',
        'heroTitleLine1': 'The Dutch Electricity Grid',
        'heroTitleAccent': 'At Physical Capacity.',
        'heroLeadHtml': 'Explore Dutch grid congestion through reconciled station data, attributed study '
                        'estimates and illustrative models. Postcode percentages are an unreproduced '
                        'snapshot; a net physical queue has not been established.',
        'ctaPrimary': 'Enter Interactive GIS Atlas',
        'cta3d': 'Launch 3D Congestion Twin',
        'ctaSolver': 'Run AC DistFlow Simulator',
        'ctaMarket': 'NL Energy Market & EDSN',
        'ctaCongestion': 'Congestion Economics & Top-5',
        'storyStripKicker': 'Interactive 3D Story Chapters (Direct Launch):',
        'proof1Lbl': 'PC6 snapshot — unverified',
        'proof1Sub': 'Counts not reproduced; not a household availability measure',
        'proof2Lbl': "Enexis '26 Demand Deficit",
        'proof2Sub': '119 HV/MV records • 2,852.8 MW by 2035',
        'proof3Lbl': '2026 Flexibility Need',
        'proof3Sub': '586.2 GWh Demand + 10.2 GWh Feed-In (App. 10.6)',
        'proof4Lbl': 'Synthetic DistFlow peak change',
        'proof4Sub': '112.8% → 67.5% under authored inputs; not a field result',
        'mapCardKicker': 'Interactive 12-Province Scarcity Map • Click Any Province',
        'mapCardBadge': '5 Enexis + 7 National',
        'mapHudDefault': 'Hover or select any Dutch province to inspect operator & congestion telemetry, or '
                         'click to launch.',
        'mapLegendEnexis': 'Enexis (5 Prov.)',
        'mapLegendOther': 'Liander / Stedin (7 Prov.)',
        'sortDefault': 'Default',
        'sortAfname': 'Demand ↓',
        'sortOpwek': 'Feed-In ↓',
        'sortConn': 'Connections ↓',
        'sec1Kicker': '01 • All-Netherlands Structural Diagnosis',
        'sec1Title': 'National transport scarcity: scope and uncertainty',
        'sec1Sub': 'The stored PC6 snapshot has not been reproduced. NBNL maps indicate conditions for new '
                   'or heavier connections above 3×80 A; red does not exclude every application.',
        'quadKicker': 'Multi-Tier Power-Flow Bottleneck & 4-Quadrant Lock',
        'quadTitle': 'Stored categories by network level — unverified',
        'quadLockLbl': 'PC6 snapshot; not live telemetry',
        'quadLockRight': '72.14% feed-in — unverified',
        'quadQ1Html': '47.30% both levels — unverified',
        'quadQ2Html': '32.61% TenneT — unverified',
        'quadQ3Html': '14.05% regional — unverified',
        'quadQ4Html': '6.04% other — unverified',
        'quadNoteHtml': 'Solar PV, e-boilers, EV hubs, and heat pumps deploy in <strong>6&ndash;24 '
                        'months</strong>, whereas HV/MV expansions require <strong>~5 years</strong> and '
                        'greenfield substations <strong>~10 years</strong> amid permitting, nitrogen, and '
                        'skilled-labor bottlenecks.',
        'dsoKicker': 'All 7 Dutch Electricity Network Operators',
        'dsoTitle': 'National Operator Scarcity Comparison (Demand D / Feed-In G)',
        'dsoFootHtml': 'Indicative postcode snapshot; regional percentages and causal explanations have not '
                       'been independently reproduced.',
        'sec2Kicker': '02 • Interactive Workbench Launchpad',
        'sec2Title': 'Jump Directly Into Any Module of the Suite',
        'sec2Sub': 'Every card opens the exact interactive workspace view with your active theme and '
                   'language preserved.',
        'mod1Title': 'Provincial GIS Atlas & Inspector',
        'mod1Desc': 'Zoomable Cadastral/CBS vector map of all 119 HV/MV substation records, 20 industrial '
                    'clusters, and TenneT 380 kV corridors.',
        'mod2Title': 'Network Hierarchy & AC DistFlow',
        'mod2Desc': 'Illustrative radial AC model with assumed loads and cable lengths; not a calibrated '
                    'Zwolle network.',
        'mod3Title': 'Demand Attribution & 20 Clusters',
        'mod3Desc': 'Twenty authored industrial scenarios, including the unvalidated +9,640 MW estimate, '
                    'alongside separately reported station planning.',
        'mod4Title': '119 HV/MV Substations Register',
        'mod4Desc': 'Searchable station values from Enexis planning appendices, with separately assembled '
                    'coordinates. Source parity is not location validation.',
        'mod5Title': '65-Column Data Schema & Lineage',
        'mod5Desc': 'Formal column dictionary, units, nullability rules, and Gate 7 automated schema '
                    'assertions across 4 primary datasets.',
        'mod6Title': 'Grid Solutions, Pilots & R&D',
        'mod6Desc': 'Solutions, pilots and research with distinct evidence status: reported results, '
                    'forecasts and proposals.',
        'mod7Title': 'Sources and Evidence Status',
        'mod7Desc': 'Source references and claim limitations. URL availability does not verify substantive '
                    'content.',
        'mod8Title': 'Trilingual Grid Glossary',
        'mod8Desc': 'Complete Dutch, pure international English, and domain-preserved nomenclature reference '
                    'with 3-mode comparison.',
        'mod9Title': 'Dutch Energy Market & EDSN Guide',
        'mod9Desc': 'Roles of network operators, suppliers and EDSN, with separate evidence status for '
                    'market and scale figures.',
        'mod10Title': 'Network Congestion Economics & Top-5 Solutions',
        'mod10Desc': 'Study estimates of economic effects, international examples and an editorial ranking '
                     'with adjustable scenario assumptions.',
        'sec3Kicker': '03 • Primary Monographs, Widget & Verbatim Datasets',
        'sec3Title': 'Offline-Ready Documentation & Machine-Readable Exports',
        'doc1Title': 'Enexis Grid Congestion Technical Monograph',
        'doc1Desc': 'Technical report on network physics, planning data, authored industrial scenarios and '
                    'research.',
        'doc2Title': 'Data Schema, Lineage & Solutions Reference',
        'doc2Desc': 'Data fields, provenance, solution catalog and source references with claim-level '
                    'limitations.',
        'doc3Title': 'Dutch Energy Industry & EDSN Monograph',
        'doc3Desc': 'Roles and data exchange in the energy market; check scope and reference date for each '
                    'claim.',
        'doc5Title': 'Network Congestion Economics & Top-5 Monograph',
        'doc5Desc': 'Comparative dossier with economic study estimates, international examples and an '
                    'editorial solutions overview.',
        'doc4Title': 'Embeddable GIS Widget & Raw CSV/JSON Data',
        'doc4Desc': 'Zero-:root standalone map widget plus 119-station & 20-cluster RFC-4180 CSV datasets.',
        'footLeft': 'Netherlands & Enexis Grid Congestion Research Suite (v2.2) • 100% Offline-Capable • '
                    'Strict CSP • SHA-256 Verified',
        'footRightHtml': 'Shortcuts: <kbd>Enter</kbd> Open Atlas &bull; <kbd>L</kbd> Cycle Language &bull; '
                         '<kbd>T</kbd> Cycle Theme &bull; <kbd>D</kbd> Contrast Check'}}

START_PAGE_CSS = """
:root {
  --bg: #f6f8fa;
  --fg: #0f172a;
  --fg-soft: #334155;
  --card: #ffffff;
  --card-elev: #ffffff;
  --subcard: #f8fafc;
  --row-hover: rgba(15, 23, 42, 0.03);
  --map-sea: #eef2f6;
  --map-non-enexis: #e2e8f0;
  --map-non-enexis-stroke: #cbd5e1;
  --map-enexis-fill: #dbeafe;
  --map-enexis-stroke: #64748b;
  --map-enexis-hover: #bfdbfe;
  --map-label: #1e293b;
  --map-label-halo: rgba(255, 255, 255, 0.90);
  --map-corridor: #64748b;
  --map-marker-stroke: #ffffff;
  --map-cluster-fill: #1e293b;
  --border: #e2e8f0;
  --border-strong: #cbd5e1;
  --muted: #64748b;
  --link: #1d4ed8;
  --blue: #1d4ed8;
  --red: #dc2626;
  --amber: #d97706;
  --emerald: #059669;
  --red-text: #b91c1c;
  --amber-text: #b45309;
  --emerald-text: #047857;
  --blue-text: #1d4ed8;
  --purple-text: #3730a3;
  --track: #e9eef5;
  --glass: rgba(255, 255, 255, 0.96);
  --shadow: 0 1px 2px rgba(15, 23, 42, 0.04), 0 8px 24px -6px rgba(15, 23, 42, 0.06);
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  padding: 0 0 64px 0;
  background: var(--bg);
  color: var(--fg);
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  font-size: 14px;
  line-height: 1.58;
  letter-spacing: -0.006em;
  font-variant-numeric: tabular-nums;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--link); text-decoration: none; }
a:hover { text-decoration: underline; text-underline-offset: 2px; }
button { font-family: inherit; color: inherit; }

.start-container {
  max-width: 1380px;
  margin: 0 auto;
  padding: 0 24px;
  container-type: inline-size;
}
@container (max-width: 920px) {
  .hero-stage-grid {
    grid-template-columns: 1fr !important;
  }
}

.start-nav-links {
  display: flex;
  align-items: center;
  gap: 14px;
  font-size: 12.5px;
  font-weight: 550;
}
.start-nav-links a {
  color: var(--muted);
  padding: 4px 6px;
  border-radius: 6px;
  transition: color var(--dur-fast) var(--ease-out-expo), background var(--dur-fast) var(--ease-out-expo);
}
.start-nav-links a:hover {
  color: var(--fg);
  background: var(--row-hover);
  text-decoration: none;
}
@media (max-width: 980px) {
  .start-nav-links { display: none; }
}

.start-hero-stage {
  position: relative;
  overflow: hidden;
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 38px 40px 34px 40px;
  margin-top: 18px;
  box-shadow: var(--shadow);
}
.hero-quad-ribbon {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4.5px;
  display: flex;
  z-index: 3;
}
.hero-quad-ribbon > span {
  transform-origin: 0% 50%;
}
.hero-blueprint-mesh {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 0;
  opacity: 0.48;
  background-image: radial-gradient(var(--border-strong) 1px, transparent 1px);
  background-size: 22px 22px;
  -webkit-mask-image: radial-gradient(ellipse 80% 75% at 72% 28%, #000 18%, transparent 80%);
  mask-image: radial-gradient(ellipse 80% 75% at 72% 28%, #000 18%, transparent 80%);
}
.hero-stage-grid {
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.95fr);
  gap: 36px;
  align-items: center;
}
@media (max-width: 1060px) {
  .start-hero-stage { padding: 26px 22px; }
  .hero-stage-grid { grid-template-columns: 1fr; gap: 26px; }
}

.live-census-pill {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 4px 12px;
  border-radius: 999px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  background: rgba(220, 38, 38, 0.08);
  color: var(--red-text);
  border: 1px solid rgba(220, 38, 38, 0.24);
  margin-bottom: 14px;
}
.live-census-dot {
  width: 7px;
  height: 7px;
  border-radius: 999px;
  background: var(--red);
  display: inline-block;
  animation: syncPulse 2.2s ease-in-out infinite;
}
.hero-kicker {
  font-size: 12px;
  font-weight: 650;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--blue-text);
  margin-bottom: 8px;
}
.hero-monumental-h1 {
  font-size: clamp(2.15rem, 3.55vw, 3.25rem);
  font-weight: 800;
  line-height: 1.08;
  letter-spacing: -0.034em;
  margin: 0 0 16px 0;
  color: var(--fg);
}
.hero-monumental-h1 .accent-line {
  display: block;
  color: var(--blue-text);
}
.hero-lead-prose {
  font-size: 15.2px;
  line-height: 1.65;
  color: var(--fg-soft);
  max-width: 64ch;
  margin: 0 0 24px 0;
}

.hero-cta-bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-bottom: 18px;
}
.cta-primary-lg svg,
.cta-secondary-lg svg {
  flex-shrink: 0;
}
.cta-primary-lg {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  padding: 12px 22px;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 650;
  background: var(--blue);
  color: #ffffff !important;
  border: 1px solid var(--blue);
  box-shadow: 0 2px 4px rgba(15, 23, 42, 0.12), 0 8px 20px -4px rgba(29, 78, 216, 0.28);
  text-decoration: none !important;
  transition: transform var(--dur-fast) var(--ease-out-expo), filter var(--dur-fast) var(--ease-out-expo);
}
.cta-primary-lg:hover {
  filter: brightness(1.08);
  transform: translateY(-1.5px);
}
.cta-secondary-lg {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 11.5px 17px;
  border-radius: 10px;
  font-size: 13.5px;
  font-weight: 600;
  background: var(--subcard);
  color: var(--fg) !important;
  border: 1px solid var(--border-strong);
  text-decoration: none !important;
  transition: background var(--dur-fast) var(--ease-out-expo), border-color var(--dur-fast) var(--ease-out-expo), color var(--dur-fast) var(--ease-out-expo), transform var(--dur-fast) var(--ease-out-expo);
}
.cta-secondary-lg:hover {
  background: var(--card-elev);
  border-color: var(--blue);
  color: var(--blue-text) !important;
  transform: translateY(-1.5px);
}

.hero-proof-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 14px;
  padding-top: 22px;
  border-top: 1px solid var(--border);
}
@media (max-width: 820px) {
  .hero-proof-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
.proof-cell-lbl {
  font-size: 10.5px;
  font-weight: 650;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--muted);
}
.proof-cell-num {
  font-size: 24px;
  font-weight: 760;
  letter-spacing: -0.025em;
  line-height: 1.2;
  color: var(--fg);
  margin: 4px 0 2px 0;
}
.proof-cell-sub {
  font-size: 11.5px;
  color: var(--muted);
  line-height: 1.38;
}

.hero-map-card {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.hero-svg-stage {
  position: relative;
  background: var(--map-sea);
  border: 1px solid var(--border);
  border-radius: 10px;
  overflow: hidden;
}
.hero-nl-svg {
  display: block;
  width: 100%;
  height: auto;
  max-height: 455px;
}
.s-prov-enexis {
  fill: var(--map-enexis-fill);
  stroke: var(--map-enexis-stroke);
  stroke-width: 1.1;
  fill-opacity: 0.85;
  cursor: pointer;
  transition: fill 0.15s ease, stroke-width 0.15s ease, fill-opacity 0.15s ease;
}
.s-prov-enexis:hover, .s-prov-enexis:focus {
  fill: var(--map-enexis-hover);
  fill-opacity: 1;
  stroke: var(--blue);
  stroke-width: 2;
  outline: none;
}
.s-prov-other {
  fill: var(--map-non-enexis);
  stroke: var(--map-non-enexis-stroke);
  stroke-width: 0.95;
  fill-opacity: 0.72;
  cursor: pointer;
  transition: fill-opacity 0.15s ease, stroke 0.15s ease, stroke-width 0.15s ease;
}
.s-prov-other:hover, .s-prov-other:focus {
  fill-opacity: 0.96;
  stroke: var(--fg-soft);
  stroke-width: 1.6;
  outline: none;
}
.hero-map-hud {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 9px 12px;
  font-size: 12px;
  min-height: 52px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.prov-pill-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.prov-jump-pill {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 4px 9px;
  border-radius: 6px;
  font-size: 11.2px;
  font-weight: 600;
  background: var(--card);
  border: 1px solid var(--border);
  color: var(--fg-soft);
  text-decoration: none !important;
  transition: border-color 0.14s ease, color 0.14s ease, background 0.14s ease;
}
.prov-jump-pill:hover {
  border-color: var(--blue);
  color: var(--blue-text);
  background: var(--card-elev);
}

.section-block {
  margin-top: 40px;
  scroll-margin-top: 72px;
}
.section-head {
  margin-bottom: 18px;
}
.section-kicker-lg {
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--blue-text);
  margin-bottom: 4px;
}
.section-h2 {
  font-size: clamp(1.32rem, 2vw, 1.65rem);
  font-weight: 740;
  letter-spacing: -0.022em;
  margin: 0 0 4px 0;
  color: var(--fg);
}
.section-sub {
  font-size: 13.8px;
  color: var(--muted);
  margin: 0;
  max-width: 78ch;
}

.anatomy-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}
@media (max-width: 980px) {
  .anatomy-grid { grid-template-columns: 1fr; }
}
.s-card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 22px 24px;
  box-shadow: var(--shadow);
}
.s-lock-bar {
  display: flex;
  width: 100%;
  height: 11px;
  border-radius: 999px;
  overflow: hidden;
  background: var(--track);
  border: 1px solid var(--border);
  gap: 1px;
}
.s-lock-legend {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 6px 10px;
  font-size: 11.5px;
  margin-top: 8px;
}
@media (max-width: 600px) {
  .s-lock-legend { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
.s-dot {
  display: inline-block;
  width: 8px;
  height: 8px;
  border-radius: 2px;
  margin-right: 5px;
  vertical-align: -0.5px;
}

@keyframes startFlow {
  to { stroke-dashoffset: -20; }
}
.s-flow-fwd { stroke-dasharray: 5 5; animation: startFlow 1.5s linear infinite; }
.s-flow-rev { stroke-dasharray: 4 5; animation: startFlow 1.9s linear infinite reverse; }

.dso-rows {
  display: grid;
  grid-template-columns: 1fr;
  gap: 7px;
  margin-top: 10px;
}
.dso-row {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 7px 11px;
  font-size: 12px;
  cursor: pointer;
  transition: border-color var(--dur-fast) ease, background var(--dur-fast) ease, transform var(--dur-fast) ease;
}
.dso-row:hover {
  border-color: var(--blue);
  transform: translateX(2px);
}
.dso-row.is-focus {
  border-color: rgba(29, 78, 216, 0.38);
  background: rgba(29, 78, 216, 0.05);
}
.s-prov-enexis.s-op-highlight,
.s-prov-other.s-op-highlight {
  fill-opacity: 1 !important;
  stroke: var(--amber) !important;
  stroke-width: 2.3px !important;
}
.story-3d-strip {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 8px;
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px dashed var(--border);
}
.story-3d-strip > [data-i18n="storyStripKicker"] {
  grid-column: 1 / -1;
  margin-bottom: 2px;
}
@media (max-width: 960px) {
  .story-3d-strip { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 520px) {
  .story-3d-strip { grid-template-columns: 1fr; }
}
.story-3d-pill {
  display: flex;
  flex-direction: column;
  gap: 3px;
  padding: 8px 10px;
  border-radius: 8px;
  background: var(--subcard);
  border: 1px solid var(--border);
  color: var(--fg) !important;
  text-decoration: none !important;
  font-size: 11px;
  min-width: 0;
  transition: border-color var(--dur-fast) ease, background var(--dur-fast) ease, box-shadow var(--dur-fast) ease, transform var(--dur-fast) ease;
}
.story-3d-pill:hover {
  border-color: var(--blue);
  background: var(--card-elev);
  box-shadow: 0 4px 12px -4px rgba(29, 78, 216, 0.18);
  transform: translateY(-1.5px);
}
.dso-dual-track {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-top: 6px;
}
.dso-bar {
  height: 5px;
  background: var(--track);
  border-radius: 999px;
  overflow: hidden;
}
.dso-bar-fill {
  height: 100%;
  border-radius: 999px;
  transform-origin: 0% 50%;
}

.modules-bento {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px;
}
.modules-bento.is-filtered {
  grid-template-columns: repeat(3, minmax(0, 1fr));
}
@media (min-width: 1080px) {
  .modules-bento:not(.is-filtered) > #card-mod1,
  .modules-bento:not(.is-filtered) > #card-mod10 {
    grid-column: span 2;
  }
}
@media (max-width: 1079px) {
  .modules-bento,
  .modules-bento.is-filtered { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 640px) {
  .modules-bento,
  .modules-bento.is-filtered { grid-template-columns: 1fr; }
}
.module-launch-card {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 18px 20px;
  color: var(--fg) !important;
  text-decoration: none !important;
  box-shadow: var(--shadow);
  transition: transform var(--dur-fast) var(--ease-out-expo), border-color var(--dur-fast) var(--ease-out-expo);
}
.module-launch-card:hover {
  transform: translateY(-2px);
  border-color: var(--blue);
}
.module-num {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 11px;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 5px;
  background: rgba(29, 78, 216, 0.08);
  color: var(--blue-text);
}
.module-count {
  font-size: 11px;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 999px;
  background: var(--subcard);
  border: 1px solid var(--border);
  color: var(--muted);
}
.module-title {
  font-size: 15px;
  font-weight: 680;
  letter-spacing: -0.015em;
  margin: 8px 0 4px 0;
  color: var(--fg);
}
.module-desc {
  font-size: 12.6px;
  color: var(--muted);
  line-height: 1.5;
  margin: 0;
}
.module-go {
  font-size: 12px;
  font-weight: 650;
  color: var(--blue-text);
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.docs-grid {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 1219px) {
  .docs-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
}
@media (max-width: 860px) {
  .docs-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 560px) {
  .docs-grid { grid-template-columns: 1fr; }
}
.doc-card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 16px 18px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
}
.start-footer {
  margin-top: 44px;
  padding-top: 18px;
  border-top: 1px solid var(--border);
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  font-size: 12px;
  color: var(--muted);
}
.mono { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
.flex { display: flex; }
.flex-wrap { flex-wrap: wrap; }
.items-center { align-items: center; }
.justify-between { justify-content: space-between; }
.gap-1 { gap: 6px; }
.gap-2 { gap: 10px; }
.hidden { display: none !important; }
"""

START_PAGE_RUNTIME_JS = (
    STANDALONE_DELIGHT_CORE_JS
    + STANDALONE_DELIGHT_CONTROLLER_JS
    + r"""
    // D-27: Deep-Freeze Primary Audited Datasets
    deepFreezeDataset(START_I18N);
    deepFreezeDataset(PROV_TEL);
    deepFreezeDataset(PROV_CENTROIDS);
    deepFreezeDataset(OPERATORS_LIST);
    deepFreezeDataset(MODULES_LIST);

    const PROVINCE_NAMES = Object.freeze(Object.keys(PROV_TEL));
    const provBag = new ShuffleBag(PROVINCE_NAMES.length);
    const modBag = new ShuffleBag(MODULES_LIST.length);

    let curTheme = 'academic-light';
    let curLang = 'en-nl';
    let selectedProv = 'Noord-Brabant';
    let activeModCat = 'ALL';
    let modQuery = '';
    let activeOpSort = 'default';
    let focusedOpIdx = 0;
    let bootHydrating = true;
    let delightCtrl = null;

    // D-36: Exact Inverse SVG -> WGS84 & Amersfoort RD New (EPSG:28992) Telemetry
    const LAT_MIN = 50.72;
    const LON_MIN = 3.30;
    const COS_PHI0 = Math.cos((52.145 * Math.PI) / 180);
    const PX_PER_DEG_LAT = 500.0 / (53.57 - 50.72);
    const SVG_X0 = 26.0;
    const SVG_Y_BOTTOM = 526.0;

    function svgPointToGeo(svgX, svgY) {
      const lat = M.clamp(50.70, 53.60, LAT_MIN + (SVG_Y_BOTTOM - svgY) / PX_PER_DEG_LAT);
      const lon = M.clamp(3.25, 7.30, LON_MIN + (svgX - SVG_X0) / (COS_PHI0 * PX_PER_DEG_LAT));
      const dPhi = 0.36 * (lat - 52.15517440);
      const dLam = 0.36 * (lon - 5.38720621);
      const rdX = Math.round(
        155000 +
        190094.945 * dLam -
        11832.228 * dPhi * dLam -
        114.221 * dPhi * dPhi * dLam -
        32.391 * Math.pow(dLam, 3)
      );
      const rdY = Math.round(
        463000 +
        309056.544 * dPhi +
        3638.893 * dLam * dLam +
        73.077 * dPhi * dPhi -
        157.984 * dPhi * dLam * dLam
      );
      return { lat, lon, rdX, rdY };
    }

    function updateCoordHudFromSvg(svgX, svgY) {
      const el = document.getElementById('start-coord-hud');
      if (!el) return;
      const g = svgPointToGeo(svgX, svgY);
      el.textContent =
        g.lat.toFixed(2) + '\u00b0N, ' +
        g.lon.toFixed(2) + '\u00b0E \u2022 RD (' +
        g.rdX + ', ' + g.rdY + ')';
    }

    // D-18: Non-Polluting Deep-Linkable URL Query State Sync
    function syncUrlQuery() {
      if (bootHydrating || typeof window === 'undefined' || !window.history || typeof window.history.replaceState !== 'function') {
        return;
      }
      try {
        const params = new URLSearchParams(window.location.search || '');
        params.set('theme', curTheme);
        params.set('lang', curLang);
        if (selectedProv) params.set('prov', selectedProv);
        if (activeModCat && activeModCat !== 'ALL') params.set('cat', activeModCat);
        else params.delete('cat');
        if (modQuery) params.set('q', modQuery);
        else params.delete('q');
        const qs = params.toString();
        const nextUrl = (window.location.pathname || 'start.html') + (qs ? '?' + qs : '') + (window.location.hash || '');
        window.history.replaceState(null, '', nextUrl);
      } catch (_) {}
    }

    function syncThemeRadioCards(themeId) {
      document.querySelectorAll('[data-theme-option]').forEach(card => {
        const isSel = card.getAttribute('data-theme-option') === themeId;
        card.setAttribute('aria-checked', isSel ? 'true' : 'false');
        card.setAttribute('tabindex', isSel ? '0' : '-1');
      });
    }

    function applyTheme(themeId, silent = false) {
      const found = STUDIO_THEMES.find(t => t.id === themeId) || STUDIO_THEMES[0];
      curTheme = found.id;
      const root = document.documentElement;
      root.setAttribute('data-studio-theme', found.id);
      root.setAttribute('data-studio-mode', found.mode);
      if (found.mode === 'light') root.setAttribute('data-theme', 'light');
      else root.removeAttribute('data-theme');
      syncColorSchemeMeta(found.mode);

      const btn = document.getElementById('start-theme-btn');
      if (btn) {
        const span = btn.querySelector('.ellipsis-guard');
        if (span) span.textContent = found.label;
        else btn.textContent = found.label;
      }
      syncThemeRadioCards(found.id);
      try { localStorage.setItem('enexis_studio_theme', found.id); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(found.id, curLang);
      }

      if (delightCtrl) {
        delightCtrl.syncFaviconAndTitle(found.swatch, selectedProv + ' \u2014 NL & Enexis Grid Congestion Portal (v2.2)');
      }
      syncUrlQuery();

      if (!silent && !bootHydrating) {
        showRichToast({
          title: 'Theme: ' + found.label,
          detail: (found.mode === 'light' ? 'Light' : 'Dark') + ' studio palette synchronized across suite',
          swatchColor: found.swatch,
          badge: 'THEME'
        });
      }
      return found.id;
    }

    function cycleTheme() {
      const idx = STUDIO_THEMES.findIndex(t => t.id === curTheme);
      return applyTheme(STUDIO_THEMES[(idx + 1) % STUDIO_THEMES.length].id, false);
    }

    function formatDiagLabel(mode) {
      const dict = START_I18N[curLang] || START_I18N['en-nl'];
      return mode === 'off' ? dict.inspectOff : (mode === 'luminance' ? dict.inspectContrast : dict.inspectGrid);
    }

    let lastHudProv = '';
    function showProvinceHud(provName) {
      const info = PROV_TEL[provName];
      const hud = document.getElementById('start-map-hud-text');
      if (!info || !hud) return;
      const detail = curLang === 'nl' ? info.detail_nl : info.detail_en;
      const lockLbl = curLang === 'en' ? 'Demand' : 'Afname';
      const opwLbl = curLang === 'en' ? 'Feed-In' : 'Opwek';
      const changed = lastHudProv !== provName;
      lastHudProv = provName;
      hud.innerHTML =
        '<div><strong>' + escapeHtml(provName) + '</strong> <span style="color:var(--muted);">(' + escapeHtml(info.dso) + ')</span> &bull; ' +
        '<span style="color:var(--red-text); font-weight:600;">' + lockLbl + ': ' + escapeHtml(info.afname_pct) + '</span> &bull; ' +
        '<span style="color:var(--amber-text); font-weight:600;">' + opwLbl + ': ' + escapeHtml(info.opwek_pct) + '</span></div>' +
        '<div style="color:var(--muted); font-size:11.2px; margin-top:2px;">' + escapeHtml(detail) + '</div>';
      const cpBtn = document.getElementById('prov-copy-btn');
      if (cpBtn) cpBtn.setAttribute('data-copy-key', provName);
      if (changed && !bootHydrating) {
        animateContentSwap(hud, 'prov-hud');
      }
    }

    function selectProvinceOnMap(provName, opts = {}) {
      const info = PROV_TEL[provName];
      if (!info) return null;
      selectedProv = provName;
      showProvinceHud(provName);

      document.querySelectorAll('#start-nl-map [data-prov]').forEach(p => {
        const isMatch = p.getAttribute('data-prov') === provName;
        p.classList.toggle('prov-discovery-pulse', isMatch);
        p.setAttribute('tabindex', isMatch ? '0' : '-1');
      });

      const cent = PROV_CENTROIDS[provName];
      if (Array.isArray(cent) && cent.length === 2) {
        updateCoordHudFromSvg(cent[0], cent[1]);
      }

      if (delightCtrl) {
        const ringCol = info.afname_pct === '100.0%' ? '#dc2626' : (info.is_enexis ? '#2563eb' : '#d97706');
        delightCtrl.syncFaviconAndTitle(ringCol, provName + ' (' + info.dso + ') \u2014 NL Grid Congestion Portal (v2.2)');
      }
      syncUrlQuery();

      if (!opts.silent && !bootHydrating) {
        showRichToast({
          title: provName + ' (' + info.dso + ')',
          detail: 'Afname ' + info.afname_pct + ' \u2022 Opwek ' + info.opwek_pct,
          swatchColor: info.is_enexis ? '#3b82f6' : '#f59e0b',
          badge: info.is_enexis ? 'ENEXIS' : 'DSO'
        });
      }
      return info;
    }

    function openProvinceTarget(provName) {
      const info = PROV_TEL[provName];
      if (!info) return;
      selectProvinceOnMap(provName, { silent: true });
      if (typeof window !== 'undefined' && window.__HEADLESS_TEST__ === true) return;
      const rawTarget = info.is_enexis
        ? ('../index.html?prov=' + encodeURIComponent(provName))
        : 'energy_market_nl.html';
      if (typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(curTheme, curLang);
      }
      const nextHref = (typeof window !== 'undefined' && typeof window.__enexisDecorateHref === 'function')
        ? window.__enexisDecorateHref(rawTarget, curTheme, curLang)
        : rawTarget;
      window.location.href = nextHref;
    }

    // D-02, D-05, D-20 & D-28: Live Module Filter, Stagger Cascade & Zero-Dead-End Empty State
    function applyModuleFilters(opts = {}) {
      const q = String(modQuery || '').trim().toLowerCase();
      const bentoEl = document.getElementById('modules-bento-grid');
      if (bentoEl) {
        bentoEl.classList.toggle('is-filtered', activeModCat !== 'ALL' || Boolean(q));
      }
      const cards = Array.from(document.querySelectorAll('#modules-bento-grid .module-launch-card'));
      const visibleCards = [];

      cards.forEach(card => {
        const modId = card.getAttribute('data-mod-id') || '';
        const cat = card.getAttribute('data-mod-cat') || 'ALL';
        const modMeta = MODULES_LIST.find(m => m.id === modId);
        const hay = (
          (modMeta ? modMeta.title + ' ' + modMeta.badge + ' ' + modMeta.cat : '') +
          ' ' + (card.textContent || '')
        ).toLowerCase();

        const catOk = activeModCat === 'ALL' || cat === activeModCat;
        const qOk = !q || hay.includes(q);
        const show = catOk && qOk;
        card.classList.toggle('hidden', !show);
        if (show) visibleCards.push(card);
      });

      ['ALL', 'GIS', 'DATA', 'GOV'].forEach(c => {
        const btn = document.getElementById('modcat-' + c);
        if (btn) {
          const isAct = c === activeModCat;
          btn.classList.toggle('active', isAct);
          btn.setAttribute('tabindex', isAct ? '0' : '-1');
        }
      });
      syncFlipGlider('start-mod-cats', Boolean(opts.immediate));

      const countBadge = document.getElementById('module-count-badge');
      if (countBadge) {
        countBadge.textContent = curLang === 'nl'
          ? ('Toont ' + visibleCards.length + ' van ' + MODULES_LIST.length + ' modules')
          : ('Showing ' + visibleCards.length + ' of ' + MODULES_LIST.length + ' modules');
      }

      const emptyWrap = document.getElementById('start-empty-wrap');
      if (emptyWrap) {
        if (visibleCards.length === 0) {
          const lbl = modQuery ? ('"' + escapeHtml(modQuery) + '"') : activeModCat;
          emptyWrap.innerHTML =
            '<div class="empty-state-card">' +
              '<div class="font-bold text-sm mb-1">' + (curLang === 'nl' ? 'Geen modules gevonden voor ' : '0 modules match ') + lbl + '</div>' +
              '<p class="text-xs text-muted mb-3">' +
                (curLang === 'nl'
                  ? 'Wis het zoekfilter of herstel alle 10 interactieve suite-modules met \u00e9\u00e9n klik.'
                  : 'All 10 interactive modules remain intact. Reset active category and keyword filters to restore the full launchpad.') +
              '</p>' +
              '<button type="button" class="btn-chip active" data-action="reset-active-filters">' +
                (curLang === 'nl' ? 'Herstel Alle Filters' : 'Reset All Filters') +
              '</button>' +
            '</div>';
          emptyWrap.classList.remove('hidden');
          const ec = emptyWrap.querySelector('.empty-state-card');
          if (ec) M.animate(ec, { opacity: [0, 1], y: [12, 0], scale: [0.97, 1] }, { ...SPRING_DEFAULT, scope: 'empty' });
        } else {
          emptyWrap.classList.add('hidden');
          emptyWrap.innerHTML = '';
          if (!bootHydrating && !opts.skipCascade) {
            cascadeReveal(visibleCards, 'mod-filter');
          }
        }
      }

      syncUrlQuery();
      return visibleCards.length;
    }

    function resetAllFilters(silent = false) {
      activeModCat = 'ALL';
      modQuery = '';
      const fInp = document.getElementById('module-filter-search');
      if (fInp) fInp.value = '';
      const gInp = document.getElementById('global-quick-search');
      if (gInp) gInp.value = '';
      closeOmniboxPopover();
      applyModuleFilters({ immediate: silent });
      if (!silent) {
        showRichToast({
          title: curLang === 'nl' ? 'Filters Hersteld' : 'Filters Reset',
          detail: 'Showing all 10 interactive suite modules',
          swatchColor: '#10b981',
          badge: 'RESET'
        });
      }
    }

    function renderOperatorsList(immediate = false) {
      const container = document.getElementById('dso-rows-container');
      if (!container) return [];
      const dict = START_I18N[curLang] || START_I18N['en-nl'];
      const copyLbl = dict.btnCopy || 'Copy';
      const items = OPERATORS_LIST.map((op, origIdx) => ({ op, origIdx }));
      if (activeOpSort === 'afname') {
        items.sort((a, b) => (b.op.afname_lock_pct - a.op.afname_lock_pct) || (a.origIdx - b.origIdx));
      } else if (activeOpSort === 'opwek') {
        items.sort((a, b) => (b.op.opwek_lock_pct - a.op.opwek_lock_pct) || (a.origIdx - b.origIdx));
      } else if (activeOpSort === 'conn') {
        items.sort((a, b) => (b.op.connections_m - a.op.connections_m) || (a.origIdx - b.origIdx));
      }

      container.innerHTML = items.map(({ op, origIdx }) => {
        const isFocus = origIdx === focusedOpIdx;
        const connStr = op.connections_m > 0
          ? (op.connections_m >= 1.0 ? op.connections_m.toFixed(2) + 'M conn.' : Math.round(op.connections_m * 1000) + 'k conn.')
          : '271 HV areas';
        const afCol = op.afname_lock_pct === 0 ? 'var(--emerald)' : (op.id === 'OP-ENEXIS' ? 'var(--blue)' : 'var(--red)');
        const txtCol = op.afname_lock_pct === 0
          ? 'var(--emerald-text)'
          : (op.id === 'OP-ENEXIS' ? 'var(--blue-text)' : (op.afname_lock_pct >= 90 ? 'var(--red-text)' : 'var(--fg-soft)'));
        return (
          '<div class="dso-row' + (isFocus ? ' is-focus' : '') + '" data-action="focus-operator" data-op-idx="' + origIdx + '" tabindex="0" role="button">' +
            '<div class="flex justify-between items-center gap-1">' +
              '<strong>' + escapeHtml(op.name) + ' <span style="font-weight:500; color:var(--muted);">(' + escapeHtml(op.region) + ' &mdash; ' + escapeHtml(connStr) + ')</span></strong>' +
              '<span class="flex items-center gap-1">' +
                '<span class="mono" style="color:' + txtCol + '; font-weight:700;">' + op.afname_lock_pct.toFixed(1) + '% A &bull; ' + op.opwek_lock_pct.toFixed(1) + '% O</span>' +
                '<button type="button" class="copy-chip" data-copy-kind="operator" data-copy-key="' + origIdx + '" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">' + escapeHtml(copyLbl) + '</button>' +
              '</span>' +
            '</div>' +
            '<div class="dso-dual-track">' +
              '<div class="dso-bar"><div class="dso-bar-fill" style="width:' + op.afname_lock_pct + '%; background:' + afCol + ';"></div></div>' +
              '<div class="dso-bar"><div class="dso-bar-fill" style="width:' + op.opwek_lock_pct + '%; background:var(--amber);"></div></div>' +
            '</div>' +
          '</div>'
        );
      }).join('');

      ['default', 'afname', 'opwek', 'conn'].forEach(mode => {
        const b = document.getElementById('opsort-' + mode);
        if (b) {
          const isAct = mode === activeOpSort;
          b.classList.toggle('active', isAct);
          b.setAttribute('aria-pressed', isAct ? 'true' : 'false');
        }
      });
      syncFlipGlider('start-op-sort', Boolean(immediate));
      if (!immediate && !bootHydrating) {
        M.animate('#dso-rows-container .dso-row', { opacity: [0.45, 1], x: [-8, 0] }, { ...SPRING_SNAPPY, delay: M.stagger(0.025), scope: 'op-sort' });
        M.animate('#dso-rows-container .dso-bar-fill', { scaleX: [0.25, 1] }, { ...SPRING_DEFAULT, delay: M.stagger(0.02), scope: 'op-bars' });
      }
      return items.map(x => x.op.name);
    }

    function focusOperator(opIdx, silent = false) {
      const idx = Math.max(0, Math.min(OPERATORS_LIST.length - 1, Number(opIdx) || 0));
      focusedOpIdx = idx;
      const op = OPERATORS_LIST[idx];
      renderOperatorsList(true);
      const provSet = new Set(Array.isArray(op.provinces) ? op.provinces : []);
      document.querySelectorAll('#start-nl-map [data-prov]').forEach(p => {
        const pn = p.getAttribute('data-prov');
        p.classList.toggle('s-op-highlight', provSet.has(pn));
      });
      if (op.provinces && op.provinces.length > 0 && op.provinces.length < 12) {
        selectProvinceOnMap(op.provinces[0], { silent: true });
      }
      if (!silent && !bootHydrating) {
        showRichToast({
          title: op.name + ' (' + op.afname_lock_pct.toFixed(1) + '% A / ' + op.opwek_lock_pct.toFixed(1) + '% O)',
          detail: op.notes,
          swatchColor: op.id === 'OP-ENEXIS' ? '#3b82f6' : (op.afname_lock_pct === 0 ? '#10b981' : '#dc2626'),
          badge: 'OPERATOR'
        });
      }
      return op;
    }

    function sortOperators(mode = 'default') {
      const valid = ['default', 'afname', 'opwek', 'conn'];
      activeOpSort = valid.includes(mode) ? mode : 'default';
      return renderOperatorsList(false);
    }

    function applyLang(langMode, silent = false) {
      const next = LANG_MODES.includes(langMode) ? langMode : 'en-nl';
      curLang = next;
      document.documentElement.setAttribute('lang', next === 'nl' ? 'nl' : 'en');
      document.documentElement.setAttribute('data-lang-mode', next);
      LANG_MODES.forEach(m => {
        const b = document.getElementById('start-lang-' + m);
        if (b) {
          const act = m === next;
          b.classList.toggle('active', act);
          b.setAttribute('aria-pressed', act ? 'true' : 'false');
          b.setAttribute('tabindex', act ? '0' : '-1');
        }
      });
      const dict = START_I18N[next] || START_I18N['en-nl'];
      document.querySelectorAll('[data-i18n]').forEach(el => {
        const k = el.getAttribute('data-i18n');
        if (k && Object.prototype.hasOwnProperty.call(dict, k)) el.textContent = dict[k];
      });
      document.querySelectorAll('[data-i18n-html]').forEach(el => {
        const k = el.getAttribute('data-i18n-html');
        if (k && Object.prototype.hasOwnProperty.call(dict, k)) el.innerHTML = dict[k];
      });
      document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
        const k = el.getAttribute('data-i18n-placeholder');
        if (k && Object.prototype.hasOwnProperty.call(dict, k)) el.setAttribute('placeholder', dict[k]);
      });
      const dBtn = document.getElementById('start-diag-switch');
      if (dBtn && delightCtrl) {
        dBtn.textContent = formatDiagLabel(delightCtrl.getDiagnosticMode());
      }
      showProvinceHud(selectedProv);
      renderOperatorsList(true);
      applyModuleFilters({ immediate: true, skipCascade: true });
      try { localStorage.setItem('enexis_lang_mode', next); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(curTheme, next);
      }
      syncUrlQuery();

      if (!silent && !bootHydrating) {
        showRichToast({
          title: 'Language: ' + next.toUpperCase(),
          detail: next === 'nl' ? 'Volledig Nederlands actief' : (next === 'en' ? 'International English active' : 'Bilingual EN+NL nomenclature active'),
          swatchColor: '#3b82f6',
          badge: 'LANG'
        });
      }
      return next;
    }

    function cycleLang() {
      const order = ['en-nl', 'nl', 'en'];
      return applyLang(order[(order.indexOf(curLang) + 1) % order.length], false);
    }

    // D-16: Fisher-Yates Non-Repeating Surprise Discovery
    function runSurpriseDiscovery(scope = 'provinces') {
      if (scope === 'modules') {
        const idx = modBag.next();
        const mod = MODULES_LIST[idx];
        if (!mod) return null;
        if (activeModCat !== 'ALL' || modQuery) resetAllFilters(true);
        document.querySelectorAll('.module-launch-card').forEach(c => c.classList.remove('card-discovery-pulse'));
        const card = document.getElementById('card-' + mod.id);
        if (card) {
          card.classList.add('card-discovery-pulse');
          if (typeof card.scrollIntoView === 'function') card.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'nearest' });
        }
        return { scope: 'modules', item: mod, visitedInCycle: modBag.visitedInCurrentCycle(), cycle: modBag.cycle };
      }

      const idx = provBag.next();
      const provName = PROVINCE_NAMES[idx];
      const info = selectProvinceOnMap(provName, { silent: true });
      const sBtn = document.getElementById('surprise-me-btn');
      if (sBtn) triggerConfirmPop(sBtn);
      showRichToast({
        title: 'Surprise Province (' + provBag.visitedInCurrentCycle() + '/12): ' + provName,
        detail: info ? (info.dso + ' \u2022 Afname ' + info.afname_pct + ' \u2022 Opwek ' + info.opwek_pct) : '',
        swatchColor: info && info.is_enexis ? '#3b82f6' : '#f59e0b',
        badge: 'RANDOM'
      });
      return { scope: 'provinces', province: provName, info, visitedInCycle: provBag.visitedInCurrentCycle(), cycle: provBag.cycle };
    }

    // D-22 & D-23: Power-User Modifier-Click Copy Builder
    function buildPowerCopy(kind, key, e) {
      const isAlt = Boolean(e && e.altKey);
      const isShift = Boolean(e && e.shiftKey);

      if (kind === 'province') {
        const pName = key && PROV_TEL[key] ? key : selectedProv;
        const info = PROV_TEL[pName];
        if (!info) return null;
        const rec = { province: pName, ...info };
        if (isAlt) {
          return { fmt: 'JSON Record', title: pName, swatch: '#8b5cf6', text: JSON.stringify(rec, null, 2) };
        }
        if (isShift) {
          return {
            fmt: 'Markdown Row',
            title: pName,
            swatch: '#3b82f6',
            text: '| **' + pName + '** | ' + info.dso + ' | ' + info.afname_pct + ' | ' + info.opwek_pct + ' |'
          };
        }
        return {
          fmt: 'Summary',
          title: pName,
          swatch: '#10b981',
          text: pName + ' (' + info.dso + '): Afname lock ' + info.afname_pct + ', Opwek lock ' + info.opwek_pct
        };
      }

      if (kind === 'operator') {
        const op = OPERATORS_LIST[Number(key)] || OPERATORS_LIST[0];
        if (!op) return null;
        if (isAlt) {
          return { fmt: 'JSON Record', title: op.name, swatch: '#8b5cf6', text: JSON.stringify(op, null, 2) };
        }
        if (isShift) {
          return {
            fmt: 'Markdown Row',
            title: op.name,
            swatch: '#3b82f6',
            text: '| **' + op.name + '** | ' + op.region + ' | ' + op.afname_lock_pct + '% Afname | ' + op.opwek_lock_pct + '% Opwek |'
          };
        }
        return {
          fmt: 'Summary',
          title: op.name,
          swatch: '#10b981',
          text: op.name + ' (' + op.region + '): ' + op.afname_lock_pct + '% Afname, ' + op.opwek_lock_pct + '% Opwek'
        };
      }

      if (kind === 'module') {
        const mod = MODULES_LIST.find(m => m.id === key) || MODULES_LIST[0];
        if (!mod) return null;
        if (isAlt) {
          return { fmt: 'JSON Record', title: mod.title, swatch: '#8b5cf6', text: JSON.stringify(mod, null, 2) };
        }
        if (isShift) {
          return {
            fmt: 'Markdown Link',
            title: mod.title,
            swatch: '#3b82f6',
            text: '- **[Module ' + mod.num + ': ' + mod.title + '](' + mod.href + ')** (' + mod.badge + ')'
          };
        }
        return {
          fmt: 'Summary',
          title: mod.title,
          swatch: '#10b981',
          text: 'Module ' + mod.num + ' \u2014 ' + mod.title + ' (' + mod.badge + ') -> ' + mod.href
        };
      }
      return null;
    }

    // D-24: 6-Format Live Export Generator (JSON, CSV, Markdown, CSS/W3C Tokens, SVG, HTML)
    function generateExportPayload(fmt = 'json', scope = 'active') {
      const f = String(fmt || 'json').toLowerCase();
      const isAll = scope === 'all';
      const provRows = PROVINCE_NAMES.map(name => ({
        province: name,
        dso: PROV_TEL[name].dso,
        is_enexis: PROV_TEL[name].is_enexis,
        afname_lock_pct: PROV_TEL[name].afname_pct,
        opwek_lock_pct: PROV_TEL[name].opwek_pct,
        summary: PROV_TEL[name].detail_en
      }));
      const activeProvRows = isAll ? provRows : provRows.filter(r => r.province === selectedProv);
      const visibleMods = MODULES_LIST.filter(m => {
        const el = document.getElementById('card-' + m.id);
        return isAll || !el || !el.classList.contains('hidden');
      });

      if (f === 'csv') {
        const csvText = rowsToCSV(isAll ? provRows : (visibleMods.length < MODULES_LIST.length ? visibleMods : provRows));
        return { filename: 'nl_grid_portal_' + scope + '.csv', mime: 'text/csv;charset=utf-8', content: csvText };
      }

      if (f === 'md') {
        const mdLines = [
          '# Netherlands & Enexis Grid Congestion Starting Portal Export (' + scope.toUpperCase() + ')',
          '',
          '- **Unverified PC6 Demand Snapshot:** 93.96% (434,989 / 462,940 postcodes)',
          '- **Unverified PC6 Feed-In Snapshot:** 72.14% (333,960 PC6; 47.30% Double-Locked TSO + DSO)',
          '- **Enexis 2026 Afname Deficit:** 1,252.6 MW across 119 HS/MS records (596,385 MWh flex need)',
          '- **Selected Province:** ' + selectedProv + ' (' + PROV_TEL[selectedProv].dso + ')',
          '',
          '## Provincial Scarcity Register',
          '',
          '| Province | Regional DSO | Afname Lock | Opwek Lock |',
          '| :--- | :--- | :---: | :---: |',
          ...(isAll ? provRows : activeProvRows).map(r => '| **' + r.province + '** | ' + r.dso + ' | ' + r.afname_lock_pct + ' | ' + r.opwek_lock_pct + ' |'),
          '',
          '## Interactive Workbench Modules (' + visibleMods.length + ')',
          '',
          ...visibleMods.map(m => '- **[' + m.num + '] ' + m.title + '** (`' + m.cat + '` \u2022 ' + m.badge + ') \u2192 `' + m.href + '`')
        ];
        return { filename: 'nl_grid_portal_' + scope + '.md', mime: 'text/markdown;charset=utf-8', content: mdLines.join('\n') };
      }

      if (f === 'css') {
        const th = STUDIO_THEMES.find(t => t.id === curTheme) || STUDIO_THEMES[0];
        const cssTokens = [
          '/* NL & Enexis Grid Research Suite v2.2 — Active Studio Design Tokens (' + th.id + ') */',
          ':root[data-studio-theme="' + th.id + '"] {',
          '  --studio-theme-id: "' + th.id + '";',
          '  --studio-mode: "' + th.mode + '";',
          '  --studio-bg: ' + th.bg + ';',
          '  --studio-accent: ' + th.swatch + ';',
          '  /* Unverified historical postcode snapshot; not availability telemetry. */',
          '  --nl-pc6-demand-lock: 93.96%;',
          '  --nl-pc6-feedin-lock: 72.14%;',
          '  --nl-pc6-double-lock: 47.30%;',
          '}',
          '/* W3C Design Tokens JSON: ' + JSON.stringify({
            theme: { $value: th.id, $type: 'string' },
            accent: { $value: th.swatch, $type: 'color' },
            surface: { $value: th.bg, $type: 'color' }
          }) + ' */'
        ].join('\n');
        return { filename: 'nl_grid_tokens_' + th.id + '.css', mime: 'text/css;charset=utf-8', content: cssTokens };
      }

      if (f === 'svg') {
        const mapSvg = document.getElementById('start-nl-map');
        const rawSvg = mapSvg ? mapSvg.outerHTML : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 475 545"></svg>';
        const xmlSvg = rawSvg.includes('xmlns=') ? rawSvg : rawSvg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
        return {
          filename: 'nl_12_provinces_scarcity_map.svg',
          mime: 'image/svg+xml;charset=utf-8',
          content: '<?xml version="1.0" encoding="UTF-8"?>\n' + xmlSvg
        };
      }

      if (f === 'html') {
        const rowsHtml = (isAll ? provRows : activeProvRows).map(r =>
          '<tr><td><strong>' + escapeHtml(r.province) + '</strong></td><td>' + escapeHtml(r.dso) + '</td><td>' + escapeHtml(r.afname_lock_pct) + '</td><td>' + escapeHtml(r.opwek_lock_pct) + '</td></tr>'
        ).join('');
        const docHtml = [
          '<!DOCTYPE html>',
          '<html lang="en"><head><meta charset="UTF-8"><title>NL Grid Congestion Portal Snapshot</title>',
          '<style>body{font-family:system-ui,sans-serif;max-width:920px;margin:32px auto;padding:0 20px;color:#0f172a;line-height:1.55}table{width:100%;border-collapse:collapse;margin-top:16px}th,td{border:1px solid #cbd5e1;padding:8px 10px;text-align:left;font-size:13px}th{background:#f1f5f9}</style>',
          '</head><body>',
          '<h1>Netherlands &amp; Enexis Grid Congestion Briefing (' + escapeHtml(scope.toUpperCase()) + ')</h1>',
          '<p>Unverified postcode snapshot; counts not reproduced. <strong>93.96%</strong> (434,989 PC6) Afname lock &bull; <strong>72.14%</strong> Opwek lock &bull; <strong>1,252.6 MW</strong> Enexis 2026 deficit.</p>',
          '<table><thead><tr><th>Province</th><th>Regional DSO</th><th>Afname Lock</th><th>Opwek Lock</th></tr></thead><tbody>' + rowsHtml + '</tbody></table>',
          '</body></html>'
        ].join('\n');
        return { filename: 'nl_grid_portal_report_' + scope + '.html', mime: 'text/html;charset=utf-8', content: docHtml };
      }

      const jsonObj = {
        suite: 'Netherlands & Enexis Grid Congestion Research Suite v2.2',
        page: 'start.html',
        scope,
        studio_theme: curTheme,
        lang_mode: curLang,
        selected_province: selectedProv,
        active_module_category: activeModCat,
        module_query: modQuery,
        national_census: {
          evidence_status: 'unverified_snapshot',
          evidence_note: 'Counts not reproduced. New or heavier connections above 3x80A; not household availability. Gross queue combines different directions and scopes; no physical net queue inferred.',
          pc6_total: 462940,
          pc6_afname_locked: 434989,
          pc6_opwek_locked: 333960,
          pc6_double_locked: 218981,
          afname_locked_pct: 93.96,
          opwek_locked_pct: 72.14,
          double_locked_pct: 47.30,
          tennet_only_pct: 32.61,
          dso_only_pct: 14.05,
          open_pct: 6.04,
          gross_queue_gw: 75.98
        },
        provinces: isAll ? provRows : activeProvRows,
        operators: OPERATORS_LIST,
        modules: visibleMods
      };
      return {
        filename: 'nl_grid_portal_' + scope + '.json',
        mime: 'application/json;charset=utf-8',
        content: JSON.stringify(jsonObj, null, 2)
      };
    }

    // D-26 & D-27: Non-Destructive Scenario Import with 1-Click Undo
    function applyImportedScenario(filename, rawText) {
      const prevSnapshot = {
        theme: curTheme,
        lang: curLang,
        prov: selectedProv,
        cat: activeModCat,
        q: modQuery
      };
      const restorePrev = () => {
        applyTheme(prevSnapshot.theme, true);
        applyLang(prevSnapshot.lang, true);
        selectProvinceOnMap(prevSnapshot.prov, { silent: true });
        activeModCat = prevSnapshot.cat;
        modQuery = prevSnapshot.q;
        const fInp = document.getElementById('module-filter-search');
        if (fInp) fInp.value = modQuery;
        applyModuleFilters({ immediate: true });
        if (delightCtrl) delightCtrl.clearWorkspaceDirty();
      };

      if (/\.csv$/i.test(filename)) {
        const lines = rawText.split(/\r?\n/).map(l => l.trim()).filter(Boolean);
        if (lines.length < 2) return { ok: false, error: 'CSV must include a header and at least 1 data row' };
        const firstCell = lines[1].split(',')[0].replace(/^"|"$/g, '').trim();
        if (PROV_TEL[firstCell]) {
          selectProvinceOnMap(firstCell, { silent: true });
          return { ok: true, detail: 'Selected province ' + firstCell + ' from CSV', undoAction: restorePrev };
        }
        modQuery = firstCell;
        const fInp = document.getElementById('module-filter-search');
        if (fInp) fInp.value = modQuery;
        applyModuleFilters();
        return { ok: true, detail: 'Applied module filter "' + firstCell + '" from CSV', undoAction: restorePrev };
      }

      const parsed = JSON.parse(rawText);
      if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
        return { ok: false, error: 'Scenario JSON root must be an object' };
      }
      if (parsed.studio_theme || parsed.theme) applyTheme(parsed.studio_theme || parsed.theme, true);
      if (parsed.lang_mode || parsed.lang) applyLang(parsed.lang_mode || parsed.lang, true);
      if (parsed.selected_province && PROV_TEL[parsed.selected_province]) {
        selectProvinceOnMap(parsed.selected_province, { silent: true });
      } else if (parsed.prov && PROV_TEL[parsed.prov]) {
        selectProvinceOnMap(parsed.prov, { silent: true });
      }
      if (parsed.active_module_category && ['ALL', 'GIS', 'DATA', 'GOV'].includes(parsed.active_module_category)) {
        activeModCat = parsed.active_module_category;
      } else if (parsed.cat && ['ALL', 'GIS', 'DATA', 'GOV'].includes(parsed.cat)) {
        activeModCat = parsed.cat;
      }
      if (typeof parsed.module_query === 'string' || typeof parsed.q === 'string') {
        modQuery = String(parsed.module_query ?? parsed.q);
        const fInp = document.getElementById('module-filter-search');
        if (fInp) fInp.value = modQuery;
      }
      applyModuleFilters({ immediate: true });
      return {
        ok: true,
        detail: 'Applied portal state (' + curTheme + ', ' + selectedProv + ')',
        undoAction: restorePrev
      };
    }

    // D-11: Global Omnibox Search Across 12 Provinces, 7 Operators & 9 Modules
    function searchOmnibox(q) {
      const results = [];
      PROVINCE_NAMES.forEach(pName => {
        const info = PROV_TEL[pName];
        if (pName.toLowerCase().includes(q) || info.dso.toLowerCase().includes(q)) {
          results.push({
            kind: 'province',
            key: pName,
            badge: info.is_enexis ? 'ENEXIS' : 'PROVINCE',
            badgeClass: info.is_enexis ? 'badge-blue' : 'badge-amber',
            title: pName,
            meta: info.dso + ' \u2022 ' + info.afname_pct + ' A'
          });
        }
      });
      OPERATORS_LIST.forEach((op, idx) => {
        if (op.name.toLowerCase().includes(q) || op.region.toLowerCase().includes(q) || op.notes.toLowerCase().includes(q)) {
          results.push({
            kind: 'operator',
            key: String(idx),
            badge: 'OPERATOR',
            badgeClass: 'badge-red',
            title: op.name,
            meta: op.afname_lock_pct + '% A / ' + op.opwek_lock_pct + '% O'
          });
        }
      });
      MODULES_LIST.forEach(mod => {
        if (mod.title.toLowerCase().includes(q) || mod.badge.toLowerCase().includes(q) || mod.cat.toLowerCase().includes(q)) {
          results.push({
            kind: 'module',
            key: mod.id,
            badge: 'MOD ' + mod.num,
            badgeClass: 'badge-emerald',
            title: mod.title,
            meta: mod.badge
          });
        }
      });
      return results;
    }

    function onOmniboxJump(kind, key) {
      if (kind === 'province') {
        selectProvinceOnMap(key, { silent: false });
        const mapCard = document.getElementById('start-nl-map');
        if (mapCard && typeof mapCard.scrollIntoView === 'function') {
          mapCard.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'nearest' });
        }
      } else if (kind === 'operator') {
        const sec = document.getElementById('national-pulse');
        if (sec && typeof sec.scrollIntoView === 'function') {
          sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
        }
        focusOperator(Number(key), false);
      } else if (kind === 'module') {
        if (activeModCat !== 'ALL' || modQuery) resetAllFilters(true);
        const card = document.getElementById('card-' + key);
        if (card) {
          document.querySelectorAll('.module-launch-card').forEach(c => c.classList.remove('card-discovery-pulse'));
          card.classList.add('card-discovery-pulse');
          if (typeof card.focus === 'function') card.focus();
          if (typeof card.scrollIntoView === 'function') {
            card.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'nearest' });
          }
        }
      }
    }

    // Instantiate Shared Standalone Delight Controller
    delightCtrl = createStandaloneDelightController({
      appName: 'Netherlands & Enexis Grid Congestion Starting Portal (v2.2)',
      themeBtnId: 'start-theme-btn',
      diagBtnId: 'start-diag-switch',
      getTheme: () => curTheme,
      setTheme: (id) => applyTheme(id, false),
      cycleTheme,
      getLang: () => curLang,
      setLang: (m) => applyLang(m, false),
      cycleLang,
      formatDiagLabel,
      getDatasetCounts: () => ({
        provinces: PROVINCE_NAMES.length,
        operators: OPERATORS_LIST.length,
        modules: MODULES_LIST.length,
        visible_modules: document.querySelectorAll('#modules-bento-grid .module-launch-card:not(.hidden)').length
      }),
      hasTransientFilters: () => activeModCat !== 'ALL' || Boolean(modQuery),
      onResetFilters: (silent) => resetAllFilters(silent),
      onSurpriseMe: () => runSurpriseDiscovery('provinces'),
      buildPowerCopy,
      generateExportPayload,
      applyImportedScenario,
      searchOmnibox,
      onOmniboxJump,
      onRovingActivate(nextEl) {
        const p = nextEl && nextEl.getAttribute ? nextEl.getAttribute('data-prov') : null;
        if (p) selectProvinceOnMap(p, { silent: true });
      },
      onCustomAction(action, actEl) {
        if (action === 'set-lang') {
          applyLang(actEl.getAttribute('data-lang'), false);
        } else if (action === 'open-prov') {
          openProvinceTarget(actEl.getAttribute('data-prov'));
        } else if (action === 'set-mod-cat') {
          activeModCat = actEl.getAttribute('data-cat') || 'ALL';
          applyModuleFilters();
        } else if (action === 'set-op-sort') {
          sortOperators(actEl.getAttribute('data-sort') || 'default');
        } else if (action === 'focus-operator') {
          focusOperator(Number(actEl.getAttribute('data-op-idx') || 0), false);
        }
      },
      onCustomShortcut(key, e) {
        if (/^[1-9]$/.test(key)) {
          e.preventDefault();
          const modId = 'mod' + key;
          onOmniboxJump('module', modId);
        } else if (key === '0') {
          e.preventDefault();
          onOmniboxJump('module', 'mod10');
        }
      }
    });

    delightCtrl.bindSharedInteractions();

    // Bind Map Hover, Focus & Live SVG Coordinate Tracking (D-36)
    const mapEl = document.getElementById('start-nl-map');
    if (mapEl) {
      mapEl.addEventListener('pointerover', (e) => {
        const p = e.target && e.target.getAttribute ? e.target.getAttribute('data-prov') : null;
        if (p) selectProvinceOnMap(p, { silent: true });
      });
      mapEl.addEventListener('focusin', (e) => {
        const p = e.target && e.target.getAttribute ? e.target.getAttribute('data-prov') : null;
        if (p) selectProvinceOnMap(p, { silent: true });
      });
      mapEl.addEventListener('pointermove', (e) => {
        const rect = mapEl.getBoundingClientRect();
        if (!rect.width || !rect.height) return;
        const svgX = ((e.clientX - rect.left) / rect.width) * 475;
        const svgY = ((e.clientY - rect.top) / rect.height) * 545;
        updateCoordHudFromSvg(svgX, svgY);
      }, { passive: true });
    }

    // Bind Module Keyword Filter Input & 0-Result Enter Shake (D-09, D-20)
    const modSearchInp = document.getElementById('module-filter-search');
    if (modSearchInp) {
      modSearchInp.addEventListener('input', (e) => {
        modQuery = e.target.value || '';
        applyModuleFilters();
      });
      modSearchInp.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
          const vis = applyModuleFilters({ skipCascade: true });
          if (vis === 0) triggerMicroShake(modSearchInp);
        }
      });
    }

    // Hydrate URL Query, window.name & Saved Preferences (D-18, D-31)
    try {
      const params = new URLSearchParams(window.location.search || '');
      const sharedPrefs = (typeof window !== 'undefined' && typeof window.__enexisReadPrefs === 'function')
        ? window.__enexisReadPrefs('academic-light', 'en-nl')
        : null;
      const savedTh = params.get('theme') || (sharedPrefs && sharedPrefs.theme) || localStorage.getItem('enexis_studio_theme') || 'academic-light';
      applyTheme(savedTh, true);
      const savedLg = params.get('lang') || (sharedPrefs && sharedPrefs.lang) || localStorage.getItem('enexis_lang_mode') || 'en-nl';
      applyLang(savedLg, true);
      if (sharedPrefs && (sharedPrefs.hasExplicitTheme || sharedPrefs.hasExplicitLang) && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(curTheme, curLang);
      }
      const qProv = params.get('prov');
      if (qProv && PROV_TEL[qProv]) selectProvinceOnMap(qProv, { silent: true });
      else selectProvinceOnMap('Noord-Brabant', { silent: true });
      const qCat = params.get('cat');
      if (qCat && ['ALL', 'GIS', 'DATA', 'GOV'].includes(qCat)) activeModCat = qCat;
      const qStr = params.get('q');
      if (qStr) {
        modQuery = qStr;
        if (modSearchInp) modSearchInp.value = qStr;
      }
      applyModuleFilters({ immediate: true, skipCascade: true });
    } catch (_) {}
    bootHydrating = false;

    // Choreograph Boot Entrance Cascade & Smooth Hero KPI Counters (D-02, D-05, D-10)
    syncAllFlipGliders(true);
    M.animate('.hero-quad-ribbon > span', { scaleX: [0, 1] }, { ...SPRING_DEFAULT, delay: M.stagger(0.055), scope: 'quad-ribbon' });
    M.animate('.live-census-pill, .hero-kicker, .hero-monumental-h1, .hero-lead-prose, .hero-cta-bar > a, .story-3d-pill', { opacity: [0.42, 1], y: [10, 0] }, { ...SPRING_SNAPPY, delay: M.stagger(0.028), scope: 'hero-intro' });
    M.animate('#s-ehv-lines line', { opacity: [0.28, 1] }, { duration: 0.48, type: 'tween', delay: M.stagger(0.045), scope: 'ehv-boot' });
    cascadeReveal('.hero-proof-cell, #modules-bento-grid .module-launch-card:not(.hidden)', 'boot');
    const p1 = document.getElementById('proof-num-1');
    const p2 = document.getElementById('proof-num-2');
    const p3 = document.getElementById('proof-num-3');
    const p4 = document.getElementById('proof-num-4');
    if (p1) { p1.dataset.numVal = '0'; animateCounter(p1, 93.96, v => v.toFixed(2) + '%'); }
    if (p2) { p2.dataset.numVal = '0'; animateCounter(p2, 1252.6, v => v.toLocaleString('en-US', { minimumFractionDigits: 1, maximumFractionDigits: 1 })); }
    if (p3) { p3.dataset.numVal = '0'; animateCounter(p3, 596385, v => Math.round(v).toLocaleString('en-US')); }
    if (p4) { p4.dataset.numVal = '0'; animateCounter(p4, -45.3, v => '\u2212' + Math.abs(v).toFixed(1)); }

    // D-30: Structured Developer Console API (window.StartPortalDev & window.AppDev)
    const devApi = Object.freeze({
      version: '2.2.0-delight50',
      help() {
        const cmds = [
          'StartPortalDev.stats()                      -> Live portal, province, filter & timer telemetry',
          'StartPortalDev.themes()                     -> List all 5 studio themes',
          'StartPortalDev.theme(id)                    -> Switch studio theme',
          'StartPortalDev.langs()                      -> List ["nl", "en", "en-nl"] language modes',
          'StartPortalDev.lang(mode)                   -> Switch language mode',
          'StartPortalDev.selectProvince(name)         -> Inspect any of the 12 Dutch provinces',
          'StartPortalDev.filterModules({ cat, q })    -> Filter the 10 interactive workbench cards',
          'StartPortalDev.export(fmt, scope)           -> Generate json|csv|md|css|svg|html payload',
          'StartPortalDev.random(scope)                -> Fisher-Yates discovery ("provinces" | "modules")',
          'StartPortalDev.diagnostic()                 -> Toggle contrast / wireframe inspection mode'
        ];
        return cmds.join('\n');
      },
      stats: () => ({
        theme: curTheme,
        langMode: curLang,
        diagnosticMode: delightCtrl.getDiagnosticMode(),
        selectedProvince: selectedProv,
        activeModuleCategory: activeModCat,
        moduleQuery: modQuery,
        operatorSort: activeOpSort,
        provinces: PROVINCE_NAMES.length,
        operators: OPERATORS_LIST.length,
        modules: MODULES_LIST.length,
        visibleModules: document.querySelectorAll('#modules-bento-grid .module-launch-card:not(.hidden)').length,
        canAnimate: canAnimate(),
        isFramerMotion: M.isFramerMotion,
        motionEngine: M.isFramerMotion ? ('framer-motion@' + M.version) : 'builtin-spring',
        motionDomEngine: M.engine,
        motionVersion: M.version,
        activeTimers: TimerRegistry.activeCount(),
        isDirty: delightCtrl.isDirty()
      }),
      themes: () => STUDIO_THEMES.map(t => ({ ...t })),
      theme: (id) => applyTheme(id, false),
      langs: () => [...LANG_MODES],
      lang: (mode) => applyLang(mode, false),
      selectProvince: (name) => selectProvinceOnMap(name, { silent: false }),
      sortOperators: (mode) => sortOperators(mode),
      focusOperator: (idx) => focusOperator(idx, false),
      filterModules({ cat, q } = {}) {
        if (cat && ['ALL', 'GIS', 'DATA', 'GOV'].includes(cat)) activeModCat = cat;
        if (typeof q === 'string') {
          modQuery = q;
          if (modSearchInp) modSearchInp.value = q;
        }
        return applyModuleFilters();
      },
      export: (fmt = 'json', scope = 'active') => generateExportPayload(fmt, scope),
      random: (scope = 'provinces') => runSurpriseDiscovery(scope),
      diagnostic: () => delightCtrl.toggleDiagnosticMode(false),
      _internals: Object.freeze({
        canAnimate,
        evalUnderdampedSpring,
        M,
        TimerRegistry,
        AsyncGuard,
        ShuffleBag,
        escapePriority: () => delightCtrl.handleEscapePriorityStack(null),
        importScenarioText: (name, txt) => delightCtrl.processImportedScenarioText(name, txt, AsyncGuard.next('file-import')),
        recordFault: (ctx, err) => delightCtrl.recordWorkspaceFault(ctx, err),
        recoverFault: () => delightCtrl.recoverWorkspaceFromFault(),
        handleMediaLoadError,
        PROV_TEL,
        OPERATORS_LIST,
        MODULES_LIST
      })
    });

    window.StartPortalDev = devApi;
    window.AppDev = devApi;
"""
)


def build_starting_page() -> Path:
    base_dir = Path(__file__).resolve().parent.parent
    stations_csv = base_dir / "data" / "enexis_hs_ms_stations_ip2026_matrix.csv"
    clusters_csv = base_dir / "data" / "enexis_grootverbruikers_industrial_clusters.csv"
    provinces_json = base_dir / "data" / "nl_provinces_pdok_cbs_2024.json"

    with stations_csv.open("r", encoding="utf-8") as f:
        st_rows = list(csv.DictReader(f))
    with clusters_csv.open("r", encoding="utf-8") as f:
        cl_rows = list(csv.DictReader(f))
    with provinces_json.open("r", encoding="utf-8") as f:
        prov_geo = json.load(f)["provinces"]

    enexis_paths: list[str] = []
    other_paths: list[str] = []
    prov_labels: list[str] = []
    prov_centroids: dict[str, list[float]] = {}

    # Curated mainland visual centroids (WGS84 lat, lon) so coastal/island provinces
    # (Friesland, Noord-Holland, Zeeland, Groningen) place labels squarely on mainland land
    mainland_label_wgs84: dict[str, tuple[float, float]] = {
        "Groningen": (53.23, 6.74),
        "Friesland": (53.08, 5.86),
        "Drenthe": (52.86, 6.62),
        "Overijssel": (52.44, 6.36),
        "Flevoland": (52.53, 5.56),
        "Gelderland": (52.08, 5.92),
        "Utrecht": (52.08, 5.18),
        "Noord-Holland": (52.58, 4.84),
        "Zuid-Holland": (52.00, 4.48),
        "Zeeland": (51.48, 3.84),
        "Noord-Brabant": (51.58, 5.08),
        "Limburg": (51.22, 5.92),
    }

    for pname, rings in prov_geo.items():
        path_d = _rings_to_path(rings)
        if pname in mainland_label_wgs84:
            cx, cy = _project(*mainland_label_wgs84[pname])
        else:
            all_pts = [_project(pt[1], pt[0]) for ring in rings for pt in ring]
            cx = round((min(pt[0] for pt in all_pts) + max(pt[0] for pt in all_pts)) / 2, 1)
            cy = round((min(pt[1] for pt in all_pts) + max(pt[1] for pt in all_pts)) / 2, 1)
        prov_centroids[pname] = [cx, cy]
        t_idx = "0" if pname == "Noord-Brabant" else "-1"
        if pname in ENEXIS_PROVINCES:
            enexis_paths.append(
                f'<path d="{path_d}" class="s-prov-enexis" tabindex="{t_idx}" role="link" data-roving-item '
                f'data-action="open-prov" data-prov="{pname}" aria-label="{pname} (Enexis)" />'
            )
            prov_labels.append(
                f'<text x="{cx}" y="{cy}" fill="var(--map-label)" stroke="var(--map-label-halo)" '
                f'stroke-width="2.6" paint-order="stroke" font-size="9.2" font-weight="700" '
                f'text-anchor="middle" pointer-events="none">{pname}</text>'
            )
        else:
            other_paths.append(
                f'<path d="{path_d}" class="s-prov-other" tabindex="{t_idx}" role="link" data-roving-item '
                f'data-action="open-prov" data-prov="{pname}" aria-label="{pname}" />'
            )
            prov_labels.append(
                f'<text x="{cx}" y="{cy}" fill="var(--fg-soft)" stroke="var(--map-label-halo)" '
                f'stroke-width="2.4" paint-order="stroke" font-size="8.2" font-weight="600" '
                f'text-anchor="middle" pointer-events="none" opacity="0.9">{pname}</text>'
            )

    st_coords: dict[str, tuple[float, float]] = {}
    station_dots: list[str] = []
    for r in st_rows:
        sx, sy = _project(float(r["lat_wgs84"]), float(r["lon_wgs84"]))
        st_coords[r["station_name"]] = (sx, sy)
        val = float(r["deficit_1st_yr_km_afname_mw"]) if r["first_year_km_afname"] == "2026" else 0.0
        col = "#dc2626" if val >= 20.0 else ("#d97706" if val > 0.0 else "#059669")
        rad = round(max(2.7, min(7.2, 2.7 + math.sqrt(val) * 0.45)), 1)
        station_dots.append(
            f'<circle cx="{sx}" cy="{sy}" r="{rad}" fill="{col}" fill-opacity="0.9" '
            f'stroke="var(--map-marker-stroke)" stroke-width="0.9" pointer-events="none" />'
        )

    cluster_diamonds: list[str] = []
    for c in cl_rows:
        cx, cy = _project(float(c["lat_wgs84"]), float(c["lon_wgs84"]))
        sz = 5.4
        cluster_diamonds.append(
            f'<rect x="{round(cx - sz / 2, 1)}" y="{round(cy - sz / 2, 1)}" width="{sz}" height="{sz}" '
            f'transform="rotate(45 {cx} {cy})" fill="var(--map-cluster-fill)" '
            f'stroke="var(--map-marker-stroke)" stroke-width="0.9" pointer-events="none" />'
        )

    # National TenneT 380 kV Backbone Ring (Enexis + Randstad/Flevoland/Zeeland EHV nodes)
    extra_ehv_nodes: dict[str, tuple[float, float]] = {
        "Borssele 380": _project(51.43, 3.72),
        "Krimpen 380": _project(51.92, 4.60),
        "Maasvlakte 380": _project(51.95, 4.03),
        "Wateringen 380": _project(52.02, 4.28),
        "Vijfhuizen 380": _project(52.36, 4.68),
        "Beverwijk 380": _project(52.48, 4.66),
        "Diemen 380": _project(52.34, 5.01),
        "Lelystad 380": _project(52.55, 5.53),
        "Dodewaard 380": _project(51.91, 5.66),
        "Doetinchem 380": _project(51.97, 6.26),
    }
    all_ehv_coords = {**st_coords, **extra_ehv_nodes}
    ehv_pairs = [
        ("Eemshaven Oost", "Meeden"),
        ("Meeden", "Vierverlaten 20"),
        ("Meeden", "Zwolle Hessenweg"),
        ("Zwolle Hessenweg", "Hengelo Weideweg"),
        ("Hengelo Weideweg", "Doetinchem 380"),
        ("Doetinchem 380", "Dodewaard 380"),
        ("Dodewaard 380", "Maasbracht"),
        ("Zwolle Hessenweg", "Lelystad 380"),
        ("Lelystad 380", "Diemen 380"),
        ("Diemen 380", "Beverwijk 380"),
        ("Beverwijk 380", "Vijfhuizen 380"),
        ("Vijfhuizen 380", "Wateringen 380"),
        ("Wateringen 380", "Maasvlakte 380"),
        ("Maasvlakte 380", "Krimpen 380"),
        ("Diemen 380", "Krimpen 380"),
        ("Krimpen 380", "Geertruidenberg"),
        ("Borssele 380", "Geertruidenberg"),
        ("Moerdijk", "Geertruidenberg"),
        ("Geertruidenberg", "Eindhoven Oost"),
        ("Eindhoven Oost", "Maasbracht"),
    ]
    ehv_lines = "\n".join(
        f'<line x1="{all_ehv_coords[a][0]}" y1="{all_ehv_coords[a][1]}" x2="{all_ehv_coords[b][0]}" y2="{all_ehv_coords[b][1]}" '
        f'stroke="var(--map-corridor)" stroke-width="1.35" stroke-dasharray="4,3" opacity="0.72" pointer-events="none" />'
        for a, b in ehv_pairs
        if a in all_ehv_coords and b in all_ehv_coords
    )
    # 50 km cartographic scale bar at 52.145 deg N (1 deg lat ~ 111.13 km -> 50 km ~ 79.0 SVG px)
    scale_bar_svg = (
        '<g id="s-map-carto" pointer-events="none" opacity="0.78">'
        '<text x="64" y="156" fill="var(--muted)" font-size="8" font-style="italic" letter-spacing="0.08em">NOORDZEE</text>'
        '<text x="244" y="198" fill="var(--muted)" font-size="7.5" font-style="italic">IJsselmeer</text>'
        '<line x1="28" y1="524" x2="107" y2="524" stroke="var(--fg-soft)" stroke-width="1.6" />'
        '<line x1="28" y1="520" x2="28" y2="528" stroke="var(--fg-soft)" stroke-width="1.6" />'
        '<line x1="107" y1="520" x2="107" y2="528" stroke="var(--fg-soft)" stroke-width="1.6" />'
        '<text x="67.5" y="517" fill="var(--fg-soft)" font-size="7.8" font-weight="600" text-anchor="middle">50 km</text>'
        '</g>'
    )

    i18n_json = json.dumps(START_I18N, ensure_ascii=False)
    prov_tel_json = json.dumps(PROVINCE_TELEMETRY, ensure_ascii=False)
    prov_cent_json = json.dumps(prov_centroids, ensure_ascii=False)
    ops_json = json.dumps(OPERATORS_CATALOG, ensure_ascii=False)
    mods_json = json.dumps(MODULES_CATALOG, ensure_ascii=False)
    modals_html = build_standalone_modals_html(
        START_SHORTCUT_CARDS_HTML,
        scope_active_label="Scope: Active Filtered Modules / Province",
        scope_all_label="Scope: Full 12-Province & 7-Operator Census",
    )

    html_out = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Netherlands &amp; Enexis Grid Congestion Portal — Interactive Atlas, DistFlow &amp; Primary Evidence (v2.2)</title>
  {HEAD_DELIGHT_TAGS_SUBPAGE}
  <style>{START_PAGE_CSS}\n{DELIGHT_CSS}\n{STANDALONE_EXTRA_DELIGHT_CSS}</style>
</head>
<body>
  <div id="scrollProgressBar" aria-hidden="true"></div>

  <!-- TOP ARCHITECTURAL NAVIGATION BAR -->
  <div class="topbar-shell">
    <div class="utility-bar" role="navigation" aria-label="Starting Portal Navigation, Search, Language, Theme &amp; Export Controls">
      <div class="topbar-brand">
        <span class="topbar-mark" aria-hidden="true">NL</span>
        <span data-i18n="navBrand">NL &amp; Enexis Grid Research</span>
        <span class="topbar-sub" data-i18n="navSub">&bull; Starting Portal (v2.2)</span>
      </div>

      <div class="start-nav-links">
        <a href="#national-pulse" data-i18n="navSec1">National Crisis</a>
        <a href="#launchpad" data-i18n="navSec2">Suite Modules</a>
        <a href="grid_congestion_3d.html" data-i18n="nav3d">3D Congestion Twin</a>
        <a href="#monographs" data-i18n="navSec3">Monographs &amp; Data</a>
        <a href="energy_market_nl.html" data-i18n="navMarketTop">EDSN &amp; Market</a>
        <a href="grid_congestion_nl.html" data-i18n="navCongestionTop">Congestion &amp; Top-5</a>
        <a href="powerup_drenthe.html">PowerUp Drenthe &apos;26</a>
        <a href="hackathon_winning_ideas.html">Winning Ideas (10)</a>
      </div>

      <div class="omnibox-wrap" style="max-width:250px;">
        <svg class="omnibox-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
          <circle cx="8.5" cy="8.5" r="5.5"></circle>
          <line x1="13" y1="13" x2="17.5" y2="17.5"></line>
        </svg>
        <label for="global-quick-search" class="sr-only">Quick Search Across 12 Provinces, 7 Operators &amp; 9 Modules</label>
        <input id="global-quick-search" type="text" class="omnibox-input" autocomplete="off"
               data-i18n-placeholder="searchPlaceholder" placeholder="Search provinces, operators, modules..." />
        <span class="omnibox-kbd"><kbd>/</kbd></span>
        <div id="omnibox-popover" class="omnibox-popover hidden" role="listbox" aria-label="Instant Search Results"></div>
      </div>

      <div class="utility-actions">
        <div class="lang-switch-group" role="group" aria-label="Language Mode">
          <button type="button" id="start-lang-nl" class="lang-btn" tabindex="-1" data-action="set-lang" data-lang="nl" aria-pressed="false" title="Volledig Nederlands (Shortcut: L)">NL</button>
          <button type="button" id="start-lang-en" class="lang-btn" tabindex="-1" data-action="set-lang" data-lang="en" aria-pressed="false" title="Full International English (Shortcut: L)">EN</button>
          <button type="button" id="start-lang-en-nl" class="lang-btn active" tabindex="0" data-action="set-lang" data-lang="en-nl" aria-pressed="true" title="English + Preserved Dutch Terms (Shortcut: L)">EN+NL</button>
        </div>

        <button type="button" id="surprise-me-btn" class="btn-chip" data-action="surprise-me"
                data-i18n="btnSurprise" title="Inspect a random unvisited Dutch province (Shortcut: R)">
          Random
        </button>

        <button type="button" id="export-studio-btn" class="btn-chip" data-action="open-export-studio"
                title="Export or import data in JSON, CSV, Markdown, CSS Tokens, SVG &amp; HTML (Shortcut: E)">
          <span id="export-sync-pulse" class="sync-pulse-dot hidden" aria-hidden="true"></span>
          <span data-i18n="btnExport">Export</span>
        </button>

        <button type="button" id="start-diag-switch" class="btn-chip" role="switch" aria-checked="false" data-action="toggle-diag" title="Toggle contrast / layout inspection (Shortcut: D)">
          Inspect: Off
        </button>

        <div class="theme-split-group">
          <button type="button" id="start-theme-btn" class="btn-chip" data-action="cycle-theme"
                  title="Short-click to cycle 5 themes • Hold 420ms for Theme Gallery (Shortcut: T)">
            <span class="ellipsis-guard" style="max-width:118px;">Editorial Daylight</span>
          </button>
          <button type="button" id="theme-picker-trigger" class="btn-chip" data-action="open-theme-picker"
                  aria-label="Open Studio Theme Visual Picker" title="Choose Appearance Theme">
            &#9662;
          </button>
        </div>

        <button type="button" id="shortcuts-btn" class="btn-chip" data-action="open-shortcuts"
                aria-label="Open Keyboard Shortcuts Cheat-Sheet" title="Keyboard Shortcuts (Shortcut: ?)">
          <kbd>?</kbd>
        </button>

        <a href="../index.html" id="nav-open-atlas-btn" class="btn-chip active" style="text-decoration:none;" data-i18n="navOpenAtlas">Open Full Atlas &rarr;</a>
      </div>
    </div>
  </div>

  <main class="start-container">
    <!-- ===================================================================
         FLAGSHIP HERO STAGE
         =================================================================== -->
    <section id="hero-launchpad" class="start-hero-stage" data-spotlight aria-label="Netherlands Grid Congestion Hero">
      <div class="hero-quad-ribbon" aria-hidden="true">
        <span style="width:47.30%; background:var(--red);"></span>
        <span style="width:32.61%; background:var(--blue);"></span>
        <span style="width:14.05%; background:var(--amber);"></span>
        <span style="width:6.04%; background:var(--emerald);"></span>
      </div>
      <div class="hero-blueprint-mesh" aria-hidden="true"></div>

      <div class="hero-stage-grid">
        <!-- LEFT COLUMN: MONUMENTAL EDITORIAL HEADLINE, LEAD & CTAs -->
        <div>
          <div class="live-census-pill">
            <span class="live-census-dot" aria-hidden="true"></span>
            <span data-i18n="liveBadge">Source review • snapshot limits apply</span>
          </div>

          <div class="hero-kicker" data-i18n="superKicker">All-Netherlands 7-Operator Evidence &amp; Five-Province Enexis Engineering Reference</div>

          <h1 class="hero-monumental-h1">
            <span data-i18n="heroTitleLine1">The Dutch Electricity Grid</span>
            <span class="accent-line" data-i18n="heroTitleAccent">At Physical Capacity.</span>
          </h1>

          <p class="hero-lead-prose"><span class="ui-en">Why is the grid full, and what can we do about it? Explore the Dutch electricity network, understand regional bottlenecks, and work through possible solutions.</span><span class="ui-nl">Waarom zit het stroomnet vol, en wat kunnen we eraan doen? Verken het Nederlandse elektriciteitsnet, bekijk regionale knelpunten en onderzoek mogelijke oplossingen.</span></p>

          <div class="hero-cta-bar">
            <a href="../index.html" id="start-cta-atlas" class="cta-primary-lg">
              <svg width="17" height="17" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true">
                <circle cx="10" cy="10" r="7.5" />
                <polygon points="8.2,11.8 9.2,7.8 13.2,6.8 11.8,10.8" fill="currentColor" stroke="none" />
              </svg>
              <span data-i18n="ctaPrimary">Enter Interactive GIS Atlas</span>
              <span aria-hidden="true">&rarr;</span>
            </a>

            <a href="grid_congestion_3d.html" id="start-cta-3d" class="cta-secondary-lg">
              <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
                <polygon points="10,2.5 17,6.5 17,13.5 10,17.5 3,13.5 3,6.5" />
                <line x1="10" y1="10" x2="10" y2="17.5" />
                <line x1="10" y1="10" x2="17" y2="6.5" />
                <line x1="10" y1="10" x2="3" y2="6.5" />
              </svg>
              <span data-i18n="cta3d">Launch 3D Congestion Twin</span>
            </a>

</div>
          <details class="reading-details hero-secondary-links">
            <summary><span class="ui-en">More tools &amp; guided chapters</span><span class="ui-nl">Meer tools &amp; begeleide hoofdstukken</span></summary>
            <div class="hero-cta-bar">
            <a href="../index.html?tab=tab-network" id="start-cta-solver" class="cta-secondary-lg">
              <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
                <path d="M2.5 10h3.2l2.1-4.8 4.2 9.6 2.3-4.8h3.2" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
              <span data-i18n="ctaSolver">Run AC DistFlow Simulator</span>
            </a>

            <a href="energy_market_nl.html" id="start-cta-market" class="cta-secondary-lg">
              <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
                <rect x="3" y="4" width="14" height="12" rx="2" />
                <line x1="7" y1="8" x2="13" y2="8" />
                <line x1="7" y1="12" x2="11" y2="12" />
              </svg>
              <span data-i18n="ctaMarket">NL Energy Market &amp; EDSN</span>
            </a>

            <a href="grid_congestion_nl.html" id="start-cta-congestion" class="cta-secondary-lg">
              <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
                <path d="M3 15V9m4.5 6V5m4.5 10v-4m4.5 4V3" stroke-linecap="round" />
              </svg>
              <span data-i18n="ctaCongestion">Congestion Economics &amp; Top-5</span>
            </a>

            <a href="congestion_scale_dashboard.html" id="start-cta-scale-bento" class="cta-secondary-lg">
              <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
                <rect x="2.5" y="3" width="6.5" height="6.5" rx="1.5" />
                <rect x="11" y="3" width="6.5" height="6.5" rx="1.5" />
                <rect x="2.5" y="11" width="15" height="6" rx="1.5" />
              </svg>
              <span>Cost &amp; Scale Bento (&euro;25B/yr)</span>
            </a>

            <a href="powerup_drenthe.html" id="start-cta-powerup" class="cta-secondary-lg">
              <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
                <path d="M11 2.5L4.5 11h5l-1 6.5L15.5 9h-5l.5-6.5z" stroke-linejoin="round" />
              </svg>
              <span>PowerUp Drenthe &apos;26 (5 Tracks)</span>
            </a>

            <a href="hackathon_winning_ideas.html" id="start-cta-winning-ideas" class="cta-secondary-lg">
              <svg width="15" height="15" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
                <polygon points="10,2 12.4,7.2 18,7.9 13.8,11.8 14.9,17.4 10,14.6 5.1,17.4 6.2,11.8 2,7.9 7.6,7.2" stroke-linejoin="round" />
              </svg>
              <span>10 Winning Hackathon Ideas</span>
            </a>
          </div>

          <div class="story-3d-strip" aria-label="Direct 3D Digital Twin Story Chapters">
            <span class="text-xs font-semibold text-muted" data-i18n="storyStripKicker">Interactive 3D Story Chapters (Direct Launch):</span>
            <a class="story-3d-pill" href="grid_congestion_3d.html?ch=ch1"><span class="mono font-bold">01</span> <span>N-1 Baseline</span></a>
            <a class="story-3d-pill" href="grid_congestion_3d.html?ch=ch2"><span class="mono font-bold">02</span> <span>13:00 Opwek Surge</span></a>
            <a class="story-3d-pill" href="grid_congestion_3d.html?ch=ch3"><span class="mono font-bold">03</span> <span>18:30 Afname Peak</span></a>
            <a class="story-3d-pill" href="grid_congestion_3d.html?ch=ch4"><span class="mono font-bold">04</span> <span>Spookcapaciteit</span></a>
            <a class="story-3d-pill" href="grid_congestion_3d.html?ch=ch5"><span class="mono font-bold">05</span> <span>Flex &amp; Relief</span></a>
          </div>

          </details>

          <details class="reading-details"><summary><span class="ui-en">National context &amp; data coverage</span><span class="ui-nl">Landelijke context &amp; databereik</span></summary>
          <div class="hero-proof-grid">
            <div class="hero-proof-cell">
              <div class="proof-cell-lbl" data-i18n="proof1Lbl">PC6 snapshot — unverified</div>
              <div class="proof-cell-num"><span id="proof-num-1" data-num-val="93.96">93.96%</span></div>
              <div class="proof-cell-sub" data-i18n="proof1Sub">Counts not reproduced; not a household availability measure</div>
            </div>
            <div class="hero-proof-cell">
              <div class="proof-cell-lbl" data-i18n="proof2Lbl">Enexis '26 Afname Deficit</div>
              <div class="proof-cell-num"><span id="proof-num-2" data-num-val="1252.6">1,252.6</span> <span style="font-size:14px; font-weight:500; color:var(--muted);">MW</span></div>
              <div class="proof-cell-sub" data-i18n="proof2Sub">119 HS/MS records &bull; 2,852.8 MW by 2035</div>
            </div>
            <div class="hero-proof-cell">
              <div class="proof-cell-lbl" data-i18n="proof3Lbl">2026 Flexibility Need</div>
              <div class="proof-cell-num"><span id="proof-num-3" data-num-val="596385">596,385</span> <span style="font-size:14px; font-weight:500; color:var(--muted);">MWh</span></div>
              <div class="proof-cell-sub" data-i18n="proof3Sub">586.2 GWh Afname + 10.2 GWh Opwek (B10.6)</div>
            </div>
            <div class="hero-proof-cell">
              <div class="proof-cell-lbl" data-i18n="proof4Lbl">Synthetic DistFlow peak change</div>
              <div class="proof-cell-num"><span id="proof-num-4" data-num-val="-45.3">&minus;45.3</span> <span style="font-size:14px; font-weight:500; color:var(--muted);">pp</span></div>
              <div class="proof-cell-sub" data-i18n="proof4Sub">112.8% → 67.5% under authored inputs; not a field result</div>
            </div>
          </div>
          <p class="hero-lead-prose" data-i18n-html="heroLeadHtml">
            Explore reconciled Enexis planning data, source-linked studies and illustrative grid models. Historical postcode percentages are unverified snapshots. No net physical national queue has been established.
          </p></details>
        </div>

        <!-- RIGHT COLUMN: INTERACTIVE 12-PROVINCE KADASTER/CBS HERO MAP -->
        <aside class="hero-map-card" aria-label="Interactive 12-Province Netherlands Congestion Preview Map">
          <div class="flex flex-wrap items-center justify-between gap-1">
            <span class="section-kicker-lg" style="margin-bottom:0;" data-i18n="mapCardKicker">Interactive 12-Province Scarcity Map &bull; Click Any Province</span>
            <span id="start-coord-hud" class="coord-telemetry-pill" title="Live WGS84 &amp; Amersfoort RD New (EPSG:28992) coordinates">51.58&deg;N, 5.08&deg;E &bull; RD (134000, 399000)</span>
          </div>

          <div class="hero-svg-stage">
            <svg id="start-nl-map" class="hero-nl-svg" viewBox="0 0 475 545" data-roving-group="provinces" role="img" aria-label="Official Kadaster and CBS 12-province map of the Netherlands showing all 119 Enexis HS/MS substations, 20 industrial clusters, and TenneT 380 kV corridors">
              <g id="s-other-provs">{"".join(other_paths)}</g>
              <g id="s-enexis-provs">{"".join(enexis_paths)}</g>
              <g id="s-ehv-lines">{ehv_lines}</g>
              <g id="s-station-dots">{"".join(station_dots)}</g>
              <g id="s-cluster-diamonds">{"".join(cluster_diamonds)}</g>
              {scale_bar_svg}
              <g id="s-prov-labels">{"".join(prov_labels)}</g>
            </svg>
          </div>

          <div id="start-map-hud" class="hero-map-hud">
            <div class="flex items-center justify-between gap-2">
              <div class="text-muted" id="start-map-hud-text" data-i18n="mapHudDefault">Hover or select any Dutch province to inspect operator &amp; congestion telemetry, or click to launch.</div>
              <button type="button" id="prov-copy-btn" class="copy-chip" data-copy-kind="province" data-copy-key="Noord-Brabant"
                      data-i18n="btnCopy" title="Click: Copy Summary • Shift+Click: Markdown Row • Alt+Click: JSON Record">Copy</button>
            </div>
          </div>

          <div class="flex flex-wrap items-center justify-between gap-1" style="font-size:10.5px; color:var(--muted);">
            <span><i class="s-dot" style="background:var(--map-enexis-fill); border:1px solid var(--blue);"></i><span data-i18n="mapLegendEnexis">Enexis (5 Prov.)</span></span>
            <span><i class="s-dot" style="background:var(--map-non-enexis); border:1px solid var(--border-strong);"></i><span data-i18n="mapLegendOther">Liander / Stedin (7 Prov.)</span></span>
            <span><i class="s-dot" style="background:#dc2626;"></i>119 HS/MS</span>
            <span><i class="s-dot" style="background:var(--map-cluster-fill);"></i>20 Clusters</span>
            <span><span style="display:inline-block;width:12px;border-top:1.5px dashed var(--map-corridor);vertical-align:middle;margin-right:4px;"></span>380 kV Ring</span>
          </div>

          <div class="prov-pill-strip">
            <a class="prov-jump-pill" href="../index.html?prov=Noord-Brabant">Noord-Brabant (34) &rarr;</a>
            <a class="prov-jump-pill" href="../index.html?prov=Overijssel">Overijssel (31) &rarr;</a>
            <a class="prov-jump-pill" href="../index.html?prov=Limburg">Limburg (27) &rarr;</a>
            <a class="prov-jump-pill" href="../index.html?prov=Groningen">Groningen (15) &rarr;</a>
            <a class="prov-jump-pill" href="../index.html?prov=Drenthe">Drenthe (12) &rarr;</a>
          </div>
        </aside>
      </div>
    </section>

    <!-- ===================================================================
         SECTION 01: ALL-NETHERLANDS STRUCTURAL DIAGNOSIS & 7 OPERATORS
         =================================================================== -->
    <section id="national-pulse" class="section-block" data-scroll-reveal>
      <div class="section-head">
        <div class="section-kicker-lg" data-i18n="sec1Kicker">01 &bull; All-Netherlands Structural Diagnosis</div>
        <h2 class="section-h2" data-i18n="sec1Title">National transport scarcity: scope and uncertainty</h2>
        <p class="section-sub" data-i18n="sec1Sub">The stored PC6 snapshot has not been reproduced. NBNL maps indicate conditions for new or heavier connections above 3×80 A; red does not exclude every application.</p>
      </div>

      <div class="anatomy-grid">
        <!-- LEFT CARD: MULTI-TIER BOTTLENECK SCHEMATIC + 4-QUADRANT BAR -->
        <div class="s-card" data-spotlight>
          <div class="section-kicker-lg" data-i18n="quadKicker">Multi-Tier Power-Flow Bottleneck &amp; 4-Quadrant Lock</div>
          <h3 style="margin:0 0 12px 0; font-size:16px;" data-i18n="quadTitle">Stored categories by network level — unverified</h3>

          <div style="background:var(--subcard); border:1px solid var(--border); border-radius:9px; padding:10px; margin-bottom:14px;">
            <svg viewBox="0 0 460 116" style="display:block; width:100%; height:auto;" role="img" aria-label="Multi-tier power flow schematic from TenneT EHV backbone through Enexis HS/MS transformers and MS rings to 39,150 LV neighborhoods">
              <line x1="104" y1="38" x2="128" y2="38" stroke="var(--red)" stroke-width="2" class="s-flow-fwd" />
              <line x1="104" y1="54" x2="128" y2="54" stroke="var(--amber)" stroke-width="1.6" class="s-flow-rev" />
              <line x1="224" y1="38" x2="248" y2="38" stroke="var(--blue)" stroke-width="2" class="s-flow-fwd" />
              <line x1="224" y1="54" x2="248" y2="54" stroke="var(--amber)" stroke-width="1.6" class="s-flow-rev" />
              <line x1="344" y1="38" x2="366" y2="38" stroke="var(--emerald)" stroke-width="2" class="s-flow-fwd" />
              <line x1="344" y1="54" x2="366" y2="54" stroke="var(--amber)" stroke-width="1.6" class="s-flow-rev" />

              <rect x="6" y="10" width="98" height="72" rx="6" fill="var(--card)" stroke="var(--red)" stroke-width="1.2" />
              <text x="55" y="25" fill="var(--red-text)" font-size="8.5" font-weight="700" text-anchor="middle">TENNET EHV/HS</text>
              <text x="55" y="40" fill="var(--fg)" font-size="10.5" font-weight="700" text-anchor="middle">380 / 150 / 110 kV</text>
              <text x="55" y="54" fill="var(--muted)" font-size="8.5" text-anchor="middle">115/119 Fase 2 CM</text>
              <text x="55" y="69" fill="var(--fg-soft)" font-size="8" font-weight="600" text-anchor="middle">271 HV Pockets</text>

              <rect x="128" y="10" width="96" height="72" rx="6" fill="var(--card)" stroke="var(--blue)" stroke-width="1.3" />
              <text x="176" y="25" fill="var(--blue-text)" font-size="8.5" font-weight="700" text-anchor="middle">ENEXIS HS/MS</text>
              <text x="176" y="40" fill="var(--fg)" font-size="10.5" font-weight="700" text-anchor="middle">119 Rec (118 St.)</text>
              <text x="176" y="54" fill="var(--red-text)" font-size="8.5" font-weight="600" text-anchor="middle">1,252.6 MW (&apos;26)</text>
              <text x="176" y="69" fill="var(--muted)" font-size="8" text-anchor="middle">+1.3 GW Spitsstrook</text>

              <rect x="248" y="10" width="96" height="72" rx="6" fill="var(--card)" stroke="var(--amber)" stroke-width="1.2" />
              <text x="296" y="25" fill="var(--amber-text)" font-size="8.5" font-weight="700" text-anchor="middle">MS RINGS (N-1)</text>
              <text x="296" y="40" fill="var(--fg)" font-size="10.5" font-weight="700" text-anchor="middle">48,400 km 10/20kV</text>
              <text x="296" y="54" fill="var(--emerald-text)" font-size="8.5" font-weight="600" text-anchor="middle">112.8%&rarr;67.5% Opt</text>
              <text x="296" y="69" fill="var(--muted)" font-size="8" text-anchor="middle">18k GV &bull; GTO Hubs</text>

              <rect x="366" y="10" width="88" height="72" rx="6" fill="var(--card)" stroke="var(--emerald)" stroke-width="1.2" />
              <text x="410" y="25" fill="var(--emerald-text)" font-size="8.5" font-weight="700" text-anchor="middle">LS 0.4 kV &amp; PV</text>
              <text x="410" y="40" fill="var(--fg)" font-size="10.5" font-weight="700" text-anchor="middle">39,150 E-ruimtes</text>
              <text x="410" y="54" fill="var(--muted)" font-size="8.5" text-anchor="middle">1.24M PV Homes</text>
              <text x="410" y="69" fill="var(--fg-soft)" font-size="8" font-weight="600" text-anchor="middle">15.36 GW Opwek</text>

              <rect x="6" y="90" width="448" height="20" rx="4" fill="var(--card)" stroke="var(--border)" stroke-width="1" />
              <text x="230" y="103" fill="var(--fg-soft)" font-size="8.5" font-weight="600" text-anchor="middle">Indicative postcode snapshot &bull; Queue capacity is not simultaneous demand</text>
            </svg>
          </div>

          <div class="flex items-center justify-between" style="font-size:12px; margin-bottom:6px;">
            <strong data-i18n="quadLockLbl">PC6 snapshot; not live telemetry</strong>
            <span class="mono" style="color:var(--muted);" data-i18n="quadLockRight">72.14% feed-in — unverified</span>
          </div>
          <div class="s-lock-bar" role="img" aria-label="47.30% Double lock, 32.61% TenneT only, 14.05% DSO only, 6.04% Open">
            <span style="width:47.30%; background:var(--red);"></span>
            <span style="width:32.61%; background:var(--blue);"></span>
            <span style="width:14.05%; background:var(--amber);"></span>
            <span style="width:6.04%; background:var(--emerald);"></span>
          </div>
          <div class="s-lock-legend">
            <span data-i18n-html="quadQ1Html">47.30% both levels — unverified</span>
            <span data-i18n-html="quadQ2Html">32.61% TenneT — unverified</span>
            <span data-i18n-html="quadQ3Html">14.05% regional — unverified</span>
            <span data-i18n-html="quadQ4Html">6.04% other — unverified</span>
          </div>

          <p style="margin:14px 0 0 0; font-size:12.5px; color:var(--muted);" data-i18n-html="quadNoteHtml">
            Solar PV, e-boilers, EV hubs, and heat pumps deploy in <strong>6&ndash;24 months</strong>, whereas HV/MV expansions require <strong>~5 years</strong> and greenfield substations <strong>~10 years</strong> amid permitting, nitrogen, and technician bottlenecks (<em>maakbaarheidsgat</em>).
          </p>
        </div>

        <!-- RIGHT CARD: ALL 7 DUTCH OPERATORS SCARCITY MATRIX -->
        <div class="s-card" data-spotlight>
          <div class="flex flex-wrap items-center justify-between gap-2" style="margin-bottom:8px;">
            <div>
              <div class="section-kicker-lg" style="margin-bottom:2px;" data-i18n="dsoKicker">All 7 Dutch Electricity Network Operators</div>
              <h3 style="margin:0; font-size:16px;" data-i18n="dsoTitle">National Operator Scarcity Comparison (Afname A / Opwek O)</h3>
            </div>
            <div id="dso-sort-group" class="pill-group-flip" data-flip-group="start-op-sort" role="group" aria-label="Sort 7 Dutch Operators">
              <button type="button" id="opsort-default" class="btn-chip active" data-action="set-op-sort" data-sort="default" data-i18n="sortDefault" aria-pressed="true">Default</button>
              <button type="button" id="opsort-afname" class="btn-chip" data-action="set-op-sort" data-sort="afname" data-i18n="sortAfname" aria-pressed="false">Afname &darr;</button>
              <button type="button" id="opsort-opwek" class="btn-chip" data-action="set-op-sort" data-sort="opwek" data-i18n="sortOpwek" aria-pressed="false">Opwek &darr;</button>
              <button type="button" id="opsort-conn" class="btn-chip" data-action="set-op-sort" data-sort="conn" data-i18n="sortConn" aria-pressed="false">Connections &darr;</button>
            </div>
          </div>

          <div id="dso-rows-container" class="dso-rows"></div>

          <p style="margin:12px 0 0 0; font-size:12px; color:var(--muted);" data-i18n-html="dsoFootHtml">
            <strong>Westland Infra</strong> exhibits <strong>0.0% Afname</strong> congestion thanks to dense greenhouse gas-CHP (<em>WKK</em>) co-generation, yet faces <strong>87.7% Opwek</strong> export scarcity.
          </p>
        </div>
      </div>
    </section>

    <!-- ===================================================================
         SECTION 02: 9-MODULE INTERACTIVE WORKBENCH LAUNCHPAD
         =================================================================== -->
    <section id="launchpad" class="section-block" data-scroll-reveal>
      <div class="section-head">
        <div class="section-kicker-lg" data-i18n="sec2Kicker">02 &bull; Interactive Workbench Launchpad</div>
        <h2 class="section-h2" data-i18n="sec2Title">Jump Directly Into Any Module of the Suite</h2>
        <p class="section-sub" data-i18n="sec2Sub">Every card opens the exact interactive workspace view with your active theme and language preserved.</p>
      </div>

      <!-- D-05, D-20 & D-28: FLIP CATEGORY PILLS, LIVE MODULE FILTER & COUNT BADGE -->
      <div class="filter-toolbar">
        <div class="pill-group-flip" data-flip-group="start-mod-cats" role="group" aria-label="Filter Suite Modules by Domain">
          <button type="button" id="modcat-ALL" class="btn-chip active" tabindex="0" data-action="set-mod-cat" data-cat="ALL">All (10)</button>
          <button type="button" id="modcat-GIS" class="btn-chip" tabindex="-1" data-action="set-mod-cat" data-cat="GIS">GIS &amp; Physics (3)</button>
          <button type="button" id="modcat-DATA" class="btn-chip" tabindex="-1" data-action="set-mod-cat" data-cat="DATA">Data &amp; Solutions (3)</button>
          <button type="button" id="modcat-GOV" class="btn-chip" tabindex="-1" data-action="set-mod-cat" data-cat="GOV">Evidence, Market &amp; Top-5 (4)</button>
        </div>

        <div class="inline-filter-wrap">
          <label for="module-filter-search" class="sr-only">Filter 10 Interactive Modules</label>
          <input id="module-filter-search" type="text" class="inline-filter-input" autocomplete="off"
                 data-i18n-placeholder="modFilterPlaceholder" placeholder="Filter 10 modules by keyword..." />
          <span id="module-count-badge" class="badge badge-blue mono">Showing 10 of 10 modules</span>
        </div>
      </div>

      <div id="modules-bento-grid" class="modules-bento">
        <a href="../index.html?tab=tab-map" id="card-mod1" class="module-launch-card" data-mod-id="mod1" data-mod-cat="GIS" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">01</span><span class="flex items-center gap-1"><span class="module-count">119 stations &bull; 20 clusters</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod1" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod1Title">Provincial GIS Atlas &amp; Inspector</h3>
            <p class="module-desc" data-i18n="mod1Desc">Zoomable Kadaster/CBS vector map of all 119 HS/MS substation records, 20 industrial clusters, and TenneT 380 kV corridors.</p>
          </div>
          <span class="module-go">Open Module 01 &rarr;</span>
        </a>

        <a href="../index.html?tab=tab-network" id="card-mod2" class="module-launch-card" data-mod-id="mod2" data-mod-cat="GIS" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">02</span><span class="flex items-center gap-1"><span class="module-count">6 switches &bull; 10/20 kV</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod2" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod2Title">Network Hierarchy &amp; AC DistFlow</h3>
            <p class="module-desc" data-i18n="mod2Desc">Illustrative radial AC model with assumed loads and cable lengths; not a calibrated Zwolle network.</p>
          </div>
          <span class="module-go">Open Module 02 &rarr;</span>
        </a>

        <a href="../index.html?tab=tab-contributors" id="card-mod3" class="module-launch-card" data-mod-id="mod3" data-mod-cat="GIS" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">03</span><span class="flex items-center gap-1"><span class="module-count">+9,640 MW scenario</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod3" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod3Title">Demand Attribution &amp; 20 Clusters</h3>
            <p class="module-desc" data-i18n="mod3Desc">Twenty authored industrial scenarios, including the unvalidated +9,640 MW estimate, alongside separately reported station planning.</p>
          </div>
          <span class="module-go">Open Module 03 &rarr;</span>
        </a>

        <a href="../index.html?tab=tab-stations" id="card-mod4" class="module-launch-card" data-mod-id="mod4" data-mod-cat="DATA" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">04</span><span class="flex items-center gap-1"><span class="module-count">119 HS/MS records</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod4" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod4Title">119 HS/MS Substations Register</h3>
            <p class="module-desc" data-i18n="mod4Desc">Searchable station values from Enexis planning appendices, with separately assembled coordinates. Source parity is not location validation.</p>
          </div>
          <span class="module-go">Open Module 04 &rarr;</span>
        </a>

        <a href="../index.html?tab=tab-schema" id="card-mod5" class="module-launch-card" data-mod-id="mod5" data-mod-cat="DATA" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">05</span><span class="flex items-center gap-1"><span class="module-count">65 schema fields</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod5" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod5Title">65-Column Data Schema &amp; Lineage</h3>
            <p class="module-desc" data-i18n="mod5Desc">Formal column dictionary, units, nullability rules, and Gate 7 automated schema assertions across 4 primary datasets.</p>
          </div>
          <span class="module-go">Open Module 05 &rarr;</span>
        </a>

        <a href="../index.html?tab=tab-solutions" id="card-mod6" class="module-launch-card" data-mod-id="mod6" data-mod-cat="DATA" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">06</span><span class="flex items-center gap-1"><span class="module-count">33 interventions</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod6" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod6Title">Grid Solutions, Pilots &amp; R&amp;D</h3>
            <p class="module-desc" data-i18n="mod6Desc">Solutions, pilots and research with distinct evidence status: reported results, forecasts and proposals.</p>
          </div>
          <span class="module-go">Open Module 06 &rarr;</span>
        </a>

        <a href="../index.html?tab=tab-audit" id="card-mod7" class="module-launch-card" data-mod-id="mod7" data-mod-cat="GOV" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">07</span><span class="flex items-center gap-1"><span class="module-count">48 primary sources</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod7" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod7Title">Sources and Evidence Status</h3>
            <p class="module-desc" data-i18n="mod7Desc">Source references and claim limitations. URL availability does not verify substantive content.</p>
          </div>
          <span class="module-go">Open Module 07 &rarr;</span>
        </a>

        <a href="../index.html?tab=tab-glossary" id="card-mod8" class="module-launch-card" data-mod-id="mod8" data-mod-cat="GOV" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">08</span><span class="flex items-center gap-1"><span class="module-count">112 trilingual terms</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod8" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod8Title">Trilingual Grid Glossary</h3>
            <p class="module-desc" data-i18n="mod8Desc">Complete Dutch, pure English, and domain-preserved nomenclature reference with side-by-side 3-mode comparison.</p>
          </div>
          <span class="module-go">Open Module 08 &rarr;</span>
        </a>

        <a href="energy_market_nl.html" id="card-mod9" class="module-launch-card" data-mod-id="mod9" data-mod-cat="GOV" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">09</span><span class="flex items-center gap-1"><span class="module-count">24 entities &bull; EDSN</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod9" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod9Title">Dutch Energy Market &amp; EDSN Guide</h3>
            <p class="module-desc" data-i18n="mod9Desc">Roles of network operators, suppliers and EDSN, with separate evidence status for market and scale figures.</p>
          </div>
          <span class="module-go">Open Standalone Guide &rarr;</span>
        </a>

        <a href="grid_congestion_nl.html" id="card-mod10" class="module-launch-card" data-mod-id="mod10" data-mod-cat="GOV" data-spotlight data-tilt>
          <div>
            <div class="flex justify-between items-center"><span class="module-num">10</span><span class="flex items-center gap-1"><span class="module-count">&euro;10&ndash;40B/yr &bull; Top-5 Ranked</span><button type="button" class="copy-chip" data-copy-kind="module" data-copy-key="mod10" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button></span></div>
            <h3 class="module-title" data-i18n="mod10Title">Network Congestion Economics &amp; Top-5 Solutions</h3>
            <p class="module-desc" data-i18n="mod10Desc">Study estimates of economic effects, international examples and an editorial ranking with adjustable scenario assumptions.</p>
          </div>
          <span class="module-go">Open Congestion &amp; Top-5 &rarr;</span>
        </a>
      </div>

      <!-- D-20: EXPRESSIVE ZERO-DEAD-END EMPTY STATE -->
      <div id="start-empty-wrap" class="hidden"></div>
    </section>

    <!-- ===================================================================
         SECTION 03: PRIMARY MONOGRAPHS, WIDGET & DATASETS
         =================================================================== -->
    <section id="monographs" class="section-block" data-scroll-reveal>
      <div class="section-head">
        <div class="section-kicker-lg" data-i18n="sec3Kicker">03 &bull; Primary Monographs, Widget &amp; Verbatim Datasets</div>
        <h2 class="section-h2" data-i18n="sec3Title">Offline-Ready Documentation &amp; Machine-Readable Exports</h2>
      </div>

      <div class="docs-grid">
        <div class="doc-card" data-spotlight>
          <div>
            <span class="module-num">MD</span>
            <h3 class="module-title" data-i18n="doc1Title">Enexis Grid Congestion Technical Monograph</h3>
            <p class="module-desc" data-i18n="doc1Desc">Technical report on network physics, planning data, authored industrial scenarios and research.</p>
          </div>
          <a href="../docs/Enexis_Grid_Congestion_Technical_Report.md" class="module-go">Read Monograph &nearr;</a>
        </div>

        <div class="doc-card" data-spotlight>
          <div>
            <span class="module-num">SCHEMA</span>
            <h3 class="module-title" data-i18n="doc2Title">Data Schema, Lineage &amp; Solutions Reference</h3>
            <p class="module-desc" data-i18n="doc2Desc">Data fields, provenance, solution catalog and source references with claim-level limitations.</p>
          </div>
          <a href="../docs/Data_Schema_Lineage_and_Solutions_Leads.md" class="module-go">Open Lineage Spec &nearr;</a>
        </div>

        <div class="doc-card" data-spotlight>
          <div>
            <span class="module-num">MARKET</span>
            <h3 class="module-title" data-i18n="doc3Title">Dutch Energy Industry &amp; EDSN Monograph</h3>
            <p class="module-desc" data-i18n="doc3Desc">Roles and data exchange in the energy market; check scope and reference date for each claim.</p>
          </div>
          <a href="../docs/Dutch_Energy_Industry_and_Market_Structure.md" class="module-go">Read Market Guide &nearr;</a>
        </div>

        <div class="doc-card" data-spotlight>
          <div>
            <span class="module-num">TOP-5 / ECON</span>
            <h3 class="module-title" data-i18n="doc5Title">Network Congestion Economics &amp; Top-5 Monograph</h3>
            <p class="module-desc" data-i18n="doc5Desc">Comparative dossier with economic study estimates, international examples and an editorial solutions overview.</p>
          </div>
          <div class="flex flex-wrap gap-2" style="font-size:12px; font-weight:600;">
            <a href="../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md">Read Monograph &nearr;</a>
            <a href="../data/nl_grid_congestion_economics_and_solutions.json">Dataset JSON &nearr;</a>
          </div>
        </div>

        <div class="doc-card" data-spotlight>
          <div>
            <span class="module-num">CSV / GIS</span>
            <h3 class="module-title" data-i18n="doc4Title">Embeddable GIS Widget &amp; Raw CSV/JSON Data</h3>
            <p class="module-desc" data-i18n="doc4Desc">Zero-:root standalone map widget plus 119-station &amp; 20-cluster RFC-4180 CSV datasets.</p>
          </div>
          <div class="flex flex-wrap gap-2" style="font-size:12px; font-weight:600;">
            <a href="../assets/enexis_congestion_map_inline_widget.html">GIS Widget &nearr;</a>
            <a href="../data/enexis_hs_ms_stations_ip2026_matrix.csv">119 Stations CSV &nearr;</a>
          </div>
        </div>
      </div>

      <!-- 7-VOLUME VISUAL READING & PRINT SERIES (7 MD + 7 MATCHING VECTOR PDFs) -->
      <div class="s-card" data-spotlight style="margin-top:16px;">
        <div class="flex flex-wrap items-center justify-between gap-2" style="margin-bottom:10px;">
          <div>
            <div class="section-kicker-lg" style="margin-bottom:2px;">7-Volume Visual Research &amp; Print Reading Layer (7 &times; Markdown + 7 &times; Matching Vector PDFs)</div>
            <h3 style="margin:0; font-size:16px;">Complete Illustrated Reading Series &mdash; 28 Geospatial Maps, Architectures &amp; Infographics</h3>
          </div>
          <span class="badge badge-blue mono">77 A4 Pages &bull; 28 Vector Plates</span>
        </div>
        <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(min(100%, 290px), 1fr)); gap:16px; font-size:14px;">
          <div style="padding:10px 12px; border:1px solid var(--border); border-radius:8px; background:var(--subcard);">
            <div class="mono font-bold" style="color:var(--blue-text); font-size:11px;">VOLUME 01 &bull; PROBLEM &amp; €25B/YR ECONOMICS</div>
            <div style="font-weight:700; margin:2px 0 6px 0;">Scarcity Anatomy, €10B&ndash;€40B Cost &amp; 75.98 GW Queue</div>
            <div class="flex gap-2" style="font-weight:600;"><a href="../docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.pdf">PDF Edition &nearr;</a> &bull; <a href="../docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.md">Markdown &nearr;</a></div>
          </div>
          <div style="padding:10px 12px; border:1px solid var(--border); border-radius:8px; background:var(--subcard);">
            <div class="mono font-bold" style="color:var(--blue-text); font-size:11px;">VOLUME 02 &bull; ENERGY INDUSTRY &amp; EDSN</div>
            <div style="font-weight:700; margin:2px 0 6px 0;">Dutch Energy Market, Allocatie 2.0 &amp; 24 Entities</div>
            <div class="flex gap-2" style="font-weight:600;"><a href="../docs/reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf">PDF Edition &nearr;</a> &bull; <a href="../docs/reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.md">Markdown &nearr;</a></div>
          </div>
          <div style="padding:10px 12px; border:1px solid var(--border); border-radius:8px; background:var(--subcard);">
            <div class="mono font-bold" style="color:var(--blue-text); font-size:11px;">VOLUME 03 &bull; REGIONAL GIS &amp; DON-REGIO</div>
            <div style="font-weight:700; margin:2px 0 6px 0;">119 OSM Substations &amp; PowerUp Drenthe Beslismodel</div>
            <div class="flex gap-2" style="font-weight:600;"><a href="../docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf">PDF Edition &nearr;</a> &bull; <a href="../docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.md">Markdown &nearr;</a></div>
          </div>
          <div style="padding:10px 12px; border:1px solid var(--border); border-radius:8px; background:var(--subcard);">
            <div class="mono font-bold" style="color:var(--blue-text); font-size:11px;">VOLUME 04 &bull; ROOT CAUSES &amp; THERMAL ODE</div>
            <div style="font-weight:700; margin:2px 0 6px 0;">20 Industrial Clusters, 72h Dunkelflaute &amp; Saldering</div>
            <div class="flex gap-2" style="font-weight:600;"><a href="../docs/reading_series/04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.pdf">PDF Edition &nearr;</a> &bull; <a href="../docs/reading_series/04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.md">Markdown &nearr;</a></div>
          </div>
          <div style="padding:10px 12px; border:1px solid var(--border); border-radius:8px; background:var(--subcard);">
            <div class="mono font-bold" style="color:var(--blue-text); font-size:11px;">VOLUME 05 &bull; TOPOLOGY &amp; AC DISTFLOW</div>
            <div style="font-weight:700; margin:2px 0 6px 0;">Synthetic radial solver and illustrative reinforcement concepts</div>
            <div class="flex gap-2" style="font-weight:600;"><a href="../docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf">PDF Edition &nearr;</a> &bull; <a href="../docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.md">Markdown &nearr;</a></div>
          </div>
          <div style="padding:10px 12px; border:1px solid var(--border); border-radius:8px; background:var(--subcard);">
            <div class="mono font-bold" style="color:var(--blue-text); font-size:11px;">VOLUME 06 &bull; BENCHMARKS, TOP-5 &amp; 33 SOLUTIONS</div>
            <div style="font-weight:700; margin:2px 0 6px 0;">6-Country Peers, MCDA Top-5, GTO Hubs &amp; GOPACS</div>
            <div class="flex gap-2" style="font-weight:600;"><a href="../docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf">PDF Edition &nearr;</a> &bull; <a href="../docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.md">Markdown &nearr;</a></div>
          </div>
          <div style="padding:10px 12px; border:1px solid var(--border); border-radius:8px; background:var(--subcard);">
            <div class="mono font-bold" style="color:var(--blue-text); font-size:11px;">VOLUME 07 &bull; 7 SCHEMAS, 76 CLAIMS &amp; GLOSSARY</div>
            <div style="font-weight:700; margin:2px 0 6px 0;">65 Core Columns, 76 Source-Linked Claims &amp; 112 Terms</div>
            <div class="flex gap-2" style="font-weight:600;"><a href="../docs/reading_series/07_Data_Governance_65_Column_Schema_Audit_and_Glossary.pdf">PDF Edition &nearr;</a> &bull; <a href="../docs/reading_series/07_Data_Governance_65_Column_Schema_Audit_and_Glossary.md">Markdown &nearr;</a></div>
          </div>
        </div>
      </div>
    </section>

    <footer class="start-footer">
      <span data-i18n="footLeft">Netherlands &amp; Enexis Grid Congestion Research Suite (v2.2) &bull; 100% Offline-Capable &bull; Strict CSP &bull; SHA-256 Verified</span>
      <span data-i18n-html="footRightHtml">Shortcuts: <kbd>/</kbd> Search &bull; <kbd>R</kbd> Random &bull; <kbd>E</kbd> Export &bull; <kbd>L</kbd> Language &bull; <kbd>T</kbd> Theme &bull; <kbd>?</kbd> Help</span>
    </footer>
  </main>

  {modals_html}

  <script>
  (function () {{
    'use strict';
    const START_I18N = {i18n_json};
    const PROV_TEL = {prov_tel_json};
    const PROV_CENTROIDS = {prov_cent_json};
    const OPERATORS_LIST = {ops_json};
    const MODULES_LIST = {mods_json};
{START_PAGE_RUNTIME_JS}
  }})();
  </script>
</body>
</html>
"""

    out_path = base_dir / "pages" / "start.html"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(readable_page(html_out, page_id="research.start"), encoding="utf-8", newline="\n")
    print(f"Successfully generated {out_path} ({out_path.stat().st_size:,} bytes)")
    return out_path


if __name__ == "__main__":
    build_starting_page()
