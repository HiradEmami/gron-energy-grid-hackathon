# Agent & Automation Instructions (`AGENTS.md`)

Follow these workspace rules whenever modifying or auditing this repository:

1. **Canonical Single-Source Layout:**
   - Work in the canonical root directories: [`pages/`](./pages), [`data/`](./data), [`src/`](./src), [`docs/`](./docs) (including [`docs/reading_series/`](./docs/reading_series)), [`schemas/`](./schemas), [`scripts/`](./scripts), [`assets/`](./assets) (including [`assets/figures/`](./assets/figures)), and [`tests/`](./tests).
   - Explicit user-requested exception: [`hackathon-idea-prep.html`](./hackathon-idea-prep.html) is the second permitted root HTML entry, alongside [`index.html`](./index.html). All preparation-specific source, assets, data and tests belong in [`hackathon-idea-prep/`](./hackathon-idea-prep). Other standalone pages remain under [`pages/`](./pages).
   - Explicit user-requested exception: [`hackathon-solution-draft/`](./hackathon-solution-draft) holds the three runnable solution drafts and their HTML presentations, one folder per idea. It is self-contained and not compiled by `npm run build`: the build only normalizes its line endings and stamps the site navigation (header, Next card, nav phrases, `shared/site-nav.css`) between `site-nav` marker comments via `src/stamp_site_nav.py`, which `tests/test_site_nav.py` checks for drift; regenerate its data with `python -B hackathon-solution-draft/build_data.py`. QG-01..04 scan it, and its tests run in `npm run quality:gate`.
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

5. **GitHub Actions Are Temporarily Off:**
   - On the owner's instruction (2026-11-02), [`ci.yml`](./.github/workflows/ci.yml) and [`pages.yml`](./.github/workflows/pages.yml) have no automatic triggers, so nothing runs on GitHub and nothing is published. Do not restore the triggers, run these workflows or add new ones until the owner explicitly says so. The local gate above stays mandatory.
