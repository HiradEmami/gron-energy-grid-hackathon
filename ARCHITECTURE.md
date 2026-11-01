# System & Data Architecture (`ARCHITECTURE.md`)

This document specifies the four-tier architecture of the **Enexis Netbeheer Distribution Grid Congestion Research & Interactive GIS Suite** (`v2.2.0`): primary-source data ingestion, mathematical graph & AC power-flow modeling, deterministic static/print compilation, and hardened local delivery.

---

## 1. End-to-End Pipeline Overview

```mermaid
flowchart LR
    subgraph DataLayer["1. Audited Primary-Source Datasets (data/)"]
        DS1["enexis_hs_ms_stations_ip2026_matrix.csv<br/>119 Records (OSM 0.0m)"]
        DS2["enexis_grootverbruikers_industrial_clusters.csv<br/>20 Clusters (+9,640 MW)"]
        DS3["nl_provinces_pdok_cbs_2024.json<br/>12 Provinces (EPSG:4326)"]
        DS4["src/*_assets.py<br/>7 Schemas • 33 Solutions • 76 Claims • DON-Regio"]
    end

    subgraph SolverLayer["2. Mathematical & Physics Engine (src/)"]
        SG["SpatialGridIndex2D & MultiGraph<br/>O(|E|) Endpoint & T-Joint Snapping"]
        KF["extract_multi_root_radial_forest<br/>Kruskal Super-Source Spanning Forest"]
        DF["solve_radial_distflow & Dunkelflaute ODE<br/>Exact AC Branch Flow + 72h IEC 60076-7"]
        CO2["triangulate_facility_electrification_mw<br/>Process-CO2 & Fuel-EF Correction"]
    end

    subgraph BuildLayer["3. Deterministic Build Pipeline (scripts/build.py)"]
        BHTML["src/build_*_page.py & build_interactive_html_demo.py<br/>+ hackathon-idea-prep/build.py"]
        BPDF["src/build_visual_figures.py & build_reading_series.py"]
        PROV["SHA-256 Provenance Signer"]
    end

    subgraph DeliveryLayer["4. Self-Contained Artifacts & Interfaces"]
        UI["index.html + 7 pages/*.html + prep guide + widget<br/>Zero-CDN Strict-CSP Interactive Suite"]
        DOCS["docs/*.md + reading_series/01..07 (.md & .pdf)<br/>28 Vector SVG Plates (77 A4 Pages)"]
        CLI["scripts/cli.py<br/>Terminal Query & Simulation CLI"]
        SRV["scripts/dev_server.mjs & server.py<br/>127.0.0.1 Hardened HTTP + JSON API"]
    end

    DS1 & DS2 & DS3 & DS4 --> BHTML
    DS1 & DS2 & DS3 & DS4 --> BPDF
    DS1 & DS2 --> CLI
    SG --> KF --> DF --> CLI
    CO2 --> CLI
    BHTML --> UI
    BPDF --> DOCS
    UI & DOCS --> PROV
    UI & DS1 & DS2 & DS3 --> SRV
```

---

## 2. Coordinate Systems & Cartographic Projection

1. **Metric Engineering & Topology (`EPSG:28992` — Amersfoort / RD New):**
   - Cable lengths, substation snapping buffers (`SpatialGridIndex2D`), and feeder impedances ($R = r \cdot \ell$, $X = x \cdot \ell$) operate strictly in planar metric coordinates $(x_{\text{RD}}, y_{\text{RD}}) \in [40\,000, 280\,000] \times [300\,000, 620\,000]\text{ m}$.
2. **Geographic Boundary Verification (`EPSG:4326` — WGS84):**
   - All 119 substation records and 20 industrial clusters carry audited WGS84 coordinates validated via ray-casting point-in-multipolygon checks (with a $150\text{ m}$ municipal/coastal boundary tolerance) against Kadaster/CBS `provincie_gegeneraliseerd` (2024 WFS).
3. **True-Aspect Equirectangular SVG Projection ($\varphi_0 = 52.145^\circ\text{ N}$):**
   - Both [`src/build_interactive_html_demo.py`](./src/build_interactive_html_demo.py) and the client-side inverse telemetry HUD project $(\varphi, \lambda)$ using horizontal cosine scaling $\cos(52.145^\circ) \approx 0.6136642$, eliminating high-latitude east–west stretching across the Netherlands.

---

## 3. Mathematical & Electrical Solver Architecture

Implemented in [`src/enexis_graph_topology_pipeline.py`](./src/enexis_graph_topology_pipeline.py) with **zero mandatory third-party dependencies** (plus optional `numpy`/`pandas`/`geopandas`/`networkx`/`scipy` acceleration):

### 3.1 Multi-Root Radial Spanning Forest & Cyclomatic Identity
Enexis medium-voltage (`10 kV` / `20 kV`) rings are physically constructed as meshed graphs $G_{\text{phys}} = (V_{\text{MS}}, E_{\text{MS}})$ for $(N-1)$ restoration, but operated radially via normally open switches (*netopeningen*, $z_e = 0$). Connecting all primary substations $V_{\text{HS/MS}} \subset V_{\text{MS}}$ to a virtual TenneT/Enexis super-root $v_0$ yields $\hat{G}_{\text{phys}}$, where the exact number of open ring switches required to break all fundamental cycles is:

$$
\nu(\hat{G}_{\text{phys}}) = \lvert E_{\text{MS}} \rvert - \lvert V_{\text{MS}} \rvert + \lvert V_{\text{HS/MS}} \rvert = \lvert E_{\text{open}} \rvert
$$

### 3.2 Exact Radial AC Branch Power Flow (DistFlow)
Both [`solve_radial_distflow`](./src/enexis_graph_topology_pipeline.py) (Python) and `solveRadialDistFlowJS` (embedded in [`index.html`](./index.html)) solve the exact nonlinear Farivar & Low (2013) / Baran & Wu (1989) backward/forward sweep equations on $S_{\text{base}} = 10\text{ MVA}$ without dropping the quadratic series-loss term $\ell_{ij} = (P_{\text{recv}}^2 + Q_{\text{recv}}^2)/v_j$:

- **Backward Sweep (leaves $\rightarrow$ roots):**

  $$
  P_{\text{send}}(j) = P_{\text{recv}}(j) + r_{ij}\ell_{ij}, \qquad Q_{\text{send}}(j) = Q_{\text{recv}}(j) + x_{ij}\ell_{ij}
  $$

- **Forward Sweep (roots $\rightarrow$ leaves):**

  $$
  v_j = v_i - 2\left(r_{ij}P_{\text{send}}(j) + x_{ij}Q_{\text{send}}(j)\right) + (r_{ij}^2 + x_{ij}^2)\ell_{ij}
  $$

In the authored six-switch benchmark named after `Zwolle Hessenweg (ZLH)` and `Zwolle Frankhuis (ZLF)`, shifting the open switch from `E_TIE_4_5` to `E_RING_2_3` changes modeled cable utilization from **`112.8%` to `67.5%`**, $I^2R$ losses from **`204.0 kW` to `95.0 kW`**, and minimum voltage from **`0.9586 p.u.` to `0.9813 p.u.`**. This is a synthetic topology and loading scenario, not a verified Zwolle feeder or field result. Python/JavaScript numerical parity ($< 10^{-4}$) validates agreement between implementations, not the network assumptions. See the [engineering review](./docs/fact-check/engineering.md).

### 3.3 Process-$\text{CO}_2$-Corrected Industrial Triangulation
[`triangulate_facility_electrification_mw`](./src/enexis_graph_topology_pipeline.py) converts assumed fuel emissions and process parameters into electrical demand. Its equation uses emissions in kilograms and fuel factors in kilograms per gigajoule. The current cluster audit back-calculates emissions from authored MW inputs; it is a consistency exercise, not independent validation against NEa or MIDDEN records. Dataset-specific disclosure rules such as `10/20-regel` do not validate substituted estimates or provide a universal legal permission.

$$
E_{\text{fuel},k} = \frac{(1 - \psi_{\text{proc},k}) \cdot M_{\text{CO}_2,\text{total},k}}{\text{EF}_{\text{fuel},k}}, \qquad \Delta P_{\text{elec},k} = \max\left(\frac{E_{\text{fuel},k} \cdot \eta_{\text{th}}}{3.6 \cdot H_{\text{op}} \cdot \text{COP}_k},\; P_{\text{SDE++},k}\right)
$$

---

## 4. Client UI & Security Architecture

- **Zero External Runtime Dependencies:** [`index.html`](./index.html) and all seven standalone pages in [`pages/`](./pages) ([`pages/start.html`](./pages/start.html), [`pages/congestion_scale_dashboard.html`](./pages/congestion_scale_dashboard.html), [`pages/grid_congestion_nl.html`](./pages/grid_congestion_nl.html), [`pages/powerup_drenthe.html`](./pages/powerup_drenthe.html), [`pages/hackathon_winning_ideas.html`](./pages/hackathon_winning_ideas.html), [`pages/energy_market_nl.html`](./pages/energy_market_nl.html), and [`pages/grid_congestion_3d.html`](./pages/grid_congestion_3d.html)) embed all audited datasets, CSS design tokens, SVG cartography/charts, and JavaScript modules into self-contained offline-capable HTML5 documents (referencing locally bundled [`assets/vendor/framer-motion.js`](./assets/vendor/framer-motion.js)). The hackathon preparation guide ([`hackathon-idea-prep.html`](./hackathon-idea-prep.html)) is the one exception to single-file embedding: it loads its scripts, styles and data snapshots from [`hackathon-idea-prep/`](./hackathon-idea-prep), all local, so the file and folder must be copied together.
- **Strict Content Security Policy & Event Delegation:** Zero inline `on*=` event attributes appear anywhere in the DOM. All interactions route through centralized, keyboard-accessible event delegation (`src/html_delight_engine_js.py`).
- **Dual Hardened Local Servers:** [`scripts/dev_server.mjs`](./scripts/dev_server.mjs) (Node.js) and [`server.py`](./server.py) (Python) bind to `127.0.0.1` by default, attach strict `CSP`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `CORP`, and `COOP` headers, block dotfiles/path-traversal/source files with `403`, and expose read-only routes (`/`, `/pages/*`, `/start`, `/dashboard` or `/scale`, `/congestion`, `/powerup` or `/hackathon`, `/ideas` or `/winning-ideas`, `/market`, `/3d`, `/widget`, `/hackathon-idea-prep.html` with its `/hackathon-idea-prep/*` assets, `/api/health`, `/api/stations`, `/api/clusters`, `/api/provinces`, `/api/schema`, `/api/market`, `/api/congestion`, `/api/powerup`, `/api/ideas`).
