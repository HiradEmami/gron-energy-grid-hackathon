"""
Deterministic Compiler for the Standalone 3D Grid Congestion Digital Twin (`pages/grid_congestion_3d.html`):
  - `pages/grid_congestion_3d.html` (also served at `/3d` and `/pages/grid_congestion_3d.html` on `scripts/dev_server.mjs` and `server.py`)

Renders a hardware-accelerated 60-FPS WebGL + GLSL 3D interactive diorama of a Dutch regional
electricity pocket (TenneT 380/150 kV corridor, offshore/onshore wind, Enexis HS/MS substation,
10/20 kV underground MS ring & netopening tie-switch, utility solar park, industrial cluster,
SME GTO + 48 MWh BESS hub, highway EV fast-charging plaza, existing row-house neighborhood, and
blocked new-build housing/school queue) explaining visually HOW congestion happens, WHO it
affects, and HOW smart flexibility + AC DistFlow reconfiguration unlocks the waiting queue.
"""

from __future__ import annotations

from html_readability import readable_page

import csv
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from html_3d_congestion_assets import (  # noqa: E402
    CHAPTERS_DATA,
    CONGESTION_3D_CSS,
    UI_STRINGS_3D,
    ZONES_DATA,
)
from html_3d_webgl_engine import CONGESTION_3D_ENGINE_JS  # noqa: E402
from html_3d_assets_nature import ASSETS_NATURE_JS  # noqa: E402
from html_3d_assets_buildings import ASSETS_BUILDINGS_JS  # noqa: E402
from html_3d_assets_energy import ASSETS_ENERGY_JS  # noqa: E402
from html_3d_assets_vehicles import ASSETS_VEHICLES_JS  # noqa: E402
from html_delight_css import DELIGHT_CSS, HEAD_DELIGHT_TAGS_SUBPAGE_DARK  # noqa: E402
import site_nav  # noqa: E402
# SITE_NAV_CSS itself is inlined by readable_page(); the HUD's token mapping and layout live in CONGESTION_3D_CSS.
from site_nav_ui import MARK, render as render_site_nav, render_menu, render_next  # noqa: E402
from html_standalone_delight_runtime import (  # noqa: E402
    STANDALONE_DELIGHT_CONTROLLER_JS,
    STANDALONE_DELIGHT_CORE_JS,
    STANDALONE_EXTRA_DELIGHT_CSS,
    build_standalone_modals_html,
)

GRID_3D_SHORTCUT_CARDS_HTML = """
        <div class="subcard">
          <div class="font-bold mb-2">3D Story, Cinema &amp; Camera Controls</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Select Story Chapter (01&ndash;05)</span><span><kbd>1</kbd> &ndash; <kbd>5</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Play / Pause 24-Hour Cycle</span><span><kbd>Space</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Full-3D Cinema Mode (Toggle HUD)</span><span><kbd>H</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Auto-Orbit / Reset Chapter Camera</span><span><kbd>O</kbd> / <kbd>Z</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Surprise Me (Tour All 9 3D Zones)</span><span><kbd>R</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Search, Appearance &amp; Export</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Focus Global Search Omnibox</span><span><kbd>/</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Language (NL / EN / EN+NL)</span><span><kbd>L</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle 5 Themes / Hold 420ms</span><span><kbd>T</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Open 6-Format Export Studio</span><span><kbd>E</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Contrast / Layout Grid Switch</span><span><kbd>D</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Modifier-Click Power Copy &amp; Chart Scrub</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Scrub 24h Clock &amp; Compare Baseline</span><span><kbd>Drag Chart</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Copy Telemetry / Markdown Row</span><span><kbd>Click</kbd> / <kbd>Shift</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Copy Structured JSON Record</span><span><kbd>Alt</kbd>+<kbd>Click</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Escape Stack &amp; Console API</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Popover &rarr; Modal &rarr; Input &rarr; Filters</span><span><kbd>Esc</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>DevTools CLI</span><span><code>window.Congestion3DDev.help()</code></span></div>
        </div>
"""


def build_3d_congestion_page() -> Path:
    base_dir = SRC_DIR.parent
    stations_csv = base_dir / "data" / "enexis_hs_ms_stations_ip2026_matrix.csv"
    with stations_csv.open("r", encoding="utf-8") as f:
        st_rows = list(csv.DictReader(f))

    station_count = len(st_rows)
    def_2026_mw = round(
        sum(float(r["deficit_1st_yr_km_afname_mw"]) for r in st_rows if r["first_year_km_afname"] == "2026"),
        1,
    )
    flex_2026_mwh = sum(int(r["flex_need_2026_afname_mwh"]) + int(r["flex_need_2026_opwek_mwh"]) for r in st_rows)

    chapters_json = json.dumps(CHAPTERS_DATA, ensure_ascii=False)
    zones_json = json.dumps(ZONES_DATA, ensure_ascii=False)
    # The site navigation's labels join the HUD dictionary, so the live NL / EN / EN+NL switch re-labels it too.
    ui_json = json.dumps({mode: {**table, **site_nav.i18n_table(mode)} for mode, table in UI_STRINGS_3D.items()},
                         ensure_ascii=False)
    # The HUD top bar is this page's global header: the compact variant (no brand or background of its own) sits in
    # the bar; in cinema mode and on phones the same menu flows inside the "Menu & tools" drawer instead.
    page_id, prefix = "research.3d", site_nav.prefix_for(site_nav.page("research.3d")["href"])
    nav_bar_html = render_site_nav(page_id, prefix, "en-nl", variant="compact", title_lang="nl")
    nav_drawer_html = render_menu(page_id, prefix, "en-nl", inline=True, title_lang="nl")
    nav_next_html = render_next(page_id, prefix, "en-nl")
    home_href = prefix + site_nav.page("research.start")["href"]
    home_title = site_nav.label("research.start", "nl")
    brand_name = site_nav.BRAND["en"]
    audited_meta_json = json.dumps(
        {
            "enexis_station_records": station_count,
            "enexis_2026_afname_deficit_mw": def_2026_mw,
            "enexis_2026_flex_need_mwh": flex_2026_mwh,
            "nl_pc6_total": 462940,
            "nl_pc6_afname_locked": 434989,
            "nl_pc6_afname_lock_pct": 93.96,
            "nl_pc6_opwek_locked": 333960,
            "nl_pc6_opwek_lock_pct": 72.14,
            "nl_pc6_double_locked": 218981,
            "nl_pc6_double_lock_pct": 47.30,
        },
        ensure_ascii=False,
    )
    modals_html = build_standalone_modals_html(
        GRID_3D_SHORTCUT_CARDS_HTML,
        scope_active_label="Scope: Active 3D Scenario & Filtered Zones",
        scope_all_label="Scope: Full 49-Step 24h Curve & All 9 Zones",
    )

    # One script per asset family, before the engine: a syntax error in one only blanks that family.
    asset_scripts = "\n".join(
        f"  <script>\n{js}  </script>"
        for js in (ASSETS_NATURE_JS, ASSETS_BUILDINGS_JS, ASSETS_ENERGY_JS, ASSETS_VEHICLES_JS)
    )
    html_out = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>3D Dutch Grid Congestion Digital Twin — How It Happens, Who It Affects &amp; Live Mitigation (v2.2)</title>
  {HEAD_DELIGHT_TAGS_SUBPAGE_DARK}
  <style>{DELIGHT_CSS}\n{STANDALONE_EXTRA_DELIGHT_CSS}\n{CONGESTION_3D_CSS}</style>
</head>
<body>
  <div id="scrollProgressBar" aria-hidden="true"></div>

  <!-- TOP GLASSMORPHIC NAVIGATION & VIEWPORT BAR -->
  <header id="hud-topbar" class="hud-topbar">
    <div class="hud-brand-wrap">
      <a href="{home_href}" class="topbar-brand hud-site-brand" title="{home_title}">
        {MARK}
        <span data-i18n="sitenav.brand">{brand_name}</span>
      </a>
    </div>

    {nav_bar_html}

    <div class="omnibox-wrap" style="max-width:210px;">
      <svg class="omnibox-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
        <circle cx="8.5" cy="8.5" r="5.5"></circle>
        <line x1="13" y1="13" x2="17.5" y2="17.5"></line>
      </svg>
      <label for="global-quick-search" class="sr-only">Quick Search Across 5 Chapters, 9 3D Zones &amp; Mitigations</label>
      <input id="global-quick-search" type="text" class="omnibox-input" autocomplete="off"
             data-i18n-placeholder="searchPlaceholder" placeholder="Search 3D zones, chapters..." />
      <span class="omnibox-kbd"><kbd>/</kbd></span>
      <div id="omnibox-popover" class="omnibox-popover hidden" role="listbox" aria-label="3D Twin Search Results"></div>
    </div>

    <div class="hud-topbar-actions" style="display:flex; flex-wrap:wrap; align-items:center; gap:5px;">
      <div class="hud-sitenav-drawer sitenav">{nav_drawer_html}</div>
      <div class="lang-switch-group" role="group" aria-label="Language Mode">
        <button type="button" id="lang-3d-nl" class="lang-btn" tabindex="-1" data-action="set-lang-3d" data-lang="nl" aria-pressed="false" title="Volledig Nederlands (Shortcut: L)">NL</button>
        <button type="button" id="lang-3d-en" class="lang-btn" tabindex="-1" data-action="set-lang-3d" data-lang="en" aria-pressed="false" title="Full International English (Shortcut: L)">EN</button>
        <button type="button" id="lang-3d-en-nl" class="lang-btn active" tabindex="0" data-action="set-lang-3d" data-lang="en-nl" aria-pressed="true" title="English + Preserved Dutch Terms (Shortcut: L)">EN+NL</button>
      </div>

      <button type="button" id="btn-cinema-mode" class="btn-chip" data-action="toggle-cinema" aria-pressed="false" title="Full-Bleed 3D Cinema Mode — Collapse Side Panels (Shortcut: H)">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2.5"></rect><path d="M8 4v16M16 4v16"></path></svg>
        <span id="cinema-btn-lbl" data-i18n="btnCinema">Cinema</span>
      </button>
      <button type="button" id="btn-auto-orbit" class="btn-chip" data-action="toggle-orbit" title="Toggle Smooth 3D Auto-Orbit (Shortcut: O)">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><ellipse cx="12" cy="12" rx="10" ry="4.5"></ellipse><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path></svg>
        <span data-i18n="btnOrbit">Auto-Orbit</span>
      </button>
      <button type="button" id="btn-reset-cam" class="btn-chip" data-action="reset-cam" title="Reset Active Chapter 3D Camera (Shortcut: Z)">
        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"></path><path d="M3 3v5h5"></path></svg>
        <span data-i18n="btnResetCam">Reset View</span>
      </button>

      <button type="button" id="surprise-me-btn" class="btn-chip" data-action="surprise-me" data-i18n="btnSurprise" title="Tour a random unvisited 3D zone (Shortcut: R)">Random</button>

      <button type="button" id="export-studio-btn" class="btn-chip" data-action="open-export-studio" title="Export or import 3D scenario in 6 formats (Shortcut: E)">
        <span id="export-sync-pulse" class="sync-pulse-dot hidden" aria-hidden="true"></span>
        <span data-i18n="btnExport">Export</span>
      </button>

      <button type="button" id="diag-3d-switch" class="btn-chip" role="switch" aria-checked="false" data-action="toggle-diag" title="Toggle contrast / layout inspection (Shortcut: D)">
        Inspect: Off
      </button>

      <div class="theme-split-group">
        <button type="button" id="btn-3d-theme" class="btn-chip" data-action="cycle-theme-3d" title="Short-click to cycle 5 themes • Hold 420ms for Theme Gallery (Shortcut: T)">Graphite Slate</button>
        <button type="button" id="theme-picker-trigger" class="btn-chip" data-action="open-theme-picker" aria-label="Open Studio Theme Visual Picker" title="Choose Appearance Theme">&#9662;</button>
      </div>

      <button type="button" id="shortcuts-btn" class="btn-chip" data-action="open-shortcuts" aria-label="Open Keyboard Shortcuts Cheat-Sheet" title="Keyboard Shortcuts (Shortcut: ?)"><kbd>?</kbd></button>
    </div>
  </header>

  <!-- EDGE RE-OPEN HANDLES & COMPACT CINEMA TELEMETRY PILL -->
  <button type="button" id="btn-drawer-left" class="drawer-edge-btn" data-action="toggle-left-drawer" title="Expand Story &amp; Physics Controls">&rsaquo; Story &amp; Controls</button>
  <button type="button" id="btn-drawer-right" class="drawer-edge-btn" data-action="toggle-right-drawer" title="Expand Telemetry &amp; Stakeholders">Telemetry &amp; Zones &lsaquo;</button>
  <div id="cinema-telemetry-pill" aria-live="polite">
    <span id="cinema-pill-text" class="mono">18:30 &bull; 138% Afname &darr; &bull; 92&deg;C &bull; LOCKED</span>
    <button type="button" class="btn-chip active" style="padding:2px 8px; font-size:10.5px;" data-action="toggle-cinema">HUD (H)</button>
  </div>

  <!-- 3D WEBGL VIEWPORT, PROJECTED CALLOUT PINS & HOVER TOOLTIP -->
  <main id="viewport-shell">
    <canvas id="gl-canvas" tabindex="0" aria-label="Interactive 3D WebGL Digital Twin of Dutch Electricity Grid Congestion across TenneT 380 kV, Enexis HS/MS Substations, Solar Parks, Industry, EVs, and Neighborhoods"></canvas>
    <div id="pins-layer" aria-label="3D Zone Callout Pins"></div>
    <div id="hover-3d-tooltip" class="hidden" role="tooltip"></div>
  </main>

  <!-- LEFT PANEL: HOW IT HAPPENS (5 STORY CHAPTERS + LIVE PHYSICS & MITIGATION LEVERS) -->
  <aside id="panel-left" class="hud-side-panel" aria-label="How Grid Congestion Happens and Simulation Controls">
    <div class="flex items-center justify-between gap-1">
      <div>
        <div class="hud-kicker" data-i18n="leftKicker">How Grid Congestion Happens</div>
        <h1 class="hud-h2" data-i18n="leftTitle">Interactive 3D Story &amp; Physics Controls</h1>
      </div>
      <button type="button" class="btn-chip" style="padding:3px 7px; font-size:11px;" data-action="toggle-left-drawer" aria-label="Collapse Left Controls Panel" title="Collapse Panel (Cinema: H)">&lsaquo;</button>
    </div>

    <div id="chapters-container" class="chapter-list" role="group" data-roving-group="chapters" aria-label="5 Story Chapters"></div>
    <div id="chapter-explain" class="chapter-narrative" data-spotlight></div>

    <div class="ctrl-block" data-spotlight>
      <div style="display:flex; align-items:center; justify-content:space-between; gap:6px;">
        <span style="font-size:10.5px; font-weight:700; text-transform:uppercase; letter-spacing:0.06em; color:var(--muted);" data-i18n="slidersHead">Live Grid Stress &amp; Diurnal Controls</span>
        <button type="button" id="btn-play-24h" class="btn-chip active" style="padding:2px 8px; font-size:11px;" data-action="toggle-play-24h" data-i18n="btnPlay">Play 24h</button>
      </div>

      <div class="slider-row">
        <div class="slider-head">
          <label for="slider-hour" data-i18n="lblHour">Time of Day (24h Cycle)</label>
          <span id="val-hour" class="mono">18:30</span>
        </div>
        <input id="slider-hour" type="range" class="sim-range" min="0" max="24" step="0.25" value="18.5" />
      </div>

      <div class="slider-row">
        <div class="slider-head">
          <label for="slider-solar" data-i18n="lblSolar">Solar PV &amp; Wind Output</label>
          <span id="val-solar" class="mono">0%</span>
        </div>
        <input id="slider-solar" type="range" class="sim-range" min="0" max="150" step="2" value="0" />
      </div>

      <div class="slider-row">
        <div class="slider-head">
          <label for="slider-demand" data-i18n="lblDemand">EVs, Heat Pumps &amp; Industry</label>
          <span id="val-demand" class="mono">144%</span>
        </div>
        <input id="slider-demand" type="range" class="sim-range" min="30" max="160" step="2" value="144" />
      </div>
    </div>

    <div class="ctrl-block" data-spotlight>
      <div style="font-size:10.5px; font-weight:700; text-transform:uppercase; letter-spacing:0.06em; color:var(--emerald-text);" data-i18n="mitHead">Grid Mitigation &amp; Contract Levers (Click to Toggle)</div>
      <div class="mit-list">
        <button type="button" id="mit-distflow" class="mit-toggle" data-action="toggle-mit" data-mit="distflow" aria-pressed="false">
          <span class="mit-check"></span>
          <span data-i18n="mit1">AC DistFlow Netopening Shift (&minus;18 pp)</span>
        </button>
        <button type="button" id="mit-tdtr" class="mit-toggle" data-action="toggle-mit" data-mit="tdtr" aria-pressed="false">
          <span class="mit-check"></span>
          <span data-i18n="mit2">TDTR / Blokstroom + Netbewust EV (&minus;17 pp)</span>
        </button>
        <button type="button" id="mit-gtoBess" class="mit-toggle" data-action="toggle-mit" data-mit="gtoBess" aria-pressed="false">
          <span class="mit-check"></span>
          <span data-i18n="mit3">GTO Energy Hub + 48 MWh BESS (&minus;15 pp)</span>
        </button>
        <button type="button" id="mit-spitsstrook" class="mit-toggle" data-action="toggle-mit" data-mit="spitsstrook" aria-pressed="false">
          <span class="mit-check"></span>
          <span data-i18n="mit4">Spitsstrook N-1 + CBC Peak Cap (+15% cap)</span>
        </button>
        <button type="button" id="mit-ghostGtv" class="mit-toggle mit-ghost" data-action="toggle-ghost-gtv" aria-pressed="false">
          <span class="mit-check"></span>
          <span data-i18n="mitGhost">Contracted GTV Lock / Spookcapaciteit (105% Booked)</span>
        </button>
      </div>
    </div>
    {nav_next_html}
  </aside>

  <!-- RIGHT PANEL: LIVE TELEMETRY, SCRUBBABLE 24H ENVELOPE & WHO IT AFFECTS -->
  <aside id="panel-right" class="hud-side-panel" aria-label="Live Substation Telemetry and Affected Stakeholders">
    <div class="flex flex-wrap items-center justify-between gap-1">
      <div class="hud-kicker" data-i18n="rightKicker">Live Substation Telemetry &amp; Who It Affects</div>
      <div class="flex items-center gap-1">
        <span id="hud-3d-coords" class="coord-telemetry-pill" title="Live 3D Diorama Coordinates &amp; Voltage Tier">3D (-2.0, 2.8, -1.5 m)</span>
        <button type="button" id="tel-copy-btn" class="copy-chip" data-copy-kind="telemetry" data-copy-key="live" data-i18n="btnCopy" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy</button>
        <button type="button" class="btn-chip" style="padding:3px 7px; font-size:11px;" data-action="toggle-right-drawer" aria-label="Collapse Right Telemetry Panel" title="Collapse Panel (Cinema: H)">&rsaquo;</button>
      </div>
    </div>

    <div class="telemetry-grid">
      <div class="tel-box" data-spotlight>
        <div class="tel-lbl" data-i18n="kpiLoadLbl">HS/MS Transformer Peak</div>
        <div id="kpi-load-val" class="tel-val">138%</div>
        <div id="kpi-load-sub" class="tel-sub">Afname &darr; &bull; Fase 2 met CM</div>
        <div class="tel-meter-track" aria-hidden="true">
          <div id="kpi-load-bar" class="tel-meter-fill"></div>
          <span class="tel-meter-limit" title="100% N-1 Firm Capacity"></span>
        </div>
      </div>
      <div class="tel-box" data-spotlight>
        <div class="tel-lbl" data-i18n="kpiTempLbl">IEC 60076-7 Top-Oil / LV Volt</div>
        <div id="kpi-temp-val" class="tel-val">92&deg;C / 204V</div>
        <div id="kpi-temp-sub" class="tel-sub">&lt;207V EN 50160 Voltage Sag!</div>
      </div>
    </div>

    <div id="queue-status-banner" class="queue-banner">LOCKED &bull; 11,128 GV + &gt;85k Homes Queued</div>

    <div class="ctrl-block" style="padding:7px 9px;" data-spotlight>
      <div style="display:flex; justify-content:space-between; align-items:center; font-size:10.3px; color:var(--muted); margin-bottom:3px; gap:4px;">
        <span data-i18n="chartLbl">Scrubbable 24h Envelope (Click/Drag Time)</span>
        <span id="chart-delta-badge" class="mono">{station_count} st &bull; {def_2026_mw} MW</span>
      </div>
      <svg id="diurnal-svg" viewBox="0 0 336 108" style="display:block; width:100%; height:auto;" role="img" aria-label="Interactive 24-hour substation net load curve versus unmitigated baseline and firm N-1 transformer capacity limits"></svg>
    </div>

    <div>
      <div class="flex items-center justify-between gap-1 mb-1">
        <span style="font-size:10.5px; font-weight:700; text-transform:uppercase; letter-spacing:0.06em; color:var(--muted);" data-i18n="whoHead">Who It Affects &mdash; Click Any Actor or 3D Zone</span>
        <span id="actor-count-badge" class="badge badge-blue mono">Showing 9 of 9</span>
      </div>

      <div class="flex flex-wrap items-center justify-between gap-1 mb-1">
        <div class="pill-group-flip" data-flip-group="zone-cats" role="group" aria-label="Filter 3D Zones by Stakeholder Sector">
          <button type="button" id="zcat-ALL" class="btn-chip active" tabindex="0" style="padding:2px 7px; font-size:10.5px;" data-action="set-zone-cat" data-cat="ALL" data-i18n="zcatAll">All (9)</button>
          <button type="button" id="zcat-GRID" class="btn-chip" tabindex="-1" style="padding:2px 7px; font-size:10.5px;" data-action="set-zone-cat" data-cat="GRID" data-i18n="zcatGrid">Grid (3)</button>
          <button type="button" id="zcat-BIZ" class="btn-chip" tabindex="-1" style="padding:2px 7px; font-size:10.5px;" data-action="set-zone-cat" data-cat="BIZ" data-i18n="zcatBiz">Biz (3)</button>
          <button type="button" id="zcat-CIVIC" class="btn-chip" tabindex="-1" style="padding:2px 7px; font-size:10.5px;" data-action="set-zone-cat" data-cat="CIVIC" data-i18n="zcatCivic">Civic (3)</button>
        </div>
        <label for="actor-filter-search" class="sr-only">Filter 9 3D Zones &amp; Actors</label>
        <input id="actor-filter-search" type="text" class="inline-filter-input" style="min-width:110px; flex:1; padding:3px 8px; font-size:11px;" autocomplete="off"
               data-i18n-placeholder="filterPlaceholder" placeholder="Filter 9 zones..." />
      </div>

      <div id="actor-chips-grid" class="actor-grid" role="group" data-roving-group="actors" aria-label="9 Grid Zones and Affected Actors"></div>
      <div id="actor-empty-wrap" class="hidden mt-1"></div>
    </div>

    <div id="actor-dossier-card" class="actor-dossier" data-spotlight data-tilt></div>
  </aside>

  <div class="hud-bottom-hint" data-i18n="hintBar">
    Drag Orbit &bull; Right-Drag Pan &bull; Scroll Zoom &bull; Drag 24h Chart to Scrub &bull; Keys: 1&ndash;5 Chapters, Space Play, H Cinema, R Random, E Export, ? Help
  </div>

  {modals_html}

{asset_scripts}
  <script>
  (function () {{
    'use strict';
    const CHAPTERS_DATA = {chapters_json};
    const ZONES_DATA = {zones_json};
    const UI_STRINGS_3D = {ui_json};
    const AUDITED_META = {audited_meta_json};
{STANDALONE_DELIGHT_CORE_JS}
{STANDALONE_DELIGHT_CONTROLLER_JS}
{CONGESTION_3D_ENGINE_JS}
  }})();
  </script>
</body>
</html>
"""

    out_path = base_dir / "pages" / "grid_congestion_3d.html"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(readable_page(html_out, page_id="research.3d", nav="none"), encoding="utf-8", newline="\n")
    print(f"Successfully generated {out_path} ({out_path.stat().st_size:,} bytes)")
    return out_path


if __name__ == "__main__":
    build_3d_congestion_page()
