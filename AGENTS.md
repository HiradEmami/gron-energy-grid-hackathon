# Agent & Automation Instructions (`AGENTS.md`)

Follow these workspace rules whenever modifying or auditing this repository:

1. **Canonical Single-Source Layout:**
   - Work strictly in the canonical root directories: [`pages/`](./pages), [`data/`](./data), [`src/`](./src), [`docs/`](./docs) (including [`docs/reading_series/`](./docs/reading_series)), [`schemas/`](./schemas), [`scripts/`](./scripts), [`assets/`](./assets) (including [`assets/figures/`](./assets/figures)), and [`tests/`](./tests). Keep [`index.html`](./index.html) as the sole `.html` file on root; all other standalone pages belong under [`pages/`](./pages).
   - Legacy historical snapshot folders (`v-1/` and `v2/`) have been retired; all builds compile directly from canonical `src/` and `data/` via `npm run build` (`python -B scripts/build.py`).

2. **Reproducible Builds & Zero Bytecode Clutter:**
   - Always invoke Python with `-B` (or `PYTHONDONTWRITEBYTECODE=1`) so `__pycache__` directories do not pollute `src/`, `scripts/`, or `tests/`.
   - Regenerate [`index.html`](./index.html), [`pages/*.html`](./pages), [`data/enexis_v2_data_schema_and_lineage.json`](./data/enexis_v2_data_schema_and_lineage.json), [`docs/Data_Schema_Lineage_and_Solutions_Leads.md`](./docs/Data_Schema_Lineage_and_Solutions_Leads.md), and [`ASSET_PROVENANCE.json`](./ASSET_PROVENANCE.json) via:
     ```bash
     npm run build
     ```

3. **Strict Portability, CSP & Line-Ending Invariants:**
   - **Zero local paths:** Never write `C:\Users\...`, `/Users/...`, `.gemini`, or `file:///` URLs into canonical root files. Use portable repo-relative paths.
   - **Zero external CDNs / inline handlers:** Keep [`index.html`](./index.html) and [`assets/enexis_congestion_map_inline_widget.html`](./assets/enexis_congestion_map_inline_widget.html) 100% offline-capable with `0` inline `on*=` attributes.
   - **LF line endings:** Keep all text/code/data files in UTF-8 with `LF` (`\n`) line endings.

4. **Mandatory Verification Gate:**
   - Before completing any task, run:
     ```bash
     npm run quality:gate
     ```
   - All 12 quality gates (`QG-01` .. `QG-12`) must exit `0`.
