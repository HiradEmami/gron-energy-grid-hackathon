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
    return """<svg id="nl-congestion-anatomy-svg" viewBox="0 0 1060 296" style="width:100%; height:auto; display:block;" role="img" aria-label="Dutch Network Congestion Anatomy: Contractual GTV vs Physical Envelope, Reported queues by operator and direction, and ACM Scarcity Phases">
  <!-- PANEL 1: CONTRACTUAL GTV VS PHYSICAL DIURNAL ENVELOPE -->
  <rect x="8" y="10" width="356" height="276" rx="10" fill="var(--subcard)" stroke="var(--border)" />
  <text x="22" y="32" fill="var(--blue-text)" font-size="9.5" font-weight="700" letter-spacing="0.06em">1. CONTRACTUAL GTV LOCK VS. PHYSICAL LOAD</text>
  <text x="22" y="48" fill="var(--muted)" font-size="10">Illustrative profile: contractual rights differ from physical use</text>

  <!-- Plot axes (x=42..346, y=68..232) -->
  <rect x="42" y="96" width="304" height="106" fill="rgba(16,185,129,0.08)" />
  <!-- Booked GTV 105% ceiling -->
  <line x1="42" y1="84" x2="346" y2="84" stroke="var(--amber)" stroke-width="1.8" stroke-dasharray="5,3" />
  <text x="46" y="79" fill="var(--amber-text)" font-size="9" font-weight="700">Illustrative contracted envelope = 105%</text>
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
  <text x="22" y="273" fill="var(--fg-soft)" font-size="9.5" font-weight="600">Equivalent full-load hours do not measure clock-hour duration</text>

  <!-- PANEL 2: NATIONAL QUEUE DEDUPLICATION FUNNEL -->
  <rect x="376" y="10" width="352" height="276" rx="10" fill="var(--subcard)" stroke="var(--border)" />
  <text x="390" y="32" fill="var(--amber-text)" font-size="9.5" font-weight="700" letter-spacing="0.06em">2. REPORTED TRANSPORT REQUESTS (H1 2026)</text>
  <text x="390" y="48" fill="var(--muted)" font-size="10">Queue capacity is not simultaneous demand or a physical deficit</text>

  <rect x="392" y="62" width="320" height="40" rx="6" fill="var(--card)" stroke="var(--red)" stroke-width="1.3" />
  <text x="404" y="79" fill="var(--fg)" font-size="11" font-weight="700">Regional demand: 9.986 GW</text>
  <text x="404" y="94" fill="var(--muted)" font-size="9.3">15,498 requests; LAN October 2026, p21</text>

  <line x1="552" y1="102" x2="552" y2="118" stroke="var(--muted)" stroke-width="1.5" />
  <rect x="410" y="118" width="284" height="44" rx="6" fill="var(--card)" stroke="var(--amber)" stroke-width="1.2" />
  <text x="422" y="135" fill="var(--amber-text)" font-size="10.2" font-weight="700">TenneT demand: 34.2 GW</text>
  <text x="422" y="150" fill="var(--muted)" font-size="9">205 direct-HV requests; separate from regional customers</text>

  <line x1="552" y1="162" x2="552" y2="178" stroke="var(--muted)" stroke-width="1.5" />
  <rect x="426" y="178" width="252" height="42" rx="6" fill="var(--card)" stroke="var(--blue)" stroke-width="1.4" />
  <text x="438" y="195" fill="var(--blue-text)" font-size="11" font-weight="700">TenneT feed-in: 26.1 GW</text>
  <text x="438" y="210" fill="var(--muted)" font-size="9.2">156 requests; do not add to demand as a load deficit</text>

  <rect x="392" y="232" width="320" height="42" rx="6" fill="var(--card)" stroke="var(--border)" />
  <text x="404" y="249" fill="var(--fg)" font-size="9.8" font-weight="700">No verified national net-physical backlog estimate</text>
  <text x="404" y="264" fill="var(--muted)" font-size="9.1">Battery system need does not identify duplicate applications</text>

  <!-- PANEL 3: ACM SCARCITY LADDER & 5 REGIMES -->
  <rect x="740" y="10" width="312" height="276" rx="10" fill="var(--subcard)" stroke="var(--border)" />
  <text x="754" y="32" fill="var(--emerald-text)" font-size="9.5" font-weight="700" letter-spacing="0.06em">3. MAP STATUS AND LOCAL CONSTRAINTS</text>
  <text x="754" y="48" fill="var(--muted)" font-size="10">Indicative map for new/heavier large-user connections</text>

  <rect x="754" y="62" width="284" height="33" rx="6" fill="rgba(16,185,129,0.12)" stroke="#059669" />
  <text x="766" y="82" fill="var(--fg)" font-size="10.2" font-weight="700">Available: subject to the connection assessment</text>

  <rect x="754" y="101" width="284" height="33" rx="6" fill="rgba(245,158,11,0.12)" stroke="#d97706" />
  <text x="766" y="121" fill="var(--fg)" font-size="10.2" font-weight="700">Limited availability: assess the request</text>

  <rect x="754" y="140" width="284" height="36" rx="6" fill="rgba(234,88,12,0.14)" stroke="#ea580c" />
  <text x="766" y="157" fill="var(--fg)" font-size="10.2" font-weight="700">Congestion-management investigation</text>
  <text x="766" y="170" fill="var(--muted)" font-size="8.8">Conditions depend on network and applicable code</text>

  <rect x="754" y="182" width="284" height="36" rx="6" fill="rgba(220,38,38,0.14)" stroke="#dc2626" />
  <text x="766" y="199" fill="var(--fg)" font-size="10.2" font-weight="700">Insufficient capacity: examine available options</text>
  <text x="766" y="212" fill="var(--muted)" font-size="8.8">Red does not exclude every possible connection</text>

  <text x="754" y="238" fill="var(--fg)" font-size="9.5" font-weight="700">Different constraints require different evidence:</text>
  <text x="754" y="253" fill="var(--muted)" font-size="8.9">(1) Admin GTV &bull; (2) Thermal MVA &bull; (3) Steady &Delta;V (207&ndash;253V)</text>
  <text x="754" y="268" fill="var(--muted)" font-size="8.9">(4) Dynamic stability &bull; (5) Fault current / connection bays</text>
</svg>"""


def build_congestion_damage_svg() -> str:
    """Renders the National €10B–€40B/yr 4-Channel Damage Stack & Cost Benchmark SVG."""
    return """<svg id="nl-congestion-damage-svg" viewBox="0 0 1060 220" style="width:100%; height:auto; display:block;" role="img" aria-label="Illustrative allocation of the BCG 2024 opportunity range; shares are not measured">
  <rect x="8" y="8" width="1044" height="204" rx="10" fill="var(--subcard)" stroke="var(--border)" />
  <text x="26" y="31" fill="var(--fg)" font-size="11.5" font-weight="700">ILLUSTRATIVE ALLOCATION OF BCG 2024 &euro;10B&ndash;&euro;40B/YR ESTIMATE &bull; SHARES ARE SCENARIO ASSUMPTIONS</text>
  <text x="26" y="47" fill="var(--muted)" font-size="9.8">BCG estimates potential LV/MV benefits; dependencies, substitution and adaptation are excluded. This is not measured net welfare loss.</text>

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
  <text x="40" y="142" fill="var(--red-text)" font-size="9.5" font-weight="700">ECORYS MODEL-AVERAGE VALUATION</text>
  <text x="40" y="164" fill="var(--fg)" font-size="16" font-weight="800">&euro;3,500 &rarr; &euro;2,500 / MWh</text>
  <text x="40" y="182" fill="var(--muted)" font-size="9.3">Averages across cost posts/scenarios; not diesel costs</text>

  <rect x="364" y="122" width="324" height="74" rx="8" fill="var(--card)" stroke="var(--border)" />
  <text x="378" y="142" fill="var(--emerald-text)" font-size="9.5" font-weight="700">ILLUSTRATIVE ACCELERATION SCENARIO</text>
  <text x="378" y="164" fill="var(--fg)" font-size="16" font-weight="800">+&euro;8B &ndash; &euro;30B / yr Benefit</text>
  <text x="378" y="182" fill="var(--muted)" font-size="9.3">Authored scenario range; no verified national payback</text>

  <rect x="704" y="122" width="322" height="74" rx="8" fill="var(--card)" stroke="var(--border)" />
  <text x="718" y="142" fill="var(--blue-text)" font-size="9.5" font-weight="700">HISTORICAL IBO 2025 INVESTMENT FORECAST</text>
  <text x="718" y="164" fill="var(--fg)" font-size="16" font-weight="800">~&euro;195B for 2024&ndash;2040</text>
  <text x="718" y="182" fill="var(--muted)" font-size="9.3">Investment forecast, not actual outlays; later forecasts differ</text>
</svg>"""


def build_regional_scarcity_map_svg(prov_geo: Dict[str, Any]) -> str:
    """Renders an interactive 12-province Kadaster/CBS map linked to the 6 Dutch Macro-Regions."""
    prov_to_reg: Dict[str, Tuple[str, str, str, str]] = {
        "Flevoland": ("REG-FGU", "#dc2626", "0.34", "Flevoland"),
        "Gelderland": ("REG-FGU", "#dc2626", "0.32", "Gelderland"),
        "Utrecht": ("REG-FGU", "#dc2626", "0.38", "Utrecht"),
        "Noord-Brabant": ("REG-SOUTH", "#ea580c", "0.34", "Noord-Brabant"),
        "Limburg": ("REG-SOUTH", "#ea580c", "0.30", "Limburg"),
        "Noord-Holland": ("REG-RANDSTAD", "#d97706", "0.30", "Noord-Holland"),
        "Zuid-Holland": ("REG-RANDSTAD", "#d97706", "0.26", "Zuid-Holland"),
        "Groningen": ("REG-NORTH", "#2563eb", "0.26", "Groningen"),
        "Drenthe": ("REG-NORTH", "#2563eb", "0.28", "Drenthe"),
        "Friesland": ("REG-NORTH", "#2563eb", "0.26", "Friesland"),
        "Overijssel": ("REG-EAST", "#7c3aed", "0.28", "Overijssel"),
        "Zeeland": ("REG-DELTA", "#059669", "0.26", "Zeeland"),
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
