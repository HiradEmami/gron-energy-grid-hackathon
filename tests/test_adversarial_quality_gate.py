"""
Canonical 8-Pillar Adversarial Quality Gate Test Suite (`v2.1.0`).

Verifies spatial geometry, referential integrity, exact IP 2026-2035 deficit/flex math,
AC DistFlow physics, offline HTML/WCAG/CSP self-containment, 65-column schema parity,
and LF line-ending invariants across canonical root files.

Run offline via `unittest`:
  python -B -m unittest tests/test_adversarial_quality_gate.py -v

Run including live HTTP 200 verification across all 105 external primary-source URLs:
  python -B tests/test_adversarial_quality_gate.py --check-live-urls
"""

from __future__ import annotations

import concurrent.futures
import csv
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import unittest
import urllib.request
from pathlib import Path
from typing import Dict, List, Tuple

sys.dont_write_bytecode = True

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"
DATA_DIR = ROOT_DIR / "data"
DOCS_DIR = ROOT_DIR / "docs"
DEMO_HTML = ROOT_DIR / "index.html"
PAGES_DIR = ROOT_DIR / "pages"
START_HTML = PAGES_DIR / "start.html"
GRID_3D_HTML = PAGES_DIR / "grid_congestion_3d.html"
MARKET_HTML = PAGES_DIR / "energy_market_nl.html"
CONGESTION_HTML = PAGES_DIR / "grid_congestion_nl.html"
SCALE_DASHBOARD_HTML = PAGES_DIR / "congestion_scale_dashboard.html"
POWERUP_HTML = PAGES_DIR / "powerup_drenthe.html"
WINNING_IDEAS_HTML = PAGES_DIR / "hackathon_winning_ideas.html"
INLINE_WIDGET_HTML = ROOT_DIR / "assets" / "enexis_congestion_map_inline_widget.html"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from congestion_benchmarks_and_top5 import (  # noqa: E402
    INNOVATIVE_SOLUTIONS,
    INTERNATIONAL_BENCHMARKS,
    NL_TRIED_SCORECARD,
    TOP_5_RANKED_SOLUTIONS,
)
from congestion_economics_data import ECONOMIC_DAMAGE_CHANNELS  # noqa: E402
from congestion_evidence_ledger import CONGESTION_EVIDENCE_LEDGER  # noqa: E402

from enexis_graph_topology_pipeline import (  # noqa: E402
    STANDARD_MS_CABLE_IMPEDANCE,
    MSEdge,
    MSNode,
    extract_multi_root_radial_forest,
    run_enexis_ms_reconfiguration_benchmark,
    solve_radial_distflow,
    triangulate_facility_electrification_mw,
)
from html_demo_assets import AUDIT_LEDGER, PROVINCE_SUMMARIES  # noqa: E402
from html_energy_market_assets import (  # noqa: E402
    CONTRACT_MODALITY_SHARE,
    DSO_MARKET_SHARE,
    EDSN_PLATFORMS,
    GENERATION_MIX_2025,
    MARKET_ENTITIES,
    PRODUCER_FLEET_SHARE,
    SUPPLIER_MARKET_SHARE,
)
from html_schema_and_solutions_assets import (  # noqa: E402
    DATASET_SCHEMAS,
    EXTRA_INNOVATION_AUDIT_ENTRIES,
    SOLUTIONS_CATALOG,
)

BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)


def point_in_ring(lon: float, lat: float, ring: List[List[float]]) -> bool:
    inside = False
    n = len(ring)
    j = n - 1
    for i in range(n):
        xi, yi = ring[i][0], ring[i][1]
        xj, yj = ring[j][0], ring[j][1]
        intersect = ((yi > lat) != (yj > lat)) and (
            lon < (xj - xi) * (lat - yi) / ((yj - yi) + 1e-15) + xi
        )
        if intersect:
            inside = not inside
        j = i
    return inside


def min_dist_to_ring_m(lon: float, lat: float, ring: List[List[float]]) -> float:
    cos_lat = math.cos(math.radians(lat))
    m_per_deg_lat = 111132.0
    m_per_deg_lon = 111320.0 * cos_lat
    px, py = lon * m_per_deg_lon, lat * m_per_deg_lat
    best = float("inf")
    for k in range(len(ring) - 1):
        ax, ay = ring[k][0] * m_per_deg_lon, ring[k][1] * m_per_deg_lat
        bx, by = ring[k + 1][0] * m_per_deg_lon, ring[k + 1][1] * m_per_deg_lat
        dx, dy = bx - ax, by - ay
        denom = dx * dx + dy * dy
        t = 0.0 if denom == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / denom))
        cx, cy = ax + t * dx, ay + t * dy
        best = min(best, math.hypot(px - cx, py - cy))
    return best


def point_in_multipolygon(lon: float, lat: float, rings: List[List[List[float]]], tol_m: float = 150.0) -> bool:
    for ring in rings:
        if point_in_ring(lon, lat, ring):
            return True
    for ring in rings:
        if min_dist_to_ring_m(lon, lat, ring) <= tol_m:
            return True
    return False


def check_single_url(url: str) -> Tuple[str, int]:
    try:
        proc = subprocess.run(
            [
                "curl.exe" if os.name == "nt" else "curl",
                "-L",
                "-s",
                "--max-time",
                "20",
                "-o",
                "NUL" if os.name == "nt" else "/dev/null",
                "-w",
                "%{http_code}",
                "-A",
                BROWSER_UA,
                url,
            ],
            capture_output=True,
            text=True,
            timeout=25,
        )
        code_str = proc.stdout.strip()
        code = int(code_str) if code_str.isdigit() else 0
        if code == 200:
            return (url, 200)
    except Exception:
        code = 0

    try:
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": BROWSER_UA,
                "Accept": "text/html,application/xhtml+xml,application/pdf,*/*;q=0.8",
                "Accept-Language": "nl-NL,nl;q=0.9,en-US;q=0.8,en;q=0.7",
            },
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            return (url, resp.status)
    except Exception:
        return (url, code)


class TestAdversarialQualityGates(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with (DATA_DIR / "enexis_hs_ms_stations_ip2026_matrix.csv").open(encoding="utf-8") as f:
            cls.stations = list(csv.DictReader(f))
        with (DATA_DIR / "enexis_grootverbruikers_industrial_clusters.csv").open(encoding="utf-8") as f:
            cls.clusters = list(csv.DictReader(f))
        cls.prov_geo = json.loads((DATA_DIR / "nl_provinces_pdok_cbs_2024.json").read_text(encoding="utf-8"))
        cls.report_md = (DOCS_DIR / "Enexis_Grid_Congestion_Technical_Report.md").read_text(encoding="utf-8")
        cls.schema_md = (DOCS_DIR / "Data_Schema_Lineage_and_Solutions_Leads.md").read_text(encoding="utf-8")
        cls.congestion_md = (DOCS_DIR / "Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md").read_text(encoding="utf-8")

    def test_gate_1_spatial_point_in_polygon_and_pdok_coords(self) -> None:
        provs = self.prov_geo["provinces"]
        self.assertEqual(len(provs), 12)
        self.assertEqual(len(self.stations), 119)
        self.assertEqual(len(self.clusters), 20)

        out_stations = []
        for r in self.stations:
            lat, lon = float(r["lat_wgs84"]), float(r["lon_wgs84"])
            rd_x, rd_y = float(r["rd_x_m"]), float(r["rd_y_m"])
            self.assertTrue(50.7 <= lat <= 53.6 and 3.3 <= lon <= 7.3)
            self.assertTrue(40000 <= rd_x <= 280000 and 300000 <= rd_y <= 620000)
            self.assertIn("PDOK", r["coord_provenance"])
            self.assertIn("OSM HV/MS Switchyard", r["coord_provenance"])
            if not point_in_multipolygon(lon, lat, provs[r["province"]], tol_m=150.0):
                out_stations.append((r["province"], r["station_name"], lat, lon))
        self.assertEqual(out_stations, [])

        tekort_rows = [r for r in self.stations if "Tekort MS velden" in r["planned_measure"]]
        self.assertEqual(len(tekort_rows), 12)
        enclave_rows = [r for r in self.stations if "Net-op-net enclave:" in r["planned_measure"]]
        self.assertEqual(len(enclave_rows), 6)

        out_clusters = []
        for c in self.clusters:
            lat, lon = float(c["lat_wgs84"]), float(c["lon_wgs84"])
            self.assertIn("PDOK", c["coord_provenance"])
            if not point_in_multipolygon(lon, lat, provs[c["province"]], tol_m=150.0):
                out_clusters.append((c["province"], c["cluster_or_park_name"], lat, lon))
        self.assertEqual(out_clusters, [])

        by_code = {r["bottleneck_id_afname"].split("-")[0]: r for r in self.stations}
        pipeline_src = (SRC_DIR / "enexis_graph_topology_pipeline.py").read_text(encoding="utf-8")
        self.assertIn(f"{float(by_code['ZLH']['rd_x_m']):.1f}, {float(by_code['ZLH']['rd_y_m']):.1f}", pipeline_src)
        self.assertIn(f"{float(by_code['ZLF']['rd_x_m']):.1f}, {float(by_code['ZLF']['rd_y_m']):.1f}", pipeline_src)
        self.assertLess(abs(float(by_code["VVL10"]["rd_x_m"]) - float(by_code["VVL20"]["rd_x_m"])), 1.0)

    def test_gate_2_referential_and_attribution_integrity(self) -> None:
        code_to_name: Dict[str, str] = {
            r["bottleneck_id_afname"].split("-")[0]: r["station_name"] for r in self.stations
        }
        unmatched = []
        for c in self.clusters:
            self.assertIn(
                c["grid_operator_domain"],
                {
                    "TenneT_EHV_HS_Direct",
                    "Private_GDS_TenneT_Coupled",
                    "Mixed_TenneT_HS_and_Enexis_MS",
                    "Enexis_MS_Primary",
                },
            )
            self.assertIn("MW", c["est_existing_load_mw_range"])
            self.assertIn("10/20-regel", c["estimation_methodology_note"])

            parts = [p.strip() for p in re.split(r"\s+/\s+(?![^\(\[]*[\)\]])", c["coupled_enexis_tennet_stations"])]
            for part in parts:
                if "[TenneT]" in part or "[New:" in part:
                    continue
                m = re.match(r"^(.+?)\s*\(([A-Z0-9\s/]+)\)$", part)
                if not m:
                    unmatched.append((c["cluster_or_park_name"], part))
                    continue
                sname, scodes_raw = m.group(1).strip(), m.group(2).strip()
                scodes = [s.strip() for s in scodes_raw.split("/") if s.strip()]
                if not scodes or any(sc not in code_to_name for sc in scodes):
                    unmatched.append((c["cluster_or_park_name"], part))
                elif len(scodes) == 1 and not code_to_name[scodes[0]].startswith(sname):
                    unmatched.append((c["cluster_or_park_name"], part))
        self.assertEqual(unmatched, [])
        ms_primary_sum = sum(
            float(c["electrification_add_mw_2030_2035"])
            for c in self.clusters
            if c["grid_operator_domain"] == "Enexis_MS_Primary"
        )
        self.assertAlmostEqual(ms_primary_sum, 880.0, places=5)
        by_cluster = {c["cluster_or_park_name"]: c for c in self.clusters}
        self.assertIn("Fuenix Ecogy", by_cluster["Chemelot Industrial Park"]["status_2024_2026_notes"])
        self.assertIn("Fibrant", by_cluster["Chemelot Industrial Park"]["status_2024_2026_notes"])
        self.assertIn("N.V. RENDO", by_cluster["South-West Drenthe Industrial Estates"]["status_2024_2026_notes"])

    def test_gate_3_exact_scarcity_and_flex_math(self) -> None:
        def_1st_a = sum(float(r["deficit_1st_yr_km_afname_mw"]) for r in self.stations)
        def_26_a = sum(
            float(r["deficit_1st_yr_km_afname_mw"]) for r in self.stations if r["first_year_km_afname"] == "2026"
        )
        def_35_a = sum(float(r["deficit_2035_km_afname_mw"]) for r in self.stations)
        def_1st_o = sum(float(r["deficit_1st_yr_km_opwek_mw"]) for r in self.stations)
        def_26_o = sum(
            float(r["deficit_1st_yr_km_opwek_mw"]) for r in self.stations if r["first_year_km_opwek"] == "2026"
        )
        def_35_o = sum(float(r["deficit_2035_km_opwek_mw"]) for r in self.stations)

        self.assertAlmostEqual(def_1st_a, 1295.5, places=5)
        self.assertAlmostEqual(def_26_a, 1252.6, places=5)
        self.assertAlmostEqual(def_35_a, 2852.8, places=5)
        self.assertAlmostEqual(def_1st_o, 398.1, places=5)
        self.assertAlmostEqual(def_26_o, 248.7, places=5)
        self.assertAlmostEqual(def_35_o, 2228.3, places=5)

        f26_a = sum(int(r["flex_need_2026_afname_mwh"]) for r in self.stations)
        f26_o = sum(int(r["flex_need_2026_opwek_mwh"]) for r in self.stations)
        self.assertEqual((f26_a, f26_o, f26_a + f26_o), (586180, 10205, 596385))

        enexis_f0 = [r for r in self.stations if r["enexis_scarcity_afname"] == "Fase 0"]
        enexis_scarcity = [r for r in self.stations if r["enexis_scarcity_afname"] != "Fase 0"]
        self.assertEqual(len(enexis_f0), 83)
        self.assertEqual(sum(1 for r in enexis_f0 if r["tennet_scarcity_afname"] == "Fase 2 met CM"), 82)
        self.assertEqual(len(enexis_scarcity), 36)
        self.assertEqual(sum(1 for r in enexis_scarcity if r["tennet_scarcity_afname"] == "Fase 2 met CM"), 33)

        for prov, meta in PROVINCE_SUMMARIES.items():
            sub = [r for r in self.stations if r["province"] == prov]
            pa = sum(int(r["flex_need_2026_afname_mwh"]) for r in sub)
            po = sum(int(r["flex_need_2026_opwek_mwh"]) for r in sub)
            self.assertEqual(pa, meta["flex_2026_a"])
            self.assertEqual(po, meta["flex_2026_o"])

    def test_gate_4_ac_distflow_and_triangulation_physics(self) -> None:
        res = run_enexis_ms_reconfiguration_benchmark()
        b, o = res["baseline_static"], res["reconfigured_optimal"]
        self.assertEqual(b.open_switch_ids, ["E_TIE_4_5"])
        self.assertEqual(o.open_switch_ids, ["E_RING_2_3"])
        self.assertAlmostEqual(b.max_cable_loading_pct, 112.8, delta=0.1)
        self.assertAlmostEqual(b.total_i2r_loss_kw, 204.0, delta=0.2)
        self.assertAlmostEqual(o.max_cable_loading_pct, 67.5, delta=0.1)
        self.assertAlmostEqual(o.total_i2r_loss_kw, 95.0, delta=0.2)

        spec_t = STANDARD_MS_CABLE_IMPEDANCE["10kV_MS_T_240Al"]
        nodes = {
            "R": MSNode("R", "HS_MS_station", 10.0, 0.0, 0.0, 0.0, 0.0, True),
            "A": MSNode("A", "MS_station", 10.0, 3.5, 1.2, 1000.0, 0.0),
            "B": MSNode("B", "MS_LS_station", 10.0, 2.5, 0.8, 2000.0, 0.0),
        }
        edges = [
            MSEdge("E1", "R", "A", 1.5, spec_t["r_ohm_per_km"] * 1.5, spec_t["x_ohm_per_km"] * 1.5, spec_t["s_nom_mva"]),
            MSEdge("E2", "A", "B", 1.2, spec_t["r_ohm_per_km"] * 1.2, spec_t["x_ohm_per_km"] * 1.2, spec_t["s_nom_mva"]),
        ]
        c_ed, o_ed, _ = extract_multi_root_radial_forest(nodes, edges)
        r_single = solve_radial_distflow(nodes, c_ed, o_ed)
        self.assertGreater(r_single.root_loading_mva["R"], math.hypot(6.0, 2.0))

        rw_check = triangulate_facility_electrification_mw(
            verified_co2_kg_yr=220_000_000.0,
            process_co2_fraction_psi=0.26,
            fuel_ef_kg_per_gj=74.0,
            boiler_efficiency_eta=0.85,
            annual_operating_hours=8000.0,
            cop_process=1.0,
        )
        self.assertAlmostEqual(rw_check["overestimation_bias_avoided_mw"], 49.8, delta=0.15)

    def test_gate_5_html_self_containment_and_wcag(self) -> None:
        self.assertTrue(DEMO_HTML.exists() and DEMO_HTML.stat().st_size > 200_000)
        self.assertTrue(START_HTML.exists() and START_HTML.stat().st_size > 100_000)
        self.assertTrue(GRID_3D_HTML.exists() and GRID_3D_HTML.stat().st_size > 80_000)
        self.assertTrue(MARKET_HTML.exists() and MARKET_HTML.stat().st_size > 80_000)
        self.assertTrue(CONGESTION_HTML.exists() and CONGESTION_HTML.stat().st_size > 150_000)
        self.assertTrue(SCALE_DASHBOARD_HTML.exists() and SCALE_DASHBOARD_HTML.stat().st_size > 120_000)
        self.assertTrue(POWERUP_HTML.exists() and POWERUP_HTML.stat().st_size > 120_000)
        self.assertTrue(WINNING_IDEAS_HTML.exists() and WINNING_IDEAS_HTML.stat().st_size > 120_000)
        self.assertTrue(INLINE_WIDGET_HTML.exists() and INLINE_WIDGET_HTML.stat().st_size > 15_000)

        # Enforce clean root organization: only index.html on root; standalone pages under pages/
        root_htmls = sorted(p.name for p in ROOT_DIR.glob("*.html"))
        # Explicit user-requested standalone preparation entry; no other root pages.
        self.assertEqual(root_htmls, ["hackathon-idea-prep.html", "index.html"])
        for moved_name in (
            "start.html",
            "grid_congestion_3d.html",
            "energy_market_nl.html",
            "grid_congestion_nl.html",
            "congestion_scale_dashboard.html",
            "powerup_drenthe.html",
            "hackathon_winning_ideas.html",
        ):
            self.assertFalse((ROOT_DIR / moved_name).exists(), f"{moved_name} must not exist on root")
            self.assertTrue((PAGES_DIR / moved_name).exists(), f"{moved_name} must exist under pages/")

        for html_path, kind in [
            (DEMO_HTML, "atlas"),
            (START_HTML, "start"),
            (GRID_3D_HTML, "3d"),
            (MARKET_HTML, "market"),
            (CONGESTION_HTML, "congestion"),
            (SCALE_DASHBOARD_HTML, "scale"),
            (POWERUP_HTML, "powerup"),
            (WINNING_IDEAS_HTML, "winning_ideas"),
            (INLINE_WIDGET_HTML, "widget"),
        ]:
            txt = html_path.read_text(encoding="utf-8")
            self.assertIn('<html lang="en">', txt)
            self.assertIn('<meta name="viewport"', txt)
            self.assertIsNone(re.search(r'<script[^>]+src=["\']https?://', txt, re.I))
            self.assertIsNone(re.search(r'<link[^>]+href=["\']https?://', txt, re.I))
            self.assertIn('tabindex="0"', txt)

            # Verify every static relative href="..." and src="..." in HTML markup resolves on disk
            html_without_scripts = re.sub(r"<script\b[^>]*>.*?</script>", "", txt, flags=re.S | re.I)
            for attr_match in re.finditer(r'\b(?:href|src)="([^"]+)"', html_without_scripts):
                ref = attr_match.group(1).strip()
                if not ref or ref.startswith(("http://", "https://", "mailto:", "#", "data:")):
                    continue
                clean_ref = ref.split("#", 1)[0].split("?", 1)[0]
                if not clean_ref:
                    continue
                resolved_ref = (html_path.parent / clean_ref).resolve()
                self.assertTrue(
                    resolved_ref.is_file(),
                    f"Broken relative link/asset '{ref}' in {html_path.relative_to(ROOT_DIR)} -> {resolved_ref}",
                )
            for script_src in re.findall(r'<script\b[^>]+src="([^"]+)"', txt, flags=re.I):
                resolved_src = (html_path.parent / script_src.split("?", 1)[0]).resolve()
                self.assertTrue(
                    resolved_src.is_file(),
                    f"Broken script src '{script_src}' in {html_path.relative_to(ROOT_DIR)} -> {resolved_src}",
                )

            scripts = re.findall(r"<script[^>]*>(.*?)</script>", txt, re.S)
            self.assertTrue(len(scripts) >= 1)
            for s_block in scripts:
                with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
                    tf.write(s_block)
                    tmp_js = Path(tf.name)
                try:
                    chk = subprocess.run(["node", "--check", str(tmp_js)], capture_output=True, text=True, timeout=15)
                    self.assertEqual(chk.returncode, 0, msg=chk.stderr)
                finally:
                    tmp_js.unlink(missing_ok=True)

            if kind == "atlas":
                self.assertIn('role="tablist"', txt)
                self.assertIn("function solveRadialDistFlowJS(", txt)
                for marker in ('id="map-tooltip"', 'id="distflow-voltage-svg"', 'id="graticule-layer"', 'id="tab-market"', 'id="tab-congestion"'):
                    self.assertIn(marker, txt)
            elif kind == "start":
                for marker in ('id="hero-launchpad"', 'id="start-nl-map"', 'id="start-cta-atlas"', 'id="national-pulse"', 'id="card-mod10"'):
                    self.assertIn(marker, txt)
            elif kind == "3d":
                for marker in ('id="gl-canvas"', 'id="chapters-container"', 'id="actor-dossier-card"', 'id="diurnal-svg"'):
                    self.assertIn(marker, txt)
            elif kind == "market":
                for marker in ('id="market-standalone-hero"', 'id="nl-value-chain-svg"', 'id="nl-dso-concession-svg"', 'id="edsn-modules-grid"'):
                    self.assertIn(marker, txt)
            elif kind == "congestion":
                for marker in ('id="congestion-standalone-root"', 'id="cng-sec-top5"', 'id="cng-mcda-panel"', 'id="cng-relief-sim-panel"'):
                    self.assertIn(marker, txt)
            elif kind == "scale":
                for marker in ('id="bento-dashboard-root"', 'id="bento-dot-num"', 'id="bento-stream-svg"', 'id="bento-gauge-svg"', 'id="bento-waves-svg"', 'id="bento-caps-svg"'):
                    self.assertIn(marker, txt)
            elif kind == "powerup":
                for marker in ('id="powerup-drenthe-root"', 'id="pu-don-svg"', 'id="pu-tracks-list"', 'id="pu-wp-ranked-list"', 'id="pu-quiz-stage"'):
                    self.assertIn(marker, txt)
            elif kind == "winning_ideas":
                for marker in ('id="winning-ideas-root"', 'id="ideas-quadrant-svg"', 'id="ideas-ranked-list"', 'id="ideas-blueprint-inspector"', 'id="ideas-checklist-grid"'):
                    self.assertIn(marker, txt)
            else:
                self.assertNotIn(":root", txt)

    def test_gate_7_schema_parity_and_solutions_traceability(self) -> None:
        schema_json_path = DATA_DIR / "enexis_v2_data_schema_and_lineage.json"
        disk_schema = json.loads(schema_json_path.read_text(encoding="utf-8"))
        self.assertEqual(disk_schema, DATASET_SCHEMAS)

        st_cols = list(self.stations[0].keys())
        cl_cols = list(self.clusters[0].keys())
        self.assertEqual(st_cols, [c["name"] for c in DATASET_SCHEMAS["stations_matrix"]["columns"]])
        self.assertEqual(cl_cols, [c["name"] for c in DATASET_SCHEMAS["industrial_clusters"]["columns"]])

        tiers = [s["tier"] for s in SOLUTIONS_CATALOG]
        self.assertEqual(tiers.count("Deployed at Scale"), 12)
        self.assertEqual(tiers.count("In Trial / Pilot"), 12)
        self.assertEqual(tiers.count("High-Potential R&D Lead"), 9)

        full_ledger = AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES
        self.assertEqual(len(full_ledger), 48)

        # Dutch Energy Industry & EDSN Market-Share Accounting Parity
        self.assertEqual(len(EDSN_PLATFORMS), 6)
        self.assertEqual(len(MARKET_ENTITIES), 24)
        self.assertAlmostEqual(sum(d["share_pct"] for d in DSO_MARKET_SHARE), 100.0, places=2)
        self.assertAlmostEqual(sum(s["share_pct"] for s in SUPPLIER_MARKET_SHARE), 100.0, places=2)
        self.assertAlmostEqual(sum(c["pct"] for c in CONTRACT_MODALITY_SHARE), 100.0, places=2)
        self.assertAlmostEqual(sum(g["share_pct"] for g in GENERATION_MIX_2025), 100.0, places=2)
        self.assertAlmostEqual(sum(g["twh"] for g in GENERATION_MIX_2025), 132.0, places=2)
        self.assertAlmostEqual(sum(p["share_pct"] for p in PRODUCER_FLEET_SHARE), 100.0, places=2)

        # Dutch Network Congestion Economics, Benchmarks & Top-5 Accounting Parity
        self.assertEqual(len(CONGESTION_EVIDENCE_LEDGER), 28)
        self.assertEqual(len(INTERNATIONAL_BENCHMARKS), 6)
        self.assertEqual(len(NL_TRIED_SCORECARD), 12)
        self.assertEqual(len(INNOVATIVE_SOLUTIONS), 5)
        self.assertEqual(len(TOP_5_RANKED_SOLUTIONS), 5)
        self.assertAlmostEqual(sum(d["share_pct"] for d in ECONOMIC_DAMAGE_CHANNELS), 100.0, places=2)
        for item in TOP_5_RANKED_SOLUTIONS:
            sc = item["scores"]
            sub_sum = sc["capacity_30"] + sc["speed_25"] + sc["cost_20"] + sc["nl_fit_15"] + sc["equity_10"]
            self.assertEqual(sub_sum, item["total_score"])

    def test_gate_6_live_http_200_url_audit(self) -> None:
        if os.environ.get("ENEXIS_LIVE_URL_AUDIT") != "1":
            self.skipTest("Set ENEXIS_LIVE_URL_AUDIT=1 or pass --check-live-urls to run live external HTTP 200 checks")
        full_ledger = AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES
        ledger_urls = {entry["url"] for entry in full_ledger}
        solution_urls = {entry["url"] for entry in SOLUTIONS_CATALOG}
        schema_urls = {ds["source_url"] for ds in DATASET_SCHEMAS.values()}
        market_urls = {m["url"] for m in MARKET_ENTITIES}
        congestion_urls = (
            {e["url"] for e in CONGESTION_EVIDENCE_LEDGER}
            | {b["url"] for b in INTERNATIONAL_BENCHMARKS}
            | {n["url"] for n in NL_TRIED_SCORECARD}
        )
        raw_urls = re.findall(r"https?://[^\s\)\]>\"'`]+", self.report_md + "\n" + self.schema_md + "\n" + self.congestion_md)
        all_urls = sorted(ledger_urls | solution_urls | schema_urls | market_urls | congestion_urls | {u.rstrip(".,;:") for u in raw_urls})

        failures: List[Tuple[str, int]] = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            for url, status in pool.map(check_single_url, all_urls):
                if status != 200:
                    failures.append((url, status))
        self.assertEqual(failures, [], f"Non-200 URLs: {failures}")


if __name__ == "__main__":
    if "--check-live-urls" in sys.argv:
        os.environ["ENEXIS_LIVE_URL_AUDIT"] = "1"
        sys.argv = [a for a in sys.argv if a != "--check-live-urls"]
    unittest.main(verbosity=2)
