"""
Pure Inline Theme-Reactive Vector SVG Generators for Dutch Network Congestion
Anatomy, Macroeconomic Damage Channels, and Interactive 12-Province Scarcity Map (`v2.2.0`).

Zero external CDNs, zero inline `on*=` attributes, 5-theme semantic CSS variable support.
"""

from __future__ import annotations

import html
import math
from typing import Any, Dict, List, Tuple

LAT_MIN, LAT_MAX = 50.70, 53.60
LON_MIN, LON_MAX = 3.30, 7.30
COS_PHI0 = math.cos(math.radians(52.15))


def _proj_nl(lat: float, lon: float, width: float = 420.0, height: float = 486.0) -> Tuple[float, float]:
    pad = 16.0
    x_span = (LON_MAX - LON_MIN) * COS_PHI0
    y_span = LAT_MAX - LAT_MIN
    scale = min((width - 2 * pad) / x_span, (height - 2 * pad) / y_span)
    x = pad + (lon - LON_MIN) * COS_PHI0 * scale
    y = height - pad - (lat - LAT_MIN) * scale
    return (round(x, 1), round(y, 1))


def _rings_to_d(rings: List[List[List[float]]]) -> str:
    parts: List[str] = []
    for ring in rings:
        if not ring:
            continue
        pts = [_proj_nl(pt[1], pt[0]) for pt in ring]
        segs = [f"M{pts[0][0]},{pts[0][1]}"] + [f"L{p[0]},{p[1]}" for p in pts[1:]] + ["Z"]
        parts.append(" ".join(segs))
    return " ".join(parts)


def build_congestion_anatomy_svg() -> str:
    """Renders the 3-panel Physical vs. Contractual Envelope, Queue Funnel & ACM State Machine SVG."""
    return """<svg id="nl-congestion-anatomy-svg" viewBox="0 0 1060 296" style="width:100%; height:auto; display:block;" role="img" aria-label="Dutch Network Congestion Anatomy: Contractual GTV vs Physical Envelope, 75.98 GW Queue Deduplication Funnel, and ACM Scarcity Phases">
  <!-- PANEL 1: CONTRACTUAL GTV VS PHYSICAL DIURNAL ENVELOPE -->
  <rect x="8" y="10" width="356" height="276" rx="10" fill="var(--subcard)" stroke="var(--border)" />
  <text x="22" y="32" fill="var(--blue-text)" font-size="9.5" font-weight="700" letter-spacing="0.06em">1. CONTRACTUAL GTV LOCK VS. PHYSICAL LOAD</text>
  <text x="22" y="48" fill="var(--muted)" font-size="10">Mean trafo load is 25&ndash;45%, yet 105% booked GTV + 18h peak lock queues</text>

  <!-- Plot axes (x=42..346, y=68..232) -->
  <rect x="42" y="96" width="304" height="106" fill="rgba(16,185,129,0.08)" />
  <!-- Booked GTV 105% ceiling -->
  <line x1="42" y1="84" x2="346" y2="84" stroke="var(--amber)" stroke-width="1.8" stroke-dasharray="5,3" />
  <text x="46" y="79" fill="var(--amber-text)" font-size="9" font-weight="700">Booked GTV = 105% (incl. 2,986 MW GOTORK unused slack)</text>
  <!-- N-1 Firm Thermal Ceiling 100% -->
  <line x1="42" y1="96" x2="346" y2="96" stroke="var(--red)" stroke-width="1.5" />
  <text x="344" y="108" fill="var(--red-text)" font-size="8.8" font-weight="700" text-anchor="end">+100% N-1 Afname Limit</text>
  <!-- Zero line -->
  <line x1="42" y1="158" x2="346" y2="158" stroke="var(--border-strong)" stroke-width="1" />
  <text x="36" y="161" fill="var(--muted)" font-size="8.5" text-anchor="end">0%</text>
  <!-- -100% Opwek Limit -->
  <line x1="42" y1="202" x2="346" y2="202" stroke="var(--blue)" stroke-width="1.3" stroke-dasharray="3,3" />
  <text x="344" y="214" fill="var(--blue-text)" font-size="8.8" font-weight="700" text-anchor="end">-100% Opwek Limit (&gt;253 V)</text>

  <!-- Diurnal curve: night low -> noon PV reverse peak (-129%) -> 18:30 EV/HP peak (+138%) -->
  <polyline fill="none" stroke="var(--fg)" stroke-width="2.4"
    points="42,136 80,141 118,125 148,165 178,218 206,214 234,152 264,88 286,68 308,82 330,118 346,132" />
  <circle cx="178" cy="218" r="4.2" fill="var(--blue)" />
  <text x="178" y="233" fill="var(--blue-text)" font-size="8.8" font-weight="700" text-anchor="middle">13:00 PV (-129%)</text>
  <circle cx="286" cy="68" r="4.5" fill="var(--red)" />
  <text x="278" y="62" fill="var(--red-text)" font-size="8.8" font-weight="700" text-anchor="middle">18:30 Peak (+138%)</text>

  <text x="42" y="252" fill="var(--muted)" font-size="8.5">00h</text>
  <text x="118" y="252" fill="var(--muted)" font-size="8.5">06h</text>
  <text x="194" y="252" fill="var(--muted)" font-size="8.5">12h</text>
  <text x="270" y="252" fill="var(--muted)" font-size="8.5">18h</text>
  <text x="334" y="252" fill="var(--muted)" font-size="8.5">24h</text>
  <text x="22" y="273" fill="var(--fg-soft)" font-size="9.5" font-weight="600">12 chronic stations (&gt;400 h) = 78.8% of Enexis Afname MWh</text>

  <!-- PANEL 2: NATIONAL QUEUE DEDUPLICATION FUNNEL -->
  <rect x="376" y="10" width="352" height="276" rx="10" fill="var(--subcard)" stroke="var(--border)" />
  <text x="390" y="32" fill="var(--amber-text)" font-size="9.5" font-weight="700" letter-spacing="0.06em">2. NL QUEUE DEDUPLICATION FUNNEL (H1 2026)</text>
  <text x="390" y="48" fill="var(--muted)" font-size="10">Separating phantom BESS/escalation bloat from net physical GW</text>

  <rect x="392" y="62" width="320" height="40" rx="6" fill="var(--card)" stroke="var(--red)" stroke-width="1.3" />
  <text x="404" y="79" fill="var(--fg)" font-size="11" font-weight="700">Gross Declared Queues: 75.98 GW</text>
  <text x="404" y="94" fill="var(--muted)" font-size="9.3">44.19 GW Afname (34.2 TSO + 9.99 RNB) + 31.79 GW Opwek</text>

  <line x1="552" y1="102" x2="552" y2="118" stroke="var(--muted)" stroke-width="1.5" />
  <rect x="410" y="118" width="284" height="44" rx="6" fill="var(--card)" stroke="var(--amber)" stroke-width="1.2" />
  <text x="422" y="135" fill="var(--amber-text)" font-size="10.2" font-weight="700">Minus ~28&ndash;32 GW Non-Additive Afname Inflation</text>
  <text x="422" y="150" fill="var(--muted)" font-size="9">&bull; &gt;87% duplicate BESS (&gt;70 GW) &bull; DSO&rarr;TSO double-count &bull; Pre-FID H2</text>

  <line x1="552" y1="162" x2="552" y2="178" stroke="var(--muted)" stroke-width="1.5" />
  <rect x="426" y="178" width="252" height="42" rx="6" fill="var(--card)" stroke="var(--blue)" stroke-width="1.4" />
  <text x="438" y="195" fill="var(--blue-text)" font-size="11" font-weight="700">Net Coincident Demand Backlog: ~12&ndash;16 GW</text>
  <text x="438" y="210" fill="var(--muted)" font-size="9.2">~25&ndash;40% Admin/Firmware Recoverable &bull; ~60&ndash;75% Hard Copper</text>

  <rect x="392" y="232" width="320" height="42" rx="6" fill="var(--card)" stroke="var(--border)" />
  <text x="404" y="249" fill="var(--fg)" font-size="9.8" font-weight="700">4-Quadrant PC6 Census (N = 462,940 Dutch Postcodes):</text>
  <text x="404" y="264" fill="var(--muted)" font-size="9.1">47.30% Double Lock &bull; 32.61% TSO-Only &bull; 14.05% DSO-Only &bull; 6.04% Open</text>

  <!-- PANEL 3: ACM SCARCITY LADDER & 5 REGIMES -->
  <rect x="740" y="10" width="312" height="276" rx="10" fill="var(--subcard)" stroke="var(--border)" />
  <text x="754" y="32" fill="var(--emerald-text)" font-size="9.5" font-weight="700" letter-spacing="0.06em">3. ACM SCARCITY LADDER &amp; 5 REGIMES</text>
  <text x="754" y="48" fill="var(--muted)" font-size="10">Netcode elektriciteit color phases &amp; physical limits</text>

  <rect x="754" y="62" width="284" height="33" rx="6" fill="rgba(16,185,129,0.12)" stroke="#059669" />
  <text x="766" y="82" fill="var(--fg)" font-size="10.2" font-weight="700">Fase 0 (Transparant) &mdash; Firm GTV Open (6.04% PC6)</text>

  <rect x="754" y="101" width="284" height="33" rx="6" fill="rgba(245,158,11,0.12)" stroke="#d97706" />
  <text x="766" y="121" fill="var(--fg)" font-size="10.2" font-weight="700">Fase 1 (Geel) &mdash; Tight Margin / Pre-Alert</text>

  <rect x="754" y="140" width="284" height="36" rx="6" fill="rgba(234,88,12,0.14)" stroke="#ea580c" />
  <text x="766" y="157" fill="var(--fg)" font-size="10.2" font-weight="700">Fase 2 (Oranje) &mdash; Congestion Mgmt Investigation</text>
  <text x="766" y="170" fill="var(--muted)" font-size="8.8">Mandatory GOPACS / CBC offers; queue waits</text>

  <rect x="754" y="182" width="284" height="36" rx="6" fill="rgba(220,38,38,0.14)" stroke="#dc2626" />
  <text x="766" y="199" fill="var(--fg)" font-size="10.2" font-weight="700">Fase 3 (Rood) &mdash; Structural Lock (No Flex Left)</text>
  <text x="766" y="212" fill="var(--muted)" font-size="8.8">Wait for HV/MV buildout (84% Enexis IBN &ge; 2030)</text>

  <text x="754" y="238" fill="var(--fg)" font-size="9.5" font-weight="700">5 Distinct Scarcity Regimes:</text>
  <text x="754" y="253" fill="var(--muted)" font-size="8.9">(1) Admin GTV &bull; (2) Thermal MVA &bull; (3) Steady &Delta;V (207&ndash;253V)</text>
  <text x="754" y="268" fill="var(--muted)" font-size="8.9">(4) Dynamic FIDVR/MVAr (FGU) &bull; (5) Short-Circuit Ik&prime;&prime; / Bays</text>
</svg>"""


def build_congestion_damage_svg() -> str:
    """Renders the National €10B–€40B/yr 4-Channel Damage Stack & Cost Benchmark SVG."""
    return """<svg id="nl-congestion-damage-svg" viewBox="0 0 1060 220" style="width:100%; height:auto; display:block;" role="img" aria-label="Dutch Macroeconomic Congestion Damage Breakdown: 10 to 40 Billion Euros per Year Across 4 Channels">
  <rect x="8" y="8" width="1044" height="204" rx="10" fill="var(--subcard)" stroke="var(--border)" />
  <text x="26" y="31" fill="var(--fg)" font-size="11.5" font-weight="700">ANNUAL DUTCH MACROECONOMIC DAMAGE DECOMPOSITION (&euro;10B &ndash; &euro;40B / YR OPPORTUNITY COST &bull; 100% = 4 CHANNELS)</text>
  <text x="26" y="47" fill="var(--muted)" font-size="9.8">Qualified by CPB/IBO full-employment (~3.7% unemployment) reallocation bounds: net welfare losses peak in Housing, Brainport &amp; anchor industry</text>

  <!-- Proportional 1000px Stacked Bar (x=26..1026): 440 + 240 + 190 + 130 = 1000 -->
  <rect x="26"  y="62" width="438" height="44" rx="5" fill="#dc2626" />
  <rect x="466" y="62" width="238" height="44" rx="5" fill="#d97706" />
  <rect x="706" y="62" width="188" height="44" rx="5" fill="#2563eb" />
  <rect x="896" y="62" width="130" height="44" rx="5" fill="#7c3aed" />

  <text x="245" y="82" fill="#ffffff" font-size="11" font-weight="700" text-anchor="middle">44% Deferred Industrial &amp; SME GVA</text>
  <text x="245" y="97" fill="#fee2e2" font-size="9.5" font-weight="600" text-anchor="middle">&euro;4.4B &ndash; &euro;17.6B / yr</text>

  <text x="585" y="82" fill="#ffffff" font-size="10.5" font-weight="700" text-anchor="middle">24% Stalled Housing</text>
  <text x="585" y="97" fill="#fef3c7" font-size="9.3" font-weight="600" text-anchor="middle">&euro;2.4B &ndash; &euro;9.6B / yr</text>

  <text x="800" y="82" fill="#ffffff" font-size="10.2" font-weight="700" text-anchor="middle">19% Curtailment</text>
  <text x="800" y="97" fill="#dbeafe" font-size="9.2" font-weight="600" text-anchor="middle">&euro;1.9B &ndash; &euro;7.6B / yr</text>

  <text x="961" y="82" fill="#ffffff" font-size="10" font-weight="700" text-anchor="middle">13% Diesel/CO2</text>
  <text x="961" y="97" fill="#ede9fe" font-size="9" font-weight="600" text-anchor="middle">&euro;1.3&ndash;5.2B</text>

  <!-- 3 Benchmark Callout Cards Along Bottom -->
  <rect x="26" y="122" width="322" height="74" rx="8" fill="var(--card)" stroke="var(--border)" />
  <text x="40" y="142" fill="var(--red-text)" font-size="9.5" font-weight="700">ECORYS UNSERVED ENERGY WELFARE COST</text>
  <text x="40" y="164" fill="var(--fg)" font-size="16" font-weight="800">&euro;3,500 &rarr; &euro;2,500 / MWh</text>
  <text x="40" y="182" fill="var(--muted)" font-size="9.3">Gross welfare loss vs. net cost after diesel/BESS workarounds</text>

  <rect x="364" y="122" width="324" height="74" rx="8" fill="var(--card)" stroke="var(--border)" />
  <text x="378" y="142" fill="var(--emerald-text)" font-size="9.5" font-weight="700">ACCELERATED GRID EXECUTION PAYBACK</text>
  <text x="378" y="164" fill="var(--fg)" font-size="16" font-weight="800">+&euro;8B &ndash; &euro;30B / yr Benefit</text>
  <text x="378" y="182" fill="var(--muted)" font-size="9.3">Annual societal gain from faster permitting, flex &amp; modular build</text>

  <rect x="704" y="122" width="322" height="74" rx="8" fill="var(--card)" stroke="var(--border)" />
  <text x="718" y="142" fill="var(--blue-text)" font-size="9.5" font-weight="700">IBO 2040 CUMULATIVE INFRASTRUCTURE OUTLAY</text>
  <text x="718" y="164" fill="var(--fg)" font-size="16" font-weight="800">~&euro;195B Total to 2040</text>
  <text x="718" y="182" fill="var(--muted)" font-size="9.3">System CAPEX/OPEX envelope (~&euro;7B&ndash;&euro;11B/yr across TSO + 6 DSOs)</text>
</svg>"""


def build_regional_scarcity_map_svg(prov_geo: Dict[str, Any]) -> str:
    """Renders an interactive 12-province Kadaster/CBS map linked to the 6 Dutch Macro-Regions."""
    prov_to_reg: Dict[str, Tuple[str, str, str, str]] = {
        "Flevoland": ("REG-FGU", "#dc2626", "0.34", "FL 79%"),
        "Gelderland": ("REG-FGU", "#dc2626", "0.32", "GD 76%"),
        "Utrecht": ("REG-FGU", "#dc2626", "0.38", "UT Pause"),
        "Noord-Brabant": ("REG-SOUTH", "#ea580c", "0.34", "NB 656MW"),
        "Limburg": ("REG-SOUTH", "#ea580c", "0.30", "LB 292MW"),
        "Noord-Holland": ("REG-RANDSTAD", "#d97706", "0.30", "NH 87%"),
        "Zuid-Holland": ("REG-RANDSTAD", "#d97706", "0.26", "ZH 56%"),
        "Groningen": ("REG-NORTH", "#2563eb", "0.26", "GR PV"),
        "Drenthe": ("REG-NORTH", "#2563eb", "0.28", "DR 76%"),
        "Friesland": ("REG-NORTH", "#2563eb", "0.26", "FR 87%"),
        "Overijssel": ("REG-EAST", "#7c3aed", "0.28", "OV +322%"),
        "Zeeland": ("REG-DELTA", "#059669", "0.26", "ZL 24x"),
    }

    polys: List[str] = []
    labels: List[str] = []
    for pname, rings in prov_geo.items():
        path_d = _rings_to_d(rings)
        pts = [_proj_nl(pt[1], pt[0]) for ring in rings for pt in ring]
        cx = round((min(p[0] for p in pts) + max(p[0] for p in pts)) / 2.0, 1)
        cy = round((min(p[1] for p in pts) + max(p[1] for p in pts)) / 2.0, 1)
        if pname == "Limburg":
            cy += 12.0
        elif pname == "Noord-Holland":
            cy += 8.0

        reg_id, fill_col, fill_op, tag = prov_to_reg.get(pname, ("REG-SOUTH", "#64748b", "0.24", pname[:2]))
        esc_p = html.escape(pname)
        polys.append(
            f'<path d="{path_d}" fill="{fill_col}" fill-opacity="{fill_op}" stroke="var(--map-enexis-stroke)" '
            f'stroke-width="1.2" class="cng-prov-path" tabindex="0" role="button" '
            f'style="cursor:pointer;" data-action="select-cng-region" data-region-id="{reg_id}" data-prov="{esc_p}" '
            f'aria-label="Inspect regional congestion profile for {esc_p} ({reg_id})">'
            f"<title>{esc_p} ({reg_id}) — Click to filter macro-regional damage &amp; simulate relief</title></path>"
        )
        labels.append(
            f'<text x="{cx}" y="{cy}" fill="var(--map-label)" stroke="var(--map-label-halo)" stroke-width="2.5" '
            f'style="paint-order:stroke;" font-size="9" font-weight="700" text-anchor="middle" pointer-events="none">'
            f"{html.escape(tag)}</text>"
        )

    return (
        '<svg id="nl-regional-congestion-svg" viewBox="0 0 420 486" '
        'style="width:100%; max-width:305px; height:auto; display:block; background:var(--map-sea); '
        'border:1px solid var(--border); border-radius:10px;" role="img" '
        'aria-label="Interactive 12-Province Dutch Congestion & Regional Damage Map">'
        + "".join(polys)
        + "".join(labels)
        + '<g transform="translate(10, 12)" pointer-events="none">'
        '<rect x="0" y="0" width="152" height="94" rx="6" fill="var(--card)" fill-opacity="0.93" stroke="var(--border)" />'
        '<circle cx="11" cy="14" r="4" fill="#dc2626" /><text x="20" y="17.5" fill="var(--fg)" font-size="8.4" font-weight="600">FGU Stability Pocket</text>'
        '<circle cx="11" cy="28" r="4" fill="#ea580c" /><text x="20" y="31.5" fill="var(--fg)" font-size="8.4" font-weight="600">South (947.7 MW Enexis)</text>'
        '<circle cx="11" cy="42" r="4" fill="#d97706" /><text x="20" y="45.5" fill="var(--fg)" font-size="8.4" font-weight="600">Randstad Ports &amp; DCs</text>'
        '<circle cx="11" cy="56" r="4" fill="#2563eb" /><text x="20" y="59.5" fill="var(--fg)" font-size="8.4" font-weight="600">North PV &amp; Eemshaven</text>'
        '<circle cx="11" cy="70" r="4" fill="#7c3aed" /><text x="20" y="73.5" fill="var(--fg)" font-size="8.4" font-weight="600">East Twente (+322%)</text>'
        '<circle cx="11" cy="84" r="4" fill="#059669" /><text x="20" y="87.5" fill="var(--fg)" font-size="8.4" font-weight="600">Zeeland Delta (24x)</text>'
        "</g></svg>"
    )
