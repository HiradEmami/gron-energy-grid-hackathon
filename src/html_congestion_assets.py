"""
Shared HTML Section Builder & Trilingual (`en-nl`, `en`, `nl`) UI Strings for
Dutch Network Congestion Economics, International Benchmarks & Top-5 Solutions (`v2.2.0`).

Shared 1:1 between standalone `grid_congestion_nl.html` and `#tab-congestion` in `index.html`.
"""

from __future__ import annotations

import html
from typing import Any, Dict

from congestion_svg_charts import (
    build_congestion_anatomy_svg,
    build_congestion_damage_svg,
    build_regional_scarcity_map_svg,
)

CONGESTION_UI_STRINGS: Dict[str, Dict[str, str]] = {
    "en-nl": {
        "cngHeroTitle": "Dutch Network Congestion: Physics, €10B–€40B Macro Damage, Global Benchmarks & Top-5 Ranked Solutions",
        "cngHeroLead": "Rigorous all-Netherlands synthesis (462,940 PC6 postcodes, 7 operators, 28 primary sources): what netcongestie physically and contractually is, who it hurts, national & regional economic costs, international lessons (DE, AU, UK, BE, SE, US), what NL tried (worked vs. failed), frontier innovations, and our MCDA-ranked Top 5.",
        "cngSec1Title": "1. What Network Congestion Is — Contractual GTV vs. Five Physical Regimes & Affected Sectors",
        "cngSec2Title": "2. Economic Damage: €10B–€40B/yr National Cost & 6-Region / 12-Province Impact",
        "cngSec3Title": "3. Who Can Address Congestion — 8 Institutional & Technical Actors",
        "cngSec4Title": "4. International Solution Directions — Why They Could Work vs. Struggle in NL",
        "cngSec5Title": "5. What the Netherlands Has Tried — Empirical Scorecard (Worked, Mixed & Failed)",
        "cngSec6Title": "6. Five Frontier Innovative Solutions (Hardware + EDSN + Market Design)",
        "cngSec7Title": "7. Top-5 Ranked Solutions (1–5) + Live Multi-Criteria & Relief Simulators",
        "cngSec8Title": "8. Primary-Source Evidence & Adversarial Verification Ledger (28 Claims)",
    },
    "en": {
        "cngHeroTitle": "Dutch Grid Congestion: Physics, €10B–€40B Economic Cost, Global Benchmarks & Top-5 Solutions",
        "cngHeroLead": "All-Netherlands synthesis (462,940 postcodes, 7 grid operators, 28 primary sources): physical vs. contractual scarcity, affected sectors, national & regional economic damage, international benchmarks (DE, AU, UK, BE, SE, US), Dutch policy scorecard, innovations, and our Top-5 ranked portfolio.",
        "cngSec1Title": "1. What Grid Congestion Is — Contractual Caps vs. Five Physical Regimes & Affected Sectors",
        "cngSec2Title": "2. Economic Damage: €10B–€40B/yr National Cost & 6-Region / 12-Province Impact",
        "cngSec3Title": "3. Who Can Address Congestion — 8 Institutional & Technical Parties",
        "cngSec4Title": "4. International Benchmarks — Arguments For & Against Transfer to the Netherlands",
        "cngSec5Title": "5. What the Netherlands Has Tried — Empirical Scorecard (Worked, Mixed & Failed)",
        "cngSec6Title": "6. Five Frontier Innovative Solutions (Power Electronics, Edge Droop & Auctions)",
        "cngSec7Title": "7. Top-5 Ranked Solutions (1–5) + Live Multi-Criteria & Relief Simulators",
        "cngSec8Title": "8. Primary-Source Evidence & Adversarial Verification Ledger (28 Claims)",
    },
    "nl": {
        "cngHeroTitle": "Netcongestie in Nederland: Fysica, €10–€40 mrd Schade, Internationale Lessen & Top-5 Oplossingen",
        "cngHeroLead": "Landelijke synthese (462.940 PC6-postcodes, 7 netbeheerders, 28 primaire bronnen): wat netcongestie fysiek en contractueel is, wie geraakt wordt, nationale en regionale schade, internationale voorbeelden (DE, AU, VK, BE, SE, VS), wat NL probeerde (succes én falen), innovaties en onze Top-5 ranglijst.",
        "cngSec1Title": "1. Wat Netcongestie Is — Contractueel GTV vs. Vijf Fysieke Regimes & Geraakte Sectoren",
        "cngSec2Title": "2. Economische Schade: €10–€40 mrd/jr Landelijk & Regionale Impact (6 Regio's / 12 Provincies)",
        "cngSec3Title": "3. Welke Partijen Dit Kunnen Oplossen — 8 Institutionele & Technische Actoren",
        "cngSec4Title": "4. Internationale Oplossingsrichtingen — Waarom Het Wel of Niet Werkt in Nederland",
        "cngSec5Title": "5. Wat Nederland Heeft Geprobeerd — Praktijkbalans (Geslaagd, Gemengd & Gefaald)",
        "cngSec6Title": "6. Vijf Vernieuwende Oplossingen (Hardware, EDSN-Grenzen & GTV-Veiling)",
        "cngSec7Title": "7. Top-5 Beste Oplossingen (Rang 1–5) + Interactieve Wegings- & Impactsimulator",
        "cngSec8Title": "8. Bronverificatie- & Bewijsregister (28 Geverifieerde Claims)",
    },
}


def build_congestion_section_html(prov_geo: Dict[str, Any], standalone: bool = False) -> str:
    """Renders the complete congestion economics, benchmarks, simulators & Top-5 HTML section."""
    anatomy_svg = build_congestion_anatomy_svg()
    damage_svg = build_congestion_damage_svg()
    reg_map_svg = build_regional_scarcity_map_svg(prov_geo)

    hero_tag = "header" if standalone else "div"
    hero_id = 'id="congestion-standalone-hero"' if standalone else 'id="congestion-tab-hero"'
    h_main = "h1" if standalone else "h2"

    return f"""
    <{hero_tag} {hero_id} class="card mb-4" data-spotlight>
      <div class="flex flex-wrap items-center justify-between gap-2 mb-2">
        <div class="flex flex-wrap items-center gap-1">
          <span class="badge badge-red">93.96% PC6 Afname Lock</span>
          <span class="badge badge-amber">€10B–€40B / yr Macro Cost</span>
          <span class="badge badge-blue">6 Countries + 12 NL Trials + 5 Innovations</span>
          <span class="badge badge-emerald">Top-5 Ranked Portfolio</span>
        </div>
        <div class="flex flex-wrap items-center gap-1">
          {"" if standalone else '<a href="pages/grid_congestion_nl.html" class="btn-chip" style="font-size:11.5px;">Open Standalone Congestion Page &nearr;</a>'}
          <a href="{'congestion_scale_dashboard.html' if standalone else 'pages/congestion_scale_dashboard.html'}" class="btn-chip active" style="font-size:11.5px; text-decoration:none;">Cost &amp; Scale Bento Dashboard &nearr;</a>
        </div>
      </div>
      <{h_main} data-i18n="cngHeroTitle">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngHeroTitle"])}</{h_main}>
      <p class="text-sm text-muted mt-1" data-i18n="cngHeroLead">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngHeroLead"])}</p>

      <div class="grid-4 mt-3">
        <div class="kpi-stat-card kpi-accent-red" style="--kpi-accent:var(--red);" data-spotlight>
          <div class="text-xs text-muted font-semibold">NL Postcode Scarcity (Oct '26)</div>
          <div class="font-bold tabular-nums" style="font-size:21px; color:var(--red-text); margin:2px 0;">93.96% <span class="text-xs text-muted">Afname</span></div>
          <div class="text-xs text-muted">434,989 / 462,940 PC6 &bull; 72.14% Opwek</div>
        </div>
        <div class="kpi-stat-card kpi-accent-amber" style="--kpi-accent:var(--amber);" data-spotlight>
          <div class="text-xs text-muted font-semibold">Macro Opportunity Damage</div>
          <div class="font-bold tabular-nums" style="font-size:21px; color:var(--amber-text); margin:2px 0;">&euro;10B&ndash;&euro;40B <span class="text-xs text-muted">/ yr</span></div>
          <div class="text-xs text-muted">&euro;3,500&rarr;&euro;2,500/MWh (Ecorys) &bull; &euro;195B IBO '40</div>
        </div>
        <div class="kpi-stat-card kpi-accent-blue" style="--kpi-accent:var(--blue);" data-spotlight>
          <div class="text-xs text-muted font-semibold">Declared vs. Net Physical Queue</div>
          <div class="font-bold tabular-nums" style="font-size:21px; color:var(--blue-text); margin:2px 0;">75.98 GW <span class="text-xs text-muted">&rarr; ~14 GW</span></div>
          <div class="text-xs text-muted">44.19 GW Afname (34.2 TSO + 9.99 DSO)</div>
        </div>
        <div class="kpi-stat-card kpi-accent-emerald" style="--kpi-accent:var(--emerald);" data-spotlight>
          <div class="text-xs text-muted font-semibold">Enexis Bimodal Concentration</div>
          <div class="font-bold tabular-nums" style="font-size:21px; color:var(--emerald-text); margin:2px 0;">12 / 119 <span class="text-xs text-muted">stations</span></div>
          <div class="text-xs text-muted">Hold 78.79% of 586.2 GWh Afname flex (&gt;400 h)</div>
        </div>
      </div>
    </{hero_tag}>

    <!-- SECTION JUMP STRIP WITH SHARED-LAYOUT FRAMER MOTION GLIDER -->
    <nav class="section-jump-strip" data-flip-group="cng-sec-jumps" aria-label="Jump to Congestion Sections">
      <button type="button" class="section-jump-btn active" data-action="jump-cng-sec" data-sec="cng-sec-what"><span class="section-jump-num">01</span><span>Anatomy &amp; Sectors</span></button>
      <button type="button" class="section-jump-btn" data-action="jump-cng-sec" data-sec="cng-sec-damage"><span class="section-jump-num">02</span><span>&euro;10B&ndash;&euro;40B &amp; Regions</span></button>
      <button type="button" class="section-jump-btn" data-action="jump-cng-sec" data-sec="cng-sec-actors"><span class="section-jump-num">03</span><span>8 Actors</span></button>
      <button type="button" class="section-jump-btn" data-action="jump-cng-sec" data-sec="cng-sec-intl"><span class="section-jump-num">04</span><span>Global Benchmarks</span></button>
      <button type="button" class="section-jump-btn" data-action="jump-cng-sec" data-sec="cng-sec-nltried"><span class="section-jump-num">05</span><span>NL Scorecard (12)</span></button>
      <button type="button" class="section-jump-btn" data-action="jump-cng-sec" data-sec="cng-sec-innov"><span class="section-jump-num">06</span><span>5 Innovations</span></button>
      <button type="button" class="section-jump-btn" data-action="jump-cng-sec" data-sec="cng-sec-top5"><span class="section-jump-num">07</span><span>Top-5 &amp; Simulators</span></button>
      <button type="button" class="section-jump-btn" data-action="jump-cng-sec" data-sec="cng-sec-ledger"><span class="section-jump-num">08</span><span>Evidence (28)</span></button>
    </nav>

    <!-- SECTION 1: ANATOMY & WHO IT AFFECTS -->
    <section id="cng-sec-what" class="card mb-4" data-scroll-reveal>
      <h2 class="mb-2" data-i18n="cngSec1Title">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngSec1Title"])}</h2>
      <p class="text-xs text-muted mb-3">
        In Dutch law (<em>Netcode elektriciteit</em>), congestion arises whenever booked <strong>GTV</strong> plus autonomous <em>kleinverbruik</em> allowance exceeds firm <strong>N-1</strong> capacity &mdash; even when mean annual load is <strong>25%&ndash;45%</strong>. Yet curing paper GTV hoarding (<strong>2,986 MW GOTORK</strong>) only resolves ~25%&ndash;40% of scarcity; the remaining ~60%&ndash;75% is governed by thermal MVA (&gt;400 h chronic stations), steady-state &Delta;V (207&ndash;253 V), dynamic FIDVR/MVAr (FGU), and switchgear short-circuit (<em>I<sub>k</sub>&prime;&prime;</em>) limits.
      </p>
      <div class="svg-wrap p-2 mb-3" style="overflow-x:auto;">{anatomy_svg}</div>
      <div id="cng-sectors-grid" class="grid-3"></div>
    </section>

    <!-- SECTION 2: MACRO & REGIONAL DAMAGE -->
    <section id="cng-sec-damage" class="card mb-4" data-scroll-reveal>
      <h2 class="mb-2" data-i18n="cngSec2Title">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngSec2Title"])}</h2>
      <div class="svg-wrap p-2 mb-3" style="overflow-x:auto;">{damage_svg}</div>

      <div class="filter-toolbar mt-3">
        <div class="pill-group-flip" data-flip-group="cng-regions" role="group" aria-label="Filter Dutch Macro-Regions">
          <button type="button" class="btn-chip active" tabindex="0" id="creg-ALL" data-action="select-cng-region" data-region-id="ALL">All 6 Regions (12 Prov.)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="creg-REG-FGU" data-action="select-cng-region" data-region-id="REG-FGU">FGU Pocket</button>
          <button type="button" class="btn-chip" tabindex="-1" id="creg-REG-SOUTH" data-action="select-cng-region" data-region-id="REG-SOUTH">South (Enexis)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="creg-REG-RANDSTAD" data-action="select-cng-region" data-region-id="REG-RANDSTAD">Randstad</button>
          <button type="button" class="btn-chip" tabindex="-1" id="creg-REG-NORTH" data-action="select-cng-region" data-region-id="REG-NORTH">North</button>
          <button type="button" class="btn-chip" tabindex="-1" id="creg-REG-EAST" data-action="select-cng-region" data-region-id="REG-EAST">East</button>
          <button type="button" class="btn-chip" tabindex="-1" id="creg-REG-DELTA" data-action="select-cng-region" data-region-id="REG-DELTA">Zeeland</button>
        </div>
        <span class="text-xs text-muted">Click any province on map or region pill to inspect &amp; link to Simulator B</span>
      </div>

      <div style="display:grid; grid-template-columns:minmax(240px, 305px) minmax(0, 1fr); gap:16px; align-items:start;" class="cng-reg-layout">
        <div>{reg_map_svg}</div>
        <div id="cng-regions-grid" class="grid-2"></div>
      </div>
    </section>

    <!-- SECTION 3: 8 ACTORS -->
    <section id="cng-sec-actors" class="card mb-4" data-scroll-reveal>
      <h2 class="mb-2" data-i18n="cngSec3Title">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngSec3Title"])}</h2>
      <p class="text-xs text-muted mb-3">No single actor holds all levers: solving Dutch congestion requires synchronizing regulatory queue/tariff reform (ACM/KGG), digital 15-min envelopes (EDSN/GOPACS), private flexibility (GTO hubs/HEMS), and modular copper buildout (TenneT/DSOs).</p>
      <div id="cng-actors-grid" class="grid-2"></div>
    </section>

    <!-- SECTION 4: 6 INTERNATIONAL BENCHMARKS (PRO VS CON FOR NL) -->
    <section id="cng-sec-intl" class="card mb-4" data-scroll-reveal>
      <div class="filter-toolbar">
        <div>
          <h2 data-i18n="cngSec4Title">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngSec4Title"])}</h2>
          <p class="text-xs text-muted mt-1">Adversarial evaluation of 6 international models: explicit arguments why each <strong>could work</strong> in NL vs. why it <strong>might fail or backfire</strong> without Dutch legal/physical adaptation.</p>
        </div>
        <div class="pill-group-flip" data-flip-group="cng-intl-fit" role="group" aria-label="Filter International Benchmarks by NL Fit">
          <button type="button" class="btn-chip active" tabindex="0" id="cfit-ALL" data-action="set-cng-intl-fit" data-fit="ALL">All (6)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="cfit-HIGH" data-action="set-cng-intl-fit" data-fit="HIGH">High Fit (3)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="cfit-OTHER" data-action="set-cng-intl-fit" data-fit="OTHER">Selective / Partial (3)</button>
        </div>
      </div>
      <div id="cng-intl-grid" class="grid-2"></div>
    </section>

    <!-- SECTION 5: NL 12-ITEM SCORECARD (WORKED / MIXED / FAILED) -->
    <section id="cng-sec-nltried" class="card mb-4" data-scroll-reveal>
      <div class="filter-toolbar">
        <div>
          <h2 data-i18n="cngSec5Title">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngSec5Title"])}</h2>
          <p class="text-xs text-muted mt-1">Empirical verdict on 12 Dutch interventions across contracts, hubs, platforms, subsidies, court rulings, and retail policy.</p>
        </div>
        <div class="pill-group-flip" data-flip-group="cng-verdict" role="group" aria-label="Filter Dutch Interventions by Verdict">
          <button type="button" class="btn-chip active" tabindex="0" id="cverd-ALL" data-action="set-cng-verdict" data-verdict="ALL">All (12)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="cverd-WORKED" data-action="set-cng-verdict" data-verdict="WORKED">Worked &amp; Scaling (4)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="cverd-MIXED" data-action="set-cng-verdict" data-verdict="MIXED">Mixed / Partial (4)</button>
          <button type="button" class="btn-chip" tabindex="-1" id="cverd-FAILED" data-action="set-cng-verdict" data-verdict="FAILED">Failed / Annulled (4)</button>
        </div>
      </div>
      <div id="cng-nltried-grid" class="grid-3"></div>
    </section>

    <!-- SECTION 6: 5 FRONTIER INNOVATIONS -->
    <section id="cng-sec-innov" class="card mb-4" data-scroll-reveal>
      <h2 class="mb-2" data-i18n="cngSec6Title">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngSec6Title"])}</h2>
      <p class="text-xs text-muted mb-3">Five high-leverage engineering &amp; market-design innovations tailored specifically to Dutch EDSN smart-meter infrastructure, meshed-radial 10/20 kV rings, and hybrid gas-electricity topology.</p>
      <div id="cng-innov-grid" class="grid-2"></div>
    </section>

    <!-- SECTION 7: TOP-5 RANKED SOLUTIONS + DUAL SIMULATORS -->
    <section id="cng-sec-top5" class="card mb-4" data-scroll-reveal>
      <h2 class="mb-2" data-i18n="cngSec7Title">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngSec7Title"])}</h2>
      <p class="text-xs text-muted mb-3">
        Synthesized from <strong>Proven NL Interventions + International Best Practices + Frontier Innovations</strong>. Adjust the 5 policy criteria weights in <strong>Simulator A</strong> to stress-test rank stability, or toggle deployment &amp; horizon in <strong>Simulator B</strong> to quantify unlocked GW and avoided €B/yr macro damage.
      </p>

      <!-- SIMULATOR A: MULTI-CRITERIA TOP-5 RE-RANKER -->
      <div id="cng-mcda-panel" class="subcard mb-3">
        <div class="flex flex-wrap items-center justify-between gap-2 mb-2">
          <div>
            <div class="font-bold text-sm">Simulator A &mdash; Multi-Criteria Decision Analysis (MCDA) Top-5 Portfolio Re-Ranker</div>
            <div class="text-xs text-muted" id="cng-mcda-status">Active Rubric: Balanced National Consensus (Cap 30% • Speed 25% • Cost 20% • NL Fit 15% • Equity 10%)</div>
          </div>
          <div class="flex flex-wrap gap-1" role="group" aria-label="MCDA Weight Presets">
            <button type="button" class="btn-chip active" id="mcda-pre-balanced" data-action="set-cng-mcda-preset" data-preset="balanced">Balanced Baseline</button>
            <button type="button" class="btn-chip" id="mcda-pre-housing" data-action="set-cng-mcda-preset" data-preset="housing">Housing &amp; Equity Crisis</button>
            <button type="button" class="btn-chip" id="mcda-pre-speed" data-action="set-cng-mcda-preset" data-preset="speed">Fastest Zero-CAPEX</button>
            <button type="button" class="btn-chip" id="mcda-pre-industrial" data-action="set-cng-mcda-preset" data-preset="industrial">2035 Heavy Baseload</button>
          </div>
        </div>

        <div style="display:grid; grid-template-columns:minmax(260px, 0.9fr) minmax(0, 1.3fr); gap:14px; align-items:center;" class="cng-reg-layout mb-3">
          <div class="grid-2" style="gap:8px;">
            <label class="text-xs font-semibold">Capacity Impact: <span id="lbl-w-cap" class="mono">30</span>
              <input type="range" id="mcda-w-cap" min="5" max="50" step="1" value="30" class="w-full" />
            </label>
            <label class="text-xs font-semibold">Deployment Speed: <span id="lbl-w-spd" class="mono">25</span>
              <input type="range" id="mcda-w-spd" min="5" max="50" step="1" value="25" class="w-full" />
            </label>
            <label class="text-xs font-semibold">Cost Efficiency: <span id="lbl-w-cst" class="mono">20</span>
              <input type="range" id="mcda-w-cst" min="5" max="40" step="1" value="20" class="w-full" />
            </label>
            <label class="text-xs font-semibold">NL Legal/Grid Fit: <span id="lbl-w-fit" class="mono">15</span>
              <input type="range" id="mcda-w-fit" min="5" max="35" step="1" value="15" class="w-full" />
            </label>
            <label class="text-xs font-semibold" style="grid-column:1 / -1;">Housing Equity &amp; Winter Reliability: <span id="lbl-w-eq" class="mono">10</span>
              <input type="range" id="mcda-w-eq" min="5" max="35" step="1" value="10" class="w-full" />
            </label>
          </div>
          <div class="svg-wrap p-2" style="background:var(--card);">
            <svg id="nl-top5-mcda-svg" viewBox="0 0 660 218" style="width:100%; height:auto; display:block;" role="img" aria-label="Dynamic Multi-Criteria Score Breakdown of Top 5 Solutions"></svg>
          </div>
        </div>

        <div id="cng-top5-cards-grid" class="grid-2"></div>
      </div>

      <!-- SIMULATOR B: NATIONAL & REGIONAL CONGESTION RELIEF WATERFALL -->
      <div id="cng-relief-sim-panel" class="subcard">
        <div class="flex flex-wrap items-center justify-between gap-2 mb-2">
          <div>
            <div class="font-bold text-sm">Simulator B &mdash; Coincident GW Relief &amp; Avoided Macro-Economic Damage Waterfall</div>
            <div class="text-xs text-muted">Applies a 0.78 topological non-fungibility discount across simultaneous levers and separates peaky (&lt;400 h) vs. chronic (&gt;400 h) stations.</div>
          </div>
          <div class="flex flex-wrap items-center gap-2">
            <label for="cng-sim-horizon" class="text-xs font-semibold">Horizon:</label>
            <select id="cng-sim-horizon" class="ctrl-input">
              <option value="2026">2026 Immediate</option>
              <option value="2028" selected>2028 Near-Term</option>
              <option value="2030">2030 Mid-Term</option>
              <option value="2035">2035 Structural</option>
            </select>
            <label for="cng-sim-region" class="text-xs font-semibold">Scope:</label>
            <select id="cng-sim-region" class="ctrl-input">
              <option value="ALL">All Netherlands (7 Operators)</option>
              <option value="REG-FGU">FGU Crisis Pocket (FL/GD/UT)</option>
              <option value="REG-SOUTH">South — Enexis NB &amp; Limburg</option>
              <option value="REG-RANDSTAD">Randstad — NH &amp; ZH</option>
              <option value="REG-NORTH">North — GR, DR &amp; FR</option>
              <option value="REG-EAST">East — Overijssel</option>
              <option value="REG-DELTA">Southwest — Zeeland</option>
            </select>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div class="flex flex-wrap gap-1" role="group" aria-label="Toggle Top-5 Solution Levers">
            <button type="button" class="btn-chip active" id="clev-TOP-01" data-action="toggle-cng-lever" data-lever="TOP-01" aria-pressed="true">#1 Queue Purge + ATR85 + Sub-Lease</button>
            <button type="button" class="btn-chip active" id="clev-TOP-02" data-action="toggle-cng-lever" data-lever="TOP-02" aria-pressed="true">#2 §14a LV Connect + P(U)/DOE</button>
            <button type="button" class="btn-chip active" id="clev-TOP-03" data-action="toggle-cng-lever" data-lever="TOP-03" aria-pressed="true">#3 GTO 2.0 Hubs + Grid Boosters</button>
            <button type="button" class="btn-chip active" id="clev-TOP-04" data-action="toggle-cng-lever" data-lever="TOP-04" aria-pressed="true">#4 AC DistFlow SOP + DTR/Spitsstrook</button>
            <button type="button" class="btn-chip active" id="clev-TOP-05" data-action="toggle-cng-lever" data-lever="TOP-05" aria-pressed="true">#5 ToU Peak Tariff + Prefab 20kV + Hybrid</button>
          </div>
          <label class="text-xs font-semibold flex items-center gap-2">
            <span>Rollout Intensity: <strong id="lbl-cng-intensity" class="mono">80%</strong></span>
            <input type="range" id="cng-sim-intensity" min="25" max="100" step="5" value="80" style="width:120px;" />
          </label>
        </div>

        <div class="grid-4 mb-3">
          <div class="subcard" style="background:var(--card);">
            <div class="text-xs text-muted">Net Coincident Headroom</div>
            <div id="cng-kpi-gw" class="font-bold" style="font-size:19px; color:var(--emerald-text);">+8.4 GW</div>
            <div id="cng-kpi-gw-sub" class="text-xs text-muted">After 0.78 busbar overlap discount</div>
          </div>
          <div class="subcard" style="background:var(--card);">
            <div class="text-xs text-muted">Avoided Macro Damage</div>
            <div id="cng-kpi-eur" class="font-bold" style="font-size:19px; color:var(--blue-text);">&euro;11.8B / yr</div>
            <div id="cng-kpi-eur-sub" class="text-xs text-muted">Midpoint welfare gain (&euro;5.9B&ndash;&euro;17.7B)</div>
          </div>
          <div class="subcard" style="background:var(--card);">
            <div class="text-xs text-muted">Unblocked Housing &amp; Queue</div>
            <div id="cng-kpi-homes" class="font-bold" style="font-size:19px; color:var(--fg);">142k homes</div>
            <div id="cng-kpi-homes-sub" class="text-xs text-muted">79% residential + 62% GV queue cleared</div>
          </div>
          <div class="subcard" style="background:var(--card);">
            <div class="text-xs text-muted">Enexis Deficit Relief</div>
            <div id="cng-kpi-enexis" class="font-bold" style="font-size:19px; color:var(--amber-text);">74% closed</div>
            <div id="cng-kpi-enexis-sub" class="text-xs text-muted">927 MW of 1,252.6 MW mitigated</div>
          </div>
        </div>

        <div class="svg-wrap p-2" style="background:var(--card);">
          <svg id="cng-relief-waterfall-svg" viewBox="0 0 680 184" style="width:100%; height:auto; display:block;" role="img" aria-label="Before and After Dutch Grid Congestion Backlog and Damage Waterfall"></svg>
        </div>
      </div>
    </section>

    <!-- SECTION 8: 28-ENTRY EVIDENCE LEDGER -->
    <section id="cng-sec-ledger" class="card mb-4" data-scroll-reveal>
      <div class="filter-toolbar">
        <div>
          <h2 data-i18n="cngSec8Title">{html.escape(CONGESTION_UI_STRINGS["en-nl"]["cngSec8Title"])}</h2>
          <p class="text-xs text-muted mt-1"><span id="cng-ledger-count">Showing 28 of 28 verified primary-source records</span> &bull; Click = Citation, Shift+Click = Markdown, Alt+Click = JSON</p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <div class="pill-group-flip" data-flip-group="cng-ledger-cat" role="group" aria-label="Filter Evidence Ledger Category">
            <button type="button" class="btn-chip active" tabindex="0" data-action="set-cng-ledger-cat" data-cat="ALL">All (28)</button>
            <button type="button" class="btn-chip" tabindex="-1" data-action="set-cng-ledger-cat" data-cat="Physics & Queues">Physics (6)</button>
            <button type="button" class="btn-chip" tabindex="-1" data-action="set-cng-ledger-cat" data-cat="Economic Damage">Damage (5)</button>
            <button type="button" class="btn-chip" tabindex="-1" data-action="set-cng-ledger-cat" data-cat="Dutch Policy & Pilots">NL Policy (8)</button>
            <button type="button" class="btn-chip" tabindex="-1" data-action="set-cng-ledger-cat" data-cat="International Benchmarks">Global (5)</button>
            <button type="button" class="btn-chip" tabindex="-1" data-action="set-cng-ledger-cat" data-cat="Frontier Innovation">Innovation (4)</button>
          </div>
          <label for="cng-ledger-search" class="sr-only">Search 28 congestion evidence records</label>
          <input id="cng-ledger-search" type="text" class="ctrl-input" placeholder="Search 28 evidence claims..." autocomplete="off" />
        </div>
      </div>

      <div id="cng-ledger-empty" class="hidden mb-2"></div>
      <div style="overflow-x:auto;">
        <table class="data-table w-full">
          <thead>
            <tr>
              <th>ID &amp; Category</th>
              <th>Key Metric</th>
              <th>Audited Claim &amp; Empirical Qualification</th>
              <th>Primary Source (HTTP 200)</th>
            </tr>
          </thead>
          <tbody id="cng-ledger-tbody" data-roving-group="cng-ledger-rows"></tbody>
        </table>
      </div>
    </section>
    """
