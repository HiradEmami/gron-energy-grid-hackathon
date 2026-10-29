# Automated Quality Gates & Verification Standard (`QUALITY-GATES.md`)

Every build and modification to the **Enexis Netbeheer Distribution Grid Congestion Research & Interactive GIS Suite** (`v2.2.0`) is verified against **12 deterministic automated quality gates (`QG-01` .. `QG-12`)** spanning repository structure, formal JSON Schemas, spatial geometry, power-flow physics, WCAG/CSP compliance, cryptographic provenance, and live HTTP server security.

---

## Master Quality Gate Matrix

| Gate | Domain & Verification Scope | Test Suite / Validator | Status |
| :--- | :--- | :--- | :---: |
| **QG-01** | **Project Structure & Governance Completeness** — Verifies presence of all canonical root configs, governance docs, `7` JSON Schemas, `pages/` (`6` standalone apps), `data/`, `docs/`, `docs/reading_series/` (`7` MD + `7` PDF), `assets/figures/` (`28` SVGs), `src/`, `scripts/`, `tests/`, `.well-known/security.txt`, and `.github/workflows/ci.yml`, with zero `__pycache__` clutter in root packages. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) | **PASS** |
| **QG-02** | **JSON Schema Draft 2020-12 Validation** — Validates all 119 typed rows of `enexis_hs_ms_stations_ip2026_matrix.csv`, all 20 typed rows of `enexis_grootverbruikers_industrial_clusters.csv`, `nl_provinces_pdok_cbs_2024.json`, `enexis_v2_data_schema_and_lineage.json`, `nl_grid_congestion_economics_and_solutions.json`, `powerup_drenthe_hackathon_tracks.json`, and `ASSET_PROVENANCE.json` against all `7` [`schemas/*.schema.json`](./schemas) contracts. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) | **PASS** |
| **QG-03** | **Relative Path Policy, Link Integrity & Zero-Leak Audit** — Verifies zero leaked local filesystem paths (`C:\Users\...`, `/Users/...`, `.gemini`, `file:///`) across all canonical root files and zero broken relative Markdown links across root and `docs/` documentation. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) | **PASS** |
| **QG-04** | **UTF-8 LF Line-Ending & `.editorconfig` Hygiene** — Enforces LF-only (`\n`) line endings and trailing newline invariants across all canonical source, data, schema, HTML, and Markdown files. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-05** | **Cryptographic Provenance (`ASSET_PROVENANCE.json`)** — Verifies exact SHA-256 digests and byte lengths across all 10 tracked datasets, compiled UI bundles, monographs, and solver modules. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) | **PASS** |
| **QG-06** | **Spatial Point-in-Polygon & PDOK Coordinate Integrity** — Verifies `119/119` HS/MS stations and `20/20` industrial clusters lie inside their declared Kadaster/CBS 2024 province multi-polygons, `EPSG:28992` bounds, co-located `Vierverlaten 10/20` coordinates, and `ZLH`/`ZLF` solver coordinate sync. | [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-07** | **Referential Integrity & TSO/GDS Attribution** — Verifies 100% station-code referential match between `clusters.csv` and `stations.csv`, explicit `grid_operator_domain` classification, `10/20-regel` range attribution, and zero stale `v1` figures. | [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-08** | **Exact Enexis IP 2026–2035 Scarcity, MW Deficit & Flex Math** — Verifies exact MW deficit sums (`1,252.6 MW` in 2026 $\rightarrow$ `2,852.8 MW` in 2035), directional MWh flexibility sums (`596,385 MWh` in 2026), and `Bijlage 10.4` TSO/DSO coupling (`82/83` and `33/36`). | [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-09** | **Multi-Root Graph Topology, Exact AC DistFlow & $\text{CO}_2$ Physics** — Unit-tests `SpatialGridIndex2D`, cyclomatic identity $\nu(\hat{G}_{\text{phys}}) = |E_{\text{open}}|$, Farivar–Low AC DistFlow power conservation, 6-switch Zwolle reconfiguration (`112.8%` $\rightarrow$ `67.5%`), process-$\text{CO}_2$ bias avoidance (`49.8 MW_e`), and `scripts/cli.py`. | [`tests/test_topology_and_distflow.py`](./tests/test_topology_and_distflow.py) & [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-10** | **Offline Self-Containment, Strict CSP & WCAG 2.2 AA Accessibility** — Verifies zero external `<script src>` / `<link href>` / CDN URLs, `0` inline `on*=` attributes, valid JS syntax via `node --check`, ARIA tablist/modal/switch roles, keyboard navigation, and `prefers-reduced-motion` support across [`index.html`](./index.html) and [`assets/enexis_congestion_map_inline_widget.html`](./assets/enexis_congestion_map_inline_widget.html). | [`tests/test_delight_and_motion.test.mjs`](./tests/test_delight_and_motion.test.mjs) & [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-11** | **50-Item Interactive Runtime, JS DistFlow Parity & Export Studio (`node:vm`)** — Executes the full standalone client runtime inside a deterministic headless DOM harness, verifying Python-vs-JS AC DistFlow parity, omnibox, roving arrow-key navigation, 6 export formats, 2 MB file-import guard, themes, RD coordinate HUD, and fault recovery. | [`tests/test_delight_and_motion.test.mjs`](./tests/test_delight_and_motion.test.mjs) | **PASS** |
| **QG-12** | **Dual Node.js & Python HTTP Server E2E Security Parity** — Spins up both [`scripts/dev_server.mjs`](./scripts/dev_server.mjs) and [`server.py`](./server.py) on ephemeral loopback ports and verifies `200 OK` UI/API routes, `/.well-known/security.txt`, strict security headers (`CSP`, `nosniff`, `DENY`, `CORP`, `COOP`), `403` on traversal/dotfiles/source files, and `405` on non-`GET`/`HEAD` methods. | [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) | **PASS** |

---

## Running the Verification Suite

```bash
# Run the complete offline quality gate (QG-01 through QG-12)
npm run quality:gate

# Run individual layers
npm run validate        # Repository hygiene, JSON Schemas, links & SHA-256 provenance
npm run test:python     # Python topology, DistFlow, CLI & 8-gate adversarial suite
npm run test:node       # Node.js headless DOM/VM suite + live Node/Python HTTP server E2E

# Optional online check: verify HTTP 200 status across all 105 external primary-source URLs
npm run test:live-urls
```
