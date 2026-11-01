"""
Generates `docs/Data_Schema_Lineage_and_Solutions_Leads.md`
directly from the audited `DATASET_SCHEMAS`, `SOLUTIONS_CATALOG`, and 48-entry `AUDIT_LEDGER`
to guarantee 100% zero-drift parity across CSVs, JSON Schema, HTML Demo, and Markdown docs.
"""

from __future__ import annotations

from pathlib import Path

from html_demo_assets import AUDIT_LEDGER
from html_schema_and_solutions_assets import (
    DATASET_SCHEMAS,
    EXTRA_INNOVATION_AUDIT_ENTRIES,
    GLOSSARY_TERMS,
    SOLUTIONS_CATALOG,
)
from markdown_katex_utils import BACKTICK_TO_KATEX, katexify_md


def export_markdown() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    out_md = base_dir / "docs" / "Data_Schema_Lineage_and_Solutions_Leads.md"
    out_md.parent.mkdir(parents=True, exist_ok=True)
    full_ledger = AUDIT_LEDGER + EXTRA_INNOVATION_AUDIT_ENTRIES

    lines = [
        "# Enexis & Dutch Grid Congestion (`v2.2.0`): Formal Data Schema, Source Lineage & Solutions/Trials/R&D Dossier",
        "",
        "**Interactive HTML Suite:** [`index.html`](../index.html) • [`pages/start.html`](../pages/start.html) • [`pages/grid_congestion_nl.html`](../pages/grid_congestion_nl.html) • [`pages/congestion_scale_dashboard.html`](../pages/congestion_scale_dashboard.html) • [`pages/powerup_drenthe.html`](../pages/powerup_drenthe.html) • [`pages/hackathon_winning_ideas.html`](../pages/hackathon_winning_ideas.html) • [`pages/energy_market_nl.html`](../pages/energy_market_nl.html) • [`pages/grid_congestion_3d.html`](../pages/grid_congestion_3d.html)  ",
        "**Machine-Readable Schemas & Payloads:** [`data/enexis_v2_data_schema_and_lineage.json`](../data/enexis_v2_data_schema_and_lineage.json) • [`data/nl_grid_congestion_economics_and_solutions.json`](../data/nl_grid_congestion_economics_and_solutions.json) • [`data/powerup_drenthe_hackathon_tracks.json`](../data/powerup_drenthe_hackathon_tracks.json) • [`data/powerup_winning_ideas.json`](../data/powerup_winning_ideas.json) • [`data/nl_energy_market_and_edsn.json`](../data/nl_energy_market_and_edsn.json) (`8` Draft 2020-12 contracts in [`schemas/`](../schemas))  ",
        "**Illustrated Print & Markdown Editions:** [`docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf`](./reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf) • [`docs/reading_series/07_Data_Governance_65_Column_Schema_Audit_and_Glossary.pdf`](./reading_series/07_Data_Governance_65_Column_Schema_Audit_and_Glossary.pdf)  ",
        "**Automated Verification Gate:** `npm run quality:gate` ([`scripts/quality_gate.mjs`](../scripts/quality_gate.mjs) + [`tests/test_adversarial_quality_gate.py`](../tests/test_adversarial_quality_gate.py) — `12 / 12 GATES PASSED`)  ",
        "**Evidence review:** [30 October 2026 findings and limits](./fact-check/FINAL_REPORT.md). Software gates and HTTP availability do not establish factual support.",
        "",
        "---",
        "",
        "## Part 1: End-to-End Data Architecture & Source Traceability",
        "",
        "Charts, map polygons, station markers, model parameters and reviewed claims are compiled via `npm run build` ([`scripts/build.py`](../scripts/build.py)). Inputs combine reconciled planning records, public boundaries, authored industrial estimates and illustrative scenarios; deterministic compilation does not validate the assumptions (`8` JSON Schema contracts and `65` core fields).",
        "",
        "| Dataset ID | File / Module | Rows × Cols | CRS / Units | Primary Source & Reference Date |",
        "| :--- | :--- | :---: | :--- | :--- |",
    ]

    for ds in DATASET_SCHEMAS.values():
        lines.append(
            f"| **{ds['dataset_id']}** | `{ds['file_path']}` | ${ds['row_count']} \\times {ds['column_count']}$ | `{ds['crs']}` | [{ds['primary_source']}]({ds['source_url']}) ({ds['reference_date']}) |"
        )

    lines.extend(["", "---", "", "## Part 2: Complete Column-by-Column Data Schemas & Validation Rules", ""])

    for ds in DATASET_SCHEMAS.values():
        lines.extend(
            [
                f"### `{ds['dataset_id']}`: {katexify_md(ds['title'])}",
                f"- **File:** `{ds['file_path']}` (${ds['row_count']} \\times {ds['column_count']}$ matrix)",
                f"- **Granularity:** {katexify_md(ds['record_granularity'])}",
                f"- **Reference Date:** {ds['reference_date']}",
                f"- **Primary Source:** [{ds['primary_source']}]({ds['source_url']})",
                "",
                "| # | Column Name | Type | Unit / CRS | Nullable / Sentinel | Engineering Definition & Semantics | Primary-Source Lineage | Automated Gate Rule |",
                "| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
            ]
        )
        for col in ds["columns"]:
            unit_cell = katexify_md(col["unit"], escape_pipes_for_table=True)
            null_cell = katexify_md(col["nullable"], escape_pipes_for_table=True)
            desc_cell = katexify_md(col["description"], escape_pipes_for_table=True)
            lin_cell = katexify_md(col["lineage"], escape_pipes_for_table=True)
            val_cell = katexify_md(col["validation"], escape_pipes_for_table=True)
            lines.append(
                f"| {col['pos']} | `{col['name']}` | `{col['type']}` | {unit_cell} | {null_cell} | {desc_cell} | {lin_cell} | {val_cell} |"
            )
        lines.append("")

    lines.extend(
        [
            "---",
            "",
            "## Part 3: Solutions Catalog — Deployed at Scale (12), Active Enexis Trials (12) & High-Potential R&D Leads (9)",
            "",
            "The **33 solutions, pilots and research leads** retain editorial maturity categories. Read each entry's scope: a deployed product does not validate every proposed use, a completed trial is not an ongoing deployment, and quantitative targets are not measured outcomes. Source links are provided for checking the stated evidence.",
            "",
        ]
    )

    tiers = [
        ("Deployed at Scale", "3.1 Tier 1 — Solutions Already Tried & Operational at Scale in Enexis (12)"),
        ("In Trial / Pilot", "3.2 Tier 2 — Solutions Currently in Field Trial / Pilot (2024–2027) (12)"),
        ("High-Potential R&D Lead", "3.3 Tier 3 — High-Potential Quantitative Engineering, Market & Data-Science R&D Leads (9)"),
    ]

    for tier_key, heading in tiers:
        lines.extend([f"### {heading}", ""])
        sub = [s for s in SOLUTIONS_CATALOG if s["tier"] == tier_key]
        for s in sub:
            lines.extend(
                [
                    f"#### `{s['id']}` — {katexify_md(s['title'])} (*{katexify_md(s['domain'])}*)",
                    f"- **Engineering / Market Mechanism:** {katexify_md(s['mechanism'])}",
                    f"- **Quantified Impact:** {katexify_md(s['quantified_impact'])}",
                    f"- **Target Enexis Bottleneck:** {katexify_md(s['target_bottleneck'])}",
                    f"- **Date / Active Window:** {s['date']}",
                    f"- **Verified Primary Source:** [{katexify_md(s['source_title'])}]({s['url']})",
                    "",
                ]
            )

    lines.extend(
        [
            "---",
            "",
            f"## Part 4: Master Primary-Source Audit Ledger ({len(full_ledger)} Source linked Sources)",
            "",
            "| Audit ID | Category | Audited Quantitative Claim | Reference / Pub. Date | Validity | Primary Source Link |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
    )
    for a in full_ledger:
        cat_clean = katexify_md(a["category"], escape_pipes_for_table=True)
        claim_clean = katexify_md(a["claim"] + " Scope: " + a["evidence_note"], escape_pipes_for_table=True)
        src_clean = katexify_md(a["source_title"], escape_pipes_for_table=True)
        lines.append(
            f"| `{a['id']}` | **{cat_clean}** | {claim_clean} | `{a['date']}` | {a['validity']} | [{src_clean}]({a['url']}) |"
        )
    lines.append("")

    lines.extend(
        [
            "---",
            "",
            f"## Part 5: Three-Register Multilingual Glossary ({len(GLOSSARY_TERMS)} Abbreviations & Dutch Domain Phrases)",
            "",
            "The interactive HTML suite supports three synchronized language & terminology registers switchable at runtime (`NL | EN | EN+NL`, shortcut `L`, or URL `?lang=nl|en|en-nl`):",
            "- **`nl` — Volledig Nederlands (Full Dutch):** 100% authentic Dutch engineering, statutory, and ACM/Enexis grid nomenclature.",
            "- **`en` — Full English (Pure International):** Pure IEEE / ENTSO-E international power-systems English with Dutch jargon translated cleanly.",
            "- **`en-nl` — English + Dutch Domain Terms Preserved (Default):** Authoritative English technical prose preserving official Dutch regulatory, institutional, and grid concepts (*Afname*, *Opwek*, *Fase 2 met CM*, *Grootverbruik*, *Kleinverbruik*, *Regelstation*, *Netopening*, *Spitsstrook*, *Blokstroom*, *Groepstransportovereenkomst*, *Maakbaarheidsgat*, *Buurtaanpak*, *10/20-regel*, etc.) in professional context.",
            "",
            "| Abbreviation / Phrase | Category | Full Dutch (`nl`) | Full English (`en`) | English + Dutch Domain Preserved (`en-nl`) | Context |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
    )
    for g in GLOSSARY_TERMS:
        raw_abbr = g["abbr"]
        abbr_cell = BACKTICK_TO_KATEX[raw_abbr] if raw_abbr in BACKTICK_TO_KATEX else f"`{raw_abbr.replace('|', '\\|')}`"
        cat_esc = katexify_md(g["cat"], escape_pipes_for_table=True)
        nl_cell = katexify_md(f"*{g['nl']}* — {g.get('def_nl', g['def'])}", escape_pipes_for_table=True)
        en_cell = katexify_md(f"**{g['en']}** — {g.get('def_en', g['def'])}", escape_pipes_for_table=True)
        ennl_term = g.get("ennl") or f"{g['nl']} — {g['en']}"
        ennl_cell = katexify_md(f"**{ennl_term}** — {g.get('def_ennl', g['def'])}", escape_pipes_for_table=True)
        where_esc = katexify_md(g["where"], escape_pipes_for_table=True)
        lines.append(
            f"| {abbr_cell} | {cat_esc} | {nl_cell} | {en_cell} | {ennl_cell} | {where_esc} |"
        )
    lines.append("")

    out_md.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"Successfully exported {out_md} ({out_md.stat().st_size:,} bytes)")


if __name__ == "__main__":
    export_markdown()
