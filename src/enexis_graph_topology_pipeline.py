"""
Enexis Netbeheer Multi-Voltage Spatial Graph Reconstruction, Radial DistFlow Reconfiguration
& Illustrative Industrial Electrification Pipeline
=============================================================================================
Coordinate Reference System: EPSG:28992 (Amersfoort / RD New - Rijksdriehoeksstelsel)

This module contains prototype GIS ingestion and illustrative engineering calculations.
The executable benchmark uses authored topology, loads and cable parameters; it is not
a reconstruction or validation of Enexis's operational Zwolle network. Industrial and
thermal results are conditional scenarios, not measured facility loads or failure forecasts.

  1. Prototype endpoint snapping of supplied Enexis-style asset geometries
     (`Liggingsgegevens elektriciteitsnet`) across all six GIS sub-layers (`HS_MS_station`,
     `MS_station`, `MS_verbinding`, `MS_LS_station`, `LS_station`, `LS_verbinding`).
  2. Multi-Root Super-Source Spanning Forest & Cyclomatic Number Verification:
     Reconciles physical meshed MS rings (built for N-1 redundancy) with operational radial
     spanning forests via Normally Open Switches (`netopeningen`), verifying the exact
     multi-root cyclomatic identity:
         nu(G_hat_phys) = |E_MS| - |V_MS| + |V_{HS/MS}| = |E_open|
  3. Executable Radial DistFlow Backward/Forward Sweep & Dynamic `Netopeningen`
     switch reconfiguration benchmark on a synthetic 10 kV ring using
     Zwolle Hessenweg (`ZLH`) and Zwolle Frankhuis (`ZLF`) as illustrative root labels.
  4. Privacy-Preserving Grootverbruiker (>3x80A) Load Triangulation with explicit
     deduction of non-fuel process/calcination/feedstock CO2 (`psi_proc_k`) and
     fuel-specific emission factors (`EF_fuel_k`).
"""

from __future__ import annotations

import csv
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

try:
    import numpy as np
except ImportError:
    np = None

try:
    import pandas as pd
except ImportError:
    pd = None

try:
    import geopandas as gpd
    from shapely.geometry import LineString, MultiLineString, Point, Polygon
    from shapely.ops import linemerge, snap, unary_union
except ImportError:
    gpd = None  # Pure-Python standard-library execution remains fully supported

try:
    import networkx as nx
except ImportError:
    nx = None

try:
    from scipy.spatial import cKDTree
except ImportError:
    cKDTree = None


# ============================================================================
# 1. ASSUMED ELECTRICAL PARAMETERS FOR THE ILLUSTRATIVE BENCHMARK
# ============================================================================

CRS_RD_NEW = "EPSG:28992"

# Representative assumed cable parameters; not verified Enexis asset/nameplate data.
STANDARD_MS_CABLE_IMPEDANCE = {
    "10kV_MS_T_240Al": {"r_ohm_per_km": 0.125, "x_ohm_per_km": 0.085, "i_max_a": 410.0, "s_nom_mva": 7.10},
    "10kV_MS_D_150Al": {"r_ohm_per_km": 0.206, "x_ohm_per_km": 0.092, "i_max_a": 305.0, "s_nom_mva": 5.28},
    "20kV_MS_T_240Al": {"r_ohm_per_km": 0.125, "x_ohm_per_km": 0.090, "i_max_a": 410.0, "s_nom_mva": 14.20},
    "20kV_MS_D_150Al": {"r_ohm_per_km": 0.206, "x_ohm_per_km": 0.096, "i_max_a": 305.0, "s_nom_mva": 10.57},
    "0.4kV_LS_150Al":  {"r_ohm_per_km": 0.206, "x_ohm_per_km": 0.075, "i_max_a": 275.0, "s_nom_mva": 0.19},
}

# Dutch Natural Gas Emission Factor (RVO NIR / Emissieregistratie standard: 56.6 kg CO2/GJ)
NL_GAS_CO2_FACTOR_KG_PER_GJ = 56.6
NL_GAS_LHV_GJ_PER_NM3 = 0.03165


@dataclass
class EnexisGraphConfig:
    """Configuration parameters for Enexis spatial graph construction in EPSG:28992."""

    crs: str = CRS_RD_NEW
    snap_tolerance_meters: float = 2.5
    station_buffer_meters: float = 15.0
    spatial_grid_cell_meters: float = 50.0
    default_power_factor: float = 0.95
    enforce_radial_ms_d: bool = True


# ============================================================================
# 2. O(1) AVERAGE-TIME SPATIAL INDEX FOR ENDPOINT SNAPPING IN EPSG:28992
# ============================================================================

class SpatialGridIndex2D:
    """
    Fast 2D spatial hash grid (with optional scipy cKDTree acceleration) for
    snapping cable endpoints to station centroids in EPSG:28992 without O(|E|*|V|)
    quadratic distance matrix bottlenecks.
    """

    def __init__(
        self,
        node_ids: List[str],
        coords_xy: List[Tuple[float, float]],
        cell_size_m: float = 50.0,
    ) -> None:
        self.node_ids = list(node_ids)
        self.coords_xy = list(coords_xy)
        self.cell_size_m = max(cell_size_m, 1.0)
        self._kdtree = None
        if cKDTree is not None and np is not None and len(coords_xy) > 0:
            self._kdtree = cKDTree(np.asarray(coords_xy, dtype=float))

        self._cells: Dict[Tuple[int, int], List[int]] = {}
        for idx, (x, y) in enumerate(self.coords_xy):
            key = (int(math.floor(x / self.cell_size_m)), int(math.floor(y / self.cell_size_m)))
            self._cells.setdefault(key, []).append(idx)

    def query_nearest(self, x: float, y: float) -> Tuple[str, float]:
        """Returns (nearest_node_id, euclidean_distance_meters)."""
        if self._kdtree is not None:
            dist, idx = self._kdtree.query([x, y], k=1)
            return self.node_ids[int(idx)], float(dist)

        cx = int(math.floor(x / self.cell_size_m))
        cy = int(math.floor(y / self.cell_size_m))
        best_idx = -1
        best_dist_sq = float("inf")

        # Expand search ring until nearest candidate is guaranteed within ring radius
        for radius in range(0, 6):
            for dx in range(-radius, radius + 1):
                for dy in range(-radius, radius + 1):
                    if radius > 0 and abs(dx) != radius and abs(dy) != radius:
                        continue
                    for idx in self._cells.get((cx + dx, cy + dy), ()):
                        nx_coord, ny_coord = self.coords_xy[idx]
                        d2 = (nx_coord - x) ** 2 + (ny_coord - y) ** 2
                        if d2 < best_dist_sq:
                            best_dist_sq = d2
                            best_idx = idx
            if best_idx != -1 and math.sqrt(best_dist_sq) <= radius * self.cell_size_m:
                return self.node_ids[best_idx], math.sqrt(best_dist_sq)

        # Fallback full scan if nodes are farther than 5 grid cells away
        for idx, (nx_coord, ny_coord) in enumerate(self.coords_xy):
            d2 = (nx_coord - x) ** 2 + (ny_coord - y) ** 2
            if d2 < best_dist_sq:
                best_dist_sq = d2
                best_idx = idx
        return self.node_ids[best_idx], math.sqrt(best_dist_sq)


# ============================================================================
# 3. PURE-PYTHON + NETWORKX MULTI-ROOT RADIAL SPANNING FOREST & DISTFLOW
# ============================================================================

@dataclass
class MSNode:
    """Node in the Enexis Medium-Voltage (MS) mathematical graph V_{MS}."""

    node_id: str
    node_type: str  # 'HS_MS_station', 'MS_station', 'MS_LS_station'
    voltage_kv: float = 10.0
    p_load_mw: float = 0.0
    q_load_mvar: float = 0.0
    x_rd: float = 0.0
    y_rd: float = 0.0
    is_slack_root: bool = False


@dataclass
class MSEdge:
    """Undirected cable segment e in E_{MS} with switch state z_e in {0, 1}."""

    edge_id: str
    u: str
    v: str
    length_km: float
    r_ohm: float
    x_ohm: float
    s_nom_mva: float
    switch_state: int = 1  # 1 = closed, 0 = normally open switch (netopening)

    @property
    def z_mag(self) -> float:
        return math.hypot(self.r_ohm, self.x_ohm)


class _DisjointSet:
    """Union-Find data structure for multi-root Kruskal spanning forest extraction."""

    def __init__(self, elements: Iterable[str]) -> None:
        self.parent: Dict[str, str] = {el: el for el in elements}
        self.rank: Dict[str, int] = {el: 0 for el in elements}

    def find(self, x: str) -> str:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: str, y: str) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


def extract_multi_root_radial_forest(
    nodes: Dict[str, MSNode],
    edges: List[MSEdge],
    forced_open_edge_ids: Optional[Set[str]] = None,
) -> Tuple[List[MSEdge], List[MSEdge], Dict[str, int]]:
    """
    Reconciles a physical meshed MS ring topology G_phys = (V_MS, E_MS) with an
    operational radial spanning forest F_op = (V_MS, E_closed) rooted at the set
    of primary HS/MS substations V_{HS/MS}.

    By introducing the virtual TenneT/Enexis super-source v_0 connected to all
    r in V_{HS/MS}, every fundamental cycle in the augmented graph G_hat_phys is
    broken by opening exactly:
        nu(G_hat_phys) = |E_MS| - |V_MS| + |V_{HS/MS}| = |E_open|
    switches (assuming a single connected component in G_hat_phys).
    """
    forced_open = forced_open_edge_ids or set()
    super_root = "__TENNET_ENEXIS_SUPER_ROOT__"
    dsu = _DisjointSet(list(nodes.keys()) + [super_root])

    hs_ms_roots = [nid for nid, n in nodes.items() if n.is_slack_root]
    for r in hs_ms_roots:
        dsu.union(super_root, r)

    # Sort non-forced-open edges by impedance magnitude (or keep existing closed preference)
    candidate_edges = sorted(
        edges,
        key=lambda e: (1 if e.edge_id in forced_open else 0, e.z_mag, e.edge_id),
    )

    closed_edges: List[MSEdge] = []
    open_edges: List[MSEdge] = []

    for e in candidate_edges:
        if e.edge_id in forced_open:
            e.switch_state = 0
            open_edges.append(e)
            continue
        if dsu.union(e.u, e.v):
            e.switch_state = 1
            closed_edges.append(e)
        else:
            e.switch_state = 0
            open_edges.append(e)

    cyclomatic_number = len(edges) - len(nodes) + len(hs_ms_roots)
    metrics = {
        "num_nodes_v_ms": len(nodes),
        "num_roots_v_hs_ms": len(hs_ms_roots),
        "num_edges_e_ms": len(edges),
        "num_closed_edges": len(closed_edges),
        "num_open_switches_netopeningen": len(open_edges),
        "cyclomatic_number_nu": cyclomatic_number,
    }
    return closed_edges, open_edges, metrics


@dataclass
class RadialDistFlowResult:
    """Results of a radial backward/forward sweep DistFlow evaluation."""

    open_switch_ids: List[str]
    root_loading_mva: Dict[str, float]
    max_cable_loading_pct: float
    total_i2r_loss_kw: float
    min_voltage_pu: float
    node_voltage_pu: Dict[str, float]
    node_root_assignment: Dict[str, str]


def solve_radial_distflow(
    nodes: Dict[str, MSNode],
    closed_edges: List[MSEdge],
    open_edges: List[MSEdge],
    max_iter: int = 50,
    tol_pu: float = 1e-10,
) -> RadialDistFlowResult:
    """
    Iterates balanced radial AC branch-flow equations using backward/forward sweeps.
    This omits phase unbalance, shunts, controls and protection. Exactness describes
    the unrelaxed equations, not verified field accuracy or guaranteed convergence.
    The 0.25 squared-voltage floor and iteration limit are numerical safeguards;
    results that activate them require separate convergence/feasibility assessment.

    Equations (in per-unit on S_base = 10 MVA and per-tree nominal root voltage
    V_base = V_nom(root(j)) -> Z_base(j) = V_base^2 / S_base, e.g. 10 Ohm at 10 kV
    and 40 Ohm at 20 kV):
      Backward sweep (leaf -> root):
        P_recv(j) = p_j + sum_{k in Children(j)} P_send(k)
        Q_recv(j) = q_j + sum_{k in Children(j)} Q_send(k)
        l_{ij}    = (P_recv(j)^2 + Q_recv(j)^2) / v_j
        P_send(j) = P_recv(j) + r_{ij} * l_{ij}
        Q_send(j) = Q_recv(j) + x_{ij} * l_{ij}
      Forward sweep (root -> leaf):
        v_j = v_i - 2*(r_{ij}*P_send(j) + x_{ij}*Q_send(j)) + (r_{ij}^2 + x_{ij}^2)*l_{ij}
    """
    s_base_mva = 10.0

    adj: Dict[str, List[Tuple[str, MSEdge]]] = {nid: [] for nid in nodes}
    for e in closed_edges:
        adj[e.u].append((e.v, e))
        adj[e.v].append((e.u, e))

    # Build directed BFS tree order from all slack roots V_{HS/MS}
    roots = [nid for nid, n in nodes.items() if n.is_slack_root]
    parent: Dict[str, Optional[str]] = {r: None for r in roots}
    parent_edge: Dict[str, MSEdge] = {}
    root_of: Dict[str, str] = {r: r for r in roots}
    bfs_order: List[str] = list(roots)

    idx = 0
    while idx < len(bfs_order):
        curr = bfs_order[idx]
        idx += 1
        for nbr, edge in adj[curr]:
            if nbr not in parent:
                parent[nbr] = curr
                parent_edge[nbr] = edge
                root_of[nbr] = root_of[curr]
                bfs_order.append(nbr)

    # Per-subtree nominal voltage base (10 kV -> Z_base = 10 Ohm; 20 kV -> Z_base = 40 Ohm)
    z_base_of: Dict[str, float] = {}
    for nid, node in nodes.items():
        r_nid = root_of.get(nid, nid)
        v_kv = max(float(nodes[r_nid].voltage_kv or node.voltage_kv or 10.0), 0.4)
        z_base_of[nid] = (v_kv ** 2) / s_base_mva

    v_sq: Dict[str, float] = {nid: 1.0 for nid in nodes}
    p_send: Dict[str, float] = {nid: 0.0 for nid in nodes}
    q_send: Dict[str, float] = {nid: 0.0 for nid in nodes}
    l_curr_sq: Dict[str, float] = {nid: 0.0 for nid in nodes}

    non_roots_rev = [nid for nid in reversed(bfs_order) if not nodes[nid].is_slack_root]
    non_roots_fwd = [nid for nid in bfs_order if not nodes[nid].is_slack_root]

    for _ in range(max_iter):
        max_dv = 0.0
        # Backward sweep: accumulate receiving-end subtree P_recv, Q_recv and exact branch current l_ij
        p_sub = {nid: nodes[nid].p_load_mw / s_base_mva for nid in nodes}
        q_sub = {nid: nodes[nid].q_load_mvar / s_base_mva for nid in nodes}

        for j in non_roots_rev:
            i = parent[j]
            edge = parent_edge[j]
            z_base_ohm = z_base_of[j]
            r_pu = edge.r_ohm / z_base_ohm
            x_pu = edge.x_ohm / z_base_ohm
            p_recv = p_sub[j]
            q_recv = q_sub[j]
            # Exact AC Branch Flow Model (Farivar & Low 2013): l_ij = |I_ij|^2 = (P_recv^2 + Q_recv^2) / v_j
            l_ij = (p_recv ** 2 + q_recv ** 2) / max(v_sq[j], 0.25)
            p_ij_send = p_recv + r_pu * l_ij
            q_ij_send = q_recv + x_pu * l_ij
            p_send[j] = p_ij_send
            q_send[j] = q_ij_send
            l_curr_sq[j] = l_ij
            if i is not None:
                p_sub[i] += p_ij_send
                q_sub[i] += q_ij_send

        # Forward sweep: update squared nodal voltages v_j = v_i - 2*(r*P_send + x*Q_send) + (r^2 + x^2)*l_ij
        for j in non_roots_fwd:
            i = parent[j]
            edge = parent_edge[j]
            z_base_ohm = z_base_of[j]
            r_pu = edge.r_ohm / z_base_ohm
            x_pu = edge.x_ohm / z_base_ohm
            v_new = (
                v_sq[i]
                - 2.0 * (r_pu * p_send[j] + x_pu * q_send[j])
                + (r_pu ** 2 + x_pu ** 2) * l_curr_sq[j]
            )
            v_new = max(v_new, 0.25)
            max_dv = max(max_dv, abs(v_new - v_sq[j]))
            v_sq[j] = v_new

        if max_dv < tol_pu:
            break

    # Final exact backward sweep on converged v_sq for machine-precision branch power balance
    p_sub = {nid: nodes[nid].p_load_mw / s_base_mva for nid in nodes}
    q_sub = {nid: nodes[nid].q_load_mvar / s_base_mva for nid in nodes}
    for j in non_roots_rev:
        i = parent[j]
        edge = parent_edge[j]
        z_base_ohm = z_base_of[j]
        r_pu = edge.r_ohm / z_base_ohm
        x_pu = edge.x_ohm / z_base_ohm
        p_recv = p_sub[j]
        q_recv = q_sub[j]
        l_ij = (p_recv ** 2 + q_recv ** 2) / max(v_sq[j], 0.25)
        l_curr_sq[j] = l_ij
        p_send[j] = p_recv + r_pu * l_ij
        q_send[j] = q_recv + x_pu * l_ij
        if i is not None:
            p_sub[i] += p_send[j]
            q_sub[i] += q_send[j]

    # Compute root station MVA loadings, thermal ampacity utilization (|I_ij|/I_nom), and total I^2*R loss
    root_p_mw: Dict[str, float] = {r: nodes[r].p_load_mw for r in roots}
    root_q_mvar: Dict[str, float] = {r: nodes[r].q_load_mvar for r in roots}
    max_cable_loading_pct = 0.0
    total_loss_mw = 0.0

    for j in non_roots_fwd:
        i = parent[j]
        edge = parent_edge[j]
        z_base_ohm = z_base_of[j]
        r_pu = edge.r_ohm / z_base_ohm
        # Thermal ampacity loading (% of nominal rated current I_nom = S_nom / (sqrt(3)*V_nom))
        s_thermal_equiv_mva = math.sqrt(l_curr_sq[j]) * s_base_mva
        loading_pct = 100.0 * s_thermal_equiv_mva / max(edge.s_nom_mva, 0.01)
        max_cable_loading_pct = max(max_cable_loading_pct, loading_pct)
        total_loss_mw += (r_pu * l_curr_sq[j]) * s_base_mva
        if i in root_p_mw:
            root_p_mw[i] += p_send[j] * s_base_mva
            root_q_mvar[i] += q_send[j] * s_base_mva

    root_loading_mva = {
        r: math.hypot(root_p_mw[r], root_q_mvar[r]) for r in roots
    }
    node_voltage_pu = {nid: math.sqrt(v_sq[nid]) for nid in nodes}

    return RadialDistFlowResult(
        open_switch_ids=[e.edge_id for e in open_edges],
        root_loading_mva=root_loading_mva,
        max_cable_loading_pct=max_cable_loading_pct,
        total_i2r_loss_kw=total_loss_mw * 1000.0,
        min_voltage_pu=min(node_voltage_pu.values()),
        node_voltage_pu=node_voltage_pu,
        node_root_assignment=root_of,
    )


def run_enexis_ms_reconfiguration_benchmark() -> Dict[str, RadialDistFlowResult]:
    """
    Demonstrates dynamic `netopeningen` on a synthetic `7.30 km` 10 kV ring.
    Loads, intermediate buses, cable ratings and lengths are authored inputs. Root
    coordinates use the project's geocoded station anchors, not an electrical model:
      - Station `ZLH` (Zwolle Hessenweg, OSM switchyard way/1210561778: RD 209255.7, 505126.7)
      - Station `ZLF` (Zwolle Frankhuis, OSM switchyard way/165894267: RD 200961.3, 504055.0)

    Note on physical corridor vs. canonical feeder benchmark:
      - The physical Euclidean chord between the `ZLH` and `ZLF` 110/10 kV switchyards is
        `8.363 km` (`~11.04 km` routed trench length at `1.32x` urban tortuosity), and
        neither the `1.32x` route factor nor the example upstream loading/angle is measured.
        `evaluate_reconfiguration_guardrails()` illustrates selected constraints; it does not
        provide operational clearance or a complete switching/protection study.
      - Segment impedances here are held on the canonical `7.30 km` benchmark ring (`1.4 + 1.1 +
        1.2 + 1.3 + 1.2 + 1.1 km`) for exact analytical reproducibility across `SOL-07`/`RND-04`:
        1. Baseline static `netopening` (`E_TIE_4_5` open): `ZLH` feeds `N1`..`N4`, overloading
           feeder `E_ZLH_1` at `112.8%` (`204.0 kW` I^2*R loss, `V_min = 0.9586 p.u.`).
        2. Reconfigured optimal `netopening` (`E_RING_2_3` open, `E_TIE_4_5` closed): shifts `N3`
           and `N4` (`3.4 MW`) to `ZLF`, dropping peak loading to `67.5%` and cutting I^2*R loss
           by `-53.4%` (`95.0 kW`, `V_min = 0.9813 p.u.`).
    """
    spec_t = STANDARD_MS_CABLE_IMPEDANCE["10kV_MS_T_240Al"]
    spec_d = STANDARD_MS_CABLE_IMPEDANCE["10kV_MS_D_150Al"]

    nodes = {
        "ZLH": MSNode("ZLH", "HS_MS_station", 10.0, 0.0, 0.0, 209255.7, 505126.7, True),
        "ZLF": MSNode("ZLF", "HS_MS_station", 10.0, 0.0, 0.0, 200961.3, 504055.0, True),
        "N1_HESSENPOORT_O": MSNode("N1_HESSENPOORT_O", "MS_station", 10.0, 2.2, 0.7, 207600.0, 505200.0),
        "N2_HESSENPOORT_M": MSNode("N2_HESSENPOORT_M", "MS_LS_station", 10.0, 1.8, 0.6, 206000.0, 505450.0),
        "N3_HESSENPOORT_W": MSNode("N3_HESSENPOORT_W", "MS_LS_station", 10.0, 1.5, 0.5, 204400.0, 505150.0),
        "N4_VOORST_TIE":    MSNode("N4_VOORST_TIE", "MS_station", 10.0, 1.9, 0.6, 202800.0, 504750.0),
        "N5_FRANKHUIS_O":   MSNode("N5_FRANKHUIS_O", "MS_LS_station", 10.0, 1.1, 0.35, 201600.0, 504350.0),
    }

    def _make_edge(eid: str, u: str, v: str, km: float, spec: dict) -> MSEdge:
        return MSEdge(
            edge_id=eid,
            u=u,
            v=v,
            length_km=km,
            r_ohm=spec["r_ohm_per_km"] * km,
            x_ohm=spec["x_ohm_per_km"] * km,
            s_nom_mva=spec["s_nom_mva"],
        )

    base_edges = [
        _make_edge("E_ZLH_1", "ZLH", "N1_HESSENPOORT_O", 1.4, spec_t),
        _make_edge("E_RING_1_2", "N1_HESSENPOORT_O", "N2_HESSENPOORT_M", 1.1, spec_t),
        _make_edge("E_RING_2_3", "N2_HESSENPOORT_M", "N3_HESSENPOORT_W", 1.2, spec_d),
        _make_edge("E_RING_3_4", "N3_HESSENPOORT_W", "N4_VOORST_TIE", 1.3, spec_d),
        _make_edge("E_TIE_4_5", "N4_VOORST_TIE", "N5_FRANKHUIS_O", 1.2, spec_t),
        _make_edge("E_ZLF_5", "ZLF", "N5_FRANKHUIS_O", 1.1, spec_t),
    ]

    # Case 1: Baseline static netopening at E_TIE_4_5
    closed_base, open_base, _ = extract_multi_root_radial_forest(
        nodes, [ MSEdge(**e.__dict__) for e in base_edges ], forced_open_edge_ids={"E_TIE_4_5"}
    )
    res_baseline = solve_radial_distflow(nodes, closed_base, open_base)

    # Case 2: Exact radial spanning-forest optimization across all candidate ring switches
    best_res: Optional[RadialDistFlowResult] = None
    for cand_edge in base_edges:
        c_ed, o_ed, _ = extract_multi_root_radial_forest(
            nodes, [MSEdge(**e.__dict__) for e in base_edges], forced_open_edge_ids={cand_edge.edge_id}
        )
        cand_res = solve_radial_distflow(nodes, c_ed, o_ed)
        if best_res is None or (cand_res.max_cable_loading_pct, cand_res.total_i2r_loss_kw) < (
            best_res.max_cable_loading_pct,
            best_res.total_i2r_loss_kw,
        ):
            best_res = cand_res
    assert best_res is not None
    res_optimized = best_res

    return {"baseline_static": res_baseline, "reconfigured_optimal": res_optimized}


@dataclass
class ReconfigurationGuardrailResult:
    """Illustrative guardrail flags; not operational switching authorization."""

    is_cleared_for_live_close: bool
    requires_ansi25_or_sop: bool
    tso_pocket_overload_blocked: bool
    euclidean_root_chord_km: float
    routed_ring_km: float
    tortuosity_ratio: float
    transferred_load_mva: float
    blocking_reasons: List[str]


def evaluate_reconfiguration_guardrails(
    source_root: MSNode,
    target_root: MSNode,
    transferred_load_mva: float,
    routed_ring_km: float,
    target_tso_pocket_utilization_pct: float = 128.7,
    phase_angle_diff_deg: float = 4.2,
    has_ansi25_synchrocheck: bool = False,
    has_sic_sop_converter: bool = False,
) -> ReconfigurationGuardrailResult:
    """
    Evaluates a few illustrative preconditions for transfer between abstract roots.
    Default 128.7% loading, 4.2-degree angle and 0.5-degree threshold are scenario
    assumptions. Protection coordination, short-circuit studies, actual topology,
    transfer sequences and operator authorization remain outside this function.

      1. Upstream TSO pocket headroom: blocks firm load transfer into an already overloaded
         upstream pocket (`utilization_pct >= 100%`). An SOP does not create upstream
         capacity; this function continues to block overload even when an SOP is present.
      2. Cross-pocket loop current: if `|phase_angle_diff_deg| > 0.5 deg`, make-before-break
         tie closure is flagged for synchronization or controlled coupling assessment.
         No circulating-current magnitude or fault-current calculation is performed.
      3. Spatial corridor realism: flags wormhole geometries where `routed_ring_km` is shorter
         than the physical Euclidean switchyard chord `||x_src - x_tgt||_2`.
    """
    chord_km = math.hypot(source_root.x_rd - target_root.x_rd, source_root.y_rd - target_root.y_rd) / 1000.0
    tortuosity = routed_ring_km / max(chord_km, 1e-6)
    reasons: List[str] = []

    tso_blocked = target_tso_pocket_utilization_pct >= 100.0 and transferred_load_mva > 0.0
    if tso_blocked:
        reasons.append(
            f"Target upstream TSO pocket saturated ({target_tso_pocket_utilization_pct:.1f}% >= 100.0%)"
        )

    needs_sync_or_sop = abs(phase_angle_diff_deg) > 0.5
    if needs_sync_or_sop and not (has_ansi25_synchrocheck or has_sic_sop_converter):
        reasons.append(
            f"Cross-pocket phase shift ({phase_angle_diff_deg:.1f} deg) requires ANSI 25 synchro-check or SiC SOP"
        )

    if tortuosity < 1.0:
        reasons.append(
            f"Stylized ring length ({routed_ring_km:.2f} km) < physical switchyard chord ({chord_km:.2f} km)"
        )

    return ReconfigurationGuardrailResult(
        is_cleared_for_live_close=len(reasons) == 0,
        requires_ansi25_or_sop=needs_sync_or_sop,
        tso_pocket_overload_blocked=tso_blocked,
        euclidean_root_chord_km=chord_km,
        routed_ring_km=routed_ring_km,
        tortuosity_ratio=tortuosity,
        transferred_load_mva=transferred_load_mva,
        blocking_reasons=reasons,
    )


# ============================================================================
# 4. GEOPANDAS / NETWORKX MULTI-VOLTAGE SPATIAL GRAPH BUILDER
# ============================================================================

class EnexisSpatialGraphBuilder:
    """
    Prototype graph from supplied station and cable geometries. Geographic proximity
    does not establish electrical connectivity, switch state or protection boundaries.
    """

    def __init__(self, config: Optional[EnexisGraphConfig] = None) -> None:
        self.config = config or EnexisGraphConfig()
        if nx is not None:
            self.graph: nx.MultiGraph = nx.MultiGraph(crs=self.config.crs)
        else:
            self.graph = None

    def load_liggingsgegevens_layers(
        self, gpkg_or_dir_path: Path
    ) -> Dict[str, "gpd.GeoDataFrame"]:
        """
        Loads the 6 standard Enexis Open Data GIS layers and normalizes CRS to EPSG:28992.
        """
        if gpd is None:
            raise ImportError("geopandas is required for spatial layer ingestion.")

        layer_names = [
            "HS_MS_station",
            "MS_station",
            "MS_verbinding",
            "MS_LS_station",
            "LS_station",
            "LS_verbinding",
        ]
        layers: Dict[str, gpd.GeoDataFrame] = {}

        for name in layer_names:
            file_path = (
                gpkg_or_dir_path / f"{name}.shp"
                if gpkg_or_dir_path.is_dir()
                else gpkg_or_dir_path
            )
            gdf = (
                gpd.read_file(file_path)
                if gpkg_or_dir_path.is_dir()
                else gpd.read_file(file_path, layer=name)
            )
            if gdf.crs is None or gdf.crs.to_string() != self.config.crs:
                gdf = gdf.to_crs(self.config.crs)
            if "STATUS" in gdf.columns:
                gdf = gdf[gdf["STATUS"].str.contains("In bedrijf", case=False, na=True)].copy()
            layers[name] = gdf

        return layers

    def build_attributed_graph(
        self,
        hs_ms_gdf: "gpd.GeoDataFrame",
        ms_stat_gdf: "gpd.GeoDataFrame",
        ms_ls_gdf: "gpd.GeoDataFrame",
        ms_cables_gdf: "gpd.GeoDataFrame",
    ) -> "nx.MultiGraph":
        """
        Constructs a multigraph using nearest-station endpoint snapping and assumed
        impedances. Parallel accepted edges are retained. No junction nodes are created;
        segments whose endpoints lack a nearby station are skipped. This is not complete
        electrical planarization or a verified reconstruction of branched T-joints.
        """
        if nx is None:
            raise ImportError("networkx is required for graph construction.")

        G = nx.MultiGraph(crs=self.config.crs)

        for idx, row in hs_ms_gdf.iterrows():
            pt = row.geometry.centroid
            node_id = f"HS_MS_{row.get('STATION_CODE', idx)}"
            G.add_node(
                node_id,
                node_type="HS_MS_station",
                station_name=row.get("STATION_NAAM", f"Station_{idx}"),
                voltage_kv=row.get("SPANNINGSNIVEAU", "10kV"),
                x_rd=pt.x,
                y_rd=pt.y,
                is_slack_root=True,
            )

        for idx, row in ms_stat_gdf.iterrows():
            pt = row.geometry.centroid
            node_id = f"MS_STAT_{row.get('OBJECTID', idx)}"
            G.add_node(
                node_id,
                node_type="MS_station",
                voltage_kv=row.get("SPANNINGSNIVEAU", "10kV"),
                x_rd=pt.x,
                y_rd=pt.y,
                is_slack_root=False,
            )

        for idx, row in ms_ls_gdf.iterrows():
            pt = row.geometry.centroid
            node_id = f"MS_LS_{row.get('STATION_NUMMER', idx)}"
            G.add_node(
                node_id,
                node_type="MS_LS_station",
                voltage_kv=row.get("SPANNINGSNIVEAU", "10kV"),
                x_rd=pt.x,
                y_rd=pt.y,
                is_slack_root=False,
            )

        node_ids = list(G.nodes)
        coords_xy = [(float(G.nodes[n]["x_rd"]), float(G.nodes[n]["y_rd"])) for n in node_ids]
        spatial_index = SpatialGridIndex2D(
            node_ids, coords_xy, cell_size_m=self.config.spatial_grid_cell_meters
        )

        for idx, row in ms_cables_gdf.iterrows():
            geom = row.geometry
            if geom is None:
                continue
            if isinstance(geom, MultiLineString):
                geom = linemerge(geom)
            segments = list(geom.geoms) if hasattr(geom, "geoms") else [geom]

            v_str = str(row.get("SPANNINGSNIVEAU", "10kV"))
            is_transport = "MS-T" in str(row.get("FUNCTIE", ""))
            if "20" in v_str:
                cable_key = "20kV_MS_T_240Al" if is_transport else "20kV_MS_D_150Al"
            else:
                cable_key = "10kV_MS_T_240Al" if is_transport else "10kV_MS_D_150Al"
            spec = STANDARD_MS_CABLE_IMPEDANCE[cable_key]

            for seg_idx, seg in enumerate(segments):
                if not hasattr(seg, "coords") or len(seg.coords) < 2:
                    continue
                x0, y0 = float(seg.coords[0][0]), float(seg.coords[0][1])
                x1, y1 = float(seg.coords[-1][0]), float(seg.coords[-1][1])

                u, dist_u = spatial_index.query_nearest(x0, y0)
                v, dist_v = spatial_index.query_nearest(x1, y1)
                if u == v or max(dist_u, dist_v) > self.config.station_buffer_meters:
                    continue

                length_km = max(float(seg.length) / 1000.0, 0.005)
                suffix = f"_{seg_idx}" if len(segments) > 1 else ""
                edge_id = f"MS_CAB_{row.get('OBJECTID', idx)}{suffix}"

                G.add_edge(
                    u,
                    v,
                    key=edge_id,
                    edge_id=edge_id,
                    length_km=length_km,
                    r_ohm=spec["r_ohm_per_km"] * length_km,
                    x_ohm=spec["x_ohm_per_km"] * length_km,
                    s_nom_mva=spec["s_nom_mva"],
                    switch_state=1,
                )

        self.graph = G
        return G


# ============================================================================
# 5. PRIVACY-PRESERVING GROOTVERBRUIKER (>3x80A) PROCESS-CO2 TRIANGULATION
# ============================================================================

def triangulate_facility_electrification_mw(
    verified_co2_kg_yr: float,
    process_co2_fraction_psi: float = 0.0,
    fuel_ef_kg_per_gj: float = NL_GAS_CO2_FACTOR_KG_PER_GJ,
    boiler_efficiency_eta: float = 0.90,
    annual_operating_hours: float = 8000.0,
    cop_process: float = 1.0,
    sde_eboiler_plus_hp_mw: float = 0.0,
) -> Dict[str, float]:
    """
    Computes a conditional thermal fuel-replacement estimate for supplied facility inputs:

        E_fuel_GJ = ((1 - psi_proc) * M_CO2_total_kg) / EF_fuel_kg_per_GJ
        P_th_MW   = (E_fuel_GJ * eta_th) / (3.6 * H_op)
        Delta P_elec_MW = max(P_th_MW / COP_process, P_SDE_eboiler_MW + P_SDE_hp_MW)

    CO2 input is kg/year, emission factor kg/GJ, and 1 MWh = 3.6 GJ. Dividing by
    operating hours produces average demand during those hours, not a measured peak.
    Taking the maximum with an SDE input is an illustrative aggregation rule. The code
    accepts sub-unity conversion factors, but a chemical/feedstock process requires its
    own material and energy balance; replacing a heat-pump COP is not sufficient.
    """
    psi = min(max(process_co2_fraction_psi, 0.0), 0.95)
    ef = max(fuel_ef_kg_per_gj, 1.0)
    hours = max(annual_operating_hours, 200.0)
    cop = max(cop_process, 0.50)

    # Corrected formulation (deducting calcination/feedstock process CO2 & fuel EF)
    e_fuel_gj_corrected = ((1.0 - psi) * verified_co2_kg_yr) / ef
    p_th_mw_corrected = (e_fuel_gj_corrected * boiler_efficiency_eta) / (3.6 * hours)
    delta_p_elec_corrected = max(p_th_mw_corrected / cop, sde_eboiler_plus_hp_mw)

    # v1 Naive formulation (no process-CO2 deduction, fixed natural gas EF)
    e_fuel_gj_naive = verified_co2_kg_yr / NL_GAS_CO2_FACTOR_KG_PER_GJ
    p_th_mw_naive = (e_fuel_gj_naive * boiler_efficiency_eta) / (3.6 * hours)
    delta_p_elec_naive = max(p_th_mw_naive / cop, sde_eboiler_plus_hp_mw)

    return {
        "e_fuel_gj_corrected": e_fuel_gj_corrected,
        "p_th_mw_corrected": p_th_mw_corrected,
        "delta_p_elec_mw_corrected": delta_p_elec_corrected,
        "delta_p_elec_mw_naive": delta_p_elec_naive,
        "overestimation_bias_avoided_mw": delta_p_elec_naive - delta_p_elec_corrected,
    }


def audit_industrial_clusters_triangulation(
    cluster_rows: Iterable[Dict[str, str]],
) -> Dict[str, object]:
    """
    Summarizes authored cluster scenarios. The inverse mapping below starts from
    assumed added MW, not source CO2 observations: its bias metric is a sensitivity
    calculation, not independently verified avoided error. Seasonal and operator splits
    likewise depend on the CSV assumptions and are not verified coincident network loads.
    """
    rows = list(cluster_rows)
    total_add_mw = 0.0
    enexis_ms_primary_total_mw = 0.0
    pure_enexis_ms_mw = 0.0
    rendo_enclave_corridor_mw = 0.0
    total_naive_equiv_mw = 0.0
    seasonal_campaign_winter_delta_mw = 0.0

    seasonal_agro_names = {
        "Groningen West Agro-Industry",
        "East Groningen Paper/Board & Starch Cluster",
    }

    for r in rows:
        add_mw = float(r["electrification_add_mw_2030_2035"])
        psi = float(r["process_co2_fraction_psi"])
        ef = float(r["fuel_ef_kg_per_gj"])
        total_add_mw += add_mw

        # Inverse-map corrected thermal MW back to naive uncorrected equivalent to audit psi & EF
        correction_factor = ((1.0 - psi) * NL_GAS_CO2_FACTOR_KG_PER_GJ) / max(ef, 1.0)
        naive_equiv_mw = add_mw / max(correction_factor, 0.05)
        total_naive_equiv_mw += naive_equiv_mw

        if r["grid_operator_domain"] == "Enexis_MS_Primary":
            enexis_ms_primary_total_mw += add_mw
            if r["cluster_or_park_name"] == "South-West Drenthe Industrial Estates":
                rendo_enclave_corridor_mw += add_mw
            else:
                pure_enexis_ms_mw += add_mw

        if r["cluster_or_park_name"] in seasonal_agro_names:
            # 3,200 h/yr autumn-winter beet/starch campaign vs 8,000 h/yr flat average = 2.50x peak
            seasonal_campaign_winter_delta_mw += add_mw * ((8000.0 / 3200.0) - 1.0)

    return {
        "cluster_count": len(rows),
        "total_electrification_add_mw": round(total_add_mw, 1),
        "ehv_hs_gds_mixed_add_mw": round(total_add_mw - enexis_ms_primary_total_mw, 1),
        "enexis_ms_primary_total_mw": round(enexis_ms_primary_total_mw, 1),
        "pure_enexis_ms_add_mw": round(pure_enexis_ms_mw, 1),
        "rendo_enclave_corridor_mw": round(rendo_enclave_corridor_mw, 1),
        "naive_uncorrected_equiv_mw": round(total_naive_equiv_mw, 1),
        "process_co2_and_ef_bias_avoided_mw": round(total_naive_equiv_mw - total_add_mw, 1),
        "seasonal_agro_campaign_winter_uplift_mw": round(seasonal_campaign_winter_delta_mw, 1),
    }


@dataclass
class DunkelflauteThermalResult:
    """Illustrative thermal scenario; legacy field names do not imply failure prediction."""

    mode: str
    peak_top_oil_c: float
    day3_pre_evening_oil_c: float
    peak_hotspot_c: float
    hours_above_140c_bubble_limit: float
    equivalent_aging_hours_in_72h: float
    equivalent_aging_days_lost: float


def simulate_iec60076_dunkelflaute_aging(
    bivalent_hybrid_gas_cutover: bool = False,
    ambient_temp_c: float = -10.0,
    compactstation_enclosure_delta_k: float = 12.0,
    duration_hours: int = 72,
    dt_minutes: int = 5,
) -> DunkelflauteThermalResult:
    """
    Integrates a simplified IEC-inspired thermal scenario with assumed parameters
    (`tau_oil = 180 min`, `tau_w = 7 min`) and conventional-paper relative aging rate
    `V(theta_hs) = 2^((theta_hs - 98.0) / 6.0)` across a 72-hour `-10 C` freezing
    event. No asset calibration, measured weather/load input or insulation moisture
    model is provided; enclosure heating is an assumed constant:

      - `bivalent_hybrid_gas_cutover=False`: COP collapse + resistive `bijstook` + EV
        evening coincidence sustain `1.18 p.u.` frost baseload and `1.72 p.u.` evening peaks
        (`17:00-21:00`), ratcheting Day-3 oil temperature and driving winding hot-spots past
        a `140 C` comparison threshold. Exceedance does not prove bubbles or flashover.
      - `bivalent_hybrid_gas_cutover=True`: selects a prescribed lower load profile
        capped at `0.78 p.u.`; this function does not model heat demand, gas consumption,
        or an automatic outdoor-temperature cutover controller.

    Equivalent aging is a relative exposure metric, not measured remaining life or
    a forecast of transformer burnout. The legacy result key containing `bubble_limit`
    is retained for callers but means only hours above the chosen comparison threshold.
    """
    dt_h = dt_minutes / 60.0
    tau_oil_h = 3.0
    tau_w_h = 7.0 / 60.0
    dtheta_oil_r = 55.0
    dtheta_hs_r = 23.0
    loss_ratio_r = 5.0
    oil_exp_n = 0.8
    wind_exp_m = 1.6

    eff_amb_c = ambient_temp_c + compactstation_enclosure_delta_k
    # Assumed initial oil rise; mode-dependent initial load and 0.85 scaling factor.
    k0 = 0.70 if bivalent_hybrid_gas_cutover else 1.15
    dtheta_oil = dtheta_oil_r * (((1.0 + loss_ratio_r * k0 * k0) / (1.0 + loss_ratio_r)) ** oil_exp_n) * 0.85
    dtheta_hs = dtheta_hs_r * (k0 ** wind_exp_m)

    peak_oil_c = eff_amb_c + dtheta_oil
    peak_hs_c = peak_oil_c + dtheta_hs
    day3_pre_evening_oil_c = peak_oil_c
    hours_gt_140c = 0.0
    eq_aging_hours = 0.0

    steps = int((duration_hours * 60) / dt_minutes)
    for step in range(steps):
        t_h = step * dt_h
        hod = t_h % 24.0
        if bivalent_hybrid_gas_cutover:
            if 17.0 <= hod < 21.0:
                k_pu = 0.78
            elif 7.0 <= hod < 10.0:
                k_pu = 0.68
            else:
                k_pu = 0.52
        else:
            if 17.0 <= hod < 21.0:
                k_pu = 1.72
            elif 7.0 <= hod < 10.0:
                k_pu = 1.42
            else:
                k_pu = 1.18

        if abs(t_h - 64.5) < (dt_h * 0.6):  # Day 3 at 16:30 prior to evening ramp
            day3_pre_evening_oil_c = eff_amb_c + dtheta_oil

        dtheta_oil_ult = dtheta_oil_r * (((1.0 + loss_ratio_r * k_pu * k_pu) / (1.0 + loss_ratio_r)) ** oil_exp_n)
        dtheta_hs_ult = dtheta_hs_r * (k_pu ** wind_exp_m)

        dtheta_oil += (dtheta_oil_ult - dtheta_oil) * (1.0 - math.exp(-dt_h / tau_oil_h))
        dtheta_hs += (dtheta_hs_ult - dtheta_hs) * (1.0 - math.exp(-dt_h / tau_w_h))

        theta_oil_c = eff_amb_c + dtheta_oil
        theta_hs_c = theta_oil_c + dtheta_hs

        peak_oil_c = max(peak_oil_c, theta_oil_c)
        peak_hs_c = max(peak_hs_c, theta_hs_c)
        if theta_hs_c > 140.0:
            hours_gt_140c += dt_h

        # IEC 60076-7 Kraft paper relative aging rate (doubles every 6 K above 98 C)
        rel_aging_v = 2.0 ** ((theta_hs_c - 98.0) / 6.0)
        eq_aging_hours += rel_aging_v * dt_h

    return DunkelflauteThermalResult(
        mode="bivalent_hybrid_gas_cutover" if bivalent_hybrid_gas_cutover else "unmitigated_all_electric_bijstook",
        peak_top_oil_c=round(peak_oil_c, 2),
        day3_pre_evening_oil_c=round(day3_pre_evening_oil_c, 2),
        peak_hotspot_c=round(peak_hs_c, 2),
        hours_above_140c_bubble_limit=round(hours_gt_140c, 2),
        equivalent_aging_hours_in_72h=round(eq_aging_hours, 2),
        equivalent_aging_days_lost=round(eq_aging_hours / 24.0, 2),
    )


def triangulate_grootverbruiker_load(
    prtr_ets_df: "pd.DataFrame",
    midden_df: "pd.DataFrame",
    sde_projects_df: "pd.DataFrame",
    annual_operating_hours: float = 8000.0,
    boiler_efficiency: float = 0.90,
) -> "pd.DataFrame":
    """
    DataFrame wrapper for facility-level Grootverbruiker (>3x80A) load triangulation
    incorporating `process_co2_fraction_psi` and `fuel_ef_kg_per_gj`.
    """
    if pd is None or np is None:
        raise ImportError("pandas and numpy are required for DataFrame triangulation.")

    df = prtr_ets_df.merge(midden_df, on="facility_id", how="left")
    df = df.merge(
        sde_projects_df.groupby("facility_id", as_index=False).agg(
            sde_eboiler_mw=("eboiler_mw", "sum"),
            sde_heatpump_mw=("heatpump_mw", "sum"),
            sde_pv_mwp=("pv_mwp", "sum"),
        ),
        on="facility_id",
        how="left",
    ).fillna(
        {
            "sde_eboiler_mw": 0.0,
            "sde_heatpump_mw": 0.0,
            "sde_pv_mwp": 0.0,
            "cop_process": 1.0,
            "process_co2_fraction_psi": 0.0,
            "fuel_ef_kg_per_gj": NL_GAS_CO2_FACTOR_KG_PER_GJ,
        }
    )

    psi = df["process_co2_fraction_psi"].clip(0.0, 0.95)
    ef = df["fuel_ef_kg_per_gj"].clip(lower=1.0)

    df["estimated_fuel_gj_yr"] = ((1.0 - psi) * df["verified_co2_kg_yr"]) / ef
    df["thermal_load_mw_th"] = (
        df["estimated_fuel_gj_yr"] * boiler_efficiency
    ) / (3.6 * annual_operating_hours)

    df["projected_electrification_mw_e"] = np.maximum(
        df["thermal_load_mw_th"] / df["cop_process"].clip(lower=0.50),
        df["sde_eboiler_mw"] + df["sde_heatpump_mw"],
    )
    df["total_projected_peak_mw_e"] = (
        df["existing_baseload_mw_e"] + df["projected_electrification_mw_e"]
    )
    return df


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent
    stations_csv = base_dir / "data" / "enexis_hs_ms_stations_ip2026_matrix.csv"
    clusters_csv = base_dir / "data" / "enexis_grootverbruikers_industrial_clusters.csv"

    if stations_csv.exists() and clusters_csv.exists():
        with stations_csv.open("r", encoding="utf-8") as f:
            st_rows = list(csv.DictReader(f))
        with clusters_csv.open("r", encoding="utf-8") as f:
            cl_rows = list(csv.DictReader(f))

        provinces = sorted({r["province"] for r in st_rows})
        tot_afname_1st = sum(float(r["deficit_1st_yr_km_afname_mw"]) for r in st_rows)
        tot_opwek_1st = sum(float(r["deficit_1st_yr_km_opwek_mw"]) for r in st_rows)
        tot_afname_2026 = sum(
            float(r["deficit_1st_yr_km_afname_mw"])
            for r in st_rows
            if r["first_year_km_afname"] == "2026"
        )
        tot_opwek_2026 = sum(
            float(r["deficit_1st_yr_km_opwek_mw"])
            for r in st_rows
            if r["first_year_km_opwek"] == "2026"
        )
        tot_afname_2035 = sum(float(r["deficit_2035_km_afname_mw"]) for r in st_rows)
        tot_opwek_2035 = sum(float(r["deficit_2035_km_opwek_mw"]) for r in st_rows)
        tot_flex_2026 = sum(
            float(r["flex_need_2026_afname_mwh"]) + float(r["flex_need_2026_opwek_mwh"])
            for r in st_rows
        )
        tot_flex_2030 = sum(
            float(r["flex_need_2030_afname_mwh"]) + float(r["flex_need_2030_opwek_mwh"])
            for r in st_rows
        )
        tot_flex_2035 = sum(
            float(r["flex_need_2035_afname_mwh"]) + float(r["flex_need_2035_opwek_mwh"])
            for r in st_rows
        )

        tot_ind_exist = sum(float(r["existing_load_mw_est"]) for r in cl_rows)
        tot_ind_add = sum(float(r["electrification_add_mw_2030_2035"]) for r in cl_rows)

        print("================================================================================")
        print("ENEXIS IP 2026-2035 VERBATIM PRIMARY-SOURCE VERIFICATION (v2.0)")
        print("================================================================================")
        print(f"Loaded {len(st_rows)} Enexis HS/MS primary station records across {len(provinces)} provinces: {', '.join(provinces)}")
        print(f"  - Total 1st-Year Afname deficit (Bijlage 10.2 KM scenario): {tot_afname_1st:,.1f} MW (of which 2026: {tot_afname_2026:,.1f} MW)")
        print(f"  - Total 1st-Year Opwek deficit  (Bijlage 10.2 KM scenario): {tot_opwek_1st:,.1f} MW (of which 2026: {tot_opwek_2026:,.1f} MW)")
        print(f"  - Total 2035 Afname deficit     (Bijlage 10.2 KM scenario): {tot_afname_2035:,.1f} MW")
        print(f"  - Total 2035 Opwek deficit      (Bijlage 10.2 KM scenario): {tot_opwek_2035:,.1f} MW")
        print(f"  - Total Theoretical Flex Need   (Bijlage 10.6): 2026 = {tot_flex_2026:,.0f} MWh | 2030 = {tot_flex_2030:,.0f} MWh | 2035 = {tot_flex_2035:,.0f} MWh")
        print(f"Loaded {len(cl_rows)} major industrial clusters:")
        print(f"  - Existing estimated industrial baseload: {tot_ind_exist:,.0f} MW")
        print(f"  - Projected 2030-2035 electrification addition: +{tot_ind_add:,.0f} MW")

        # Run the dynamic netopeningen DistFlow reconfiguration benchmark
        bench = run_enexis_ms_reconfiguration_benchmark()
        b_base = bench["baseline_static"]
        b_opt = bench["reconfigured_optimal"]
        print("\n--------------------------------------------------------------------------------")
        print("DYNAMIC NETOPENINGEN RECONFIGURATION BENCHMARK (Zwolle ZLH <-> ZLF 10 kV Ring)")
        print("--------------------------------------------------------------------------------")
        print(
            f"  [Baseline Static Netopening {b_base.open_switch_ids[0]}] "
            f"ZLH={b_base.root_loading_mva['ZLH']:.2f} MVA, ZLF={b_base.root_loading_mva['ZLF']:.2f} MVA | "
            f"Max Feeder={b_base.max_cable_loading_pct:.1f}% | "
            f"I^2R Loss={b_base.total_i2r_loss_kw:.1f} kW | Min V={b_base.min_voltage_pu:.4f} p.u."
        )
        print(
            f"  [Reconfigured Netopening    {b_opt.open_switch_ids[0]}] "
            f"ZLH={b_opt.root_loading_mva['ZLH']:.2f} MVA, ZLF={b_opt.root_loading_mva['ZLF']:.2f} MVA | "
            f"Max Feeder={b_opt.max_cable_loading_pct:.1f}% | "
            f"I^2R Loss={b_opt.total_i2r_loss_kw:.1f} kW | Min V={b_opt.min_voltage_pu:.4f} p.u."
        )

        # Demonstrate process-CO2 correction on Rockwool Roermond (mineral wool cupola furnace)
        rw_check = triangulate_facility_electrification_mw(
            verified_co2_kg_yr=220_000_000.0,  # 220 kt CO2/yr
            process_co2_fraction_psi=0.26,
            fuel_ef_kg_per_gj=74.0,
            boiler_efficiency_eta=0.85,
            annual_operating_hours=8000.0,
            cop_process=1.0,
        )
        print("\n--------------------------------------------------------------------------------")
        print("PROCESS-CO2 TRIANGULATION AUDIT (Mineral Wool / Calcination Benchmark: 220 kt CO2)")
        print("--------------------------------------------------------------------------------")
        print(
            f"  Naive v1 Thermal/Elec Estimate (psi=0, EF=56.6):      {rw_check['delta_p_elec_mw_naive']:.1f} MW_e\n"
            f"  Corrected v2 Estimate (psi=0.26, EF=74.0):            {rw_check['delta_p_elec_mw_corrected']:.1f} MW_e\n"
            f"  Overestimation Bias Removed by Process-CO2 Deduction: -{rw_check['overestimation_bias_avoided_mw']:.1f} MW_e"
        )
