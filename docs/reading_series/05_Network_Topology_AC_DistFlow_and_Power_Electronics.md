# Volume 05: Multi-Voltage Network Physics, AC DistFlow Reconfiguration & Power Electronics

> **Enexis & Dutch Grid Congestion — 7-Volume Visual Research & Reading Series (Volume 05 of 07)**  
> **Scope:** Enexis 5-Tier Graph Topology, Exact Farivar–Low AC DistFlow Reconfiguration, 10→20 kV Scaling, SiC SOPs, LV RDT/Balancers & DC Microgrids  
> **Matching Print Edition:** [`05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf`](./05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf) • **Interactive Companions:** [Main Atlas Tab 02 (`index.html`)](../../index.html) • [PowerUp Drenthe Track 1 (`pages/powerup_drenthe.html`)](../../pages/powerup_drenthe.html) • [Python Solver (`src/enexis_graph_topology_pipeline.py`)](../../src/enexis_graph_topology_pipeline.py)  
> **Series Navigation:** [← Vol 04](./04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.md) | [README Index](../../README.md) | [Vol 06 →](./06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.md)


---

## 1. Enexis 5-Tier Multi-Voltage Hierarchy & Planarized Graph Construction (`EPSG:28992`)

Enexis Netbeheer's **`148,700 km`** electricity network spans five tightly coupled electrical tiers—from TenneT `380/220/150/110 kV` interface bays through **`119` `HS/MS` *verdeelstation* records**, `20 kV` / `10 kV` `MS-T` transport trunks, `10 kV` `MS-D` open-ring distribution feeders, and **`54,200+` `MS/LS` *wijktransformatorstations*** down to `0.4 kV` residential streets (`2.99 million` connections).

When ingesting public GIS cable datasets (*Liggingsgegevens elektriciteitsnet* in `EPSG:28992`), raw CAD polylines contain micro-gaps at substation fences (`0.5–2.5 m`) and three-way underground splice T-joints (`moffen`). Our spatial graph builder (`EnexisSpatialGraphBuilder` in [`src/enexis_graph_topology_pipeline.py`](../../src/enexis_graph_topology_pipeline.py)) enforces four exact topological invariants:
1. **$O(1)$ Spatial-Hash Endpoint Snapping (`SpatialGridIndex2D`):** Replaces quadratic $O(|E|\cdot|V|)$ distance matrices with `50 m` grid-cell hashing (`2.5 m` cable snap tolerance; `15.0 m` station fence buffer).
2. **Parallel-Circuit & T-Joint Preservation (`nx.MultiGraph` + `MultiLineString.geoms`):** Iterates individual branched segments rather than collapsing T-branched `MultiLineString` geometries, and uses `nx.MultiGraph` so parallel `240Al XLPE` circuits between identical busbars are never overwritten.
3. **Multi-Root Cyclomatic Identity:** Physical `MS` networks are built as meshed loops for `N-1` fault restoration, but operated strictly as **radial spanning forests** rooted at `HS/MS` busbars via normally open switches (*netopeningen*, $E_{\text{open}}$). Collapsing all $|V_{\text{HS/MS}}|$ root busbars into a virtual super-source $v_0$ yields the exact number of mandatory open switches:

$$\nu(\hat{G}_{\text{phys}}) = |E_{\text{MS}}| - |V_{\text{MS}}| + |V_{\text{HS/MS}}| = |E_{\text{open}}|$$

![Figure 17 — Enexis 5-Tier Multi-Voltage Hierarchy & Multi-Root Cyclomatic Spanning Forest](../../assets/figures/fig17_enexis_5tier_topology_and_cyclomatic_graph.svg)

### Standard Enexis Underground Cable Electrical Building Blocks

| Standard Cable Class | Resistance $R'$ | Reactance $X'$ | Thermal Ampacity $I_{\max}$ | Nominal Thermal Rating $S_{\text{nom}}$ |
| :--- | :---: | :---: | :---: | :---: |
| `10kV_MS_T_240Al` | `0.125 Ω/km` | `0.085 Ω/km` | `410 A` | **`7.10 MVA`** |
| `10kV_MS_D_150Al` | `0.206 Ω/km` | `0.092 Ω/km` | `305 A` | **`5.28 MVA`** |
| `20kV_MS_T_240Al` | `0.125 Ω/km` | `0.090 Ω/km` | `410 A` | **`14.20 MVA`** |
| `20kV_MS_D_150Al` | `0.206 Ω/km` | `0.096 Ω/km` | `305 A` | **`10.57 MVA`** |
| `0.4kV_LS_150Al` | `0.206 Ω/km` | `0.075 Ω/km` | `275 A` | **`0.19 MVA`** |

---

## 2. Exact Nonlinear AC DistFlow & Zwolle `ZLH ↔ ZLF` Reconfiguration Benchmark

Linearized "DC" or lossless power-flow approximations ignore reactive voltage drop and quadratic $I^2R$ cable heating—precisely the physical quantities that bind on heavily loaded `10 kV` feeders! Our solver implements the **exact nonlinear Farivar–Low radial AC Branch-Flow (`DistFlow`) backward/forward sweep** (`solve_radial_distflow()`) with **per-tree nominal voltage impedance normalization** $Z_{\text{base},r} = V_{\text{nom},r}^2 / S_{\text{base}}$:

$$P_{ij} = p_j + \sum_{k \in \mathcal{C}(j)} P_{jk} + r_{ij}\,\ell_{ij}, \qquad Q_{ij} = q_j + \sum_{k \in \mathcal{C}(j)} Q_{jk} + x_{ij}\,\ell_{ij}$$

$$v_j = v_i - 2(r_{ij} P_{ij} + x_{ij} Q_{ij}) + (r_{ij}^2 + x_{ij}^2)\,\ell_{ij}, \qquad \ell_{ij} = \frac{P_{ij}^2 + Q_{ij}^2}{v_i}$$

### Worked Benchmark: Shifting `Netopeningen` Between `Zwolle Hessenweg (ZLH)` & `Zwolle Frankhuis (ZLF)`

Consider the canonical `7.30 km` `10 kV` ring coupling `ZLH` and `ZLF` across five intermediate industrial/urban load buses (`8.50 MW + j2.75 MVAr` total load, `cos φ ≈ 0.95`). Under the historical static *netopening* at `E_TIE_4_5`, `ZLH` carries four heavy *Hessenpoort*/*Voorst* buses (`7.4 MW`), overloading feeder `E_ZLH_1` to **`112.8%`** (`204.0 kW` $I^2R$ loss; $V_{\min} = 0.9586\text{ p.u.}$). Sweeping all six candidate open-switch positions proves that shifting the open point to **`E_RING_2_3`** (transferring `N3` + `N4` = `3.4 MW` onto `ZLF`) drops peak cable loading by **`-45.3 percentage points` to `67.5%`**, cuts $I^2R$ losses by **`-53.4%` (`95.0 kW`)**, and lifts minimum voltage to **`0.9813 p.u.`**!

![Figure 18 — Zwolle Hessenweg (ZLH) ↔ Frankhuis (ZLF): 6-Switch Sweep, Voltage & Guardrails](../../assets/figures/fig18_zwolle_zlh_zlf_distflow_benchmark.svg)

| Candidate Open Switch (`u ↔ v`) | Cable Spec (`Length`) | `ZLH` Root Load | `ZLF` Root Load | Peak Cable Loading | Total $I^2R$ Loss | Min Voltage $V_{\min}$ | Operational Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `E_ZLH_1` (`ZLH` ↔ `N1_HESSENPOORT_O`) | `10kV_MS_T_240Al` (`1.4 km`) | `0.00 MVA` | `9.36 MVA` | **`131.9%`** | **`380.2 kW`** | `0.9368 p.u.` | Overloaded |
| `E_RING_1_2` (`N1_HESSENPOORT_O` ↔ `N2_HESSENPOORT_M`) | `10kV_MS_T_240Al` (`1.1 km`) | `2.32 MVA` | `6.80 MVA` | **`95.8%`** | **`165.0 kW`** | `0.9635 p.u.` | Feasible |
| `E_RING_2_3` (`N2_HESSENPOORT_M` ↔ `N3_HESSENPOORT_W`) | `10kV_MS_D_150Al` (`1.2 km`) | `4.25 MVA` | `4.80 MVA` | **`67.5%`** | **`95.0 kW`** | `0.9813 p.u.` | **OPTIMAL** |
| `E_RING_3_4` (`N3_HESSENPOORT_W` ↔ `N4_VOORST_TIE`) | `10kV_MS_D_150Al` (`1.3 km`) | `5.88 MVA` | `3.17 MVA` | **`82.9%`** | **`104.2 kW`** | `0.9780 p.u.` | Feasible |
| `E_TIE_4_5` (`N4_VOORST_TIE` ↔ `N5_FRANKHUIS_O`) | `10kV_MS_T_240Al` (`1.2 km`) | `8.01 MVA` | `1.16 MVA` | **`112.8%`** | **`204.0 kW`** | `0.9586 p.u.` | Static Baseline |
| `E_ZLF_5` (`ZLF` ↔ `N5_FRANKHUIS_O`) | `10kV_MS_T_240Al` (`1.1 km`) | `9.29 MVA` | `0.00 MVA` | **`130.8%`** | **`310.2 kW`** | `0.9448 p.u.` | Overloaded |

> [!WARNING]
> **Mandatory Live-Switching Guardrails (`evaluate_reconfiguration_guardrails()`):** In physical field service, the Euclidean chord between `ZLH` and `ZLF` is `8.36 km` (`~11.04 km` routed trench), and `ZLF` sits inside TenneT's Red-locked *Zwolle West* `110 kV` pocket (`128.7%` peak utilization) with an inter-pocket phase shift $\Delta\delta \approx 4.2^\circ$. Consequently, automated `SCADA/FLISR` load transfer is permitted **only** when: (1) upstream TenneT pocket headroom is cleared (e.g., off-peak or post-upgrade), (2) **`ANSI 25` synchro-check relays** or a **back-to-back `SiC Soft Open Point`** prevent loop circulating surges during make-before-break switching, and (3) post-transfer short-circuit current $I_k''$ remains within `16/20 kA` switchgear ratings.

---

## 3. Quadratic `10 kV → 20 kV` Scaling & Back-to-Back `SiC Soft Open Points (SOP)`

Two medium-voltage hardware strategies complement topological switching:
1. **Upgrading `10 kV` Corridors to `20 kV` (`Z_base`: `10.0 Ω → 40.0 Ω` at `10 MVA` base):** Doubling operating voltage on the same `240 mm² Al XLPE` conductor (`I_max = 410 A`) doubles thermal transfer capacity (`7.10 → 14.20 MVA`) while **cutting per-unit impedance and $I^2R$ thermal losses by exactly `75%` (`4×`)** for any given MW transfer!
2. **Back-to-Back Silicon-Carbide (`SiC`) Soft Open Points (`RND-02`):** Replacing a mechanical *netopening* between adjacent `110/150 kV` TenneT pockets (or mixed `10 kV` / `20 kV` rings like `VVL10`/`VVL20`) with a containerized `5–10 MVA` back-to-back `SiC` voltage-source converter (`98.4%` efficiency) routes exact real-time active power $P_{\text{set}}$ while providing independent reactive voltage support $\pm Q_1, \pm Q_2$ and **zero fault-current ($I_k''$) contribution** across the isolated DC bus!

![Figure 19 — Quadratic 10 kV → 20 kV Impedance Physics & Back-to-Back SiC Soft Open Points (SOP)](../../assets/figures/fig19_10kv_vs_20kv_and_sic_sop_architecture.svg)

---

## 4. Rescuing `430` Deferred *Buurtaanpak* Streets: LV `RDT`s, Phase Balancers & `NPR 9090` DC

At low voltage (`0.4 kV`), Enexis had to defer roughly **`430` planned *Buurtaanpak* neighborhood cable excavations** in 2025 due to technician shortages. Two rapid, non-excavation power-electronic architectures bridge this civil bottleneck:

- **Drop-In On-Load Regulating Distribution Transformers (`RDT`, `±8–10%`) + 4-Leg `SiC` Active Phase Balancers (`RND-03`):** Swapping the legacy fixed-tap oil transformer inside an existing *compactstation* for an on-load vacuum-tap `RDT` decouples `400 V` street voltage from upstream `10 kV` drops—simultaneously curing `>253 V` summer PV trips and `<207 V` winter heat-pump sags in **a single day of technician work**. Pairing it with a `30–50 kVA` 4-leg shunt phase balancer redistributes single-phase PV/EV load across `L1/L2/L3` and cancels neutral return current ($I_N \to 0$), unlocking **`+75% to +120%` additional LV hosting capacity** without opening sidewalks!
- **Dutch `NPR 9090` Bipolar `±350 V / 700 V` DC Industrial & Logistics Microgrids (`RND-07`):** Interconnecting commercial rooftop PV, buffer `BESS`, and `350–1,000 kW` `MCS` e-truck chargers on a common DC bus behind a single grid-forming Active Front-End (`AFE`) eliminates `3–4` redundant AC/DC conversion stages (`+6–10%` efficiency) and caps fault current on Enexis `MS` bays to `≤1.2 p.u.`.

![Figure 20 — Drop-In RDT + 4-Leg Active Phase Balancers & NPR 9090 ±350/700 V DC Microgrids](../../assets/figures/fig20_lv_rdt_active_balancer_and_dc_microgrid.svg)
