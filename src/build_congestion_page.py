"""
Generates the standalone 1-page interactive Dutch Network Congestion Economics,
International Benchmarks, NL Scorecard, Frontier Innovations & Top-5 Solutions page:
  - `pages/grid_congestion_nl.html`
  - `docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`
  - `data/nl_grid_congestion_economics_and_solutions.json`

Maintains 100% visual, typographic, thematic (5 Studio Themes), and multilingual
(`nl` | `en` | `en-nl`) parity with `index.html` and `pages/energy_market_nl.html`,
with zero external CDNs and zero inline event handlers.
"""

from __future__ import annotations

import json
from pathlib import Path

from congestion_benchmarks_and_top5 import (
    INNOVATIVE_SOLUTIONS,
    INTERNATIONAL_BENCHMARKS,
    NL_TRIED_SCORECARD,
    TOP_5_RANKED_SOLUTIONS,
)
from congestion_economics_data import (
    ACTOR_LEVERS,
    AFFECTED_SECTORS,
    ECONOMIC_DAMAGE_CHANNELS,
    REGIONAL_DAMAGE_PROFILES,
)
from congestion_evidence_ledger import (
    CONGESTION_EVIDENCE_LEDGER,
    build_congestion_json_payload,
)
from congestion_page_runtime_js import CONGESTION_PAGE_RUNTIME_JS
from html_congestion_assets import (
    CONGESTION_UI_STRINGS,
    build_congestion_section_html,
)
from html_delight_css import HEAD_DELIGHT_TAGS_SUBPAGE
from html_demo_assets import INLINE_CSS
from html_i18n_assets import I18N_BUNDLE
from html_standalone_delight_runtime import (
    STANDALONE_DELIGHT_CONTROLLER_JS,
    STANDALONE_DELIGHT_CORE_JS,
    STANDALONE_EXTRA_DELIGHT_CSS,
    build_standalone_modals_html,
)

CONGESTION_EXTRA_I18N = {
    "en-nl": {
        "cngBackAtlas": "\u2190 Enexis Grid Atlas (10 Modules)",
        "cngFootHtml": (
            "Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull; "
            "<a href=\"../index.html\">Open Full 10-Tab Interactive Atlas</a> &bull; "
            "<a href=\"energy_market_nl.html\">NL Energy Market &amp; EDSN</a> &bull; "
            "<a href=\"grid_congestion_3d.html\">3D Substation Twin</a> &bull; "
            "<a href=\"../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md\">Read Markdown Monograph</a> &bull; "
            "<a href=\"../data/nl_grid_congestion_economics_and_solutions.json\">Download Audited JSON</a>"
        ),
    },
    "nl": {
        "cngBackAtlas": "\u2190 Enexis Netcongestie-Atlas (10 Modules)",
        "cngFootHtml": (
            "Onderdeel van de <strong>Nederland &amp; Enexis Netcongestie-Atlas (v2.2)</strong> &bull; "
            "<a href=\"../index.html\">Open Volledige Atlas (10 Tabbladen)</a> &bull; "
            "<a href=\"energy_market_nl.html\">NL Energiemarkt &amp; EDSN</a> &bull; "
            "<a href=\"grid_congestion_3d.html\">3D-Onderstation Twin</a> &bull; "
            "<a href=\"../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md\">Lees Markdown-Monografie</a> &bull; "
            "<a href=\"../data/nl_grid_congestion_economics_and_solutions.json\">Download Geverifieerde JSON</a>"
        ),
    },
    "en": {
        "cngBackAtlas": "\u2190 Enexis Grid Atlas (10 Modules)",
        "cngFootHtml": (
            "Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull; "
            "<a href=\"../index.html\">Open Full 10-Tab Interactive Atlas</a> &bull; "
            "<a href=\"energy_market_nl.html\">NL Energy Market &amp; EDSN</a> &bull; "
            "<a href=\"grid_congestion_3d.html\">3D Substation Twin</a> &bull; "
            "<a href=\"../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md\">Read Markdown Monograph</a> &bull; "
            "<a href=\"../data/nl_grid_congestion_economics_and_solutions.json\">Download Audited JSON</a>"
        ),
    },
}

CONGESTION_SHORTCUT_CARDS_HTML = r"""
        <div class="subcard">
          <div class="font-bold mb-2">Navigation &amp; Section Jumps</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Focus Global Omnibox</span><span><kbd>/</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Jump to Sections 1&ndash;8</span><span><kbd>1</kbd> &ndash; <kbd>8</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Surprise Evidence Discovery (28)</span><span><kbd>R</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Studio Themes, Export &amp; Clipboard</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Theme / Language</span><span><kbd>T</kbd> / <kbd>L</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Open 6-Format Export Studio</span><span><kbd>E</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Power Copy (Summary / MD / JSON)</span><span><kbd>Click</kbd> / <kbd>Shift</kbd> / <kbd>Alt</kbd></span></div>
        </div>
"""


def build_congestion_monograph() -> str:
    """Compile portable companion Markdown monograph for `docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md`."""
    dmg_rows = "\n".join(
        f"| `{d['id']}` | **{d['label_ennl']}** | **{d['share_pct']:.1f}%** | {d['eur_bn_range']} | {d['detail_ennl']} |"
        for d in ECONOMIC_DAMAGE_CHANNELS
    )
    sec_rows = "\n".join(
        f"| `{s['id']}` | **{s['title_ennl']}** | **{s['severity']}** | {s['kpi']} | {s['body_ennl']} |"
        for s in AFFECTED_SECTORS
    )
    reg_rows = "\n".join(
        f"| `{r['id']}` | **{r['region']}** | {r['operators']} | **{r['pc6_lock_summary']}** | {r['headline_metric']} | {r['damage_drivers_ennl']} |"
        for r in REGIONAL_DAMAGE_PROFILES
    )
    act_rows = "\n".join(
        f"| `{a['id']}` | **{a['actor_ennl']}** | `{a['horizon']}` | {a['primary_levers_ennl']} | {a['structural_limit_ennl']} |"
        for a in ACTOR_LEVERS
    )
    intl_rows = "\n".join(
        f"| **{b['country']}** | **{b['model_ennl']}** (`{b['fit_tier']}`) | {b['pro_nl_ennl']} | {b['con_nl_ennl']} | {b['verdict_ennl']} ([Source]({b['url']})) |"
        for b in INTERNATIONAL_BENCHMARKS
    )
    nl_rows = "\n".join(
        f"| `{n['id']}` | **{n['title_ennl']}** | **{n['verdict']}** | {n['scale_kpi']} | {n['what_happened_ennl']} **Lesson:** {n['lesson_ennl']} ([Source]({n['url']})) |"
        for n in NL_TRIED_SCORECARD
    )
    inn_rows = "\n".join(
        f"| `{i['id']}` | **{i['title_ennl']}** (`{i['badge']}`) | **{i['impact_kpi']}** | {i['mechanism_ennl']} | {i['risk_mitigation_ennl']} |"
        for i in INNOVATIVE_SOLUTIONS
    )
    top5_rows = "\n".join(
        f"| **#{t['rank']}** (`{t['id']}`) | **{t['title_ennl']}** | **{t['total_score']}/100** ({t['scores']['capacity_30']}/{t['scores']['speed_25']}/{t['scores']['cost_20']}/{t['scores']['nl_fit_15']}/{t['scores']['equity_10']}) | {t['origin_pool']} | {t['why_ranked_ennl']} **Rollout:** {t['nl_rollout_path_ennl']} |"
        for t in TOP_5_RANKED_SOLUTIONS
    )
    ev_rows = "\n".join(
        f"| `{e['id']}` | {e['category']} | **{e['metric']}** | {e['claim']} | [{e['source_title']}]({e['url']}) ({e['date']}) |"
        for e in CONGESTION_EVIDENCE_LEDGER
    )

    return f"""# Dutch Network Congestion (*Netcongestie*): Physics, €10B–€40B Macro Damage, Global Benchmarks, Dutch Scorecard, Innovations & Top-5 Ranked Solutions

> **Companion Technical Monograph (`v2.2.0`)**  
> **Interactive Surfaces:** [Congestion & Top-5 Simulators (`pages/grid_congestion_nl.html`)](../pages/grid_congestion_nl.html) • [Cost & Scale Bento (`pages/congestion_scale_dashboard.html`)](../pages/congestion_scale_dashboard.html) • [PowerUp Drenthe & DON-Regio (`pages/powerup_drenthe.html`)](../pages/powerup_drenthe.html) • [Main 10-Tab Atlas (`index.html`, Tab 10)](../index.html) • [3D Substation Twin (`pages/grid_congestion_3d.html`)](../pages/grid_congestion_3d.html)  
> **Illustrated Print Editions & JSON:** [Vol 01 PDF (`01_Problem_Description_and_National_Grid_Scarcity.pdf`)](./reading_series/01_Problem_Description_and_National_Grid_Scarcity.pdf) • [Vol 06 PDF (`06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf`)](./reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf) • [Audited Dataset (`data/nl_grid_congestion_economics_and_solutions.json`)](../data/nl_grid_congestion_economics_and_solutions.json)

---

## 1. What Network Congestion Is & Who It Affects

In Dutch regulatory law (*Netcode elektriciteit*), grid congestion occurs whenever contracted transport capacity (***Gecontracteerd Transportvermogen*, GTV**) plus autonomous small-consumer (*kleinverbruik* $\\le 3\\times 80\\text{{ A}}$) growth exceeds firm **N-1** thermal, voltage, or short-circuit capacity—even when annual average transformer utilization is **25%–45%**. Curing paper GTV hoarding (**2,986 MW GOTORK**) resolves ~25%–40% of scarcity; the remaining ~60%–75% spans thermal MVA, steady-state $\\Delta V$ ($207\\text{{ V}}–253\\text{{ V}}$), dynamic FIDVR/MVAr (FGU), and switchgear $I_k''$ limits.

| ID | Affected Sector | Severity | Key Metric | Empirical Mechanism |
| :--- | :--- | :---: | :--- | :--- |
{sec_rows}

---

## 2. National (€10B–€40B/yr) & Regional Economic Damage

| ID | Economic Damage Channel | Share | Annual NL Range | Empirical Breakdown |
| :--- | :--- | :---: | :---: | :--- |
{dmg_rows}

### 6 Macro-Regional Scarcity Profiles (All 12 Provinces & 7 Operators)

| ID | Macro-Region | Grid Operators | PC6 Scarcity | Headline Queue / Deficit | Primary Damage Drivers |
| :--- | :--- | :--- | :---: | :--- | :--- |
{reg_rows}

---

## 3. Who Can Address Congestion — 8 Institutional & Technical Actors

| ID | Actor | Horizon | Primary Levers | Structural Limit |
| :--- | :--- | :---: | :--- | :--- |
{act_rows}

---

## 4. International Solution Directions — Pro vs. Con for the Netherlands

| Country | Model & NL Fit | Why It Could Work in NL | Why It Might Struggle / Backfire | Empirical Verdict |
| :--- | :--- | :--- | :--- | :--- |
{intl_rows}

---

## 5. What the Netherlands Has Tried — 12-Intervention Empirical Scorecard

| ID | Dutch Intervention | Verdict | Scale / KPI | Outcome & Policy Lesson |
| :--- | :--- | :---: | :--- | :--- |
{nl_rows}

---

## 6. Five Frontier Innovative Solutions

| ID | Frontier Innovation | Target Impact | Technical & Market Mechanism | Adversarial Safeguard |
| :--- | :--- | :---: | :--- | :--- |
{inn_rows}

---

## 7. Top-5 Ranked Solutions Portfolio (MCDA Rubric: Cap 30 / Speed 25 / Cost 20 / NL Fit 15 / Equity 10)

| Rank | Synthesized Solution | Score (/100) | Synthesis Pool | Justification & NL Rollout Path |
| :---: | :--- | :---: | :--- | :--- |
{top5_rows}

---

## 8. Primary-Source Evidence & Adversarial Verification Ledger (28 Claims)

| ID | Category | Metric | Audited Claim & Qualification | Primary Source |
| :--- | :--- | :--- | :--- | :--- |
{ev_rows}
"""


def build_congestion_page() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    provinces_json = base_dir / "data" / "nl_provinces_pdok_cbs_2024.json"
    with provinces_json.open("r", encoding="utf-8") as f:
        prov_geo = json.load(f)["provinces"]

    payload = build_congestion_json_payload()
    merged_i18n = {}
    for mode in ("en-nl", "nl", "en"):
        merged_i18n[mode] = {
            **I18N_BUNDLE["ui"][mode],
            **CONGESTION_UI_STRINGS[mode],
            **CONGESTION_EXTRA_I18N[mode],
        }

    body_html = build_congestion_section_html(prov_geo, standalone=True)
    modals_html = build_standalone_modals_html(
        CONGESTION_SHORTCUT_CARDS_HTML,
        scope_active_label="Scope: Active Filtered Claims & Live Simulators",
        scope_all_label="Scope: Full 28-Claim + Top-5 + Benchmark Dataset",
    )

    runtime_js = CONGESTION_PAGE_RUNTIME_JS.replace(
        "__RAW_CONGESTION_DATA__", json.dumps(payload, ensure_ascii=False)
    ).replace("__RAW_I18N_BUNDLE__", json.dumps(merged_i18n, ensure_ascii=False))

    extra_css = """
    @media (max-width: 860px) {
      .cng-reg-layout { grid-template-columns: 1fr !important; }
    }
    """

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Dutch Network Congestion: €10B–€40B Damage, Global Benchmarks &amp; Top-5 Solutions (v2.2)</title>
  {HEAD_DELIGHT_TAGS_SUBPAGE}
  <style>{INLINE_CSS}\n{STANDALONE_EXTRA_DELIGHT_CSS}\n{extra_css}</style>
</head>
<body>
<div id="scrollProgressBar" aria-hidden="true"></div>
<div id="sr-live-announcer" class="sr-only" aria-live="polite" aria-atomic="true"></div>

<div class="topbar-shell">
  <div class="utility-bar" role="region" aria-label="Dutch Grid Congestion Economics, Simulators &amp; Export Controls">
    <div class="flex flex-wrap items-center gap-2">
      <a href="start.html" class="topbar-brand" style="text-decoration:none; color:inherit;" title="Open Project Starting Portal (pages/start.html)">
        <span class="topbar-mark" aria-hidden="true">NL</span>
        <span>NL Grid Congestion</span>
        <span class="topbar-sub">&bull; Damage &amp; Top 5</span>
      </a>
      <a href="../index.html" class="btn-chip" data-i18n="cngBackAtlas">&larr; Enexis Grid Atlas (10 Modules)</a>
      <a href="congestion_scale_dashboard.html" class="btn-chip active">Cost &amp; Scale Bento</a>
      <a href="energy_market_nl.html" class="btn-chip">NL Energy Market &amp; EDSN</a>
      <a href="grid_congestion_3d.html" class="btn-chip">3D Congestion Twin</a>
      <a href="powerup_drenthe.html" class="btn-chip">PowerUp Drenthe &apos;26</a>
      <a href="hackathon_winning_ideas.html" class="btn-chip">Winning Ideas (10)</a>
    </div>

    <div class="omnibox-wrap">
      <svg class="omnibox-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
        <circle cx="8.5" cy="8.5" r="5.5"></circle>
        <line x1="13" y1="13" x2="17.5" y2="17.5"></line>
      </svg>
      <label for="global-quick-search" class="sr-only">Quick Search Across Top-5 Solutions, 6 Countries, 12 NL Trials &amp; 28 Claims</label>
      <input id="global-quick-search" type="text" class="omnibox-input" autocomplete="off"
             placeholder="Search Top 5, §14a, GOTORK, FGU, GOPACS, DistFlow..." />
      <span class="omnibox-kbd"><kbd>/</kbd></span>
      <div id="omnibox-popover" class="omnibox-popover hidden" role="listbox" aria-label="Congestion Guide Instant Search Results"></div>
    </div>

    <div class="utility-actions">
      <div class="lang-switch-group" role="group" aria-label="Language Mode Switcher (NL, EN, EN+NL)">
        <button type="button" id="lang-btn-nl" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="nl" aria-pressed="false" title="Volledig Nederlands (Shortcut: L)">NL</button>
        <button type="button" id="lang-btn-en" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="en" aria-pressed="false" title="Full International English (Shortcut: L)">EN</button>
        <button type="button" id="lang-btn-en-nl" class="lang-btn active" tabindex="0" data-action="set-lang-mode" data-lang="en-nl" aria-pressed="true" title="English Prose + Preserved Dutch Terms (Shortcut: L)">EN+NL</button>
      </div>
      <button type="button" id="surprise-me-btn" class="btn-chip" data-action="surprise-me" title="Inspect a random unvisited primary-source claim (Shortcut: R)">Random</button>
      <button type="button" id="export-studio-btn" class="btn-chip" data-action="open-export-studio" title="Open 6-Format Export &amp; Scenario Import Studio (Shortcut: E)">
        <span id="export-sync-pulse" class="sync-pulse-dot hidden" aria-hidden="true"></span>
        Export
      </button>
      <button type="button" id="cng-diag-switch" class="btn-chip" role="switch" aria-checked="false" data-action="toggle-diag" title="Toggle contrast / layout grid inspection (Shortcut: D)">Inspect: Off</button>
      <div class="theme-split-group">
        <button type="button" id="theme-toggle-btn" class="btn-chip" data-action="cycle-theme" title="Click to cycle themes &bull; Hold 420ms for Theme Gallery (Shortcut: T)">
          <span id="theme-swatch-dot" style="width:8px; height:8px; border-radius:999px; background:var(--blue); display:inline-block; margin-right:5px;"></span>
          <span id="theme-label-text" class="ellipsis-guard" style="max-width:118px;">Editorial Daylight</span>
        </button>
        <button type="button" id="theme-picker-trigger" class="btn-chip" data-action="open-theme-picker" aria-label="Open Studio Theme Visual Picker" title="Choose Appearance Theme">&#9662;</button>
      </div>
      <button type="button" id="shortcuts-btn" class="btn-chip" data-action="open-shortcuts" aria-label="Open Keyboard Shortcuts Cheat-Sheet" title="Keyboard Shortcuts (Shortcut: ?)"><kbd>?</kbd></button>
    </div>
  </div>
</div>

<main class="container" style="padding-top:18px; padding-bottom:42px;">
  <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
    <div class="hero-doc-strip" data-roving-group="cng-jumps" style="margin:0;">
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="0" data-action="scroll-sec" data-target="cng-sec-what">1. Anatomy</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="cng-sec-damage">2. €10B–€40B Damage</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="cng-sec-actors">3. 8 Actors</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="cng-sec-intl">4. 6 Countries</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="cng-sec-nltried">5. NL Scorecard (12)</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="cng-sec-innov">6. 5 Innovations</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="cng-sec-top5">7. Top-5 &amp; Simulators</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="cng-sec-ledger">8. 28 Claims</button>
    </div>
    <div class="flex flex-wrap items-center gap-2">
      <span id="cng-hover-telemetry" class="coord-telemetry-pill" title="Live Map Coordinates &amp; Active Claim Telemetry">CNG-01 &bull; 93.96% PC6 Afname Lock &bull; 462,940 PC6</span>
      <a href="../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md" target="_blank" rel="noopener noreferrer" class="btn-chip">Monograph &nearr;</a>
      <a href="../data/nl_grid_congestion_economics_and_solutions.json" target="_blank" rel="noopener noreferrer" class="btn-chip">JSON &nearr;</a>
    </div>
  </div>

  <div id="congestion-standalone-root">
{body_html}
  </div>

  <footer class="card mt-4 text-xs text-muted text-center" style="padding:16px 20px;" data-i18n-html="cngFootHtml">
    Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull;
    <a href="../index.html">Open Full 10-Tab Interactive Atlas</a> &bull;
    <a href="energy_market_nl.html">NL Energy Market &amp; EDSN</a> &bull;
    <a href="grid_congestion_3d.html">3D Substation Twin</a> &bull;
    <a href="powerup_drenthe.html">PowerUp Drenthe 2026 Hackathon</a> &bull;
    <a href="../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md">Read Markdown Monograph</a> &bull;
    <a href="../data/nl_grid_congestion_economics_and_solutions.json">Download Audited JSON</a>
  </footer>
</main>

{modals_html}

<script>
(function () {{
  'use strict';
{STANDALONE_DELIGHT_CORE_JS}
{STANDALONE_DELIGHT_CONTROLLER_JS}
{runtime_js}
}})();
</script>
</body>
</html>
"""

    html_out = base_dir / "pages" / "grid_congestion_nl.html"
    html_out.parent.mkdir(parents=True, exist_ok=True)
    html_out.write_text(html_content, encoding="utf-8", newline="\n")

    md_out = base_dir / "docs" / "Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md"
    md_out.write_text(build_congestion_monograph(), encoding="utf-8", newline="\n")

    json_out = base_dir / "data" / "nl_grid_congestion_economics_and_solutions.json"
    json_out.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    print(f"Successfully generated {html_out} ({html_out.stat().st_size:,} bytes)")
    print(f"Successfully generated {md_out} ({md_out.stat().st_size:,} bytes)")
    print(f"Successfully generated {json_out} ({json_out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_congestion_page()
