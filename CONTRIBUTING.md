# Contributing Guide (`CONTRIBUTING.md`)

Thank you for contributing to the **Enexis Netbeheer Distribution Grid Congestion Research & Interactive GIS Suite**. Every dataset row, mathematical model, and UI visualization in this repository is governed by strict primary-source traceability and automated verification gates.

---

## 1. Development Environment

No third-party package installation is required to build, serve, or test the canonical project:

- **Python `>= 3.10`** (`3.12` pinned in [`.python-version`](./.python-version))
- **Node.js `>= 20.0.0`** (`20` pinned in [`.nvmrc`](./.nvmrc))

Optional geospatial scientific libraries (`numpy`, `pandas`, `geopandas`, `shapely`, `networkx`, `scipy`) can be installed in a virtual environment when running raw GIS shapefile planarization:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# POSIX: source .venv/bin/activate
pip install -e ".[geospatial,dev]"
```

---

## 2. Core Engineering Invariants

1. **100% Primary-Source Traceability:**
   - Any addition or update to [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](./data/enexis_hs_ms_stations_ip2026_matrix.csv) or [`data/enexis_grootverbruikers_industrial_clusters.csv`](./data/enexis_grootverbruikers_industrial_clusters.csv) must cite its authoritative Dutch institutional source (Enexis *Investeringsplan*, Enexis *Congestieonderzoeken*, Kadaster/PDOK `BAG`/`NWB`/`CBS`, PBL/TNO MIDDEN, NEa EU-ETS, RVO PRTR/SDE++, or ACM decisions).
   - Station and cluster coordinates must fall inside their declared province polygon in [`data/nl_provinces_pdok_cbs_2024.json`](./data/nl_provinces_pdok_cbs_2024.json) and pass [`schemas/stations-row.schema.json`](./schemas/stations-row.schema.json) / [`schemas/industrial-clusters-row.schema.json`](./schemas/industrial-clusters-row.schema.json).

2. **Reproducible Compilation (`scripts/build.py`):**
   - Never hand-edit generated files:
     - **Pages:** [`index.html`](./index.html), [`pages/*.html`](./pages), and [`hackathon-idea-prep.html`](./hackathon-idea-prep.html) with `hackathon-idea-prep/data.js` and `hackathon-idea-prep/data/`.
     - **Documents and figures:** [`docs/reading_series/*.md`](./docs/reading_series) and `*.pdf`, [`docs/Data_Schema_Lineage_and_Solutions_Leads.md`](./docs/Data_Schema_Lineage_and_Solutions_Leads.md), [`docs/Dutch_Energy_Industry_and_Market_Structure.md`](./docs/Dutch_Energy_Industry_and_Market_Structure.md), [`docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`](./docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md), and [`assets/figures/*.svg`](./assets/figures).
     - **Datasets:** every `.json` file in [`data/`](./data) except [`data/nl_provinces_pdok_cbs_2024.json`](./data/nl_provinces_pdok_cbs_2024.json), including [`data/fact_check_claims.json`](./data/fact_check_claims.json) and the `data/hackathon_review_votes*.json` panel aggregates.
     - **Manifest:** [`ASSET_PROVENANCE.json`](./ASSET_PROVENANCE.json).
   - Instead, edit the modular source files in [`src/`](./src), the CSV and province source data in [`data/`](./data), or the guide's sources in [`hackathon-idea-prep/`](./hackathon-idea-prep), and run:
     ```bash
     npm run build
     ```

3. **Zero External CDNs & Strict CSP:**
   - [`index.html`](./index.html) and [`assets/enexis_congestion_map_inline_widget.html`](./assets/enexis_congestion_map_inline_widget.html) must work 100% offline with `0` external `<script>`, `<link>`, font, or tile requests, and `0` inline `on*=` event attributes.

4. **Portable Repo-Relative Paths & LF Line Endings:**
   - Never commit machine-local paths (`C:\Users\...`, `/Users/...`, `file:///`) in source code, tests, or documentation.
   - All text files use UTF-8 encoding with `LF` (`\n`) line endings as enforced by [`.editorconfig`](./.editorconfig), [`.gitattributes`](./.gitattributes), and `scripts/build.py`.

5. **Single Canonical Source of Truth:**
   - All datasets (`data/`), solvers & compilers (`src/`), visual figures (`assets/figures/`), interactive HTML apps, and Markdown/PDF monographs (`docs/` and `docs/reading_series/`) live directly on the canonical root and compile deterministically via `npm run build`.

---

## 3. Pre-Submission Checklist

Before opening a pull request or finalizing changes, verify that all gates pass with zero warnings:

```bash
npm run build
npm run quality:gate
```
