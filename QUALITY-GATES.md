# Automated Quality Gates & Verification Standard (`QUALITY-GATES.md`)

Every build and modification to the **Enexis Netbeheer Distribution Grid Congestion Research & Interactive GIS Suite** (`v2.2.0`) is checked against **12 automated quality gates (`QG-01` .. `QG-12`)** covering repository structure, schemas, selected geometry and model properties, accessibility features, CSP, file integrity and server behavior.

These gates do not certify factual accuracy, legal compliance, surveyed coordinates, real-world model validity or complete WCAG conformance. See the separate [fact-check report](./docs/fact-check/FINAL_REPORT.md). Evidence regression tests preserve claim dispositions, reconciliation and corrected year selection; toy-model parity is not field validation.

---

## Master Quality Gate Matrix

| Gate | Domain & Verification Scope | Test Suite / Validator | Status |
| :--- | :--- | :--- | :---: |
| **QG-01** | **Project Structure & Governance Completeness** — Verifies presence of all canonical root configs, governance docs, `8` JSON Schemas, `pages/` (`7` standalone apps), `data/`, `docs/`, `docs/reading_series/` (`7` MD + `7` PDF), `assets/figures/` (`28` SVGs), `src/`, `scripts/`, `tests/`, `.well-known/security.txt`, and `.github/workflows/ci.yml`, exactly two root HTML entry points (`index.html` and `hackathon-idea-prep.html`), and zero `__pycache__` clutter in root packages. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) | **PASS** |
| **QG-02** | **JSON Schema Draft 2020-12 Validation** — Validates all 119 typed rows of `enexis_hs_ms_stations_ip2026_matrix.csv`, all 20 typed rows of `enexis_grootverbruikers_industrial_clusters.csv`, `nl_provinces_pdok_cbs_2024.json`, `enexis_v2_data_schema_and_lineage.json`, `nl_grid_congestion_economics_and_solutions.json`, `powerup_drenthe_hackathon_tracks.json`, `powerup_winning_ideas.json`, and `ASSET_PROVENANCE.json` against all `8` [`schemas/*.schema.json`](./schemas) contracts. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) | **PASS** |
| **QG-03** | **Relative Path Policy, Link Integrity, KaTeX Math Hygiene & Zero-Leak Audit** — Verifies zero leaked local filesystem paths (`C:\Users\...`, `/Users/...`, `.gemini`, `file:///`) across all canonical root files, zero broken relative Markdown links, and 100% strict GFM-safe KaTeX math syntax (`$...$` / `$$...$$`) across all Markdown files. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) | **PASS** |
| **QG-04** | **UTF-8 LF Line-Ending & `.editorconfig` Hygiene** — Enforces LF-only (`\n`) line endings and trailing newline invariants across all canonical source, data, schema, HTML, and Markdown files. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-05** | **Cryptographic Provenance (`ASSET_PROVENANCE.json`)** — Verifies exact SHA-256 digests and byte lengths across all tracked datasets, compiled UI bundles, monographs, PDF volumes, and solver modules. | [`scripts/quality_gate.mjs`](./scripts/quality_gate.mjs) & [`tests/test_project_structure.test.mjs`](./tests/test_project_structure.test.mjs) | **PASS** |
| **QG-06** | **Spatial Point-in-Polygon & PDOK Coordinate Integrity** — Verifies `119/119` HS/MS stations and `20/20` industrial clusters lie inside their declared Kadaster/CBS 2024 province multi-polygons, `EPSG:28992` bounds, co-located `Vierverlaten 10/20` coordinates, and `ZLH`/`ZLF` solver coordinate sync. | [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-07** | **Referential Integrity & TSO/GDS Attribution** — Verifies 100% station-code referential match between `clusters.csv` and `stations.csv`, explicit `grid_operator_domain` classification, `10/20-regel` range attribution, and zero stale `v1` figures. | [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-08** | **Exact Enexis IP 2026–2035 Scarcity, MW Deficit & Flex Math** — Verifies exact MW deficit sums (`1,252.6 MW` in 2026 $\rightarrow$ `2,852.8 MW` in 2035), directional MWh flexibility sums (`596,385 MWh` in 2026), and `Bijlage 10.4` TSO/DSO coupling (`82/83` and `33/36`). | [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
| **QG-09** | **Multi-Root Graph Topology, Exact AC DistFlow & $\text{CO}_2$ Physics** — Unit-tests `SpatialGridIndex2D`, cyclomatic identity $\nu(\hat{G}_{\text{phys}}) = \lvert E_{\text{open}} \rvert$, Farivar–Low AC DistFlow power conservation, 6-switch Zwolle reconfiguration (`112.8%` $\rightarrow$ `67.5%`), process-$\text{CO}_2$ bias avoidance ($49.8\text{ MW}_{\text{e}}$), and `scripts/cli.py`. | [`tests/test_topology_and_distflow.py`](./tests/test_topology_and_distflow.py) & [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) | **PASS** |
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
npm run test:python     # Python topology, DistFlow, CLI, 8-gate adversarial suite, fact-check evidence, review aggregation & PDF math
npm run test:node       # Node.js headless DOM/VM suite, prep-guide model tests + live Node/Python HTTP server E2E

# Optional online check: verify HTTP 200 status across all 105 external primary-source URLs
npm run test:live-urls
```

### Optional real-browser reviews

The layout and interaction scripts [`tests/ui_*.js`](./tests) and [`hackathon-idea-prep/tests/browser-check.js`](./hackathon-idea-prep/tests/browser-check.js) are not part of `npm run quality:gate`. Each is an `async (page) => { ... }` snippet for the Playwright CLI's `playwright-cli run-code` command, which `npm install` does not provide.

1. Start the local server with `npm start`; the `tests/ui_*.js` scripts load pages from `http://127.0.0.1:8765`.
2. From `tests/`, run `playwright-cli run-code --filename=<script>.js`.
3. For the preparation guide, open it in a Playwright CLI session first, then run `playwright-cli -s=prep run-code --filename=browser-check.js` from `hackathon-idea-prep/tests/`. It saves screenshots to `hackathon-idea-prep/qa/`.
4. If the CLI writes snapshot files into the repository, run `npm run build` afterwards to normalize their line endings.
