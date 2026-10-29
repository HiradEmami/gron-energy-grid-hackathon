"""
Reproducible Build & Cryptographic Provenance Compiler (`v2.2.0`).

1. Compiles `index.html` and `data/enexis_v2_data_schema_and_lineage.json` via
   `src/build_interactive_html_demo.py`.
2. Compiles `docs/Data_Schema_Lineage_and_Solutions_Leads.md` via
   `src/export_schema_and_solutions_markdown.py`.
3. Enforces UTF-8 LF (`\\n`) line endings across canonical root files.
4. Generates `ASSET_PROVENANCE.json` with SHA-256 checksums and byte counts.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

TEXT_SUFFIXES = {
    ".py",
    ".mjs",
    ".js",
    ".json",
    ".csv",
    ".md",
    ".html",
    ".css",
    ".svg",
    ".yml",
    ".yaml",
    ".toml",
    ".txt",
}
TEXT_FILENAMES = {
    ".editorconfig",
    ".gitattributes",
    ".gitignore",
    ".nvmrc",
    ".python-version",
    ".env.example",
    "LICENSE",
}
CANONICAL_SUBDIRS = {
    ".github",
    ".well-known",
    "assets",
    "data",
    "docs",
    "pages",
    "schemas",
    "scripts",
    "src",
    "tests",
}


def normalize_root_lf_and_prune_pycache() -> int:
    normalized_count = 0
    for item in ROOT_DIR.iterdir():
        if item.is_dir() and item.name not in CANONICAL_SUBDIRS:
            continue
        paths = [item] if item.is_file() else list(item.rglob("*"))
        for p in paths:
            if p.is_dir() and p.name == "__pycache__":
                shutil.rmtree(p, ignore_errors=True)
                continue
            if not p.is_file():
                continue
            if p.suffix.lower() in TEXT_SUFFIXES or p.name in TEXT_FILENAMES:
                raw = p.read_bytes()
                cleaned = raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
                if not cleaned.endswith(b"\n"):
                    cleaned += b"\n"
                if cleaned != raw:
                    p.write_bytes(cleaned)
                    normalized_count += 1
    return normalized_count


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def build_provenance_manifest() -> Path:
    tracked_specs = [
        (
            "data/enexis_hs_ms_stations_ip2026_matrix.csv",
            "dataset",
            "Public Sector Open Data (Who / CC-BY 4.0 attribution)",
            "Enexis Netbeheer Definitief Investeringsplan 2026-2035 (Bijlage 10.2-10.6) + Kadaster PDOK Locatieserver v3.1",
        ),
        (
            "data/enexis_grootverbruikers_industrial_clusters.csv",
            "dataset",
            "CC-BY 4.0 / Public Sector Open Data",
            "PBL/TNO MIDDEN, NEa EU-ETS Registry, RVO PRTR & SDE++, CES 3.0 / pMIEK + Kadaster PDOK",
        ),
        (
            "data/nl_provinces_pdok_cbs_2024.json",
            "dataset",
            "CC0 1.0 / CC-BY 4.0 (CBS & Kadaster)",
            "Kadaster / CBS Gebiedsindelingen 2024 WFS (provincie_gegeneraliseerd)",
        ),
        (
            "data/enexis_v2_data_schema_and_lineage.json",
            "dataset",
            "MIT",
            "Generated deterministically from src/html_schema_and_solutions_assets.py",
        ),
        (
            "data/nl_energy_market_and_edsn.json",
            "dataset",
            "MIT / CC-BY 4.0",
            "Generated deterministically from src/html_energy_market_assets.py (EDSN, ACM, CBS 2025 & NBNL)",
        ),
        (
            "data/nl_grid_congestion_economics_and_solutions.json",
            "dataset",
            "MIT / CC-BY 4.0",
            "Generated deterministically from src/build_congestion_page.py (TNO, Ecorys/VNO-NCW, ACM, NBNL & ENTSO-E)",
        ),
        (
            "data/powerup_drenthe_hackathon_tracks.json",
            "dataset",
            "MIT / CC-BY 4.0",
            "Generated deterministically from src/build_powerup_drenthe_page.py (PowerUp Drenthe HackPack v0.8, TenneT/Enexis/RENDO DON-regio & Enexis IP2026)",
        ),
        (
            "data/powerup_winning_ideas.json",
            "dataset",
            "MIT / CC-BY 4.0",
            "Generated deterministically from src/build_hackathon_ideas_page.py (10 jury-calibrated PowerUp Drenthe 2026 winning hackathon blueprints WIN-01..WIN-10)",
        ),
        (
            "index.html",
            "compiled-ui",
            "MIT",
            "Compiled deterministically by src/build_interactive_html_demo.py (zero external CDN dependencies)",
        ),
        (
            "pages/start.html",
            "compiled-ui",
            "MIT",
            "Standalone project starting page & interactive 12-province Hero portal (src/build_starting_page.py)",
        ),
        (
            "pages/grid_congestion_3d.html",
            "compiled-ui",
            "MIT",
            "Standalone WebGL 3D Dutch Grid Congestion Digital Twin & stakeholder simulator (src/build_3d_congestion_page.py)",
        ),
        (
            "pages/energy_market_nl.html",
            "compiled-ui",
            "MIT",
            "Standalone 1-page interactive Dutch Energy Industry, EDSN & Market-Share guide (src/build_energy_market_page.py)",
        ),
        (
            "pages/grid_congestion_nl.html",
            "compiled-ui",
            "MIT",
            "Standalone 1-page Dutch Network Congestion Economics, International Benchmarks & Top-5 Solutions portal (src/build_congestion_page.py)",
        ),
        (
            "pages/congestion_scale_dashboard.html",
            "compiled-ui",
            "MIT",
            "Standalone Dutch Network Congestion Cost & Scale Bento Dashboard (€10B–€40B/yr & 75.98 GW, src/build_scale_dashboard_page.py)",
        ),
        (
            "pages/powerup_drenthe.html",
            "compiled-ui",
            "MIT",
            "Standalone PowerUp Drenthe 2026 Netcongestie Hackathon 5-Track Coverage Matrix & DON-Regio Beslismodel (src/build_powerup_drenthe_page.py)",
        ),
        (
            "pages/hackathon_winning_ideas.html",
            "compiled-ui",
            "MIT",
            "Standalone PowerUp Drenthe 2026 Winning Hackathon Ideas Lab, Jury Win-Probability Simulator & 30h Blueprints (src/build_hackathon_ideas_page.py)",
        ),
        (
            "assets/enexis_congestion_map_inline_widget.html",
            "compiled-ui",
            "MIT",
            "Standalone embeddable PDOK province & substation congestion map widget",
        ),
        (
            "assets/vendor/framer-motion.js",
            "compiled-ui",
            "MIT (Copyright (c) 2018 Framer B.V.)",
            "Bundled deterministically from framer-motion@14.6.0 (framer-motion/dom) via scripts/bundle_framer_motion.mjs",
        ),
        (
            "assets/design-tokens.json",
            "dataset",
            "MIT",
            "Three-layer W3C DTCG design & physics motion token specification (Primitive -> Semantic -> Component)",
        ),
        (
            "docs/Enexis_Grid_Congestion_Technical_Report.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Primary technical research monograph on Enexis distribution grid congestion",
        ),
        (
            "docs/Data_Schema_Lineage_and_Solutions_Leads.md",
            "documentation",
            "MIT",
            "Generated deterministically by src/export_schema_and_solutions_markdown.py",
        ),
        (
            "docs/Dutch_Energy_Industry_and_Market_Structure.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Generated deterministically by src/build_energy_market_page.py (Dutch Energy Industry & EDSN monograph)",
        ),
        (
            "docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Generated deterministically by src/build_congestion_page.py (Dutch Grid Congestion Economics & Top-5 Solutions monograph)",
        ),
        (
            "docs/Adversarial_Audit_and_Revision_Log.md",
            "documentation",
            "MIT",
            "Two-round adversarial audit and verification dossier",
        ),
        (
            "docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 01 of 07 (Markdown) — Problem Description, €25B/yr Economics & National Scarcity",
        ),
        (
            "docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.pdf",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 01 of 07 (Matching Vector PDF) — Problem Description, €25B/yr Economics & National Scarcity",
        ),
        (
            "docs/reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 02 of 07 (Markdown) — Dutch Energy Industry, Market Unbundling & EDSN Spine",
        ),
        (
            "docs/reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 02 of 07 (Matching Vector PDF) — Dutch Energy Industry, Market Unbundling & EDSN Spine",
        ),
        (
            "docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 03 of 07 (Markdown) — Regional GIS Atlas, PowerUp Drenthe DON-Regio & 119 Substations",
        ),
        (
            "docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 03 of 07 (Matching Vector PDF) — Regional GIS Atlas, PowerUp Drenthe DON-Regio & 119 Substations",
        ),
        (
            "docs/reading_series/04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 04 of 07 (Markdown) — Root Causes: Industrial Electrification, Dunkelflaute & Battery Herding",
        ),
        (
            "docs/reading_series/04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.pdf",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 04 of 07 (Matching Vector PDF) — Root Causes: Industrial Electrification, Dunkelflaute & Battery Herding",
        ),
        (
            "docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 05 of 07 (Markdown) — Multi-Voltage Topology, AC DistFlow & Power Electronics",
        ),
        (
            "docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 05 of 07 (Matching Vector PDF) — Multi-Voltage Topology, AC DistFlow & Power Electronics",
        ),
        (
            "docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 06 of 07 (Markdown) — Solutions Compendium: Benchmarks, MCDA Top-5 & 33 Interventions",
        ),
        (
            "docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 06 of 07 (Matching Vector PDF) — Solutions Compendium: Benchmarks, MCDA Top-5 & 33 Interventions",
        ),
        (
            "docs/reading_series/07_Data_Governance_65_Column_Schema_Audit_and_Glossary.md",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 07 of 07 (Markdown) — Data Governance, 7 JSON Schemas, 76 Audited Claims & Glossary",
        ),
        (
            "docs/reading_series/07_Data_Governance_65_Column_Schema_Audit_and_Glossary.pdf",
            "documentation",
            "MIT / CC-BY 4.0",
            "Volume 07 of 07 (Matching Vector PDF) — Data Governance, 7 JSON Schemas, 76 Audited Claims & Glossary",
        ),
        (
            "src/enexis_graph_topology_pipeline.py",
            "source-code",
            "MIT",
            "SpatialGridIndex2D, multi-root Kruskal forest, Farivar-Low AC DistFlow & process-CO2 solver",
        ),
        (
            "src/html_energy_market_assets.py",
            "source-code",
            "MIT",
            "Audited Dutch energy market-share distributions, EDSN/MFFBAS modules, SVG generators & 24-entity directory",
        ),
        (
            "src/build_starting_page.py",
            "source-code",
            "MIT",
            "Deterministic compiler for pages/start.html standalone project starting page & Hero portal",
        ),
        (
            "src/build_3d_congestion_page.py",
            "source-code",
            "MIT",
            "Deterministic compiler for pages/grid_congestion_3d.html standalone 3D WebGL Digital Twin",
        ),
        (
            "src/html_standalone_delight_runtime.py",
            "source-code",
            "MIT",
            "Shared 50-item physics motion, keyboard choreography, 6-format export studio & fault-recovery runtime",
        ),
        (
            "src/build_visual_figures.py",
            "source-code",
            "MIT",
            "Deterministic compiler for all 28 vector SVG cartographic maps, diagrams & engineering plots",
        ),
        (
            "src/build_reading_series.py",
            "source-code",
            "MIT",
            "Deterministic compiler for the 7-Volume Markdown & matching 1:1 A4 vector PDF reading series",
        ),
        (
            "src/build_congestion_page.py",
            "source-code",
            "MIT",
            "Deterministic compiler for pages/grid_congestion_nl.html, congestion JSON dataset & Top-5 Solutions monograph",
        ),
        (
            "src/scale_dashboard_assets.py",
            "source-code",
            "MIT",
            "Bento CSS tokens, multi-horizon congestion cost/scale trajectories & 3-mode localization assets",
        ),
        (
            "src/build_scale_dashboard_page.py",
            "source-code",
            "MIT",
            "Deterministic compiler for pages/congestion_scale_dashboard.html interactive Cost & Scale Bento Dashboard",
        ),
        (
            "src/powerup_drenthe_assets.py",
            "source-code",
            "MIT",
            "PowerUp Drenthe 2026 HackPack v0.8 tracks, DON-regio 43-station PDOK cartography, Track 5 work packages & 3-mode localization assets",
        ),
        (
            "src/build_powerup_drenthe_page.py",
            "source-code",
            "MIT",
            "Deterministic compiler for pages/powerup_drenthe.html & data/powerup_drenthe_hackathon_tracks.json",
        ),
        (
            "src/hackathon_ideas_assets.py",
            "source-code",
            "MIT",
            "10 jury-calibrated PowerUp Drenthe 2026 winning hackathon blueprints (WIN-01..WIN-10), 30h sprint plans & 3-mode localization assets",
        ),
        (
            "src/build_hackathon_ideas_page.py",
            "source-code",
            "MIT",
            "Deterministic compiler for pages/hackathon_winning_ideas.html & data/powerup_winning_ideas.json",
        ),
    ]

    artifacts = []
    for rel_path, category, license_str, source_str in tracked_specs:
        full_path = ROOT_DIR / rel_path
        if not full_path.exists():
            raise FileNotFoundError(f"Missing required build artifact: {rel_path}")
        artifacts.append(
            {
                "path": rel_path,
                "category": category,
                "license": license_str,
                "source": source_str,
                "sha256": sha256_file(full_path),
                "bytes": full_path.stat().st_size,
            }
        )

    manifest = {
        "project": "enexis-grid-congestion-research",
        "version": "2.2.0",
        "generated_by": "scripts/build.py",
        "artifacts": artifacts,
    }
    out_path = ROOT_DIR / "ASSET_PROVENANCE.json"
    out_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return out_path


def main() -> None:
    from build_3d_congestion_page import build_3d_congestion_page  # noqa: WPS433
    from build_congestion_page import build_congestion_page  # noqa: WPS433
    from build_energy_market_page import build_energy_market_page  # noqa: WPS433
    from build_hackathon_ideas_page import build_hackathon_ideas_page  # noqa: WPS433
    from build_interactive_html_demo import build_html  # noqa: WPS433
    from build_powerup_drenthe_page import build_powerup_drenthe_page  # noqa: WPS433
    from build_reading_series import build_reading_series  # noqa: WPS433
    from build_scale_dashboard_page import build_scale_dashboard_page  # noqa: WPS433
    from build_starting_page import build_starting_page  # noqa: WPS433
    from export_schema_and_solutions_markdown import export_markdown  # noqa: WPS433

    if (ROOT_DIR / "node_modules" / "framer-motion" / "package.json").exists():
        subprocess.run(["node", str(ROOT_DIR / "scripts" / "bundle_framer_motion.mjs")], check=True, cwd=str(ROOT_DIR))

    build_congestion_page()
    build_scale_dashboard_page()
    build_powerup_drenthe_page()
    build_hackathon_ideas_page()
    build_html()
    build_starting_page()
    build_3d_congestion_page()
    build_energy_market_page()
    export_markdown()
    build_reading_series()
    norm_files = normalize_root_lf_and_prune_pycache()
    prov_path = build_provenance_manifest()
    print(f"Updated {prov_path.name} (LF-normalized {norm_files} file(s); 0 __pycache__ dirs in root).")


if __name__ == "__main__":
    main()
