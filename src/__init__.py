"""
Enexis Netbeheer Distribution Grid Congestion Research Package (`v2.2.0`).

Provides multi-voltage spatial graph reconstruction in EPSG:28992, multi-root radial
spanning forest extraction, exact per-tree nominal-voltage Farivar & Low AC DistFlow
switch reconfiguration + TSO/ANSI-25 guardrails, IEC 60076-7 Dunkelflaute aging ODE
simulation, and process-CO2-corrected industrial electrification triangulation.
"""

from __future__ import annotations

from .enexis_graph_topology_pipeline import (
    CRS_RD_NEW,
    NL_GAS_CO2_FACTOR_KG_PER_GJ,
    NL_GAS_LHV_GJ_PER_NM3,
    STANDARD_MS_CABLE_IMPEDANCE,
    DunkelflauteThermalResult,
    EnexisGraphConfig,
    MSEdge,
    MSNode,
    RadialDistFlowResult,
    ReconfigurationGuardrailResult,
    SpatialGridIndex2D,
    audit_industrial_clusters_triangulation,
    evaluate_reconfiguration_guardrails,
    extract_multi_root_radial_forest,
    run_enexis_ms_reconfiguration_benchmark,
    simulate_iec60076_dunkelflaute_aging,
    solve_radial_distflow,
    triangulate_facility_electrification_mw,
    triangulate_grootverbruiker_load,
)

__version__ = "2.2.0"

__all__ = [
    "__version__",
    "CRS_RD_NEW",
    "NL_GAS_CO2_FACTOR_KG_PER_GJ",
    "NL_GAS_LHV_GJ_PER_NM3",
    "STANDARD_MS_CABLE_IMPEDANCE",
    "DunkelflauteThermalResult",
    "EnexisGraphConfig",
    "MSEdge",
    "MSNode",
    "RadialDistFlowResult",
    "ReconfigurationGuardrailResult",
    "SpatialGridIndex2D",
    "audit_industrial_clusters_triangulation",
    "evaluate_reconfiguration_guardrails",
    "extract_multi_root_radial_forest",
    "run_enexis_ms_reconfiguration_benchmark",
    "simulate_iec60076_dunkelflaute_aging",
    "solve_radial_distflow",
    "triangulate_facility_electrification_mw",
    "triangulate_grootverbruiker_load",
]
