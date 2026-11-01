"""
Generates the self-contained, zero-CDN, publication-grade interactive HTML demonstration:
  - `index.html`

Embeds planning data, authored scenarios and Kadaster/CBS PDOK geometry from:
  1. `data/enexis_hs_ms_stations_ip2026_matrix.csv` (119 HS/MS station assessment records /
     118 physical substations from Enexis Definitief Investeringsplan 2026-2035 Bijlage 10.2-10.11,
     geocoded via PDOK BAG/NWB/CBS in EPSG:4326 and EPSG:28992).
  2. `data/enexis_grootverbruikers_industrial_clusters.csv` (20 regional industrial clusters
     with explicit grid_operator_domain, authored, unvalidated industrial ranges, and PDOK coordinates).
  3. `data/nl_provinces_pdok_cbs_2024.json` (12 official Dutch province polygons from
     Kadaster/CBS Gebiedsindelingen 2024 WFS).
  4. `src/html_demo_assets.py` (self-contained CSS, source evidence ledger,
     and provincial summaries with evidence limitations).
"""

from __future__ import annotations

from html_readability import readable_page

import csv
import json
import math
from pathlib import Path

from congestion_evidence_ledger import build_congestion_json_payload
from congestion_simulators_js import SHARED_CONGESTION_SIM_JS
from link_policy import SOURCE_LINK_JS
from html_congestion_assets import build_congestion_section_html
from html_delight_css import HEAD_DELIGHT_TAGS, STUDIO_MODALS_HTML, UTILITY_BAR_HTML
from html_delight_engine_js import DELIGHT_ENGINE_JS
from html_demo_assets import AUDIT_LEDGER, INLINE_CSS, PROVINCE_SUMMARIES
from html_energy_market_assets import (
    EDSN_PLATFORMS,
    MARKET_ENTITIES,
    build_market_section_html,
)
from html_i18n_assets import I18N_BUNDLE
from html_schema_and_solutions_assets import (
    DATASET_SCHEMAS,
    EXTRA_INNOVATION_AUDIT_ENTRIES,
    GLOSSARY_TERMS,
    IP2026_PDF_URL,
    SOLUTIONS_CATALOG,
)

ENEXIS_PROVINCES = {"Groningen", "Drenthe", "Overijssel", "Noord-Brabant", "Limburg"}

# Aspect-ratio-preserving Equirectangular projection centered at phi_0 = 52.145 deg N
LAT_MIN, LAT_MAX = 50.72, 53.57
LON_MIN, LON_MAX = 3.30, 7.26
COS_PHI0 = math.cos(math.radians(52.145))  # 0.6136642
PX_PER_DEG_LAT = 650.0 / (LAT_MAX - LAT_MIN)  # 228.0702 px/deg
SVG_X0 = 33.0
SVG_Y_BOTTOM = 685.0


def project_lat_lon(lat: float, lon: float) -> tuple[float, float]:
    x = SVG_X0 + (lon - LON_MIN) * COS_PHI0 * PX_PER_DEG_LAT
    y = SVG_Y_BOTTOM - (lat - LAT_MIN) * PX_PER_DEG_LAT
    return round(x, 1), round(y, 1)


def rings_to_svg_path(rings: list[list[list[float]]]) -> str:
    parts = []
    for ring in rings:
        if not ring:
            continue
        pts = [project_lat_lon(pt[1], pt[0]) for pt in ring]
        cmd = f"M{pts[0][0]},{pts[0][1]} " + " ".join(f"L{x},{y}" for x, y in pts[1:]) + " Z"
        parts.append(cmd)
    return " ".join(parts)


def build_html() -> None:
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

    full_audit_ledger = AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES
    schema_json_path = base_dir / "data" / "enexis_v2_data_schema_and_lineage.json"
    schema_json_path.write_text(
        json.dumps(DATASET_SCHEMAS, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n"
    )

    # Verify exact 1:1 column parity between CSV headers and DATASET_SCHEMAS
    assert list(st_rows[0].keys()) == [c["name"] for c in DATASET_SCHEMAS["stations_matrix"]["columns"]]
    assert list(cl_rows[0].keys()) == [c["name"] for c in DATASET_SCHEMAS["industrial_clusters"]["columns"]]

    stations_data = []
    for r in st_rows:
        f26a = int(r["flex_need_2026_afname_mwh"])
        f26o = int(r["flex_need_2026_opwek_mwh"])
        f30a = int(r["flex_need_2030_afname_mwh"])
        f30o = int(r["flex_need_2030_opwek_mwh"])
        f35a = int(r["flex_need_2035_afname_mwh"])
        f35o = int(r["flex_need_2035_opwek_mwh"])
        lat = float(r["lat_wgs84"])
        lon = float(r["lon_wgs84"])
        sx, sy = project_lat_lon(lat, lon)
        # Deterministic pixel offset for co-located Vierverlaten 10 & Vierverlaten 20
        dx, dy = 0.0, 0.0
        if r["station_name"] == "Vierverlaten 10":
            dx, dy = -5.5, -3.5
        elif r["station_name"] == "Vierverlaten 20":
            dx, dy = 5.5, 3.5

        stations_data.append(
            {
                "province": r["province"],
                "name": r["station_name"],
                "voltage": r["voltage_kv"],
                "id_a": r["bottleneck_id_afname"],
                "id_o": r["bottleneck_id_opwek"],
                "yr_a": r["first_year_km_afname"],
                "yr_o": r["first_year_km_opwek"],
                "def_1st_a": float(r["deficit_1st_yr_km_afname_mw"]),
                "def_1st_o": float(r["deficit_1st_yr_km_opwek_mw"]),
                "def_2035_a": float(r["deficit_2035_km_afname_mw"]),
                "def_2035_o": float(r["deficit_2035_km_opwek_mw"]),
                "enexis_a": r["enexis_scarcity_afname"],
                "enexis_o": r["enexis_scarcity_opwek"],
                "tennet_a": r["tennet_scarcity_afname"],
                "tennet_o": r["tennet_scarcity_opwek"],
                "flex_2026_a": f26a,
                "flex_2026_o": f26o,
                "flex_2026": f26a + f26o,
                "flex_2030_a": f30a,
                "flex_2030_o": f30o,
                "flex_2030": f30a + f30o,
                "flex_2035_a": f35a,
                "flex_2035_o": f35o,
                "flex_2035": f35a + f35o,
                "inv_ids": r["investment_ids"],
                "inv_status": r["investment_status"],
                "ibn": r["joint_ibn_year"],
                "measure": r["planned_measure"],
                "lat": lat,
                "lon": lon,
                "rd_x": float(r["rd_x_m"]),
                "rd_y": float(r["rd_y_m"]),
                "provenance": r["coord_provenance"],
                "svg_x": round(sx + dx, 1),
                "svg_y": round(sy + dy, 1),
                "anchor_x": sx,
                "anchor_y": sy,
            }
        )

    # Verify exact numerical parity between CSV rows and PROVINCE_SUMMARIES
    for prov_name, psum in PROVINCE_SUMMARIES.items():
        pr = [s for s in stations_data if s["province"] == prov_name]
        assert sum(s["flex_2026_a"] for s in pr) == psum["flex_2026_a"]
        assert sum(s["flex_2026_o"] for s in pr) == psum["flex_2026_o"]
        assert sum(s["flex_2030_a"] for s in pr) == psum["flex_2030_a"]
        assert sum(s["flex_2030_o"] for s in pr) == psum["flex_2030_o"]
        assert sum(s["flex_2035_a"] for s in pr) == psum["flex_2035_a"]
        assert sum(s["flex_2035_o"] for s in pr) == psum["flex_2035_o"]

    clusters_data = []
    for r in cl_rows:
        lat = float(r["lat_wgs84"])
        lon = float(r["lon_wgs84"])
        cx, cy = project_lat_lon(lat, lon)
        clusters_data.append(
            {
                "province": r["province"],
                "name": r["cluster_or_park_name"],
                "municipality": r["municipality"],
                "facilities": r["key_industrial_facilities"],
                "sector": r["sector_sbi"],
                "tier": r["connection_tier"],
                "domain": r["grid_operator_domain"],
                "exist_mw": float(r["existing_load_mw_est"]),
                "exist_range": r["est_existing_load_mw_range"],
                "method_note": r["estimation_methodology_note"],
                "add_mw": float(r["electrification_add_mw_2030_2035"]),
                "psi": float(r["process_co2_fraction_psi"]),
                "ef": float(r["fuel_ef_kg_per_gj"]),
                "tech": r["primary_decarbonization_tech"],
                "stations": r["coupled_enexis_tennet_stations"],
                "notes": r["status_2024_2026_notes"],
                "sources": r["data_sources"],
                "lat": lat,
                "lon": lon,
                "rd_x": float(r["rd_x_m"]),
                "rd_y": float(r["rd_y_m"]),
                "provenance": r["coord_provenance"],
                "svg_x": cx,
                "svg_y": cy,
            }
        )

    # Build WGS84 cartographic graticule (parallels 51.0-53.5N, meridians 3.5-7.0E)
    graticule_parts = []
    for glat in (51.0, 51.5, 52.0, 52.5, 53.0, 53.5):
        gx1, gy = project_lat_lon(glat, LON_MIN)
        gx2, _ = project_lat_lon(glat, LON_MAX)
        graticule_parts.append(
            f'<line x1="0" y1="{gy}" x2="620" y2="{gy}" stroke="var(--map-graticule)" stroke-width="0.8" stroke-dasharray="2,4" />'
            f'<text x="614" y="{round(gy - 3, 1)}" fill="var(--muted)" font-size="8.5" text-anchor="end" opacity="0.72" pointer-events="none">{glat:.1f}°N</text>'
        )
    for glon in (3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0):
        gx, _ = project_lat_lon(LAT_MIN, glon)
        graticule_parts.append(
            f'<line x1="{gx}" y1="0" x2="{gx}" y2="720" stroke="var(--map-graticule)" stroke-width="0.8" stroke-dasharray="2,4" />'
            f'<text x="{round(gx + 2, 1)}" y="11" fill="var(--muted)" font-size="8.5" opacity="0.72" pointer-events="none">{glon:.1f}°E</text>'
        )
    graticule_svg = "\n".join(graticule_parts)

    # Build official PDOK CBS SVG paths & bounding viewBoxes per province (cohesive cartographic styling)
    non_enexis_svg = []
    enexis_svg = []
    prov_viewboxes = {"ALL": [0, 0, 620, 720]}

    for pname, rings in prov_geo.items():
        path_d = rings_to_svg_path(rings)
        all_pts = [project_lat_lon(pt[1], pt[0]) for ring in rings for pt in ring]
        min_x = min(p[0] for p in all_pts)
        max_x = max(p[0] for p in all_pts)
        min_y = min(p[1] for p in all_pts)
        max_y = max(p[1] for p in all_pts)
        cx = round((min_x + max_x) / 2, 1)
        cy = round((min_y + max_y) / 2, 1)

        if pname in ENEXIS_PROVINCES:
            pad = 24
            vb_w = max(140, round(max_x - min_x + 2 * pad, 1))
            vb_h = max(140, round(max_y - min_y + 2 * pad, 1))
            prov_viewboxes[pname] = [round(min_x - pad, 1), round(min_y - pad, 1), vb_w, vb_h]
            enexis_svg.append(
                f'<path id="prov-path-{pname}" d="{path_d}" stroke-width="1.25" '
                f'class="prov-path" tabindex="0" role="button" '
                f'aria-label="Inspect Enexis province {pname}" '
                f'data-action="select-province" data-prov="{pname}" />'
            )
            label_y = cy + (18 if pname == "Limburg" else 0)
            enexis_svg.append(
                f'<text x="{cx}" y="{label_y}" fill="var(--map-label)" stroke="var(--map-label-halo)" stroke-width="2.8" '
                f'style="paint-order:stroke;" font-size="10" font-weight="600" letter-spacing="0.06em" '
                f'text-anchor="middle" pointer-events="none" opacity="0.92">{pname.upper()}</text>'
            )
        else:
            dso_lbl = "Liander" if pname in ("Friesland", "Noord-Holland", "Flevoland", "Gelderland") else "Stedin"
            non_enexis_svg.append(
                f'<path d="{path_d}" class="non-enexis-path" fill-opacity="0.65" stroke-width="1.0" />'
                f'<text x="{cx}" y="{cy}" fill="var(--muted)" font-size="9" font-weight="500" text-anchor="middle" pointer-events="none" opacity="0.78">{pname} ({dso_lbl})</text>'
            )

    # TenneT 380kV schematic lines anchored to actual station coordinates
    st_by_name = {s["name"]: s for s in stations_data}
    ehv_links = [
        ("Eemshaven Oost", "Meeden"),
        ("Meeden", "Vierverlaten 20"),
        ("Meeden", "Zwolle Hessenweg"),
        ("Zwolle Hessenweg", "Hengelo Weideweg"),
        ("Moerdijk", "Geertruidenberg"),
        ("Geertruidenberg", "Eindhoven Oost"),
        ("Eindhoven Oost", "Maasbracht"),
    ]
    ehv_svg = "\n".join(
        f'<line x1="{st_by_name[a]["anchor_x"]}" y1="{st_by_name[a]["anchor_y"]}" '
        f'x2="{st_by_name[b]["anchor_x"]}" y2="{st_by_name[b]["anchor_y"]}" />'
        for a, b in ehv_links
    )
    market_section_html = build_market_section_html(prov_geo, standalone=False)
    congestion_section_html = build_congestion_section_html(prov_geo, standalone=False)
    congestion_payload = build_congestion_json_payload()
    market_allocatie_js = r"""
  const allocSimState = { dynamicPct: 12, hemsPct: 22, bessPct: 14, preset: 'live2026' };
  function evalAllocatie2Sim() {
    const dyn = M.clamp(4, 65, Number(allocSimState.dynamicPct) || 12);
    const hems = M.clamp(0, 80, Number(allocSimState.hemsPct) || 22);
    const bess = M.clamp(0, 70, Number(allocSimState.bessPct) || 14);
    const vDyn = document.getElementById('mkt-val-dynamic');
    const vHems = document.getElementById('mkt-val-hems');
    const vBess = document.getElementById('mkt-val-bess');
    if (vDyn) vDyn.textContent = Math.round(dyn) + '%';
    if (vHems) vHems.textContent = Math.round(hems) + '%';
    if (vBess) vBess.textContent = Math.round(bess) + '%';
    ['legacy', 'live2026', 'smart2028'].forEach(p => {
      const pb = document.getElementById('mktsim-preset-' + p);
      if (pb) pb.classList.toggle('active', allocSimState.preset === p);
    });
    const basePts = [], flexPts = [];
    let maxBaseGw = 0, maxFlexGw = 0, minBaseGw = 0, minFlexGw = 0;
    const x0 = 42, x1 = 606, wPlot = x1 - x0, zeroY = 104, scaleGw = 4.1;
    for (let i = 0; i <= 48; i++) {
      const h = i * 0.5;
      const morning = Math.exp(-Math.pow((h - 8.2) / 2.0, 2)) * 3.8;
      const evening = Math.exp(-Math.pow((h - 18.5) / 2.35, 2)) * 10.6;
      const pvBell = (h > 6.5 && h < 19.5) ? Math.pow(Math.max(0, Math.sin(((h - 6.5) / 13.0) * Math.PI)), 1.55) : 0;
      const baseGw = 8.8 + morning + evening - pvBell * 17.4;
      const eveBell = Math.exp(-Math.pow((h - 18.5) / 2.3, 2));
      const nightValley = (h < 5.5 || h > 22.75) ? 1.0 : 0.0;
      const shaveEve = (dyn / 100.0) * 2.15 + (hems / 100.0) * 3.25 + (bess / 100.0) * 2.10;
      const valleyFill = ((dyn / 100.0) * 1.15 + (hems / 100.0) * 1.85) * nightValley;
      const pvAbsorb = pvBell * ((bess / 100.0) * 6.8 + (dyn / 100.0) * 2.4 + (hems / 100.0) * 1.6);
      const flexGw = baseGw - eveBell * shaveEve + valleyFill + pvAbsorb;
      if (baseGw > maxBaseGw) maxBaseGw = baseGw;
      if (flexGw > maxFlexGw) maxFlexGw = flexGw;
      if (baseGw < minBaseGw) minBaseGw = baseGw;
      if (flexGw < minFlexGw) minFlexGw = flexGw;
      const px = (x0 + (h / 24.0) * wPlot).toFixed(1);
      basePts.push(px + ',' + (zeroY - M.clamp(-14, 21, baseGw) * scaleGw).toFixed(1));
      flexPts.push(px + ',' + (zeroY - M.clamp(-14, 21, flexGw) * scaleGw).toFixed(1));
    }
    const peakShaveGw = Math.max(0.05, maxBaseGw - maxFlexGw);
    const opwekReliefGw = Math.max(0.05, Math.abs(minBaseGw) - Math.abs(minFlexGw));
    const annualValEurM = Math.round(145 + peakShaveGw * 245 + opwekReliefGw * 82);
    const csmaMetersM = (6.9 + ((dyn - 4) / 61.0) * 1.65).toFixed(1);
    const kShave = document.getElementById('mkt-kpi-shave');
    const kOpwek = document.getElementById('mkt-kpi-opwek');
    const kImb = document.getElementById('mkt-kpi-imbalance');
    const kSettle = document.getElementById('mkt-kpi-settle');
    if (kShave) kShave.textContent = '-' + peakShaveGw.toFixed(2) + ' GW (-' + ((peakShaveGw / Math.max(1, maxBaseGw)) * 100).toFixed(1) + '%)';
    if (kOpwek) kOpwek.textContent = '-' + opwekReliefGw.toFixed(2) + ' GW PV Spike';
    if (kImb) kImb.textContent = '\u20ac' + annualValEurM.toLocaleString() + 'M / yr';
    if (kSettle) kSettle.textContent = csmaMetersM + 'M KV \u2022 ' + (allocSimState.preset === 'legacy' ? '21 mo' : '4 mo');
    const svg = document.getElementById('mkt-allocatie-svg');
    if (svg) {
      svg.innerHTML =
        '<line x1="' + x0 + '" y1="' + zeroY + '" x2="' + x1 + '" y2="' + zeroY + '" stroke="var(--border-strong)" stroke-width="1.1" />' +
        '<polyline fill="none" stroke="#ef4444" stroke-width="1.8" stroke-dasharray="5,3" points="' + basePts.join(' ') + '" />' +
        '<polyline fill="none" stroke="#10b981" stroke-width="2.5" points="' + flexPts.join(' ') + '" />';
    }
  }
  function applyAllocatiePreset(presetId) {
    allocSimState.preset = presetId;
    if (presetId === 'legacy') { allocSimState.dynamicPct = 5; allocSimState.hemsPct = 4; allocSimState.bessPct = 2; }
    else if (presetId === 'smart2028') { allocSimState.dynamicPct = 46; allocSimState.hemsPct = 58; allocSimState.bessPct = 44; }
    else { allocSimState.dynamicPct = 12; allocSimState.hemsPct = 22; allocSimState.bessPct = 14; }
    evalAllocatie2Sim();
  }
"""

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Enexis Netbeheer Grid Congestion Interactive Atlas, DistFlow Solver &amp; Audit Ledger (v2.0)</title>
  {HEAD_DELIGHT_TAGS}
  <style>{INLINE_CSS}</style>
</head>
<body>
{UTILITY_BAR_HTML}
<main id="main-content" class="container atlas-shell">

  <!-- EXECUTIVE MASTHEAD -->
  <header class="atlas-masthead">
    <div>
      <div class="eyebrow-row">
        <span class="eyebrow-dot" aria-hidden="true"></span>
        <span data-i18n="eyebrow1">Enexis Netbeheer Distribution Grid</span>
        <span class="eyebrow-sep">&bull;</span>
        <span data-i18n="eyebrow2">Definitief Investeringsplan 2026&ndash;2035</span>
        <span class="eyebrow-sep">&bull;</span>
        <span data-i18n="eyebrow3">Sources and claim-level evidence status</span>
      </div>
      <h1 data-i18n="heroTitle">Dutch grid congestion, explained.</h1>
      <p class="lead-copy atlas-intro"><span class="ui-en">Explore substations, compare regional demand, and test possible solutions. Start with the map or choose a topic below.</span><span class="ui-nl">Verken stations, vergelijk de regionale vraag en test mogelijke oplossingen. Begin bij de kaart of kies hieronder een onderwerp.</span></p>
    </div>

    <details class="reading-details">
      <summary><span class="ui-en">About the data &amp; key figures</span><span class="ui-nl">Over de data &amp; kerncijfers</span></summary>
      <p class="lead-copy" data-i18n-html="heroLeadHtml">
        Traceable engineering reference across all five Enexis service provinces covering 119 HS/MS substation records (118 physical sites in <em>Bijlage 10.2&ndash;10.6</em>; 120 active Oct 2026), 549 <em>congestieonderzoeken</em>, 20 industrial clusters, 65 formal schema fields, 33 interventions, and 112 bilingual terms.
      </p>
    <div class="hero-kpi-strip">
      <div class="kpi-card">
        <div class="kpi-label" data-i18n="kpi1Label">Primary Substations</div>
        <div class="kpi-figure"><span id="hero-kpi-stations" data-num-val="119">119</span> <span class="kpi-unit" data-i18n="kpi1Unit">records (118 sites)</span></div>
        <div class="kpi-sub" data-i18n="kpi1Sub">115 of 119 in TenneT Fase 2 &bull; 549 CM studies</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label" data-i18n="kpi2Label">2026 Afname Deficit (KM)</div>
        <div class="kpi-figure"><span id="hero-kpi-mw" data-num-val="1252.6">1,252.6</span> <span class="kpi-unit" data-i18n="kpi2Unit">MW</span></div>
        <div class="kpi-sub" data-i18n="kpi2Sub">2,852.8 MW in 2035 • non-coincident station sum</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label" data-i18n="kpi3Label">2026 Flexibility Need</div>
        <div class="kpi-figure"><span id="hero-kpi-flex" data-num-val="596385">596,385</span> <span class="kpi-unit" data-i18n="kpi3Unit">MWh</span></div>
        <div class="kpi-sub" data-i18n="kpi3Sub">586.2 GWh Afname + 10.2 GWh Opwek (B10.6)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label" data-i18n="kpi4Label">Connection Queue (H1 '26)</div>
        <div class="kpi-figure"><span id="hero-kpi-queue" data-num-val="11128">11,128</span> <span class="kpi-unit" data-i18n="kpi4Unit">grootverbruik</span></div>
        <div class="kpi-sub" data-i18n="kpi4Sub">Queue snapshot • capacity releases are conditional</div>
      </div>
    </div>

    </details>

  </header>
  <div id="atlas-workspace" class="atlas-workspace">
    <aside class="atlas-sidebar">
      <div class="atlas-nav-heading"><span class="ui-en">Atlas topics</span><span class="ui-nl">Atlasonderwerpen</span></div>
      <details id="atlas-topic-picker" class="topic-picker" open>
        <summary><span class="topic-picker-label"><span class="ui-en">Choose a topic</span><span class="ui-nl">Kies een onderwerp</span></span><span id="atlas-current-topic">GIS Atlas</span></summary>
    <nav class="tablist" role="tablist" aria-orientation="vertical" data-flip-group="main-tabs" aria-label="Enexis Congestion Demonstration Sections">
      <div class="tab-group-label" role="presentation" aria-hidden="true"><span class="ui-en">Explore</span><span class="ui-nl">Verkennen</span></div>
      <button type="button" role="tab" tabindex="0" aria-selected="true" aria-controls="tab-map" id="btn-tab-map" class="tab-btn" data-action="switch-tab" data-tab="tab-map" title="1. Official PDOK GIS Map &amp; Provincial/Station Inspector"><span class="tab-num">01</span><span class="ellipsis-guard" data-i18n="tab1">GIS Atlas</span><span class="count-pill" id="tabpill-map">119</span></button>
      <button type="button" role="tab" tabindex="-1" aria-selected="false" aria-controls="tab-network" id="btn-tab-network" class="tab-btn" data-action="switch-tab" data-tab="tab-network" title="2. Multi-Voltage Architecture &amp; Exact AC DistFlow Solver"><span class="tab-num">02</span><span class="ellipsis-guard" data-i18n="tab2">Network &amp; DistFlow</span><span class="count-pill" id="tabpill-network">6 sw</span></button>
      <button type="button" role="tab" tabindex="-1" aria-selected="false" aria-controls="tab-contributors" id="btn-tab-contributors" class="tab-btn" data-action="switch-tab" data-tab="tab-contributors" title="3. Congestion Contributors &amp; 20 Regional Industrial Clusters"><span class="tab-num">03</span><span class="ellipsis-guard" data-i18n="tab3">Clusters &amp; Demand</span><span class="count-pill" id="tabpill-clusters">20</span></button>
      <button type="button" role="tab" tabindex="-1" aria-selected="false" aria-controls="tab-stations" id="btn-tab-stations" class="tab-btn" data-action="switch-tab" data-tab="tab-stations" title="4. Verbatim 119 HS/MS Stations Explorer"><span class="tab-num">04</span><span class="ellipsis-guard" data-i18n="tab4">Stations Register</span><span class="count-pill" id="tabpill-stations">119</span></button>
      <div class="tab-group-label" role="presentation" aria-hidden="true"><span class="ui-en">Solutions</span><span class="ui-nl">Oplossingen</span></div>
      <button type="button" role="tab" tabindex="-1" aria-selected="false" aria-controls="tab-solutions" id="btn-tab-solutions" class="tab-btn" data-action="switch-tab" data-tab="tab-solutions" title="5. Deployed Solutions, Active Field Pilots &amp; R&amp;D Leads"><span class="tab-num">05</span><span class="ellipsis-guard" data-i18n="tab6">Solutions &amp; Pilots</span><span class="count-pill" id="tabpill-solutions">33</span></button>
      <div class="tab-group-label" role="presentation" aria-hidden="true"><span class="ui-en">Reference</span><span class="ui-nl">Naslag</span></div>
      <button type="button" role="tab" tabindex="-1" aria-selected="false" aria-controls="tab-schema" id="btn-tab-schema" class="tab-btn" data-action="switch-tab" data-tab="tab-schema" title="6. Formal 65-Column Data Schema &amp; Primary-Source Lineage"><span class="tab-num">06</span><span class="ellipsis-guard" data-i18n="tab5">Data Schema</span><span class="count-pill" id="tabpill-schema">65</span></button>
      <button type="button" role="tab" tabindex="-1" aria-selected="false" aria-controls="tab-audit" id="btn-tab-audit" class="tab-btn" data-action="switch-tab" data-tab="tab-audit" title="7. Sources and Evidence Status"><span class="tab-num">07</span><span class="ellipsis-guard" data-i18n="tab7">Source Audit</span><span class="count-pill" id="tabpill-audit">48</span></button>
      <button type="button" role="tab" tabindex="-1" aria-selected="false" aria-controls="tab-glossary" id="btn-tab-glossary" class="tab-btn" data-action="switch-tab" data-tab="tab-glossary" title="8. Complete Dutch, English &amp; Domain-Preserved Glossary (Shortcut: G)"><span class="tab-num">08</span><span class="ellipsis-guard" data-i18n="tab8">Glossary</span><span class="count-pill" id="tabpill-glossary">112</span></button>
    </nav>
      </details>
    </aside>
    <div id="atlas-panels" class="atlas-panels">

  <!-- TAB 1: INTERACTIVE PDOK MAP -->
  <section id="tab-map" role="tabpanel" aria-labelledby="btn-tab-map" class="tab-panel">
    <div class="map-layout">
      <div class="card atlas-map-card">
        <div class="map-introduction">
          <div>
            <h2 data-i18n="mapTitle">Explore the grid</h2>
            <p class="text-xs text-muted" data-i18n-html="mapSubHtml">Select a province or station to see its data.</p>
          </div>
          <div class="map-metric-controls">
            <label for="map-color-mode" class="map-control-label"><span class="ui-en">Show on the map</span><span class="ui-nl">Toon op de kaart</span></label>
            <select id="map-color-mode" class="ctrl-input">
              <option value="afname_2026" data-i18n="optMapAfname26">Metric: 2026 Afname Deficit (MW, Bijlage 10.2)</option>
              <option value="flex_2026_a" data-i18n="optMapFlex26A">Metric: 2026 Afname Flex Need (MWh, Bijlage 10.6)</option>
              <option value="flex_2026_o" data-i18n="optMapFlex26O">Metric: 2026 Opwek Flex Need (MWh, Bijlage 10.6)</option>
              <option value="enexis_phase" data-i18n="optMapEnexisPh">Metric: Enexis Local Afname Phase (Bijlage 10.4)</option>
              <option value="tennet_phase" data-i18n="optMapTennetPh">Metric: TenneT Upstream Afname Phase (Bijlage 10.4)</option>
              <option value="opwek_2035" data-i18n="optMapOpwek35">Metric: 2035 Opwek Deficit (MW, Bijlage 10.2)</option>
            </select>
            <label for="toggle-clusters" class="ctrl-input flex items-center gap-1" style="cursor:pointer;">
              <input type="checkbox" id="toggle-clusters" checked />
              <span data-i18n="lblClustersToggle">Industrial Clusters (20)</span>
            </label>
          </div>
        </div>

        <details class="reading-details map-filters">
          <summary><span class="ui-en">Find a station or region</span><span class="ui-nl">Zoek een station of regio</span></summary>
        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div class="flex flex-wrap gap-1" data-flip-group="prov-zoom" role="group" aria-label="Quick Zoom to Province">
            <button type="button" class="btn-chip active" tabindex="0" id="zbtn-ALL" data-action="zoom-prov" data-prov="ALL" data-i18n="zbtnAll">Full NL</button>
            <button type="button" class="btn-chip" tabindex="-1" id="zbtn-Noord-Brabant" data-action="zoom-prov" data-prov="Noord-Brabant" data-i18n="zbtnNB">Noord-Brabant (34)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="zbtn-Limburg" data-action="zoom-prov" data-prov="Limburg">Limburg (27)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="zbtn-Overijssel" data-action="zoom-prov" data-prov="Overijssel">Overijssel (31)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="zbtn-Groningen" data-action="zoom-prov" data-prov="Groningen">Groningen (15)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="zbtn-Drenthe" data-action="zoom-prov" data-prov="Drenthe">Drenthe (12)</button>
          </div>
          <div class="flex items-center gap-1">
            <label for="map-quick-jump" class="sr-only">Fly to Station or Cluster</label>
            <select id="map-quick-jump" class="ctrl-input" style="max-width:225px;">
              <option value="" data-i18n="jumpPlaceholder">Jump to station or cluster...</option>
            </select>
          </div>
        </div>
        </details>

        <div class="svg-wrap" id="map-svg-container">
          <svg id="nl-map-svg" viewBox="0 0 620 720" style="width:100%; height:575px; display:block; user-select:none;" aria-label="Interactive Map of Enexis Netbeheer Regions and Substations">
            <defs>
              <radialGradient id="hotspot-halo" cx="50%" cy="50%" r="50%">
                <stop offset="0%" stop-color="#dc2626" stop-opacity="0.16" />
                <stop offset="100%" stop-color="#dc2626" stop-opacity="0" />
              </radialGradient>
            </defs>
            <g id="graticule-layer">{graticule_svg}</g>
            <g id="non-enexis-layer">{"".join(non_enexis_svg)}</g>
            <g id="enexis-prov-layer">{"".join(enexis_svg)}</g>
            <g id="ehv-backbone-layer" stroke="var(--map-corridor)" stroke-width="1.25" stroke-dasharray="4,4" opacity="0.52" pointer-events="none">
              {ehv_svg}
            </g>
            <g id="map-halos-layer" pointer-events="none"></g>
            <g id="map-colocated-ticks" pointer-events="none"></g>
            <g id="map-stations-layer"></g>
            <g id="map-clusters-layer"></g>
            <g id="map-selection-layer" pointer-events="none"></g>

            <!-- Cartographic Compass & Calibrated 50 km Scale Bar (102.5 px = 50 km at 52.145 deg N) -->
            <g id="map-cartographic-hud" pointer-events="none">
              <g transform="translate(34, 42)">
                <circle cx="0" cy="0" r="15" fill="var(--card)" fill-opacity="0.92" stroke="var(--border-strong)" stroke-width="1" />
                <polygon points="0,-10.5 3.4,2.5 0,0 -3.4,2.5" fill="var(--fg)" />
                <polygon points="0,10.5 3.4,-1 0,1 -3.4,-1" fill="var(--muted)" opacity="0.45" />
                <text x="0" y="-18" fill="var(--muted)" font-size="9" font-weight="600" text-anchor="middle">N</text>
              </g>
              <g transform="translate(492, 694)">
                <rect x="-8" y="-15" width="118.5" height="28" rx="4" fill="var(--card)" fill-opacity="0.92" stroke="var(--border)" stroke-width="0.9" />
                <rect x="0" y="-2.5" width="51.25" height="3.5" fill="var(--fg)" opacity="0.75" />
                <rect x="51.25" y="-2.5" width="51.25" height="3.5" fill="var(--muted)" opacity="0.35" />
                <line x1="0" y1="-5.5" x2="0" y2="3.5" stroke="var(--fg)" stroke-width="1" />
                <line x1="51.25" y1="-4.5" x2="51.25" y2="2.5" stroke="var(--muted)" stroke-width="0.9" />
                <line x1="102.5" y1="-5.5" x2="102.5" y2="3.5" stroke="var(--fg)" stroke-width="1" />
                <text x="0" y="-7.5" fill="var(--muted)" font-size="8.5" font-weight="600" text-anchor="middle">0</text>
                <text x="51.25" y="-7.5" fill="var(--muted)" font-size="8.5" text-anchor="middle">25</text>
                <text x="102.5" y="-7.5" fill="var(--muted)" font-size="8.5" font-weight="600" text-anchor="end">50 km</text>
              </g>
            </g>
          </svg>

          <div id="map-tooltip" class="map-tooltip" role="status" aria-hidden="true"></div>

          <div class="zoom-toolbar">
            <button type="button" class="zoom-btn" title="Zoom In (+)" aria-label="Zoom In Map" data-action="step-zoom" data-factor="0.75">+</button>
            <button type="button" class="zoom-btn" title="Zoom Out (-)" aria-label="Zoom Out Map" data-action="step-zoom" data-factor="1.33">&minus;</button>
            <button type="button" class="zoom-btn" title="Reset View (Z)" aria-label="Reset Map View" data-action="zoom-prov" data-prov="ALL">&#8634;</button>
          </div>

          <!-- D-36: LIVE CURSOR COORDINATE TELEMETRY (WGS84 + RD EPSG:28992) -->
          <div id="map-coord-hud" class="coord-hud mono tabular-nums" aria-hidden="true">52.15&deg;N, 5.39&deg;E &bull; RD (155000, 463000) &bull; 1.0x</div>
        </div>
        <div class="map-selection-row">
          <div><div class="map-selection-label"><span class="ui-en">Selected on the map</span><span class="ui-nl">Geselecteerd op de kaart</span></div><strong id="map-current-selection">Noord-Brabant</strong></div>
          <button type="button" class="btn-chip" data-action="scroll-to-inspector"><span class="ui-en">View details &darr;</span><span class="ui-nl">Bekijk details &darr;</span></button>
        </div>
          <div class="legend-box">
            <div class="font-semibold mb-1" id="map-legend-title">2026 demand deficit · MW</div>
            <div id="map-legend-high"></div>
            <div id="map-legend-mid"></div>
            <div id="map-legend-low"></div>
            <div data-i18n-html="leg4Html"><span style="color:var(--map-cluster-fill);">&#9670;</span> Regional Industrial Cluster (20)</div>
            <div class="text-muted mt-1" style="font-size:10.5px;" data-i18n-html="leg5Html">&#9476;&#9476; Dashed line = TenneT 380 kV corridor</div>
          </div>

        <details class="reading-details map-source-note">
          <summary><span class="ui-en">Map coverage &amp; sources</span><span class="ui-nl">Kaartbereik &amp; bronnen</span></summary>
          <p class="text-xs text-muted"><span class="ui-en">119 substation records (118 physical sites), 20 industrial clusters. Kadaster/CBS boundaries; EPSG:4326 ↔ RD EPSG:28992, reference latitude 52.15°N. Marker colours describe the selected metric, not connection availability.</span><span class="ui-nl">119 stationsrecords (118 fysieke locaties), 20 industrieclusters. Kadaster/CBS-grenzen; EPSG:4326 ↔ RD EPSG:28992, referentiebreedte 52,15°N. De markerkleur beschrijft de gekozen maatstaf, niet de aansluitcapaciteit.</span></p>
        </details>
      </div>

      <div class="flex inspector-cq-wrap" style="flex-direction:column; gap:18px;">
        <div id="map-inspector" class="card" style="flex:1;" aria-live="polite" data-spotlight></div>
      </div>

        <div class="card map-regional-card" data-scroll-reveal>
          <div class="section-kicker" data-i18n="regKicker">Regional Breakdown</div>
          <h3 data-i18n="regTitle">Five-Province Congestion Summary (IP 2026&ndash;2035)</h3>
          <div style="overflow-x:auto;" class="mt-2">
            <table>
              <thead>
                <tr>
                  <th data-i18n="thProv">Province</th>
                  <th class="text-right" data-i18n="thRec">Rec.</th>
                  <th class="text-right" data-i18n="thAfname26">'26 Afname</th>
                  <th class="text-right" data-i18n="thAfname35">'35 Afname</th>
                  <th class="text-right" data-i18n="thFlex26">'26 Flex (A / O MWh)</th>
                  <th class="text-right" data-i18n="thCm">CM</th>
                </tr>
              </thead>
              <tbody>
                <tr class="clickable-row" tabindex="0" data-action="select-province" data-prov="Noord-Brabant">
                  <td class="font-semibold" data-i18n="provNB">Noord-Brabant</td>
                  <td class="text-right">34</td>
                  <td class="text-right font-semibold">725.0 MW<div class="spark-track"><div class="spark-fill" style="width:57.9%; background:var(--blue);"></div></div></td>
                  <td class="text-right">1,578.1 MW</td>
                  <td class="text-right">430,200 / 4,538</td>
                  <td class="text-right">172</td>
                </tr>
                <tr class="clickable-row" tabindex="-1" data-action="select-province" data-prov="Limburg">
                  <td class="font-semibold">Limburg</td>
                  <td class="text-right">27</td>
                  <td class="text-right font-semibold">222.7 MW<div class="spark-track"><div class="spark-fill" style="width:17.8%; background:var(--blue);"></div></div></td>
                  <td class="text-right">467.0 MW</td>
                  <td class="text-right">55,090 / 4,037</td>
                  <td class="text-right">100</td>
                </tr>
                <tr class="clickable-row" tabindex="-1" data-action="select-province" data-prov="Overijssel">
                  <td class="font-semibold">Overijssel</td>
                  <td class="text-right">31</td>
                  <td class="text-right font-semibold">142.4 MW<div class="spark-track"><div class="spark-fill" style="width:11.4%; background:var(--blue);"></div></div></td>
                  <td class="text-right">439.4 MW</td>
                  <td class="text-right">47,082 / 511</td>
                  <td class="text-right">147</td>
                </tr>
                <tr class="clickable-row" tabindex="-1" data-action="select-province" data-prov="Groningen">
                  <td class="font-semibold">Groningen</td>
                  <td class="text-right">15 (14*)</td>
                  <td class="text-right font-semibold">110.4 MW<div class="spark-track"><div class="spark-fill" style="width:8.8%; background:var(--blue);"></div></div></td>
                  <td class="text-right">202.4 MW</td>
                  <td class="text-right">42,610 / 396</td>
                  <td class="text-right">73</td>
                </tr>
                <tr class="clickable-row" tabindex="-1" data-action="select-province" data-prov="Drenthe">
                  <td class="font-semibold">Drenthe</td>
                  <td class="text-right">12</td>
                  <td class="text-right font-semibold">52.1 MW<div class="spark-track"><div class="spark-fill" style="width:4.2%; background:var(--blue);"></div></div></td>
                  <td class="text-right">165.9 MW</td>
                  <td class="text-right">11,198 / 723</td>
                  <td class="text-right">57</td>
                </tr>
                <tr style="background:var(--subcard); font-weight:600;">
                  <td data-i18n="tdTotalEnexis">Total Enexis</td>
                  <td class="text-right">119 (118*)</td>
                  <td class="text-right">1,252.6 MW</td>
                  <td class="text-right">2,852.8 MW</td>
                  <td class="text-right">586,180 / 10,205</td>
                  <td class="text-right">549</td>
                </tr>
              </tbody>
            </table>
            <p class="text-xs text-muted mt-2" data-i18n-html="regFootHtml">*Vierverlaten 10 &amp; Vierverlaten 20 share one physical Groningen substation (118 physical sites in Bijlage 10.2; 120 active stations Oct 2026). MW figures are non-coincident station sums prior to expansions.</p>
          </div>
        </div>
    </div>
  </section>

  <!-- TAB 2: MULTI-VOLTAGE ARCHITECTURE & LIVE JS AC DISTFLOW SOLVER -->
  <section id="tab-network" role="tabpanel" aria-labelledby="btn-tab-network" class="tab-panel hidden">
    <div class="card mb-4">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="archKicker">System Architecture</div>
          <h2 data-i18n="archTitle">Multi-Voltage Network Hierarchy (TenneT EHV &rarr; Enexis HS/MS &rarr; TS/MS-T &rarr; MS-D &rarr; LS)</h2>
          <p class="text-xs text-muted" data-i18n-html="archSubHtml">Network structure and planning values from Enexis documents. Technical scenarios and derived quantities require separate validation.</p>
        </div>
        <span class="badge" data-i18n="archBadge">117,900 km Active Grid &bull; 2.99M Connections</span>
      </div>

      <!-- IEC Single-Line Voltage Step-Down Cascade Diagram -->
      <div class="subcard mb-3" style="padding:14px 16px;">
        <svg class="iec-cascade-svg" viewBox="0 0 980 96" style="width:100%; display:block;" aria-label="IEC Single-Line Multi-Voltage Cascade from TenneT 380kV to Enexis 0.4kV">
          <line x1="88" y1="46" x2="892" y2="46" stroke="var(--border-strong)" stroke-width="2" />

          <!-- Tier 1 Bus -->
          <rect x="14" y="16" width="136" height="58" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
          <rect x="14" y="16" width="136" height="3" rx="1.5" fill="var(--muted)" />
          <text x="82" y="35" fill="var(--muted)" font-size="9.5" font-weight="600" letter-spacing="0.04em" text-anchor="middle">TENNET EHV / HV</text>
          <text x="82" y="50" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">380 / 220 / 150 / 110 kV</text>
          <text x="82" y="64" fill="var(--muted)" font-size="9.5" text-anchor="middle">115/119 Fase 2 Afname</text>

          <!-- IEC Step-Down Transformer 1 (HS/MS) -->
          <circle cx="177" cy="46" r="9.5" fill="var(--card)" stroke="var(--muted)" stroke-width="1.5" />
          <circle cx="190" cy="46" r="9.5" fill="var(--card)" stroke="var(--blue)" stroke-width="1.5" />
          <text x="183.5" y="72" fill="var(--muted)" font-size="9" text-anchor="middle">HS/MS Trafo</text>

          <!-- Tier 2 Bus -->
          <rect x="218" y="16" width="148" height="58" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
          <rect x="218" y="16" width="148" height="3" rx="1.5" fill="var(--blue)" />
          <text x="292" y="35" fill="var(--muted)" font-size="9.5" font-weight="600" letter-spacing="0.04em" text-anchor="middle">PRIMARY HS/MS</text>
          <text x="292" y="50" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">119 Rec (118 Sites)</text>
          <text x="292" y="64" fill="var(--muted)" font-size="9.5" text-anchor="middle">100 MVA Modules (max 344 MW)</text>

          <!-- Step 2->3 -->
          <circle cx="394" cy="46" r="9.5" fill="var(--card)" stroke="var(--muted)" stroke-width="1.5" />
          <text x="394" y="49.5" fill="var(--fg-soft)" font-size="9" font-weight="600" text-anchor="middle">TS</text>
          <text x="394" y="72" fill="var(--muted)" font-size="9" text-anchor="middle">50/30/20 kV</text>

          <!-- Tier 3 Bus -->
          <rect x="422" y="16" width="148" height="58" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
          <rect x="422" y="16" width="148" height="3" rx="1.5" fill="var(--blue)" />
          <text x="496" y="35" fill="var(--muted)" font-size="9.5" font-weight="600" letter-spacing="0.04em" text-anchor="middle">MS-T TRANSPORT</text>
          <text x="496" y="50" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">~1,460 Regelstations</text>
          <text x="496" y="64" fill="var(--muted)" font-size="9.5" text-anchor="middle">100 km 50 kV + 20/10 kV</text>

          <!-- Open Ring Switch Symbol -->
          <rect x="584" y="34" width="28" height="24" rx="4" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
          <line x1="589" y1="48" x2="606" y2="39" stroke="var(--amber)" stroke-width="1.8" />
          <text x="598" y="72" fill="var(--muted)" font-size="9" text-anchor="middle">NO Switch</text>

          <!-- Tier 4 Bus -->
          <rect x="626" y="16" width="144" height="58" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
          <rect x="626" y="16" width="144" height="3" rx="1.5" fill="var(--amber)" />
          <text x="698" y="35" fill="var(--muted)" font-size="9.5" font-weight="600" letter-spacing="0.04em" text-anchor="middle">MS-D RINGS (10/20 kV)</text>
          <text x="698" y="50" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">48,400 km MS Cables</text>
          <text x="698" y="64" fill="var(--muted)" font-size="9.5" text-anchor="middle">18,000 GV Grootverbruik</text>

          <!-- IEC Step-Down Transformer 2 (MS/LS) -->
          <circle cx="793" cy="46" r="9" fill="var(--card)" stroke="var(--muted)" stroke-width="1.5" />
          <circle cx="805" cy="46" r="9" fill="var(--card)" stroke="var(--emerald)" stroke-width="1.5" />
          <text x="799" y="72" fill="var(--muted)" font-size="9" text-anchor="middle">39,150 MS/LS</text>

          <!-- Tier 5 Bus -->
          <rect x="830" y="16" width="136" height="58" rx="6" fill="var(--card)" stroke="var(--border-strong)" stroke-width="1.2" />
          <rect x="830" y="16" width="136" height="3" rx="1.5" fill="var(--emerald)" />
          <text x="898" y="35" fill="var(--muted)" font-size="9.5" font-weight="600" letter-spacing="0.04em" text-anchor="middle">LOW-VOLTAGE (0.4 kV)</text>
          <text x="898" y="50" fill="var(--fg)" font-size="11" font-weight="650" text-anchor="middle">69,400 km LS Grid</text>
          <text x="898" y="64" fill="var(--muted)" font-size="9.5" text-anchor="middle">2.972M KV &bull; 1.24M PV</text>
        </svg>
      </div>

      <div class="grid-5">
        <div class="subcard">
          <div class="section-kicker" data-i18n="tier1Kicker">Tier 1 &bull; Upstream TSO</div>
          <div class="text-sm font-bold">380 / 220 / 150 / 110 kV</div>
          <p class="text-xs text-muted mt-2" data-i18n-html="tier1BodyHtml">Regio Noord operates at 110 kV + 220/380 kV; Regio Zuid at 150 kV + 380 kV. 115 of 119 Enexis records face TenneT <em>Fase 2 met CM</em> for Afname.</p>
        </div>
        <div class="subcard">
          <div class="section-kicker" data-i18n="tier2Kicker">Tier 2 &bull; Primary HS/MS</div>
          <div class="text-sm font-bold" data-i18n="tier2Title">119 Records (118 Sites)</div>
          <p class="text-xs text-muted mt-2" data-i18n-html="tier2BodyHtml">Station modules and reinforcement plans depend on site and design. Equipment MVA ratings are not deliverable MW without power factor and operational constraints.</p>
        </div>
        <div class="subcard">
          <div class="section-kicker" data-i18n="tier3Kicker">Tier 3 &bull; TS &amp; MS-T</div>
          <div class="text-sm font-bold" data-i18n="tier3Title">~1,460 MS Regelstations</div>
          <p class="text-xs text-muted mt-2" data-i18n-html="tier3BodyHtml">At equal power and conductor resistance, doubling voltage halves current and reduces I²R loss by 75%. Application requires suitable insulation, equipment and protection.</p>
        </div>
        <div class="subcard">
          <div class="section-kicker" data-i18n="tier4Kicker">Tier 4 &bull; MS-D Rings</div>
          <div class="text-sm font-bold" data-i18n="tier4Title">48,400 km MS Cables</div>
          <p class="text-xs text-muted mt-2" data-i18n-html="tier4BodyHtml">Meshed N-1 rings operated radially via normally-open switches (<em>netopeningen</em>), serving 18,000 MS Grootverbruikers and 39,150 MS/LS <em>E-ruimtes</em>.</p>
        </div>
        <div class="subcard">
          <div class="section-kicker" data-i18n="tier5Kicker">Tier 5 &bull; Low-Voltage</div>
          <div class="text-sm font-bold" data-i18n="tier5Title">69,400 km LS (0.4 kV)</div>
          <p class="text-xs text-muted mt-2" data-i18n-html="tier5BodyHtml">Excludes ~31,400 km public lighting (<em>Openbare Verlichting</em>) under CODATA. Connects 2,972,000 <em>Kleinverbruik</em> customers including 1,244,207 solar prosumers.</p>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="dfKicker">Power-Flow Simulation</div>
          <h2 data-i18n="dfTitle">Illustrative radial AC DistFlow simulator</h2>
          <p class="text-xs text-muted" data-i18n-html="dfSubHtml">Synthetic 7.30 km benchmark ring with authored assumptions; not a measured Zwolle network, operational switching instruction or validated inter-substation connection.</p>
        </div>
        <div class="flex flex-wrap items-center gap-1" data-flip-group="df-presets" role="group" aria-label="AC DistFlow Switch Presets">
          <button type="button" class="btn-chip active" tabindex="0" id="df-preset-E_TIE_4_5" data-action="set-switch" data-edge="E_TIE_4_5" data-i18n="dfPresetBase">Baseline (E_TIE_4_5)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="df-preset-E_RING_3_4" data-action="set-switch" data-edge="E_RING_3_4" data-i18n="dfPresetShift">Single Shift (E_RING_3_4)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="df-preset-E_RING_2_3" data-action="set-switch" data-edge="E_RING_2_3" data-i18n="dfPresetOpt">Optimum (E_RING_2_3)</button>
        </div>
      </div>

      <div class="flex flex-wrap items-center gap-4 mb-3 subcard">
        <div class="flex items-center gap-2">
          <label for="df-load-scale" class="text-xs font-semibold" data-i18n="lblLoadMult">Industrial Load Multiplier:</label>
          <input type="range" id="df-load-scale" min="0.50" max="1.50" step="0.05" value="1.00" />
          <span id="df-load-lbl" class="badge badge-blue">1.00x (8.50 MW)</span>
        </div>
        <div class="flex items-center gap-2">
          <label for="df-voltage-kv" class="text-xs font-semibold" data-i18n="lblNomVolt">Nominal Ring Voltage:</label>
          <select id="df-voltage-kv" class="ctrl-input">
            <option value="10" data-i18n="optVolt10">10 kV Legacy MS Ring (7.10 / 5.28 MVA cables)</option>
            <option value="20" data-i18n="optVolt20">20 kV Upgraded MS Ring (14.20 / 10.56 MVA cables)</option>
          </select>
        </div>
        <div class="text-xs text-muted" data-i18n="dfHint">Click any cable segment or candidate switch row to recompute radial AC power flow.</div>
      </div>

      <div class="sim-layout">
        <div class="flex" style="flex-direction:column; gap:14px;">
          <div class="subcard" style="padding:12px;">
            <svg id="distflow-svg" viewBox="0 0 780 250" style="width:100%; display:block;" aria-label="Interactive 6-Switch AC DistFlow Ring Diagram"></svg>
          </div>
          <div class="subcard" style="padding:12px 14px;">
            <div class="flex items-center justify-between text-xs mb-1">
              <span class="font-semibold" data-i18n="dfVoltTitle">Nodal voltage profile — model threshold 0.95 p.u.</span>
              <span id="df-volt-caption" class="text-muted">ZLH &rarr; N1..N5 &rarr; ZLF</span>
            </div>
            <svg id="distflow-voltage-svg" viewBox="0 0 780 112" style="width:100%; display:block;" aria-label="Live Nodal Voltage Profile Chart"></svg>
          </div>
        </div>
        <div id="distflow-metrics" class="flex inspector-cq-wrap" style="flex-direction:column; gap:12px;" aria-live="polite"></div>
      </div>
    </div>
  </section>

  <!-- TAB 3: BIGGEST CONTRIBUTORS & ROOT CAUSES -->
  <section id="tab-contributors" role="tabpanel" aria-labelledby="btn-tab-contributors" class="tab-panel hidden">
    <div class="card mb-4">
      <div class="section-kicker" data-i18n="contribKicker">Demand &amp; Feed-In Attribution</div>
      <h2 data-i18n="contribTitle">Primary Contributors to Enexis Grid Congestion</h2>
      <p class="text-xs text-muted mb-3" data-i18n-html="contribSubHtml">Station flexibility comes from planning appendices; industrial allocations are authored scenarios. These categories have different scope and are not measured causal contributions.</p>

      <div class="grid-2">
        <!-- Horizon-Consistent Top Substation Contributors -->
        <div class="subcard">
          <div class="flex items-center justify-between gap-2 mb-2">
            <div>
              <div class="section-kicker" data-i18n="c1Kicker">1. Substation Flexibility Bottlenecks (Bijlage 10.6)</div>
              <div class="text-xs text-muted" id="top-st-subtitle">Noord-Brabant = 72.9% of 2026 Enexis Flex MWh</div>
            </div>
            <div class="flex gap-1" data-flip-group="horizon-yr" role="group" aria-label="Select Flexibility Horizon Year">
              <button type="button" class="btn-chip active" tabindex="0" id="yrbtn-2026" data-action="set-horizon-year" data-year="2026">2026</button>
              <button type="button" class="btn-chip" tabindex="-1" id="yrbtn-2030" data-action="set-horizon-year" data-year="2030">2030</button>
              <button type="button" class="btn-chip" tabindex="-1" id="yrbtn-2035" data-action="set-horizon-year" data-year="2035">2035</button>
            </div>
          </div>
          <div class="flex items-center gap-3 text-xs text-muted mb-2">
            <span><span style="color:#dc2626;">&#9632;</span> <span data-i18n="c1LegA">Afname (Demand MWh)</span></span>
            <span><span style="color:#d97706;">&#9632;</span> <span data-i18n="c1LegO">Opwek (Feed-in MWh)</span></span>
          </div>
          <div id="top-stations-bars" class="mt-1" style="display:flex; flex-direction:column; gap:10px;"></div>
        </div>

        <!-- Explicit TSO/GDS vs Enexis MS Industrial Attribution -->
        <div class="subcard">
          <div class="section-kicker" data-i18n="c2Kicker">2. Industrial Load Boundary: TSO/GDS vs. Enexis DSO</div>
          <div class="text-sm font-bold" data-i18n="c2Title">Enexis DSO Industry: 3.6 GW ('25) &rarr; 5.8 GW [KM] / 6.4 GW [EV] ('35)</div>
          <p class="text-xs text-muted mt-1 mb-2" data-i18n="c2Lead">Illustrative scenario for 20 clusters: about 2,408 MW baseline and +9,640 MW electrification. These are not validated plant measurements or project commitments.</p>
          <div class="bar-track mb-2" style="height:8px;" title="Authored 2030-2035 Electrification Scenario Split (+9,640 MW): 57.4% Direct TenneT/GDS | 33.5% Mixed TSO+DSO | 9.1% Enexis MS Primary">
            <div class="bar-fill" style="width:57.4%; background:#334155;"></div>
            <div class="bar-fill" style="width:33.5%; background:#1d4ed8;"></div>
            <div class="bar-fill" style="width:9.1%; background:#059669;"></div>
          </div>
          <div style="display:flex; flex-direction:column; gap:8px;" class="text-xs">
            <div class="card" style="padding:10px 12px; box-shadow:none;">
              <div class="flex justify-between font-semibold"><span data-i18n="c2aTitle">A. Direct TenneT EHV/HS &amp; Private GDS (4)</span><span class="badge">~700 MW &rarr; +5,530 MW (57.4%)</span></div>
              <div class="text-muted mt-1" data-i18n="c2aBody">Authored scenario (no plant-level validation): Eemshaven & Oostpolder (+3,500 MW), Chemelot (+1,000 MW), Chemport Delfzijl (+850 MW), EMMTEC Emmen (+180 MW). Saturate upstream TenneT pockets.</div>
            </div>
            <div class="card" style="padding:10px 12px; box-shadow:none;">
              <div class="flex justify-between font-semibold"><span data-i18n="c2bTitle">B. Mixed TenneT HS + Enexis MS (11)</span><span class="badge badge-blue">~1,295 MW &rarr; +3,230 MW (33.5%)</span></div>
              <div class="text-muted mt-1" data-i18n="c2bBody">Authored scenario (no plant-level validation): Port of Moerdijk (+950 MW; Enexis 20kV station added per Zienswijze #80), Brainport Eindhoven (+650 MW), West/Midden-Brabant (+390 MW), Central Limburg (+210 MW), East Groningen (+190 MW), Kempen/Budel (+180 MW), Twente (+160 MW).</div>
            </div>
            <div class="card" style="padding:10px 12px; box-shadow:none;">
              <div class="flex justify-between font-semibold"><span data-i18n="c2cTitle">C. Enexis 10/20 kV MS-Primary (5)</span><span class="badge badge-emerald">~413 MW &rarr; +880 MW (9.1%)</span></div>
              <div class="text-muted mt-1" data-i18n-html="c2cBodyHtml">Authored scenario (no plant-level validation): Noordoost-Brabant Veghel/Oss (+280 MW), Noord-Limburg Greenport Venlo (+240 MW), Regio Zwolle &amp; Hessenpoort (+190 MW), SW Drenthe (+95 MW), Enschede (+75 MW).</div>
            </div>
          </div>
        </div>
      </div>

      <div class="grid-3 mt-3">
        <!-- Card 3 with Pure SVG Donut Chart of Bijlage 10.4 Scarcity -->
        <div class="subcard">
          <div class="section-kicker" data-i18n="c3Kicker">3. TSO vs. DSO Coupling (Bijlage 10.4)</div>
          <div class="text-sm font-bold" data-i18n="c3Title">82 TenneT-Locked + 33 Double-Congested</div>
          <div class="flex items-center gap-3 mt-2 mb-2">
            <svg viewBox="0 0 100 100" style="width:86px; height:86px; flex-shrink:0;" aria-label="Donut chart of 119 HS/MS station scarcity coupling">
              <circle cx="50" cy="50" r="38" fill="none" stroke="var(--track)" stroke-width="11" />
              <circle cx="50" cy="50" r="38" fill="none" stroke="#1d4ed8" stroke-width="11" stroke-dasharray="164.53 238.76" stroke-dashoffset="0" transform="rotate(-90 50 50)" />
              <circle cx="50" cy="50" r="38" fill="none" stroke="#dc2626" stroke-width="11" stroke-dasharray="66.21 238.76" stroke-dashoffset="-164.53" transform="rotate(-90 50 50)" />
              <circle cx="50" cy="50" r="38" fill="none" stroke="#d97706" stroke-width="11" stroke-dasharray="6.02 238.76" stroke-dashoffset="-230.74" transform="rotate(-90 50 50)" />
              <circle cx="50" cy="50" r="38" fill="none" stroke="#059669" stroke-width="11" stroke-dasharray="2.00 238.76" stroke-dashoffset="-236.76" transform="rotate(-90 50 50)" />
              <text x="50" y="48" fill="var(--fg)" font-size="11.5" font-weight="700" text-anchor="middle">115/119</text>
              <text x="50" y="59" fill="var(--muted)" font-size="8.5" text-anchor="middle">96.6% TSO</text>
            </svg>
            <div class="text-xs" style="line-height:1.48;">
              <div data-i18n-html="c3Leg1Html"><span style="color:#1d4ed8;">&#9632;</span> <strong>82 (68.9%):</strong> Local Fase 0, TenneT Fase 2</div>
              <div data-i18n-html="c3Leg2Html"><span style="color:#dc2626;">&#9632;</span> <strong>33 (27.7%):</strong> Double Congested (DSO+TSO)</div>
              <div data-i18n-html="c3Leg3Html"><span style="color:#d97706;">&#9632;</span> <strong>3 (2.5%):</strong> Local Enexis Only (GR)</div>
              <div data-i18n-html="c3Leg4Html"><span style="color:#059669;">&#9632;</span> <strong>1 (0.8%):</strong> Local Fase 0, TenneT Fase 1</div>
            </div>
          </div>
          <p class="text-xs text-muted" data-i18n-html="c3FootHtml">Purely local Enexis Afname bottlenecks occur at 3 Groningen stations (<em>Weiwerd, Meeden, Eemshaven Oost</em>), while <em>Eemshaven Midden</em> sits in TenneT <em>Fase 1</em>.</p>
        </div>

        <!-- Card 4 with Segmented Opwek Bar (Tabel 2.1, 15,357 MW) -->
        <div class="subcard">
          <div class="section-kicker" data-i18n="c4Kicker">4. Connected Generation (Tabel 2.1)</div>
          <div class="text-sm font-bold" data-i18n="c4Title">15,357 MW Total Connected Opwek</div>
          <div class="bar-track mt-2 mb-2" style="height:8px;" title="7,095 MWp GV Solar (46.2%) + 5,270 MWp KV Solar (34.3%) + 1,712 MW Wind (11.1%) + 956 MW WKK (6.2%) + 324 MW Biomass (2.1%)">
            <div class="bar-fill" style="width:46.2%; background:#d97706;"></div>
            <div class="bar-fill" style="width:34.3%; background:#f59e0b;"></div>
            <div class="bar-fill" style="width:11.1%; background:#1d4ed8;"></div>
            <div class="bar-fill" style="width:6.2%; background:#64748b;"></div>
            <div class="bar-fill" style="width:2.1%; background:#059669;"></div>
          </div>
          <div class="flex flex-wrap gap-1 mb-2">
            <span class="badge badge-amber" data-i18n="c4B1">GV Solar: 7,095 MWp</span>
            <span class="badge" data-i18n="c4B2">KV Solar: 5,270 MWp</span>
            <span class="badge badge-blue" data-i18n="c4B3">Wind: 1,712 MW</span>
            <span class="badge" data-i18n="c4B4">CHP/WKK: 956 MW</span>
            <span class="badge badge-emerald" data-i18n="c4B5">Bio: 324 MW</span>
          </div>
          <p class="text-xs text-muted" data-i18n-html="c4FootHtml">Across 1,244,207 residential prosumers and utility parks. Largest 2035 <em>Opwek</em> deficits: <em>Hapert</em> (279.6 MW), <em>Venray</em> (173.4 MW), <em>Uden</em> (146.4 MW), <em>Maasbracht</em> (115.5 MW).</p>
        </div>

        <!-- Card 5 with Visual Gauges for Winter Coincidence & Buurtaanpak -->
        <div class="subcard">
          <div class="section-kicker" data-i18n="c5Kicker">5. Winter Coincidence &amp; LV Surge</div>
          <div class="text-sm font-bold" data-i18n="c5Title">&gt;200k KV Requests &amp; 27 Watchlist Areas</div>
          <div class="mt-2 mb-2 text-xs">
            <div class="flex justify-between"><span data-i18n="c5G1">All-Electric Heat-Pump Coincidence (B10.15)</span><strong>~68.0%</strong></div>
            <div class="spark-track"><div class="spark-fill" style="width:68%; background:var(--blue);"></div></div>
            <div class="flex justify-between mt-2"><span data-i18n="c5G2">Buurtaanpak Execution Capacity (458 / 888)</span><strong>51.6%</strong></div>
            <div class="spark-track"><div class="spark-fill" style="width:51.6%; background:#dc2626;"></div></div>
          </div>
          <p class="text-xs text-muted" data-i18n-html="c5FootHtml">Societal priority and capacity releases depend on eligibility and local headroom. An announcement does not establish completed allocations.</p>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="section-kicker" data-i18n="rcKicker">Structural Diagnosis</div>
      <h3 data-i18n="rcTitle">Five Root Causes of Distribution Grid Congestion (IP 2026–2035)</h3>
      <div class="grid-5 mt-3 text-xs">
        <div class="subcard"><div class="font-semibold mb-1" data-i18n="rc1Title">1. Lead-Time Asymmetry (p. 62)</div><p class="text-muted" data-i18n="rc1Body">Solar parks, e-boilers, and EV hubs deploy in 6–24 months, whereas HS/MS expansions take ~5 yrs and new HS/MS stations require ~10 yrs.</p></div>
        <div class="subcard"><div class="font-semibold mb-1" data-i18n="rc2Title">2. Technician &amp; Maakbaarheidsgat (p. 33)</div><p class="text-muted" data-i18n="rc2Body">Record €6,910M feasible 2026–28 budget (+44.4% vs IP2024) leaves a €520M planning gap (Table 4.1) and plans 458 feasible neighborhood upgrades against 888 required (51.6%); this is not a completed-work rate.</p></div>
        <div class="subcard"><div class="font-semibold mb-1" data-i18n="rc3Title">3. Spatial &amp; Nitrogen Delays (p. 112)</div><p class="text-muted" data-i18n="rc3Body">Land acquisition, permitting and nitrogen restrictions can delay projects. Magnitude and duration require project-level evidence.</p></div>
        <div class="subcard"><div class="font-semibold mb-1" data-i18n="rc4Title">4. Legacy 10 kV &amp; N-1 Reserve (p. 23)</div><p class="text-muted" data-i18n="rc4Body">Voltage uprating can improve utilization with suitable equipment and protection. N-1 and flexible operation remain dependent on network design and permitted contingencies.</p></div>
        <div class="subcard"><div class="font-semibold mb-1" data-i18n="rc5Title">5. Non-Coincident GTV Booking</div><p class="text-muted" data-i18n="rc5Body">Contracted peaks may be non-coincident. A GTO requires group and network assessment; the Pannenweg announcement does not establish a universal coincidence factor or 493 kW for 14 firms.</p></div>
      </div>
    </div>

    <div class="card mt-4" data-scroll-reveal>
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="clRegKicker">Industrial electrification • authored scenario</div>
          <div class="flex items-center gap-2">
            <h3 data-i18n="clRegTitle">All 20 Regional Industrial Clusters Register</h3>
            <span id="cluster-count-badge" class="badge">Showing 20 of 20</span>
          </div>
          <p class="text-xs text-muted mt-1" data-i18n-html="clRegSubHtml">MW, process and emissions figures are authored estimates without plant-level validation. Corporate notes are unverified. Select a row for map inspection or export the CSV.</p>
        </div>
        <div class="flex flex-wrap gap-2">
          <label for="cluster-domain-filter" class="sr-only">Filter industrial clusters by grid domain</label>
          <select id="cluster-domain-filter" class="ctrl-input">
            <option value="ALL" data-i18n="optDomAll">All Grid Domains (20 Clusters: ~2,408 MW &rarr; +9,640 MW)</option>
            <option value="Enexis_MS_Primary" data-i18n="optDomMs">Enexis 10/20 kV MS Primary Only (5 Clusters)</option>
            <option value="Mixed_TenneT_HS_and_Enexis_MS" data-i18n="optDomMix">Mixed TenneT HS + Enexis MS (11 Clusters)</option>
            <option value="Private_GDS_TenneT_Coupled" data-i18n="optDomGds">Private GDS + TenneT Coupled (3 Clusters)</option>
            <option value="TenneT_EHV_HS_Direct" data-i18n="optDomEhv">TenneT EHV/HS Direct Only (1 Cluster)</option>
          </select>
          <button type="button" class="btn-chip" data-action="export-clusters-csv" data-i18n="btnExportClusters">&#8681; Export 20 Clusters CSV</button>
        </div>
      </div>
      <div id="cluster-empty-wrap"></div>
      <div style="overflow-x:auto; max-height:430px;">
        <table>
          <thead>
            <tr>
              <th data-i18n="thClProv">Province</th>
              <th data-i18n="thClName">Cluster &amp; Key Facilities</th>
              <th data-i18n="thClDom">Grid Domain &amp; Tier</th>
              <th class="text-right" data-i18n="thClExist">Est. Baseload (Range)</th>
              <th class="text-right" data-i18n="thClAdd">+'30–'35 MW</th>
              <th class="text-right" data-i18n="thClPsi">&psi;<sub>proc</sub> / EF</th>
              <th data-i18n="thClSt">Coupled Enexis / TenneT Stations</th>
              <th data-i18n="thClSrc">Sources &amp; Power Copy</th>
            </tr>
          </thead>
          <tbody id="cluster-table-body"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 4: ALL 119 HS/MS STATIONS EXPLORER -->
  <section id="tab-stations" role="tabpanel" aria-labelledby="btn-tab-stations" class="tab-panel hidden">
    <div class="card">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="stKicker">Substation Capacity Register &bull; Bijlage 10.2, 10.4 &amp; 10.6</div>
          <div class="flex flex-wrap items-center gap-2">
            <h2 data-i18n="stTitle">Complete Verbatim Register of All 119 Enexis HS/MS Assessment Records</h2>
            <span id="station-count-badge" class="badge badge-blue">Showing 119 of 119 records</span>
          </div>
          <p class="text-xs text-muted mt-1" data-i18n-html="stSubHtml">Station values from the investment plan, with separately assembled coordinates. Source parity does not prove exact physical location; select a row for map inspection.</p>
        </div>
        <div class="table-toolbar">
          <div class="filter-field">
          <label for="station-search"><span class="ui-en">Search stations</span><span class="ui-nl">Zoek stations</span></label>
          <input id="station-search" type="text" class="ctrl-input" data-i18n-placeholder="stSearchPlaceholder" placeholder="Search station, ID (-a/-o), phase, IBN..." />
          </div>
          <div class="filter-field">
          <label for="station-prov-filter"><span class="ui-en">Province</span><span class="ui-nl">Provincie</span></label>
          <select id="station-prov-filter" class="ctrl-input">
            <option value="ALL" data-i18n="optStProvAll">All 5 Provinces (119 records)</option>
            <option value="Noord-Brabant" data-i18n="optStProvNB">Noord-Brabant (34)</option>
            <option value="Overijssel">Overijssel (31)</option>
            <option value="Limburg">Limburg (27)</option>
            <option value="Groningen">Groningen (15)</option>
            <option value="Drenthe">Drenthe (12)</option>
          </select>
          </div>
          <div class="filter-field">
          <label for="station-sort"><span class="ui-en">Sort by</span><span class="ui-nl">Sorteer op</span></label>
          <select id="station-sort" class="ctrl-input">
            <option value="flex_2026_desc" data-i18n="optSortF26">Sort: 2026 Total Flex (MWh) High &rarr; Low</option>
            <option value="flex_2030_desc" data-i18n="optSortF30">Sort: 2030 Total Flex (MWh) High &rarr; Low</option>
            <option value="flex_2035_desc" data-i18n="optSortF35">Sort: 2035 Total Flex (MWh) High &rarr; Low</option>
            <option value="def_1st_a_desc" data-i18n="optSortD1A">Sort: 1st-Yr Afname Deficit (MW) High &rarr; Low</option>
            <option value="def_2035_a_desc" data-i18n="optSortD35A">Sort: 2035 Afname Deficit (MW) High &rarr; Low</option>
            <option value="def_2035_o_desc" data-i18n="optSortD35O">Sort: 2035 Opwek Deficit (MW) High &rarr; Low</option>
            <option value="name_asc" data-i18n="optSortName">Sort: Station Name (A &rarr; Z)</option>
          </select>
          </div>
          <button type="button" class="btn-chip" data-action="export-stations-csv" data-i18n="btnExportStations">&#8681; Export 119 Stations CSV</button>
        </div>
      </div>

      <div id="station-empty-wrap"></div>
      <div style="overflow-x:auto; max-height:580px;">
        <table>
          <thead>
            <tr>
              <th data-i18n="thStName">Station (Voltage &amp; RD)</th>
              <th data-i18n="thStProv">Province</th>
              <th data-i18n="thStIds">IDs &amp; Copy</th>
              <th class="text-right" data-i18n="thStD1A">1st-Yr Afname</th>
              <th class="text-right" data-i18n="thStD35A">'35 Afname</th>
              <th class="text-right" data-i18n="thStD1O">1st-Yr Opwek</th>
              <th class="text-right" data-i18n="thStD35O">'35 Opwek</th>
              <th data-i18n="thStEnx">Enexis (A / O)</th>
              <th data-i18n="thStTen">TenneT (A / O)</th>
              <th class="text-right" data-i18n="thStFlex">'26 / '30 / '35 Flex (MWh)</th>
              <th data-i18n="thStIbn">Joint IBN &amp; Measure</th>
            </tr>
          </thead>
          <tbody id="station-table-body"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 5: FORMAL DATA SCHEMA & COLUMN-LEVEL LINEAGE -->
  <section id="tab-schema" role="tabpanel" aria-labelledby="btn-tab-schema" class="tab-panel hidden">
    <div class="card">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="scKicker">Data Governance &amp; Column Dictionary &bull; Gate 7 Verified</div>
          <div class="flex flex-wrap items-center gap-2">
            <h2 data-i18n="scTitle">Formal Data Schema &amp; Primary-Source Lineage (All 4 Datasets — 65 Columns)</h2>
            <span id="schema-count-badge" class="badge">Showing 30 of 30 cols</span>
          </div>
          <p class="text-xs text-muted mt-1" data-i18n-html="scSubHtml">100% column parity verified programmatically against the underlying CSV/JSON files in Gate 7 of <code>run_adversarial_quality_gate_tests.py</code>.</p>
        </div>
        <div class="flex flex-wrap gap-2">
          <label for="schema-dataset-select" class="sr-only">Select dataset schema</label>
          <select id="schema-dataset-select" class="ctrl-input">
            <option value="stations_matrix" data-i18n="optDs1">DS-01: enexis_hs_ms_stations_ip2026_matrix.csv (119 rows &times; 30 cols)</option>
            <option value="industrial_clusters" data-i18n="optDs2">DS-02: enexis_grootverbruikers_industrial_clusters.csv (20 rows &times; 22 cols)</option>
            <option value="province_polygons" data-i18n="optDs3">DS-03: nl_provinces_pdok_cbs_2024.json (12 MultiPolygons &times; 4 fields)</option>
            <option value="audit_and_solutions_ledgers" data-i18n="optDs4">DS-04: Audit (48) &amp; Solutions (33) Ledgers (81 rows &times; 9 fields)</option>
          </select>
          <label for="schema-col-search" class="sr-only">Search schema columns</label>
          <input id="schema-col-search" type="text" class="ctrl-input" data-i18n-placeholder="scSearchPlaceholder" placeholder="Search column, unit, Bijlage..." />
          <button type="button" class="btn-chip" data-action="export-schema-json" data-i18n="btnExportSchema">&#8681; Download Schema JSON</button>
        </div>
      </div>

      <div id="schema-meta-banner" class="subcard mb-3 text-xs"></div>
      <div id="schema-empty-wrap"></div>

      <div style="overflow-x:auto;">
        <table>
          <thead>
            <tr>
              <th data-i18n="thScPos">#</th>
              <th data-i18n="thScName">Column / Field Name</th>
              <th data-i18n="thScType">Data Type</th>
              <th data-i18n="thScUnit">Unit / CRS</th>
              <th data-i18n="thScNull">Nullable / Sentinel</th>
              <th data-i18n="thScDesc">Column Semantics &amp; Engineering Meaning</th>
              <th data-i18n="thScLin">Primary-Source Lineage</th>
              <th data-i18n="thScVal">Automated Gate Assertion</th>
            </tr>
          </thead>
          <tbody id="schema-table-body"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 6: SOLUTIONS CATALOG — DEPLOYED, IN TRIAL & HIGH-POTENTIAL R&D LEADS -->
  <section id="tab-solutions" role="tabpanel" aria-labelledby="btn-tab-solutions" class="tab-panel hidden">
    <div class="card solutions-cq-wrap">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="solKicker">Congestion Mitigation Portfolio &bull; Technical &amp; Regulatory Interventions</div>
          <div class="flex flex-wrap items-center gap-2">
            <h2 data-i18n="solTitle">Enexis Grid Congestion Solutions: Deployed (12), Live Trials (12) &amp; R&amp;D Leads (9)</h2>
            <span id="sol-count-badge" class="badge badge-emerald">Showing 33 of 33 entries</span>
          </div>
          <p class="text-xs text-muted mt-1" data-i18n="solSub">Solutions, pilots and research proposals with source references. Reported outcomes, estimates and synthetic scenarios have different evidence status.</p>
        </div>
        <div class="flex flex-wrap gap-2">
          <div class="flex flex-wrap gap-1" data-flip-group="sol-tiers" role="group" aria-label="Filter by Solution Maturity Tier">
            <button type="button" class="btn-chip active" tabindex="0" id="soltier-ALL" data-action="set-sol-tier" data-tier="ALL" data-i18n="solTierAll">All (33)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="soltier-Deployed at Scale" data-action="set-sol-tier" data-tier="Deployed at Scale" data-i18n="solTierDep">Deployed at Scale (12)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="soltier-In Trial / Pilot" data-action="set-sol-tier" data-tier="In Trial / Pilot" data-i18n="solTierTrl">In Trial / Pilot (12)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="soltier-High-Potential R&D Lead" data-action="set-sol-tier" data-tier="High-Potential R&D Lead" data-i18n="solTierRnd">High-Potential R&amp;D Leads (9)</button>
          </div>
          <label for="sol-search" class="sr-only">Search solutions</label>
          <input id="sol-search" type="text" class="ctrl-input" data-i18n-placeholder="solSearchPlaceholder" placeholder="Search FUN, GTO, Flex-e, RDT, GOTORK, BESS..." />
        </div>
      </div>

      <div id="sol-empty-wrap"></div>
      <div id="solutions-grid" class="solutions-grid"></div>
    </div>
  </section>

  <!-- TAB 7: PRIMARY-SOURCE DATA AUDIT LEDGER -->
  <section id="tab-audit" role="tabpanel" aria-labelledby="btn-tab-audit" class="tab-panel hidden">
    <div class="card">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="audKicker">Source provenance and substantive evidence status</div>
          <div class="flex flex-wrap items-center gap-2">
            <h2 data-i18n="audTitle">Source Evidence & Review Status</h2>
            <span id="audit-count-badge" class="badge badge-emerald">Showing 48 of 48 Source linked</span>
          </div>
          <p class="text-xs text-muted mt-1" data-i18n="audSub">URL availability does not verify a claim. Check source, date, scope and limitations; incomplete or unverified claims remain identified.</p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <div class="flex flex-wrap gap-1" data-flip-group="audit-cats" role="group" aria-label="Filter Audit Ledger by Category">
            <button type="button" class="btn-chip active" tabindex="0" id="audcat-ALL" data-action="set-audit-cat" data-cat="ALL" data-i18n="audCatAll">All (48)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="audcat-IP" data-action="set-audit-cat" data-cat="IP" data-i18n="audCatIp">IP 2026 &amp; GIS (10)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="audcat-QUEUE" data-action="set-audit-cat" data-cat="QUEUE" data-i18n="audCatQueue">Queues &amp; TSO Relief (9)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="audcat-ACM" data-action="set-audit-cat" data-cat="ACM" data-i18n="audCatAcm">ACM, GTO &amp; Tariffs (8)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="audcat-IND" data-action="set-audit-cat" data-cat="IND" data-i18n="audCatInd">Industry, Flex-e &amp; Freight (7)</button>
            <button type="button" class="btn-chip" tabindex="-1" id="audcat-PILOT" data-action="set-audit-cat" data-cat="PILOT" data-i18n="audCatPilot">Trials &amp; Multi-Carrier (14)</button>
          </div>
          <label for="audit-search" class="sr-only">Filter audit ledger</label>
          <input id="audit-search" type="text" class="ctrl-input" data-i18n-placeholder="audSearchPlaceholder" placeholder="Filter source references..." />
        </div>
      </div>
      <div id="audit-empty-wrap"></div>
      <div id="audit-ledger-list" style="display:flex; flex-direction:column; gap:10px;"></div>
    </div>
  </section>

  <!-- TAB 8: COMPREHENSIVE GLOSSARY OF ABBREVIATIONS & DOMAIN NOMENCLATURE -->
  <section id="tab-glossary" role="tabpanel" aria-labelledby="btn-tab-glossary" class="tab-panel hidden">
    <div class="card">
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div>
          <div class="section-kicker" data-i18n="glosKicker">Terminology &amp; Nomenclature &bull; English Prose + Preserved Dutch Domain Terms</div>
          <div class="flex flex-wrap items-center gap-2">
            <h2 data-i18n="glosTitle">Glossary of Grid, Regulatory, Physics &amp; Dutch Domain Nomenclature</h2>
            <span id="glossary-count-badge" class="badge badge-blue">Showing 112 of 112 terms</span>
          </div>
          <p class="text-xs text-muted mt-1" data-i18n="glosSub">Complete 112-entry reference written in international power-systems English while preserving official Dutch regulatory, statutory, and Enexis grid terminology in professional context.</p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <label for="glossary-search" class="sr-only">Filter abbreviations glossary</label>
          <input id="glossary-search" type="text" class="ctrl-input" style="width:265px;" data-i18n-placeholder="glosSearchPlaceholder" placeholder="Filter GTV, GOPACS, RDT, SOP, Flex-e, FUN..." />
          <button type="button" id="glossary-compare-btn" class="btn-chip" data-action="toggle-glossary-compare" aria-pressed="false" title="Compare Full Dutch, Full English &amp; English+Dutch Preserved side-by-side" data-i18n="btnGlosCompare">&#8644; Compare All 3 Modes</button>
          <button type="button" class="btn-chip" data-action="export-glossary-csv" title="Download all 112 glossary entries across all 3 language registers as UTF-8 CSV" data-i18n="btnExportGlossary">&#8681; Export Glossary CSV</button>
        </div>
      </div>

      <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
        <div class="flex flex-wrap gap-1" data-flip-group="glossary-cats" role="group" aria-label="Filter Glossary by Domain Category">
          <button type="button" class="btn-chip active" tabindex="0" id="gloscat-ALL" data-action="set-glossary-cat" data-cat="ALL" data-i18n="glosCatAll">All (112)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="gloscat-Grid & Voltage" data-action="set-glossary-cat" data-cat="Grid & Voltage" data-i18n="glosCat1">Grid &amp; Voltage (19)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="gloscat-Congestion & Planning" data-action="set-glossary-cat" data-cat="Congestion & Planning" data-i18n="glosCat2">Congestion &amp; Planning (19)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="gloscat-ACM & Market" data-action="set-glossary-cat" data-cat="ACM & Market" data-i18n="glosCat3">ACM &amp; Market (19)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="gloscat-Physics & Assets" data-action="set-glossary-cat" data-cat="Physics & Assets" data-i18n="glosCat4">Physics &amp; Assets (22)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="gloscat-GIS & Industry" data-action="set-glossary-cat" data-cat="GIS & Industry" data-i18n="glosCat5">GIS &amp; Industry (19)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="gloscat-Dutch Grid Phrases" data-action="set-glossary-cat" data-cat="Dutch Grid Phrases" data-i18n="glosCat6">Dutch Grid Phrases (14)</button>
        </div>
      </div>

      <!-- Quick Bottleneck & Project Code Syntax Decoder -->
      <div class="decoder-grid mb-3">
        <div class="subcard">
          <div class="section-kicker" data-i18n-html="dec1Kicker">Suffix <code>-a</code></div>
          <div class="text-xs font-semibold" data-i18n-html="dec1TitleHtml"><code>ZLH-a</code> &rarr; Afname (Offtake)</div>
          <p class="text-xs text-muted mt-1" data-i18n-html="dec1BodyHtml">Demand withdrawal bottleneck record in Enexis <em>Bijlage 10.2–10.6</em>.</p>
        </div>
        <div class="subcard">
          <div class="section-kicker" data-i18n-html="dec2Kicker">Suffix <code>-o</code></div>
          <div class="text-xs font-semibold" data-i18n-html="dec2TitleHtml"><code>ZLH-o</code> &rarr; Opwek (Feed-In)</div>
          <p class="text-xs text-muted mt-1" data-i18n-html="dec2BodyHtml">Solar PV / wind / WKK reverse generation bottleneck record.</p>
        </div>
        <div class="subcard">
          <div class="section-kicker" data-i18n-html="dec3Kicker">Suffix <code>-i1 / -i2</code></div>
          <div class="text-xs font-semibold" data-i18n-html="dec3TitleHtml"><code>ESDW-i1/i2</code> &rarr; Expansion Stages</div>
          <p class="text-xs text-muted mt-1" data-i18n-html="dec3BodyHtml">Sequential transformer or MS switchgear reinforcement projects.</p>
        </div>
        <div class="subcard">
          <div class="section-kicker" data-i18n-html="dec4Kicker">Prefix <code>NB-</code> &amp; Split Bus</div>
          <div class="text-xs font-semibold" data-i18n-html="dec4TitleHtml"><code>NB-MDK-i1</code> &bull; <code>VVL10/20</code></div>
          <p class="text-xs text-muted mt-1" data-i18n-html="dec4BodyHtml">Planned greenfield substation (<em>Nieuwbouw</em>) &amp; split 10/20 kV busbars.</p>
        </div>
      </div>

      <div id="glossary-empty-wrap"></div>
      <div class="table-wrap" style="max-height:660px; overflow-y:auto;">
        <table>
          <thead id="glossary-table-head">
            <tr>
              <th style="min-width:165px;">Abbreviation / Phrase</th>
              <th style="min-width:210px;">Dutch / Preserved Domain Term</th>
              <th style="min-width:195px;">English Meaning</th>
              <th style="min-width:145px;">Category</th>
              <th>Engineering &amp; Regulatory Definition</th>
              <th style="min-width:135px;">Context</th>
            </tr>
          </thead>
          <tbody id="glossary-table-body"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 9: DUTCH ENERGY INDUSTRY ARCHITECTURE, EDSN & MARKET-SHARE DISTRIBUTIONS -->
  <section id="tab-market" role="tabpanel" aria-labelledby="btn-tab-market" class="tab-panel hidden">
{market_section_html}
  </section>

  <!-- TAB 10: NETWORK CONGESTION ECONOMICS, INTERNATIONAL BENCHMARKS & TOP-5 RANKED SOLUTIONS -->
  <section id="tab-congestion" role="tabpanel" aria-labelledby="btn-tab-congestion" class="tab-panel hidden">
{congestion_section_html}
  </section>

    </div>
  </div>
  <footer class="card mt-4 text-xs text-muted text-center" style="padding:14px 18px;">
    <strong>Netherlands &amp; Enexis Grid Congestion Suite (v2.2)</strong> &bull;
    <a href="pages/start.html">Starting Portal</a> &bull;
    <a href="pages/grid_congestion_nl.html">Network Congestion &amp; Top-5 Solutions</a> &bull;
    <a href="pages/energy_market_nl.html">NL Energy Market &amp; EDSN</a> &bull;
    <a href="pages/grid_congestion_3d.html">3D Substation Twin</a> &bull;
    <a href="hackathon-idea-prep.html">Hackathon Prep</a> &bull;
    <a href="hackathon-solution-draft/index.html">Solution Drafts</a> &bull;
    <a href="docs/Enexis_Grid_Congestion_Technical_Report.md">Technical Monograph</a>
  </footer>

</main>
{STUDIO_MODALS_HTML}

<script>
{SOURCE_LINK_JS}
  const STATIONS = {json.dumps(stations_data, ensure_ascii=False)};
  const CLUSTERS = {json.dumps(clusters_data, ensure_ascii=False)};
  const AUDIT_LEDGER = {json.dumps(full_audit_ledger, ensure_ascii=False)};
  const DATASET_SCHEMAS = {json.dumps(DATASET_SCHEMAS, ensure_ascii=False)};
  const SOLUTIONS_CATALOG = {json.dumps(SOLUTIONS_CATALOG, ensure_ascii=False)};
  const GLOSSARY_TERMS = {json.dumps(GLOSSARY_TERMS, ensure_ascii=False)};
  const MARKET_ENTITIES = {json.dumps(MARKET_ENTITIES, ensure_ascii=False)};
  const EDSN_PLATFORMS = {json.dumps(EDSN_PLATFORMS, ensure_ascii=False)};
  const CONGESTION_DATA = {json.dumps(congestion_payload, ensure_ascii=False)};
  const I18N_BUNDLE = {json.dumps(I18N_BUNDLE, ensure_ascii=False)};
  const RAW_STATIONS_CSV_ROWS = {json.dumps(st_rows, ensure_ascii=False)};
  const RAW_CLUSTERS_CSV_ROWS = {json.dumps(cl_rows, ensure_ascii=False)};
  const IP2026_PDF_URL = {json.dumps(IP2026_PDF_URL)};
  const PROVINCE_SUMMARIES = {json.dumps(PROVINCE_SUMMARIES, ensure_ascii=False)};
  const PROV_VIEWBOXES = {json.dumps(prov_viewboxes)};

  // Core shared view state declared prior to Delight & Motion Engine
  let curVB = [0, 0, 620, 720];
  let vbAnimId = 0;
  let selectedItem = {{ type: 'province', id: 'Noord-Brabant' }};
  let isPanning = false, panStart = [0, 0], vbStart = [0, 0];
  let activeOpenSwitch = 'E_TIE_4_5';
  let activeHorizonYear = 2026;
  let activeSolutionTier = 'ALL';
  let activeAuditCat = 'ALL';
  let activeGlossaryCat = 'ALL';
  let activeMarketRole = 'ALL';
  let currentLangMode = 'en-nl';
  let glossaryCompareAll = false;

{DELIGHT_ENGINE_JS}

  function applyViewBox() {{
    const svg = document.getElementById('nl-map-svg');
    if (svg) svg.setAttribute('viewBox', curVB.map(v => v.toFixed(1)).join(' '));
  }}
  function animateViewBox(targetVB) {{
    if (vbAnimId) TimerRegistry.cancelFrame(vbAnimId);
    if (!canAnimate()) {{
      curVB = [...targetVB];
      applyViewBox();
      return;
    }}
    const startVB = [...curVB];
    const t0 = typeof performance !== 'undefined' ? performance.now() : Date.now();
    const dur = 280;
    function frame(now) {{
      const p = Math.min(1, Math.max(0, (now - t0) / dur));
      const ease = 1 - Math.pow(1 - p, 3);
      curVB = startVB.map((s, i) => s + (targetVB[i] - s) * ease);
      applyViewBox();
      if (p < 1) vbAnimId = TimerRegistry.requestFrame(frame, 'viewbox');
    }}
    vbAnimId = TimerRegistry.requestFrame(frame, 'viewbox');
  }}
  function zoomToProvince(pName) {{
    const target = [...(PROV_VIEWBOXES[pName] || PROV_VIEWBOXES.ALL)];
    animateViewBox(target);
    document.querySelectorAll('[id^="zbtn-"]').forEach(b => {{
      const isAct = b.id === 'zbtn-' + pName;
      b.classList.toggle('active', isAct);
      b.setAttribute('tabindex', isAct ? '0' : '-1');
    }});
    syncFlipGlider('prov-zoom');
    if (pName !== 'ALL') selectProvince(pName);
  }}
  function stepZoom(factor) {{
    const cx = curVB[0] + curVB[2] / 2;
    const cy = curVB[1] + curVB[3] / 2;
    const rawW = curVB[2] * factor;
    const nw = Math.max(70, Math.min(620, rawW));
    const nh = Math.max(80, Math.min(720, curVB[3] * factor));
    if (Math.abs(nw - curVB[2]) < 0.5) {{
      triggerMicroShake(document.getElementById('map-svg-container'));
      return;
    }}
    animateViewBox([cx - nw / 2, cy - nh / 2, nw, nh]);
  }}

  function populateQuickJump() {{
    const sel = document.getElementById('map-quick-jump');
    if (!sel) return;
    const prevVal = sel.value || '';
    sel.innerHTML = `<option value="">${{escapeHtml(tUi('jumpPlaceholder', 'Jump to station or cluster...'))}}</option>`;
    if (Array.isArray(sel.children)) sel.children.length = 0;
    const stSorted = STATIONS.map((s, idx) => ({{ s, idx }})).sort((a, b) => b.s.flex_2026 - a.s.flex_2026 || b.s.def_1st_a - a.s.def_1st_a);
    const grpSt = document.createElement('optgroup');
    grpSt.label = tUi('jumpGrpSt', '119 HS/MS Stations (by Congested Flex/MW)');
    stSorted.forEach(({{ s, idx }}) => {{
      const opt = document.createElement('option');
      opt.value = 'st:' + idx;
      opt.textContent = `${{s.name}} (${{fmtProv(s.province)}} — ${{s.def_1st_a}} MW / ${{s.flex_2026.toLocaleString()}} MWh)`;
      grpSt.appendChild(opt);
    }});
    const grpCl = document.createElement('optgroup');
    grpCl.label = tUi('jumpGrpCl', '20 Regional Industrial Clusters');
    CLUSTERS.forEach((c, idx) => {{
      const locCl = getLocalizedCluster(c);
      const opt = document.createElement('option');
      opt.value = 'cl:' + idx;
      opt.textContent = `${{locCl.name}} (+${{c.add_mw}} MW)`;
      grpCl.appendChild(opt);
    }});
    sel.appendChild(grpSt);
    sel.appendChild(grpCl);
    if (prevVal) sel.value = prevVal;
  }}

  function flyToEntity(val, skipUrl = false) {{
    if (!val) return;
    const [kind, rawIdx] = val.split(':');
    const idx = parseInt(rawIdx, 10);
    if (kind === 'st' && STATIONS[idx]) {{
      const st = STATIONS[idx];
      selectStation(idx, skipUrl);
      animateViewBox([Math.max(0, st.svg_x - 85), Math.max(0, st.svg_y - 95), 170, 190]);
    }} else if (kind === 'cl' && CLUSTERS[idx]) {{
      const cl = CLUSTERS[idx];
      selectCluster(idx, skipUrl);
      animateViewBox([Math.max(0, cl.svg_x - 90), Math.max(0, cl.svg_y - 100), 180, 200]);
    }}
  }}

  // Instant Floating HUD Tooltip on Map
  const mapTipEl = document.getElementById('map-tooltip');
  const mapWrapEl = document.getElementById('map-svg-container');
  function moveMapTooltip(e) {{
    if (!mapTipEl || !mapWrapEl || !mapTipEl.classList.contains('visible')) return;
    const rect = mapWrapEl.getBoundingClientRect();
    let x = e.clientX - rect.left + 14;
    let y = e.clientY - rect.top + 14;
    if (x + 285 > rect.width) x = Math.max(8, e.clientX - rect.left - 285);
    if (y + 110 > rect.height) y = Math.max(8, e.clientY - rect.top - 105);
    mapTipEl.style.left = x + 'px';
    mapTipEl.style.top = y + 'px';
  }}
  function showMapTooltip(html, e) {{
    if (!mapTipEl) return;
    mapTipEl.innerHTML = html;
    mapTipEl.classList.add('visible');
    mapTipEl.setAttribute('aria-hidden', 'false');
    if (e) moveMapTooltip(e);
  }}
  function hideMapTooltip() {{
    if (!mapTipEl) return;
    mapTipEl.classList.remove('visible');
    mapTipEl.setAttribute('aria-hidden', 'true');
  }}
  function showProvTooltip(e, pName) {{
    const p = getLocalizedProvince(pName);
    if (!p) return;
    const lblA = currentLangMode === 'en' ? "'26 Demand" : "'26 Afname";
    const lblCm = currentLangMode === 'nl' ? 'CM-onderzoeken' : 'CM studies';
    showMapTooltip(
      `<div class="font-bold">${{escapeHtml(fmtProv(pName))}} <span class="text-muted">(${{escapeHtml(p.stations)}})</span></div>` +
      `<div class="mt-1"><strong>${{lblA}}:</strong> <span class="text-red font-bold">${{p.afname_2026}} MW</span> &rarr; ${{p.afname_2035}} MW ('35)</div>` +
      `<div class="text-muted"><strong>'26 Flex:</strong> <strong style="color:var(--fg);">${{p.flex_2026.toLocaleString()}} MWh</strong> &bull; ${{p.cm_reports}} ${{lblCm}}</div>`,
      e
    );
  }}

  // Attach mouse wheel zoom & drag pan on SVG
  (function initMapInteractions() {{
    const svg = document.getElementById('nl-map-svg');
    if (!svg) return;
    svg.addEventListener('wheel', (e) => {{
      e.preventDefault();
      stepZoom(e.deltaY < 0 ? 0.82 : 1.22);
    }}, {{ passive: false }});
    svg.addEventListener('mousedown', (e) => {{
      if (e.target && e.target.closest && e.target.closest('.station-dot')) return;
      isPanning = true;
      panStart = [e.clientX, e.clientY];
      vbStart = [curVB[0], curVB[1]];
    }});
    window.addEventListener('mousemove', (e) => {{
      if (!isPanning) return;
      const rect = svg.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      const dx = (e.clientX - panStart[0]) * (curVB[2] / rect.width);
      const dy = (e.clientY - panStart[1]) * (curVB[3] / rect.height);
      curVB[0] = vbStart[0] - dx;
      curVB[1] = vbStart[1] - dy;
      applyViewBox();
    }});
    window.addEventListener('mouseup', () => {{ isPanning = false; }});
  }})();

  function syncTopicNavigation() {{
    const label = document.getElementById('atlas-current-topic');
    const active = document.querySelector('.tab-btn[aria-selected="true"] .ellipsis-guard');
    if (label && active) label.textContent = active.textContent;
  }}

  function revealActiveTopic(closeChooser = false) {{
    const picker = document.getElementById('atlas-topic-picker');
    const mobile = window.matchMedia('(max-width: 900px)').matches;
    if (mobile && closeChooser && picker && picker.open) {{
      picker.open = false;
      picker.querySelector('summary').focus({{ preventScroll: true }});
    }}
    const workspace = document.getElementById('atlas-workspace');
    if (workspace) window.scrollTo({{ top: workspace.getBoundingClientRect().top + window.scrollY - (mobile ? 16 : 96), behavior: 'auto' }});
  }}

  function switchTab(tabId, skipUrl = false) {{
    // Market and Costs & top-5 are standalone pages: old deep links (?tab=), keys and search results go there.
    const standalonePage = {{ 'tab-market': 'pages/energy_market_nl.html', 'tab-congestion': 'pages/grid_congestion_nl.html' }}[tabId];
    if (standalonePage) {{
      workspaceState.lastPageLink = standalonePage;
      try {{ if (skipUrl) window.location.replace(standalonePage); else window.location.assign(standalonePage); }} catch (_) {{}}
      return;
    }}
    const panel = document.getElementById(tabId);
    if (!panel) return;
    TimerRegistry.clearScope('tab-transient');
    workspaceState.activeTab = tabId;
    document.querySelectorAll('.tab-panel').forEach(el => el.classList.add('hidden'));
    document.querySelectorAll('.tab-btn').forEach(el => {{
      const isSel = el.id === 'btn-' + tabId;
      el.setAttribute('aria-selected', isSel ? 'true' : 'false');
      el.setAttribute('tabindex', isSel ? '0' : '-1');
    }});
    panel.classList.remove('hidden');
    syncTopicNavigation();
    syncFlipGlider('main-tabs');
    panel.querySelectorAll('[data-flip-group]').forEach(g => syncFlipGlider(g, true));
    cascadeReveal(`#${{tabId}} > .card, #${{tabId}} .map-layout > .card, #${{tabId}} .sol-card`, 'tab-transient');
    syncFaviconAndTitle();
    if (!skipUrl) syncStateToUrl();
  }}

  function phaseBadgeColor(ph) {{
    if (ph.includes('Fase 2')) return 'text-red font-semibold';
    if (ph.includes('Fase 1')) return 'text-amber font-semibold';
    return 'text-emerald';
  }}
  function phasePill(ph) {{
    const cls = ph.includes('Fase 2') ? 'phase-2' : (ph.includes('Fase 1') ? 'phase-1' : 'phase-0');
    return `<span class="phase-pill ${{cls}}">${{escapeHtml(fmtPhase(ph))}}</span>`;
  }}

  function getStationMetricAndStyle(st, mode) {{
    const isNl = currentLangMode === 'nl';
    const isEn = currentLangMode === 'en';
    if (mode === 'afname_2026') {{
      const val = st.yr_a === '2026' ? st.def_1st_a : 0;
      const r = Math.max(4.0, Math.min(13.0, 4.0 + Math.sqrt(val) * 0.85));
      const col = val >= 20 ? '#dc2626' : (val > 0 ? '#d97706' : '#059669');
      const lbl = isNl ? `2026 Afnametekort: ${{val.toFixed(1)}} MW (2035: ${{st.def_2035_a}} MW)`
        : (isEn ? `2026 Demand Deficit: ${{val.toFixed(1)}} MW (2035: ${{st.def_2035_a}} MW)` : `2026 Afname Deficit: ${{val.toFixed(1)}} MW (2035: ${{st.def_2035_a}} MW)`);
      return [col, r, lbl];
    }} else if (mode === 'flex_2026_a') {{
      const val = st.flex_2026_a;
      const r = Math.max(4.0, Math.min(13.5, 4.0 + Math.sqrt(val / 1000) * 0.88));
      const col = val >= 10000 ? '#dc2626' : (val > 0 ? '#d97706' : '#059669');
      const lbl = isNl ? `2026 Afname-flex: ${{val.toLocaleString()}} MWh (Opwek: ${{st.flex_2026_o.toLocaleString()}} MWh)`
        : (isEn ? `2026 Demand Flex: ${{val.toLocaleString()}} MWh (Feed-In: ${{st.flex_2026_o.toLocaleString()}} MWh)` : `2026 Afname Flex: ${{val.toLocaleString()}} MWh (Opwek: ${{st.flex_2026_o.toLocaleString()}} MWh)`);
      return [col, r, lbl];
    }} else if (mode === 'flex_2026_o') {{
      const val = st.flex_2026_o;
      const r = Math.max(4.0, Math.min(13.0, 4.0 + Math.sqrt(val / 100) * 1.05));
      const col = val >= 500 ? '#dc2626' : (val > 0 ? '#d97706' : '#059669');
      const lbl = isNl ? `2026 Opwek-flex: ${{val.toLocaleString()}} MWh (2035 Opwek-flex: ${{st.flex_2035_o.toLocaleString()}} MWh)`
        : (isEn ? `2026 Feed-In Flex: ${{val.toLocaleString()}} MWh (2035 Feed-In Flex: ${{st.flex_2035_o.toLocaleString()}} MWh)` : `2026 Opwek Flex: ${{val.toLocaleString()}} MWh (2035 Opwek Flex: ${{st.flex_2035_o.toLocaleString()}} MWh)`);
      return [col, r, lbl];
    }} else if (mode === 'enexis_phase') {{
      const ph = st.enexis_a;
      const col = ph.includes('Fase 2') ? '#dc2626' : (ph.includes('Fase 1') ? '#d97706' : '#059669');
      const lbl = isNl ? `Enexis lokale schaarste — Afname: ${{fmtPhase(st.enexis_a)}} | Opwek: ${{fmtPhase(st.enexis_o)}}`
        : (isEn ? `Enexis Local Scarcity — Demand: ${{fmtPhase(st.enexis_a)}} | Feed-In: ${{fmtPhase(st.enexis_o)}}` : `Enexis Local Scarcity — Afname: ${{st.enexis_a}} | Opwek: ${{st.enexis_o}}`);
      return [col, 5.6, lbl];
    }} else if (mode === 'tennet_phase') {{
      const ph = st.tennet_a;
      const col = ph.includes('Fase 2') ? '#dc2626' : (ph.includes('Fase 1') ? '#d97706' : '#059669');
      const lbl = isNl ? `TenneT bovenliggende schaarste — Afname: ${{fmtPhase(st.tennet_a)}} | Opwek: ${{fmtPhase(st.tennet_o)}}`
        : (isEn ? `TenneT Upstream Scarcity — Demand: ${{fmtPhase(st.tennet_a)}} | Feed-In: ${{fmtPhase(st.tennet_o)}}` : `TenneT Upstream Scarcity — Afname: ${{st.tennet_a}} | Opwek: ${{st.tennet_o}}`);
      return [col, 5.6, lbl];
    }} else {{
      const val = st.def_2035_o;
      const r = Math.max(4.0, Math.min(13.0, 4.0 + Math.sqrt(val) * 0.65));
      const col = val >= 30 ? '#dc2626' : (val > 0 ? '#d97706' : '#059669');
      const lbl = isNl ? `2035 Opwektekort: ${{val.toFixed(1)}} MW (1e jr ${{st.yr_o}}: ${{st.def_1st_o}} MW)`
        : (isEn ? `2035 Feed-In Deficit: ${{val.toFixed(1)}} MW (1st-Yr ${{st.yr_o}}: ${{st.def_1st_o}} MW)` : `2035 Opwek Deficit: ${{val.toFixed(1)}} MW (1st-Yr ${{st.yr_o}}: ${{st.def_1st_o}} MW)`);
      return [col, r, lbl];
    }}
  }}

  function syncSelectedProvincePolygon(provName) {{
    document.querySelectorAll('.prov-path').forEach(el => {{
      el.classList.toggle('is-selected', el.getAttribute('data-prov') === provName);
    }});
  }}

  function renderSelectionRing() {{
    const selectionLabel = document.getElementById('map-current-selection');
    if (selectionLabel) selectionLabel.textContent = selectedItem.type === 'province'
      ? fmtProv(selectedItem.id) : (selectedItem.type === 'station' ? STATIONS[selectedItem.id]?.name : CLUSTERS[selectedItem.id]?.name) || '';
    const selLayer = document.getElementById('map-selection-layer');
    selLayer.innerHTML = '';
    if (selectedItem.type === 'station') {{
      const st = STATIONS[selectedItem.id];
      selLayer.innerHTML =
        `<circle cx="${{st.svg_x}}" cy="${{st.svg_y}}" r="14.5" fill="none" stroke="var(--blue)" stroke-width="1.5" class="beacon-ring" />` +
        `<circle cx="${{st.svg_x}}" cy="${{st.svg_y}}" r="10.2" fill="none" stroke="var(--fg)" stroke-width="1.8" stroke-dasharray="3,2" />`;
    }} else if (selectedItem.type === 'cluster') {{
      const cl = CLUSTERS[selectedItem.id];
      selLayer.innerHTML =
        `<circle cx="${{cl.svg_x}}" cy="${{cl.svg_y}}" r="15" fill="none" stroke="var(--blue)" stroke-width="1.5" class="beacon-ring" />` +
        `<circle cx="${{cl.svg_x}}" cy="${{cl.svg_y}}" r="10.6" fill="none" stroke="var(--fg)" stroke-width="1.8" stroke-dasharray="3,2" />`;
    }}
  }}

  function updateMapLegend(mode, showClusters) {{
    const nl = currentLangMode === 'nl';
    const mixed = currentLangMode === 'en-nl';
    const legends = {{
      afname_2026: [nl ? 'Afnametekort 2026 · MW' : '2026 demand deficit · MW', '≥ 20 MW', '> 0 – < 20 MW', '0 MW'],
      flex_2026_a: [nl ? 'Flexbehoefte afname 2026 · MWh' : '2026 demand flexibility · MWh', '≥ 10,000 MWh', '> 0 – < 10,000 MWh', '0 MWh'],
      flex_2026_o: [nl ? 'Flexbehoefte opwek 2026 · MWh' : '2026 feed-in flexibility · MWh', '≥ 500 MWh', '> 0 – < 500 MWh', '0 MWh'],
      enexis_phase: [nl ? 'Enexis · lokale afnamefase' : 'Enexis · local demand phase', nl ? 'Fase 2' : 'Phase 2', nl ? 'Fase 1 / 1a' : 'Phase 1 / 1a', nl ? 'Fase 0' : 'Phase 0'],
      tennet_phase: [nl ? 'TenneT · bovenliggende afnamefase' : 'TenneT · upstream demand phase', nl ? 'Fase 2' : 'Phase 2', nl ? 'Fase 1 / 1a' : 'Phase 1 / 1a', nl ? 'Fase 0' : 'Phase 0'],
      opwek_2035: [nl ? 'Opwektekort 2035 · MW' : '2035 feed-in deficit · MW', '≥ 30 MW', '> 0 – < 30 MW', '0 MW']
    }};
    const labels = legends[mode] || legends.afname_2026;
    const appendix = mode.startsWith('flex_') ? '10.6' : mode.endsWith('_phase') ? '10.4' : '10.2';
    const title = mixed ? labels[0].replace('demand', 'Afname').replace('feed-in', 'Opwek') : labels[0];
    document.getElementById('map-legend-title').textContent = title + ' · ' + (nl || mixed ? 'Bijlage ' : 'Appendix ') + appendix;
    ['high', 'mid', 'low'].forEach((level, index) => {{
      const colour = ['#dc2626', '#d97706', '#059669'][index];
      const label = nl ? labels[index + 1].replaceAll('10,000', '10.000') : mixed ? labels[index + 1].replace('Phase', 'Fase') : labels[index + 1];
      document.getElementById('map-legend-' + level).innerHTML = `<span style="color:${{colour}};" aria-hidden="true">●</span> ${{escapeHtml(label)}}`;
    }});
    document.querySelector('[data-i18n-html="leg4Html"]').hidden = !showClusters;
  }}

  function renderMapNodes() {{
    const mode = document.getElementById('map-color-mode').value;
    const showClusters = document.getElementById('toggle-clusters').checked;
    updateMapLegend(mode, showClusters);
    const stLayer = document.getElementById('map-stations-layer');
    const clLayer = document.getElementById('map-clusters-layer');
    const tickLayer = document.getElementById('map-colocated-ticks');
    const haloLayer = document.getElementById('map-halos-layer');
    stLayer.innerHTML = '';
    clLayer.innerHTML = '';
    tickLayer.innerHTML = '';
    haloLayer.innerHTML = '';

    // Sort stations descending by radius so smaller markers sit on top and are never occluded
    const decorated = STATIONS.map((st, idx) => {{
      const [col, r, tip] = getStationMetricAndStyle(st, mode);
      return {{ st, idx, col, r, tip }};
    }}).sort((a, b) => b.r - a.r);

    decorated.forEach(({{ st, idx, col, r, tip }}) => {{
      if (col === '#dc2626' && r >= 7.5) {{
        const halo = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        halo.setAttribute('cx', st.svg_x);
        halo.setAttribute('cy', st.svg_y);
        halo.setAttribute('r', (r * 1.9).toFixed(1));
        halo.setAttribute('fill', 'url(#hotspot-halo)');
        haloLayer.appendChild(halo);
      }}
      if (st.svg_x !== st.anchor_x || st.svg_y !== st.anchor_y) {{
        const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        line.setAttribute('x1', st.anchor_x);
        line.setAttribute('y1', st.anchor_y);
        line.setAttribute('x2', st.svg_x);
        line.setAttribute('y2', st.svg_y);
        line.setAttribute('stroke', 'var(--map-enexis-stroke)');
        line.setAttribute('stroke-width', '1.1');
        tickLayer.appendChild(line);
      }}
      const c = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
      c.setAttribute('cx', st.svg_x);
      c.setAttribute('cy', st.svg_y);
      c.setAttribute('r', r.toFixed(1));
      c.setAttribute('fill', col);
      c.setAttribute('fill-opacity', '0.94');
      c.setAttribute('stroke', 'var(--map-marker-stroke)');
      c.setAttribute('stroke-width', '1.4');
      c.setAttribute('class', 'station-dot');
      c.setAttribute('tabindex', '0');
      c.setAttribute('role', 'button');
      c.setAttribute('data-station-idx', String(idx));
      c.setAttribute('aria-label', `${{st.name}} (${{fmtProv(st.province)}}): ${{tip}}`);
      const t = document.createElementNS('http://www.w3.org/2000/svg', 'title');
      t.textContent = `${{st.name}} (${{fmtProv(st.province)}}, RD ${{st.rd_x}}, ${{st.rd_y}}) — ${{tip}}`;
      c.appendChild(t);
      stLayer.appendChild(c);
    }});

    if (showClusters) {{
      CLUSTERS.forEach((cl, idx) => {{
        const locCl = getLocalizedCluster(cl);
        const rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
        const sz = 8.4;
        rect.setAttribute('x', (cl.svg_x - sz / 2).toFixed(1));
        rect.setAttribute('y', (cl.svg_y - sz / 2).toFixed(1));
        rect.setAttribute('width', sz);
        rect.setAttribute('height', sz);
        rect.setAttribute('transform', `rotate(45 ${{cl.svg_x}} ${{cl.svg_y}})`);
        rect.setAttribute('fill', 'var(--map-cluster-fill)');
        rect.setAttribute('stroke', 'var(--map-marker-stroke)');
        rect.setAttribute('stroke-width', '1.5');
        rect.setAttribute('class', 'station-dot');
        rect.setAttribute('tabindex', '0');
        rect.setAttribute('role', 'button');
        rect.setAttribute('data-cluster-idx', String(idx));
        rect.setAttribute('aria-label', `${{locCl.name}}: ${{cl.exist_range}}, +${{cl.add_mw}} MW`);
        const t = document.createElementNS('http://www.w3.org/2000/svg', 'title');
        t.textContent = `[${{fmtClusterDomain(cl.domain)}}] ${{locCl.name}}: ~${{cl.exist_mw}} MW (${{cl.exist_range}}) -> +${{cl.add_mw}} MW ('30-'35)`;
        rect.appendChild(t);
        clLayer.appendChild(rect);
      }});
    }}
    renderSelectionRing();
  }}

  function selectProvince(provName, skipUrl = false) {{
    const p = getLocalizedProvince(provName);
    if (!p) return;
    selectedItem = {{ type: 'province', id: provName }};
    syncSelectedProvincePolygon(provName);
    renderSelectionRing();
    syncFaviconAndTitle();
    if (!skipUrl) syncStateToUrl();
    const isNl = currentLangMode === 'nl';
    const isEn = currentLangMode === 'en';
    const profTitle = isNl ? 'Provinciaal Congestieprofiel' : 'Provincial Congestion Profile';
    const cmLbl = isNl ? 'CM-onderzoeken' : 'CM Studies';
    const kpi1 = isNl ? 'HS/MS-onderstations' : (isEn ? 'HV/MV Substations' : 'HS/MS Substations');
    const expSub = isNl ? `${{p.expansions}} uitbr. + ${{p.new_stations}} nieuw` : `${{p.expansions}} exp + ${{p.new_stations}} new`;
    const kpi2 = isNl ? 'Afnamesom (KM)' : (isEn ? 'Demand Sum (CP)' : 'Afname Sum (KM)');
    const kpi3 = isNl ? 'Flexbehoefte (B10.6)' : (isEn ? 'Directional Flex (A10.6)' : 'Directional Flex (B10.6)');
    const botTitle = isNl ? 'Zwaarst belaste HS/MS-stations & Ingetrokken onderzoeken'
      : (isEn ? 'Most Congested HV/MV Substations & Withdrawn Studies' : 'Hardest Congested HS/MS Stations &amp; Withdrawn Studies');
    const conTitle = isNl ? 'Belangrijkste industriële bijdragers (TSO/GDS vs. Enexis MS)'
      : (isEn ? 'Major Industrial Contributors (TSO/CDS vs. Enexis MV)' : 'Major Industrial Contributors (TSO/GDS vs. Enexis MS)');
    document.getElementById('map-inspector').innerHTML = `
      <div class="flex items-center justify-between mb-3" style="border-bottom:1px solid var(--border); padding-bottom:10px;">
        <div>
          <div class="section-kicker">${{profTitle}}</div>
          <h3>${{escapeHtml(fmtProv(provName))}}</h3>
        </div>
        <span class="badge">${{p.cm_reports}} ${{cmLbl}}</span>
      </div>
      <div class="inspector-kpis mb-3 text-xs">
        <div class="subcard">
          <div class="text-muted">${{kpi1}}</div>
          <div class="font-bold mt-1">${{escapeHtml(p.stations)}}</div>
          <div class="text-muted">${{expSub}}</div>
        </div>
        <div class="subcard">
          <div class="text-muted">${{kpi2}}</div>
          <div class="font-bold text-red mt-1">${{p.afname_2026}} MW ('26)</div>
          <div class="text-muted">${{p.afname_2035}} MW ('35)</div>
        </div>
        <div class="subcard">
          <div class="text-muted">${{kpi3}}</div>
          <div class="font-bold mt-1">${{p.flex_2026.toLocaleString()}} MWh ('26)</div>
          <div class="text-muted">${{p.flex_2026_a.toLocaleString()}} A + ${{p.flex_2026_o.toLocaleString()}} O</div>
        </div>
      </div>
      <details class="reading-details text-xs">
        <summary>${{botTitle}}</summary>
        <p class="text-muted mt-1">${{escapeHtml(p.region)}}</p>
        <p class="text-muted mt-1">${{escapeHtml(p.top_bottlenecks)}}</p>
      </details>
      <details class="reading-details text-xs">
        <summary>${{conTitle}}</summary>
        <p class="text-muted mt-1">${{escapeHtml(p.key_contributors)}}</p>
      </details>
    `;
  }}

  function selectStation(idx, skipUrl = false) {{
    const st = STATIONS[idx];
    if (!st) return;
    selectedItem = {{ type: 'station', id: idx }};
    syncSelectedProvincePolygon(st.province);
    renderSelectionRing();
    syncFaviconAndTitle();
    if (!skipUrl) syncStateToUrl();
    const isPinned = workspaceState.bookmarkedStations.has(idx);
    const isNl = currentLangMode === 'nl';
    const isEn = currentLangMode === 'en';
    const stKicker = isNl ? `${{fmtProv(st.province)}} &bull; Primair HS/MS-station (${{st.voltage}})`
      : (isEn ? `${{fmtProv(st.province)}} &bull; Primary HV/MV Substation (${{st.voltage}})` : `${{st.province}} &bull; Primary HS/MS Station (${{st.voltage}})`);
    const pinLbl = isPinned ? tUi('pinnedBtn', '\u2605 Pinned') : tUi('pinBtn', '\u2606 Pin');
    const copyLbl = tUi('copyBtn', 'Copy');
    const lblA = isNl ? 'Afnametekort (Bijlage 10.2 KM)' : (isEn ? 'Demand Deficit (Appendix 10.2 CP)' : 'Afname Deficit (Bijlage 10.2 KM)');
    const lblO = isNl ? 'Opwektekort (Bijlage 10.2 KM)' : (isEn ? 'Feed-In Deficit (Appendix 10.2 CP)' : 'Opwek Deficit (Bijlage 10.2 KM)');
    const yr1Lbl = isNl ? '1e jr' : '1st Yr';
    const st35Lbl = isNl ? '2035 Totaal station' : '2035 Whole-Station';
    const enxScLbl = isNl ? 'Enexis lokale schaarste (Bijlage 10.4)' : (isEn ? 'Enexis Local Scarcity (Appendix 10.4)' : 'Enexis Local Scarcity (Bijlage 10.4)');
    const tenScLbl = isNl ? 'TenneT bovenliggende schaarste (Bijlage 10.4)' : (isEn ? 'TenneT Upstream Scarcity (Appendix 10.4)' : 'TenneT Upstream Scarcity (Bijlage 10.4)');
    const aWord = isEn ? 'Demand' : 'Afname';
    const oWord = isEn ? 'Feed-In' : 'Opwek';
    const flexKicker = isNl ? 'Richtinggebonden jaarlijkse flexbehoefte (Bijlage 10.6)'
      : (isEn ? 'Directional Annual Flexibility Need (Appendix 10.6)' : 'Directional Annual Flexibility Need (Bijlage 10.6)');
    const expKicker = isNl ? `Geplande uitbreiding (${{st.inv_ids}} — ${{fmtInvStatus(st.inv_status)}})`
      : `Planned Expansion (${{st.inv_ids}} — ${{fmtInvStatus(st.inv_status)}})`;
    const spAuditLbl = isNl ? 'Ruimtelijke audit' : 'Spatial Audit';
    const linLbl = isNl ? 'Rijherkomst' : 'Row Lineage';
    const pdfLbl = isNl ? 'Officieel IP 2026 PDF' : (isEn ? 'Official 2026 Plan PDF' : 'Official IP 2026 PDF');
    const cmPortLbl = isNl ? 'Enexis CM-onderzoekenportaal' : 'Enexis CM Studies Portal';
    document.getElementById('map-inspector').innerHTML = `
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3" style="border-bottom:1px solid var(--border); padding-bottom:10px;">
        <div>
          <div class="section-kicker">${{stKicker}}</div>
          <h3>${{escapeHtml(st.name)}} <span class="text-xs text-muted mono">(${{escapeHtml(st.id_a)}} / ${{escapeHtml(st.id_o)}})</span></h3>
        </div>
        <div class="flex items-center gap-1">
          <button type="button" class="copy-chip ${{isPinned ? 'is-copied' : ''}}" data-action="bookmark-station" data-station-idx="${{idx}}" title="Pin station to workspace snapshot">${{escapeHtml(pinLbl)}}</button>
          <button type="button" class="copy-chip" data-copy-kind="station" data-copy-key="${{idx}}" title="Click: Copy ID &amp; Summary • Shift+Click: Copy Markdown Citation • Alt+Click: Copy JSON Record">${{escapeHtml(copyLbl)}}</button>
          <span class="badge badge-blue">IBN: ${{escapeHtml(st.ibn)}}</span>
        </div>
      </div>
      <div class="grid-2 mb-2 text-xs">
        <div class="subcard">
          <div class="text-muted">${{lblA}}</div>
          <div class="font-bold ${{st.def_1st_a > 0 ? 'text-red' : ''}} mt-1">${{yr1Lbl}} (${{st.yr_a}}): ${{st.def_1st_a}} MW</div>
          <div class="text-muted">${{st35Lbl}}: ${{st.def_2035_a}} MW</div>
        </div>
        <div class="subcard">
          <div class="text-muted">${{lblO}}</div>
          <div class="font-bold ${{st.def_1st_o > 0 ? 'text-amber' : ''}} mt-1">${{yr1Lbl}} (${{st.yr_o}}): ${{st.def_1st_o}} MW</div>
          <div class="text-muted">${{st35Lbl}}: ${{st.def_2035_o}} MW</div>
        </div>
      </div>
      <div class="grid-2 mb-2 text-xs">
        <div class="subcard">
          <div class="text-muted mb-1">${{enxScLbl}}</div>
          <div class="mb-1">${{aWord}}: ${{phasePill(st.enexis_a)}}</div>
          <div>${{oWord}}: ${{phasePill(st.enexis_o)}}</div>
        </div>
        <div class="subcard">
          <div class="text-muted mb-1">${{tenScLbl}}</div>
          <div class="mb-1">${{aWord}}: ${{phasePill(st.tennet_a)}}</div>
          <div>${{oWord}}: ${{phasePill(st.tennet_o)}}</div>
        </div>
      </div>
      <div class="subcard mb-2 text-xs">
        <div class="section-kicker">${{flexKicker}}</div>
        <div class="mt-1">
          <strong>2026:</strong> ${{st.flex_2026_a.toLocaleString()}} A + ${{st.flex_2026_o.toLocaleString()}} O MWh &bull;
          <strong>2030:</strong> ${{st.flex_2030_a.toLocaleString()}} A + ${{st.flex_2030_o.toLocaleString()}} O MWh &bull;
          <strong>2035:</strong> ${{st.flex_2035_a.toLocaleString()}} A + ${{st.flex_2035_o.toLocaleString()}} O MWh
        </div>
      </div>
      <div class="subcard text-xs">
        <div class="section-kicker">${{escapeHtml(expKicker)}}</div>
        <div class="text-muted mt-1">${{escapeHtml(fmtMeasure(st.measure))}}</div>
        <div class="text-muted mt-1" style="font-size:11px;"><strong>${{spAuditLbl}}:</strong> EPSG:28992 RD (${{st.rd_x}}, ${{st.rd_y}}) | WGS84 (${{st.lat}}, ${{st.lon}}) | ${{escapeHtml(st.provenance)}}</div>
        <div class="mt-2 pt-1 flex flex-wrap gap-2" style="border-top:1px solid var(--border); font-size:11px;">
          <span class="text-muted"><strong>${{linLbl}}:</strong> IP 2026 B10.2/10.3/10.4/10.6</span>
          ${{sourceLink(IP2026_PDF_URL, pdfLbl, '', pdfLbl)}}
          ${{sourceLink('https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken', cmPortLbl, '', cmPortLbl)}}
        </div>
      </div>
    `;
  }}

  function selectCluster(idx, skipUrl = false) {{
    const rawCl = CLUSTERS[idx];
    if (!rawCl) return;
    const cl = getLocalizedCluster(rawCl);
    selectedItem = {{ type: 'cluster', id: idx }};
    syncSelectedProvincePolygon(rawCl.province);
    renderSelectionRing();
    syncFaviconAndTitle();
    if (!skipUrl) syncStateToUrl();
    const isNl = currentLangMode === 'nl';
    const isEn = currentLangMode === 'en';
    const copyLbl = tUi('copyBtn', 'Copy');
    const ruleBadge = isNl ? 'Auteurscenario — niet per fabriek gevalideerd'
      : (isEn ? 'Authored scenario — no plant-level validation' : 'Authored scenario — no plant-level validation');
    const kpiLoad = isNl ? 'Geramde basislast' : 'Est. Existing Load';
    const rangeLbl = isNl ? 'Bandbreedte' : 'Range';
    const combLbl = isNl ? 'Gecombineerd' : 'Combined';
    const procLbl = isNl ? 'Proces-CO2 parameters' : 'Process-CO2 Params';
    const facTitle = isNl ? 'Belangrijkste grootverbruikers' : (isEn ? 'Key Large-Scale Industrial Facilities' : 'Key Grootverbruiker Facilities');
    const statTitle = isNl ? 'Bedrijfsnotities — ongeverifieerd' : 'Corporate notes — unverified';
    const coupTitle = isNl ? 'Gekoppelde stations & Ruimtelijke herkomst' : 'Coupled Stations &amp; Spatial Provenance';
    const srcLbl = isNl ? 'Bronnen' : 'Sources';
    document.getElementById('map-inspector').innerHTML = `
      <div class="flex flex-wrap items-center justify-between gap-2 mb-3" style="border-bottom:1px solid var(--border); padding-bottom:10px;">
        <div>
          <div class="section-kicker">${{escapeHtml(fmtProv(cl.province))}} &bull; ${{escapeHtml(cl.municipality)}} (${{escapeHtml(cl.sector)}})</div>
          <h3>${{escapeHtml(cl.name)}}</h3>
        </div>
        <div class="flex items-center gap-1">
          <button type="button" class="copy-chip" data-copy-kind="cluster" data-copy-key="${{idx}}" title="Click: Copy Summary • Shift+Click: Copy Markdown Row • Alt+Click: Copy JSON Record">${{escapeHtml(copyLbl)}}</button>
          <span class="badge">${{escapeHtml(fmtClusterDomain(cl.domain))}}</span>
        </div>
      </div>
      <div class="mb-2 flex flex-wrap gap-1">
        <span class="badge badge-amber">${{ruleBadge}}</span>
        <span class="badge badge-blue">${{escapeHtml(cl.tier)}}</span>
      </div>
      <div class="inspector-kpis mb-2 text-xs">
        <div class="subcard">
          <div class="text-muted">${{kpiLoad}}</div>
          <div class="font-bold mt-1">~${{cl.exist_mw}} MW</div>
          <div class="text-muted">${{rangeLbl}}: ${{escapeHtml(cl.exist_range)}}</div>
        </div>
        <div class="subcard">
          <div class="text-muted">Authored scenario '30–'35</div>
          <div class="font-bold text-blue mt-1">+${{cl.add_mw}} MW</div>
          <div class="text-muted">${{combLbl}}: ~${{cl.exist_mw + cl.add_mw}} MW</div>
        </div>
        <div class="subcard">
          <div class="text-muted">${{procLbl}}</div>
          <div class="font-bold mt-1">&psi; = ${{cl.psi}}</div>
          <div class="text-muted">EF = ${{cl.ef}} kg/GJ</div>
        </div>
      </div>
      <div class="subcard mb-2 text-xs">
        <div class="section-kicker">${{facTitle}}</div>
        <div class="text-muted mt-1">${{escapeHtml(cl.facilities)}}</div>
      </div>
      <div class="subcard mb-2 text-xs">
        <div class="section-kicker">${{statTitle}}</div>
        <div class="text-muted mt-1">${{escapeHtml(cl.notes)}}</div>
      </div>
      <div class="subcard text-xs">
        <div class="section-kicker">${{coupTitle}}</div>
        <div class="text-muted mt-1"><strong>Stations:</strong> ${{escapeHtml(cl.stations)}}</div>
        <div class="text-muted mt-1" style="font-size:11px;"><strong>RD:</strong> (${{cl.rd_x}}, ${{cl.rd_y}}) | ${{escapeHtml(cl.provenance)}} | <strong>${{srcLbl}}:</strong> ${{escapeHtml(cl.sources)}}</div>
        <div class="mt-2 pt-1 flex flex-wrap gap-2" style="border-top:1px solid var(--border); font-size:11px;">
          <a href="https://www.pbl.nl/en/middenweb" target="_blank" rel="noopener noreferrer">PBL/TNO MIDDEN &nearr;</a>
          <a href="https://www.emissieautoriteit.nl/onderwerpen/toewijzing-ets1/documenten/publicatie/2021/07/06/toewijzingstabel" target="_blank" rel="noopener noreferrer">NEa EU-ETS &nearr;</a>
          <a href="https://www.rvo.nl/subsidies-financiering/sde/feiten-en-cijfers-sde-algemeen" target="_blank" rel="noopener noreferrer">RVO SDE++ &nearr;</a>
        </div>
      </div>
    `;
  }}

  // =========================================================================
  // D-20: ZERO-DEAD-END EXPRESSIVE EMPTY STATE HELPER
  // =========================================================================
  function renderEmptyStateCard(containerId, count, activeQuery, entityPlural) {{
    const wrap = document.getElementById(containerId);
    if (!wrap) return;
    if (count > 0) {{
      wrap.innerHTML = '';
      return;
    }}
    const isNl = currentLangMode === 'nl';
    const safeQ = escapeHtml(activeQuery || (isNl ? 'huidige filtercombinatie' : 'current filter combination'));
    const titleMsg = isNl
      ? `Geen ${{escapeHtml(entityPlural)}} gevonden voor &ldquo;${{safeQ}}&rdquo;`
      : `No ${{escapeHtml(entityPlural)}} match &ldquo;${{safeQ}}&rdquo;`;
    const subMsg = isNl
      ? 'Alle primaire Enexis IP 2026&ndash;2035 bronrecords blijven ongewijzigd. Wis uw zoekopdracht of filters om het volledige overzicht te herstellen.'
      : 'All primary Enexis IP 2026&ndash;2035 records remain intact. Clear your active search or filter criteria to restore the full register.';
    const btnMsg = isNl ? '&#8634; Alle filters wissen' : '&#8634; Reset All Filters';
    wrap.innerHTML = `
      <div class="empty-state-card mb-3" role="status">
        <svg viewBox="0 0 48 48" width="38" height="38" fill="none" stroke="var(--blue)" stroke-width="2" style="margin:0 auto 8px auto; display:block;" aria-hidden="true">
          <circle cx="21" cy="21" r="13" />
          <line x1="30.5" y1="30.5" x2="41" y2="41" stroke-linecap="round" />
          <line x1="16" y1="21" x2="26" y2="21" stroke="var(--amber)" stroke-linecap="round" />
        </svg>
        <div class="text-sm font-bold">${{titleMsg}}</div>
        <p class="text-xs text-muted mt-1">${{subMsg}}</p>
        <button type="button" class="btn-chip active mt-2" data-action="reset-active-filters">${{btnMsg}}</button>
      </div>
    `;
    const card = wrap.querySelector('.empty-state-card');
    if (card) M.animate(card, {{ opacity: [0, 1], y: [10, 0], scale: [0.97, 1] }}, {{ ...SPRING_SNAPPY, scope: 'empty' }});
  }}

  // =========================================================================
  // TAB 2: LIVE EXACT AC RADIAL DISTFLOW SOLVER (Matches Python Pipeline 1:1)
  // =========================================================================
  let prevDfAmp = null;
  let prevDfLoss = null;
  const RING_NODES = [
    {{ id: 'ZLH', label: 'ZLH', sub: 'Zwolle Hessenweg', p: 0.0, q: 0.0, slack: true, x: 68, y: 122 }},
    {{ id: 'N1_HESSENPOORT_O', label: 'N1', sub: 'Hessenpoort O', p: 2.2, q: 0.7, slack: false, x: 195, y: 62 }},
    {{ id: 'N2_HESSENPOORT_M', label: 'N2', sub: 'Hessenpoort M', p: 1.8, q: 0.6, slack: false, x: 335, y: 52 }},
    {{ id: 'N3_HESSENPOORT_W', label: 'N3', sub: 'Hessenpoort W', p: 1.5, q: 0.5, slack: false, x: 475, y: 62 }},
    {{ id: 'N4_VOORST_TIE', label: 'N4', sub: 'Voorst Tie', p: 1.9, q: 0.6, slack: false, x: 590, y: 122 }},
    {{ id: 'N5_FRANKHUIS_O', label: 'N5', sub: 'Frankhuis O', p: 1.1, q: 0.35, slack: false, x: 465, y: 185 }},
    {{ id: 'ZLF', label: 'ZLF', sub: 'Zwolle Frankhuis', p: 0.0, q: 0.0, slack: true, x: 710, y: 122 }}
  ];
  const RING_EDGES = [
    {{ id: 'E_ZLH_1', u: 'ZLH', v: 'N1_HESSENPOORT_O', km: 1.4, r_km: 0.126, x_km: 0.088, s10: 7.10 }},
    {{ id: 'E_RING_1_2', u: 'N1_HESSENPOORT_O', v: 'N2_HESSENPOORT_M', km: 1.1, r_km: 0.126, x_km: 0.088, s10: 7.10 }},
    {{ id: 'E_RING_2_3', u: 'N2_HESSENPOORT_M', v: 'N3_HESSENPOORT_W', km: 1.2, r_km: 0.206, x_km: 0.094, s10: 5.28 }},
    {{ id: 'E_RING_3_4', u: 'N3_HESSENPOORT_W', v: 'N4_VOORST_TIE', km: 1.3, r_km: 0.206, x_km: 0.094, s10: 5.28 }},
    {{ id: 'E_TIE_4_5', u: 'N4_VOORST_TIE', v: 'N5_FRANKHUIS_O', km: 1.2, r_km: 0.126, x_km: 0.088, s10: 7.10 }},
    {{ id: 'E_ZLF_5', u: 'ZLF', v: 'N5_FRANKHUIS_O', km: 1.1, r_km: 0.126, x_km: 0.088, s10: 7.10 }}
  ];

  function solveRadialDistFlowJS(openEdgeId, loadScale, voltageKv) {{
    const sBase = 10.0;
    const zBase = (voltageKv * voltageKv) / sBase; // 10 Ohm at 10kV, 40 Ohm at 20kV
    const vMult = voltageKv / 10.0;

    const nodes = {{}};
    RING_NODES.forEach(n => {{ nodes[n.id] = {{ ...n, p_mw: n.p * loadScale, q_mvar: n.q * loadScale }}; }});
    const adj = {{}};
    Object.keys(nodes).forEach(k => {{ adj[k] = []; }});
    RING_EDGES.forEach(e => {{
      if (e.id === openEdgeId) return;
      const edgeObj = {{ ...e, r_ohm: e.r_km * e.km, x_ohm: e.x_km * e.km, s_nom: e.s10 * vMult }};
      adj[e.u].push([e.v, edgeObj]);
      adj[e.v].push([e.u, edgeObj]);
    }});

    const roots = ['ZLH', 'ZLF'];
    const parent = {{ ZLH: null, ZLF: null }};
    const parentEdge = {{}};
    const rootOf = {{ ZLH: 'ZLH', ZLF: 'ZLF' }};
    const bfs = [...roots];
    for (let idx = 0; idx < bfs.length; idx++) {{
      const cur = bfs[idx];
      for (const [nbr, ed] of adj[cur]) {{
        if (!(nbr in parent)) {{
          parent[nbr] = cur;
          parentEdge[nbr] = ed;
          rootOf[nbr] = rootOf[cur];
          bfs.push(nbr);
        }}
      }}
    }}

    const vSq = {{}};
    const pSend = {{}}, qSend = {{}}, lSq = {{}};
    Object.keys(nodes).forEach(k => {{ vSq[k] = 1.0; pSend[k] = 0; qSend[k] = 0; lSq[k] = 0; }});
    const nonRootsFwd = bfs.filter(k => !nodes[k].slack);
    const nonRootsRev = [...nonRootsFwd].reverse();

    for (let iter = 0; iter < 50; iter++) {{
      let maxDv = 0;
      const pSub = {{}}, qSub = {{}};
      Object.keys(nodes).forEach(k => {{ pSub[k] = nodes[k].p_mw / sBase; qSub[k] = nodes[k].q_mvar / sBase; }});

      for (const j of nonRootsRev) {{
        const i = parent[j], ed = parentEdge[j];
        const rPu = ed.r_ohm / zBase, xPu = ed.x_ohm / zBase;
        const l_ij = (pSub[j] * pSub[j] + qSub[j] * qSub[j]) / Math.max(vSq[j], 0.25);
        pSend[j] = pSub[j] + rPu * l_ij;
        qSend[j] = qSub[j] + xPu * l_ij;
        lSq[j] = l_ij;
        if (i) {{ pSub[i] += pSend[j]; qSub[i] += qSend[j]; }}
      }}
      for (const j of nonRootsFwd) {{
        const i = parent[j], ed = parentEdge[j];
        const rPu = ed.r_ohm / zBase, xPu = ed.x_ohm / zBase;
        const vNew = Math.max(0.25, vSq[i] - 2.0 * (rPu * pSend[j] + xPu * qSend[j]) + (rPu * rPu + xPu * xPu) * lSq[j]);
        maxDv = Math.max(maxDv, Math.abs(vNew - vSq[j]));
        vSq[j] = vNew;
      }}
      if (maxDv < 1e-10) break;
    }}

    // Final exact backward sweep on converged voltages
    const pSub = {{}}, qSub = {{}};
    Object.keys(nodes).forEach(k => {{ pSub[k] = nodes[k].p_mw / sBase; qSub[k] = nodes[k].q_mvar / sBase; }});
    for (const j of nonRootsRev) {{
      const i = parent[j], ed = parentEdge[j];
      const rPu = ed.r_ohm / zBase, xPu = ed.x_ohm / zBase;
      const l_ij = (pSub[j] * pSub[j] + qSub[j] * qSub[j]) / Math.max(vSq[j], 0.25);
      lSq[j] = l_ij;
      pSend[j] = pSub[j] + rPu * l_ij;
      qSend[j] = qSub[j] + xPu * l_ij;
      if (i) {{ pSub[i] += pSend[j]; qSub[i] += qSend[j]; }}
    }}

    const rootP = {{ ZLH: 0, ZLF: 0 }}, rootQ = {{ ZLH: 0, ZLF: 0 }};
    const edgeLoadPct = {{}};
    let maxLoadPct = 0, totalLossMw = 0;

    for (const j of nonRootsFwd) {{
      const i = parent[j], ed = parentEdge[j];
      const rPu = ed.r_ohm / zBase;
      const sTherm = Math.sqrt(lSq[j]) * sBase;
      const pct = 100.0 * sTherm / ed.s_nom;
      edgeLoadPct[ed.id] = pct;
      maxLoadPct = Math.max(maxLoadPct, pct);
      totalLossMw += (rPu * lSq[j]) * sBase;
      if (i in rootP) {{
        rootP[i] += pSend[j] * sBase;
        rootQ[i] += qSend[j] * sBase;
      }}
    }}

    const nodeV = {{}};
    Object.keys(nodes).forEach(k => {{ nodeV[k] = Math.sqrt(vSq[k]); }});
    return {{
      openEdgeId,
      zlhMva: Math.hypot(rootP.ZLH, rootQ.ZLH),
      zlfMva: Math.hypot(rootP.ZLF, rootQ.ZLF),
      maxLoadPct,
      lossKw: totalLossMw * 1000.0,
      minV: Math.min(...Object.values(nodeV)),
      nodeV,
      rootOf,
      edgeLoadPct
    }};
  }}

  function setOpenSwitch(edgeId, silent = false) {{
    activeOpenSwitch = edgeId;
    if (!silent) markWorkspaceDirty('Changed DistFlow open switch (' + edgeId + ')');
    runLiveDistFlow();
    syncFaviconAndTitle();
    syncStateToUrl();
  }}

  function runLiveDistFlow() {{
    const scale = parseFloat(document.getElementById('df-load-scale').value);
    const vKv = parseFloat(document.getElementById('df-voltage-kv').value);
    document.getElementById('df-load-lbl').textContent = `${{scale.toFixed(2)}}x (${{(8.5 * scale).toFixed(2)}} MW)`;

    ['E_TIE_4_5', 'E_RING_3_4', 'E_RING_2_3'].forEach(id => {{
      const b = document.getElementById('df-preset-' + id);
      if (b) {{
        const active = activeOpenSwitch === id;
        b.classList.toggle('active', active);
        b.setAttribute('tabindex', active ? '0' : '-1');
      }}
    }});
    syncFlipGlider('df-presets');

    const res = solveRadialDistFlowJS(activeOpenSwitch, scale, vKv);
    const baseRes = solveRadialDistFlowJS('E_TIE_4_5', scale, vKv);
    const allSweep = RING_EDGES.map(e => solveRadialDistFlowJS(e.id, scale, vKv));
    const nMap = {{}};
    RING_NODES.forEach(n => {{ nMap[n.id] = n; }});

    const tpNet = document.getElementById('tabpill-network');
    if (tpNet) tpNet.textContent = `${{res.maxLoadPct.toFixed(0)}}%`;

    // Determine parent->child direction for animated current flow along radial trees
    const ringIdx = {{ ZLH: 0, N1_HESSENPOORT_O: 1, N2_HESSENPOORT_M: 2, N3_HESSENPOORT_W: 3, N4_VOORST_TIE: 4, N5_FRANKHUIS_O: 5, ZLF: 6 }};

    let svgHtml = `
      <defs>
        <pattern id="df-grid" width="24" height="24" patternUnits="userSpaceOnUse">
          <path d="M 24 0 L 0 0 0 24" fill="none" stroke="var(--map-graticule)" stroke-width="0.7" />
        </pattern>
      </defs>
      <rect x="0" y="0" width="780" height="250" rx="8" fill="url(#df-grid)" />
    `;

    const edgePillPos = {{
      E_ZLH_1: [132, 110],
      E_RING_1_2: [265, 82],
      E_RING_2_3: [405, 82],
      E_RING_3_4: [524, 112],
      E_TIE_4_5: [518, 148],
      E_ZLF_5: [604, 176]
    }};

    RING_EDGES.forEach(e => {{
      const u = nMap[e.u], v = nMap[e.v];
      const mx = (u.x + v.x) / 2, my = (u.y + v.y) / 2;
      const [px, py] = edgePillPos[e.id] || [mx, my - 12];
      const isOpen = e.id === activeOpenSwitch;
      const pct = res.edgeLoadPct[e.id] || 0;
      const col = isOpen ? '#94a3b8' : (pct > 100 ? '#dc2626' : (pct > 80 ? '#d97706' : '#059669'));
      const lbl = isOpen ? `${{e.id}} [OPEN]` : `${{e.id}}: ${{pct.toFixed(1)}}%`;

      let x1 = u.x, y1 = u.y, x2 = v.x, y2 = v.y;
      if (!isOpen) {{
        const rootSide = res.rootOf[e.u] || res.rootOf[e.v];
        const uDist = rootSide === 'ZLH' ? ringIdx[e.u] : (6 - ringIdx[e.u]);
        const vDist = rootSide === 'ZLH' ? ringIdx[e.v] : (6 - ringIdx[e.v]);
        if (uDist > vDist) {{ x1 = v.x; y1 = v.y; x2 = u.x; y2 = u.y; }}
      }}

      svgHtml += `
        <g class="switch-hit" tabindex="0" role="button" aria-label="Toggle switch ${{e.id}}"
           data-action="set-switch" data-edge="${{e.id}}">
          <line x1="${{x1}}" y1="${{y1}}" x2="${{x2}}" y2="${{y2}}" stroke="transparent" stroke-width="18" />
          ${{isOpen ? `
            <line x1="${{u.x}}" y1="${{u.y}}" x2="${{mx - 10}}" y2="${{my}}" stroke="#94a3b8" stroke-width="2.2" stroke-dasharray="4,4" />
            <line x1="${{mx + 10}}" y1="${{my}}" x2="${{v.x}}" y2="${{v.y}}" stroke="#94a3b8" stroke-width="2.2" stroke-dasharray="4,4" />
            <circle cx="${{mx - 10}}" cy="${{my}}" r="2.8" fill="var(--card)" stroke="#d97706" stroke-width="1.6" />
            <circle cx="${{mx + 10}}" cy="${{my}}" r="2.8" fill="var(--card)" stroke="#d97706" stroke-width="1.6" />
            <line x1="${{mx - 9}}" y1="${{my}}" x2="${{mx + 7}}" y2="${{my - 8}}" stroke="#d97706" stroke-width="2.0" stroke-linecap="round" />
          ` : `
            <line x1="${{x1}}" y1="${{y1}}" x2="${{x2}}" y2="${{y2}}" stroke="${{col}}" stroke-width="6.5" opacity="0.14" stroke-linecap="round" />
            <line x1="${{x1}}" y1="${{y1}}" x2="${{x2}}" y2="${{y2}}" class="cable-core" stroke="${{col}}" stroke-width="3.2" stroke-linecap="round" />
          `}}
          <rect x="${{px - 49}}" y="${{py - 10}}" width="98" height="14" rx="4" fill="var(--card)" fill-opacity="0.95" stroke="${{isOpen ? '#d97706' : col}}" stroke-width="0.85" />
          <text x="${{px}}" y="${{py}}" fill="${{isOpen ? 'var(--amber-text)' : 'var(--fg)'}}" font-size="9.4" font-weight="600" text-anchor="middle">${{lbl}}</text>
        </g>`;
    }});

    RING_NODES.forEach(n => {{
      if (n.slack) {{
        const mva = n.id === 'ZLH' ? res.zlhMva : res.zlfMva;
        const fill = n.id === 'ZLH' ? '#1e3a8a' : '#0f766e';
        const ringCol = '#64748b';
        svgHtml += `
          <g>
            <circle cx="${{n.x - 5.5}}" cy="${{n.y - 33}}" r="6.5" fill="none" stroke="${{ringCol}}" stroke-width="1.4" />
            <circle cx="${{n.x + 5.5}}" cy="${{n.y - 33}}" r="6.5" fill="none" stroke="${{ringCol}}" stroke-width="1.4" />
            <rect x="${{n.x - 32}}" y="${{n.y - 22}}" width="64" height="44" rx="6" fill="${{fill}}" stroke="var(--border-strong)" stroke-width="1.2" />
            <text x="${{n.x}}" y="${{n.y - 3}}" fill="#ffffff" font-size="11.5" font-weight="700" text-anchor="middle">${{n.label}}</text>
            <text x="${{n.x}}" y="${{n.y + 12}}" fill="#e2e8f0" font-size="10" font-weight="500" text-anchor="middle">${{mva.toFixed(2)}} MVA</text>
            <text x="${{n.x}}" y="${{n.y + 35}}" fill="var(--muted)" font-size="9.2" font-weight="500" text-anchor="middle">1.0000 p.u.</text>
          </g>`;
      }} else {{
        const fedByZLH = res.rootOf[n.id] === 'ZLH';
        const stroke = fedByZLH ? '#1d4ed8' : '#059669';
        const vPu = res.nodeV[n.id];
        const lblY = n.y > 140 ? (n.y + 33) : (n.y - 25);
        svgHtml += `
          <g>
            <circle cx="${{n.x}}" cy="${{n.y}}" r="15" fill="var(--card)" stroke="${{stroke}}" stroke-width="2.2" />
            <text x="${{n.x}}" y="${{n.y + 4}}" fill="var(--fg)" font-size="10.8" font-weight="600" text-anchor="middle">${{n.label}}</text>
            <text x="${{n.x}}" y="${{lblY}}" fill="var(--muted)" font-size="9.4" font-weight="500" text-anchor="middle">${{n.sub}} (${{(n.p * scale).toFixed(1)}} MW | ${{vPu.toFixed(4)}} pu)</text>
          </g>`;
      }}
    }});

    document.getElementById('distflow-svg').innerHTML = svgHtml;

    // Render Live Nodal Voltage Profile Chart (ZLH -> N1 -> N2 -> N3 -> N4 -> N5 -> ZLF)
    const vOrder = ['ZLH', 'N1_HESSENPOORT_O', 'N2_HESSENPOORT_M', 'N3_HESSENPOORT_W', 'N4_VOORST_TIE', 'N5_FRANKHUIS_O', 'ZLF'];
    const vLabels = ['ZLH', 'N1', 'N2', 'N3', 'N4', 'N5', 'ZLF'];
    const vMinAxis = Math.min(0.935, Math.floor((res.minV - 0.008) * 100) / 100);
    const vMaxAxis = 1.006;
    const vx = i => 68 + i * 107;
    const vy = v => 14 + ((vMaxAxis - v) / (vMaxAxis - vMinAxis)) * 74;
    const y95 = vy(0.95);
    const y100 = vy(1.00);

    let vSvg = `
      <rect x="52" y="10" width="676" height="82" rx="5" fill="var(--card)" stroke="var(--border)" stroke-width="0.9" />
      <line x1="52" y1="${{y100.toFixed(1)}}" x2="728" y2="${{y100.toFixed(1)}}" stroke="var(--border-strong)" stroke-width="0.9" stroke-dasharray="3,3" />
      <text x="47" y="${{(y100 + 3).toFixed(1)}}" fill="var(--muted)" font-size="9" text-anchor="end">1.00</text>
      <line x1="52" y1="${{y95.toFixed(1)}}" x2="728" y2="${{y95.toFixed(1)}}" stroke="#dc2626" stroke-width="1.1" stroke-dasharray="4,3" />
      <text x="47" y="${{(y95 + 3).toFixed(1)}}" fill="var(--red-text)" font-size="9" font-weight="600" text-anchor="end">0.95</text>
    `;

    RING_EDGES.forEach((e, idx) => {{
      const xA = vx(idx), yA = vy(res.nodeV[vOrder[idx]]);
      const xB = vx(idx + 1), yB = vy(res.nodeV[vOrder[idx + 1]]);
      if (e.id === activeOpenSwitch) {{
        const mx = (xA + xB) / 2;
        vSvg += `<line x1="${{mx}}" y1="12" x2="${{mx}}" y2="90" stroke="#d97706" stroke-width="1.2" stroke-dasharray="3,3" />`;
        vSvg += `<text x="${{mx}}" y="22" fill="var(--amber-text)" font-size="8.5" font-weight="600" text-anchor="middle">OPEN</text>`;
      }} else {{
        const stroke = (res.rootOf[vOrder[idx]] === 'ZLH' && res.rootOf[vOrder[idx + 1]] === 'ZLH') ? '#1d4ed8' : '#059669';
        vSvg += `<line x1="${{xA}}" y1="${{yA.toFixed(1)}}" x2="${{xB}}" y2="${{yB.toFixed(1)}}" stroke="${{stroke}}" stroke-width="2.2" />`;
      }}
    }});

    vOrder.forEach((nid, idx) => {{
      const x = vx(idx), vVal = res.nodeV[nid], y = vy(vVal);
      const isLow = vVal < 0.95;
      const dotCol = isLow ? '#dc2626' : (res.rootOf[nid] === 'ZLH' ? '#1d4ed8' : '#059669');
      vSvg += `
        <circle cx="${{x}}" cy="${{y.toFixed(1)}}" r="3.8" fill="${{dotCol}}" stroke="var(--card)" stroke-width="1.3" />
        <text x="${{x}}" y="105" fill="var(--fg)" font-size="9.5" font-weight="600" text-anchor="middle">${{vLabels[idx]}}</text>
        <text x="${{x}}" y="${{(y - 6.5).toFixed(1)}}" fill="var(--muted)" font-size="8.6" text-anchor="middle">${{vVal.toFixed(4)}}</text>
      `;
    }});
    document.getElementById('distflow-voltage-svg').innerHTML = vSvg;
    const isNl = currentLangMode === 'nl';
    const isEn = currentLangMode === 'en';
    const vStat = res.minV >= 0.95 ? (isNl ? 'Boven modelgrens 0,95 p.u.' : 'Above model threshold 0.95 p.u.') : (isNl ? 'Onder 0,95 p.u. grens' : 'Below 0.95 p.u. Limit');
    document.getElementById('df-volt-caption').textContent = `Min V = ${{res.minV.toFixed(4)}} p.u. @ ${{vKv}} kV (${{vStat}})`;

    const lossDelta = ((res.lossKw - baseRes.lossKw) / Math.max(baseRes.lossKw, 0.01)) * 100;
    const sweepHtml = allSweep.map((sw, swIdx) => {{
      const active = sw.openEdgeId === activeOpenSwitch;
      const barCol = sw.maxLoadPct > 100 ? '#dc2626' : (sw.maxLoadPct > 80 ? '#d97706' : '#059669');
      const wPct = Math.min(100, (sw.maxLoadPct / 145) * 100).toFixed(1);
      return `
        <div tabindex="${{swIdx === 0 ? '0' : '-1'}}" role="button" data-action="set-switch" data-edge="${{sw.openEdgeId}}"
             style="cursor:pointer; padding:5px 7px; border-radius:6px; border:1px solid ${{active ? 'rgba(29,78,216,0.32)' : 'transparent'}}; background:${{active ? 'rgba(29,78,216,0.06)' : 'transparent'}};">
          <div class="flex justify-between" style="font-size:11px;">
            <span class="${{active ? 'font-bold text-blue' : ''}}">${{sw.openEdgeId}} ${{sw.openEdgeId === 'E_RING_2_3' ? '&#9733;' : ''}}</span>
            <span><strong style="color:${{barCol}};">${{sw.maxLoadPct.toFixed(1)}}%</strong> <span class="text-muted">(${{sw.lossKw.toFixed(1)}} kW)</span></span>
          </div>
          <div class="spark-track"><div class="spark-fill" style="width:${{wPct}}%; background:${{barCol}};"></div></div>
        </div>
      `;
    }}).join('');

    const startAmp = prevDfAmp !== null ? prevDfAmp : res.maxLoadPct;
    const startLoss = prevDfLoss !== null ? prevDfLoss : res.lossKw;
    const lblAmp = isNl ? 'Piek-kabelbelasting' : 'Peak Cable Ampacity';
    const lblOver = res.maxLoadPct > 100 ? (isNl ? 'OVERBELAST (>100%)' : 'OVERLOADED (>100%)') : (isNl ? 'Binnen thermische grens' : 'Within thermal limit');
    const lblLoss = isNl ? 'Totaal I&sup2;R-ringverlies' : 'Total Ring I&sup2;R Loss';
    const vsBase = isNl ? 't.o.v. basis' : 'vs baseline';
    const lblNetop = isNl ? `Actieve netopening @ ${{vKv}} kV &amp; Voedingsbelasting`
      : (isEn ? `Active Open Tie Switch @ ${{vKv}} kV &amp; Root Loading` : `Active Netopening @ ${{vKv}} kV &amp; Root Loading`);
    const lblSweep = isNl ? 'Vergelijking alle 6 kandidaat-netopeningen' : 'All 6 Candidate Switches Sweep';

    document.getElementById('distflow-metrics').innerHTML = `
      <div class="grid-2 text-xs">
        <div class="subcard" data-spotlight>
          <div class="text-muted">${{lblAmp}}</div>
          <div id="df-kpi-amp" data-num-val="${{startAmp}}" class="text-lg font-bold ${{res.maxLoadPct > 100 ? 'text-red' : 'text-emerald'}} mt-1">${{res.maxLoadPct.toFixed(1)}}%</div>
          <div class="text-muted">${{lblOver}}</div>
        </div>
        <div class="subcard" data-spotlight>
          <div class="text-muted">${{lblLoss}}</div>
          <div id="df-kpi-loss" data-num-val="${{startLoss}}" class="text-lg font-bold mt-1">${{res.lossKw.toFixed(1)}} kW</div>
          <div class="text-muted">${{lossDelta <= 0 ? lossDelta.toFixed(1) + '% ' + vsBase : '+' + lossDelta.toFixed(1) + '% ' + vsBase}}</div>
        </div>
      </div>
      <div class="subcard text-xs">
        <div class="text-muted">${{lblNetop}}</div>
        <div class="font-semibold mt-1"><span class="badge badge-amber">${{res.openEdgeId}}</span> &bull; ZLH <strong>${{res.zlhMva.toFixed(2)}} MVA</strong> &bull; ZLF <strong>${{res.zlfMva.toFixed(2)}} MVA</strong></div>
      </div>
      <div class="subcard text-xs">
        <div class="flex justify-between items-center mb-1">
          <span class="font-bold">${{lblSweep}}</span>
          <span class="text-muted" style="font-size:10.5px;">&#9733; = Optimum</span>
        </div>
        <div style="display:flex; flex-direction:column; gap:2px;">${{sweepHtml}}</div>
      </div>
    `;

    animateCounter(document.getElementById('df-kpi-amp'), res.maxLoadPct, v => `${{v.toFixed(1)}}%`);
    animateCounter(document.getElementById('df-kpi-loss'), res.lossKw, v => `${{v.toFixed(1)}} kW`);
    prevDfAmp = res.maxLoadPct;
    prevDfLoss = res.lossKw;
  }}

  // =========================================================================
  // TAB 3: HORIZON-CONSISTENT TOP SUBSTATIONS CHART (2026 / 2030 / 2035)
  // =========================================================================
  function renderTopStationsByYear(yr) {{
    activeHorizonYear = yr;
    [2026, 2030, 2035].forEach(y => {{
      const btn = document.getElementById('yrbtn-' + y);
      if (btn) {{
        btn.classList.toggle('active', y === yr);
        btn.setAttribute('tabindex', y === yr ? '0' : '-1');
      }}
    }});
    syncFlipGlider('horizon-yr');

    const keyTotal = 'flex_' + yr;
    const keyA = 'flex_' + yr + '_a';
    const keyO = 'flex_' + yr + '_o';
    const totalEnexis = STATIONS.reduce((s, x) => s + x[keyTotal], 0);
    const totalA = STATIONS.reduce((s, x) => s + x[keyA], 0);
    const totalO = STATIONS.reduce((s, x) => s + x[keyO], 0);
    const nbTotal = STATIONS.filter(x => x.province === 'Noord-Brabant').reduce((s, x) => s + x[keyTotal], 0);
    const totWord = currentLangMode === 'nl' ? 'Totaal' : 'Total';
    const nbWord = currentLangMode === 'en' ? 'North Brabant' : 'N-Brabant';
    document.getElementById('top-st-subtitle').textContent =
      `${{yr}} ${{totWord}} = ${{totalEnexis.toLocaleString()}} MWh (${{totalA.toLocaleString()}} A + ${{totalO.toLocaleString()}} O | ${{nbWord}}: ${{(100 * nbTotal / Math.max(1, totalEnexis)).toFixed(1)}}%)`;

    const top6 = STATIONS.map((st, idx) => ({{ st, idx }})).sort((a, b) => b.st[keyTotal] - a.st[keyTotal]).slice(0, 6);
    const maxVal = Math.max(1, top6[0].st[keyTotal]);
    document.getElementById('top-stations-bars').innerHTML = top6.map(({{ st, idx }}, i) => {{
      const wA = (100 * st[keyA] / maxVal).toFixed(1);
      const wO = (100 * st[keyO] / maxVal).toFixed(1);
      return `
        <div class="text-xs" style="cursor:pointer;" tabindex="${{i === 0 ? '0' : '-1'}}" role="button"
             data-action="fly-entity" data-entity="st:${{idx}}"
             title="Click to fly to ${{escapeHtml(st.name)}} on the GIS map">
          <div class="flex justify-between">
            <span><strong>#${{i + 1}} ${{escapeHtml(st.name)}}</strong> <span class="text-muted">(${{escapeHtml(fmtProv(st.province))}})</span></span>
            <span class="font-semibold">${{st[keyTotal].toLocaleString()}} MWh <span class="text-muted">(${{st[keyA].toLocaleString()}} A / ${{st[keyO].toLocaleString()}} O)</span></span>
          </div>
          <div class="bar-track">
            <div class="bar-fill" style="width:${{wA}}%; background:#dc2626;"></div>
            <div class="bar-fill" style="width:${{wO}}%; background:#d97706;"></div>
          </div>
        </div>`;
    }}).join('');
  }}

  // =========================================================================
  // TAB 4: ALL 119 STATION RECORDS TABLE
  // =========================================================================
  function cleanSortName(s) {{
    return s.replace(/^['’\\s*]+/, '').toLowerCase();
  }}

  function renderStationTable() {{
    const rawQ = document.getElementById('station-search').value.trim();
    const q = rawQ.toLowerCase();
    const prov = document.getElementById('station-prov-filter').value;
    const sortMode = document.getElementById('station-sort').value;

    const indexed = STATIONS.map((st, idx) => ({{ st, idx }})).filter(({{ st }}) => {{
      if (workspaceState.importedFilterCodes) {{
        const matchImp = workspaceState.importedFilterCodes.has(st.name.toLowerCase()) ||
                         workspaceState.importedFilterCodes.has(st.id_a.toLowerCase()) ||
                         workspaceState.importedFilterCodes.has(st.id_o.toLowerCase());
        if (!matchImp) return false;
      }}
      if (prov !== 'ALL' && st.province !== prov) return false;
      if (!q) return true;
      const hay = `${{st.name}} ${{fmtProv(st.province)}} ${{st.id_a}} ${{st.id_o}} ${{st.enexis_a}} ${{fmtPhase(st.enexis_a)}} ${{st.enexis_o}} ${{st.tennet_a}} ${{st.tennet_o}} ${{st.inv_ids}} ${{st.ibn}} ${{st.measure}} ${{fmtMeasure(st.measure)}}`.toLowerCase();
      return hay.includes(q);
    }});

    const scenSuffix = workspaceState.importedScenarioLabel ? ` (${{workspaceState.importedScenarioLabel}})` : '';
    document.getElementById('station-count-badge').textContent = currentLangMode === 'nl'
      ? `Toont ${{indexed.length}} van ${{STATIONS.length}} records${{scenSuffix}}`
      : `Showing ${{indexed.length}} of ${{STATIONS.length}} records${{scenSuffix}}`;
    const tpSt = document.getElementById('tabpill-stations');
    if (tpSt) tpSt.textContent = String(indexed.length);

    renderEmptyStateCard('station-empty-wrap', indexed.length, rawQ || (prov !== 'ALL' ? fmtProv(prov) : workspaceState.importedScenarioLabel), currentLangMode === 'nl' ? 'HS/MS-stationsrecords' : 'HS/MS station records');

    indexed.sort((a, b) => {{
      if (sortMode === 'flex_2026_desc') return b.st.flex_2026 - a.st.flex_2026;
      if (sortMode === 'flex_2030_desc') return b.st.flex_2030 - a.st.flex_2030;
      if (sortMode === 'flex_2035_desc') return b.st.flex_2035 - a.st.flex_2035;
      if (sortMode === 'def_1st_a_desc') return b.st.def_1st_a - a.st.def_1st_a;
      if (sortMode === 'def_2035_a_desc') return b.st.def_2035_a - a.st.def_2035_a;
      if (sortMode === 'def_2035_o_desc') return b.st.def_2035_o - a.st.def_2035_o;
      return cleanSortName(a.st.name).localeCompare(cleanSortName(b.st.name));
    }});

    const copyLbl = tUi('copyBtn', 'Copy');
    document.getElementById('station-table-body').innerHTML = indexed.map(({{ st, idx }}, rowIdx) => {{
      const wA35 = Math.min(100, (st.def_2035_a / 151.9) * 100).toFixed(1);
      const wO35 = Math.min(100, (st.def_2035_o / 279.6) * 100).toFixed(1);
      const wF26 = Math.min(100, (st.flex_2026 / 124516) * 100).toFixed(1);
      const measText = fmtMeasure(st.measure);
      const statText = fmtInvStatus(st.inv_status);
      return `
      <tr class="clickable-row" tabindex="${{rowIdx === 0 ? '0' : '-1'}}" data-action="fly-entity" data-entity="st:${{idx}}">
        <td><strong>${{escapeHtml(st.name)}}</strong><span class="table-cell-note">${{escapeHtml(st.voltage)}}</span><span class="table-cell-note mono">RD: ${{st.rd_x}}, ${{st.rd_y}}</span></td>
        <td>${{escapeHtml(fmtProv(st.province))}}</td>
        <td class="text-muted mono">${{escapeHtml(st.id_a)}}<br/>${{escapeHtml(st.id_o)}}<br/><button type="button" class="copy-chip mt-1" data-copy-kind="station" data-copy-key="${{idx}}" title="Click: Summary &bull; Shift+Click: Markdown Row &bull; Alt+Click: JSON">${{escapeHtml(copyLbl)}}</button></td>
        <td class="text-right ${{st.def_1st_a >= 20 ? 'text-red font-bold' : ''}}">${{st.def_1st_a.toFixed(1)}} MW <span class="table-cell-note">(${{st.yr_a}})</span></td>
        <td class="text-right">${{st.def_2035_a.toFixed(1)}} MW<div class="spark-track"><div class="spark-fill" style="width:${{wA35}}%; background:#dc2626;"></div></div></td>
        <td class="text-right">${{st.def_1st_o.toFixed(1)}} MW <span class="table-cell-note">(${{st.yr_o}})</span></td>
        <td class="text-right ${{st.def_2035_o >= 30 ? 'text-amber font-bold' : ''}}">${{st.def_2035_o.toFixed(1)}} MW<div class="spark-track"><div class="spark-fill" style="width:${{wO35}}%; background:#d97706;"></div></div></td>
        <td><div class="mb-1">${{phasePill(st.enexis_a)}}</div>${{phasePill(st.enexis_o)}}</td>
        <td><div class="mb-1">${{phasePill(st.tennet_a)}}</div>${{phasePill(st.tennet_o)}}</td>
        <td class="text-right font-semibold">${{st.flex_2026.toLocaleString()}} / ${{st.flex_2030.toLocaleString()}} / ${{st.flex_2035.toLocaleString()}}<div class="spark-track"><div class="spark-fill" style="width:${{wF26}}%; background:var(--blue);"></div></div></td>
        <td class="text-muted" title="${{escapeHtml(measText)}}"><strong>${{escapeHtml(st.ibn)}}</strong> (${{escapeHtml(statText)}}): ${{escapeHtml(measText)}}</td>
      </tr>
    `;
    }}).join('');
  }}

  // =========================================================================
  // TAB 3B: DOMAIN-FILTERED 20 INDUSTRIAL CLUSTERS TABLE
  // =========================================================================
  function renderClusterTable() {{
    const dom = document.getElementById('cluster-domain-filter').value;
    const rows = CLUSTERS.map((rawCl, idx) => ({{ cl: getLocalizedCluster(rawCl), rawCl, idx }})).filter(({{ rawCl }}) => dom === 'ALL' || rawCl.domain === dom);

    const cBadge = document.getElementById('cluster-count-badge');
    if (cBadge) cBadge.textContent = currentLangMode === 'nl'
      ? `Toont ${{rows.length}} van ${{CLUSTERS.length}}`
      : `Showing ${{rows.length}} of ${{CLUSTERS.length}}`;
    const tpCl = document.getElementById('tabpill-clusters');
    if (tpCl) tpCl.textContent = String(rows.length);

    renderEmptyStateCard('cluster-empty-wrap', rows.length, dom, currentLangMode === 'nl' ? 'industrieclusters' : 'industrial clusters');

    const copyLbl = tUi('copyBtn', 'Copy');
    document.getElementById('cluster-table-body').innerHTML = rows.map(({{ cl, rawCl, idx }}, rowIdx) => {{
      const wAdd = Math.min(100, (rawCl.add_mw / 1000) * 100).toFixed(1);
      return `
      <tr class="clickable-row" tabindex="${{rowIdx === 0 ? '0' : '-1'}}" data-action="fly-entity" data-entity="cl:${{idx}}">
        <td class="font-semibold">${{escapeHtml(fmtProv(rawCl.province))}}</td>
        <td><strong title="${{escapeHtml(cl.name)}}">${{escapeHtml(cl.name)}}</strong> <span class="text-muted">(${{escapeHtml(cl.municipality)}})</span><br/><span class="text-muted" style="font-size:10.5px;">${{escapeHtml(cl.facilities)}}</span></td>
        <td><span class="badge">${{escapeHtml(fmtClusterDomain(rawCl.domain))}}</span><br/><span class="text-muted" style="font-size:10.5px;">${{escapeHtml(cl.tier)}}</span></td>
        <td class="text-right font-semibold">~${{rawCl.exist_mw}} MW<br/><span class="text-muted" style="font-size:10.5px;">(${{escapeHtml(rawCl.exist_range)}})</span></td>
        <td class="text-right font-bold">+${{rawCl.add_mw}} MW<div class="spark-track"><div class="spark-fill" style="width:${{wAdd}}%; background:var(--blue);"></div></div></td>
        <td class="text-right text-muted">${{rawCl.psi}} / ${{rawCl.ef}}</td>
        <td class="text-muted" style="font-size:11px;">${{escapeHtml(cl.stations)}}</td>
        <td class="text-muted" style="font-size:10.5px;"><strong>${{escapeHtml(rawCl.sources)}}</strong><br/>${{escapeHtml(rawCl.provenance)}}<br/><button type="button" class="copy-chip mt-1" data-copy-kind="cluster" data-copy-key="${{idx}}" title="Click: Summary &bull; Shift+Click: Markdown Row &bull; Alt+Click: JSON">${{escapeHtml(copyLbl)}}</button></td>
      </tr>
    `;
    }}).join('');
  }}

  // =========================================================================
  // TAB 5: FORMAL DATA SCHEMA & COLUMN LINEAGE EXPLORER
  // =========================================================================
  function renderSchemaTab() {{
    const dsKey = document.getElementById('schema-dataset-select').value;
    const rawQ = (document.getElementById('schema-col-search').value || '').trim();
    const q = rawQ.toLowerCase();
    const ds = getLocalizedSchema(dsKey);
    const isNl = currentLangMode === 'nl';
    const granLbl = isNl ? 'Granulariteit' : 'Granularity';
    const refLbl = isNl ? 'Peildatum' : 'Reference Date';
    const linLbl = isNl ? 'Herkomst' : 'Lineage';
    const openSrcLbl = isNl ? 'Open primaire bron' : 'Open Primary Source';
    const rcBadge = isNl
      ? `${{ds.row_count}} rijen &times; ${{ds.column_count}} kolommen &bull; ${{ds.crs}}`
      : `${{ds.row_count}} rows &times; ${{ds.column_count}} cols &bull; ${{ds.crs}}`;

    document.getElementById('schema-meta-banner').innerHTML = `
      <div class="flex flex-wrap items-center justify-between gap-2 mb-1">
        <div>
          <span class="badge badge-blue">${{escapeHtml(ds.dataset_id)}}</span>
          <strong class="text-sm ml-1">${{escapeHtml(ds.title)}}</strong>
          <span class="text-muted ml-2">(<code>${{escapeHtml(ds.file_path)}}</code>)</span>
        </div>
        <span class="badge badge-emerald">${{rcBadge}}</span>
      </div>
      <div class="text-muted mt-1"><strong>${{granLbl}}:</strong> ${{escapeHtml(ds.record_granularity)}}</div>
      <div class="flex flex-wrap items-center justify-between gap-2 text-muted mt-1" style="border-top:1px solid var(--border); padding-top:5px;">
        <span><strong>${{refLbl}}:</strong> ${{escapeHtml(ds.reference_date)}} | <strong>${{linLbl}}:</strong> ${{escapeHtml(ds.primary_source)}}</span>
        ${{sourceLink(ds.source_url, openSrcLbl)}}
      </div>
    `;

    const rawDs = DATASET_SCHEMAS[dsKey];
    const cols = ds.columns.filter((c, i) => {{
      if (!q) return true;
      const rc = rawDs.columns[i] || c;
      return `${{c.name}} ${{c.type}} ${{c.unit}} ${{c.description}} ${{rc.description}} ${{c.lineage}} ${{rc.lineage}} ${{c.validation}}`.toLowerCase().includes(q);
    }});
    const scBadge = document.getElementById('schema-count-badge');
    if (scBadge) scBadge.textContent = isNl
      ? `Toont ${{cols.length}} van ${{ds.columns.length}} kolommen`
      : `Showing ${{cols.length}} of ${{ds.columns.length}} cols`;
    const tpSc = document.getElementById('tabpill-schema');
    if (tpSc) tpSc.textContent = q ? String(cols.length) : '65';

    renderEmptyStateCard('schema-empty-wrap', cols.length, rawQ, isNl ? 'schemakolommen' : 'schema columns');

    const copyLbl = tUi('copyBtn', 'Copy');
    document.getElementById('schema-table-body').innerHTML = cols.map(c => `
      <tr>
        <td class="text-muted">${{c.pos}}</td>
        <td>
          <div class="flex items-center justify-between gap-1">
            <code class="font-semibold" title="${{escapeHtml(c.name)}}">${{escapeHtml(c.name)}}</code>
            <button type="button" class="copy-chip" data-copy-kind="schema-col" data-copy-key="${{dsKey}}:${{c.name}}" title="Click: Column Name &bull; Shift+Click: Markdown Spec &bull; Alt+Click: JSON">${{escapeHtml(copyLbl)}}</button>
          </div>
        </td>
        <td><span class="badge">${{escapeHtml(c.type)}}</span></td>
        <td class="font-semibold">${{escapeHtml(c.unit)}}</td>
        <td class="text-muted">${{escapeHtml(c.nullable)}}</td>
        <td>${{escapeHtml(c.description)}}</td>
        <td class="text-muted">${{escapeHtml(c.lineage)}}</td>
        <td class="text-muted mono" style="font-size:11px;">${{escapeHtml(c.validation)}}</td>
      </tr>
    `).join('');
  }}

  // =========================================================================
  // TAB 6: SOLUTIONS, ACTIVE TRIALS & HIGH-POTENTIAL R&D LEADS (21)
  // =========================================================================
  function setSolutionTier(tier) {{
    activeSolutionTier = tier;
    ['ALL', 'Deployed at Scale', 'In Trial / Pilot', 'High-Potential R&D Lead'].forEach(t => {{
      const b = document.getElementById('soltier-' + t);
      if (b) {{
        b.classList.toggle('active', t === tier);
        b.setAttribute('tabindex', t === tier ? '0' : '-1');
      }}
    }});
    syncFlipGlider('sol-tiers');
    renderSolutionsTab();
    syncStateToUrl();
    cascadeReveal('#solutions-grid .sol-card', 'sol-cascade');
  }}

  function renderSolutionsTab() {{
    const rawQ = (document.getElementById('sol-search').value || '').trim();
    const q = rawQ.toLowerCase();
    const isNl = currentLangMode === 'nl';
    const items = SOLUTIONS_CATALOG.map(raw => ({{ raw, loc: getLocalizedSolution(raw) }})).filter(({{ raw, loc }}) => {{
      if (activeSolutionTier !== 'ALL' && raw.tier !== activeSolutionTier) return false;
      if (!q) return true;
      return `${{raw.id}} ${{raw.tier}} ${{loc.tier}} ${{raw.domain}} ${{loc.domain}} ${{raw.title}} ${{loc.title}} ${{raw.mechanism}} ${{loc.mechanism}} ${{raw.quantified_impact}} ${{loc.quantified_impact}} ${{raw.target_bottleneck}} ${{loc.target_bottleneck}} ${{raw.source_title}}`.toLowerCase().includes(q);
    }});

    document.getElementById('sol-count-badge').textContent = isNl
      ? `Toont ${{items.length}} van ${{SOLUTIONS_CATALOG.length}} oplossingen`
      : `Showing ${{items.length}} of ${{SOLUTIONS_CATALOG.length}} entries`;
    const tpSol = document.getElementById('tabpill-solutions');
    if (tpSol) tpSol.textContent = String(items.length);

    renderEmptyStateCard('sol-empty-wrap', items.length, rawQ || activeSolutionTier, isNl ? 'congestie-oplossingen' : 'congestion solutions');

    const copyLbl = tUi('copyBtn', 'Copy');
    const impLbl = isNl ? 'Gekwantificeerd effect' : 'Quantified Impact';
    const botLbl = isNl ? 'Gericht knelpunt' : 'Target Bottleneck';
    const dtLbl = isNl ? 'Datum / Looptijd' : 'Date / Window';
    const srcLbl = isNl ? 'Bron' : 'Source';
    const verLbl = isNl ? 'Verifieer bron' : 'Verify Source';

    document.getElementById('solutions-grid').innerHTML = items.map(({{ raw, loc }}, cardIdx) => {{
      const isDep = raw.tier === 'Deployed at Scale';
      const isTrial = raw.tier === 'In Trial / Pilot';
      const tierBadge = isDep ? 'badge-emerald' : (isTrial ? 'badge-amber' : 'badge-blue');
      const accent = isDep ? '#059669' : (isTrial ? '#d97706' : '#1d4ed8');
      return `
        <div class="sol-card text-xs flex" tabindex="${{cardIdx === 0 ? '0' : '-1'}}" data-spotlight
             style="flex-direction:column; justify-content:space-between; gap:10px;">
          <div>
            <div class="solution-meta">
              <span class="mono">${{escapeHtml(loc.id)}}</span>
              <span>${{escapeHtml(loc.domain)}}</span>
            </div>
            <h3 class="solution-title" title="${{escapeHtml(loc.title)}}">${{escapeHtml(loc.title)}}</h3>
            <div class="solution-actions">
                <span class="badge ${{tierBadge}}">${{escapeHtml(loc.tier)}}</span>
                <button type="button" class="copy-chip" data-copy-kind="solution" data-copy-key="${{loc.id}}" title="Click: Ref &bull; Shift+Click: Markdown Citation &bull; Alt+Click: JSON">${{escapeHtml(copyLbl)}}</button>
            </div>
            <p class="text-muted">${{escapeHtml(loc.mechanism)}}</p>
            <div class="mt-2 impact-callout" style="border-left-color:${{accent}};">
              <strong>${{impLbl}}:</strong> ${{escapeHtml(loc.quantified_impact)}}
            </div>
            <div class="text-muted mt-2"><strong>${{botLbl}}:</strong> ${{escapeHtml(loc.target_bottleneck)}}</div>
          </div>
          <div class="solution-source text-muted">
            <div><strong>${{dtLbl}}:</strong> ${{escapeHtml(loc.date)}}</div>
            <div class="flex flex-wrap items-center justify-between gap-1 mt-1">
              <span><strong>${{srcLbl}}:</strong> ${{escapeHtml(loc.source_title)}}</span>
              ${{sourceLink(loc.url, verLbl)}}
            </div>
          </div>
        </div>
      `;
    }}).join('');
  }}

  // =========================================================================
  // 1-CLICK AUDITED DATA & SCHEMA EXPORT HELPERS (100% OFFLINE BLOB DOWNLOAD)
  // =========================================================================
  function downloadBlob(filename, content, mime) {{
    const blob = new Blob([content], {{ type: mime }});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    TimerRegistry.setTimer(() => {{
      if (a.parentNode) a.parentNode.removeChild(a);
      URL.revokeObjectURL(url);
    }}, 150, 'blob');
  }}
  function rowsToCSV(rows) {{
    if (!rows.length) return '';
    const cols = Object.keys(rows[0]);
    const esc = v => {{
      const s = String(v ?? '');
      return /[",\\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
    }};
    return [cols.join(','), ...rows.map(r => cols.map(c => esc(r[c])).join(','))].join('\\n');
  }}
  function exportStationsCSV() {{
    downloadBlob('enexis_hs_ms_stations_ip2026_matrix.csv', rowsToCSV(RAW_STATIONS_CSV_ROWS), 'text/csv;charset=utf-8');
  }}
  function exportClustersCSV() {{
    downloadBlob('enexis_grootverbruikers_industrial_clusters.csv', rowsToCSV(RAW_CLUSTERS_CSV_ROWS), 'text/csv;charset=utf-8');
  }}
  function exportSchemaJSON() {{
    downloadBlob('enexis_v2_data_schema_and_lineage.json', JSON.stringify(DATASET_SCHEMAS, null, 2), 'application/json;charset=utf-8');
  }}
  function exportGlossaryCSV() {{
    const rows = GLOSSARY_TERMS.map(g => ({{
      abbreviation_or_phrase: g.abbr,
      category: g.cat,
      dutch_term_nl: g.nl,
      definition_nl: g.def_nl || g.def,
      english_term_en: g.en,
      definition_en: g.def_en || g.def,
      preserved_term_en_nl: g.ennl || `${{g.nl}} — ${{g.en}}`,
      definition_en_nl: g.def_ennl || g.def,
      context_in_atlas: g.where
    }}));
    downloadBlob('enexis_multilingual_glossary_112_terms.csv', rowsToCSV(rows), 'text/csv;charset=utf-8');
  }}

  // =========================================================================
  // TAB 7: AUDIT LEDGER (48 VERIFIED PRIMARY SOURCES)
  // =========================================================================
  function matchAuditCat(item, cat) {{
    if (cat === 'ALL') return true;
    const n = parseInt(item.id.replace('AUD-', ''), 10);
    if (cat === 'IP') return [1, 2, 3, 4, 5, 11, 12, 13, 14, 45].includes(n);
    if (cat === 'QUEUE') return [6, 7, 8, 9, 10, 21, 37, 38, 39].includes(n);
    if (cat === 'ACM') return [15, 16, 17, 18, 19, 20, 40, 41].includes(n);
    if (cat === 'IND') return [22, 23, 24, 25, 42, 43, 44].includes(n);
    if (cat === 'PILOT') return (n >= 26 && n <= 36) || [46, 47, 48].includes(n);
    return true;
  }}
  function setAuditCat(cat) {{
    activeAuditCat = cat;
    ['ALL', 'IP', 'QUEUE', 'ACM', 'IND', 'PILOT'].forEach(c => {{
      const b = document.getElementById('audcat-' + c);
      if (b) {{
        b.classList.toggle('active', c === cat);
        b.setAttribute('tabindex', c === cat ? '0' : '-1');
      }}
    }});
    syncFlipGlider('audit-cats');
    renderAuditLedger();
    syncStateToUrl();
    cascadeReveal('#audit-ledger-list .sol-card', 'audit-cascade');
  }}

  function renderAuditLedger() {{
    const rawQ = (document.getElementById('audit-search').value || '').trim();
    const q = rawQ.toLowerCase();
    const isNl = currentLangMode === 'nl';
    const list = AUDIT_LEDGER.map(raw => ({{ raw, loc: getLocalizedAudit(raw) }})).filter(({{ raw, loc }}) =>
      matchAuditCat(raw, activeAuditCat) && (!q || `${{raw.id}} ${{raw.category}} ${{loc.category}} ${{raw.claim}} ${{loc.claim}} ${{raw.source_title}} ${{loc.source_title}} ${{raw.url}}`.toLowerCase().includes(q))
    );
    document.getElementById('audit-count-badge').textContent = isNl
      ? `Toont ${{list.length}} van ${{AUDIT_LEDGER.length}} beoordeelde bronclaims`
      : `Showing ${{list.length}} of ${{AUDIT_LEDGER.length}} reviewed source claims`;
    const tpAud = document.getElementById('tabpill-audit');
    if (tpAud) tpAud.textContent = String(list.length);

    renderEmptyStateCard('audit-empty-wrap', list.length, rawQ || activeAuditCat, isNl ? 'bronverwijzingen' : 'source references');

    const copyLbl = tUi('copyBtn', 'Copy');
    const dtLbl = isNl ? 'Datum' : 'Date';
    const srcLbl = isNl ? 'Primaire bron' : 'Primary Source';

    document.getElementById('audit-ledger-list').innerHTML = list.map(({{ loc }}, audIdx) => `
      <div class="sol-card text-xs" tabindex="${{audIdx === 0 ? '0' : '-1'}}" data-spotlight>
        <div class="flex flex-wrap items-center justify-between gap-2 mb-1">
          <div class="flex items-center gap-2">
            <span class="badge mono">${{escapeHtml(loc.id)}}</span>
            <strong class="text-sm">${{escapeHtml(loc.category)}}</strong>
          </div>
          <div class="flex items-center gap-2">
            <span class="badge">${{escapeHtml(loc.evidence_status || 'Review scope below')}}</span>
            <span class="text-muted">${{dtLbl}}: <strong>${{escapeHtml(loc.date)}}</strong></span>
            <button type="button" class="copy-chip" data-copy-kind="audit" data-copy-key="${{loc.id}}" title="Click: Claim &bull; Shift+Click: Academic Citation &bull; Alt+Click: JSON">${{escapeHtml(copyLbl)}}</button>
          </div>
        </div>
        <p class="mt-1 mb-2">${{escapeHtml(loc.claim)}}</p>
        <p class="text-muted mb-2">${{escapeHtml(loc.validity)}}</p>
        <div class="flex flex-wrap items-center justify-between gap-2 text-muted" style="border-top:1px solid var(--border); padding-top:6px;">
          <span><strong>${{srcLbl}}:</strong> ${{escapeHtml(loc.source_title)}}</span>
          ${{sourceLink(loc.url, escapeHtml(loc.url))}}
        </div>
      </div>
    `).join('');
  }}

  // =========================================================================
  // TAB 8: GLOSSARY OF ABBREVIATIONS & DOMAIN NOMENCLATURE (100 TERMS, 3 MODES)
  // =========================================================================
  function glossaryCategoryBadge(cat) {{
    if (cat === 'Grid & Voltage') return 'badge-blue';
    if (cat === 'Congestion & Planning') return 'badge-amber';
    if (cat === 'ACM & Market') return 'badge-emerald';
    if (cat === 'Physics & Assets') return 'badge-cyan';
    if (cat === 'Dutch Grid Phrases') return 'badge-purple-soft';
    return '';
  }}

  function setGlossaryCat(cat) {{
    activeGlossaryCat = cat;
    ['ALL', 'Grid & Voltage', 'Congestion & Planning', 'ACM & Market', 'Physics & Assets', 'GIS & Industry', 'Dutch Grid Phrases'].forEach(c => {{
      const b = document.getElementById('gloscat-' + c);
      if (b) {{
        b.classList.toggle('active', c === cat);
        b.setAttribute('tabindex', c === cat ? '0' : '-1');
      }}
    }});
    syncFlipGlider('glossary-cats');
    renderGlossaryTab();
    syncStateToUrl();
  }}

  function renderGlossaryTab() {{
    const inp = document.getElementById('glossary-search');
    const rawQ = inp ? (inp.value || '').trim() : '';
    const q = rawQ.toLowerCase();
    const isNl = currentLangMode === 'nl';
    const isEn = currentLangMode === 'en';
    const filtered = [];
    GLOSSARY_TERMS.forEach((g, idx) => {{
      if (activeGlossaryCat !== 'ALL' && g.cat !== activeGlossaryCat) return;
      if (q) {{
        const abbrL = g.abbr.toLowerCase();
        const titleL = `${{g.nl}} ${{g.en}} ${{g.ennl || ''}}`.toLowerCase();
        const fullL = `${{abbrL}} ${{titleL}} ${{g.cat}} ${{g.def}} ${{g.def_nl || ''}} ${{g.def_en || ''}} ${{g.where}}`.toLowerCase();
        if (!fullL.includes(q)) return;
        const rank = abbrL === q ? 0 : (abbrL.startsWith(q) ? 1 : (abbrL.includes(q) ? 2 : (titleL.includes(q) ? 3 : 4)));
        filtered.push({{ g, idx, rank }});
      }} else {{
        filtered.push({{ g, idx, rank: 0 }});
      }}
    }});
    if (q) filtered.sort((a, b) => a.rank - b.rank || a.idx - b.idx);

    const badge = document.getElementById('glossary-count-badge');
    if (badge) badge.textContent = isNl
      ? `Toont ${{filtered.length}} van ${{GLOSSARY_TERMS.length}} begrippen`
      : `Showing ${{filtered.length}} of ${{GLOSSARY_TERMS.length}} terms`;
    const tpGlos = document.getElementById('tabpill-glossary');
    if (tpGlos) tpGlos.textContent = String(filtered.length);

    renderEmptyStateCard('glossary-empty-wrap', filtered.length, rawQ || activeGlossaryCat, isNl ? 'afkortingen & netbegrippen' : 'abbreviations & domain terms');

    const thead = document.getElementById('glossary-table-head');
    const tbody = document.getElementById('glossary-table-body');
    if (!tbody) return;
    const copyLbl = tUi('copyBtn', 'Copy');

    if (glossaryCompareAll) {{
      if (thead) {{
        thead.innerHTML = `
          <tr>
            <th scope="col" style="min-width:155px;">${{isNl ? 'Afkorting / Begrip' : 'Abbreviation / Phrase'}}</th>
            <th scope="col" style="min-width:130px;">${{isNl ? 'Categorie' : 'Category'}}</th>
            <th scope="col" style="min-width:250px;">NL &mdash; Volledig Nederlands</th>
            <th scope="col" style="min-width:250px;">EN &mdash; Full English</th>
            <th scope="col" style="min-width:265px;">EN + NL &mdash; Dutch Domain Preserved</th>
          </tr>
        `;
      }}
      tbody.innerHTML = filtered.map(({{ g, idx }}, rowPos) => `
        <tr id="glos-row-${{idx}}" class="clickable-row glossary-row" tabindex="${{rowPos === 0 ? '0' : '-1'}}">
          <td>
            <div class="flex items-center justify-between gap-1">
              <span class="glossary-abbr-code">${{escapeHtml(g.abbr)}}</span>
              <button type="button" class="copy-chip" data-copy-kind="glossary" data-copy-key="${{idx}}" title="Click: Definition &bull; Shift+Click: Markdown Entry &bull; Alt+Click: JSON">${{escapeHtml(copyLbl)}}</button>
            </div>
            <div class="text-muted text-xs mt-1">${{escapeHtml(isEn ? toPureEnText(g.where) : g.where)}}</div>
          </td>
          <td><span class="badge ${{glossaryCategoryBadge(g.cat)}}">${{escapeHtml(fmtGlossaryCat(g.cat))}}</span></td>
          <td>
            <div class="reg-cell-title">${{escapeHtml(g.nl)}}</div>
            <div class="reg-cell-def">${{escapeHtml(g.def_nl || g.def)}}</div>
          </td>
          <td>
            <div class="reg-cell-title">${{escapeHtml(g.en)}}</div>
            <div class="reg-cell-def">${{escapeHtml(g.def_en || toPureEnText(g.def))}}</div>
          </td>
          <td>
            <div class="reg-cell-title">${{escapeHtml(g.ennl || (g.nl + ' — ' + g.en))}}</div>
            <div class="reg-cell-def">${{escapeHtml(g.def_ennl || g.def)}}</div>
          </td>
        </tr>
      `).join('');
      return;
    }}

    if (thead) {{
      if (isNl) {{
        thead.innerHTML = `
          <tr>
            <th scope="col" style="min-width:165px;">Afkorting / Begrip</th>
            <th scope="col" style="min-width:215px;">Nederlandse Term</th>
            <th scope="col" style="min-width:190px;">Engelse Equivalent</th>
            <th scope="col" style="min-width:145px;">Categorie</th>
            <th scope="col">Technische &amp; Reguleringsdefinitie (Volledig Nederlands)</th>
            <th scope="col" style="min-width:135px;">Context</th>
          </tr>
        `;
      }} else if (isEn) {{
        thead.innerHTML = `
          <tr>
            <th scope="col" style="min-width:165px;">Abbreviation / Term</th>
            <th scope="col" style="min-width:215px;">International English Term</th>
            <th scope="col" style="min-width:190px;">Dutch Source Term</th>
            <th scope="col" style="min-width:145px;">Category</th>
            <th scope="col">Engineering &amp; Regulatory Definition (Full English)</th>
            <th scope="col" style="min-width:135px;">Context</th>
          </tr>
        `;
      }} else {{
        thead.innerHTML = `
          <tr>
            <th scope="col" style="min-width:165px;">Abbreviation / Phrase</th>
            <th scope="col" style="min-width:215px;">Preserved Dutch / Domain Term</th>
            <th scope="col" style="min-width:190px;">English Meaning</th>
            <th scope="col" style="min-width:145px;">Category</th>
            <th scope="col">Engineering &amp; Regulatory Definition (English + Dutch Preserved)</th>
            <th scope="col" style="min-width:135px;">Context</th>
          </tr>
        `;
      }}
    }}

    tbody.innerHTML = filtered.map(({{ g, idx }}, rowPos) => {{
      const col2 = isEn ? g.en : (isNl ? g.nl : (g.ennl || g.nl));
      const col3 = isEn ? g.nl : g.en;
      const defTxt = isNl ? (g.def_nl || g.def) : (isEn ? (g.def_en || toPureEnText(g.def)) : (g.def_ennl || g.def));
      const whrTxt = isEn ? toPureEnText(g.where) : g.where;
      return `
      <tr id="glos-row-${{idx}}" class="clickable-row glossary-row" tabindex="${{rowPos === 0 ? '0' : '-1'}}">
        <td>
          <div class="flex items-center justify-between gap-1">
            <span class="glossary-abbr-code">${{escapeHtml(g.abbr)}}</span>
            <button type="button" class="copy-chip" data-copy-kind="glossary" data-copy-key="${{idx}}" title="Click: Definition &bull; Shift+Click: Markdown Entry &bull; Alt+Click: JSON">${{escapeHtml(copyLbl)}}</button>
          </div>
        </td>
        <td class="${{isEn ? 'font-semibold' : ''}}" style="${{isEn ? '' : 'font-style:italic; color:var(--fg-soft);'}}">${{escapeHtml(col2)}}</td>
        <td class="${{isEn ? '' : 'font-semibold'}}" style="${{isEn ? 'font-style:italic; color:var(--muted);' : ''}}">${{escapeHtml(col3)}}</td>
        <td><span class="badge ${{glossaryCategoryBadge(g.cat)}}">${{escapeHtml(fmtGlossaryCat(g.cat))}}</span></td>
        <td>${{escapeHtml(defTxt)}}</td>
        <td class="text-muted text-xs">${{escapeHtml(whrTxt)}}</td>
      </tr>
    `;
    }}).join('');
  }}

  // =========================================================================
  // TAB 9: DUTCH ENERGY INDUSTRY, EDSN & MARKET-SHARE DIRECTORY (24 ACTORS)
  // =========================================================================
  function marketRoleBadge(role) {{
    if (role === 'TSO & DSO') return 'badge-emerald';
    if (role === 'Data & Market Hub') return 'badge-purple';
    if (role === 'Supplier') return 'badge-amber';
    if (role === 'Producer') return 'badge-blue';
    return '';
  }}

  function fmtMarketRole(role) {{
    if (currentLangMode === 'nl') {{
      if (role === 'TSO & DSO') return 'TSO & Netbeheerder';
      if (role === 'Data & Market Hub') return 'Data, Markt & Toezicht';
      if (role === 'Supplier') return 'Energieleverancier';
      if (role === 'Producer') return 'Producent';
    }} else if (currentLangMode === 'en') {{
      if (role === 'TSO & DSO') return 'TSO & Regional DSO';
      if (role === 'Data & Market Hub') return 'Data, Market & Regulator';
      if (role === 'Supplier') return 'Retail Supplier';
      if (role === 'Producer') return 'Electricity Producer';
    }}
    return role;
  }}

  function setMarketRole(role) {{
    activeMarketRole = role;
    ['ALL', 'TSO & DSO', 'Data & Market Hub', 'Supplier', 'Producer'].forEach(r => {{
      const b = document.getElementById('mktrole-' + r);
      if (b) {{
        b.classList.toggle('active', r === role);
        b.setAttribute('tabindex', r === role ? '0' : '-1');
      }}
    }});
    syncFlipGlider('market-roles');
    renderMarketTab();
    syncStateToUrl();
  }}

  function exportMarketCSV() {{
    const rows = MARKET_ENTITIES.map(m => ({{
      id: m.id,
      role: m.role,
      entity_name: m.name,
      ownership: m.ownership,
      market_share_or_scale: m.share_metric,
      dutch_footprint: m.footprint,
      congestion_and_settlement_role: m.congestion_role,
      primary_source_url: m.url
    }}));
    downloadBlob('nl_energy_market_entities_24.csv', rowsToCSV(rows), 'text/csv;charset=utf-8');
  }}

  function renderMarketTab() {{
    const edsnGrid = document.getElementById('edsn-modules-grid');
    const isNl = currentLangMode === 'nl';
    const isEn = currentLangMode === 'en';
    if (edsnGrid && Array.isArray(EDSN_PLATFORMS)) {{
      edsnGrid.innerHTML = EDSN_PLATFORMS.map(p => {{
        const title = isNl ? p.title_nl : (isEn ? p.title_en : p.title_ennl);
        const body = isNl ? p.body_nl : (isEn ? p.body_en : p.body_ennl);
        return `
          <div class="subcard" data-spotlight>
            <div class="flex items-center justify-between gap-1 mb-1">
              <span class="badge badge-emerald mono">${{escapeHtml(p.code)}}</span>
              <span class="badge">${{escapeHtml(p.badge)}}</span>
            </div>
            <div class="font-bold text-sm mb-1">${{escapeHtml(title)}}</div>
            <p class="text-muted">${{escapeHtml(body)}}</p>
          </div>
        `;
      }}).join('');
    }}

    const searchEl = document.getElementById('market-search');
    const tbody = document.getElementById('market-table-body');
    if (!tbody || !Array.isArray(MARKET_ENTITIES)) return;
    const rawQ = searchEl ? (searchEl.value || '').trim() : '';
    const q = rawQ.toLowerCase();

    const filtered = MARKET_ENTITIES.map((m, idx) => ({{ m, idx }})).filter(({{ m }}) => {{
      if (activeMarketRole !== 'ALL' && m.role !== activeMarketRole) return false;
      if (!q) return true;
      return `${{m.id}} ${{m.role}} ${{m.name}} ${{m.ownership}} ${{m.ownership_nl || ''}} ${{m.share_metric}} ${{m.share_metric_nl || ''}} ${{m.footprint}} ${{m.footprint_nl || ''}} ${{m.congestion_role}} ${{m.congestion_role_nl || ''}}`.toLowerCase().includes(q);
    }});

    const badge = document.getElementById('market-count-badge');
    if (badge) {{
      badge.textContent = isNl
        ? `Toont ${{filtered.length}} van ${{MARKET_ENTITIES.length}} partijen`
        : `Showing ${{filtered.length}} of ${{MARKET_ENTITIES.length}} entities`;
    }}
    const tpMkt = document.getElementById('tabpill-market');
    if (tpMkt) tpMkt.textContent = String(filtered.length);

    renderEmptyStateCard(
      'market-empty-wrap',
      filtered.length,
      rawQ || activeMarketRole,
      isNl ? 'energiepartijen' : 'Dutch energy entities'
    );

    const copyLbl = tUi('copyBtn', 'Copy');
    const srcWord = isNl ? 'Bron' : 'Source';
    tbody.innerHTML = filtered.map(({{ m, idx }}, rowPos) => {{
      const own = isNl ? (m.ownership_nl || m.ownership) : m.ownership;
      const shr = isNl ? (m.share_metric_nl || m.share_metric) : m.share_metric;
      const fp = isNl ? (m.footprint_nl || m.footprint) : m.footprint;
      const cg = isNl ? (m.congestion_role_nl || m.congestion_role) : m.congestion_role;
      return `
        <tr id="mkt-row-${{idx}}" class="clickable-row" tabindex="${{rowPos === 0 ? '0' : '-1'}}">
          <td>
            <div class="font-semibold">${{escapeHtml(m.name)}}</div>
            <div class="flex flex-wrap items-center gap-1 mt-1">
              <span class="badge mono">${{escapeHtml(m.id)}}</span>
              <span class="badge ${{marketRoleBadge(m.role)}}">${{escapeHtml(fmtMarketRole(m.role))}}</span>
            </div>
          </td>
          <td class="text-muted">${{escapeHtml(own)}}</td>
          <td class="font-semibold">${{escapeHtml(shr)}}</td>
          <td>${{escapeHtml(fp)}}</td>
          <td class="text-muted">${{escapeHtml(cg)}}</td>
          <td>
            <div class="flex flex-wrap items-center gap-1">
              ${{sourceLink(m.url, srcWord, 'class="btn-chip"')}}
              <button type="button" class="copy-chip" data-copy-kind="market" data-copy-key="${{idx}}" title="Click: Summary &bull; Shift+Click: Markdown Row &bull; Alt+Click: JSON">${{escapeHtml(copyLbl)}}</button>
            </div>
          </td>
        </tr>
      `;
    }}).join('');
    evalAllocatie2Sim();
  }}

{market_allocatie_js}
{SHARED_CONGESTION_SIM_JS}

  // =========================================================================
  // INITIALIZE ALL VIEWS, DELEGATION, URL HYDRATION & ENTRANCE CHOREOGRAPHY
  // =========================================================================
  initDelightEventDelegation();
  populateQuickJump();
  renderMapNodes();
  selectProvince('Noord-Brabant', true);
  runLiveDistFlow();
  renderTopStationsByYear(2026);
  renderClusterTable();
  renderStationTable();
  renderSchemaTab();
  renderSolutionsTab();
  renderAuditLedger();
  renderGlossaryTab();
  renderMarketTab();
  renderCongestionCardsAndLedger(currentLangMode);
  hydrateStateFromUrl();
  syncAllFlipGliders(true);
  syncFaviconAndTitle();

  // D-10 & D-02: Hero KPI Counters & Subtle Entrance Choreography (preserving LCP crispness)
  animateCounter(document.getElementById('hero-kpi-stations'), 119, v => String(Math.round(v)));
  animateCounter(document.getElementById('hero-kpi-mw'), 1252.6, v => v.toLocaleString('en-US', {{ minimumFractionDigits: 1, maximumFractionDigits: 1 }}));
  animateCounter(document.getElementById('hero-kpi-flex'), 596385, v => Math.round(v).toLocaleString('en-US'));
  animateCounter(document.getElementById('hero-kpi-queue'), 11128, v => Math.round(v).toLocaleString('en-US'));
  M.animate('.hero-card .kpi-card', {{ opacity: [0.92, 1], y: [6, 0] }}, {{ ...SPRING_DEFAULT, delay: M.stagger(0.03), scope: 'hero-kpi' }});
</script>
</body>
</html>
"""

    out_path = base_dir / "index.html"
    out_path.write_text(readable_page(html_content, page_id="research.atlas"), encoding="utf-8", newline="\n")
    print(f"Successfully generated {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_html()
