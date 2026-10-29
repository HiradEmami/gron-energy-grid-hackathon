"""
Unit & Integration Tests for Multi-Voltage Spatial Graph Topology, Exact Radial
AC DistFlow Reconfiguration, Process-CO2 Triangulation, and Terminal CLI.
"""

from __future__ import annotations

import io
import json
import math
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.dont_write_bytecode = True

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"
SCRIPTS_DIR = ROOT_DIR / "scripts"

for p in (str(ROOT_DIR), str(SRC_DIR), str(SCRIPTS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

import src as enexis_pkg  # noqa: E402
from enexis_graph_topology_pipeline import (  # noqa: E402
    NL_GAS_CO2_FACTOR_KG_PER_GJ,
    STANDARD_MS_CABLE_IMPEDANCE,
    MSEdge,
    MSNode,
    SpatialGridIndex2D,
    audit_industrial_clusters_triangulation,
    evaluate_reconfiguration_guardrails,
    extract_multi_root_radial_forest,
    run_enexis_ms_reconfiguration_benchmark,
    simulate_iec60076_dunkelflaute_aging,
    solve_radial_distflow,
    triangulate_facility_electrification_mw,
)
import cli as enexis_cli  # noqa: E402


class TestGraphTopologyAndDistFlow(unittest.TestCase):
    def test_package_metadata_and_exports(self) -> None:
        self.assertEqual(enexis_pkg.__version__, "2.2.0")
        self.assertIn("solve_radial_distflow", enexis_pkg.__all__)
        self.assertIn("SpatialGridIndex2D", enexis_pkg.__all__)
        self.assertIn("simulate_iec60076_dunkelflaute_aging", enexis_pkg.__all__)
        self.assertIn("evaluate_reconfiguration_guardrails", enexis_pkg.__all__)

    def test_spatial_grid_index_nearest_and_fallback_rings(self) -> None:
        node_ids = ["ST_ZWOLLE", "ST_HENGELO", "ST_EINDHOVEN"]
        coords = [(203500.0, 503200.0), (250956.4, 473961.7), (161200.0, 383900.0)]
        index = SpatialGridIndex2D(node_ids, coords, cell_size_m=50.0)

        # Within immediate cell (2 meters away)
        nid, dist = index.query_nearest(203501.2, 503201.6)
        self.assertEqual(nid, "ST_ZWOLLE")
        self.assertAlmostEqual(dist, 2.0, places=5)

        # Farther than 5*cell_size_m (fallback scan branch)
        nid_far, dist_far = index.query_nearest(160000.0, 383000.0)
        self.assertEqual(nid_far, "ST_EINDHOVEN")
        self.assertAlmostEqual(dist_far, math.hypot(1200.0, 900.0), places=5)

    def test_multi_root_cyclomatic_identity_and_forced_open_switch(self) -> None:
        spec = STANDARD_MS_CABLE_IMPEDANCE["10kV_MS_T_240Al"]
        nodes = {
            "R1": MSNode("R1", "HS_MS_station", 10.0, 0.0, 0.0, is_slack_root=True),
            "R2": MSNode("R2", "HS_MS_station", 10.0, 0.0, 0.0, is_slack_root=True),
            "M1": MSNode("M1", "MS_station", 10.0, 2.0, 0.6),
            "M2": MSNode("M2", "MS_station", 10.0, 2.5, 0.8),
            "M3": MSNode("M3", "MS_LS_station", 10.0, 1.5, 0.5),
        }
        # Two roots + 3 load nodes = 5 nodes; 5 edges connecting R1-M1-M2-M3-R2 plus cross-link M1-M3
        edges = [
            MSEdge("E1", "R1", "M1", 1.0, spec["r_ohm_per_km"], spec["x_ohm_per_km"], spec["s_nom_mva"]),
            MSEdge("E2", "M1", "M2", 1.2, spec["r_ohm_per_km"] * 1.2, spec["x_ohm_per_km"] * 1.2, spec["s_nom_mva"]),
            MSEdge("E3", "M2", "M3", 1.1, spec["r_ohm_per_km"] * 1.1, spec["x_ohm_per_km"] * 1.1, spec["s_nom_mva"]),
            MSEdge("E4", "M3", "R2", 0.9, spec["r_ohm_per_km"] * 0.9, spec["x_ohm_per_km"] * 0.9, spec["s_nom_mva"]),
            MSEdge("E5", "M1", "M3", 2.0, spec["r_ohm_per_km"] * 2.0, spec["x_ohm_per_km"] * 2.0, spec["s_nom_mva"]),
        ]
        closed, opened, metrics = extract_multi_root_radial_forest(nodes, edges, forced_open_edge_ids={"E2"})
        # nu = |E| - |V| + |V_roots| = 5 - 5 + 2 = 2 open switches!
        self.assertEqual(metrics["cyclomatic_number_nu"], 2)
        self.assertEqual(len(opened), 2)
        self.assertEqual(len(closed), 3)
        self.assertIn("E2", {e.edge_id for e in opened})

    def test_distflow_power_conservation_and_voltage_monotonicity(self) -> None:
        spec = STANDARD_MS_CABLE_IMPEDANCE["10kV_MS_T_240Al"]
        nodes = {
            "ROOT": MSNode("ROOT", "HS_MS_station", 10.0, 0.0, 0.0, is_slack_root=True),
            "N1": MSNode("N1", "MS_station", 10.0, 2.4, 0.8),
            "N2": MSNode("N2", "MS_LS_station", 10.0, 1.8, 0.6),
        }
        edges = [
            MSEdge("E_R_1", "ROOT", "N1", 2.0, spec["r_ohm_per_km"] * 2.0, spec["x_ohm_per_km"] * 2.0, spec["s_nom_mva"]),
            MSEdge("E_1_2", "N1", "N2", 1.5, spec["r_ohm_per_km"] * 1.5, spec["x_ohm_per_km"] * 1.5, spec["s_nom_mva"]),
        ]
        closed, opened, _ = extract_multi_root_radial_forest(nodes, edges)
        res = solve_radial_distflow(nodes, closed, opened)

        self.assertAlmostEqual(res.node_voltage_pu["ROOT"], 1.0, places=9)
        self.assertGreater(res.node_voltage_pu["ROOT"], res.node_voltage_pu["N1"])
        self.assertGreater(res.node_voltage_pu["N1"], res.node_voltage_pu["N2"])
        self.assertEqual(res.min_voltage_pu, res.node_voltage_pu["N2"])

        # Apparent root loading must strictly exceed lossless vector sum sqrt((4.2)^2 + (1.4)^2)
        lossless_mva = math.hypot(4.2, 1.4)
        self.assertGreater(res.root_loading_mva["ROOT"], lossless_mva)
        self.assertGreater(res.total_i2r_loss_kw, 0.0)

    def test_zwolle_reconfiguration_benchmark_invariants(self) -> None:
        bench = run_enexis_ms_reconfiguration_benchmark()
        b = bench["baseline_static"]
        o = bench["reconfigured_optimal"]
        self.assertEqual(b.open_switch_ids, ["E_TIE_4_5"])
        self.assertEqual(o.open_switch_ids, ["E_RING_2_3"])
        self.assertAlmostEqual(b.max_cable_loading_pct, 112.8, delta=0.1)
        self.assertAlmostEqual(o.max_cable_loading_pct, 67.5, delta=0.1)
        self.assertLess(o.total_i2r_loss_kw, b.total_i2r_loss_kw * 0.5)
        self.assertGreater(o.min_voltage_pu, b.min_voltage_pu)

    def test_process_co2_triangulation_edge_cases(self) -> None:
        # Pure natural gas with psi=0 should have 0 bias between corrected and naive
        zero_bias = triangulate_facility_electrification_mw(
            verified_co2_kg_yr=56_600_000.0,
            process_co2_fraction_psi=0.0,
            fuel_ef_kg_per_gj=NL_GAS_CO2_FACTOR_KG_PER_GJ,
            boiler_efficiency_eta=0.90,
            annual_operating_hours=8000.0,
            cop_process=1.0,
        )
        self.assertAlmostEqual(zero_bias["overestimation_bias_avoided_mw"], 0.0, places=6)
        self.assertAlmostEqual(zero_bias["e_fuel_gj_corrected"], 1_000_000.0, places=3)

        # SDE++ floor overrides lower thermal estimate
        sde_floor = triangulate_facility_electrification_mw(
            verified_co2_kg_yr=10_000_000.0,
            process_co2_fraction_psi=0.10,
            sde_eboiler_plus_hp_mw=45.0,
        )
        self.assertEqual(sde_floor["delta_p_elec_mw_corrected"], 45.0)

    def test_cli_json_commands(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = enexis_cli.main(["--summary", "--json"])
        self.assertEqual(rc, 0)
        summary = json.loads(buf.getvalue())
        self.assertEqual(summary["station_records"], 119)
        self.assertEqual(summary["industrial_clusters"], 20)
        self.assertAlmostEqual(summary["deficit_2026_afname_mw"], 1252.6, places=1)

        buf_st = io.StringIO()
        with redirect_stdout(buf_st):
            enexis_cli.main(["--station", "ZLH", "--json"])
        st_matches = json.loads(buf_st.getvalue())
        self.assertEqual(len(st_matches), 1)
        self.assertEqual(st_matches[0]["station_name"], "Zwolle Hessenweg")

        buf_df = io.StringIO()
        with redirect_stdout(buf_df):
            enexis_cli.main(["--distflow", "--json"])
        df_out = json.loads(buf_df.getvalue())
        self.assertEqual(df_out["reconfigured_optimal"]["open_switch_ids"], ["E_RING_2_3"])

    def test_20kv_vs_10kv_nominal_voltage_scaling_law(self) -> None:
        spec10 = STANDARD_MS_CABLE_IMPEDANCE["10kV_MS_T_240Al"]
        spec20 = STANDARD_MS_CABLE_IMPEDANCE["20kV_MS_T_240Al"]
        nodes_10 = {
            "R": MSNode("R", "HS_MS_station", 10.0, 0.0, 0.0, is_slack_root=True),
            "L": MSNode("L", "MS_station", 10.0, 5.0, 1.5),
        }
        nodes_20 = {
            "R": MSNode("R", "HS_MS_station", 20.0, 0.0, 0.0, is_slack_root=True),
            "L": MSNode("L", "MS_station", 20.0, 5.0, 1.5),
        }
        e10 = [MSEdge("E1", "R", "L", 4.0, spec10["r_ohm_per_km"] * 4.0, spec10["x_ohm_per_km"] * 4.0, spec10["s_nom_mva"])]
        e20 = [MSEdge("E1", "R", "L", 4.0, spec20["r_ohm_per_km"] * 4.0, spec20["x_ohm_per_km"] * 4.0, spec20["s_nom_mva"])]
        res10 = solve_radial_distflow(nodes_10, e10, [])
        res20 = solve_radial_distflow(nodes_20, e20, [])
        # Doubling V_nom cuts I^2*R loss by ~75% (>73% exact with voltage recovery)
        self.assertLess(res20.total_i2r_loss_kw / res10.total_i2r_loss_kw, 0.26)
        self.assertGreater(res20.min_voltage_pu, res10.min_voltage_pu)

    def test_reconfiguration_guardrails_and_electrolyzer_cop(self) -> None:
        zlh = MSNode("ZLH", "HS_MS_station", 10.0, 0.0, 0.0, 209255.7, 505126.7, True)
        zlf = MSNode("ZLF", "HS_MS_station", 10.0, 0.0, 0.0, 200961.3, 504055.0, True)
        blocked = evaluate_reconfiguration_guardrails(
            zlh, zlf, transferred_load_mva=3.6, routed_ring_km=7.30, target_tso_pocket_utilization_pct=128.7
        )
        self.assertFalse(blocked.is_cleared_for_live_close)
        self.assertTrue(blocked.tso_pocket_overload_blocked)
        self.assertTrue(blocked.requires_ansi25_or_sop)
        self.assertGreater(blocked.euclidean_root_chord_km, 8.3)

        cleared = evaluate_reconfiguration_guardrails(
            zlh,
            zlf,
            transferred_load_mva=3.6,
            routed_ring_km=11.04,
            target_tso_pocket_utilization_pct=84.0,
            phase_angle_diff_deg=4.2,
            has_sic_sop_converter=True,
        )
        self.assertTrue(cleared.is_cleared_for_live_close)

        # Sub-unity electrolyzer efficiency (eta = 0.68) must draw >1.4x thermal equiv MW
        h2 = triangulate_facility_electrification_mw(
            verified_co2_kg_yr=56_600_000.0, boiler_efficiency_eta=0.90, annual_operating_hours=8000.0, cop_process=0.68
        )
        self.assertAlmostEqual(h2["delta_p_elec_mw_corrected"], h2["p_th_mw_corrected"] / 0.68, places=5)

    def test_iec60076_dunkelflaute_aging_and_cluster_audit(self) -> None:
        unmit = simulate_iec60076_dunkelflaute_aging(bivalent_hybrid_gas_cutover=False)
        hyb = simulate_iec60076_dunkelflaute_aging(bivalent_hybrid_gas_cutover=True)
        self.assertGreater(unmit.peak_hotspot_c, 140.0)
        self.assertGreater(unmit.hours_above_140c_bubble_limit, 5.0)
        self.assertLess(hyb.peak_hotspot_c, 85.0)
        self.assertEqual(hyb.hours_above_140c_bubble_limit, 0.0)

        clusters = enexis_cli.load_clusters()
        ca = audit_industrial_clusters_triangulation(clusters)
        self.assertEqual(ca["total_electrification_add_mw"], 9640.0)
        self.assertEqual(ca["enexis_ms_primary_total_mw"], 880.0)
        self.assertEqual(ca["pure_enexis_ms_add_mw"], 785.0)
        self.assertEqual(ca["rendo_enclave_corridor_mw"], 95.0)
        self.assertGreater(ca["process_co2_and_ef_bias_avoided_mw"], 1500.0)
        self.assertEqual(ca["seasonal_agro_campaign_winter_uplift_mw"], 450.0)


if __name__ == "__main__":
    unittest.main()
