"""
Publication-Grade Cartographic GIS Plates & Shared Vector Primitives (`visual_atlas_maps.py`).

Generates 5 high-resolution geospatial SVG maps directly from official Kadaster/CBS
`data/nl_provinces_pdok_cbs_2024.json` multi-polygons, the 119 OpenStreetMap HV/MS
physical switchyard coordinates in `data/enexis_hs_ms_stations_ip2026_matrix.csv`, and
the 20 industrial clusters in `data/enexis_grootverbruikers_industrial_clusters.csv`:

  - `fig01_nl_12_provinces_scarcity_and_380kv_map.svg`
  - `fig05_nl_dso_concession_geography_map.svg`
  - `fig09_enexis_full_119_osm_substations_atlas.svg`
  - `fig10_regio_zuid_brabant_limburg_atlas.svg`
  - `fig11_regio_noord_gr_dr_ov_atlas.svg`
"""

from __future__ import annotations

import csv
import html
import json
import math
import textwrap
from pathlib import Path
from typing import Any, Callable, Dict, List, Sequence, Tuple

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
FIGURES_DIR = ROOT_DIR / "assets" / "figures"

ENEXIS_PROVINCES = {"Groningen", "Drenthe", "Overijssel", "Noord-Brabant", "Limburg"}

# Unverified historical postcode snapshot; raw export unavailable for reproduction.
PROVINCE_LOCK_META: Dict[str, Dict[str, Any]] = {
    "Utrecht": {"dso": "Stedin", "afname_pct": 100.0, "opwek_pct": 41.2, "label_ll": (52.08, 5.16)},
    "Flevoland": {"dso": "Liander", "afname_pct": 99.8, "opwek_pct": 94.5, "label_ll": (52.53, 5.52)},
    "Gelderland": {"dso": "Liander", "afname_pct": 99.4, "opwek_pct": 86.0, "label_ll": (52.06, 5.92)},
    "Noord-Brabant": {"dso": "Enexis", "afname_pct": 100.0, "opwek_pct": 99.2, "label_ll": (51.56, 5.08)},
    "Noord-Holland": {"dso": "Liander", "afname_pct": 97.6, "opwek_pct": 52.8, "label_ll": (52.66, 4.84)},
    "Zuid-Holland": {"dso": "Stedin / Liander / Westland", "afname_pct": 94.2, "opwek_pct": 33.4, "label_ll": (52.00, 4.46)},
    "Zeeland": {"dso": "Stedin", "afname_pct": 96.5, "opwek_pct": 78.4, "label_ll": (51.48, 3.85)},
    "Limburg": {"dso": "Enexis", "afname_pct": 92.8, "opwek_pct": 98.4, "label_ll": (51.22, 5.93)},
    "Friesland": {"dso": "Liander", "afname_pct": 89.4, "opwek_pct": 91.2, "label_ll": (53.11, 5.85)},
    "Overijssel": {"dso": "Enexis / Coteq / RENDO", "afname_pct": 84.6, "opwek_pct": 98.8, "label_ll": (52.44, 6.42)},
    "Groningen": {"dso": "Enexis", "afname_pct": 76.2, "opwek_pct": 97.9, "label_ll": (53.23, 6.74)},
    "Drenthe": {"dso": "Enexis / RENDO", "afname_pct": 74.8, "opwek_pct": 99.1, "label_ll": (52.86, 6.62)},
}

# TenneT 380 kV national transmission ring nodes (approximate geographic substation hubs)
TENNET_380KV_NODES: Dict[str, Tuple[float, float]] = {
    "Eemshaven 380": (53.438, 6.836),
    "Vierverlaten 380": (53.214, 6.469),
    "Meeden 380": (53.118, 6.942),
    "Zwolle Hessenweg 380": (52.523, 6.178),
    "Hengelo 380": (52.245, 6.782),
    "Doetinchem 380": (51.968, 6.245),
    "Dodewaard 380": (51.912, 5.668),
    "Ens 380": (52.632, 5.845),
    "Lelystad 380": (52.515, 5.515),
    "Diemen 380": (52.340, 5.012),
    "Beverwijk 380": (52.478, 4.675),
    "Bleiswijk 380": (52.025, 4.542),
    "Krimpen 380": (51.918, 4.622),
    "Maasvlakte 380": (51.956, 4.028),
    "Borssele 380": (51.432, 3.718),
    "Rilland 380": (51.418, 4.195),
    "Geertruidenberg 380": (51.703, 4.852),
    "Tilburg 380": (51.592, 5.068),
    "Eindhoven 380": (51.472, 5.545),
    "Boxmeer 380": (51.638, 5.925),
    "Maasbracht 380": (51.148, 5.908),
}

TENNET_380KV_EDGES: List[Tuple[str, str]] = [
    ("Eemshaven 380", "Vierverlaten 380"),
    ("Eemshaven 380", "Meeden 380"),
    ("Vierverlaten 380", "Meeden 380"),
    ("Meeden 380", "Zwolle Hessenweg 380"),
    ("Zwolle Hessenweg 380", "Ens 380"),
    ("Ens 380", "Lelystad 380"),
    ("Lelystad 380", "Diemen 380"),
    ("Diemen 380", "Beverwijk 380"),
    ("Beverwijk 380", "Bleiswijk 380"),
    ("Bleiswijk 380", "Krimpen 380"),
    ("Krimpen 380", "Maasvlakte 380"),
    ("Krimpen 380", "Geertruidenberg 380"),
    ("Borssele 380", "Rilland 380"),
    ("Rilland 380", "Geertruidenberg 380"),
    ("Geertruidenberg 380", "Tilburg 380"),
    ("Tilburg 380", "Eindhoven 380"),
    ("Eindhoven 380", "Maasbracht 380"),
    ("Eindhoven 380", "Boxmeer 380"),
    ("Boxmeer 380", "Dodewaard 380"),
    ("Dodewaard 380", "Doetinchem 380"),
    ("Doetinchem 380", "Hengelo 380"),
    ("Hengelo 380", "Zwolle Hessenweg 380"),
    ("Diemen 380", "Dodewaard 380"),
]


def esc(text: Any) -> str:
    return html.escape(str(text), quote=True)


def wrap_text(text: Any, width: int) -> List[str]:
    """Breaks text at word boundaries into lines of at most `width` characters."""
    return textwrap.wrap(str(text), width=width, break_long_words=False, break_on_hyphens=False) or [""]


def clip_text(text: Any, width: int) -> str:
    """Shortens a one-line label at a word boundary and marks the cut with an ellipsis."""
    line = " ".join(str(text).split())
    if len(line) <= width:
        return line
    kept = ""
    for word in line.split(" "):
        candidate = f"{kept} {word}".strip()
        if len(candidate) > width - 1:
            break
        kept = candidate
    if not kept:
        return line[: width - 1] + "…"
    return kept.rstrip(" -–—&,;:/(") + "…"


Box = Tuple[float, float, float, float]


def text_box(x: float, y: float, text: str, char_w: float, anchor: str = "start") -> Box:
    """Estimates the box of one 9–11 px text line so labels can be kept apart."""
    width = len(text) * char_w
    left = x - width / 2.0 if anchor == "middle" else (x - width if anchor == "end" else x)
    return (left, y - 9.0, left + width, y + 3.0)


def overlap_area(a: Box, b: Box) -> float:
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


def place_label(
    x: float,
    y: float,
    text: str,
    char_w: float,
    taken: List[Box],
    candidates: Sequence[Tuple[float, float, str]],
    frame: Box,
) -> Tuple[float, float, str]:
    """Picks the first offset whose label stays inside the frame and clear of placed boxes,
    otherwise the offset with the least overlap."""
    best: Tuple[float, float, float, str, Box] | None = None
    for dx, dy, anchor in candidates:
        box = text_box(x + dx, y + dy, text, char_w, anchor)
        inside = frame[0] <= box[0] and box[2] <= frame[2] and frame[1] <= box[1] and box[3] <= frame[3]
        overlap = sum(overlap_area(box, other) for other in taken)
        if inside and overlap == 0.0:
            taken.append(box)
            return x + dx, y + dy, anchor
        score = overlap + (0.0 if inside else 1e6)
        if best is None or score < best[0]:
            best = (score, dx, dy, anchor, box)
    assert best is not None
    _, dx, dy, anchor, box = best
    taken.append(box)
    return x + dx, y + dy, anchor


def station_label_offsets(rad: float) -> Tuple[Tuple[float, float, str], ...]:
    """Right of the marker first, then the other sides, all clear of the marker itself."""
    return (
        (rad + 3.0, 3.0, "start"), (-(rad + 3.0), 3.0, "end"),
        (rad + 1.0, -rad - 2.0, "start"), (rad + 1.0, rad + 10.0, "start"),
        (-(rad + 1.0), -rad - 2.0, "end"), (-(rad + 1.0), rad + 10.0, "end"),
    )


# Cluster labels prefer the spot above their marker, then the nearest free alternative.
CLUSTER_LABEL_OFFSETS = (
    (0.0, -8.0, "middle"), (0.0, 16.0, "middle"), (8.0, 3.0, "start"), (-8.0, 3.0, "end"),
    (6.0, -9.0, "start"), (-6.0, -9.0, "end"), (6.0, 16.0, "start"), (-6.0, 16.0, "end"),
    (0.0, -20.0, "middle"), (0.0, 28.0, "middle"),
)


def cluster_map_label(cluster: Dict[str, str]) -> str:
    add_mw = float(cluster["electrification_add_mw_2030_2035"])
    return f'▪ {clip_text(cluster["cluster_or_park_name"].split("(")[0], 26)} (+{add_mw:.0f}MW)'


def place_station_labels(
    pending: List[Tuple[float, float, float, str, float]],
    taken: List[Box],
    frame: Box,
) -> List[str]:
    """Places station labels largest deficit first, each beside its own marker."""
    out: List[str] = []
    for x, y, rad, lbl, _ in sorted(pending, key=lambda item: -item[4]):
        lx, ly, anchor = place_label(x, y, lbl, 5.4, taken, station_label_offsets(rad), frame)
        out.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" class="t-xs f-mono halo" fill="#0f172a" font-weight="700">{esc(lbl)}</text>')
    return out


def load_spatial_datasets() -> Tuple[Dict[str, Any], List[Dict[str, str]], List[Dict[str, str]]]:
    provinces = json.loads((DATA_DIR / "nl_provinces_pdok_cbs_2024.json").read_text(encoding="utf-8"))["provinces"]
    with (DATA_DIR / "enexis_hs_ms_stations_ip2026_matrix.csv").open(encoding="utf-8") as f:
        stations = list(csv.DictReader(f))
    with (DATA_DIR / "enexis_grootverbruikers_industrial_clusters.csv").open(encoding="utf-8") as f:
        clusters = list(csv.DictReader(f))
    return provinces, stations, clusters


def svg_document(
    width: int,
    height: int,
    plate_tag: str,
    title: str,
    subtitle: str,
    source_line: str,
    body_svg: str,
    extra_defs: str = "",
) -> str:
    """Wraps inner SVG elements inside a consistent publication-grade editorial plate frame."""
    footer_y = height - 22
    rule_y = height - 42
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{esc(title)}">
  <defs>
    <style>
      .f-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; }}
      .f-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
      .t-kicker {{ font-size: 10.5px; font-weight: 800; letter-spacing: 0.09em; text-transform: uppercase; }}
      .t-kicker:not([fill]) {{ fill: #1d4ed8; }}
      .t-title {{ font-size: 19px; font-weight: 800; letter-spacing: -0.02em; }}
      .t-title:not([fill]) {{ fill: #0f172a; }}
      .t-sub {{ font-size: 12px; font-weight: 500; }}
      .t-sub:not([fill]) {{ fill: #475569; }}
      .t-foot {{ font-size: 10px; font-weight: 500; }}
      .t-foot:not([fill]) {{ fill: #64748b; }}
      .t-h2 {{ font-size: 13px; font-weight: 700; }}
      .t-h2:not([fill]) {{ fill: #0f172a; }}
      .t-lbl {{ font-size: 11px; font-weight: 600; }}
      .t-lbl:not([fill]) {{ fill: #1e293b; }}
      .t-sm {{ font-size: 10px; font-weight: 500; }}
      .t-sm:not([fill]) {{ fill: #475569; }}
      .t-xs {{ font-size: 9px; font-weight: 600; }}
      .t-xs:not([fill]) {{ fill: #64748b; }}
      .halo {{ paint-order: stroke fill; stroke: rgba(255,255,255,0.92); stroke-width: 3.2px; stroke-linejoin: round; }}
      .halo-dark {{ paint-order: stroke fill; stroke: rgba(15,23,42,0.88); stroke-width: 3px; stroke-linejoin: round; }}
    </style>
    <filter id="card-shadow" x="-4%" y="-4%" width="108%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.06"/>
    </filter>
    <linearGradient id="hdr-band" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1d4ed8"/>
      <stop offset="45%" stop-color="#0f766e"/>
      <stop offset="78%" stop-color="#d97706"/>
      <stop offset="100%" stop-color="#dc2626"/>
    </linearGradient>
    <linearGradient id="sea-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e0edf7"/>
      <stop offset="100%" stop-color="#eef4f9"/>
    </linearGradient>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#1d4ed8"/>
    </marker>
    <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#dc2626"/>
    </marker>
    <marker id="arr-emerald" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#059669"/>
    </marker>
    <marker id="arr-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#d97706"/>
    </marker>
    <marker id="arr-slate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#475569"/>
    </marker>
    {extra_defs}
  </defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
  <rect x="1" y="1" width="{width - 2}" height="5" rx="3" fill="url(#hdr-band)"/>
  <g class="f-sans">
    <text x="24" y="27" class="t-kicker">{esc(plate_tag)}</text>
    <text x="24" y="49" class="t-title">{esc(title)}</text>
    <text x="24" y="68" class="t-sub">{esc(subtitle)}</text>
    <line x1="24" y1="80" x2="{width - 24}" y2="80" stroke="#e2e8f0" stroke-width="1"/>
    {body_svg}
    <line x1="24" y1="{rule_y}" x2="{width - 24}" y2="{rule_y}" stroke="#e2e8f0" stroke-width="1"/>
    <text x="24" y="{footer_y}" class="t-foot">{esc(source_line)}</text>
    <text x="{width - 24}" y="{footer_y}" text-anchor="end" class="t-foot f-mono">Enexis Grid Congestion Research • v2.2</text>
  </g>
</svg>
"""


def make_projector(
    lat_min: float,
    lat_max: float,
    lon_min: float,
    lon_max: float,
    box_x: float,
    box_y: float,
    box_w: float,
    box_h: float,
    pad: float = 16.0,
) -> Tuple[Callable[[float, float], Tuple[float, float]], float]:
    """Creates a true-aspect conformal equirectangular projector `(lat, lon) -> (x, y)` and px_per_km."""
    phi0 = 0.5 * (lat_min + lat_max)
    cos_phi0 = math.cos(math.radians(phi0))
    dlat = lat_max - lat_min
    dlon_scaled = (lon_max - lon_min) * cos_phi0
    avail_w = box_w - 2.0 * pad
    avail_h = box_h - 2.0 * pad
    scale = min(avail_w / dlon_scaled, avail_h / dlat)
    used_w = dlon_scaled * scale
    used_h = dlat * scale
    x0 = box_x + 0.5 * (box_w - used_w)
    y_bottom = box_y + 0.5 * (box_h + used_h)
    px_per_km = scale / 111.132

    def proj(lat: float, lon: float) -> Tuple[float, float]:
        x = x0 + (lon - lon_min) * cos_phi0 * scale
        y = y_bottom - (lat - lat_min) * scale
        return round(x, 1), round(y, 1)

    return proj, px_per_km


def rings_to_svg_path(rings: Sequence[Sequence[Sequence[float]]], proj: Callable[[float, float], Tuple[float, float]]) -> str:
    parts: List[str] = []
    for ring in rings:
        if not ring:
            continue
        pts = [proj(pt[1], pt[0]) for pt in ring]
        d = f"M{pts[0][0]},{pts[0][1]} " + " ".join(f"L{x},{y}" for x, y in pts[1:]) + " Z"
        parts.append(d)
    return " ".join(parts)


def render_graticule_and_compass(
    box_x: float,
    box_y: float,
    box_w: float,
    box_h: float,
    lat_ticks: Sequence[float],
    lon_ticks: Sequence[float],
    lat_bounds: Tuple[float, float],
    lon_bounds: Tuple[float, float],
    proj: Callable[[float, float], Tuple[float, float]],
    px_per_km: float,
    scale_km: int = 50,
) -> str:
    """Renders coordinate graticule lines, degree labels, North arrow, and metric scale bar."""
    out: List[str] = []
    for lat in lat_ticks:
        x1, y1 = proj(lat, lon_bounds[0])
        x2, y2 = proj(lat, lon_bounds[1])
        if box_y + 12 <= y1 <= box_y + box_h - 12:
            out.append(f'<line x1="{box_x}" y1="{y1}" x2="{box_x + box_w}" y2="{y2}" stroke="#94a3b8" stroke-opacity="0.22" stroke-dasharray="3,3"/>')
            out.append(f'<text x="{box_x + 7}" y="{y1 - 4}" class="t-xs f-mono" fill="#64748b">{lat:.1f}°N</text>')
    for lon in lon_ticks:
        x1, y1 = proj(lat_bounds[1], lon)
        x2, y2 = proj(lat_bounds[0], lon)
        if box_x + 18 <= x1 <= box_x + box_w - 18:
            out.append(f'<line x1="{x1}" y1="{box_y}" x2="{x2}" y2="{box_y + box_h}" stroke="#94a3b8" stroke-opacity="0.22" stroke-dasharray="3,3"/>')
            out.append(f'<text x="{x1 + 3}" y="{box_y + 13}" class="t-xs f-mono" fill="#64748b">{lon:.1f}°E</text>')

    # Compass rose (top-left inside map)
    cx, cy = box_x + 34, box_y + 42
    out.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="rgba(255,255,255,0.88)" stroke="#94a3b8" stroke-width="1"/>')
    out.append(f'<polygon points="{cx},{cy - 12} {cx - 5},{cy + 5} {cx},{cy + 1}" fill="#dc2626"/>')
    out.append(f'<polygon points="{cx},{cy - 12} {cx + 5},{cy + 5} {cx},{cy + 1}" fill="#1e293b"/>')
    out.append(f'<text x="{cx}" y="{cy + 14}" text-anchor="middle" class="t-xs f-mono" fill="#0f172a">N</text>')

    # Metric scale bar (bottom-left inside map)
    bar_w = round(scale_km * px_per_km, 1)
    half_w = round(0.5 * bar_w, 1)
    sx, sy = box_x + 16, box_y + box_h - 24
    out.append(f'<rect x="{sx - 6}" y="{sy - 15}" width="{bar_w + 46}" height="28" rx="5" fill="rgba(255,255,255,0.90)" stroke="#cbd5e1"/>')
    out.append(f'<rect x="{sx}" y="{sy}" width="{half_w}" height="5" fill="#0f172a"/>')
    out.append(f'<rect x="{sx + half_w}" y="{sy}" width="{half_w}" height="5" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>')
    out.append(f'<text x="{sx}" y="{sy - 4}" class="t-xs f-mono">0</text>')
    out.append(f'<text x="{sx + half_w}" y="{sy - 4}" text-anchor="middle" class="t-xs f-mono">{scale_km // 2}</text>')
    out.append(f'<text x="{sx + bar_w}" y="{sy - 4}" text-anchor="middle" class="t-xs f-mono">{scale_km} km</text>')
    return "\n    ".join(out)


def station_status_color(row: Dict[str, str]) -> str:
    sc = row["enexis_scarcity_afname"]
    ts = row["tennet_scarcity_afname"]
    if sc in ("Fase 2 met CM", "Fase 3"):
        return "#dc2626"
    if sc in ("Fase 1", "Fase 2 zonder CM"):
        return "#d97706"
    if ts == "Fase 2 met CM":
        return "#2563eb"
    return "#059669"


def build_fig01_nl_12_provinces_map(
    provinces: Dict[str, Any],
    stations: List[Dict[str, str]],
) -> str:
    """Figure 01: Official 12-Province Netherlands Scarcity, 380 kV Backbone & Enexis Footprint."""
    mx, my, mw, mh = 24.0, 94.0, 620.0, 610.0
    proj, px_per_km = make_projector(50.70, 53.58, 3.30, 7.28, mx, my, mw, mh, pad=18.0)

    def lock_fill(pct: float, is_enexis: bool) -> str:
        if pct >= 99.0:
            return "#fecaca" if is_enexis else "#fee2e2"
        if pct >= 93.0:
            return "#fed7aa" if is_enexis else "#ffedd5"
        if pct >= 82.0:
            return "#fde68a" if is_enexis else "#fef3c7"
        return "#bfdbfe" if is_enexis else "#e2e8f0"

    parts: List[str] = [
        f'<clipPath id="clip-nl01"><rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10"/></clipPath>',
        f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10" fill="url(#sea-grad)" stroke="#cbd5e1"/>',
        f'<g clip-path="url(#clip-nl01)">',
        render_graticule_and_compass(mx, my, mw, mh, [51.0, 51.5, 52.0, 52.5, 53.0, 53.5], [3.5, 4.5, 5.5, 6.5], (50.70, 53.58), (3.30, 7.28), proj, px_per_km, 50),
    ]

    # Province polygons
    for pname, rings in provinces.items():
        meta = PROVINCE_LOCK_META[pname]
        is_enx = pname in ENEXIS_PROVINCES
        d = rings_to_svg_path(rings, proj)
        stroke = "#1e3a8a" if is_enx else "#64748b"
        sw = "1.7" if is_enx else "0.95"
        parts.append(f'<path d="{d}" fill="{lock_fill(meta["afname_pct"], is_enx)}" stroke="{stroke}" stroke-width="{sw}"/>')

    # TenneT 380 kV backbone
    for n1, n2 in TENNET_380KV_EDGES:
        x1, y1 = proj(*TENNET_380KV_NODES[n1])
        x2, y2 = proj(*TENNET_380KV_NODES[n2])
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#991b1b" stroke-width="2.1" stroke-opacity="0.72" stroke-dasharray="6,3"/>')
    for _, (lat, lon) in TENNET_380KV_NODES.items():
        x, y = proj(lat, lon)
        parts.append(f'<rect x="{x - 2.6}" y="{y - 2.6}" width="5.2" height="5.2" fill="#991b1b" stroke="#ffffff" stroke-width="0.9"/>')

    # 119 Enexis HV/MS stations
    for r in stations:
        x, y = proj(float(r["lat_wgs84"]), float(r["lon_wgs84"]))
        mw_def = float(r["deficit_1st_yr_km_afname_mw"])
        rad = min(7.0, 2.5 + 0.36 * math.sqrt(max(mw_def, 0.0)))
        parts.append(f'<circle cx="{x}" cy="{y}" r="{rad:.1f}" fill="{station_status_color(r)}" stroke="#ffffff" stroke-width="0.9" fill-opacity="0.92"/>')

    # Province labels
    for pname, meta in PROVINCE_LOCK_META.items():
        lx, ly = proj(*meta["label_ll"])
        is_enx = pname in ENEXIS_PROVINCES
        col = "#0f172a" if is_enx else "#334155"
        badge = " [ENEXIS]" if is_enx else ""
        parts.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" class="t-xs halo" fill="{col}" font-weight="800">{esc(pname)}{badge}</text>')
        parts.append(f'<text x="{lx}" y="{ly + 11}" text-anchor="middle" class="t-xs f-mono halo" fill="#b91c1c">{meta["afname_pct"]:.1f}% A • {meta["opwek_pct"]:.1f}% O</text>')

    parts.append("</g>")

    # Map Legend strip (bottom-right of map)
    lx, ly = mx + mw - 236, my + mh - 96
    parts.append(f'<rect x="{lx}" y="{ly}" width="224" height="86" rx="7" fill="rgba(255,255,255,0.94)" stroke="#cbd5e1"/>')
    parts.append(f'<text x="{lx + 10}" y="{ly + 16}" class="t-xs" fill="#0f172a">MAP SYMBOLOGY (PDOK + OSM)</text>')
    parts.append(f'<line x1="{lx + 10}" y1="{ly + 28}" x2="{lx + 32}" y2="{ly + 28}" stroke="#991b1b" stroke-width="2.2" stroke-dasharray="5,2"/><text x="{lx + 38}" y="{ly + 31}" class="t-xs">TenneT 380 kV National Ring</text>')
    parts.append(f'<circle cx="{lx + 20}" cy="{ly + 44}" r="4.5" fill="#dc2626" stroke="#fff"/><text x="{lx + 38}" y="{ly + 47}" class="t-xs">Enexis Local Scarcity (36 stn)</text>')
    parts.append(f'<circle cx="{lx + 20}" cy="{ly + 60}" r="4.0" fill="#2563eb" stroke="#fff"/><text x="{lx + 38}" y="{ly + 63}" class="t-xs">Local Fase 0 / TenneT Locked (82)</text>')
    parts.append(f'<rect x="{lx + 14}" y="{ly + 71}" width="12" height="8" fill="#fecaca" stroke="#1e3a8a" stroke-width="1.5"/><text x="{lx + 38}" y="{ly + 78}" class="t-xs">Heavy Border = Enexis Province</text>')

    # Right-hand analytical panel
    rx = 664.0
    rw = 472.0
    parts.append(f'<rect x="{rx}" y="{my}" width="{rw}" height="122" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    parts.append(f'<text x="{rx + 16}" y="{my + 22}" class="t-kicker">NATIONAL POSTCODE CENSUS (462,940 PC6)</text>')
    kpis = [
        ("93.96%", "434,989 PC6 (unverified)", "Snapshot Demand Flag", "#dc2626"),
        ("72.14%", "333,944 PC6 (unverified)", "Snapshot Feed-In Flag", "#d97706"),
        ("47.30%", "218,981 PC6 (unverified)", "Snapshot Both-Layer Flag", "#7c3aed"),
        ("1,252.6 MW", "596,385 MWh Flex", "Enexis 2026 Afname Deficit", "#1d4ed8"),
    ]
    for idx, (val, sub1, sub2, col) in enumerate(kpis):
        kx = rx + 14 + (idx % 2) * 226
        ky = my + 34 + (idx // 2) * 43
        parts.append(f'<rect x="{kx}" y="{ky}" width="214" height="37" rx="6" fill="#ffffff" stroke="#e2e8f0"/>')
        parts.append(f'<rect x="{kx}" y="{ky}" width="4" height="37" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{kx + 11}" y="{ky + 16}" class="f-mono" font-size="13" font-weight="800" fill="{col}">{esc(val)}</text>')
        parts.append(f'<text x="{kx + 102}" y="{ky + 15}" class="t-xs" fill="#0f172a">{esc(sub2)}</text>')
        parts.append(f'<text x="{kx + 102}" y="{ky + 28}" class="t-xs" fill="#64748b">{esc(sub1)}</text>')

    # 12-Province Ranked Table
    ty = my + 136
    th = mh - 136
    parts.append(f'<rect x="{rx}" y="{ty}" width="{rw}" height="{th}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    parts.append(f'<text x="{rx + 16}" y="{ty + 23}" class="t-h2">12-Province Effective Scarcity &amp; Primary DSO Matrix</text>')
    parts.append(f'<text x="{rx + 16}" y="{ty + 38}" class="t-sm">Unverified 2026 PC6 snapshot; red does not rule out every new request</text>')
    parts.append(f'<rect x="{rx + 12}" y="{ty + 48}" width="{rw - 24}" height="22" rx="4" fill="#f1f5f9"/>')
    parts.append(f'<text x="{rx + 20}" y="{ty + 63}" class="t-xs" fill="#334155">PROVINCE</text>')
    parts.append(f'<text x="{rx + 152}" y="{ty + 63}" class="t-xs" fill="#334155">PRIMARY DSO (RNB)</text>')
    parts.append(f'<text x="{rx + 332}" y="{ty + 63}" text-anchor="end" class="t-xs" fill="#334155">AFNAME LOCK</text>')
    parts.append(f'<text x="{rx + 448}" y="{ty + 63}" text-anchor="end" class="t-xs" fill="#334155">OPWEK LOCK</text>')

    sorted_provs = sorted(PROVINCE_LOCK_META.items(), key=lambda kv: (-kv[1]["afname_pct"], -kv[1]["opwek_pct"]))
    for idx, (pname, meta) in enumerate(sorted_provs):
        ry = ty + 76 + idx * 32
        is_enx = pname in ENEXIS_PROVINCES
        if is_enx:
            parts.append(f'<rect x="{rx + 12}" y="{ry - 4}" width="{rw - 24}" height="28" rx="4" fill="#eff6ff" stroke="#bfdbfe" stroke-width="0.8"/>')
        elif idx % 2 == 1:
            parts.append(f'<rect x="{rx + 12}" y="{ry - 4}" width="{rw - 24}" height="28" rx="4" fill="#f8fafc"/>')
        p_col = "#1d4ed8" if is_enx else "#0f172a"
        parts.append(f'<text x="{rx + 20}" y="{ry + 14}" class="t-lbl" fill="{p_col}">{esc(pname)}</text>')
        parts.append(f'<text x="{rx + 152}" y="{ry + 14}" class="t-sm">{esc(meta["dso"])}</text>')
        # Mini Afname bar
        bw = round(0.68 * meta["afname_pct"], 1)
        parts.append(f'<rect x="{rx + 266}" y="{ry + 5}" width="68" height="8" rx="3" fill="#e2e8f0"/>')
        parts.append(f'<rect x="{rx + 266}" y="{ry + 5}" width="{bw}" height="8" rx="3" fill="#dc2626"/>')
        parts.append(f'<text x="{rx + 382}" y="{ry + 14}" text-anchor="end" class="t-xs f-mono" fill="#b91c1c">{meta["afname_pct"]:.1f}%</text>')
        parts.append(f'<text x="{rx + 448}" y="{ry + 14}" text-anchor="end" class="t-xs f-mono" fill="#b45309">{meta["opwek_pct"]:.1f}%</text>')

    return svg_document(
        1160,
        760,
        "Figure 01 • National Cartographic Overview",
        "Dutch Postcode Snapshot, Schematic HV Corridors and Enexis Anchors",
        "Province boundaries with schematic corridors and station anchors; snapshot percentages remain unverified and do not count connections",
        "Sources: CBS/PDOK polygons, Enexis IP2026 and OSM anchors. NBNL postcode export inaccessible; status percentages not independently reproduced.",
        "\n    ".join(parts),
    )


def build_fig05_nl_dso_concession_map(provinces: Dict[str, Any]) -> str:
    """Figure 05: Official 6 Regional DSO (RNB) Concessions, Embedded Enclaves & Industrial GDS."""
    mx, my, mw, mh = 24.0, 94.0, 610.0, 610.0
    proj, px_per_km = make_projector(50.70, 53.58, 3.30, 7.28, mx, my, mw, mh, pad=18.0)

    dso_prov_colors = {
        "Groningen": ("#dbeafe", "#1d4ed8"),
        "Drenthe": ("#dbeafe", "#1d4ed8"),
        "Overijssel": ("#dbeafe", "#1d4ed8"),
        "Noord-Brabant": ("#dbeafe", "#1d4ed8"),
        "Limburg": ("#dbeafe", "#1d4ed8"),
        "Noord-Holland": ("#d1fae5", "#059669"),
        "Gelderland": ("#d1fae5", "#059669"),
        "Flevoland": ("#d1fae5", "#059669"),
        "Friesland": ("#d1fae5", "#059669"),
        "Zuid-Holland": ("#fef3c7", "#d97706"),
        "Utrecht": ("#fef3c7", "#d97706"),
        "Zeeland": ("#fef3c7", "#d97706"),
    }

    parts: List[str] = [
        f'<clipPath id="clip-nl05"><rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10"/></clipPath>',
        f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10" fill="url(#sea-grad)" stroke="#cbd5e1"/>',
        f'<g clip-path="url(#clip-nl05)">',
        render_graticule_and_compass(mx, my, mw, mh, [51.0, 51.5, 52.0, 52.5, 53.0, 53.5], [3.5, 4.5, 5.5, 6.5], (50.70, 53.58), (3.30, 7.28), proj, px_per_km, 50),
    ]

    for pname, rings in provinces.items():
        fill, stroke = dso_prov_colors[pname]
        parts.append(f'<path d="{rings_to_svg_path(rings, proj)}" fill="{fill}" stroke="{stroke}" stroke-width="1.35"/>')

    for pname, meta in PROVINCE_LOCK_META.items():
        lx, ly = proj(*meta["label_ll"])
        parts.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" class="t-xs halo" fill="#0f172a">{esc(pname)}</text>')

    # Embedded regional DSO enclaves & private industrial GDS nodes
    enclaves = [
        ("Westland Infra N.V.", 51.99, 4.22, "#7c3aed", "Westland & Midden-Delfland (illustrative service-area anchor)", -10, -28),
        ("Coteq Netbeheer B.V.", 52.35, 6.67, "#dc2626", "Almelo, Oldenzaal & Goor (~60k E-EAN; net-op-net behind Enexis)", -58, 24),
        ("N.V. RENDO", 52.72, 6.48, "#ea580c", "Hoogeveen & Steenwijkerland (~36k E-EAN; OS Riegmeer enclave)", -112, -22),
        ("Chemelot GDS (USG)", 50.97, 5.82, "#0f172a", "Private Industrial GDS (Geleen; coupled to TenneT 150/380 kV)", -115, 22),
        ("EMMTEC GDS (Emmen)", 52.77, 6.93, "#0f172a", "Private Industrial Polymer/H2 GDS (coupled to BGM/EMW)", -120, 20),
        ("Delfzijl Oosterhorn GDS", 53.31, 6.96, "#0f172a", "Chemport Chemical Park GDS (Weiwerd HS/MS interface)", -135, -18),
    ]
    for name, lat, lon, col, _, dx, dy in enclaves:
        x, y = proj(lat, lon)
        parts.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="1.4" stroke-dasharray="3,2"/>')
        parts.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{col}" stroke="#ffffff" stroke-width="1.3"/>')
        parts.append(f'<line x1="{x}" y1="{y}" x2="{x + dx * 0.45:.1f}" y2="{y + dy:.1f}" stroke="{col}" stroke-width="1.1"/>')
        parts.append(f'<text x="{x + dx * 0.48:.1f}" y="{y + dy + 3:.1f}" class="t-xs halo" fill="{col}" font-weight="800">{esc(name)}</text>')

    parts.append("</g>")

    # Right-hand Concession Governance & Share Cards
    rx, rw = 654.0, 482.0
    parts.append(f'<rect x="{rx}" y="{my}" width="{rw}" height="{mh}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    parts.append(f'<text x="{rx + 18}" y="{my + 25}" class="t-kicker">SCHEMATIC REGIONAL SERVICE AREAS AND ENCLAVES</text>')
    parts.append(f'<text x="{rx + 18}" y="{my + 45}" class="t-h2">Public Distribution Concessions &amp; Net-op-Net Enclaves</text>')
    parts.append(f'<text x="{rx + 18}" y="{my + 62}" class="t-sm">Province fills are approximate service-area context, not legal concession boundaries</text>')

    cards = [
        ("Liander N.V. (Alliander)", "Regional network operator", "#059669", "#ecfdf5", "Noord-Holland, Gelderland, Flevoland, Friesland & parts of Zuid-Holland (Alphen/Leiden)."),
        ("Enexis Netbeheer B.V.", "2.990M E / 5.236M E+G (2025)", "#1d4ed8", "#eff6ff", "Groningen, Drenthe, Overijssel, Noord-Brabant & Limburg (119 HV/MS assessment records)."),
        ("Stedin Netbeheer B.V.", "Regional network operator", "#d97706", "#fffbeb", "Zuid-Holland (Rotterdam/The Hague), Utrecht, Zeeland, Amstelland & Kennemerland pockets."),
        ("Westland Infra N.V.", "Regional network operator", "#7c3aed", "#f5f3ff", "Westland and Midden-Delfland; site capacity and connection conditions require operator assessment."),
        ("Coteq Netbeheer B.V.", "Twente service areas", "#dc2626", "#fef2f2", "Net-op-net enclave fed via Enexis Almelo Mosterdpot, Almelo Urenco, Goor & Oldenzaal."),
        ("N.V. RENDO", "South Drenthe / North Overijssel", "#ea580c", "#fff7ed", "Hoogeveen (OS Riegmeer / Buitenvaart) & Steenwijk enclave coupled to Enexis/TenneT 110 kV."),
        ("TenneT TSO + Private GDS", "Transmission and private networks", "#0f172a", "#f8fafc", "National transmission context and separately regulated private industrial networks."),
    ]
    for i, (title, badge, col, bg, desc) in enumerate(cards):
        cy = my + 78 + i * 74
        parts.append(f'<rect x="{rx + 16}" y="{cy}" width="{rw - 32}" height="65" rx="7" fill="{bg}" stroke="#e2e8f0"/>')
        parts.append(f'<rect x="{rx + 16}" y="{cy}" width="5" height="65" rx="2.5" fill="{col}"/>')
        parts.append(f'<text x="{rx + 30}" y="{cy + 20}" class="t-lbl" fill="{col}">{esc(title)}</text>')
        parts.append(f'<text x="{rx + rw - 28}" y="{cy + 20}" text-anchor="end" class="t-xs f-mono" fill="#334155">{esc(badge)}</text>')
        for li, line in enumerate(wrap_text(desc, 80)):
            parts.append(f'<text x="{rx + 30}" y="{cy + 40 + li * 14}" class="t-sm" fill="{"#334155" if li == 0 else "#475569"}">{esc(line)}</text>')

    return svg_document(
        1160,
        760,
        "Figure 05 • Dutch Distribution Concessions & Enclaves",
        "Geography of the Six Dutch Regional DSOs (RNBs), Net-op-Net Enclaves & Industrial GDS",
        "Provincial boundaries are not concession polygons; operator areas, enclave rings and industrial anchors are schematic",
        "Sources: ACM Energiemonitor, EDSN C-AR Register, Netbeheer Nederland, Kadaster/CBS 2024 WFS & Enexis Bijlage 10.2-10.4.",
        "\n    ".join(parts),
    )


def build_fig09_enexis_119_substations_atlas(
    provinces: Dict[str, Any],
    stations: List[Dict[str, str]],
    clusters: List[Dict[str, str]],
) -> str:
    """Figure 09: Full Enexis 5-Province 119 OSM Switchyard Scarcity, Bay Shortage & Flex Atlas."""
    mx, my, mw, mh = 24.0, 94.0, 640.0, 628.0
    proj, px_per_km = make_projector(50.70, 53.58, 3.30, 7.28, mx, my, mw, mh, pad=18.0)

    parts: List[str] = [
        f'<clipPath id="clip-nl09"><rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10"/></clipPath>',
        f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10" fill="url(#sea-grad)" stroke="#cbd5e1"/>',
        f'<g clip-path="url(#clip-nl09)">',
        render_graticule_and_compass(mx, my, mw, mh, [51.0, 51.5, 52.0, 52.5, 53.0, 53.5], [3.5, 4.5, 5.5, 6.5], (50.70, 53.58), (3.30, 7.28), proj, px_per_km, 50),
    ]

    for pname, rings in provinces.items():
        is_enx = pname in ENEXIS_PROVINCES
        fill = "#eff6ff" if is_enx else "#e2e8f0"
        stroke = "#3b82f6" if is_enx else "#cbd5e1"
        sw = "1.5" if is_enx else "0.8"
        parts.append(f'<path d="{rings_to_svg_path(rings, proj)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    # Industrial clusters as dark slate squares
    for c in clusters:
        cx, cy = proj(float(c["lat_wgs84"]), float(c["lon_wgs84"]))
        parts.append(f'<rect x="{cx - 3.6}" y="{cy - 3.6}" width="7.2" height="7.2" fill="#0f172a" stroke="#ffffff" stroke-width="1" fill-opacity="0.78"/>')

    # Flex halos first, then station nodes & Tekort MS velden rings
    for r in stations:
        x, y = proj(float(r["lat_wgs84"]), float(r["lon_wgs84"]))
        flex_mwh = int(r["flex_need_2026_afname_mwh"]) + int(r["flex_need_2026_opwek_mwh"])
        if flex_mwh > 2000:
            hr = min(22.0, 5.0 + 0.045 * math.sqrt(flex_mwh))
            parts.append(f'<circle cx="{x}" cy="{y}" r="{hr:.1f}" fill="#0ea5e9" fill-opacity="0.16" stroke="#0284c7" stroke-width="0.8" stroke-opacity="0.55"/>')

    top_labels = {"BGN", "MRD", "GTB", "RSDB", "EHVW", "HPT", "HTBN", "VRY", "AMLU", "ZLH", "VVL10", "STD", "WWD", "MEP"}
    for r in stations:
        x, y = proj(float(r["lat_wgs84"]), float(r["lon_wgs84"]))
        code = r["bottleneck_id_afname"].split("-")[0]
        mw_def = float(r["deficit_1st_yr_km_afname_mw"])
        rad = min(8.2, 2.7 + 0.42 * math.sqrt(max(mw_def, 0.0)))
        col = station_status_color(r)
        parts.append(f'<circle cx="{x}" cy="{y}" r="{rad:.1f}" fill="{col}" stroke="#ffffff" stroke-width="1.0"/>')
        if "Tekort MS velden" in r["planned_measure"]:
            d = rad + 2.8
            parts.append(f'<polygon points="{x},{y - d:.1f} {x + d:.1f},{y} {x},{y + d:.1f} {x - d:.1f},{y}" fill="none" stroke="#f59e0b" stroke-width="1.5"/>')
        if code in top_labels:
            lbl = f"{code} ({mw_def:.0f}MW)" if mw_def >= 10 else code
            parts.append(f'<text x="{x + rad + 3:.1f}" y="{y + 3:.1f}" class="t-xs f-mono halo" fill="#0f172a">{esc(lbl)}</text>')

    parts.append("</g>")

    # Right-hand 5-Province Summary & Bottleneck Anatomy
    rx, rw = 682.0, 454.0
    parts.append(f'<rect x="{rx}" y="{my}" width="{rw}" height="246" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    parts.append(f'<text x="{rx + 16}" y="{my + 22}" class="t-kicker">ENEXIS 5-PROVINCE CENSUS (BIJLAGE 10.2–10.6)</text>')
    parts.append(f'<text x="{rx + 16}" y="{my + 41}" class="t-h2">Provincial Deficit &amp; Flexibility Breakdown (2026 → 2035)</text>')
    parts.append(f'<rect x="{rx + 12}" y="{my + 52}" width="{rw - 24}" height="22" rx="4" fill="#f1f5f9"/>')
    parts.append(f'<text x="{rx + 18}" y="{my + 67}" class="t-xs">PROVINCE (STN)</text>')
    parts.append(f'<text x="{rx + 216}" y="{my + 67}" text-anchor="end" class="t-xs">2026 MW</text>')
    parts.append(f'<text x="{rx + 292}" y="{my + 67}" text-anchor="end" class="t-xs">2035 MW</text>')
    parts.append(f'<text x="{rx + 372}" y="{my + 67}" text-anchor="end" class="t-xs">OPWEK 35</text>')
    parts.append(f'<text x="{rx + 438}" y="{my + 67}" text-anchor="end" class="t-xs">FLEX MWh</text>')

    prov_order = ["Noord-Brabant", "Limburg", "Overijssel", "Groningen", "Drenthe"]
    for idx, pv in enumerate(prov_order):
        sub = [s for s in stations if s["province"] == pv]
        a26 = sum(float(s["deficit_1st_yr_km_afname_mw"]) for s in sub if s["first_year_km_afname"] == "2026")
        a35 = sum(float(s["deficit_2035_km_afname_mw"]) for s in sub)
        o35 = sum(float(s["deficit_2035_km_opwek_mw"]) for s in sub)
        flx = sum(int(s["flex_need_2026_afname_mwh"]) + int(s["flex_need_2026_opwek_mwh"]) for s in sub)
        ry = my + 82 + idx * 27
        if idx % 2 == 1:
            parts.append(f'<rect x="{rx + 12}" y="{ry - 4}" width="{rw - 24}" height="24" rx="4" fill="#f8fafc"/>')
        parts.append(f'<text x="{rx + 18}" y="{ry + 12}" class="t-lbl">{pv} ({len(sub)})</text>')
        parts.append(f'<text x="{rx + 216}" y="{ry + 12}" text-anchor="end" class="t-xs f-mono" fill="#dc2626">{a26:,.1f}</text>')
        parts.append(f'<text x="{rx + 292}" y="{ry + 12}" text-anchor="end" class="t-xs f-mono" fill="#0f172a">{a35:,.1f}</text>')
        parts.append(f'<text x="{rx + 372}" y="{ry + 12}" text-anchor="end" class="t-xs f-mono" fill="#d97706">{o35:,.1f}</text>')
        parts.append(f'<text x="{rx + 438}" y="{ry + 12}" text-anchor="end" class="t-xs f-mono" fill="#0284c7">{flx:,}</text>')

    # Total row
    ty_tot = my + 82 + 5 * 27
    parts.append(f'<line x1="{rx + 12}" y1="{ty_tot - 4}" x2="{rx + rw - 12}" y2="{ty_tot - 4}" stroke="#94a3b8"/>')
    parts.append(f'<text x="{rx + 18}" y="{ty_tot + 13}" class="t-lbl" fill="#1d4ed8">Total Enexis (119)</text>')
    parts.append(f'<text x="{rx + 216}" y="{ty_tot + 13}" text-anchor="end" class="t-xs f-mono" font-weight="800" fill="#dc2626">1,252.6</text>')
    parts.append(f'<text x="{rx + 292}" y="{ty_tot + 13}" text-anchor="end" class="t-xs f-mono" font-weight="800">2,852.8</text>')
    parts.append(f'<text x="{rx + 372}" y="{ty_tot + 13}" text-anchor="end" class="t-xs f-mono" font-weight="800" fill="#d97706">2,228.3</text>')
    parts.append(f'<text x="{rx + 438}" y="{ty_tot + 13}" text-anchor="end" class="t-xs f-mono" font-weight="800" fill="#0284c7">596,385</text>')

    # Symbology & Hardware Findings Card
    sy = my + 260
    sh = mh - 260
    parts.append(f'<rect x="{rx}" y="{sy}" width="{rw}" height="{sh}" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>')
    parts.append(f'<text x="{rx + 16}" y="{sy + 23}" class="t-kicker">SPATIAL &amp; HARDWARE DIAGNOSTICS</text>')
    parts.append(f'<text x="{rx + 16}" y="{sy + 42}" class="t-h2">Why Local Openness Does Not Equal Connectability</text>')

    findings = [
        ("#dc2626", "36 Records with Local Enexis Scarcity", "33 of these 36 records also have upstream TenneT Fase 2 met CM in the dated IP snapshot; this is not a universal access ruling."),
        ("#2563eb", "82 Local Fase 0 Records with Upstream Scarcity", "82 of 83 local Fase 0 records also have TenneT Fase 2 met CM. Specific requests require assessment across network levels."),
        ("#f59e0b", "12 Stations with 'Tekort MS velden' (Bay Shortage)", "Amber diamonds indicate bay-shortage references. Dispatch cannot itself add bays, but other remedies need site-specific assessment."),
        ("#0284c7", "Cyan Halos = 2026 Congestion Flex Need (596,385 MWh)", "72.9% of all flex energy sits in Noord-Brabant (Moerdijk 124.5 GWh, Geertruidenberg 67.0 GWh, Roosendaal 61.7 GWh)."),
        ("#0f172a", "20 Authored Industrial Estimates (+9,640 MW)", "Dark squares are illustrative anchors; MW totals and domain allocations are author estimates pending row-level verification."),
    ]
    for i, (col, head, body) in enumerate(findings):
        fy = sy + 56 + i * 60
        parts.append(f'<rect x="{rx + 14}" y="{fy}" width="{rw - 28}" height="52" rx="6" fill="#ffffff" stroke="#e2e8f0"/>')
        parts.append(f'<circle cx="{rx + 28}" cy="{fy + 18}" r="5.5" fill="{col}"/>')
        parts.append(f'<text x="{rx + 40}" y="{fy + 21}" class="t-lbl" fill="#0f172a">{esc(head)}</text>')
        for li, line in enumerate(wrap_text(body, 80)):
            parts.append(f'<text x="{rx + 40}" y="{fy + 36 + li * 11}" class="t-xs" fill="{"#475569" if li == 0 else "#64748b"}">{esc(line)}</text>')

    return svg_document(
        1160,
        780,
        "Figure 09 • Enexis Master Substation GIS Atlas",
        "119 Mapped Station Records, Illustrative Industrial Anchors and Flex Halos",
        "Mapped anchors sized by non-coincident planning deficits; halos show theoretical annual flex after planned investment, not event duration",
        "Sources: Enexis IP2026, OSM and PDOK. Provincial containment uses up to 150 m tolerance; surveyed position and electrical adjacency are not verified.",
        "\n    ".join(parts),
    )


def build_fig10_regio_zuid_atlas(
    provinces: Dict[str, Any],
    stations: List[Dict[str, str]],
    clusters: List[Dict[str, str]],
) -> str:
    """Figure 10: High-Detail Regional GIS Zoom — Regio Zuid (Noord-Brabant & Limburg)."""
    mx, my, mw, mh = 24.0, 94.0, 680.0, 540.0
    proj, px_per_km = make_projector(50.72, 51.86, 4.16, 6.26, mx, my, mw, mh, pad=18.0)

    parts: List[str] = [
        f'<clipPath id="clip-zuid"><rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10"/></clipPath>',
        f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10" fill="#eef4f9" stroke="#cbd5e1"/>',
        f'<g clip-path="url(#clip-zuid)">',
        render_graticule_and_compass(mx, my, mw, mh, [50.8, 51.0, 51.2, 51.4, 51.6, 51.8], [4.5, 5.0, 5.5, 6.0], (50.72, 51.86), (4.16, 6.26), proj, px_per_km, 25),
    ]

    for pname, rings in provinces.items():
        is_target = pname in {"Noord-Brabant", "Limburg"}
        fill = "#dbeafe" if pname == "Noord-Brabant" else ("#e0e7ff" if pname == "Limburg" else "#e2e8f0")
        stroke = "#1d4ed8" if is_target else "#cbd5e1"
        sw = "1.8" if is_target else "0.9"
        parts.append(f'<path d="{rings_to_svg_path(rings, proj)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    # TenneT 380 kV corridors across Regio Zuid
    for n1, n2 in TENNET_380KV_EDGES:
        x1, y1 = proj(*TENNET_380KV_NODES[n1])
        x2, y2 = proj(*TENNET_380KV_NODES[n2])
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#991b1b" stroke-width="2.3" stroke-opacity="0.65" stroke-dasharray="6,3"/>')

    # Industrial clusters in Noord-Brabant & Limburg
    zuid_clusters = [c for c in clusters if c["province"] in {"Noord-Brabant", "Limburg"}]
    for c in zuid_clusters:
        cx, cy = proj(float(c["lat_wgs84"]), float(c["lon_wgs84"]))
        parts.append(f'<rect x="{cx - 4.5}" y="{cy - 4.5}" width="9" height="9" fill="#0f172a" stroke="#ffffff" stroke-width="1.1"/>')

    # 61 Southern substations; labels are drawn after all markers so none are covered.
    zuid_stations = [s for s in stations if s["province"] in {"Noord-Brabant", "Limburg"}]
    highlight_codes = {"MRD", "GTB", "OST", "RSDB", "EHVW", "EHVN", "HPT", "HTBN", "BOZ", "MH", "BGN", "VRY", "eh", "WT", "GTH", "HMT", "TWS", "MBT"}
    pending: List[Tuple[float, float, float, str, float]] = []
    for r in zuid_stations:
        x, y = proj(float(r["lat_wgs84"]), float(r["lon_wgs84"]))
        code = r["bottleneck_id_afname"].split("-")[0]
        mw_def = float(r["deficit_1st_yr_km_afname_mw"])
        flex_mwh = int(r["flex_need_2026_afname_mwh"]) + int(r["flex_need_2026_opwek_mwh"])
        if flex_mwh > 2000:
            hr = min(26.0, 6.0 + 0.052 * math.sqrt(flex_mwh))
            parts.append(f'<circle cx="{x}" cy="{y}" r="{hr:.1f}" fill="#0ea5e9" fill-opacity="0.18" stroke="#0284c7" stroke-width="0.9"/>')
        rad = min(9.0, 3.2 + 0.48 * math.sqrt(max(mw_def, 0.0)))
        parts.append(f'<circle cx="{x}" cy="{y}" r="{rad:.1f}" fill="{station_status_color(r)}" stroke="#ffffff" stroke-width="1.1"/>')
        if "Tekort MS velden" in r["planned_measure"]:
            d = rad + 3.0
            parts.append(f'<polygon points="{x},{y - d:.1f} {x + d:.1f},{y} {x},{y + d:.1f} {x - d:.1f},{y}" fill="none" stroke="#f59e0b" stroke-width="1.6"/>')
        if mw_def >= 12.0 or code in highlight_codes:
            pending.append((x, y, rad, f"{code} {mw_def:.1f}MW", mw_def))

    frame = (mx + 4, my + 4, mx + mw - 4, my + mh - 4)
    taken: List[Box] = []
    labels = place_station_labels(pending, taken, frame)
    for c in zuid_clusters:
        cx, cy = proj(float(c["lat_wgs84"]), float(c["lon_wgs84"]))
        lbl = cluster_map_label(c)
        lx, ly, anchor = place_label(cx, cy, lbl, 5.2, taken, CLUSTER_LABEL_OFFSETS, frame)
        labels.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" class="t-xs halo" fill="#334155">{esc(lbl)}</text>')
    parts.extend(labels)
    parts.append("</g>")

    # Right-hand Top Southern Bottlenecks & Hubs Panel
    rx, rw = 720.0, 416.0
    parts.append(f'<rect x="{rx}" y="{my}" width="{rw}" height="{mh}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    parts.append(f'<text x="{rx + 16}" y="{my + 23}" class="t-kicker">REGIO ZUID EPICENTER (61 STATIONS • 947.7 MW DEFICIT)</text>')
    parts.append(f'<text x="{rx + 16}" y="{my + 42}" class="t-h2">Noord-Brabant (34) &amp; Limburg (27) Critical Nodes</text>')
    parts.append(f'<text x="{rx + 16}" y="{my + 58}" class="t-sm">75.7% of Enexis 2026 MW deficit &amp; 82.8% of 2026 flex volume (493.9 GWh)</text>')

    top_zuid = sorted(zuid_stations, key=lambda s: -float(s["deficit_1st_yr_km_afname_mw"]))[:11]
    parts.append(f'<rect x="{rx + 12}" y="{my + 68}" width="{rw - 24}" height="21" rx="4" fill="#f1f5f9"/>')
    parts.append(f'<text x="{rx + 18}" y="{my + 82}" class="t-xs">STATION (CODE)</text>')
    parts.append(f'<text x="{rx + 238}" y="{my + 82}" text-anchor="end" class="t-xs">DEF 26</text>')
    parts.append(f'<text x="{rx + 306}" y="{my + 82}" text-anchor="end" class="t-xs">DEF 35</text>')
    parts.append(f'<text x="{rx + 398}" y="{my + 82}" text-anchor="end" class="t-xs">2026 FLEX</text>')

    for idx, st in enumerate(top_zuid):
        ry = my + 95 + idx * 26
        code = st["bottleneck_id_afname"].split("-")[0]
        sname = clip_text(st["station_name"], 24)
        d1 = float(st["deficit_1st_yr_km_afname_mw"])
        d35 = float(st["deficit_2035_km_afname_mw"])
        flx = int(st["flex_need_2026_afname_mwh"]) + int(st["flex_need_2026_opwek_mwh"])
        if idx % 2 == 1:
            parts.append(f'<rect x="{rx + 12}" y="{ry - 4}" width="{rw - 24}" height="23" rx="3" fill="#f8fafc"/>')
        parts.append(f'<text x="{rx + 18}" y="{ry + 11}" class="t-xs" fill="#0f172a" font-weight="700">{esc(sname)} ({esc(code)})</text>')
        parts.append(f'<text x="{rx + 238}" y="{ry + 11}" text-anchor="end" class="t-xs f-mono" fill="#dc2626">{d1:.1f} MW</text>')
        parts.append(f'<text x="{rx + 306}" y="{ry + 11}" text-anchor="end" class="t-xs f-mono">{d35:.1f} MW</text>')
        parts.append(f'<text x="{rx + 398}" y="{ry + 11}" text-anchor="end" class="t-xs f-mono" fill="#0284c7">{flx:,} MWh</text>')

    # Regional Insights Box
    iy = my + 390
    parts.append(f'<rect x="{rx + 12}" y="{iy}" width="{rw - 24}" height="136" rx="7" fill="#eff6ff" stroke="#bfdbfe"/>')
    parts.append(f'<text x="{rx + 22}" y="{iy + 19}" class="t-xs" fill="#1d4ed8">PLANNING STATISTICS AND QUALIFIED PROJECT CONTEXT</text>')
    bullets = [
        "• Buggenum* (BGN, LI): #1 Enexis MW deficit (119.2 -> 151.9 MW).",
        "• Moerdijk (MRD, NB): #1 Enexis flex volume (124,516 MWh/yr in 2026).",
        "• Smart Energy Hubs: Pannenweg II (Weert, 1st Enexis GTO) & Hapert (18 firms).",
        "• Chemelot industrial-cluster totals are author estimates requiring verification;",
        "  +1,000 MW is an assumed pipeline value, not committed coincident grid demand.",
        "• Brainport project status and local connection capacity need dated operator evidence.",
    ]
    for b_i, line in enumerate(bullets):
        parts.append(f'<text x="{rx + 22}" y="{iy + 37 + b_i * 16}" class="t-xs" fill="#1e293b">{esc(line)}</text>')

    return svg_document(
        1160,
        690,
        "Figure 10 • Regional GIS Zoom: Regio Zuid",
        "Noord-Brabant & Limburg Scarcity Epicenter: 61 Substations & Southern Industrial Corridors",
        "Mapped anchors and schematic corridors; industrial MW are author estimates and station values are planning forecasts",
        "Sources: Enexis IP 2026-2035 (Bijlage 10.2-10.6), Kadaster/CBS 2024 WFS, OpenStreetMap Switchyards & Provincial pMIEK / CES 3.0.",
        "\n    ".join(parts),
    )


def build_fig11_regio_noord_atlas(
    provinces: Dict[str, Any],
    stations: List[Dict[str, str]],
    clusters: List[Dict[str, str]],
) -> str:
    """Figure 11: High-Detail Regional GIS Zoom — Regio Noord (Groningen, Drenthe & Overijssel)."""
    mx, my, mw, mh = 24.0, 94.0, 650.0, 586.0
    proj, px_per_km = make_projector(52.10, 53.56, 5.74, 7.26, mx, my, mw, mh, pad=18.0)

    parts: List[str] = [
        f'<clipPath id="clip-noord"><rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10"/></clipPath>',
        f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10" fill="url(#sea-grad)" stroke="#cbd5e1"/>',
        f'<g clip-path="url(#clip-noord)">',
        render_graticule_and_compass(mx, my, mw, mh, [52.2, 52.5, 52.8, 53.1, 53.4], [6.0, 6.4, 6.8, 7.2], (52.10, 53.56), (5.74, 7.26), proj, px_per_km, 25),
    ]

    prov_fills = {"Groningen": "#dbeafe", "Drenthe": "#e0f2fe", "Overijssel": "#e0e7ff"}
    for pname, rings in provinces.items():
        is_target = pname in prov_fills
        fill = prov_fills.get(pname, "#e2e8f0")
        stroke = "#1d4ed8" if is_target else "#cbd5e1"
        sw = "1.8" if is_target else "0.9"
        parts.append(f'<path d="{rings_to_svg_path(rings, proj)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    for n1, n2 in TENNET_380KV_EDGES:
        x1, y1 = proj(*TENNET_380KV_NODES[n1])
        x2, y2 = proj(*TENNET_380KV_NODES[n2])
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#991b1b" stroke-width="2.2" stroke-opacity="0.65" stroke-dasharray="6,3"/>')

    # Zwolle ZLH <-> ZLF MS tie highlight
    noord_stations = [s for s in stations if s["province"] in {"Groningen", "Drenthe", "Overijssel"}]
    by_code = {s["bottleneck_id_afname"].split("-")[0]: s for s in noord_stations}
    if "ZLH" in by_code and "ZLF" in by_code:
        zx1, zy1 = proj(float(by_code["ZLH"]["lat_wgs84"]), float(by_code["ZLH"]["lon_wgs84"]))
        zx2, zy2 = proj(float(by_code["ZLF"]["lat_wgs84"]), float(by_code["ZLF"]["lon_wgs84"]))
        parts.append(f'<line x1="{zx1}" y1="{zy1}" x2="{zx2}" y2="{zy2}" stroke="#059669" stroke-width="3.0"/>')

    noord_clusters = [c for c in clusters if c["province"] in {"Groningen", "Drenthe", "Overijssel"}]
    for c in noord_clusters:
        cx, cy = proj(float(c["lat_wgs84"]), float(c["lon_wgs84"]))
        parts.append(f'<rect x="{cx - 4.3}" y="{cy - 4.3}" width="8.6" height="8.6" fill="#0f172a" stroke="#ffffff" stroke-width="1.1"/>')

    # Labels are drawn after all markers so none are covered.
    key_codes = {"VVL10", "STD", "WWD", "WSR", "MSKZ", "MEP", "VND", "HGV", "EMW", "BGM", "ZLH", "ZLF", "AMLU", "AMLM", "OMD", "ODZ", "GO", "SW"}
    pending: List[Tuple[float, float, float, str, float]] = []
    for r in noord_stations:
        x, y = proj(float(r["lat_wgs84"]), float(r["lon_wgs84"]))
        code = r["bottleneck_id_afname"].split("-")[0]
        mw_def = float(r["deficit_1st_yr_km_afname_mw"])
        flex_mwh = int(r["flex_need_2026_afname_mwh"]) + int(r["flex_need_2026_opwek_mwh"])
        if flex_mwh > 1500:
            hr = min(22.0, 5.5 + 0.055 * math.sqrt(flex_mwh))
            parts.append(f'<circle cx="{x}" cy="{y}" r="{hr:.1f}" fill="#0ea5e9" fill-opacity="0.18" stroke="#0284c7" stroke-width="0.9"/>')
        rad = min(8.5, 3.0 + 0.48 * math.sqrt(max(mw_def, 0.0)))
        parts.append(f'<circle cx="{x}" cy="{y}" r="{rad:.1f}" fill="{station_status_color(r)}" stroke="#ffffff" stroke-width="1.1"/>')
        if "Net-op-net enclave:" in r["planned_measure"]:
            parts.append(f'<circle cx="{x}" cy="{y}" r="{rad + 3.6:.1f}" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="3,2"/>')
        if mw_def >= 8.0 or code in key_codes:
            encl = " [Enclave]" if "Net-op-net enclave:" in r["planned_measure"] else ""
            pending.append((x, y, rad, f"{code} {mw_def:.1f}MW{encl}", mw_def))

    frame = (mx + 4, my + 4, mx + mw - 4, my + mh - 4)
    taken: List[Box] = []
    labels = place_station_labels(pending, taken, frame)
    for c in noord_clusters:
        cx, cy = proj(float(c["lat_wgs84"]), float(c["lon_wgs84"]))
        lbl = cluster_map_label(c)
        lx, ly, anchor = place_label(cx, cy, lbl, 5.2, taken, CLUSTER_LABEL_OFFSETS, frame)
        labels.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" class="t-xs halo" fill="#334155">{esc(lbl)}</text>')
    parts.extend(labels)
    parts.append("</g>")

    # Right-hand Northern Table & Enclave/Solar/DistFlow Callouts
    rx, rw = 690.0, 446.0
    parts.append(f'<rect x="{rx}" y="{my}" width="{rw}" height="{mh}" rx="10" fill="#ffffff" stroke="#cbd5e1"/>')
    parts.append(f'<text x="{rx + 16}" y="{my + 23}" class="t-kicker" style="letter-spacing: 0.02em">REGIO NOORD (58 RECORDS • 304.9 MW AFNAME • 525.7 MW OPWEK \'35)</text>')
    parts.append(f'<text x="{rx + 16}" y="{my + 42}" class="t-h2">Groningen (15), Drenthe (12) &amp; Overijssel (31) Nodes</text>')
    parts.append(f'<text x="{rx + 16}" y="{my + 58}" class="t-sm">110/220/380 kV interface, solar export corridors &amp; Coteq/RENDO enclaves</text>')

    top_noord = sorted(noord_stations, key=lambda s: -(float(s["deficit_1st_yr_km_afname_mw"]) + 0.25 * float(s["deficit_2035_km_opwek_mw"])))[:11]
    parts.append(f'<rect x="{rx + 12}" y="{my + 68}" width="{rw - 24}" height="21" rx="4" fill="#f1f5f9"/>')
    parts.append(f'<text x="{rx + 18}" y="{my + 82}" class="t-xs">STATION (CODE)</text>')
    parts.append(f'<text x="{rx + 240}" y="{my + 82}" text-anchor="end" class="t-xs">AFN 26</text>')
    parts.append(f'<text x="{rx + 314}" y="{my + 82}" text-anchor="end" class="t-xs">OPW 35</text>')
    parts.append(f'<text x="{rx + 426}" y="{my + 82}" text-anchor="end" class="t-xs">2026 FLEX</text>')

    for idx, st in enumerate(top_noord):
        ry = my + 95 + idx * 26
        code = st["bottleneck_id_afname"].split("-")[0]
        sname = clip_text(st["station_name"], 24)
        d1 = float(st["deficit_1st_yr_km_afname_mw"])
        o35 = float(st["deficit_2035_km_opwek_mw"])
        flx = int(st["flex_need_2026_afname_mwh"]) + int(st["flex_need_2026_opwek_mwh"])
        if idx % 2 == 1:
            parts.append(f'<rect x="{rx + 12}" y="{ry - 4}" width="{rw - 24}" height="23" rx="3" fill="#f8fafc"/>')
        parts.append(f'<text x="{rx + 18}" y="{ry + 11}" class="t-xs" fill="#0f172a" font-weight="700">{esc(sname)} ({esc(code)})</text>')
        parts.append(f'<text x="{rx + 240}" y="{ry + 11}" text-anchor="end" class="t-xs f-mono" fill="#dc2626">{d1:.1f} MW</text>')
        parts.append(f'<text x="{rx + 314}" y="{ry + 11}" text-anchor="end" class="t-xs f-mono" fill="#d97706">{o35:.1f} MW</text>')
        parts.append(f'<text x="{rx + 426}" y="{ry + 11}" text-anchor="end" class="t-xs f-mono" fill="#0284c7">{flx:,} MWh</text>')

    iy = my + 390
    parts.append(f'<rect x="{rx + 12}" y="{iy}" width="{rw - 24}" height="182" rx="7" fill="#f8fafc" stroke="#cbd5e1"/>')
    parts.append(f'<text x="{rx + 22}" y="{iy + 19}" class="t-xs" fill="#1d4ed8">NORTHERN TOPOLOGY, SOLAR &amp; ENCLAVE HIGHLIGHTS</text>')
    nbullets = [
        "• Vierverlaten (VVL10/20): Co-located 10 kV & customer-owned 20 kV busbars;",
        "  VVL10 flex surges from 22,257 MWh ('26) to 99,179 MWh in 2030.",
        "• Musselkanaal project and commissioning status require dated operator evidence.",
        "• Net-op-Net Enclaves (purple rings): Coteq fed via AMLM, AMLU, GO & ODZ;",
        "  N.V. RENDO fed via Hoogeveen (HGV / OS Riegmeer) & Steenwijk (SW).",
        "• Drenthe Solar Belt: Opwek deficit climbs from 25.9 MW ('26) to 273.9 MW ('35).",
        "• Green ZLH/ZLF tie is a synthetic benchmark overlay, not a verified cable route;",
        "  112.8% -> 67.5% loading is modeled; a 14.7 MW CEURZ cap is unverified.",
    ]
    for b_i, line in enumerate(nbullets):
        parts.append(f'<text x="{rx + 22}" y="{iy + 38 + b_i * 17}" class="t-xs" fill="#1e293b">{esc(line)}</text>')

    return svg_document(
        1160,
        740,
        "Figure 11 • Regional GIS Zoom: Regio Noord",
        "Groningen, Drenthe & Overijssel: 58 Station Records, Solar Belt & Net-op-Net Enclaves",
        "Mapped anchors with schematic corridors/enclaves; ZLH/ZLF tie is synthetic and industrial MW are author estimates",
        "Sources: Enexis IP2026, OSM and PDOK. Enclave markers are context, not surveyed boundaries or verified electrical topology.",
        "\n    ".join(parts),
    )


def generate_cartographic_figures(out_dir: Path = FIGURES_DIR) -> List[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    provinces, stations, clusters = load_spatial_datasets()
    specs = [
        ("fig01_nl_12_provinces_scarcity_and_380kv_map.svg", build_fig01_nl_12_provinces_map(provinces, stations)),
        ("fig05_nl_dso_concession_geography_map.svg", build_fig05_nl_dso_concession_map(provinces)),
        ("fig09_enexis_full_119_osm_substations_atlas.svg", build_fig09_enexis_119_substations_atlas(provinces, stations, clusters)),
        ("fig10_regio_zuid_brabant_limburg_atlas.svg", build_fig10_regio_zuid_atlas(provinces, stations, clusters)),
        ("fig11_regio_noord_gr_dr_ov_atlas.svg", build_fig11_regio_noord_atlas(provinces, stations, clusters)),
    ]
    written: List[Path] = []
    for fname, content in specs:
        p = out_dir / fname
        p.write_text(content, encoding="utf-8", newline="\n")
        written.append(p)
    return written
