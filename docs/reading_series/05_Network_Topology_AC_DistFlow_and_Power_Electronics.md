# Volume 05: Multi-Voltage Network Physics, AC DistFlow Reconfiguration & Power Electronics

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 05 of 07)**  
> **Scope:** Schematic Grid Layers, Synthetic DistFlow Benchmark, Idealized Voltage Scaling and Power-Electronics Research  
> **Matching Print Edition:** [`05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf`](./05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf) • **Interactive Companions:** [Main Atlas Tab 02 (`index.html`)](../../index.html) • [PowerUp Drenthe Track 1 (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Python Solver (`src/enexis_graph_topology_pipeline.py`)](../../src/enexis_graph_topology_pipeline.py)  
> **Series Navigation:** [← Vol 04](./04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.md) | [README Index](../../README.md) | [Vol 06 →](./06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.md)
> **Evidence review (30 October 2026):** [Findings and limitations](../fact-check/FINAL_REPORT.md). Source observations, study estimates and authored scenarios are different evidence classes. Postcode percentages and unsourced market-share estimates remain unverified; simulations are not field results.


---

## 1. Enexis 5-Tier Multi-Voltage Hierarchy & Planarized Graph Construction (`EPSG:28992`)

The schematic spans transmission interfaces, 119 HS/MS assessment records, medium-voltage transport and distribution feeders, and low-voltage streets. The repository does not contain a validated full Enexis cable or transformer inventory; its worked feeder topology and electrical parameters are authored examples.

The graph builder can process GIS-like cable geometry in EPSG:28992. Its current benchmark is synthetic; describing ingestion capabilities does not establish that actual feeder routes were ingested. Snap tolerances and fence buffers are implementation assumptions requiring local validation.
1. **$O(1)$ Spatial-Hash Endpoint Snapping (`SpatialGridIndex2D`):** Replaces quadratic $O(\lvert E \rvert \cdot \lvert V \rvert)$ distance matrices with `50 m` grid-cell hashing (`2.5 m` cable snap tolerance; `15.0 m` station fence buffer).
2. **Parallel-Circuit & T-Joint Preservation (`nx.MultiGraph` + `MultiLineString.geoms`):** Iterates individual branched segments rather than collapsing T-branched `MultiLineString` geometries, and uses `nx.MultiGraph` so parallel `240Al XLPE` circuits between identical busbars are never overwritten.
3. **Multi-Root Cyclomatic Identity:** Physical `MS` networks are built as meshed loops for $N-1$ fault restoration, but operated strictly as **radial spanning forests** rooted at `HS/MS` busbars via normally open switches (*netopeningen*, $E_{\text{open}}$). Collapsing all $\lvert V_{\text{HS/MS}} \rvert$ root busbars into a virtual super-source $v_0$ yields the exact number of mandatory open switches:

$$
\nu(\hat{G}_{\text{phys}}) = \lvert E_{\text{MS}} \rvert - \lvert V_{\text{MS}} \rvert + \lvert V_{\text{HS/MS}} \rvert = \lvert E_{\text{open}} \rvert
$$

![Figure 17 — Enexis 5-Tier Multi-Voltage Hierarchy & Multi-Root Cyclomatic Spanning Forest](../../assets/figures/fig17_enexis_5tier_topology_and_cyclomatic_graph.svg)

### Assumed Cable Parameters for the Synthetic Benchmark

| Standard Cable Class | Resistance $R'$ | Reactance $X'$ | Thermal Ampacity $I_{\max}$ | Nominal Thermal Rating $S_{\text{nom}}$ |
| :--- | :---: | :---: | :---: | :---: |
| `10kV_MS_T_240Al` | `0.125 Ω/km` | `0.085 Ω/km` | `410 A` | **`7.10 MVA`** |
| `10kV_MS_D_150Al` | `0.206 Ω/km` | `0.092 Ω/km` | `305 A` | **`5.28 MVA`** |
| `20kV_MS_T_240Al` | `0.125 Ω/km` | `0.090 Ω/km` | `410 A` | **`14.20 MVA`** |
| `20kV_MS_D_150Al` | `0.206 Ω/km` | `0.096 Ω/km` | `305 A` | **`10.57 MVA`** |
| `0.4kV_LS_150Al` | `0.206 Ω/km` | `0.075 Ω/km` | `275 A` | **`0.19 MVA`** |

---

## 2. Nonlinear DistFlow and a Synthetic Ring Using ZLH/ZLF Anchors

Linearized "DC" or lossless power-flow approximations ignore reactive voltage drop and quadratic $I^2R$ cable heating—precisely the physical quantities that bind on heavily loaded `10 kV` feeders! Our solver implements the **nonlinear radial AC branch-flow (`DistFlow`) backward/forward sweep** (`solve_radial_distflow()`) with **per-tree nominal voltage impedance normalization** $Z_{\text{base},r} = V_{\text{nom},r}^2 / S_{\text{base}}$:

$$
P_{ij} = p_j + \sum_{k \in \mathcal{C}(j)} P_{jk} + r_{ij}\,\ell_{ij}, \qquad Q_{ij} = q_j + \sum_{k \in \mathcal{C}(j)} Q_{jk} + x_{ij}\,\ell_{ij}
$$

$$
v_j = v_i - 2(r_{ij} P_{ij} + x_{ij} Q_{ij}) + (r_{ij}^2 + x_{ij}^2)\,\ell_{ij}, \qquad \ell_{ij} = \frac{P_{ij}^2 + Q_{ij}^2}{v_i}
$$

### Synthetic Open-Point Sweep — Not Actual Zwolle Feeder Data

The **synthetic 7.30 km ring** uses the ZLH/ZLF names as anchors and five authored load buses totaling 8.50 MW + j2.75 MVAr. It is not an observed Zwolle route, historical switching state or field trial. Under the selected initial open point, loading is **112.8%** and losses are **204.0 kW**; among the tested synthetic candidates, the selected alternative gives **67.5%**, **95.0 kW** and minimum voltage **0.9813 p.u.**. These results follow the prescribed loads and cable assumptions; they are not deployable switching instructions.

![Figure 18 — Zwolle Hessenweg (ZLH) ↔ Frankhuis (ZLF): 6-Switch Sweep, Voltage & Guardrails](../../assets/figures/fig18_zwolle_zlh_zlf_distflow_benchmark.svg)

| Candidate Open Switch (`u ↔ v`) | Cable Spec (`Length`) | `ZLH` Root Load | `ZLF` Root Load | Peak Cable Loading | Total $I^2R$ Loss | Min Voltage $V_{\min}$ | Model Check Only |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `E_ZLH_1` (`ZLH` ↔ `N1_HESSENPOORT_O`) | `10kV_MS_T_240Al` (`1.4 km`) | `0.00 MVA` | `9.36 MVA` | **`131.9%`** | **`380.2 kW`** | `0.9368 p.u.` | Overloaded |
| `E_RING_1_2` (`N1_HESSENPOORT_O` ↔ `N2_HESSENPOORT_M`) | `10kV_MS_T_240Al` (`1.1 km`) | `2.32 MVA` | `6.80 MVA` | **`95.8%`** | **`165.0 kW`** | `0.9635 p.u.` | Feasible |
| `E_RING_2_3` (`N2_HESSENPOORT_M` ↔ `N3_HESSENPOORT_W`) | `10kV_MS_D_150Al` (`1.2 km`) | `4.25 MVA` | `4.80 MVA` | **`67.5%`** | **`95.0 kW`** | `0.9813 p.u.` | **OPTIMAL** |
| `E_RING_3_4` (`N3_HESSENPOORT_W` ↔ `N4_VOORST_TIE`) | `10kV_MS_D_150Al` (`1.3 km`) | `5.88 MVA` | `3.17 MVA` | **`82.9%`** | **`104.2 kW`** | `0.9780 p.u.` | Feasible |
| `E_TIE_4_5` (`N4_VOORST_TIE` ↔ `N5_FRANKHUIS_O`) | `10kV_MS_T_240Al` (`1.2 km`) | `8.01 MVA` | `1.16 MVA` | **`112.8%`** | **`204.0 kW`** | `0.9586 p.u.` | Static Baseline |
| `E_ZLF_5` (`ZLF` ↔ `N5_FRANKHUIS_O`) | `10kV_MS_T_240Al` (`1.1 km`) | `9.29 MVA` | `0.00 MVA` | **`130.8%`** | **`310.2 kW`** | `0.9448 p.u.` | Overloaded |

> [!WARNING]
> **Limits of the switching illustration:** The mapped root chord is 8.36 km, longer than the synthetic 7.30 km ring. The guardrail routine's 11.04 km route, upstream loading and phase-angle inputs are assumptions, not surveyed routes or TenneT measurements. Actual switching requires operator-approved topology, contingency, voltage, fault-current and protection studies; this benchmark grants no operational permission.

---

## 3. Quadratic `10 kV → 20 kV` Scaling & Back-to-Back `SiC Soft Open Points (SOP)`

Two medium-voltage hardware strategies complement topological switching:
1. **Idealized 10-to-20 kV scaling:** At unchanged resistance, power factor and transferred power, doubling voltage halves current and reduces conductor I-squared-R loss to one quarter. The displayed 410 A and 7.10-to-14.20 MVA ratings are assumed cable parameters. Actual conversion requires suitable insulation, equipment, protection and network studies; a 75% reduction in total network losses is not established.
2. **Back-to-back soft open points:** Converter-based ties may regulate active and reactive exchange between suitable feeders. Device losses, fault response and ratings are design-specific; the former 98.4% efficiency and universal zero fault-current contribution are unverified. No actual Zwolle or mixed-voltage installation is demonstrated here.

![Figure 19 — Quadratic $10\text{ kV} \to 20\text{ kV}$ Impedance Physics & Back-to-Back SiC Soft Open Points (SOP)](../../assets/figures/fig19_10kv_vs_20kv_and_sic_sop_architecture.svg)

---

## 4. Research Options: Regulating Transformers, Phase Balancers and DC Systems

At low voltage, regulating transformers, phase balancing and alternative connection designs are research options. The 430-neighborhood planning difference is not a measured 2025 excavation backlog. Avoided excavation, installation speed and additional hosting capacity need site-specific evidence.

- **Regulating transformers and active phase balancing:** These are engineering options to investigate. Achievable voltage improvement, installation time, hosting capacity and cost depend on equipment, network configuration and controls. The former universal one-day installation and +75–120% hosting-capacity claim are not established by the cited evidence.
- **DC microgrid research:** A common DC bus may change conversion stages and coordination among PV, storage and charging. Efficiency, voltage choice, fault protection and grid compliance depend on the design. The former universal +6–10% gain and 1.2 p.u. fault-current cap are not established by a generic standards reference.

![Figure 20 — Drop-In RDT + 4-Leg Active Phase Balancers & NPR 9090 $\pm 350/700\text{ V}$ DC Microgrids](../../assets/figures/fig20_lv_rdt_active_balancer_and_dc_microgrid.svg)
