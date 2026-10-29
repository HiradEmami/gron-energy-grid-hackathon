# Asset & Dataset Provenance (`ASSET_PROVENANCE.md`)

All datasets, cartographic boundaries, compiled HTML workbenches, and technical monographs in this repository have deterministic lineage and cryptographic SHA-256 verification recorded in [`ASSET_PROVENANCE.json`](./ASSET_PROVENANCE.json).

---

## Primary-Source Dataset Lineage

| Path | Rows × Cols | CRS | Authoritative Institutional Source | License / Reuse Basis |
| :--- | :---: | :--- | :--- | :--- |
| [`data/enexis_hs_ms_stations_ip2026_matrix.csv`](./data/enexis_hs_ms_stations_ip2026_matrix.csv) | `119 × 30` | `EPSG:4326` & `EPSG:28992` | **Enexis Netbeheer B.V.** *Definitief Investeringsplan 2026–2035* (`Bijlage 10.2–10.6`, peildatum `2026-01-01`, pub. `2026-04-23`) + **Kadaster PDOK** Locatieserver v3.1 (`BAG`/`NWB`) | Dutch Open Data / Public Regulatory Filing (*Energiewet* / ACM) + CC0/CC-BY 4.0 (PDOK) |
| [`data/enexis_grootverbruikers_industrial_clusters.csv`](./data/enexis_grootverbruikers_industrial_clusters.csv) | `20 × 22` | `EPSG:4326` & `EPSG:28992` | **PBL / TNO** MIDDEN database, **NEa** EU-ETS Registry, **RVO** Emissieregistratie (PRTR) & SDE++ awards, **CES 3.0** / provincial *pMIEK* filings + **Kadaster PDOK** | CC-BY 4.0 / Dutch *Wet hergebruik van overheidsinformatie (Who)* |
| [`data/nl_provinces_pdok_cbs_2024.json`](./data/nl_provinces_pdok_cbs_2024.json) | `12 provinces` | `EPSG:4326` | **Kadaster / Centraal Bureau voor de Statistiek (CBS)** *Gebiedsindelingen 2024 WFS* (`provincie_gegeneraliseerd`) | CC-BY 4.0 / CC0 1.0 (CBS & Kadaster PDOK) |
| [`data/enexis_v2_data_schema_and_lineage.json`](./data/enexis_v2_data_schema_and_lineage.json) | `4 datasets / 65 cols` | Multi-CRS | Deterministically compiled by [`src/build_interactive_html_demo.py`](./src/build_interactive_html_demo.py) from [`src/html_schema_and_solutions_assets.py`](./src/html_schema_and_solutions_assets.py) | MIT |
| [`data/nl_energy_market_and_edsn.json`](./data/nl_energy_market_and_edsn.json) | `24 entities + 5 distributions` | `EPSG:4326` (DSO Map) | **EDSN B.V.**, **MFFBAS**, **ACM** *Energiemonitor*, **CBS StatLine** (2025 132.0 TWh balance), **Netbeheer Nederland**, and corporate annual filings — compiled by [`src/build_energy_market_page.py`](./src/build_energy_market_page.py) | MIT / CC-BY 4.0 |
| [`data/nl_grid_congestion_economics_and_solutions.json`](./data/nl_grid_congestion_economics_and_solutions.json) | `4 channels + 6 benchmarks + Top-5 + 28 claims` | National & 6 Macro-Regions | **Ecorys**, **TNO**, **CE Delft**, **CPB**, **IBO Netcongestie**, **ACM**, **NBNL / TenneT / RVO LAN** — compiled by [`src/build_congestion_page.py`](./src/build_congestion_page.py) | MIT / CC-BY 4.0 |
| [`data/powerup_drenthe_hackathon_tracks.json`](./data/powerup_drenthe_hackathon_tracks.json) | `5 tracks + 43 stations + 10 DON WPs` | `EPSG:4326` & `EPSG:28992` | **PowerUp Drenthe** *HackPack Versie 0.8*, **TenneT / Enexis / N.V. RENDO** (*DON-regio* Drents Overijsselse Netversterking), **Enexis** *Investeringsplan 2026–2035* — compiled by [`src/build_powerup_drenthe_page.py`](./src/build_powerup_drenthe_page.py) | MIT / CC-BY 4.0 |
| [`data/powerup_winning_ideas.json`](./data/powerup_winning_ideas.json) | `10 blueprints + 6 presets + 8 checks` | Multi-Track (`TRK-01..05`) | **PowerUp Drenthe** *Jury Rubric (`JURY-01..03`)*, *Energiewet 2026*, **ACM** *Prioriteringskader & GOTORK*, **PDOK / AERIUS** & **Enexis** *IP 2026–2035* — compiled by [`src/build_hackathon_ideas_page.py`](./src/build_hackathon_ideas_page.py) | MIT / CC-BY 4.0 |

---

## Compiled Deliverables & Cryptographic Verification

Running `npm run build` (`python -B scripts/build.py`) regenerates:
1. [`index.html`](./index.html) — Root 10-tab GIS, AC DistFlow, Dutch Energy Market & Network Congestion suite
2. [`pages/start.html`](./pages/start.html), [`pages/congestion_scale_dashboard.html`](./pages/congestion_scale_dashboard.html), [`pages/grid_congestion_nl.html`](./pages/grid_congestion_nl.html), [`pages/energy_market_nl.html`](./pages/energy_market_nl.html), [`pages/grid_congestion_3d.html`](./pages/grid_congestion_3d.html) & [`pages/powerup_drenthe.html`](./pages/powerup_drenthe.html) — Organized standalone interactive pages, Cost & Scale Bento Dashboard, 3D WebGL Digital Twin & PowerUp Drenthe 2026 Hackathon Hub
3. [`data/enexis_v2_data_schema_and_lineage.json`](./data/enexis_v2_data_schema_and_lineage.json), [`data/nl_energy_market_and_edsn.json`](./data/nl_energy_market_and_edsn.json), [`data/nl_grid_congestion_economics_and_solutions.json`](./data/nl_grid_congestion_economics_and_solutions.json) & [`data/powerup_drenthe_hackathon_tracks.json`](./data/powerup_drenthe_hackathon_tracks.json) — Formal data dictionaries, market-share, congestion economics & DON-regio hackathon payloads
4. [`docs/Data_Schema_Lineage_and_Solutions_Leads.md`](./docs/Data_Schema_Lineage_and_Solutions_Leads.md), [`docs/Dutch_Energy_Industry_and_Market_Structure.md`](./docs/Dutch_Energy_Industry_and_Market_Structure.md) & [`docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`](./docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md) — Companion Markdown monographs
5. `docs/reading_series/01_...md` .. `07_...md` & matching `01_...pdf` .. `07_...pdf` (`77` A4 pages + `28` vector GIS/engineering SVG plates in `assets/figures/`) — 7-Volume Visual Research & Print Reading Series compiled by [`src/build_reading_series.py`](./src/build_reading_series.py) and [`src/build_visual_figures.py`](./src/build_visual_figures.py)
6. [`ASSET_PROVENANCE.json`](./ASSET_PROVENANCE.json) — Machine-readable SHA-256 digests and exact byte sizes

Running `npm run validate` (`node scripts/quality_gate.mjs`) recomputes SHA-256 hashes from disk and fails if any tracked file diverges from [`ASSET_PROVENANCE.json`](./ASSET_PROVENANCE.json).
