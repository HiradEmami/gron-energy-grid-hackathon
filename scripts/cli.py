"""
Command-Line Interface (`cli.py`) for the Enexis Grid Congestion Research Suite.

Examples:
  python -B scripts/cli.py --summary
  python -B scripts/cli.py --province Noord-Brabant
  python -B scripts/cli.py --station ZLH
  python -B scripts/cli.py --clusters --domain Enexis_MS_Primary
  python -B scripts/cli.py --distflow
  python -B scripts/cli.py --triangulate --co2-kg 220000000 --psi 0.26 --ef 74.0 --eta 0.85
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

sys.dont_write_bytecode = True

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"
DATA_DIR = ROOT_DIR / "data"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from enexis_graph_topology_pipeline import (  # noqa: E402
    NL_GAS_CO2_FACTOR_KG_PER_GJ,
    audit_industrial_clusters_triangulation,
    run_enexis_ms_reconfiguration_benchmark,
    simulate_iec60076_dunkelflaute_aging,
    triangulate_facility_electrification_mw,
)


def load_stations() -> List[Dict[str, str]]:
    with (DATA_DIR / "enexis_hs_ms_stations_ip2026_matrix.csv").open("r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_clusters() -> List[Dict[str, str]]:
    with (DATA_DIR / "enexis_grootverbruikers_industrial_clusters.csv").open("r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def compute_summary(stations: List[Dict[str, str]], clusters: List[Dict[str, str]]) -> Dict[str, Any]:
    by_province: Dict[str, Dict[str, Any]] = {}
    for row in stations:
        prov = row["province"]
        entry = by_province.setdefault(
            prov,
            {
                "station_records": 0,
                "deficit_2026_afname_mw": 0.0,
                "deficit_2035_afname_mw": 0.0,
                "flex_2026_mwh": 0,
            },
        )
        entry["station_records"] += 1
        if row["first_year_km_afname"] == "2026":
            entry["deficit_2026_afname_mw"] = round(
                entry["deficit_2026_afname_mw"] + float(row["deficit_1st_yr_km_afname_mw"]), 1
            )
        entry["deficit_2035_afname_mw"] = round(
            entry["deficit_2035_afname_mw"] + float(row["deficit_2035_km_afname_mw"]), 1
        )
        entry["flex_2026_mwh"] += int(row["flex_need_2026_afname_mwh"]) + int(row["flex_need_2026_opwek_mwh"])

    return {
        "station_records": len(stations),
        "industrial_clusters": len(clusters),
        "deficit_1st_yr_afname_mw": round(sum(float(r["deficit_1st_yr_km_afname_mw"]) for r in stations), 1),
        "deficit_2026_afname_mw": round(
            sum(float(r["deficit_1st_yr_km_afname_mw"]) for r in stations if r["first_year_km_afname"] == "2026"),
            1,
        ),
        "deficit_2035_afname_mw": round(sum(float(r["deficit_2035_km_afname_mw"]) for r in stations), 1),
        "deficit_2035_opwek_mw": round(sum(float(r["deficit_2035_km_opwek_mw"]) for r in stations), 1),
        "flex_2026_total_mwh": sum(
            int(r["flex_need_2026_afname_mwh"]) + int(r["flex_need_2026_opwek_mwh"]) for r in stations
        ),
        "clusters_existing_mw": round(sum(float(c["existing_load_mw_est"]) for c in clusters), 1),
        "clusters_electrification_add_mw": round(
            sum(float(c["electrification_add_mw_2030_2035"]) for c in clusters), 1
        ),
        "provinces": by_province,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="enexis-cli",
        description="Query Enexis HS/MS station bottlenecks, industrial clusters, AC DistFlow & CO2 triangulation.",
    )
    parser.add_argument("--summary", action="store_true", help="Print portfolio-wide Enexis IP 2026-2035 summary")
    parser.add_argument("--province", type=str, help="Filter stations & clusters by Enexis province name")
    parser.add_argument("--station", type=str, help="Search stations by name or code (e.g. ZLH, Eindhoven)")
    parser.add_argument("--clusters", action="store_true", help="List industrial clusters")
    parser.add_argument("--domain", type=str, help="Filter clusters by grid_operator_domain")
    parser.add_argument("--distflow", action="store_true", help="Run Zwolle 10 kV AC DistFlow reconfiguration benchmark")
    parser.add_argument("--dunkelflaute", action="store_true", help="Run IEC 60076-7 72h freezing Dunkelflaute aging ODE")
    parser.add_argument("--cluster-audit", action="store_true", help="Audit 20-cluster psi_proc, EF_fuel & RENDO split")
    parser.add_argument("--triangulate", action="store_true", help="Run process-CO2 electrification load triangulation")
    parser.add_argument("--co2-kg", type=float, default=220_000_000.0, help="Annual verified CO2 emissions (kg/yr)")
    parser.add_argument("--psi", type=float, default=0.26, help="Non-fuel process CO2 fraction psi in [0, 0.95]")
    parser.add_argument("--ef", type=float, default=NL_GAS_CO2_FACTOR_KG_PER_GJ, help="Fuel emission factor (kg CO2/GJ)")
    parser.add_argument("--eta", type=float, default=0.85, help="Thermal boiler efficiency (0-1)")
    parser.add_argument("--hours", type=float, default=8000.0, help="Annual operating hours")
    parser.add_argument("--cop", type=float, default=1.0, help="Target electric process COP")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON output")
    return parser


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    stations = load_stations()
    clusters = load_clusters()

    if args.distflow:
        bench = run_enexis_ms_reconfiguration_benchmark()
        b = bench["baseline_static"]
        o = bench["reconfigured_optimal"]
        payload = {
            "baseline_static": {
                "open_switch_ids": b.open_switch_ids,
                "max_cable_loading_pct": round(b.max_cable_loading_pct, 2),
                "total_i2r_loss_kw": round(b.total_i2r_loss_kw, 2),
                "min_voltage_pu": round(b.min_voltage_pu, 4),
            },
            "reconfigured_optimal": {
                "open_switch_ids": o.open_switch_ids,
                "max_cable_loading_pct": round(o.max_cable_loading_pct, 2),
                "total_i2r_loss_kw": round(o.total_i2r_loss_kw, 2),
                "min_voltage_pu": round(o.min_voltage_pu, 4),
            },
        }
        if args.json:
            print(json.dumps(payload, indent=2))
        else:
            print(
                f"Zwolle ZLH <-> ZLF 10 kV AC DistFlow Reconfiguration:\n"
                f"  Baseline ({','.join(b.open_switch_ids)}): {b.max_cable_loading_pct:.1f}% max loading | "
                f"{b.total_i2r_loss_kw:.1f} kW loss | V_min = {b.min_voltage_pu:.4f} p.u.\n"
                f"  Optimal  ({','.join(o.open_switch_ids)}): {o.max_cable_loading_pct:.1f}% max loading | "
                f"{o.total_i2r_loss_kw:.1f} kW loss | V_min = {o.min_voltage_pu:.4f} p.u."
            )
        return 0

    if args.dunkelflaute:
        unmit = simulate_iec60076_dunkelflaute_aging(bivalent_hybrid_gas_cutover=False)
        hyb = simulate_iec60076_dunkelflaute_aging(bivalent_hybrid_gas_cutover=True)
        payload = {"unmitigated": unmit.__dict__, "bivalent_hybrid": hyb.__dict__}
        if args.json:
            print(json.dumps(payload, indent=2))
        else:
            print(
                f"IEC 60076-7 72h Dunkelflaute (-10 C) LV Compactstation Transformer Aging:\n"
                f"  Unmitigated All-Electric : Peak Hot-Spot={unmit.peak_hotspot_c:.1f} C "
                f"({unmit.hours_above_140c_bubble_limit:.1f} h > 140 C) | {unmit.equivalent_aging_days_lost:.1f} days lost\n"
                f"  Bivalent Hybrid Cutover  : Peak Hot-Spot={hyb.peak_hotspot_c:.1f} C "
                f"({hyb.hours_above_140c_bubble_limit:.1f} h > 140 C) | {hyb.equivalent_aging_days_lost:.2f} days lost"
            )
        return 0

    if args.cluster_audit:
        res_ca = audit_industrial_clusters_triangulation(clusters)
        if args.json:
            print(json.dumps(res_ca, indent=2))
        else:
            print(
                f"20-Cluster Triangulation & Domain Audit:\n"
                f"  Total Addition (+9,640 MW) : +{res_ca['ehv_hs_gds_mixed_add_mw']} MW EHV/HS/GDS/Mixed + "
                f"+{res_ca['enexis_ms_primary_total_mw']} MW Enexis_MS_Primary "
                f"(+{res_ca['pure_enexis_ms_add_mw']} MW pure Enexis MS + +{res_ca['rendo_enclave_corridor_mw']} MW RENDO)\n"
                f"  Process-CO2 & EF Bias Avoided : -{res_ca['process_co2_and_ef_bias_avoided_mw']} MW\n"
                f"  Seasonal 3,200h Agro Uplift   : +{res_ca['seasonal_agro_campaign_winter_uplift_mw']} MW winter peak"
            )
        return 0

    if args.triangulate:
        res = triangulate_facility_electrification_mw(
            verified_co2_kg_yr=args.co2_kg,
            process_co2_fraction_psi=args.psi,
            fuel_ef_kg_per_gj=args.ef,
            boiler_efficiency_eta=args.eta,
            annual_operating_hours=args.hours,
            cop_process=args.cop,
        )
        rounded = {k: round(v, 2) for k, v in res.items()}
        if args.json:
            print(json.dumps(rounded, indent=2))
        else:
            print(
                f"Process-CO2 Triangulation (CO2={args.co2_kg:,.0f} kg/yr, psi={args.psi}, EF={args.ef}):\n"
                f"  Corrected Peak Addition : {rounded['delta_p_elec_mw_corrected']:.2f} MW_e\n"
                f"  Naive Uncorrected Est.  : {rounded['delta_p_elec_mw_naive']:.2f} MW_e\n"
                f"  Bias Avoided            : {rounded['overestimation_bias_avoided_mw']:.2f} MW_e"
            )
        return 0

    if args.station:
        q = args.station.strip().lower()
        matches = [
            r
            for r in stations
            if q in r["station_name"].lower()
            or q in r["bottleneck_id_afname"].lower()
            or q in r["bottleneck_id_opwek"].lower()
        ]
        if args.json:
            print(json.dumps(matches, indent=2, ensure_ascii=False))
        else:
            print(f"Matched {len(matches)} station record(s) for '{args.station}':")
            for r in matches:
                print(
                    f"  - [{r['bottleneck_id_afname'][:-2]}] {r['station_name']} ({r['province']}, {r['voltage_kv']}): "
                    f"1st-yr Afname={r['deficit_1st_yr_km_afname_mw']} MW ({r['first_year_km_afname']}), "
                    f"2035 Afname={r['deficit_2035_km_afname_mw']} MW, "
                    f"Enexis={r['enexis_scarcity_afname']}, TenneT={r['tennet_scarcity_afname']}"
                )
        return 0

    if args.clusters or args.domain:
        sub = clusters
        if args.province:
            sub = [c for c in sub if c["province"].lower() == args.province.strip().lower()]
        if args.domain:
            sub = [c for c in sub if c["grid_operator_domain"].lower() == args.domain.strip().lower()]
        if args.json:
            print(json.dumps(sub, indent=2, ensure_ascii=False))
        else:
            print(f"Industrial Clusters ({len(sub)}):")
            for c in sub:
                print(
                    f"  - {c['cluster_or_park_name']} ({c['province']} | {c['grid_operator_domain']}): "
                    f"Existing ~{c['existing_load_mw_est']} MW ({c['est_existing_load_mw_range']}), "
                    f"+{c['electrification_add_mw_2030_2035']} MW (2030-2035)"
                )
        return 0

    if args.province:
        prov_q = args.province.strip().lower()
        st_sub = [r for r in stations if r["province"].lower() == prov_q]
        cl_sub = [c for c in clusters if c["province"].lower() == prov_q]
        payload = compute_summary(st_sub, cl_sub)
        if args.json:
            print(json.dumps(payload, indent=2, ensure_ascii=False))
        else:
            print(
                f"Province Summary — {args.province}: {payload['station_records']} station records | "
                f"2026 Afname Deficit={payload['deficit_2026_afname_mw']} MW | "
                f"2035 Afname Deficit={payload['deficit_2035_afname_mw']} MW | "
                f"2026 Flex={payload['flex_2026_total_mwh']:,} MWh | "
                f"{payload['industrial_clusters']} industrial clusters"
            )
        return 0

    summary = compute_summary(stations, clusters)
    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print(
            f"Enexis Grid Congestion Portfolio Summary (IP 2026-2035):\n"
            f"  HS/MS Station Records : {summary['station_records']} (across 5 Enexis provinces)\n"
            f"  2026 Afname Deficit   : {summary['deficit_2026_afname_mw']:,.1f} MW "
            f"(1st-yr total: {summary['deficit_1st_yr_afname_mw']:,.1f} MW -> 2035: {summary['deficit_2035_afname_mw']:,.1f} MW)\n"
            f"  2026 Flex Requirement : {summary['flex_2026_total_mwh']:,} MWh\n"
            f"  Industrial Clusters   : {summary['industrial_clusters']} "
            f"(~{summary['clusters_existing_mw']:,.0f} MW existing | +{summary['clusters_electrification_add_mw']:,.0f} MW 2030-2035)"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
