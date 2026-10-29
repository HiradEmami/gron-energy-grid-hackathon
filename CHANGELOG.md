# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).

---

## [2.2.0] - 2026-10-29

### Added
- **Winning Hackathon Ideas Lab, Jury Win-Probability Simulator & 30-Hour Blueprints (`pages/hackathon_winning_ideas.html`, `data/powerup_winning_ideas.json`, `schemas/winning-ideas.schema.json`):** Added `10` high-win-probability flagship hackathon concepts (`WIN-01..WIN-10`, `2` per official PowerUp Drenthe Challenge Track `TRK-01..05`) with interactive 5-dimension Jury + Blue-Ocean + Team-Synergy ranking, SVG Win-Score vs. 30h-MVP Quadrant Matrix, 5-axis Jury Radar, 30-hour sprint execution plans, second-by-second 120s `.MP4` video storyboards, 4-minute live Jury Q&A defenses, and Friday `16:00` readiness checklist (`/ideas`, `/winning-ideas`, `/api/ideas`).
- **PowerUp Drenthe (`12–13 Nov 2026`) Hackathon Hub & Track 5 *DON-Regio Beslismodel* (`pages/powerup_drenthe.html`, `data/powerup_drenthe_hackathon_tracks.json`, `schemas/powerup-drenthe.schema.json`):** Added an interactive 5-Track Challenge Coverage & Gap Matrix (`68.4%` weighted readiness), an official Kadaster/CBS PDOK `Drenthe + Overijssel` (`43`-station, `21` DON-core, `N.V. RENDO` Hoogeveen `HGV` & Steenwijk `SW` *net-op-net* enclave) smart prioritization *beslismodel* across `10` municipal work packages (`DON-01..DON-10`, `+192.3 MW` unlocked, `21,900` homes), interactive 30-hour sprint timetable, HackPack `v0.8` vs. H1-2026 baseline reconciliation, and Golden Ticket Pubquiz trainer (`/powerup`, `/hackathon`, `/api/powerup`).
- **National Congestion Economics, Cost & Scale Bento & MCDA Top-5 Portfolio (`pages/congestion_scale_dashboard.html`, `pages/grid_congestion_nl.html`, `pages/grid_congestion_3d.html`, `data/nl_grid_congestion_economics_and_solutions.json`, `schemas/congestion-economics.schema.json`):** Added the `€10B–€40B/yr` (`€25.0B` central) welfare cost decomposition, `75.98 GW` gross vs. `~12–16 GW` net queue funnel, `6`-country transferability benchmarks (`DE`, `AU`, `UK`, `BE`, `SE/NO`, `US`), `12`-intervention NL scorecard, `5`-criteria MCDA Top-5 simulator (`≤52%` non-copper peak relief ceiling), `28`-entry `CNG-01..CNG-28` evidence ledger (`76` total verified claims), and 60-FPS WebGL 3D Digital Twin (`/dashboard`, `/congestion`, `/3d`, `/api/congestion`).
- **Dutch Energy Industry, EDSN & Market-Share Interactive Guide (`pages/energy_market_nl.html` & Tab `09` in `index.html`) + Hero Starting Portal (`pages/start.html`):** Added a comprehensive, trilingual (`nl` | `en` | `en-nl`), 5-theme visual guide covering Dutch energy sector unbundling (*Wet VET* & 1 Jan 2026 *Energiewet*, *Kleinverbruik* $\le 3\times 80\text{ A}$ vs. *Grootverbruik* $>3\times 80\text{ A}$), **EDSN & MFFBAS** (`C-AR`, 1 May 2026 `Allocatie 2.0` / `cSMA` 15-minute settlement, `P4/MV`, `CER`, `GOPACS` / `MLOEA`), regulated grid operators, retail suppliers, electricity producers, graphical SVG market-share distributions, an interactive 24-entity directory, and a standalone 12-province Hero starting portal (`pages/start.html` / `/start`).
- **Companion Monographs, JSON Datasets & Server Routes:** Added [`docs/Dutch_Energy_Industry_and_Market_Structure.md`](./docs/Dutch_Energy_Industry_and_Market_Structure.md), [`docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`](./docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md), [`data/nl_energy_market_and_edsn.json`](./data/nl_energy_market_and_edsn.json), and `/start` + `/dashboard` + `/congestion` + `/powerup` + `/market` + `/3d` endpoints across both [`scripts/dev_server.mjs`](./scripts/dev_server.mjs) and [`server.py`](./server.py).
- **Round 3 Evidence, 112-Term Trilingual Glossary & Forensic Remediations:** Expanded Solutions Catalog to **33** entries (`SOL-01..12`, `TRL-01..12`, `RND-01..09`), Audit Ledger to **48** core + **28** macro/benchmark = **76** primary-source claims, and Glossary to **112** trilingual terms; upgraded all `119` station coordinates in [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](./data/enexis_hs_ms_stations_ip2026_matrix.csv) to **100% OpenStreetMap HV/MS physical switchyard footprints** (`0.0 m` parcel error) with explicit `Tekort MS velden` (`12` stations), `NB-MSK-i1` (`120th` station), and `6` `Coteq`/`RENDO` enclave markers; fixed `solve_radial_distflow()` per-tree nominal voltage base (`10 kV` vs `20 kV`), `nx.MultiGraph` + `MultiLineString` T-joint preservation, electrolyzer `cop >= 0.50`, `evaluate_reconfiguration_guardrails()`, `audit_industrial_clusters_triangulation()`, and `simulate_iec60076_dunkelflaute_aging()` (`IEC 60076-7` `72 h` *Dunkelflaute* aging ODE).
- **7-Volume Illustrated Research & Print Reading Series (`docs/reading_series/` & `assets/figures/`):** Added `7` Markdown volumes paired 1:1 with `7` matching A4 vector PDFs (`77` pages total) and `28` bespoke geospatial maps, architectures, and physics infographics (`fig01` .. `fig28`), plus retired redundant historical `v-1/` and `v2/` snapshot folders in favor of a single canonical `v2.2.0` workspace.

---

## [2.1.0] - 2026-10-25

### Added
- **Canonical Root Repository Organization:** Promoted datasets ([`data/`](./data)), research & audit monographs ([`docs/`](./docs)), modular Python graph/DistFlow/UI compiler package ([`src/`](./src)), embeddable map widget ([`assets/`](./assets)), and standalone workbench ([`index.html`](./index.html)) into a clean, portable root workspace while preserving historical `./v-1` and `./v2` snapshots.
- **Packaging, Tooling & CI Configurations:** Added [`package.json`](./package.json), [`pyproject.toml`](./pyproject.toml), [`.editorconfig`](./.editorconfig), [`.gitattributes`](./.gitattributes), [`.gitignore`](./.gitignore), [`.nvmrc`](./.nvmrc), [`.python-version`](./.python-version), [`.env.example`](./.env.example), [`.well-known/security.txt`](./.well-known/security.txt), and GitHub Actions workflow [`.github/workflows/ci.yml`](./.github/workflows/ci.yml).
- **Formal JSON Schemas (Draft 2020-12):** Added [`schemas/stations-row.schema.json`](./schemas/stations-row.schema.json), [`schemas/industrial-clusters-row.schema.json`](./schemas/industrial-clusters-row.schema.json), [`schemas/provinces-geojson.schema.json`](./schemas/provinces-geojson.schema.json), [`schemas/data-lineage.schema.json`](./schemas/data-lineage.schema.json), and [`schemas/asset-provenance.schema.json`](./schemas/asset-provenance.schema.json).
- **Hardened Local Preview Servers & CLI:** Added [`scripts/dev_server.mjs`](./scripts/dev_server.mjs) (Node.js) and [`server.py`](./server.py) (Python stdlib) with 100% route and OWASP security-header parity (`/`, `/widget`, `/api/health`, `/api/stations`, `/api/clusters`, `/api/provinces`, `/api/schema`), plus [`scripts/cli.py`](./scripts/cli.py) for terminal queries and AC DistFlow / process-$\text{CO}_2$ simulations.
- **Governance, Compliance & Cryptographic Provenance Suite:** Added [`ARCHITECTURE.md`](./ARCHITECTURE.md), [`QUALITY-GATES.md`](./QUALITY-GATES.md), [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`SECURITY.md`](./SECURITY.md), [`PRIVACY.md`](./PRIVACY.md), [`ACCESSIBILITY.md`](./ACCESSIBILITY.md), [`ASSET_PROVENANCE.md`](./ASSET_PROVENANCE.md), [`ASSET_PROVENANCE.json`](./ASSET_PROVENANCE.json), [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md), [`AGENTS.md`](./AGENTS.md), and [`LICENSE`](./LICENSE).
- **Expanded Multi-Layer Test Suite (`tests/`):** Added [`tests/test_topology_and_distflow.py`](./tests/test_topology_and_distflow.py) (unit tests for `SpatialGridIndex2D`, Kruskal spanning forest, exact AC DistFlow power balance, process-$\text{CO}_2$ triangulation, and CLI) and [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) (JSON Schema compliance, relative-link & zero-leak audit, SHA-256 provenance, and live Node/Python HTTP server E2E security tests).

### Changed
- Eliminated all machine-local absolute paths (`file:///...` and `C:\Users\...`) across canonical root documentation, build scripts, and test suites in favor of portable repository-relative paths.
- Separated offline deterministic CI checks (`npm run quality:gate`) from optional live external URL checks (`npm run test:live-urls`) for fast, hermetic offline execution.

---

## [2.0.0] - 2026-10-25 (Superseded by Canonical Root)

### Added
- **Two-Round Adversarial Audit Remediation (`29/29` findings resolved):** Full primary-source transcription of **119 HS/MS station bottleneck records** (`Bijlage 10.2–10.6` of Enexis *Investeringsplan 2026–2035*) and **20 industrial clusters** with `grid_operator_domain` and `10/20-regel` ranges.
- **Official Kadaster / CBS PDOK Spatial Geometry:** Embedded 12 Dutch province multi-polygons (`gebiedsindelingen:provincie_gegeneraliseerd` 2024 WFS) and verified PDOK `BAG`/`NWB` station & cluster coordinates in `EPSG:4326` and `EPSG:28992`.
- **Exact Farivar–Low Radial AC DistFlow Solver:** Upgraded both Python (`solve_radial_distflow`) and in-browser JS (`solveRadialDistFlowJS`) solvers on the 6-switch `Zwolle Hessenweg (ZLH)` $\leftrightarrow$ `Zwolle Frankhuis (ZLF)` ring.
- **7-Tab Offline Interactive HTML Workbench:** Added Data Schema (`65` columns), Solutions Catalog (`21` entries across 3 maturity tiers), and Primary-Source Audit Ledger (`36` HTTP-200 verified entries) with strict CSP, keyboard choreography, and multi-format export studio.

---

## [1.0.0] - 2026-10-24 (Superseded by Canonical Root)

### Added
- Initial research monograph (`Enexis_Grid_Congestion_Technical_Report_v1.md`), baseline station and industrial cluster CSV matrices, and initial graph topology & triangulation prototype (`enexis_graph_topology_pipeline.py`).
