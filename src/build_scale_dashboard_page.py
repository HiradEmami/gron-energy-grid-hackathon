"""
Generates the standalone interactive Dutch Network Congestion Cost & Scale Bento
Dashboard page:
  - `pages/congestion_scale_dashboard.html`

Visually inspired by modern high-craft Bento financial analytics (5x7 LED DotNumber
matrix, 3-band symmetric streamgraph, 56-tick radial scarcity gauge, solid accent KPI
tile, 36-tick & dual 40-tick barcode meters, 3-row monogram unit ledger, mirrored
seasonal waves, regional exposure split + sparklines, and 5 stadium capsule columns),
adapted 100% natively to our zero-CDN institutional design system, 5 Studio Themes,
3-mode localization (`nl` | `en` | `en-nl`), Framer Motion choreography, and audited
Dutch primary-source figures.
"""

from __future__ import annotations

from html_readability import readable_page
from link_policy import SOURCE_LINK_JS

import json
from pathlib import Path

from html_delight_css import HEAD_DELIGHT_TAGS_SUBPAGE
from html_demo_assets import INLINE_CSS
from html_i18n_assets import I18N_BUNDLE
from html_standalone_delight_runtime import (
    STANDALONE_DELIGHT_CONTROLLER_JS,
    STANDALONE_DELIGHT_CORE_JS,
    STANDALONE_EXTRA_DELIGHT_CSS,
    build_standalone_modals_html,
)
from scale_dashboard_assets import (
    SCALE_DASHBOARD_CSS,
    SCALE_DASHBOARD_UI_STRINGS,
    build_scale_dashboard_payload,
)

SCALE_SHORTCUT_CARDS_HTML = r"""
        <div class="subcard">
          <div class="font-bold mb-2">Bento Horizons, Units &amp; Scenarios</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Switch Horizon (2026 / 2030 / 2035 / All)</span><span><kbd>1</kbd> &ndash; <kbd>4</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Valuation Lens (€B / €/HH / GW)</span><span><kbd>U</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Toggle Top-5 Mitigation Scenario</span><span><kbd>S</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Quick Dark Bento / Light Report Toggle</span><span><kbd>B</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Omnibox, Themes, Export &amp; Clipboard</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Focus Global Omnibox</span><span><kbd>/</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Studio Theme / Language</span><span><kbd>T</kbd> / <kbd>L</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Open 6-Format Export Studio / Random</span><span><kbd>E</kbd> / <kbd>R</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Power Copy (Summary / MD / JSON)</span><span><kbd>Click</kbd> / <kbd>Shift</kbd> / <kbd>Alt</kbd></span></div>
        </div>
"""

SCALE_BODY_HTML = r"""
  <section class="bento-shell" id="bento-dashboard-root" aria-label="Dutch Grid Congestion Cost and Scale Bento Dashboard">
    <div class="bento-top">
      <div class="bento-title-block">
        <h1>
          <span data-i18n="sdHeroTitle">Dutch Grid Congestion: Cost &amp; Scale Bento</span>
          <span id="bento-asof" class="bento-title-sub" data-i18n="sdHeroSub">Audited NL &amp; Enexis Financial + Physical Scarcity Ledger (2019–2035)</span>
        </h1>
      </div>

      <div class="bento-ctrls">
        <div class="bento-seg" id="seg-horizon" role="group" aria-label="Time Horizon">
          <button type="button" data-action="set-bento-horizon" data-horizon="2026" aria-pressed="true" tabindex="0" title="2026 Audited Baseline (Shortcut: 1)">2026</button>
          <button type="button" data-action="set-bento-horizon" data-horizon="2030" aria-pressed="false" tabindex="-1" title="2030 Climate &amp; Pre-IBN Horizon (Shortcut: 2)">2030</button>
          <button type="button" data-action="set-bento-horizon" data-horizon="2035" aria-pressed="false" tabindex="-1" title="2035 Enexis IP2026 Horizon (Shortcut: 3)">2035</button>
          <button type="button" data-action="set-bento-horizon" data-horizon="ALL" aria-pressed="false" tabindex="-1" title="Full 2019–2035 Arc (Shortcut: 4)">All</button>
        </div>

        <div class="bento-seg" id="seg-unit" role="group" aria-label="Valuation Lens">
          <button type="button" data-action="set-bento-unit" data-unit="EUR_B" aria-pressed="true" tabindex="0" title="Macroeconomic Euros in Billions (Shortcut: U)">&euro; Bn</button>
          <button type="button" data-action="set-bento-unit" data-unit="EUR_HH" aria-pressed="false" tabindex="-1" title="Annual Cost per Dutch Household — 8.4M Homes (Shortcut: U)">&euro; / HH</button>
          <button type="button" data-action="set-bento-unit" data-unit="PHYS" aria-pressed="false" tabindex="-1" title="Physical Queue GW &amp; Flex GWh (Shortcut: U)">GW &amp; GWh</button>
        </div>

        <div class="bento-seg" id="seg-scenario" role="group" aria-label="Mitigation Scenario">
          <button type="button" data-action="set-bento-scenario" data-scenario="baseline" aria-pressed="true" tabindex="0" title="Unmitigated Scarcity Trajectory (Shortcut: S)">Unmitigated</button>
          <button type="button" data-action="set-bento-scenario" data-scenario="mitigated" aria-pressed="false" tabindex="-1" title="With Top-5 Portfolio Relief &amp; Fast Build (Shortcut: S)">+ Top-5 Relief</button>
        </div>

        <button type="button" id="bento-dark-quick-btn" class="btn-chip" data-action="toggle-bento-dark" title="Toggle Dark Bento Showcase vs. Editorial Light Surface (Shortcut: B)">Dark Bento</button>
      </div>
    </div>

    <div class="bento-grid" id="bento-grid">
      <!-- CARD 1 (SPAN 8, H1): MACRO COST & QUEUE STREAMGRAPH + 5x7 LED DOT NUMBER -->
      <section class="bento-card bento-h1" id="bento-stream" data-spotlight aria-label="Annual National Congestion Cost and Queue Streamgraph">
        <div class="bento-bg"></div>
        <div class="bento-core"></div>
        <div class="bento-rim"></div>
        <div class="bento-in">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <div class="bento-ttl">
              <span data-i18n="sdStreamTitle">Annual National Congestion Cost &amp; Queue Scale</span>
              <button type="button" class="copy-chip" data-copy-kind="claim" data-copy-key="CNG-07" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">CNG-07</button>
            </div>
            <div class="bento-legend">
              <span><i style="background:var(--bento-band-ind)"></i><em style="font-style:normal;" data-i18n="sdLegInd">Industry &amp; SMEs (44%)</em></span>
              <span><i style="background:var(--bento-band-hsg)"></i><em style="font-style:normal;" data-i18n="sdLegHsg">Housing &amp; LV (24%)</em></span>
              <span><i style="background:var(--bento-band-sys)"></i><em style="font-style:normal;" data-i18n="sdLegSys">Curtailment &amp; Diesel (32%)</em></span>
            </div>
          </div>

          <div class="flex flex-wrap items-baseline gap-3 mt-2">
            <svg id="bento-dot-num" class="bento-dots" height="44" role="img" aria-label="€25.0B"></svg>
            <span class="bento-delta" id="bento-stream-delta">&euro;10B&ndash;&euro;40B/yr BCG/NBNL range</span>
            <span class="bento-muted" id="bento-stream-sub">&bull; Authored scenario &bull; Not measured annual damage</span>
          </div>

          <div class="bento-plot-stage" id="bento-stream-box">
            <svg id="bento-stream-svg" aria-label="Symmetric 3-channel congestion damage streamgraph 2019 to 2035"></svg>
            <div id="bento-stream-callouts" class="bento-callouts"></div>
          </div>
        </div>
      </section>

      <!-- CARD 2 (SPAN 4, H1): 56-TICK RADIAL NATIONAL PC6 SCARCITY GAUGE -->
      <section class="bento-card bento-h1" id="bento-gauge" data-spotlight aria-label="National PC6 Postcode Scarcity Gauge">
        <div class="bento-bg"></div>
        <div class="bento-core"></div>
        <div class="bento-rim"></div>
        <div class="bento-in" style="justify-content:space-between;">
          <div class="flex items-start justify-between gap-2">
            <div>
              <div class="bento-ttl" data-i18n="sdGaugeTitle">National PC6 Scarcity Lock</div>
              <div class="bento-muted mt-1" id="bento-gauge-sub" data-i18n="sdGaugeSub">462,940 Dutch PC6 Postcodes (Q1 2026)</div>
            </div>
            <button type="button" class="copy-chip" data-copy-kind="claim" data-copy-key="CNG-01" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">CNG-01</button>
          </div>

          <div style="position:relative; height:208px; margin:2px -6px 0;">
            <svg id="bento-gauge-svg" viewBox="0 0 400 220" width="100%" height="100%" aria-label="56-tick radial postcode scarcity gauge"></svg>
            <div style="position:absolute; left:0; right:0; bottom:8px; text-align:center; pointer-events:none;">
              <div id="bento-gauge-pct" class="bento-big" style="font-size:48px; font-weight:250;">94.0%</div>
              <div id="bento-gauge-caption" class="bento-muted" style="margin-top:4px;">434,989 PC6 Afname Locked &bull; 72.1% Opwek</div>
            </div>
          </div>

          <div class="bento-legend" id="bento-gauge-legend" style="justify-content:space-between; row-gap:6px;"></div>
        </div>
      </section>

      <!-- CARD 3 (SPAN 3, H2 — SOLID ACCENT TILE): 2040 SYSTEM CAPEX & ACCELERATION GAIN -->
      <section class="bento-card bento-kpi bento-h2 bento-solid" id="bento-capex" data-copy-kind="claim" data-copy-key="CNG-08" style="cursor:pointer;" title="Click to copy IBO 2040 €195B CapEx &amp; €8B–€30B/yr acceleration citation" aria-label="2040 Cumulative Grid CapEx KPI">
        <div class="bento-rim"></div>
        <div class="bento-in" style="justify-content:space-between;">
          <div class="flex items-start justify-between gap-2">
            <span class="bento-cap" data-i18n="sdKpiCapexCap">2040 System Grid CapEx (IBO)</span>
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>
          </div>
          <div class="bento-big" id="bento-capex-val" style="font-weight:350;">&euro;195B</div>
          <div class="flex flex-wrap items-center justify-between gap-1">
            <span class="bento-chip-dark" id="bento-capex-chip" data-i18n="sdKpiCapexChip">+&euro;8B&ndash;&euro;30B/yr fast-build gain</span>
            <span style="font-size:11px; font-weight:650; opacity:0.86;" id="bento-capex-note">Enexis &gt;&euro;22B ('26&ndash;'35)</span>
          </div>
        </div>
      </section>

      <!-- CARD 4 (SPAN 3, H2 — GLASS + 36-TICK BARCODE): QUEUE BACKLOG & 2030 IBN CLIFF -->
      <section class="bento-card bento-kpi bento-h2" id="bento-backlog" data-spotlight aria-label="Large-User Queue Backlog and 2030 Commissioning Cliff">
        <div class="bento-in" style="justify-content:space-between;">
          <div class="flex items-center justify-between gap-2">
            <span class="bento-cap" data-i18n="sdKpiBacklogCap">GV Queue &amp; 2030 IBN Cliff</span>
            <span class="bento-delta" id="bento-backlog-badge">Assumed 84% &ge; 2030</span>
          </div>
          <div class="flex items-baseline gap-2">
            <span class="bento-big" id="bento-backlog-val">15,498</span>
            <span class="bento-muted" id="bento-backlog-unit">DSO GV requests (9.99 GW)</span>
          </div>
          <div>
            <svg id="bento-backlog-bars" viewBox="0 0 260 24" width="100%" height="24" preserveAspectRatio="none" aria-label="36-tick commissioning cliff barcode"></svg>
            <div class="bento-muted mt-1" id="bento-backlog-sub" style="font-size:11px;">8&ndash;12 yr HV build vs. 11,128 Enexis GV queue</div>
          </div>
        </div>
      </section>

      <!-- CARD 5 (SPAN 3, H2 — GLASS + 3 MONOGRAM ROWS): UNIT WELFARE & TARIFF LEDGER -->
      <section class="bento-card bento-kpi bento-h2" id="bento-unitledger" data-spotlight aria-label="Unit Welfare Loss and Household Tariff Ledger">
        <div class="bento-in">
          <div class="flex items-center justify-between gap-2 mb-2">
            <span class="bento-cap" data-i18n="sdKpiLedgerCap">Unit Welfare &amp; Tariff Ledger</span>
            <span class="bento-muted mono" id="bento-ledger-tag">Ecorys / ACM</span>
          </div>
          <div id="bento-ledger-rows" class="bento-ledger-list"></div>
        </div>
      </section>

      <!-- CARD 6 (SPAN 3, H2 — GLASS + DUAL 40-TICK BARCODES): NON-COPPER RELIEF & EXECUTION -->
      <section class="bento-card bento-kpi bento-h2" id="bento-relief" data-spotlight aria-label="Non-Copper Peak Relief and LV Execution Meters">
        <div class="bento-in" style="justify-content:space-between;">
          <div class="flex items-center justify-between gap-2">
            <span class="bento-cap" data-i18n="sdKpiReliefCap">Non-Copper Relief &amp; Execution</span>
            <button type="button" class="copy-chip" data-copy-kind="claim" data-copy-key="CNG-10" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">CNG-10</button>
          </div>
          <div id="bento-relief-meters" style="display:flex; flex-direction:column; gap:12px;"></div>
        </div>
      </section>

      <!-- CARD 7 (SPAN 5, H3): MIRRORED SEASONAL STRESS WAVES (AFNAME UP VS OPWEK DOWN) -->
      <section class="bento-card bento-h3" id="bento-waves" data-spotlight aria-label="Mirrored Seasonal Demand Scarcity versus Solar Export Curtailment Waves">
        <div class="bento-bg"></div>
        <div class="bento-core"></div>
        <div class="bento-rim"></div>
        <div class="bento-in">
          <div class="flex flex-wrap items-start justify-between gap-2">
            <div>
              <div class="bento-ttl" data-i18n="sdWavesTitle">Seasonal Stress: Afname (&uarr;) vs. Opwek (&darr;)</div>
              <div class="bento-muted mt-1" data-i18n="sdWavesSub">Winter Dunkelflaute deficit vs. summer solar/EPEX curtailment</div>
            </div>
            <div class="bento-legend" style="font-size:11px;">
              <span><i style="background:var(--bento-t1)"></i>2026</span>
              <span><i style="background:var(--bento-t2); opacity:0.65;"></i>2030</span>
              <span><i style="background:var(--bento-t3); opacity:0.45;"></i>2035</span>
            </div>
          </div>

          <div class="flex flex-wrap items-baseline gap-2 mt-2">
            <span class="bento-big" id="bento-waves-hero" style="font-size:30px;">584 hrs</span>
            <span class="bento-delta" id="bento-waves-delta">&le;0 &euro;/MWh EPEX ('25)</span>
            <span class="bento-muted" id="bento-waves-note">&bull; &minus;10&deg;C winter peak vs. 29.4 GWp PV</span>
          </div>

          <div class="bento-plot-stage" id="bento-waves-box">
            <svg id="bento-waves-svg" aria-label="Mirrored seasonal Afname and Opwek stress waves"></svg>
          </div>
        </div>
      </section>

      <!-- CARD 8 (SPAN 4, H3): REGIONAL EXPOSURE SPLIT BAR + 3 AREA-WASH SPARKLINES -->
      <section class="bento-card bento-h3" id="bento-regions" data-spotlight aria-label="Regional Economic Exposure Split and 2035 Surge Trajectories">
        <div class="bento-bg"></div>
        <div class="bento-core"></div>
        <div class="bento-rim"></div>
        <div class="bento-in">
          <div class="flex items-center justify-between gap-2">
            <div class="bento-ttl" data-i18n="sdRegionsTitle">Regional Exposure &amp; 2035 Surge</div>
            <span class="bento-delta" id="bento-regions-badge">12 Provinces</span>
          </div>
          <div id="bento-split-bar" class="bento-split-bar" role="img" aria-label="Regional damage share split: 41% FGU &amp; Randstad, 38% South NL, 21% North/East/Zeeland"></div>
          <div id="bento-region-rows" class="bento-region-rows"></div>
        </div>
      </section>

      <!-- CARD 9 (SPAN 3, H3): TOP-5 SOLUTIONS STADIUM CAPSULE COLUMNS -->
      <section class="bento-card bento-h3" id="bento-capsules" data-spotlight aria-label="Top-5 Solutions Unlocked Capacity and Cost Savings Capsules">
        <div class="bento-bg"></div>
        <div class="bento-core"></div>
        <div class="bento-rim"></div>
        <div class="bento-in">
          <div class="flex items-center justify-between gap-2">
            <div class="bento-ttl" data-i18n="sdCapsulesTitle">Top-5 Relief Yield</div>
            <a href="grid_congestion_nl.html#cng-sec-top5" class="copy-chip" style="text-decoration:none;" title="Open Full MCDA Top-5 Rubric in Congestion Guide">MCDA &nearr;</a>
          </div>
          <div class="flex items-baseline gap-2 mt-2">
            <span class="bento-big" id="bento-caps-hero" style="font-size:32px;">+37.8 GW</span>
            <span class="bento-delta" id="bento-caps-delta">&minus;&euro;17.0B/yr</span>
          </div>
          <div class="bento-muted" id="bento-caps-sub" style="margin-bottom:8px;">Combined gross non-copper + fast-build portfolio</div>
          <div class="bento-plot-stage" id="bento-caps-box">
            <svg id="bento-caps-svg" aria-label="5 stadium capsule columns for Top-5 Dutch congestion solutions"></svg>
          </div>
        </div>
      </section>
    </div>
  </section>

  <!-- MACRO SCALE COMPARATOR STRIP -->
  <section class="card mt-4" id="scale-comparators-sec" data-scroll-reveal aria-label="Macroeconomic and Physical Scale Benchmarks">
    <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
      <div>
        <h2 style="margin:0; font-size:1.15rem;" data-i18n="sdCompHeading">Macroeconomic &amp; Physical Scale Benchmarks &mdash; How Big Is &euro;10B&ndash;&euro;40B/yr?</h2>
        <p class="text-xs text-muted mt-1" style="margin-bottom:0;" data-i18n="sdCompSub">Click any card to copy summary &bull; Shift+Click for Markdown citation &bull; Alt+Click for JSON record</p>
      </div>
      <div class="flex flex-wrap gap-2">
        <a href="grid_congestion_nl.html" class="btn-chip active">Full Policy &amp; Top-5 Analysis &rarr;</a>
        <a href="../index.html" class="btn-chip">119-Station Enexis GIS Atlas &rarr;</a>
      </div>
    </div>
    <div id="scale-comp-grid" class="scale-comp-grid"></div>
  </section>

  <!-- FILTERABLE PRIMARY-SOURCE COST & SCALE LEDGER -->
  <section class="card mt-4" id="scale-ledger-sec" data-scroll-reveal aria-label="Audited Cost and Scale Evidence Ledger">
    <div class="filter-toolbar">
      <div>
        <h2 style="margin:0; font-size:1.12rem;" data-i18n="sdLedgerHeading">Primary-Source Financial &amp; Physical Scale Ledger (28 Audited Claims)</h2>
        <div class="text-xs text-muted mt-1" id="scale-ledger-count">Showing 28 of 28 reviewed source claims</div>
      </div>
      <div class="flex flex-wrap items-center gap-2">
        <div class="pill-group-flip" data-flip-group="scale-cat" role="group" aria-label="Filter Evidence Category">
          <button type="button" class="btn-chip active" data-action="set-scale-cat" data-cat="ALL" tabindex="0">All (28)</button>
          <button type="button" class="btn-chip" data-action="set-scale-cat" data-cat="Economics" tabindex="-1">Economics</button>
          <button type="button" class="btn-chip" data-action="set-scale-cat" data-cat="National Scarcity" tabindex="-1">National</button>
          <button type="button" class="btn-chip" data-action="set-scale-cat" data-cat="Enexis Matrix" tabindex="-1">Enexis</button>
          <button type="button" class="btn-chip" data-action="set-scale-cat" data-cat="Solutions &amp; Trials" tabindex="-1">Solutions</button>
        </div>
        <div class="inline-filter-wrap">
          <label for="scale-ledger-search" class="sr-only">Filter Scale &amp; Cost Claims</label>
          <input id="scale-ledger-search" type="search" class="inline-filter-input" placeholder="Filter €195B, BCG, Ecorys, PC6, Moerdijk..." autocomplete="off" />
        </div>
      </div>
    </div>
    <div id="scale-empty-wrap" class="hidden"></div>
    <div style="overflow-x:auto;">
      <table class="data-table" style="width:100%; border-collapse:collapse; font-size:12.2px;">
        <thead>
          <tr style="border-bottom:1px solid var(--border-strong); text-align:left;">
            <th style="padding:8px 10px;">ID</th>
            <th style="padding:8px 10px;">Category</th>
            <th style="padding:8px 10px;">Audited Scale / Cost Metric</th>
            <th style="padding:8px 10px;">Empirical Finding &amp; Scope</th>
            <th style="padding:8px 10px;">Primary Source</th>
            <th style="padding:8px 10px;">Copy</th>
          </tr>
        </thead>
        <tbody id="scale-ledger-tbody"></tbody>
      </table>
    </div>
  </section>

  <!-- SHARED FLOATING GLASS TOOLTIP -->
  <div id="bento-tooltip" class="bento-tip" role="status" aria-live="polite"></div>
"""

SCALE_RUNTIME_JS = SOURCE_LINK_JS + r"""
    const SCALE_DATA = deepFreezeDataset(__RAW_SCALE_DATA__);
    const I18N_BUNDLE = deepFreezeDataset(__RAW_I18N_BUNDLE__);
    const NS = 'http://www.w3.org/2000/svg';

    let currentStudioTheme = 'academic-light';
    let currentLangMode = 'en-nl';
    let bootHydrating = true;
    let delightCtrl = null;

    const bentoState = {
      horizon: '2026',      // '2026' | '2030' | '2035' | 'ALL'
      unit: 'EUR_B',        // 'EUR_B' | 'EUR_HH' | 'PHYS'
      scenario: 'baseline', // 'baseline' | 'mitigated'
      ledgerCat: 'ALL',
      ledgerQuery: ''
    };

    const discoveryBag = new ShuffleBag(SCALE_DATA.evidence_ledger.length);

    /* ------------------------------------------------------------------ */
    /*  5x7 SVG LED Dot-Matrix Glyphs (Inspired by FinanceBento DotNumber) */
    /* ------------------------------------------------------------------ */
    const DOT_GLYPHS = Object.freeze({
      '0': ['01110','10001','10011','10101','11001','10001','01110'],
      '1': ['00100','01100','00100','00100','00100','00100','01110'],
      '2': ['01110','10001','00001','00110','01000','10000','11111'],
      '3': ['11110','00001','00001','01110','00001','00001','11110'],
      '4': ['00010','00110','01010','10010','11111','00010','00010'],
      '5': ['11111','10000','11110','00001','00001','10001','01110'],
      '6': ['00110','01000','10000','11110','10001','10001','01110'],
      '7': ['11111','00001','00010','00100','01000','01000','01000'],
      '8': ['01110','10001','10001','01110','10001','10001','01110'],
      '9': ['01110','10001','10001','01111','00001','00010','01100'],
      '€': ['00111','01000','11110','01000','11110','01000','00111'],
      'B': ['11110','10001','10001','11110','10001','10001','11110'],
      'G': ['01110','10001','10000','10111','10001','10001','01110'],
      'W': ['10001','10001','10001','10101','10101','11011','10001'],
      'H': ['10001','10001','10001','11111','10001','10001','10001'],
      'k': ['10000','10010','10100','11000','10100','10010','10001'],
      '+': ['00000','00100','00100','11111','00100','00100','00000'],
      '-': ['00000','00000','00000','11111','00000','00000','00000'],
      '.': ['00','00','00','00','00','11','11'],
      ',': ['00','00','00','00','11','01','10'],
      ' ': ['00','00','00','00','00','00','00']
    });

    function svgEl(tag, attrs = {}, parent = null) {
      const node = document.createElementNS(NS, tag);
      for (const [k, v] of Object.entries(attrs)) {
        node.setAttribute(k, String(v));
      }
      if (parent) parent.appendChild(node);
      return node;
    }

    function measureStage(boxId, fallbackW, fallbackH) {
      const box = document.getElementById(boxId);
      if (!box) return { box: null, W: fallbackW, H: fallbackH };
      const rect = typeof box.getBoundingClientRect === 'function' ? box.getBoundingClientRect() : null;
      const cw = Number(box.clientWidth) || (rect && Number(rect.width)) || fallbackW;
      const ch = Number(box.clientHeight) || (rect && Number(rect.height)) || fallbackH;
      return {
        box,
        W: Math.max(220, cw === 620 && !box.clientWidth ? fallbackW : cw),
        H: Math.max(120, ch === 575 && !box.clientHeight ? fallbackH : ch)
      };
    }

    function smoothPath(pts) {
      if (!pts || !pts.length) return '';
      if (pts.length === 1) return 'M' + pts[0][0].toFixed(1) + ',' + pts[0][1].toFixed(1);
      let d = 'M' + pts[0][0].toFixed(1) + ',' + pts[0][1].toFixed(1);
      for (let i = 0; i < pts.length - 1; i++) {
        const p0 = pts[i - 1] || pts[i];
        const p1 = pts[i];
        const p2 = pts[i + 1];
        const p3 = pts[i + 2] || p2;
        const c1x = p1[0] + (p2[0] - p0[0]) / 6;
        const c1y = p1[1] + (p2[1] - p0[1]) / 6;
        const c2x = p2[0] - (p3[0] - p1[0]) / 6;
        const c2y = p2[1] - (p3[1] - p1[1]) / 6;
        d += ' C' + c1x.toFixed(1) + ',' + c1y.toFixed(1) + ' ' + c2x.toFixed(1) + ',' + c2y.toFixed(1) + ' ' + p2[0].toFixed(1) + ',' + p2[1].toFixed(1);
      }
      return d;
    }

    function bandPath(upper, lower) {
      if (!upper.length || !lower.length) return '';
      const rev = lower.slice().reverse();
      return smoothPath(upper) + ' L' + rev[0][0].toFixed(1) + ',' + rev[0][1].toFixed(1) + smoothPath(rev).slice(1) + ' Z';
    }

    function showBentoTip(ev, titleText, rows) {
      const tip = document.getElementById('bento-tooltip');
      if (!tip) return;
      const rowsHtml = (rows || []).map(r => (
        '<div class="tip-row">' +
          '<span>' + (r.color ? '<i style="background:' + escapeHtml(r.color) + '"></i>' : '') + escapeHtml(r.label) + '</span>' +
          '<b>' + escapeHtml(r.val) + '</b>' +
        '</div>'
      )).join('');
      tip.innerHTML = '<div class="tip-title">' + escapeHtml(titleText) + '</div>' + rowsHtml;
      tip.classList.add('on');
      const vw = (typeof window !== 'undefined' && window.innerWidth) || 1280;
      const vh = (typeof window !== 'undefined' && window.innerHeight) || 800;
      const cx = (ev && typeof ev.clientX === 'number') ? ev.clientX : 320;
      const cy = (ev && typeof ev.clientY === 'number') ? ev.clientY : 240;
      const left = Math.min(vw - 250, Math.max(10, cx + 16));
      const top = Math.min(vh - 140, Math.max(10, cy - 18));
      tip.style.left = left + 'px';
      tip.style.top = top + 'px';
    }

    function hideBentoTip() {
      const tip = document.getElementById('bento-tooltip');
      if (tip) tip.classList.remove('on');
    }

    /* ------------------------------------------------------------------ */
    /*  60-FPS Leak-Free Graph Tween Engine (Respects Reduced Motion)     */
    /* ------------------------------------------------------------------ */
    const activeGraphTweens = new Map();
    let lastDotHeroVal = null;
    let lastGaugePctVal = null;
    let lastCapexNumVal = null;
    let lastBacklogNumVal = null;

    function easeOutQuart(t) {
      const u = 1 - Math.max(0, Math.min(1, t));
      return 1 - u * u * u * u;
    }

    function easeOutBack(t) {
      const p = Math.max(0, Math.min(1, t));
      const c1 = 1.38;
      const c3 = c1 + 1;
      return 1 + c3 * Math.pow(p - 1, 3) + c1 * Math.pow(p - 1, 2);
    }

    function stopAllGraphTweens() {
      activeGraphTweens.forEach(ctrl => {
        if (ctrl && typeof ctrl.cancel === 'function') ctrl.cancel();
      });
      activeGraphTweens.clear();
    }

    function runGraphTween(key, durationMs, stepFn) {
      const prev = activeGraphTweens.get(key);
      if (prev && typeof prev.cancel === 'function') prev.cancel();
      if (!canAnimate()) {
        stepFn(1);
        return;
      }
      const dur = Math.max(120, Number(durationMs) || 820);
      const nowFn = () => (typeof performance !== 'undefined' && typeof performance.now === 'function' ? performance.now() : Date.now());
      const startTs = nowFn();
      let cancelled = false;
      let fid = 0;
      stepFn(0);
      const tick = () => {
        if (cancelled) return;
        const elapsed = Math.max(0, nowFn() - startTs);
        const rawP = Math.min(1, elapsed / dur);
        stepFn(rawP);
        if (rawP < 1) {
          fid = TimerRegistry.requestFrame(tick, 'bento-tween-' + key);
        } else {
          activeGraphTweens.delete(key);
        }
      };
      fid = TimerRegistry.requestFrame(tick, 'bento-tween-' + key);
      activeGraphTweens.set(key, {
        cancel() {
          cancelled = true;
          TimerRegistry.cancelFrame(fid);
          activeGraphTweens.delete(key);
        }
      });
    }

    function approxCurveLength(pts) {
      let len = 0;
      for (let i = 1; i < pts.length; i++) {
        const dx = pts[i][0] - pts[i - 1][0];
        const dy = pts[i][1] - pts[i - 1][1];
        len += Math.sqrt(dx * dx + dy * dy);
      }
      return Math.max(24, len * 1.08);
    }

    /* ------------------------------------------------------------------ */
    /*  DotNumber Renderer & Live LED Matrix Count-Up                     */
    /* ------------------------------------------------------------------ */
    function renderDotNumber(textStr, ariaOverride = '') {
      const svg = document.getElementById('bento-dot-num');
      if (!svg) return 0;
      svg.innerHTML = '';
      const pitch = 5.4;
      const radius = 1.95;
      let cursorX = 0;
      let litDots = 0;

      for (const ch of String(textStr || '')) {
        const g = DOT_GLYPHS[ch];
        if (!g) { cursorX += 6; continue; }
        const cols = g[0].length;
        const grp = svgEl('g', { transform: 'translate(' + cursorX.toFixed(1) + ', 2)' }, svg);
        for (let r = 0; r < 7; r++) {
          for (let c = 0; c < cols; c++) {
            const on = g[r][c] === '1';
            if (on) litDots++;
            const dot = svgEl('circle', {
              cx: (c * pitch + radius).toFixed(1),
              cy: (r * pitch + radius).toFixed(1),
              r: radius,
              fill: on ? 'var(--bento-dot-on)' : 'var(--bento-dot-off)',
              opacity: on ? '1' : '0.28'
            }, grp);
            dot.style.transform = on ? 'scale(1)' : 'scale(0.68)';
          }
        }
        cursorX += cols * pitch + (cols <= 2 ? 3.5 : 5.2);
      }

      const totalW = Math.max(60, Math.ceil(cursorX));
      svg.setAttribute('width', String(totalW));
      svg.setAttribute('viewBox', '0 0 ' + totalW + ' 42');
      svg.setAttribute('aria-label', String(ariaOverride || textStr));
      return litDots;
    }

    function animateDotHero(targetTotal, animate = true) {
      const finalLabel = formatDotHero(targetTotal);
      const fromVal = lastDotHeroVal === null ? 0 : lastDotHeroVal;
      lastDotHeroVal = targetTotal;
      if (!animate || !canAnimate() || Math.abs(targetTotal - fromVal) < 0.01) {
        renderDotNumber(finalLabel, finalLabel);
        return;
      }
      runGraphTween('dot-hero', 840, (rawP) => {
        if (rawP >= 1) {
          renderDotNumber(finalLabel, finalLabel);
        } else {
          const cur = fromVal + (targetTotal - fromVal) * easeOutQuart(rawP);
          renderDotNumber(formatDotHero(cur), finalLabel);
        }
      });
    }

    /* ------------------------------------------------------------------ */
    /*  Value Formatting by Active Valuation Lens + Scenario + Horizon    */
    /* ------------------------------------------------------------------ */
    function getHorizonSlice() {
      const all = SCALE_DATA.history_series;
      if (bentoState.horizon === '2026') return all.filter(d => d.year <= 2026);
      if (bentoState.horizon === '2030') return all.filter(d => d.year <= 2030);
      return all.slice();
    }

    function computeRowChannels(row) {
      const mult = bentoState.scenario === 'mitigated' ? row.mit_factor : 1.0;
      if (bentoState.unit === 'EUR_B') {
        return [row.ind_b * mult, row.hsg_b * mult, row.sys_b * mult];
      }
      if (bentoState.unit === 'EUR_HH') {
        // Convert €B national to € / household across 8.40M NL households
        const hhFactor = 1000 / SCALE_DATA.households_nl_millions;
        return [row.ind_b * mult * hhFactor, row.hsg_b * mult * hhFactor, row.sys_b * mult * hhFactor];
      }
      // Physical GW lens: split gross queue GW proportionally (44% ind/comm, 24% LV/housing, 32% renewable/storage)
      const q = row.queue_gw * (bentoState.scenario === 'mitigated' ? (0.42 + 0.16 * row.mit_factor) : 1.0);
      return [q * 0.44, q * 0.24, q * 0.32];
    }

    function formatDotHero(totalVal) {
      if (bentoState.unit === 'EUR_B') {
        return '€' + totalVal.toFixed(1) + 'B';
      }
      if (bentoState.unit === 'EUR_HH') {
        return '€' + Math.round(totalVal).toLocaleString('en-US');
      }
      return totalVal.toFixed(1) + 'GW';
    }

    function formatChannelTipValue(v) {
      if (bentoState.unit === 'EUR_B') return '€' + v.toFixed(2) + 'B/yr';
      if (bentoState.unit === 'EUR_HH') return '€' + Math.round(v).toLocaleString('en-US') + '/HH';
      return v.toFixed(2) + ' GW';
    }

    /* ------------------------------------------------------------------ */
    /*  CARD 1: Symmetric 3-Channel Streamgraph                           */
    /* ------------------------------------------------------------------ */
    function drawStreamgraph(animate = true) {
      const { W, H } = measureStage('bento-stream-box', 680, 215);
      const svg = document.getElementById('bento-stream-svg');
      const calloutBox = document.getElementById('bento-stream-callouts');
      if (!svg) return;
      svg.innerHTML = '';
      if (calloutBox) calloutBox.innerHTML = '';
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);

      const rows = getHorizonSlice();
      const n = rows.length;
      if (n < 2) return;

      const padB = 24;
      const plotH = H - padB;
      const midY = plotH * 0.50;
      const xAt = (i) => (i / (n - 1)) * W;

      const chMatrix = rows.map(computeRowChannels);
      const totals = chMatrix.map(c => c[0] + c[1] + c[2]);
      const maxTot = Math.max(0.01, ...totals);
      const kScale = (plotH * 0.80) / maxTot;

      const defs = svgEl('defs', {}, svg);
      const lg = svgEl('linearGradient', { id: 'bentoFadeGrad', x1: '0', x2: '1', y1: '0', y2: '0' }, defs);
      svgEl('stop', { offset: '0%', 'stop-color': '#ffffff', 'stop-opacity': '0.18' }, lg);
      svgEl('stop', { offset: '18%', 'stop-color': '#ffffff', 'stop-opacity': '1' }, lg);
      svgEl('stop', { offset: '100%', 'stop-color': '#ffffff', 'stop-opacity': '1' }, lg);
      const mask = svgEl('mask', { id: 'bentoLeftMask' }, defs);
      svgEl('rect', { x: 0, y: 0, width: W, height: H, fill: 'url(#bentoFadeGrad)' }, mask);

      // Vertical dashed year guides & axis labels
      const step = n > 11 ? 2 : 1;
      for (let i = 0; i < n; i += step) {
        const x = xAt(i);
        svgEl('line', {
          x1: x.toFixed(1), x2: x.toFixed(1), y1: 6, y2: plotH - 2,
          stroke: 'var(--bento-hair)', 'stroke-dasharray': '2 4'
        }, svg);
        const lbl = svgEl('text', {
          x: i === 0 ? 4 : (i === n - 1 ? W - 4 : x.toFixed(1)),
          y: H - 5,
          'text-anchor': i === 0 ? 'start' : (i === n - 1 ? 'end' : 'middle'),
          fill: 'var(--bento-t3)',
          'font-size': '11',
          'font-weight': '600'
        }, svg);
        lbl.textContent = String(rows[i].year);
      }

      const streamG = svgEl('g', { mask: 'url(#bentoLeftMask)' }, svg);
      const bandColors = ['var(--bento-band-ind)', 'var(--bento-band-hsg)', 'var(--bento-band-sys)'];
      const bandOpacities = ['0.92', '0.86', '0.88'];
      const paths = bandColors.map((col, idx) => svgEl('path', {
        fill: col,
        'fill-opacity': bandOpacities[idx],
        stroke: 'rgba(255,255,255,0.22)',
        'stroke-width': '0.6'
      }, streamG));

      function paintAtRawProgress(rawP) {
        const bandProgs = [0, 1, 2].map(k => {
          if (rawP >= 1) return 1;
          const delayed = Math.max(0, Math.min(1, (rawP - k * 0.08) / 0.84));
          return 0.04 + 0.96 * easeOutQuart(delayed);
        });
        const stacks = chMatrix.map(ch => {
          const scaled = [ch[0] * kScale * bandProgs[0], ch[1] * kScale * bandProgs[1], ch[2] * kScale * bandProgs[2]];
          const tot = scaled[0] + scaled[1] + scaled[2];
          let y = midY - tot / 2;
          return scaled.map(hSeg => {
            const y0 = y;
            y += hSeg;
            return [y0, y];
          });
        });
        for (let k = 0; k < 3; k++) {
          const upper = stacks.map((s, idx) => [xAt(idx), s[k][0]]);
          const lower = stacks.map((s, idx) => [xAt(idx), s[k][1]]);
          paths[k].setAttribute('d', bandPath(upper, lower));
        }
      }

      if (animate && canAnimate()) {
        runGraphTween('stream-bands', 880, paintAtRawProgress);
      } else {
        paintAtRawProgress(1);
      }

      // Milestone Callout Pills with Staggered Entrance
      if (calloutBox) {
        const pickIndices = n >= 12
          ? [3, 7, n - 1]
          : [Math.max(1, Math.floor(n * 0.38)), n - 1];
        pickIndices.forEach((idx, pIdx) => {
          if (!rows[idx]) return;
          const xPct = Math.min(91, Math.max(11, (idx / (n - 1)) * 100));
          const yOff = pIdx % 2 === 0 ? 28 : 72;
          const pill = document.createElement('div');
          pill.className = 'bento-callout-pill';
          pill.style.left = xPct.toFixed(1) + '%';
          pill.style.top = yOff + '%';
          pill.textContent = rows[idx].year + ' • ' + formatDotHero(totals[idx]);
          if (animate && canAnimate()) {
            pill.style.opacity = '0';
            pill.style.transform = 'translate(-50%, calc(-50% + 8px)) scale(0.92)';
            TimerRegistry.setTimer(() => {
              pill.style.opacity = '1';
              pill.style.transform = 'translate(-50%, -50%) scale(1)';
            }, 220 + pIdx * 110, 'bento-pill');
          }
          calloutBox.appendChild(pill);
        });
      }

      // Update Hero DotNumber & Delta Badges
      const focusIdx = bentoState.horizon === 'ALL'
        ? rows.findIndex(r => r.year === 2026)
        : (rows.length - 1);
      const heroRow = rows[Math.max(0, focusIdx)];
      const heroChannels = computeRowChannels(heroRow);
      const heroTotal = heroChannels[0] + heroChannels[1] + heroChannels[2];
      animateDotHero(heroTotal, animate);

      const deltaEl = document.getElementById('bento-stream-delta');
      const subEl = document.getElementById('bento-stream-sub');
      const isNl = currentLangMode === 'nl';
      if (deltaEl) {
        if (bentoState.scenario === 'mitigated') {
          const baseSum = heroRow.ind_b + heroRow.hsg_b + heroRow.sys_b;
          const savedB = baseSum * (1 - heroRow.mit_factor);
          deltaEl.textContent = (isNl ? '−€' + savedB.toFixed(1) + ' mld/jr bespaard (' : '−€' + savedB.toFixed(1) + 'B/yr mitigated (') + heroRow.year + ')';
        } else if (bentoState.unit === 'EUR_B') {
          deltaEl.textContent = heroRow.year === 2026
            ? (isNl ? '€10–€40 mld/jr BCG/NBNL-bandbreedte' : '€10B–€40B/yr BCG/NBNL range')
            : (heroRow.year + (isNl ? ' centrale projectie' : ' central trajectory'));
        } else if (bentoState.unit === 'EUR_HH') {
          deltaEl.textContent = isNl ? '8,40 mln NL huishoudens (CBS)' : 'Across 8.40M NL households (CBS)';
        } else {
          deltaEl.textContent = isNl
            ? ('Enexis: ' + heroRow.enexis_mw.toFixed(1) + ' MW HS/MS-tekort')
            : ('Enexis: ' + heroRow.enexis_mw.toFixed(1) + ' MW HS/MS deficit');
        }
      }
      if (subEl) {
        subEl.textContent = '• ' + heroRow.note;
      }

      // Interactive Crosshair Scrubbing
      const hair = svgEl('line', {
        y1: 4, y2: plotH - 2,
        stroke: 'var(--bento-t1)', 'stroke-width': '1.2', opacity: '0'
      }, svg);
      const hit = svgEl('rect', {
        x: 0, y: 0, width: W, height: plotH,
        fill: 'transparent', style: 'cursor:crosshair'
      }, svg);

      hit.addEventListener('pointermove', (ev) => {
        const r = svg.getBoundingClientRect();
        const relX = Math.max(0, Math.min(W, ((ev.clientX - r.left) / Math.max(1, r.width)) * W));
        const idx = Math.max(0, Math.min(n - 1, Math.round((relX / W) * (n - 1))));
        const cx = xAt(idx);
        hair.setAttribute('x1', cx.toFixed(1));
        hair.setAttribute('x2', cx.toFixed(1));
        hair.setAttribute('opacity', '0.65');
        const ch = chMatrix[idx];
        showBentoTip(ev, rows[idx].year + ' — ' + rows[idx].note, [
          { label: isNl ? 'Industrie & MKB (44%)' : 'Industry & SMEs (44%)', val: formatChannelTipValue(ch[0]), color: '#f87171' },
          { label: isNl ? 'Woningbouw & LS (24%)' : 'Housing & LV (24%)', val: formatChannelTipValue(ch[1]), color: '#fbbf24' },
          { label: isNl ? 'Afregeling & Diesel (32%)' : 'Curtailment & Diesel (32%)', val: formatChannelTipValue(ch[2]), color: '#60a5fa' },
          { label: isNl ? 'Totaal (' + rows[idx].year + ')' : 'Total (' + rows[idx].year + ')', val: formatChannelTipValue(ch[0] + ch[1] + ch[2]) }
        ]);
      });
      hit.addEventListener('pointerleave', () => {
        hair.setAttribute('opacity', '0');
        hideBentoTip();
      });
    }

    /* ------------------------------------------------------------------ */
    /*  CARD 2: 56-Tick Semi-Circular National PC6 Scarcity Gauge         */
    /* ------------------------------------------------------------------ */
    function drawScarcityGauge(animate = true) {
      const svg = document.getElementById('bento-gauge-svg');
      const leg = document.getElementById('bento-gauge-legend');
      if (!svg) return;
      svg.innerHTML = '';

      const N = 56;
      const cx = 200;
      const cy = 192;
      const rOuter = 154;
      const rInner = 118;

      const isMit = bentoState.scenario === 'mitigated';
      const isNl = currentLangMode === 'nl';
      const isEn = currentLangMode === 'en';

      // In baseline: [26 Double, 18 TenneT, 8 DSO, 4 Open] -> 93.96% locked
      // In mitigated (Gate-2 + ATR85 + §14a Connect & Steer): [11 Hard Double, 6 Hard TenneT, 3 Hard DSO, 36 Conditional/Firm Open] -> 35.5% hard lock
      const quads = SCALE_DATA.pc6_quadrants.map((q, idx) => {
        if (!isMit) return q;
        const mitTicks = [11, 6, 3, 36][idx];
        const mitPcts = [19.6, 10.7, 5.2, 64.5][idx];
        const mitPc6 = Math.round((mitPcts / 100) * 462940);
        return { ...q, ticks: mitTicks, pct: mitPcts, postcodes: mitPc6 };
      });

      const tickPalette = [];
      quads.forEach(q => {
        for (let i = 0; i < q.ticks; i++) tickPalette.push(q);
      });
      while (tickPalette.length < N) tickPalette.push(quads[quads.length - 1]);

      const tickSpecs = [];
      for (let i = 0; i < N; i++) {
        const angle = Math.PI * (1 - i / (N - 1));
        const cosA = Math.cos(angle);
        const sinA = Math.sin(angle);
        const x1 = cx + cosA * rInner;
        const y1 = cy - sinA * rInner;
        const x2 = cx + cosA * rOuter;
        const y2 = cy - sinA * rOuter;
        const qInfo = tickPalette[i];
        const ln = svgEl('line', {
          x1: x1.toFixed(1),
          y1: y1.toFixed(1),
          x2: x2.toFixed(1),
          y2: y2.toFixed(1),
          stroke: qInfo.color_var,
          'stroke-width': '5.2',
          'stroke-linecap': 'round',
          style: 'cursor:pointer'
        }, svg);

        const qTitle = isNl ? qInfo.label_nl : (isEn ? qInfo.label_en : qInfo.label_ennl);
        ln.addEventListener('pointerenter', (ev) => {
          showBentoTip(ev, qTitle, [
            { label: isNl ? 'Aandeel NL PC6' : 'Share of NL PC6', val: qInfo.pct.toFixed(2) + '%', color: qInfo.hex },
            { label: isNl ? 'Aantal postcodes' : 'PC6 Postcodes', val: qInfo.postcodes.toLocaleString('en-US') + ' / 462,940' }
          ]);
        });
        ln.addEventListener('pointerleave', hideBentoTip);
        tickSpecs.push({ ln, cosA, sinA, qInfo });
      }

      const pctEl = document.getElementById('bento-gauge-pct');
      const capEl = document.getElementById('bento-gauge-caption');
      const targetPct = isMit ? 35.5 : 94.0;
      const fromPct = lastGaugePctVal === null ? 0 : lastGaugePctVal;
      lastGaugePctVal = targetPct;

      if (pctEl) {
        pctEl.setAttribute('data-target-pct', targetPct.toFixed(1) + '%');
      }

      if (animate && canAnimate()) {
        runGraphTween('gauge-arc', 860, (rawP) => {
          tickSpecs.forEach((sp, i) => {
            if (rawP >= 1) {
              sp.ln.setAttribute('x2', (cx + sp.cosA * rOuter).toFixed(1));
              sp.ln.setAttribute('y2', (cy - sp.sinA * rOuter).toFixed(1));
              sp.ln.setAttribute('stroke', sp.qInfo.color_var);
              sp.ln.setAttribute('opacity', '1');
              return;
            }
            const tp = Math.max(0, Math.min(1, (rawP - (i / N) * 0.56) / 0.44));
            const rCur = (rInner + 7) + (rOuter - (rInner + 7)) * Math.min(1.06, easeOutBack(tp));
            sp.ln.setAttribute('x2', (cx + sp.cosA * rCur).toFixed(1));
            sp.ln.setAttribute('y2', (cy - sp.sinA * rCur).toFixed(1));
            sp.ln.setAttribute('stroke', tp > 0.08 ? sp.qInfo.color_var : 'var(--bento-track-tick)');
            sp.ln.setAttribute('opacity', (0.24 + 0.76 * easeOutQuart(tp)).toFixed(2));
          });
          if (pctEl) {
            const curPct = rawP >= 1 ? targetPct : (fromPct + (targetPct - fromPct) * easeOutQuart(rawP));
            pctEl.textContent = curPct.toFixed(1) + '%';
          }
        });
      } else if (pctEl) {
        pctEl.textContent = targetPct.toFixed(1) + '%';
      }

      if (capEl) {
        capEl.textContent = isMit
          ? (isNl ? '64,5% aansluitbaar via Gate-2 + §14a + ATR85' : '64.5% connectable via Gate-2 + §14a + ATR85')
          : (isNl ? '434.989 PC6 Afname op slot • 72,1% Opwek' : '434,989 PC6 Afname Locked • 72.1% Opwek');
      }

      if (leg) {
        leg.innerHTML = quads.map(q => {
          const nm = isNl ? q.label_nl : (isEn ? q.label_en : q.label_ennl);
          return '<span title="' + escapeHtml(nm + ': ' + q.postcodes.toLocaleString('en-US') + ' PC6') + '">' +
            '<i style="background:' + q.color_var + '"></i>' +
            escapeHtml(nm.split('(')[0].trim()) + ' <strong>' + q.pct.toFixed(1) + '%</strong>' +
          '</span>';
        }).join('');
      }
    }

    /* ------------------------------------------------------------------ */
    /*  CARDS 3, 4, 5, 6: KPI Row (CapEx, 36-Tick Backlog, Ledger, 40x2)  */
    /* ------------------------------------------------------------------ */
    function renderKpiRow(animate = true) {
      const isNl = currentLangMode === 'nl';
      const isEn = currentLangMode === 'en';
      const isMit = bentoState.scenario === 'mitigated';

      // Card 3: 2040 System CapEx
      const capVal = document.getElementById('bento-capex-val');
      const capNote = document.getElementById('bento-capex-note');
      const capTargetNum = bentoState.unit === 'EUR_B' ? 195 : (bentoState.unit === 'EUR_HH' ? 23.2 : 119);
      const fmtCapVal = (v) => bentoState.unit === 'EUR_B'
        ? ('€' + Math.round(v) + 'B')
        : (bentoState.unit === 'EUR_HH' ? ('€' + v.toFixed(1) + 'k') : (Math.round(v) + ' Stn'));
      const prevCapNum = lastCapexNumVal === null ? 0 : lastCapexNumVal;
      lastCapexNumVal = capTargetNum;

      if (capVal) {
        if (animate && canAnimate()) {
          runGraphTween('kpi-capex', 760, (rawP) => {
            const v = rawP >= 1 ? capTargetNum : (prevCapNum + (capTargetNum - prevCapNum) * easeOutQuart(rawP));
            capVal.textContent = fmtCapVal(v);
          });
        } else {
          capVal.textContent = fmtCapVal(capTargetNum);
        }
      }
      if (capNote) {
        capNote.textContent = bentoState.unit === 'EUR_HH'
          ? (isNl ? 'Cumulatief / HH t/m 2040' : 'Cumulative / HH to 2040')
          : (isNl ? 'Enexis >€22 mld (\'26–\'35)' : 'Enexis >€22B (\'26–\'35)');
      }

      // Card 4: Queue Backlog + 36-Tick Vertical Barcode
      const bVal = document.getElementById('bento-backlog-val');
      const bUnit = document.getElementById('bento-backlog-unit');
      const bBadge = document.getElementById('bento-backlog-badge');
      const bSub = document.getElementById('bento-backlog-sub');
      const bSvg = document.getElementById('bento-backlog-bars');

      const activeReqs = isMit ? 7250 : 15498;
      const cliffRatio = isMit ? 0.56 : 0.84;
      const backlogTargetNum = bentoState.unit === 'PHYS' ? (isMit ? 21.8 : 44.2) : activeReqs;
      const prevBacklogNum = lastBacklogNumVal === null ? 0 : lastBacklogNumVal;
      lastBacklogNumVal = backlogTargetNum;
      const fmtBacklogVal = (v) => bentoState.unit === 'PHYS'
        ? (v.toFixed(1) + ' GW')
        : Math.round(v).toLocaleString('en-US');

      if (bUnit) {
        bUnit.textContent = bentoState.unit === 'PHYS'
          ? (isNl ? 'Afname wachtrij (RNB + TenneT)' : 'Afname queue (DSO + TenneT)')
          : (isNl ? 'RNB GV-wachtrij (9,99 GW)' : 'DSO GV requests (9.99 GW)');
      }
      if (bBadge) {
        bBadge.textContent = (isNl ? 'Aanname ' : 'Assumed ') + Math.round(cliffRatio * 100) + '% >= 2030';
      }
      if (bSub) {
        bSub.textContent = isMit
          ? (isNl ? 'Zelfgekozen afname van aanvragen; geen vastgestelde ontdubbeling' : 'Assumed request reduction; no verified deduplication')
          : (isNl ? 'H1 2026 broncijfers; jaaraandeel is een aanname' : 'H1 2026 source counts; timing share is assumed');
      }

      const backlogRects = [];
      const N36 = 36;
      const lit36 = Math.round(cliffRatio * N36);
      if (bSvg) {
        bSvg.innerHTML = '';
        for (let i = 0; i < N36; i++) {
          backlogRects.push(svgEl('rect', {
            x: (i * (260 / N36)).toFixed(1),
            y: 0,
            width: '4.6',
            height: 24,
            rx: '1.6',
            fill: i < lit36 ? 'var(--bento-acc)' : 'var(--bento-track-tick)'
          }, bSvg));
        }
      }

      if (animate && canAnimate()) {
        runGraphTween('kpi-backlog', 780, (rawP) => {
          if (bVal) {
            const v = rawP >= 1 ? backlogTargetNum : (prevBacklogNum + (backlogTargetNum - prevBacklogNum) * easeOutQuart(rawP));
            bVal.textContent = fmtBacklogVal(v);
          }
          backlogRects.forEach((rc, i) => {
            if (rawP >= 1) {
              rc.setAttribute('y', '0');
              rc.setAttribute('height', '24');
              rc.setAttribute('fill', i < lit36 ? 'var(--bento-acc)' : 'var(--bento-track-tick)');
              return;
            }
            const tp = Math.max(0, Math.min(1, (rawP - (i / N36) * 0.58) / 0.42));
            const h = 3 + 21 * easeOutQuart(tp);
            rc.setAttribute('y', (24 - h).toFixed(1));
            rc.setAttribute('height', h.toFixed(1));
            rc.setAttribute('fill', (i < lit36 && tp > 0.12) ? 'var(--bento-acc)' : 'var(--bento-track-tick)');
          });
        });
      } else if (bVal) {
        bVal.textContent = fmtBacklogVal(backlogTargetNum);
      }

      // Card 5: 3-Row Monogram Unit Welfare & Tariff Ledger
      const lRows = document.getElementById('bento-ledger-rows');
      if (lRows) {
        lRows.innerHTML = SCALE_DATA.unit_ledger.map(item => {
          const nm = isNl ? item.name_nl : (isEn ? item.name_en : item.name_ennl);
          const sb = isNl ? item.sub_nl : (isEn ? item.sub_en : item.sub_ennl);
          const vStr = bentoState.unit === 'EUR_HH'
            ? item.val_eur_hh
            : (bentoState.unit === 'PHYS' ? item.val_phys : item.val_eur_b);
          return '<div class="bento-ledger-row" data-copy-kind="claim" data-copy-key="' + escapeHtml(item.claim_id) + '" style="cursor:pointer;" title="Click to copy ' + escapeHtml(item.claim_id) + '">' +
            '<span class="bento-monogram">' + escapeHtml(item.mono) + '</span>' +
            '<div style="flex:1; min-width:0;">' +
              '<div class="ellipsis-guard" style="font-size:12.2px; font-weight:650; color:var(--bento-t1);">' + escapeHtml(nm) + '</div>' +
              '<div class="bento-muted ellipsis-guard" style="font-size:10.8px;">' + escapeHtml(sb) + '</div>' +
            '</div>' +
            '<span class="mono" style="font-size:12px; font-weight:700; color:var(--bento-t1); white-space:nowrap;">' + escapeHtml(vStr) + '</span>' +
          '</div>';
        }).join('');
        if (animate && canAnimate()) {
          const rowEls = lRows.querySelectorAll('.bento-ledger-row');
          if (rowEls.length) {
            M.animate(rowEls, { opacity: [0, 1], x: [-8, 0] }, { duration: 0.42, type: 'tween', delay: M.stagger(0.06), scope: 'bento-ledger' });
          }
        }
      }

      // Card 6: Dual 40-Tick Segmented Barcode Meters
      const mWrap = document.getElementById('bento-relief-meters');
      if (mWrap) {
        mWrap.innerHTML = '';
        const meters = [
          {
            label: isNl ? 'Kopervrij Piekpotentieel (GOTORK/ATR/GTO)' : 'Illustrative Non-Copper Relief Assumption',
            pct: isMit ? 82.0 : 52.0,
            right: isMit ? '82% active' : '52.0% max'
          },
          {
            label: isNl ? 'LS-Buurtaanpak Uitvoeringsgraad' : 'LV Buurtaanpak Execution Rate',
            pct: isMit ? 74.0 : 51.6,
            right: isMit ? '74.0% (+DOE)' : '51.6% (48.4% def.)'
          }
        ];
        const meterSets = [];
        const N40 = 40;
        meters.forEach((m, mIdx) => {
          const row = document.createElement('div');
          row.innerHTML =
            '<div class="flex items-baseline justify-between gap-2 mb-1">' +
              '<span class="ellipsis-guard" style="font-size:11.8px; font-weight:650; color:var(--bento-t1);">' + escapeHtml(m.label) + '</span>' +
              '<span class="mono" style="font-size:11.2px; font-weight:700; color:var(--bento-acc); white-space:nowrap;">' + escapeHtml(m.right) + '</span>' +
            '</div>';
          const barSvg = svgEl('svg', { viewBox: '0 0 260 15', width: '100%', height: '15', preserveAspectRatio: 'none' }, row);
          const lit = Math.round((m.pct / 100) * N40);
          const litColor = mIdx === 0 ? 'var(--bento-acc)' : 'var(--bento-q-open)';
          const rects = [];
          for (let i = 0; i < N40; i++) {
            rects.push(svgEl('rect', {
              x: (i * (260 / N40)).toFixed(1),
              y: 0,
              width: '4.4',
              height: 15,
              rx: '1.4',
              fill: i < lit ? litColor : 'var(--bento-track-tick)'
            }, barSvg));
          }
          meterSets.push({ rects, lit, litColor });
          mWrap.appendChild(row);
        });

        if (animate && canAnimate()) {
          runGraphTween('kpi-relief-bars', 800, (rawP) => {
            meterSets.forEach((ms, mIdx) => {
              ms.rects.forEach((rc, i) => {
                if (rawP >= 1) {
                  rc.setAttribute('y', '0');
                  rc.setAttribute('height', '15');
                  rc.setAttribute('fill', i < ms.lit ? ms.litColor : 'var(--bento-track-tick)');
                  return;
                }
                const tp = Math.max(0, Math.min(1, (rawP - mIdx * 0.08 - (i / N40) * 0.54) / 0.38));
                const h = 2.5 + 12.5 * easeOutQuart(tp);
                rc.setAttribute('y', (15 - h).toFixed(1));
                rc.setAttribute('height', h.toFixed(1));
                rc.setAttribute('fill', (i < ms.lit && tp > 0.12) ? ms.litColor : 'var(--bento-track-tick)');
              });
            });
          });
        }
      }
    }

    /* ------------------------------------------------------------------ */
    /*  CARD 7: Mirrored Seasonal Stress & Cost Waves (Afname vs Opwek)   */
    /* ------------------------------------------------------------------ */
    function drawSeasonalWaves(animate = true) {
      const { W, H } = measureStage('bento-waves-box', 420, 185);
      const svg = document.getElementById('bento-waves-svg');
      if (!svg) return;
      svg.innerHTML = '';
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);

      const isNl = currentLangMode === 'nl';
      const isMit = bentoState.scenario === 'mitigated';
      const sw = SCALE_DATA.seasonal_waves;
      const months = isNl ? sw.months_nl : sw.months_en;
      const n = months.length;

      const padT = 10;
      const padB = 22;
      const midY = padT + (H - padT - padB) * 0.52;
      const halfH = (H - padT - padB) * 0.44;
      const xAt = (i) => 16 + (i / (n - 1)) * (W - 32);

      const usePhys = bentoState.unit === 'PHYS';
      const hhMult = bentoState.unit === 'EUR_HH' ? (1000 / SCALE_DATA.households_nl_millions) : 1.0;
      const mitMult = isMit ? 0.52 : 1.0;

      const rawUp = usePhys ? sw.afname_gw : sw.afname_eur_b;
      const rawDn = usePhys ? sw.opwek_gw : sw.opwek_eur_b;
      const upSeries = rawUp.map(arr => arr.map(v => v * hhMult * mitMult));
      const dnSeries = rawDn.map(arr => arr.map(v => v * hhMult * (isMit ? 0.45 : 1.0)));

      const maxVal = Math.max(0.01, ...upSeries.flat(), ...dnSeries.flat());

      // Active horizon highlight index: 2026->0, 2030->1, 2035->2, ALL->0
      const activeIdx = bentoState.horizon === '2030' ? 1 : (bentoState.horizon === '2035' ? 2 : 0);

      // Month dashed vertical lines & labels
      for (let i = 0; i < n; i++) {
        const x = xAt(i);
        svgEl('line', {
          x1: x.toFixed(1), x2: x.toFixed(1), y1: padT, y2: H - padB,
          stroke: 'var(--bento-hair)', 'stroke-dasharray': '2 4'
        }, svg);
        const mt = svgEl('text', {
          x: x.toFixed(1), y: H - 5,
          'text-anchor': 'middle', fill: 'var(--bento-t3)', 'font-size': '11', 'font-weight': '600'
        }, svg);
        mt.textContent = months[i];
      }

      // Center zero spine
      svgEl('line', {
        x1: 6, x2: W - 6, y1: midY.toFixed(1), y2: midY.toFixed(1),
        stroke: 'var(--bento-hair-strong)', 'stroke-width': '1.2'
      }, svg);

      const defs = svgEl('defs', {}, svg);
      const upGrad = svgEl('linearGradient', { id: 'waveUpWash', x1: '0', x2: '0', y1: '0', y2: '1' }, defs);
      svgEl('stop', { offset: '0%', 'stop-color': 'var(--bento-band-ind)', 'stop-opacity': '0.32' }, upGrad);
      svgEl('stop', { offset: '100%', 'stop-color': 'var(--bento-band-ind)', 'stop-opacity': '0.02' }, upGrad);

      const dnGrad = svgEl('linearGradient', { id: 'waveDnWash', x1: '0', x2: '0', y1: '0', y2: '1' }, defs);
      svgEl('stop', { offset: '0%', 'stop-color': 'var(--bento-band-sys)', 'stop-opacity': '0.02' }, dnGrad);
      svgEl('stop', { offset: '100%', 'stop-color': 'var(--bento-band-sys)', 'stop-opacity': '0.32' }, dnGrad);

      // Create wave DOM nodes in back-to-front layer order so active horizon sits on top
      const order = [0, 1, 2].filter(idx => idx !== activeIdx).concat([activeIdx]);
      const waveLayers = order.map((sIdx, rankIdx) => {
        const isAct = sIdx === activeIdx;
        const op = isAct ? '1' : (sIdx === 1 ? '0.46' : '0.28');
        const upWash = isAct ? svgEl('path', { fill: 'url(#waveUpWash)' }, svg) : null;
        const dnWash = isAct ? svgEl('path', { fill: 'url(#waveDnWash)' }, svg) : null;
        const upLine = svgEl('path', {
          fill: 'none',
          stroke: isAct ? 'var(--bento-band-ind)' : 'var(--bento-t2)',
          'stroke-opacity': op,
          'stroke-width': isAct ? '2.4' : '1.3',
          'stroke-linecap': 'round'
        }, svg);
        const dnLine = svgEl('path', {
          fill: 'none',
          stroke: isAct ? 'var(--bento-band-sys)' : 'var(--bento-t3)',
          'stroke-opacity': op,
          'stroke-width': isAct ? '2.2' : '1.2',
          'stroke-dasharray': isAct ? 'none' : '3 3',
          'stroke-linecap': 'round'
        }, svg);
        const upDot = isAct ? svgEl('circle', { r: '4.2', fill: 'var(--bento-band-ind)' }, svg) : null;
        const dnDot = isAct ? svgEl('circle', { r: '4.2', fill: 'var(--bento-band-sys)' }, svg) : null;
        return { sIdx, rankIdx, isAct, upWash, dnWash, upLine, dnLine, upDot, dnDot };
      });

      function paintWavesAt(rawP) {
        waveLayers.forEach(layer => {
          const delayed = rawP >= 1 ? 1 : Math.max(0, Math.min(1, (rawP - (2 - layer.rankIdx) * 0.07) / 0.85));
          const amp = rawP >= 1 ? 1 : (0.04 + 0.96 * easeOutQuart(delayed));
          const upPts = upSeries[layer.sIdx].map((v, i) => [xAt(i), midY - (v / maxVal) * halfH * amp]);
          const dnPts = dnSeries[layer.sIdx].map((v, i) => [xAt(i), midY + (v / maxVal) * halfH * amp]);
          const upD = smoothPath(upPts);
          const dnD = smoothPath(dnPts);
          layer.upLine.setAttribute('d', upD);
          layer.dnLine.setAttribute('d', dnD);
          if (layer.isAct) {
            const closeTail = ' L' + xAt(n - 1).toFixed(1) + ',' + midY.toFixed(1) + ' L' + xAt(0).toFixed(1) + ',' + midY.toFixed(1) + ' Z';
            layer.upWash.setAttribute('d', upD + closeTail);
            layer.dnWash.setAttribute('d', dnD + closeTail);
            layer.upWash.setAttribute('opacity', (rawP >= 1 ? 1 : easeOutQuart(delayed)).toFixed(2));
            layer.dnWash.setAttribute('opacity', (rawP >= 1 ? 1 : easeOutQuart(delayed)).toFixed(2));
            const dotP = rawP >= 1 ? 1 : Math.max(0, Math.min(1, (rawP - 0.35) / 0.65));
            const dotR = rawP >= 1 ? 4.2 : (4.2 * Math.max(0, easeOutBack(dotP)));
            layer.upDot.setAttribute('cx', upPts[0][0].toFixed(1));
            layer.upDot.setAttribute('cy', upPts[0][1].toFixed(1));
            layer.upDot.setAttribute('r', dotR.toFixed(2));
            layer.dnDot.setAttribute('cx', dnPts[3][0].toFixed(1));
            layer.dnDot.setAttribute('cy', dnPts[3][1].toFixed(1));
            layer.dnDot.setAttribute('r', dotR.toFixed(2));
          }
        });
      }

      if (animate && canAnimate()) {
        runGraphTween('seasonal-waves', 880, paintWavesAt);
      } else {
        paintWavesAt(1);
      }

      const heroEl = document.getElementById('bento-waves-hero');
      const dltEl = document.getElementById('bento-waves-delta');
      if (heroEl && dltEl) {
        if (usePhys) {
          heroEl.textContent = upSeries[activeIdx][0].toFixed(2) + ' GW';
          dltEl.textContent = 'vs ' + dnSeries[activeIdx][3].toFixed(2) + ' GW Jul PV';
        } else {
          heroEl.textContent = isMit ? '168 hrs' : '584 hrs';
          dltEl.textContent = isMit
            ? (isNl ? 'met 60% Spitsstrook + DOE' : 'with 60% Spitsstrook + DOE')
            : (isNl ? '≤0 €/MWh EPEX-uren (\'25)' : '≤0 €/MWh EPEX hrs (\'25)');
        }
      }

      // Scrubbing interaction
      const hair = svgEl('line', { y1: padT, y2: H - padB, stroke: 'var(--bento-t1)', opacity: '0' }, svg);
      const hit = svgEl('rect', { x: 0, y: 0, width: W, height: H - padB, fill: 'transparent', style: 'cursor:crosshair' }, svg);
      const fmtWave = (v) => usePhys
        ? (v.toFixed(2) + ' GW Enexis')
        : (bentoState.unit === 'EUR_HH' ? ('€' + Math.round(v).toLocaleString('en-US') + '/HH') : ('€' + v.toFixed(1) + 'B/yr rate'));

      hit.addEventListener('pointermove', (ev) => {
        const r = svg.getBoundingClientRect();
        const rx = ((ev.clientX - r.left) / Math.max(1, r.width)) * W;
        const i = Math.max(0, Math.min(n - 1, Math.round(((rx - 16) / Math.max(1, W - 32)) * (n - 1))));
        const cx = xAt(i);
        hair.setAttribute('x1', cx.toFixed(1));
        hair.setAttribute('x2', cx.toFixed(1));
        hair.setAttribute('opacity', '0.55');
        const hYear = [2026, 2030, 2035][activeIdx];
        showBentoTip(ev, months[i] + ' (' + hYear + ')', [
          { label: isNl ? 'Afname winter/piek (↑)' : 'Afname Demand Stress (↑)', val: fmtWave(upSeries[activeIdx][i]), color: '#f87171' },
          { label: isNl ? 'Opwek afregeling (↓)' : 'Opwek Export Stress (↓)', val: fmtWave(dnSeries[activeIdx][i]), color: '#60a5fa' }
        ]);
      });
      hit.addEventListener('pointerleave', () => {
        hair.setAttribute('opacity', '0');
        hideBentoTip();
      });
    }

    /* ------------------------------------------------------------------ */
    /*  CARD 8: Regional Exposure Split Bar + 3 Area-Wash Sparklines      */
    /* ------------------------------------------------------------------ */
    function drawRegionalSparklines(animate = true) {
      const splitEl = document.getElementById('bento-split-bar');
      const rowsEl = document.getElementById('bento-region-rows');
      if (!splitEl || !rowsEl) return;

      const isNl = currentLangMode === 'nl';
      const isEn = currentLangMode === 'en';
      const isMit = bentoState.scenario === 'mitigated';
      const mitMult = isMit ? 0.50 : 1.0;

      splitEl.innerHTML = '';
      rowsEl.innerHTML = '';

      const sparkAnimItems = [];
      const splitSegs = [];

      SCALE_DATA.regional_trajectories.forEach((reg, idx) => {
        const seg = document.createElement('div');
        seg.className = 'bento-split-seg';
        seg.style.flex = String(reg.share);
        seg.style.background = reg.color;
        splitEl.appendChild(seg);
        splitSegs.push(seg);

        const nm = isNl ? reg.name_nl : (isEn ? reg.name_en : reg.name_ennl);
        const sb = isNl ? reg.sub_nl : (isEn ? reg.sub_en : reg.sub_ennl);

        let valLabel = '';
        if (bentoState.unit === 'EUR_B') {
          valLabel = '€' + (reg.eur_2026_b * mitMult).toFixed(1) + 'B/yr';
        } else if (bentoState.unit === 'EUR_HH') {
          const perHh = (reg.eur_2026_b * mitMult * 1000) / SCALE_DATA.households_nl_millions;
          valLabel = '€' + Math.round(perHh).toLocaleString('en-US') + '/HH';
        } else {
          valLabel = (reg.gw_2026 * (isMit ? 0.55 : 1.0)).toFixed(1) + ' GW';
        }

        const row = document.createElement('div');
        row.className = 'bento-region-row';
        row.innerHTML =
          '<div style="min-width:0;">' +
            '<div class="flex items-center gap-1">' +
              '<span style="width:8px;height:8px;border-radius:50%;background:' + reg.color + ';display:inline-block;flex-shrink:0;"></span>' +
              '<strong class="ellipsis-guard" style="font-size:12.2px;color:var(--bento-t1);">' + escapeHtml(nm) + '</strong>' +
            '</div>' +
            '<div class="bento-muted ellipsis-guard" style="font-size:10.8px;margin-top:2px;">' + escapeHtml(sb) + '</div>' +
          '</div>' +
          '<div class="bento-region-spark" style="height:40px;"></div>' +
          '<div style="text-align:right;white-space:nowrap;">' +
            '<div class="mono" style="font-size:12.5px;font-weight:750;color:var(--bento-t1);">' + escapeHtml(valLabel) + '</div>' +
            '<div class="bento-delta" style="font-size:10.5px;">' + escapeHtml(reg.share + '% • ' + reg.change_badge) + '</div>' +
          '</div>';
        rowsEl.appendChild(row);

        const sparkHost = row.querySelector('.bento-region-spark');
        if (sparkHost) {
          const sw = 120;
          const sh = 38;
          const sSvg = svgEl('svg', { viewBox: '0 0 ' + sw + ' ' + sh, width: '100%', height: '38', preserveAspectRatio: 'none' }, sparkHost);
          const sDefs = svgEl('defs', {}, sSvg);
          const gId = 'regWash' + idx;
          const lg = svgEl('linearGradient', { id: gId, x1: '0', x2: '0', y1: '0', y2: '1' }, sDefs);
          svgEl('stop', { offset: '0%', 'stop-color': reg.color, 'stop-opacity': '0.36' }, lg);
          svgEl('stop', { offset: '100%', 'stop-color': reg.color, 'stop-opacity': '0.02' }, lg);

          const vals = reg.series.map(v => v * mitMult);
          const minV = Math.min(...vals) * 0.85;
          const maxV = Math.max(...vals) * 1.05;
          const pts = vals.map((v, i) => [
            4 + (i / (vals.length - 1)) * (sw - 10),
            sh - 5 - ((v - minV) / Math.max(0.01, maxV - minV)) * (sh - 11)
          ]);

          const washPath = svgEl('path', {
            d: smoothPath(pts) + ' L' + pts[pts.length - 1][0].toFixed(1) + ',' + (sh - 2) + ' L' + pts[0][0].toFixed(1) + ',' + (sh - 2) + ' Z',
            fill: 'url(#' + gId + ')'
          }, sSvg);
          const strokePath = svgEl('path', {
            d: smoothPath(pts),
            fill: 'none',
            stroke: reg.color,
            'stroke-width': '2',
            'stroke-linecap': 'round'
          }, sSvg);
          const lastPt = pts[pts.length - 1];
          const endDot = svgEl('circle', { cx: lastPt[0].toFixed(1), cy: lastPt[1].toFixed(1), r: '3.2', fill: reg.color }, sSvg);
          const pathLen = (typeof strokePath.getTotalLength === 'function' ? strokePath.getTotalLength() : 0) || approxCurveLength(pts);
          sparkAnimItems.push({ washPath, strokePath, endDot, pathLen });
        }
      });

      if (animate && canAnimate()) {
        if (splitSegs.length) {
          M.animate(splitSegs, { scaleX: [0.06, 1], opacity: [0.45, 1] }, { duration: 0.56, type: 'tween', delay: M.stagger(0.07), scope: 'bento-split' });
        }
        runGraphTween('region-sparks', 860, (rawP) => {
          sparkAnimItems.forEach((sp, idx) => {
            if (rawP >= 1) {
              sp.strokePath.removeAttribute('stroke-dasharray');
              sp.strokePath.removeAttribute('stroke-dashoffset');
              sp.washPath.setAttribute('opacity', '1');
              sp.endDot.setAttribute('r', '3.2');
              return;
            }
            const tp = Math.max(0, Math.min(1, (rawP - idx * 0.12) / 0.72));
            const ep = easeOutQuart(tp);
            sp.strokePath.setAttribute('stroke-dasharray', sp.pathLen.toFixed(1));
            sp.strokePath.setAttribute('stroke-dashoffset', (sp.pathLen * (1 - ep)).toFixed(1));
            sp.washPath.setAttribute('opacity', (ep * 0.98).toFixed(2));
            const dotP = Math.max(0, Math.min(1, (tp - 0.58) / 0.42));
            sp.endDot.setAttribute('r', (3.2 * Math.max(0, easeOutBack(dotP))).toFixed(2));
          });
        });
      }
    }

    /* ------------------------------------------------------------------ */
    /*  CARD 9: 5 Stadium Capsule Columns for Top-5 Ranked Solutions      */
    /* ------------------------------------------------------------------ */
    function drawTop5Capsules(animate = true) {
      const { W, H } = measureStage('bento-caps-box', 260, 185);
      const svg = document.getElementById('bento-caps-svg');
      if (!svg) return;
      svg.innerHTML = '';
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);

      const isNl = currentLangMode === 'nl';
      const isEn = currentLangMode === 'en';
      const items = SCALE_DATA.capsule_yields;
      const n = items.length;

      const padB = 26;
      const topY = 8;
      const botY = H - padB;
      const colH = Math.max(60, botY - topY);
      const gap = 9;
      const bw = Math.max(22, (W - gap * (n - 1)) / n);
      const rx = bw / 2;

      const values = items.map(it => {
        if (bentoState.unit === 'EUR_B') return it.eur_save_b;
        if (bentoState.unit === 'EUR_HH') return Math.round((it.eur_save_b * 1000) / SCALE_DATA.households_nl_millions);
        return it.gw_unlock;
      });
      const maxV = Math.max(0.01, ...values) * 1.08;

      const heroEl = document.getElementById('bento-caps-hero');
      const dltEl = document.getElementById('bento-caps-delta');
      if (heroEl && dltEl) {
        const sumGw = items.reduce((a, b) => a + b.gw_unlock, 0);
        const sumEur = items.reduce((a, b) => a + b.eur_save_b, 0);
        if (bentoState.unit === 'EUR_B') {
          heroEl.textContent = '−€' + sumEur.toFixed(1) + 'B/yr';
          dltEl.textContent = '+' + sumGw.toFixed(1) + ' GW unlocked';
        } else if (bentoState.unit === 'EUR_HH') {
          const hhSave = Math.round((sumEur * 1000) / SCALE_DATA.households_nl_millions);
          heroEl.textContent = '−€' + hhSave.toLocaleString('en-US') + '/HH';
          dltEl.textContent = 'Top-5 MCDA 80–92/100';
        } else {
          heroEl.textContent = '+' + sumGw.toFixed(1) + ' GW';
          dltEl.textContent = '−€' + sumEur.toFixed(1) + 'B/yr damage';
        }
      }

      const palette = ['var(--bento-acc)', 'var(--bento-q-open)', 'var(--bento-band-sys)', 'var(--bento-band-hsg)', 'var(--bento-q-tso)'];
      const capNodes = [];

      items.forEach((it, i) => {
        const x = i * (bw + gap);
        const hFill = Math.max(bw, (values[i] / maxV) * colH);
        const yFill = botY - hFill;

        // Stadium track
        svgEl('rect', {
          x: x.toFixed(1),
          y: topY,
          width: bw.toFixed(1),
          height: colH.toFixed(1),
          rx: rx.toFixed(1),
          fill: 'var(--bento-track-tick)',
          stroke: 'var(--bento-hair)'
        }, svg);

        // Rising stadium capsule fill
        const bar = svgEl('rect', {
          x: x.toFixed(1),
          y: yFill.toFixed(1),
          width: bw.toFixed(1),
          height: hFill.toFixed(1),
          rx: rx.toFixed(1),
          fill: palette[i % palette.length],
          'fill-opacity': i === 0 ? '0.96' : '0.84',
          style: 'cursor:pointer'
        }, svg);

        // Score pill text inside top of capsule
        const scoreTxt = svgEl('text', {
          x: (x + bw / 2).toFixed(1),
          y: (yFill + 16).toFixed(1),
          'text-anchor': 'middle',
          fill: i === 0 ? 'var(--bento-solid-fg)' : '#0f172a',
          'font-size': '10.5',
          'font-weight': '800',
          'pointer-events': 'none'
        }, svg);
        scoreTxt.textContent = '#' + it.rank;

        // Bottom short label
        const lbl = svgEl('text', {
          x: (x + bw / 2).toFixed(1),
          y: H - 7,
          'text-anchor': 'middle',
          fill: 'var(--bento-t2)',
          'font-size': '10',
          'font-weight': '650'
        }, svg);
        lbl.textContent = it.short;

        const fullTitle = isNl ? it.title_nl : (isEn ? it.title_en : it.title_ennl);
        bar.addEventListener('pointerenter', (ev) => {
          bar.setAttribute('fill-opacity', '1');
          showBentoTip(ev, '#' + it.rank + ' ' + fullTitle, [
            { label: 'MCDA Rubric Score', val: it.score + ' / 100', color: '#fbbf24' },
            { label: isNl ? 'Aangenomen extra vermogen' : 'Assumed Additional Headroom', val: '+' + it.gw_unlock.toFixed(1) + ' GW', color: '#34d399' },
            { label: isNl ? 'Aangenomen voordeel' : 'Assumed Annual Benefit', val: '−€' + it.eur_save_b.toFixed(1) + 'B/yr', color: '#60a5fa' }
          ]);
        });
        bar.addEventListener('pointerleave', () => {
          bar.setAttribute('fill-opacity', i === 0 ? '0.96' : '0.84');
          hideBentoTip();
        });

        capNodes.push({ bar, scoreTxt, hFill, yFill });
      });

      if (animate && canAnimate()) {
        const minCapH = Math.max(18, bw * 0.72);
        runGraphTween('top5-capsules', 860, (rawP) => {
          capNodes.forEach((cn, i) => {
            if (rawP >= 1) {
              cn.bar.setAttribute('y', cn.yFill.toFixed(1));
              cn.bar.setAttribute('height', cn.hFill.toFixed(1));
              cn.scoreTxt.setAttribute('y', (cn.yFill + 16).toFixed(1));
              cn.scoreTxt.setAttribute('opacity', '1');
              return;
            }
            const tp = Math.max(0, Math.min(1, (rawP - i * 0.08) / 0.68));
            const hCur = Math.min(colH, Math.max(minCapH, minCapH + (cn.hFill - minCapH) * easeOutBack(tp)));
            const yCur = botY - hCur;
            cn.bar.setAttribute('y', yCur.toFixed(1));
            cn.bar.setAttribute('height', hCur.toFixed(1));
            cn.scoreTxt.setAttribute('y', (yCur + 16).toFixed(1));
            cn.scoreTxt.setAttribute('opacity', Math.min(1, tp * 1.4).toFixed(2));
          });
        });
      }
    }

    /* ------------------------------------------------------------------ */
    /*  Macro Scale Comparators & 28-Item Audited Evidence Table          */
    /* ------------------------------------------------------------------ */
    function renderScaleComparatorsAndLedger() {
      const isNl = currentLangMode === 'nl';
      const isEn = currentLangMode === 'en';

      const compGrid = document.getElementById('scale-comp-grid');
      if (compGrid) {
        compGrid.innerHTML = SCALE_DATA.scale_comparators.map(c => {
          const ttl = isNl ? c.title_nl : (isEn ? c.title_en : c.title_ennl);
          const bdy = isNl ? c.body_nl : (isEn ? c.body_en : c.body_ennl);
          return '<button type="button" class="scale-comp-card" data-spotlight data-copy-kind="comparator" data-copy-key="' + escapeHtml(c.id) + '">' +
            '<div class="flex items-center justify-between gap-2 mb-2">' +
              '<span class="badge badge-blue">' + escapeHtml(c.badge) + '</span>' +
              '<span class="mono text-xs text-muted">' + escapeHtml(c.claim_id) + '</span>' +
            '</div>' +
            '<div style="font-size:1.45rem; font-weight:800; letter-spacing:-0.03em; color:var(--fg);">' + escapeHtml(c.kpi) + '</div>' +
            '<div class="mono text-xs" style="color:var(--blue-text); font-weight:700; margin:2px 0 6px;">' + escapeHtml(c.sub_kpi) + '</div>' +
            '<div class="font-bold text-xs mb-1" style="color:var(--fg);">' + escapeHtml(ttl) + '</div>' +
            '<div class="text-xs text-muted" style="line-height:1.45;">' + escapeHtml(bdy) + '</div>' +
          '</button>';
        }).join('');
      }

      // Filterable 28-item Ledger
      const filtered = getFilteredLedger();
      const countEl = document.getElementById('scale-ledger-count');
      if (countEl) {
        countEl.textContent = isNl
          ? ('Toont ' + filtered.length + ' van ' + SCALE_DATA.evidence_ledger.length + ' beoordeelde bronclaims')
          : ('Showing ' + filtered.length + ' of ' + SCALE_DATA.evidence_ledger.length + ' reviewed source claims');
      }

      const emptyWrap = document.getElementById('scale-empty-wrap');
      if (emptyWrap) {
        if (filtered.length > 0) {
          emptyWrap.classList.add('hidden');
          emptyWrap.innerHTML = '';
        } else {
          emptyWrap.classList.remove('hidden');
          emptyWrap.innerHTML =
            '<div class="empty-state-card mb-3">' +
              '<div class="font-bold text-sm mb-1">' + (isNl ? 'Geen overeenkomende schaalrecords' : 'No matching scale/cost claims') + '</div>' +
              '<p class="text-xs text-muted mb-2">0 matches for "<strong>' + escapeHtml(bentoState.ledgerQuery || bentoState.ledgerCat) + '</strong>".</p>' +
              '<button type="button" class="btn-chip active" data-action="reset-active-filters">' + (isNl ? 'Herstel filters' : 'Reset Filters') + '</button>' +
            '</div>';
        }
      }

      const tbody = document.getElementById('scale-ledger-tbody');
      if (tbody) {
        tbody.innerHTML = filtered.map(e => {
          const claimTxt = isNl && e.claim_nl ? e.claim_nl : e.claim;
          return '<tr id="ledger-row-' + escapeHtml(e.id) + '" style="border-bottom:1px solid var(--border);">' +
            '<td class="mono font-bold" style="padding:8px 10px; white-space:nowrap;">' + escapeHtml(e.id) + '</td>' +
            '<td style="padding:8px 10px; white-space:nowrap;"><span class="badge">' + escapeHtml(e.category) + '</span></td>' +
            '<td class="mono font-semibold" style="padding:8px 10px; color:var(--blue-text); white-space:nowrap;">' + escapeHtml(e.metric) + '</td>' +
            '<td style="padding:8px 10px; line-height:1.45;">' + '<strong>' + escapeHtml(e.evidence_status) + '</strong><br>' + escapeHtml(claimTxt) + '<br><span class="text-muted">' + escapeHtml(e.evidence_note) + '</span></td>' +
            '<td style="padding:8px 10px; white-space:nowrap;">' + sourceLink(e.url, escapeHtml(e.source_title), '', escapeHtml(e.source_title)) + '</td>' +
            '<td style="padding:8px 10px;"><button type="button" class="copy-chip" data-copy-kind="claim" data-copy-key="' + escapeHtml(e.id) + '">Copy</button></td>' +
          '</tr>';
        }).join('');
      }
    }

    function getFilteredLedger() {
      const q = (bentoState.ledgerQuery || '').trim().toLowerCase();
      return SCALE_DATA.evidence_ledger.filter(e => {
        if (bentoState.ledgerCat !== 'ALL' && e.category !== bentoState.ledgerCat) return false;
        if (!q) return true;
        return (e.id + ' ' + e.category + ' ' + e.metric + ' ' + e.claim + ' ' + (e.claim_nl || '') + ' ' + e.source_title).toLowerCase().includes(q);
      });
    }

    /* ------------------------------------------------------------------ */
    /*  Master Render & Control Sync                                      */
    /* ------------------------------------------------------------------ */
    function syncSegmentedButtons() {
      document.querySelectorAll('[data-horizon]').forEach(btn => {
        const act = btn.getAttribute('data-horizon') === bentoState.horizon;
        btn.setAttribute('aria-pressed', act ? 'true' : 'false');
        btn.setAttribute('tabindex', act ? '0' : '-1');
      });
      document.querySelectorAll('[data-unit]').forEach(btn => {
        const act = btn.getAttribute('data-unit') === bentoState.unit;
        btn.setAttribute('aria-pressed', act ? 'true' : 'false');
        btn.setAttribute('tabindex', act ? '0' : '-1');
      });
      document.querySelectorAll('[data-scenario]').forEach(btn => {
        const act = btn.getAttribute('data-scenario') === bentoState.scenario;
        btn.setAttribute('aria-pressed', act ? 'true' : 'false');
        btn.setAttribute('tabindex', act ? '0' : '-1');
      });
      document.querySelectorAll('[data-action="set-scale-cat"]').forEach(btn => {
        const act = btn.getAttribute('data-cat') === bentoState.ledgerCat;
        btn.classList.toggle('active', act);
        btn.setAttribute('tabindex', act ? '0' : '-1');
      });
      syncFlipGlider('scale-cat');

      const darkBtn = document.getElementById('bento-dark-quick-btn');
      if (darkBtn) {
        const isDark = document.documentElement.getAttribute('data-studio-mode') === 'dark';
        darkBtn.classList.toggle('active', isDark);
        darkBtn.textContent = isDark
          ? (currentLangMode === 'nl' ? 'Licht Rapport' : 'Light Report')
          : (currentLangMode === 'nl' ? 'Donkere Bento' : 'Dark Bento');
      }

      const tel = document.getElementById('scale-hover-telemetry');
      if (tel) {
        tel.textContent = bentoState.horizon + ' • ' + bentoState.unit + ' • ' + (bentoState.scenario === 'mitigated' ? 'Top-5 Relief' : 'Unmitigated');
      }
    }

    function renderAllBentoVisuals(animateGraphs = false) {
      syncSegmentedButtons();
      drawStreamgraph(animateGraphs);
      drawScarcityGauge(animateGraphs);
      renderKpiRow(animateGraphs);
      drawSeasonalWaves(animateGraphs);
      drawRegionalSparklines(animateGraphs);
      drawTop5Capsules(animateGraphs);
      renderScaleComparatorsAndLedger();
    }

    function syncUrlQueryScale() {
      try {
        if (typeof window === 'undefined' || !window.history || typeof window.history.replaceState !== 'function') return;
        const p = new URLSearchParams(window.location.search || '');
        p.set('theme', currentStudioTheme);
        p.set('lang', currentLangMode);
        if (bentoState.horizon !== '2026') p.set('horizon', bentoState.horizon); else p.delete('horizon');
        if (bentoState.unit !== 'EUR_B') p.set('unit', bentoState.unit); else p.delete('unit');
        if (bentoState.scenario !== 'baseline') p.set('scenario', bentoState.scenario); else p.delete('scenario');
        const qs = p.toString();
        window.history.replaceState(null, '', (window.location.pathname || 'congestion_scale_dashboard.html') + (qs ? '?' + qs : '') + (window.location.hash || ''));
      } catch (_) {}
    }

    function setBentoHorizon(h, silent = false) {
      const valid = ['2026', '2030', '2035', 'ALL'];
      bentoState.horizon = valid.includes(h) ? h : '2026';
      renderAllBentoVisuals(!silent);
      syncUrlQueryScale();
      if (!silent && !bootHydrating && delightCtrl) delightCtrl.markWorkspaceDirty('Horizon -> ' + bentoState.horizon);
      return bentoState.horizon;
    }

    function setBentoUnit(u, silent = false) {
      const valid = ['EUR_B', 'EUR_HH', 'PHYS'];
      bentoState.unit = valid.includes(u) ? u : 'EUR_B';
      renderAllBentoVisuals(!silent);
      syncUrlQueryScale();
      if (!silent && !bootHydrating && delightCtrl) delightCtrl.markWorkspaceDirty('Unit -> ' + bentoState.unit);
      return bentoState.unit;
    }

    function cycleBentoUnit() {
      const order = ['EUR_B', 'EUR_HH', 'PHYS'];
      return setBentoUnit(order[(order.indexOf(bentoState.unit) + 1) % order.length], false);
    }

    function setBentoScenario(sc, silent = false) {
      bentoState.scenario = sc === 'mitigated' ? 'mitigated' : 'baseline';
      renderAllBentoVisuals(!silent);
      syncUrlQueryScale();
      if (!silent && !bootHydrating && delightCtrl) delightCtrl.markWorkspaceDirty('Scenario -> ' + bentoState.scenario);
      return bentoState.scenario;
    }

    function applyStudioTheme(id, silent = false) {
      const found = STUDIO_THEMES.find(t => t.id === id) || STUDIO_THEMES[0];
      currentStudioTheme = found.id;
      const root = document.documentElement;
      root.setAttribute('data-studio-theme', found.id);
      root.setAttribute('data-studio-mode', found.mode);
      if (found.mode === 'light') root.setAttribute('data-theme', 'light');
      else root.removeAttribute('data-theme');
      syncColorSchemeMeta(found.mode);
      const lbl = document.getElementById('theme-label-text');
      const dot = document.getElementById('theme-swatch-dot');
      if (lbl) lbl.textContent = found.label;
      if (dot) dot.style.background = found.swatch;
      document.querySelectorAll('[data-theme-option]').forEach(c => {
        const sel = c.getAttribute('data-theme-option') === found.id;
        c.setAttribute('aria-checked', sel ? 'true' : 'false');
        c.setAttribute('tabindex', sel ? '0' : '-1');
      });
      try { if (typeof localStorage !== 'undefined') localStorage.setItem('enexis_studio_theme', found.id); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(found.id, currentLangMode);
      }
      if (delightCtrl) delightCtrl.syncFaviconAndTitle(found.swatch, 'Congestion Scale & Cost Bento (' + found.label + ')');
      syncSegmentedButtons();
      syncUrlQueryScale();
      if (!silent && !bootHydrating) {
        showRichToast({ title: 'Theme: ' + found.label, detail: 'Synchronized across all 9 Bento cards & SVG charts', swatchColor: found.swatch, badge: 'THEME' });
      }
      return found.id;
    }

    function cycleStudioTheme() {
      const idx = STUDIO_THEMES.findIndex(t => t.id === currentStudioTheme);
      return applyStudioTheme(STUDIO_THEMES[(idx + 1) % STUDIO_THEMES.length].id, false);
    }

    function toggleDarkBentoQuick() {
      const isDark = document.documentElement.getAttribute('data-studio-mode') === 'dark';
      return applyStudioTheme(isDark ? 'academic-light' : 'midnight-oled', false);
    }

    function applyLanguageMode(mode, silent = false) {
      const next = LANG_MODES.includes(mode) ? mode : 'en-nl';
      currentLangMode = next;
      document.documentElement.setAttribute('lang', next === 'nl' ? 'nl' : 'en');
      document.documentElement.setAttribute('data-lang-mode', next);
      const dict = I18N_BUNDLE[next] || I18N_BUNDLE['en-nl'] || {};
      LANG_MODES.forEach(m => {
        const b = document.getElementById('lang-btn-' + m);
        if (b) {
          const act = m === next;
          b.classList.toggle('active', act);
          b.setAttribute('aria-pressed', act ? 'true' : 'false');
          b.setAttribute('tabindex', act ? '0' : '-1');
        }
      });
      document.querySelectorAll('[data-i18n]').forEach(el => {
        const k = el.getAttribute('data-i18n');
        if (dict[k] !== undefined) el.textContent = dict[k];
      });
      document.querySelectorAll('[data-i18n-html]').forEach(el => {
        const k = el.getAttribute('data-i18n-html');
        if (dict[k] !== undefined) el.innerHTML = dict[k];
      });
      try { if (typeof localStorage !== 'undefined') localStorage.setItem('enexis_lang_mode', next); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(currentStudioTheme, next);
      }
      if (!bootHydrating) {
        renderAllBentoVisuals(!silent);
      }
      syncUrlQueryScale();
      if (!silent && !bootHydrating) {
        showRichToast({
          title: next === 'nl' ? 'Volledig Nederlands' : (next === 'en' ? 'International English' : 'English + Dutch Terms'),
          detail: 'Synchronized 9 Bento cards, comparators & 28 claims',
          swatchColor: '#059669',
          badge: 'LANG'
        });
      }
      return next;
    }

    function cycleLanguageScale() {
      const order = ['en-nl', 'nl', 'en'];
      return applyLanguageMode(order[(order.indexOf(currentLangMode) + 1) % order.length], false);
    }

    function buildScalePowerCopy(kind, key, ev) {
      const isShift = Boolean(ev && ev.shiftKey);
      const isAlt = Boolean(ev && (ev.altKey || ev.metaKey));
      if (kind === 'comparator') {
        const cmp = SCALE_DATA.scale_comparators.find(c => c.id === key);
        if (!cmp) return null;
        if (isAlt) return { fmt: 'JSON Record', title: cmp.kpi, text: JSON.stringify(cmp, null, 2), swatch: '#3b82f6' };
        if (isShift) return { fmt: 'Markdown Citation', title: cmp.kpi, text: '- **' + cmp.kpi + ' (' + cmp.sub_kpi + '):** ' + cmp.body_ennl + ' (`' + cmp.claim_id + '`)', swatch: '#8b5cf6' };
        return { fmt: 'Summary', title: cmp.kpi, text: cmp.kpi + ' — ' + cmp.title_ennl + ': ' + cmp.body_ennl, swatch: '#10b981' };
      }
      const claim = SCALE_DATA.evidence_ledger.find(e => e.id === key);
      if (!claim) return null;
      if (isAlt) return { fmt: 'JSON Record', title: claim.id, text: JSON.stringify(claim, null, 2), swatch: '#3b82f6' };
      if (isShift) return { fmt: 'Markdown Citation', title: claim.id, text: '- **' + claim.metric + '** (`' + claim.id + '`): ' + claim.claim + ' ([' + claim.source_title + '](' + claim.url + '))', swatch: '#8b5cf6' };
      return { fmt: 'Summary', title: claim.id, text: '[' + claim.id + '] ' + claim.metric + ' — ' + claim.claim + ' (' + claim.source_title + ')', swatch: '#10b981' };
    }

    function searchScaleOmnibox(q) {
      const out = [];
      SCALE_DATA.scale_comparators.forEach(c => {
        if ((c.kpi + ' ' + c.sub_kpi + ' ' + c.title_ennl + ' ' + c.body_ennl).toLowerCase().includes(q)) {
          out.push({ kind: 'comp', key: c.id, badge: 'SCALE', badgeClass: 'badge-amber', title: c.kpi + ' — ' + c.title_ennl, meta: c.claim_id });
        }
      });
      SCALE_DATA.capsule_yields.forEach(s => {
        if ((s.short + ' ' + s.title_ennl + ' ' + s.why_ennl).toLowerCase().includes(q)) {
          out.push({ kind: 'bento', key: 'bento-capsules', badge: 'TOP #' + s.rank, badgeClass: 'badge-emerald', title: s.title_ennl, meta: '+' + s.gw_unlock + ' GW' });
        }
      });
      SCALE_DATA.evidence_ledger.forEach(e => {
        if ((e.id + ' ' + e.category + ' ' + e.metric + ' ' + e.claim + ' ' + e.source_title).toLowerCase().includes(q)) {
          out.push({ kind: 'claim', key: e.id, badge: e.id, badgeClass: 'badge-blue', title: e.metric + ' — ' + e.claim.slice(0, 68), meta: e.category });
        }
      });
      return out;
    }

    function handleScaleOmniboxJump(kind, key) {
      if (kind === 'bento') {
        const card = document.getElementById(key);
        if (card && typeof card.scrollIntoView === 'function') card.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
        return;
      }
      if (kind === 'comp') {
        const sec = document.getElementById('scale-comparators-sec');
        if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
        return;
      }
      bentoState.ledgerCat = 'ALL';
      bentoState.ledgerQuery = '';
      renderScaleComparatorsAndLedger();
      const row = document.getElementById('ledger-row-' + key);
      if (row && typeof row.scrollIntoView === 'function') row.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
    }

    function triggerScaleSurprise() {
      const idx = discoveryBag.next();
      const entry = SCALE_DATA.evidence_ledger[idx] || SCALE_DATA.evidence_ledger[0];
      if (!entry) return null;
      bentoState.ledgerCat = 'ALL';
      bentoState.ledgerQuery = '';
      renderScaleComparatorsAndLedger();
      const row = document.getElementById('ledger-row-' + entry.id);
      if (row) {
        if (typeof row.scrollIntoView === 'function') row.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
        if (canAnimate()) M.animate(row, { scale: [0.99, 1.01, 1] }, { duration: 0.35, type: 'tween', scope: 'surprise' });
      }
      showRichToast({
        title: entry.id + ' • ' + entry.metric,
        detail: entry.claim.slice(0, 96),
        swatchColor: '#f59e0b',
        badge: 'DISCOVERY ' + discoveryBag.visitedInCurrentCycle() + '/28'
      });
      return entry;
    }

    function generateScaleExport(fmt, scope) {
      const rows = scope === 'all' ? SCALE_DATA.history_series : getHorizonSlice();
      const claims = scope === 'all' ? SCALE_DATA.evidence_ledger : getFilteredLedger();
      const stem = 'nl_congestion_scale_bento_' + bentoState.horizon.toLowerCase() + '_' + bentoState.scenario;

      if (fmt === 'csv') {
        const csvRows = rows.map(r => {
          const ch = computeRowChannels(r);
          return {
            year: r.year,
            unit_mode: bentoState.unit,
            scenario: bentoState.scenario,
            evidence_status: 'illustrative',
            evidence_note: 'Authored annual paths, channel shares and mitigation assumptions; not measured losses or a calibrated forecast.',
            industry_44pct: Number(ch[0].toFixed(2)),
            housing_lv_24pct: Number(ch[1].toFixed(2)),
            curtailment_diesel_32pct: Number(ch[2].toFixed(2)),
            total: Number((ch[0] + ch[1] + ch[2]).toFixed(2)),
            gross_queue_gw: r.queue_gw,
            enexis_afname_mw: r.enexis_mw,
            milestone_note: r.note
          };
        });
        return { filename: stem + '.csv', mime: 'text/csv;charset=utf-8', content: rowsToCSV(csvRows) };
      }

      if (fmt === 'md') {
        const mdLines = [
          '# Dutch Network Congestion Cost & Scale Bento Snapshot (' + bentoState.horizon + ' • ' + bentoState.unit + ' • ' + bentoState.scenario + ')',
          '',
          'Illustrative annual paths, channel shares and mitigation assumptions; not measured losses or a calibrated forecast.',
          '',
          '| Year | Industry (44%) | Housing & LV (24%) | Curtailment & Diesel (32%) | Total | Gross Queue (GW) | Enexis Deficit (MW) |',
          '| :--- | :---: | :---: | :---: | :---: | :---: | :---: |',
          ...rows.map(r => {
            const ch = computeRowChannels(r);
            return '| ' + r.year + ' | ' + formatChannelTipValue(ch[0]) + ' | ' + formatChannelTipValue(ch[1]) + ' | ' + formatChannelTipValue(ch[2]) + ' | **' + formatChannelTipValue(ch[0] + ch[1] + ch[2]) + '** | ' + r.queue_gw + ' GW | ' + r.enexis_mw + ' MW |';
          }),
          '',
          '## Reviewed Scale Claims (' + claims.length + ')',
          ...claims.map(c => '- **' + c.id + ' (' + c.metric + ') — ' + c.evidence_status + ':** ' + c.claim + ' Scope: ' + c.evidence_note + ' (' + c.source_title + ')')
        ];
        return { filename: stem + '.md', mime: 'text/markdown;charset=utf-8', content: mdLines.join('\n') };
      }

      if (fmt === 'css') {
        const cssTokens = [
          '/* Congestion Scale Bento Theme Tokens (' + currentStudioTheme + ') */',
          ':root {',
          '  --studio-theme: "' + currentStudioTheme + '";',
          '  --bento-horizon: "' + bentoState.horizon + '";',
          '  --bento-unit: "' + bentoState.unit + '";',
          '  --bento-scenario: "' + bentoState.scenario + '";',
          '}'
        ].join('\n');
        return { filename: stem + '_tokens.css', mime: 'text/css;charset=utf-8', content: cssTokens };
      }

      if (fmt === 'svg') {
        const streamSvg = document.getElementById('bento-stream-svg');
        const raw = streamSvg ? streamSvg.outerHTML.replace(/(<svg\b[^>]*>)/, '$1<desc>Illustrative annual cost paths and assumed channel shares; not measured losses or a calibrated forecast.</desc>') : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 215"></svg>';
        return { filename: stem + '_streamgraph.svg', mime: 'image/svg+xml;charset=utf-8', content: raw };
      }

      if (fmt === 'html') {
        const htmlDoc = '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>NL Congestion Scale Snapshot</title></head><body style="font-family:system-ui,sans-serif;padding:24px;max-width:880px;margin:auto;">' +
          '<h1>Dutch Grid Congestion Cost &amp; Scale Snapshot (' + escapeHtml(bentoState.horizon) + ')</h1>' +
          '<p>Illustrative annual paths, channel shares and mitigation assumptions; not measured losses or a calibrated forecast.</p>' +
          '<p>Scenario: <strong>' + escapeHtml(bentoState.scenario) + '</strong> &bull; Lens: <strong>' + escapeHtml(bentoState.unit) + '</strong></p>' +
          '<ul>' + rows.map(r => '<li><strong>' + r.year + ':</strong> ' + escapeHtml(r.note) + ' (' + r.queue_gw + ' GW queue)</li>').join('') + '</ul>' +
          '</body></html>';
        return { filename: stem + '_report.html', mime: 'text/html;charset=utf-8', content: htmlDoc };
      }

      const jsonObj = {
        exported_at: new Date().toISOString(),
        evidence_status: 'illustrative',
        evidence_note: 'Authored annual paths, channel shares and mitigation assumptions; not measured losses or a calibrated forecast.',
        state: { ...bentoState, theme: currentStudioTheme, lang: currentLangMode },
        national_kpis: SCALE_DATA.national_kpis,
        series: rows,
        claims
      };
      return { filename: stem + '.json', mime: 'application/json;charset=utf-8', content: JSON.stringify(jsonObj, null, 2) };
    }

    function applyScaleImportedScenario(filename, rawText) {
      const prev = { ...bentoState };
      if (/\.json$/i.test(filename)) {
        const parsed = JSON.parse(rawText);
        const st = parsed.state || parsed;
        if (st.horizon) bentoState.horizon = ['2026', '2030', '2035', 'ALL'].includes(String(st.horizon)) ? String(st.horizon) : bentoState.horizon;
        if (st.unit) bentoState.unit = ['EUR_B', 'EUR_HH', 'PHYS'].includes(String(st.unit)) ? String(st.unit) : bentoState.unit;
        if (st.scenario) bentoState.scenario = st.scenario === 'mitigated' ? 'mitigated' : 'baseline';
        renderAllBentoVisuals(true);
        return {
          ok: true,
          reason: 'Imported ' + filename,
          detail: 'Applied horizon=' + bentoState.horizon + ', unit=' + bentoState.unit + ', scenario=' + bentoState.scenario,
          undoAction: () => {
            Object.assign(bentoState, prev);
            renderAllBentoVisuals(true);
          }
        };
      }
      if (/\.csv$/i.test(filename)) {
        const firstLine = rawText.trim().split(/\r?\n/)[0] || '';
        if (!firstLine) return { ok: false, error: 'Empty CSV file' };
        bentoState.ledgerQuery = '';
        renderScaleComparatorsAndLedger();
        return { ok: true, reason: 'Validated CSV ' + filename, detail: 'Verified CSV header structure (' + firstLine.slice(0, 48) + ')' };
      }
      return { ok: false, error: 'Unsupported format' };
    }

    /* ------------------------------------------------------------------ */
    /*  Initialize Delight Controller, Listeners & Developer CLI          */
    /* ------------------------------------------------------------------ */
    delightCtrl = createStandaloneDelightController({
      appName: 'Dutch Grid Congestion Cost & Scale Bento v2.2',
      themeBtnId: 'theme-toggle-btn',
      diagBtnId: 'scale-diag-switch',
      getTheme: () => currentStudioTheme,
      setTheme: (id) => applyStudioTheme(id, false),
      cycleTheme: () => cycleStudioTheme(),
      getLang: () => currentLangMode,
      setLang: (m) => applyLanguageMode(m, false),
      cycleLang: () => cycleLanguageScale(),
      getDatasetCounts: () => ({
        history_years: SCALE_DATA.history_series.length,
        pc6_quadrants: SCALE_DATA.pc6_quadrants.length,
        top5_capsules: SCALE_DATA.capsule_yields.length,
        comparators: SCALE_DATA.scale_comparators.length,
        evidence_claims: SCALE_DATA.evidence_ledger.length
      }),
      hasTransientFilters: () => bentoState.horizon !== '2026' || bentoState.unit !== 'EUR_B' || bentoState.scenario !== 'baseline' || bentoState.ledgerCat !== 'ALL' || Boolean(bentoState.ledgerQuery),
      onResetFilters: (silent) => {
        bentoState.horizon = '2026';
        bentoState.unit = 'EUR_B';
        bentoState.scenario = 'baseline';
        bentoState.ledgerCat = 'ALL';
        bentoState.ledgerQuery = '';
        const sInp = document.getElementById('scale-ledger-search');
        if (sInp) sInp.value = '';
        renderAllBentoVisuals(!silent);
      },
      generateExportPayload: generateScaleExport,
      applyImportedScenario: applyScaleImportedScenario,
      buildPowerCopy: buildScalePowerCopy,
      searchOmnibox: searchScaleOmnibox,
      onOmniboxJump: handleScaleOmniboxJump,
      onSurpriseMe: triggerScaleSurprise,
      onCustomAction: (action, el) => {
        if (action === 'set-lang-mode') {
          applyLanguageMode(el.getAttribute('data-lang'), false);
        } else if (action === 'set-bento-horizon') {
          setBentoHorizon(el.getAttribute('data-horizon'), false);
        } else if (action === 'set-bento-unit') {
          setBentoUnit(el.getAttribute('data-unit'), false);
        } else if (action === 'set-bento-scenario') {
          setBentoScenario(el.getAttribute('data-scenario'), false);
        } else if (action === 'toggle-bento-dark') {
          toggleDarkBentoQuick();
        } else if (action === 'set-scale-cat') {
          bentoState.ledgerCat = el.getAttribute('data-cat') || 'ALL';
          renderAllBentoVisuals(false);
        }
      },
      onCustomShortcut: (key, ev) => {
        if (key === '1') { ev.preventDefault(); setBentoHorizon('2026', false); }
        else if (key === '2') { ev.preventDefault(); setBentoHorizon('2030', false); }
        else if (key === '3') { ev.preventDefault(); setBentoHorizon('2035', false); }
        else if (key === '4') { ev.preventDefault(); setBentoHorizon('ALL', false); }
        else if (key === 'u' || key === 'U') { ev.preventDefault(); cycleBentoUnit(); }
        else if (key === 's' || key === 'S') { ev.preventDefault(); setBentoScenario(bentoState.scenario === 'baseline' ? 'mitigated' : 'baseline', false); }
        else if (key === 'b' || key === 'B') { ev.preventDefault(); toggleDarkBentoQuick(); }
      }
    });

    delightCtrl.bindSharedInteractions();

    const ledgerSearchEl = document.getElementById('scale-ledger-search');
    if (ledgerSearchEl) {
      ledgerSearchEl.addEventListener('input', (e) => {
        bentoState.ledgerQuery = e.target.value || '';
        renderScaleComparatorsAndLedger();
      });
    }

    // Boot Hydration from URL / window.name / LocalStorage
    (function hydrateBoot() {
      let initTheme = 'academic-light';
      let initLang = 'en-nl';
      let sharedPrefs = null;
      try {
        const sp = new URLSearchParams((typeof window !== 'undefined' && window.location && window.location.search) || '');
        sharedPrefs = (typeof window !== 'undefined' && typeof window.__enexisReadPrefs === 'function')
          ? window.__enexisReadPrefs('academic-light', 'en-nl')
          : null;
        const storedTh = (sharedPrefs && sharedPrefs.theme) || (typeof localStorage !== 'undefined' ? localStorage.getItem('enexis_studio_theme') : null);
        const storedLg = (sharedPrefs && sharedPrefs.lang) || (typeof localStorage !== 'undefined' ? localStorage.getItem('enexis_lang_mode') : null);
        initTheme = sp.get('theme') || storedTh || 'academic-light';
        initLang = sp.get('lang') || storedLg || 'en-nl';
        if (sp.get('horizon')) bentoState.horizon = ['2026', '2030', '2035', 'ALL'].includes(sp.get('horizon')) ? sp.get('horizon') : '2026';
        if (sp.get('unit')) bentoState.unit = ['EUR_B', 'EUR_HH', 'PHYS'].includes(sp.get('unit')) ? sp.get('unit') : 'EUR_B';
        if (sp.get('scenario') === 'mitigated') bentoState.scenario = 'mitigated';
      } catch (_) {}

      applyStudioTheme(initTheme, true);
      applyLanguageMode(initLang, true);
      if (sharedPrefs && (sharedPrefs.hasExplicitTheme || sharedPrefs.hasExplicitLang) && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(currentStudioTheme, currentLangMode);
      }
      renderAllBentoVisuals(true);
      cascadeReveal('.bento-card', 'bento-boot');
      syncAllFlipGliders(true);
      bootHydrating = false;
      TimerRegistry.onTeardown(() => stopAllGraphTweens());

      const stageIds = ['bento-stream-box', 'bento-waves-box', 'bento-caps-box'];
      const lastStageWidths = new Map();
      const readBoxW = (el) => {
        if (!el) return 0;
        const r = typeof el.getBoundingClientRect === 'function' ? el.getBoundingClientRect() : null;
        return Math.round(Number(el.clientWidth) || (r && Number(r.width)) || 0);
      };
      stageIds.forEach(id => {
        const el = document.getElementById(id);
        if (el) lastStageWidths.set(id, readBoxW(el));
      });

      if (typeof ResizeObserver === 'function') {
        let resizeQueued = false;
        const ro = new ResizeObserver(() => {
          let widthChanged = false;
          stageIds.forEach(id => {
            const el = document.getElementById(id);
            if (!el) return;
            const nextW = readBoxW(el);
            const prevW = lastStageWidths.get(id) || 0;
            if (prevW > 0 && nextW > 0 && Math.abs(nextW - prevW) >= 2) {
              widthChanged = true;
            }
            if (nextW > 0) lastStageWidths.set(id, nextW);
          });
          if (!widthChanged || resizeQueued) return;
          resizeQueued = true;
          TimerRegistry.requestFrame(() => {
            resizeQueued = false;
            drawStreamgraph(false);
            drawSeasonalWaves(false);
            drawTop5Capsules(false);
          }, 'bento-resize');
        });
        stageIds.forEach(id => {
          const el = document.getElementById(id);
          if (el) ro.observe(el);
        });
        TimerRegistry.onTeardown(() => ro.disconnect());
      } else if (typeof window !== 'undefined') {
        let lastWinW = Number(window.innerWidth) || 0;
        window.addEventListener('resize', () => {
          const nextWinW = Number(window.innerWidth) || 0;
          if (lastWinW > 0 && nextWinW > 0 && Math.abs(nextWinW - lastWinW) < 2) return;
          lastWinW = nextWinW;
          drawStreamgraph(false);
          drawSeasonalWaves(false);
          drawTop5Capsules(false);
        }, { passive: true });
      }
    })();

    const ScaleDashboardDev = Object.freeze({
      help() {
        return 'ScaleDashboardDev: stats(), setHorizon("2026"|"2030"|"2035"|"ALL"), setUnit("EUR_B"|"EUR_HH"|"PHYS"), setScenario("baseline"|"mitigated"), toggleDark(), random(), export(fmt, scope), theme(id), lang(mode), diag()';
      },
      stats() {
        const heroSvg = document.getElementById('bento-dot-num');
        return {
          horizon: bentoState.horizon,
          unit: bentoState.unit,
          scenario: bentoState.scenario,
          theme: currentStudioTheme,
          lang: currentLangMode,
          heroDotLabel: heroSvg ? heroSvg.getAttribute('aria-label') : '',
          historyYears: SCALE_DATA.history_series.length,
          quadrants: SCALE_DATA.pc6_quadrants.length,
          capsules: SCALE_DATA.capsule_yields.length,
          comparators: SCALE_DATA.scale_comparators.length,
          claims: SCALE_DATA.evidence_ledger.length,
          isFramerMotion: M.isFramerMotion,
          framerMotionLoaded: M.isFramerMotion,
          motionEngine: M.engine
        };
      },
      setHorizon: (h) => setBentoHorizon(h, false),
      setUnit: (u) => setBentoUnit(u, false),
      setScenario: (s) => setBentoScenario(s, false),
      toggleDark: () => toggleDarkBentoQuick(),
      random: () => triggerScaleSurprise(),
      export: (fmt = 'json', scope = 'active') => generateScaleExport(fmt, scope),
      theme: (id) => applyStudioTheme(id, false),
      lang: (m) => applyLanguageMode(m, false),
      diag: () => delightCtrl.buildPiiFreeDiagnosticBundle(),
      _internals: { M, canAnimate, TimerRegistry, AsyncGuard, delightCtrl, bentoState, activeGraphTweens, stopAllGraphTweens }
    });

    if (typeof window !== 'undefined') {
      window.ScaleDashboardDev = ScaleDashboardDev;
      window.AppDev = ScaleDashboardDev;
    }
"""


def build_scale_dashboard_page() -> None:
    """Compile `pages/congestion_scale_dashboard.html` deterministically."""
    base_dir = Path(__file__).resolve().parent.parent
    payload = build_scale_dashboard_payload()

    merged_i18n = {}
    for mode in ("en-nl", "nl", "en"):
        merged_i18n[mode] = {
            **I18N_BUNDLE["ui"][mode],
            **SCALE_DASHBOARD_UI_STRINGS[mode],
        }

    modals_html = build_standalone_modals_html(
        SCALE_SHORTCUT_CARDS_HTML,
        scope_active_label="Scope: Active Horizon & Filtered Claims",
        scope_all_label="Scope: Full 2019–2035 Series & All 28 Claims",
    )

    runtime_js = SCALE_RUNTIME_JS.replace(
        "__RAW_SCALE_DATA__", json.dumps(payload, ensure_ascii=False)
    ).replace("__RAW_I18N_BUNDLE__", json.dumps(merged_i18n, ensure_ascii=False))

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Dutch Grid Congestion: Cost &amp; Scale Bento Dashboard — €10B–€40B/yr &amp; 75.98 GW (v2.2)</title>
  {HEAD_DELIGHT_TAGS_SUBPAGE}
  <style>{INLINE_CSS}\n{STANDALONE_EXTRA_DELIGHT_CSS}\n{SCALE_DASHBOARD_CSS}</style>
</head>
<body>
<div id="scrollProgressBar" aria-hidden="true"></div>
<div id="sr-live-announcer" class="sr-only" aria-live="polite" aria-atomic="true"></div>

<div class="topbar-shell">
  <div class="utility-bar" role="region" aria-label="Congestion Cost and Scale Bento Navigation, Omnibox &amp; Export Controls">
    <div class="flex flex-wrap items-center gap-2">
      <a href="start.html" class="topbar-brand" style="text-decoration:none; color:inherit;" title="Open Project Starting Portal (pages/start.html)">
        <span class="topbar-mark" aria-hidden="true">&euro;</span>
        <span>Scale &amp; Cost Bento</span>
        <span class="topbar-sub">&bull; NL &amp; Enexis</span>
      </a>
      <a href="../index.html" class="btn-chip" data-i18n="sdBackAtlas">&larr; 10-Tab Grid Atlas</a>
      <a href="grid_congestion_nl.html" class="btn-chip" data-i18n="sdNavCongestion">Congestion &amp; Top-5</a>
      <a href="energy_market_nl.html" class="btn-chip" data-i18n="sdNavMarket">NL Energy Market</a>
      <a href="grid_congestion_3d.html" class="btn-chip" data-i18n="sdNav3d">3D Substation Twin</a>
      <a href="powerup_drenthe.html" class="btn-chip">PowerUp Drenthe &apos;26</a>
      <a href="hackathon_winning_ideas.html" class="btn-chip">Winning Ideas (10)</a>
    </div>

    <div class="omnibox-wrap">
      <svg class="omnibox-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
        <circle cx="8.5" cy="8.5" r="5.5"></circle>
        <line x1="13" y1="13" x2="17.5" y2="17.5"></line>
      </svg>
      <label for="global-quick-search" class="sr-only">Quick Search Across Congestion Costs, Queue GW, Regional Exposure &amp; 28 Audited Claims</label>
      <input id="global-quick-search" type="text" class="omnibox-input" autocomplete="off"
             placeholder="Search €25B, €195B, 75.98 GW, PC6, Brainport, GOTORK..." />
      <span class="omnibox-kbd"><kbd>/</kbd></span>
      <div id="omnibox-popover" class="omnibox-popover hidden" role="listbox" aria-label="Scale Bento Instant Search Results"></div>
    </div>

    <div class="utility-actions">
      <div class="lang-switch-group" role="group" aria-label="Language Mode Switcher (NL, EN, EN+NL)">
        <button type="button" id="lang-btn-nl" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="nl" aria-pressed="false" title="Volledig Nederlands (Shortcut: L)">NL</button>
        <button type="button" id="lang-btn-en" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="en" aria-pressed="false" title="Full International English (Shortcut: L)">EN</button>
        <button type="button" id="lang-btn-en-nl" class="lang-btn active" tabindex="0" data-action="set-lang-mode" data-lang="en-nl" aria-pressed="true" title="English Prose + Preserved Dutch Terms (Shortcut: L)">EN+NL</button>
      </div>
      <button type="button" id="surprise-me-btn" class="btn-chip" data-action="surprise-me" title="Inspect a random unvisited scale/cost claim (Shortcut: R)">Random</button>
      <button type="button" id="export-studio-btn" class="btn-chip" data-action="open-export-studio" title="Open 6-Format Export &amp; Scenario Import Studio (Shortcut: E)">
        <span id="export-sync-pulse" class="sync-pulse-dot hidden" aria-hidden="true"></span>
        Export
      </button>
      <button type="button" id="scale-diag-switch" class="btn-chip" role="switch" aria-checked="false" data-action="toggle-diag" title="Toggle contrast / layout grid inspection (Shortcut: D)">Inspect: Off</button>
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
    <div class="flex flex-wrap items-center gap-2">
      <span class="badge badge-red">BCG 2024: €10–40B/yr potential</span>
      <span class="badge badge-amber">PC6 snapshot: unverified</span>
      <span class="badge badge-blue">Illustrative cost &amp; queue scenarios</span>
      <span class="badge badge-emerald">€195B: historical IBO forecast</span>
    </div>
    <div class="flex flex-wrap items-center gap-2">
      <span id="scale-hover-telemetry" class="coord-telemetry-pill">2026 &bull; EUR_B &bull; Unmitigated</span>
      <a href="../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md" target="_blank" rel="noopener noreferrer" class="btn-chip">Monograph &nearr;</a>
      <a href="../data/nl_grid_congestion_economics_and_solutions.json" target="_blank" rel="noopener noreferrer" class="btn-chip">JSON &nearr;</a>
    </div>
  </div>

{SCALE_BODY_HTML}

  <footer class="card mt-4 text-xs text-muted text-center" style="padding:16px 20px;" data-i18n-html="sdFootHtml">
    Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull;
    <a href="../index.html">Open Full 10-Tab Interactive Atlas</a> &bull;
    <a href="grid_congestion_nl.html">Congestion Economics &amp; Top-5 Guide</a> &bull;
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

    html_out = base_dir / "pages" / "congestion_scale_dashboard.html"
    html_out.parent.mkdir(parents=True, exist_ok=True)
    html_out.write_text(readable_page(html_content, page_id="research.scale"), encoding="utf-8", newline="\n")
    print(f"Successfully generated {html_out} ({html_out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_scale_dashboard_page()
