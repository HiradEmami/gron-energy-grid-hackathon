"""
Generates the standalone 1-page interactive Dutch Energy Industry & EDSN guide,
companion technical monograph, and structured JSON dataset:
  - `pages/energy_market_nl.html`
  - `docs/Dutch_Energy_Industry_and_Market_Structure.md`
  - `data/nl_energy_market_and_edsn.json`

Maintains 100% visual, typographic, thematic (5 Studio Themes), and multilingual
(`nl` | `en` | `en-nl`) parity with `index.html`, with zero external CDNs and
zero inline event handlers.
"""

from __future__ import annotations

from html_readability import readable_page
from link_policy import SOURCE_LINK_JS

import json
from pathlib import Path

from html_delight_css import HEAD_DELIGHT_TAGS_SUBPAGE
from html_demo_assets import INLINE_CSS
from html_energy_market_assets import (
    CONTRACT_MODALITY_SHARE,
    DSO_MARKET_SHARE,
    EDSN_PLATFORMS,
    GENERATION_MIX_2025,
    MARKET_ENTITIES,
    PRODUCER_FLEET_SHARE,
    SUPPLIER_MARKET_SHARE,
    build_market_section_html,
    get_market_api_payload,
)
from html_i18n_assets import I18N_BUNDLE
from html_standalone_delight_runtime import (
    STANDALONE_DELIGHT_CONTROLLER_JS,
    STANDALONE_DELIGHT_CORE_JS,
    STANDALONE_EXTRA_DELIGHT_CSS,
    build_standalone_modals_html,
)
from markdown_katex_utils import katexify_md

STANDALONE_EXTRA_I18N = {
    "en-nl": {
        "saBackAtlas": "\u2190 Enexis Grid Atlas (10 Modules)",
        "saNavMonograph": "Markdown Monograph \u2197",
        "saNavJson": "JSON Data \u2197",
        "saLivePill": "Energiewet 2026 \u2022 Allocatie 2.0 (May 2026) \u2022 CBS 132 TWh",
        "saSuperKicker": "Standalone Institutional Reference \u2022 Dutch Electricity & Gas Value Chain",
        "saHeroTitle": "How the Dutch energy market works",
        "saHeroLeadHtml": (
            "A self-contained engineering and institutional guide to how electricity and gas are generated, transported, metered, traded, "
            "and settled across the Netherlands under the unified <strong>1 January 2026 <em>Energiewet</em></strong>. Explore the statutory "
            "split between <strong>100% public grid operators (<em>Netbeheerders</em>: TenneT, GTS &amp; 6 regional DSOs)</strong> and "
            "<strong>commercial market parties (~58 ACM-licensed <em>energieleveranciers</em>, <em>PV</em> balance responsible parties, and "
            "power producers)</strong>, alongside <strong>EDSN / MFFBAS</strong> (operating <em>C-AR</em> and 15-minute <em>Allocatie 2.0</em> "
            "across &gt;16.4M EANs) and audited market-share distributions."
        ),
        "saJumpChains": "1. Value Chain & Unbundling",
        "saJumpEdsn": "2. EDSN & Allocatie 2.0",
        "saJumpShares": "3. Market-Share Charts",
        "saJumpDir": "4. 24-Entity Directory",
        "saFootNoteHtml": (
            "Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull; "
            "<a href=\"../index.html\">Open Full 10-Tab Interactive Atlas</a> &bull; "
            "<a href=\"../docs/Dutch_Energy_Industry_and_Market_Structure.md\">Read Markdown Monograph</a> &bull; "
            "<a href=\"../data/nl_energy_market_and_edsn.json\">Download Audited JSON</a>"
        ),
    },
    "nl": {
        "saBackAtlas": "\u2190 Enexis Netcongestie-Atlas (10 Modules)",
        "saNavMonograph": "Markdown-Monografie \u2197",
        "saNavJson": "JSON-Dataset \u2197",
        "saLivePill": "Energiewet 2026 \u2022 Allocatie 2.0 (mei 2026) \u2022 CBS 132 TWh",
        "saSuperKicker": "Zelfstandig Institutioneel Naslagwerk \u2022 Nederlandse Elektriciteits- & Gasketen",
        "saHeroTitle": "Zo werkt de Nederlandse energiesector",
        "saHeroLeadHtml": (
            "Een compleet technisch en institutioneel overzicht van hoe elektriciteit en gas in Nederland worden opgewekt, getransporteerd, "
            "bemeten, verhandeld en per kwartier verrekend onder de <strong>Energiewet (1 januari 2026)</strong>. Bekijk de wettelijke scheiding "
            "tussen <strong>100% publieke netbeheerders (TenneT, GTS en 6 regionale netbeheerders)</strong> en <strong>commerci\u00eble marktpartijen "
            "(~58 vergunninghoudende energieleveranciers, PV&rsquo;s en producenten)</strong>, inclusief <strong>EDSN / MFFBAS</strong> "
            "(beheerder van <em>C-AR</em> en <em>Allocatie 2.0</em> voor &gt;16,4 mln EAN&rsquo;s) en geverifieerde marktaandelen."
        ),
        "saJumpChains": "1. Waardeketen & Splitsing",
        "saJumpEdsn": "2. EDSN & Allocatie 2.0",
        "saJumpShares": "3. Marktaandelen & Grafieken",
        "saJumpDir": "4. Register (24 Partijen)",
        "saFootNoteHtml": (
            "Onderdeel van de <strong>Nederland &amp; Enexis Netcongestie-Atlas (v2.2)</strong> &bull; "
            "<a href=\"../index.html\">Open Volledige Interactieve Atlas (10 Tabbladen)</a> &bull; "
            "<a href=\"../docs/Dutch_Energy_Industry_and_Market_Structure.md\">Lees Markdown-Monografie</a> &bull; "
            "<a href=\"../data/nl_energy_market_and_edsn.json\">Download Geverifieerde JSON</a>"
        ),
    },
    "en": {
        "saBackAtlas": "\u2190 Enexis Grid Atlas (10 Modules)",
        "saNavMonograph": "Markdown Monograph \u2197",
        "saNavJson": "JSON Data \u2197",
        "saLivePill": "2026 Energy Act \u2022 Allocation 2.0 (May 2026) \u2022 CBS 132 TWh",
        "saSuperKicker": "Standalone Institutional Reference \u2022 Dutch Electricity & Gas Value Chain",
        "saHeroTitle": "How the Dutch energy market works",
        "saHeroLeadHtml": (
            "A self-contained engineering and institutional guide to how electricity and gas are generated, transported, metered, traded, "
            "and settled across the Netherlands under the unified <strong>1 January 2026 Dutch Energy Act</strong>. Explore the statutory "
            "separation between <strong>100% public grid operators (TenneT, GTS &amp; 6 regional DSOs)</strong> and <strong>commercial "
            "market participants (~58 licensed retail suppliers, balance responsible parties, and power producers)</strong>, alongside "
            "<strong>EDSN / MFFBAS</strong> (operating the central registry and 15-minute settlement across &gt;16.4M EANs) and market shares."
        ),
        "saJumpChains": "1. Value Chain & Unbundling",
        "saJumpEdsn": "2. EDSN & Allocation 2.0",
        "saJumpShares": "3. Market-Share Charts",
        "saJumpDir": "4. 24-Entity Directory",
        "saFootNoteHtml": (
            "Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull; "
            "<a href=\"../index.html\">Open Full 10-Tab Interactive Atlas</a> &bull; "
            "<a href=\"../docs/Dutch_Energy_Industry_and_Market_Structure.md\">Read Markdown Monograph</a> &bull; "
            "<a href=\"../data/nl_energy_market_and_edsn.json\">Download Audited JSON</a>"
        ),
    },
}


def build_markdown_monograph() -> str:
    """Compile deterministic companion Markdown monograph for `docs/Dutch_Energy_Industry_and_Market_Structure.md`."""
    kt = lambda s: katexify_md(s, escape_pipes_for_table=True)
    dso_rows = "\n".join(
        f"| **{d['name']}** | {d['connections_m']:.2f} M | **{d['share_pct']:.1f}%** | {kt(d['provinces'])} |"
        for d in DSO_MARKET_SHARE
    )
    sup_rows = "\n".join(
        f"| **{s['name']}** | {kt(s['brands'])} | **{s['share_pct']:.1f}%** | {kt(s['customers_est'])} | {kt(s['hq_owner'])} |"
        for s in SUPPLIER_MARKET_SHARE
    )
    mod_rows = "\n".join(
        f"| **{kt(m['label_ennl'])}** | **{m['pct']:.1f}%** |"
        for m in CONTRACT_MODALITY_SHARE
    )
    mix_rows = "\n".join(
        f"| **{kt(g['source_ennl'])}** | **{g['share_pct']:.1f}%** | {g['twh']:.1f} TWh |"
        for g in GENERATION_MIX_2025
    )
    prod_rows = "\n".join(
        f"| **{kt(p['name'])}** | **{p['share_pct']:.1f}%** | {kt(p['assets'])} |"
        for p in PRODUCER_FLEET_SHARE
    )
    edsn_rows = "\n".join(
        f"| **`{p['code']}`** | {kt(p['badge'])} | **{kt(p['title_ennl'])}** — {kt(p['body_ennl'])} |"
        for p in EDSN_PLATFORMS
    )
    ent_rows = "\n".join(
        f"| `{m['id']}` | **{m['name']}** | {kt(m['role'])} | {kt(m['ownership'])} | **{kt(m['share_metric'])}** | {kt(m['congestion_role'])} | [Official Portal]({m['url']}) |"
        for m in MARKET_ENTITIES
    )

    return f"""# The Dutch Energy Industry: Market Architecture, EDSN, Grid Operators, Suppliers, Producers & Market Shares

> **Companion Reference Monograph (`v2.2.0`)**  
> **Interactive Views:** [Standalone Market Guide (`pages/energy_market_nl.html`)](../pages/energy_market_nl.html) • [PowerUp Drenthe & RENDO/Enexis DON-Regio (`pages/powerup_drenthe.html`)](../pages/powerup_drenthe.html) • [Main 10-Tab Enexis Grid Congestion Atlas (`index.html`, Tab 09)](../index.html)  
> **Illustrated Print Edition & JSON:** [Vol 02 PDF (`02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf`)](./reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf) • [Machine-Readable Dataset (`data/nl_energy_market_and_edsn.json`)](../data/nl_energy_market_and_edsn.json)

---

## 1. Executive Summary & Statutory Architecture (*Wet VET* & 2026 *Energiewet*)

The Dutch electricity and gas sector is governed by strict statutory ownership unbundling (*Splitsingswet / Wet onafhankelijk netbeheer*, 2006) and, since **1 January 2026**, by the unified **Dutch Energy Act (*Energiewet*)**, which replaced the *Elektriciteitswet 1998* and *Gaswet 2000*.

To understand how electricity moves, is priced, and encounters physical grid congestion in the Netherlands, three parallel but decoupled layers must be distinguished:

1. **Physical Electron & Molecule Layer (100% Public Regulated Monopolies):**
   - **National Transmission System Operators (TSOs):** **TenneT Holding B.V.** (100% Dutch State) operates all high-voltage and extra-high-voltage electricity grids ($\\ge 110\\text{{ kV}}$ onshore plus the 2 GW HVDC offshore *Net op Zee* grid) and maintains 50.00 Hz system balance. **Gasunie Transport Services B.V. (GTS)** (100% Dutch State) operates the national high-pressure gas transmission backbone.
   - **Regional Distribution System Operators (*Regionale Netbeheerders*, DSOs):** Six geographically franchised public utilities owned 100% by Dutch provinces and municipalities (**Liander**, **Enexis Netbeheer**, **Stedin**, **Westland Infra**, **Coteq Netbeheer**, and **N.V. RENDO**) build and operate medium- and low-voltage grids ($0.4\\text{{ kV}}$ to $50\\text{{ kV}}$) across ~8.95 million electricity connections. Under Dutch law, grid operators may **never** generate, trade, or supply energy.
2. **Commercial Wholesale, Balancing & Retail Layer (Liberalized Private & Foreign-State Competition):**
   - **Electricity Producers (*Producenten*):** Merchant thermal operators (**RWE**, **Vattenfall**, **EP NL**, **Uniper**, **ENGIE**, **EPZ**), offshore wind consortia, industrial CHP (*WKK*), and >2.8 million solar PV prosumers generate power (**132.0 TWh** national record in 2025 per CBS).
   - **Wholesale Exchanges & BRPs (*Programmaverantwoordelijken*, PVs):** Power is traded long-term on **ICE Endex** / bilateral PPAs and cleared Day-Ahead and Intraday (15-min) on **EPEX SPOT**. Every connection must be covered by an accredited **BRP (*PV*)** that submits daily *E-programma's* to TenneT and pays imbalance prices (*onbalansverrekening*) for deviations.
   - **Retail Energy Suppliers (*Energieleveranciers*):** ~58 ACM-licensed retail suppliers (**Essent**, **Eneco**, **Vattenfall**, **Budget Energie**, **Greenchoice**, **ANWB Energie**, **Zonneplan**, **Tibber**, etc.) contract households and businesses.
3. **Central Digital & Settlement Spine (**EDSN** & **MFFBAS**):**
   - **EDSN (*Energie Data Services Nederland B.V.*)**, 100% jointly owned by TenneT, GTS, and the regional DSOs, operates the national B2B clearinghouse connecting all market roles across **>16.4 million EAN-18** electricity and gas points.

```mermaid
flowchart LR
    subgraph GEN["1. Producers (132.0 TWh)"]
        G1["Thermal CCGT / Nuclear (RWE, EP NL, Vattenfall, Uniper, EPZ)"]
        G2["Offshore & Onshore Wind (Vattenfall, Eneco, Orsted, Shell)"]
        G3["2.8M+ Rooftop PV & Glastuinbouw WKK"]
    end

    subgraph TSO["2. National TSO (100% State)"]
        T1["TenneT TSO (380/220/150/110 kV & Offshore HVDC)"]
    end

    subgraph DSO["3. Regional DSOs (100% Prov./Muni)"]
        D1["Liander (37.6%) • Enexis (33.6%) • Stedin (26.4%)"]
        D2["Westland • Coteq • RENDO (2.4%)"]
    end

    subgraph COM["Commercial & Data Spine"]
        E1["EPEX SPOT / ICE Endex & BRPs (PVs)"]
        E2["EDSN & MFFBAS (C-AR, Allocatie 2.0, P4/MV, GOPACS)"]
        E3["~58 ACM-Licensed Suppliers (Essent, Eneco, Vattenfall, Challengers)"]
    end

    subgraph END["4. End-Users (~8.95M E-EANs)"]
        U1["Kleinverbruik <= 3x80 A (~8.75M Homes/SMEs)"]
        U2["Grootverbruik > 3x80 A (~180k Commercial/Industrial)"]
    end

    GEN -->|"Physical 50 Hz"| TSO -->|"HS/MS Substations"| DSO -->|"MS/LS Cables"| END
    GEN -.->|"Wholesale / PPA"| E1 -.->|"Imbalance & Spot"| E3 -.->|"Leveranciersmodel Bill"| END
    TSO <-->|"Metering & Allocation"| E2
    DSO <-->|"EAN-18 & P4 Data"| E2
    E3 <-->|"Switches & cSMA"| E2
```

### *Kleinverbruik* ($\\le 3\\times 80\\text{{ A}}$) vs. *Grootverbruik* ($>3\\times 80\\text{{ A}}$)

| Dimension | *Kleinverbruik* (KV, $\\le 3\\times 80\\text{{ A}}$) | *Grootverbruik* (GV, $>3\\times 80\\text{{ A}}$) |
| :--- | :--- | :--- |
| **Population** | ~8.75 million households & small businesses | ~180,000 commercial, utility, PV/wind & industrial sites (~18,000 in Enexis MS/HS) |
| **Billing Model** | ***Leveranciersmodel***: single combined invoice from retail supplier (includes fixed capacitive DSO tariff) | **Split billing**: separate direct transport contract (*GTV* in kW/MW) with DSO/TSO + wholesale/B2B supply contract |
| **Metering** | DSO-owned smart meter read via EDSN **P4 port** (or local **P1 port** dongle) | Mandatory ACM-certified ***Meetverantwoordelijke* (MV)** (*Kenter, Fudura, TUMS*) |
| **Grid Congestion Regime** | Exempt from *Fase 2* connection queues; residential net-metering (*salderingsregeling*) ends **1 Jan 2027** | Subject to *Fase 2* transport queues, *Blokstroom* / *TDTR* (85% hours), *GTO* group contracts, and $>1\\text{{ MW}}$ GOPACS duty |

---

## 2. Deep Dive: EDSN (*Energie Data Services Nederland*) & MFFBAS

Founded by the Dutch grid operators to eliminate bilateral IT fragmentation, **EDSN B.V.** (headquartered in Amersfoort) is the central digital nervous system of the Dutch energy market. Governance is anchored in **MFFBAS** (*Marktfaciliteringsforum & Beheerder Afsprakenstelsel*), the statutory forum under the 2026 *Energiewet* where grid operators, suppliers, BRPs (*PVs*), and metering companies (*MVs*) agree on binding B2B message standards and release calendars.

| Platform / Module | Scale / Milestone | Operational Role in the Dutch Energy Market |
| :--- | :--- | :--- |
{edsn_rows}

```mermaid
sequenceDiagram
    participant SM as Smart Meter / MV (>3x80A)
    participant DSO as Regional DSO (Enexis / Liander / Stedin)
    participant EDSN as EDSN Clearinghouse (C-AR & cSMA)
    participant SUP as Supplier & BRP (PV)
    participant TSO as TenneT TSO & GOPACS

    SM->>DSO: 15-min interval kWh registers (P4 / MV telemetry)
    DSO->>EDSN: Validated EAN-18 interval data & grid topology
    EDSN->>EDSN: C-AR lookup + Allocatie 2.0 (cSMA 15-min aggregation)
    EDSN->>SUP: 15-min BRP allocation & customer billing volumes
    EDSN->>TSO: Aggregated BRP (PV) positions vs. E-programma
    SUP->>TSO: Intraday / GOPACS congestion spread (IDCONS) bids
```

### Why *Allocatie 2.0* (Tranche 4 — 1 May 2026) Transforms Congestion & Retail Competition

Historically, small-consumer (*Kleinverbruik*) electricity settlement relied on synthetic national standard load profiles (*profielallocatie*), meaning a supplier whose customers shifted EV charging or home-battery imports away from the 17:00–20:00 evening peak was still settled on the average national profile until reconciliation 21 months later. With **Allocatie 2.0 Tranche 4** going live on **1 May 2026**, EDSN's central smart-meter allocation engine (**cSMA**) settles ~6.9 million smart-metered small-consumer connections on **actual 15-minute readings** and compresses financial reconciliation from **21 months to 4 months** — unlocking direct wholesale value for dynamic tariffs, home batteries, and *Netbewust Laden*.

---

## 3. Market-Share Distributions Across the Dutch Energy Value Chain

### 3.1 Regulated Regional Electricity DSOs (~8.95 Million Electricity EANs)

| Regional DSO (*Netbeheerder*) | Electricity Connections | National Share | Primary Concession Territory |
| :--- | :---: | :---: | :--- |
{dso_rows}

> **National TSOs:** **TenneT** holds 100% of onshore $\\ge 110\\text{{ kV}}$ and offshore HVDC transmission; **Gasunie Transport Services (GTS)** holds 100% of national gas transmission. Together, the "Big Three" regional DSOs (**Liander**, **Enexis**, **Stedin**) serve **97.6%** of all Dutch regional electricity connections.

### 3.2 Retail Energy Suppliers (*Energieleveranciers* — Parent-Group Consolidation)

Across ~58 ACM-licensed retail suppliers, three multi-brand parent groups (***De Grote Drie***) serve approximately **72.0%** of Dutch retail electricity and gas connections, followed by independent challengers and fast-growing dynamic EPEX spot suppliers:

| Parent Supplier Group | Dutch Retail Brands | Est. NL Share | Customer Scale | Ultimate Shareholder(s) |
| :--- | :--- | :---: | :--- | :--- |
{sup_rows}

#### Retail Contract Modality Split (ACM Retail Monitor Synthesis)

| Contract Type | Share of Small Consumers |
| :--- | :---: |
{mod_rows}

### 3.3 National Electricity Generation Mix — CBS 2025 Record (**132.0 TWh**, +10% YoY)

Per Statistics Netherlands (**CBS StatLine**, 2025 full-year balance published March 2026), Dutch net electricity production rose 10% in 2025 to an all-time record of **132.0 billion kWh (132.0 TWh)** (~49% renewable), driven by +17% solar PV growth, new offshore wind capacity, and strong flexible thermal export dispatch to Germany and Belgium:

| Generation Source | Share of 2025 Output | 2025 Volume (TWh) |
| :--- | :---: | :---: |
{mix_rows}

### 3.4 Major Electricity Producers (*Producenten*) & Fleet Ownership Share

| Producer / Fleet Segment | Est. NL Fleet Share | Key Dutch Power Plants, Wind Farms & Decentralized Assets |
| :--- | :---: | :--- |
{prod_rows}

---

## 4. Complete Institutional & Corporate Directory (24 Verified Entities)

| ID | Organization | Market Layer | Shareholders / Ownership | NL Share / Scale | Congestion & Settlement Role | Primary Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
{ent_rows}
"""


MARKET_SHORTCUT_CARDS_HTML = r"""
        <div class="subcard">
          <div class="font-bold mb-2">Navigation &amp; Discovery</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Focus Global Omnibox</span><span><kbd>/</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Jump Sections (01&ndash;04)</span><span><kbd>1</kbd> &ndash; <kbd>4</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Step Role Pills / Rows</span><span><kbd>&larr;</kbd> <kbd>&rarr;</kbd> <kbd>&uarr;</kbd> <kbd>&darr;</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Random Unvisited Entity (24)</span><span><kbd>R</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Appearance, Localization &amp; Export</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Language (NL / EN / EN+NL)</span><span><kbd>L</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Theme / Hold 420ms</span><span><kbd>T</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Open 6-Format Export Studio</span><span><kbd>E</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Toggle Contrast / Grid Check</span><span><kbd>D</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Modifier-Click Power Copy</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Copy Entity Summary</span><span><kbd>Click</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Copy Markdown Citation Row</span><span><kbd>Shift</kbd>+<kbd>Click</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Copy Structured JSON Record</span><span><kbd>Alt</kbd>+<kbd>Click</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Escape Stack &amp; Console API</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Popover &rarr; Modal &rarr; Input &rarr; Filters</span><span><kbd>Esc</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>DevTools CLI</span><span><code>MarketPortalDev.help()</code></span></div>
        </div>
"""

MARKET_PAGE_RUNTIME_JS = SOURCE_LINK_JS + r"""
    const MARKET_ENTITIES = deepFreezeDataset(__RAW_MARKET_ENTITIES__);
    const EDSN_PLATFORMS = deepFreezeDataset(__RAW_EDSN_PLATFORMS__);
    const DSO_MARKET_SHARE = deepFreezeDataset(__RAW_DSO_SHARE__);
    const SUPPLIER_MARKET_SHARE = deepFreezeDataset(__RAW_SUP_SHARE__);
    const GENERATION_MIX_2025 = deepFreezeDataset(__RAW_GEN_MIX__);
    const PRODUCER_FLEET_SHARE = deepFreezeDataset(__RAW_PROD_SHARE__);
    const I18N_BUNDLE = deepFreezeDataset(__RAW_I18N_BUNDLE__);

    let currentStudioTheme = 'academic-light';
    let currentLangMode = 'en-nl';
    let activeMarketRole = 'ALL';
    let marketQuery = '';
    let bootHydrating = true;
    let delightCtrl = null;
    const entityBag = new ShuffleBag(MARKET_ENTITIES.length);

    function tUi(key, fallback) {
      const dict = I18N_BUNDLE[currentLangMode] || I18N_BUNDLE['en-nl'] || {};
      return dict[key] !== undefined ? dict[key] : fallback;
    }

    function syncUrlQueryMarket() {
      try {
        if (typeof window === 'undefined' || !window.history || typeof window.history.replaceState !== 'function') return;
        const params = new URLSearchParams(window.location.search || '');
        params.set('theme', currentStudioTheme);
        params.set('lang', currentLangMode);
        if (activeMarketRole && activeMarketRole !== 'ALL') params.set('mrole', activeMarketRole);
        else params.delete('mrole');
        if (marketQuery) params.set('q', marketQuery);
        else params.delete('q');
        const qs = params.toString();
        const nextUrl = (window.location.pathname || 'energy_market_nl.html') + (qs ? '?' + qs : '') + (window.location.hash || '');
        window.history.replaceState(null, '', nextUrl);
      } catch (_) {}
    }

    function syncThemeRadioCardsMarket(themeId) {
      document.querySelectorAll('[data-theme-option]').forEach(card => {
        const isSel = card.getAttribute('data-theme-option') === themeId;
        card.setAttribute('aria-checked', isSel ? 'true' : 'false');
        card.setAttribute('tabindex', isSel ? '0' : '-1');
      });
    }

    function formatMarketDiagLabel(mode) {
      const isNl = currentLangMode === 'nl';
      if (isNl) return mode === 'off' ? 'Inspectie: Uit' : (mode === 'luminance' ? 'Inspectie: Contrast' : 'Inspectie: Raster');
      return mode === 'off' ? 'Inspect: Off' : (mode === 'luminance' ? 'Inspect: Contrast' : 'Inspect: Grid');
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
      syncThemeRadioCardsMarket(found.id);

      try { if (typeof localStorage !== 'undefined') localStorage.setItem('enexis_studio_theme', found.id); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(found.id, currentLangMode);
      }
      if (delightCtrl) {
        delightCtrl.syncFaviconAndTitle(found.swatch, 'NL Energy Market, EDSN & Market Shares (' + found.label + ')');
      }
      syncUrlQueryMarket();
      if (!silent && !bootHydrating) {
        showRichToast({
          title: 'Theme: ' + found.label,
          detail: 'Synchronized across EDSN diagrams, DSO map & 24-entity table',
          swatchColor: found.swatch,
          badge: 'THEME'
        });
      }
      return found.id;
    }

    function cycleStudioTheme() {
      const idx = STUDIO_THEMES.findIndex(t => t.id === currentStudioTheme);
      return applyStudioTheme(STUDIO_THEMES[(idx + 1) % STUDIO_THEMES.length].id, false);
    }

    function applyLanguageMode(mode, silent = false) {
      const next = LANG_MODES.includes(mode) ? mode : 'en-nl';
      currentLangMode = next;
      document.documentElement.setAttribute('lang', next === 'nl' ? 'nl' : 'en');
      document.documentElement.setAttribute('data-lang-mode', next);
      const dict = I18N_BUNDLE[next] || I18N_BUNDLE['en-nl'];
      LANG_MODES.forEach(m => {
        const btn = document.getElementById('lang-btn-' + m);
        if (btn) {
          const act = m === next;
          btn.classList.toggle('active', act);
          btn.setAttribute('aria-pressed', act ? 'true' : 'false');
          btn.setAttribute('tabindex', act ? '0' : '-1');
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
      document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
        const k = el.getAttribute('data-i18n-placeholder');
        if (dict[k] !== undefined) el.setAttribute('placeholder', dict[k]);
      });
      const dBtn = document.getElementById('mkt-diag-switch');
      if (dBtn && delightCtrl) {
        dBtn.textContent = formatMarketDiagLabel(delightCtrl.getDiagnosticMode());
      }
      try { if (typeof localStorage !== 'undefined') localStorage.setItem('enexis_lang_mode', next); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(currentStudioTheme, next);
      }
      renderMarketTab({ skipCascade: true, immediate: true });
      syncUrlQueryMarket();
      if (!silent && !bootHydrating) {
        const label = next === 'nl' ? 'Volledig Nederlands' : (next === 'en' ? 'Full International English' : 'English + Dutch Terms');
        showRichToast({
          title: label,
          detail: 'Updated EDSN modules, market charts & 24-entity directory',
          swatchColor: '#059669',
          badge: 'LANG'
        });
      }
      return next;
    }

    function cycleLanguageMarket() {
      const order = ['en-nl', 'nl', 'en'];
      return applyLanguageMode(order[(order.indexOf(currentLangMode) + 1) % order.length], false);
    }

    function marketRoleBadge(role) {
      if (role === 'TSO & DSO') return 'badge-blue';
      if (role === 'Data & Market Hub') return 'badge-emerald';
      if (role === 'Supplier') return 'badge-amber';
      if (role === 'Producer') return 'badge-purple';
      return '';
    }

    function fmtMarketRole(role) {
      if (currentLangMode === 'nl') {
        if (role === 'TSO & DSO') return 'TSO & Regionale DSO';
        if (role === 'Data & Market Hub') return 'Data, Toezicht & Beurs';
        if (role === 'Supplier') return 'Energieleverancier';
        if (role === 'Producer') return 'Producent';
      }
      return role;
    }

    function getFilteredMarketEntities() {
      const q = String(marketQuery || '').trim().toLowerCase();
      const out = [];
      MARKET_ENTITIES.forEach((m, idx) => {
        if (activeMarketRole !== 'ALL' && m.role !== activeMarketRole) return;
        if (q) {
          const hay = (
            m.id + ' ' + m.role + ' ' + m.name + ' ' + m.ownership + ' ' +
            (m.ownership_nl || '') + ' ' + m.share_metric + ' ' + (m.share_metric_nl || '') + ' ' +
            m.footprint + ' ' + (m.footprint_nl || '') + ' ' + m.congestion_role + ' ' + (m.congestion_role_nl || '')
          ).toLowerCase();
          if (!hay.includes(q)) return;
        }
        out.push({ m, idx });
      });
      return out;
    }

    function setMarketRole(role, opts = {}) {
      activeMarketRole = role || 'ALL';
      ['ALL', 'TSO & DSO', 'Data & Market Hub', 'Supplier', 'Producer'].forEach(r => {
        const b = document.getElementById('mktrole-' + r);
        if (b) {
          b.classList.toggle('active', r === activeMarketRole);
          b.setAttribute('tabindex', r === activeMarketRole ? '0' : '-1');
        }
      });
      syncFlipGlider('market-roles', Boolean(opts.immediate));
      renderMarketTab(opts);
      syncUrlQueryMarket();
    }

    function updateHoverTelemetryPill(text) {
      const el = document.getElementById('mkt-hover-telemetry');
      if (el && text) el.textContent = text;
    }

    // Interactive Allocatie 2.0 (cSMA) & Dynamic Spot Peak-Shaving Physics Simulator
    const allocSimState = {
      dynamicPct: 12,
      hemsPct: 22,
      bessPct: 14,
      preset: 'live2026'
    };

    function evalAllocatie2Sim() {
      const dyn = M.clamp(4, 65, Number(allocSimState.dynamicPct) || 12);
      const hems = M.clamp(0, 80, Number(allocSimState.hemsPct) || 22);
      const bess = M.clamp(0, 70, Number(allocSimState.bessPct) || 14);

      const vDyn = document.getElementById('mkt-val-dynamic');
      const vHems = document.getElementById('mkt-val-hems');
      const vBess = document.getElementById('mkt-val-bess');
      if (vDyn) vDyn.textContent = Math.round(dyn) + '%';
      if (vHems) vHems.textContent = Math.round(hems) + '%';
      if (vBess) vBess.textContent = Math.round(bess) + '%';

      const sDyn = document.getElementById('mkt-sim-dynamic');
      const sHems = document.getElementById('mkt-sim-hems');
      const sBess = document.getElementById('mkt-sim-bess');
      if (sDyn && Number(sDyn.value) !== dyn) sDyn.value = String(dyn);
      if (sHems && Number(sHems.value) !== hems) sHems.value = String(hems);
      if (sBess && Number(sBess.value) !== bess) sBess.value = String(bess);

      ['legacy', 'live2026', 'smart2028'].forEach(p => {
        const pb = document.getElementById('mktsim-preset-' + p);
        if (pb) pb.classList.toggle('active', allocSimState.preset === p);
      });

      const basePts = [];
      const flexPts = [];
      let maxBaseGw = 0;
      let maxFlexGw = 0;
      let minBaseGw = 0;
      let minFlexGw = 0;

      const x0 = 42, x1 = 606, wPlot = x1 - x0;
      const zeroY = 104, scaleGw = 4.1; // +20 GW -> y=22, -12 GW -> y=153

      for (let i = 0; i <= 48; i++) {
        const h = i * 0.5;
        const morning = Math.exp(-Math.pow((h - 8.2) / 2.0, 2)) * 3.8;
        const evening = Math.exp(-Math.pow((h - 18.5) / 2.35, 2)) * 10.6;
        const pvBell = (h > 6.5 && h < 19.5) ? Math.pow(Math.max(0, Math.sin(((h - 6.5) / 13.0) * Math.PI)), 1.55) : 0;
        const baseGw = 8.8 + morning + evening - pvBell * 17.4;

        // Price-elastic spot response + S2 HEMS shift + BESS midday absorb / evening discharge
        const eveBell = Math.exp(-Math.pow((h - 18.5) / 2.3, 2));
        const nightValley = (h < 5.5 || h > 22.75) ? 1.0 : 0.0;
        const shaveEve = (dyn / 100.0) * 2.15 + (hems / 100.0) * 3.25 + (bess / 100.0) * 2.10;
        const valleyFill = ((dyn / 100.0) * 1.15 + (hems / 100.0) * 1.85) * nightValley;
        const pvAbsorb = pvBell * ((bess / 100.0) * 6.8 + (dyn / 100.0) * 2.4 + (hems / 100.0) * 1.6);

        const flexGw = baseGw - eveBell * shaveEve + valleyFill + pvAbsorb;

        if (baseGw > maxBaseGw) maxBaseGw = baseGw;
        if (flexGw > maxFlexGw) maxFlexGw = flexGw;
        if (baseGw < minBaseGw) minBaseGw = baseGw;
        if (flexGw < minFlexGw) minFlexGw = flexGw;

        const px = (x0 + (h / 24.0) * wPlot).toFixed(1);
        const by = (zeroY - M.clamp(-14, 21, baseGw) * scaleGw).toFixed(1);
        const fy = (zeroY - M.clamp(-14, 21, flexGw) * scaleGw).toFixed(1);
        basePts.push(px + ',' + by);
        flexPts.push(px + ',' + fy);
      }

      const peakShaveGw = Math.max(0.05, maxBaseGw - maxFlexGw);
      const peakShavePct = (peakShaveGw / Math.max(1, maxBaseGw)) * 100.0;
      const opwekReliefGw = Math.max(0.05, Math.abs(minBaseGw) - Math.abs(minFlexGw));
      const annualValEurM = Math.round(145 + peakShaveGw * 245 + opwekReliefGw * 82);
      const csmaMetersM = (6.9 + ((dyn - 4) / 61.0) * 1.65).toFixed(1);
      const settleMo = allocSimState.preset === 'legacy' ? '21 mo' : '4 mo';

      const kShave = document.getElementById('mkt-kpi-shave');
      const kOpwek = document.getElementById('mkt-kpi-opwek');
      const kImb = document.getElementById('mkt-kpi-imbalance');
      const kSettle = document.getElementById('mkt-kpi-settle');
      if (kShave) kShave.textContent = '-' + peakShaveGw.toFixed(2) + ' GW (-' + peakShavePct.toFixed(1) + '%)';
      if (kOpwek) kOpwek.textContent = '-' + opwekReliefGw.toFixed(2) + ' GW PV Spike';
      if (kImb) kImb.textContent = '\u20ac' + annualValEurM.toLocaleString() + 'M / yr';
      if (kSettle) kSettle.textContent = csmaMetersM + 'M KV \u2022 ' + settleMo;

      const svg = document.getElementById('mkt-allocatie-svg');
      if (svg) {
        const ticks = [0, 4, 8, 12, 16, 20, 24].map(hr => {
          const tx = (x0 + (hr / 24.0) * wPlot).toFixed(1);
          return (
            '<line x1="' + tx + '" y1="14" x2="' + tx + '" y2="156" stroke="var(--border)" stroke-width="0.9" />' +
            '<text x="' + tx + '" y="170" fill="var(--muted)" font-size="9.2" font-weight="600" text-anchor="middle">' +
            String(hr).padStart(2, '0') + ':00</text>'
          );
        }).join('');
        const y20 = (zeroY - 20 * scaleGw).toFixed(1);
        const y10 = (zeroY - 10 * scaleGw).toFixed(1);
        const ym8 = (zeroY + 8 * scaleGw).toFixed(1);
        svg.innerHTML =
          ticks +
          '<line x1="' + x0 + '" y1="' + y20 + '" x2="' + x1 + '" y2="' + y20 + '" stroke="#ef4444" stroke-dasharray="3,3" stroke-width="1" />' +
          '<line x1="' + x0 + '" y1="' + y10 + '" x2="' + x1 + '" y2="' + y10 + '" stroke="var(--border)" stroke-dasharray="2,3" stroke-width="0.9" />' +
          '<line x1="' + x0 + '" y1="' + zeroY + '" x2="' + x1 + '" y2="' + zeroY + '" stroke="var(--border-strong)" stroke-width="1.1" />' +
          '<line x1="' + x0 + '" y1="' + ym8 + '" x2="' + x1 + '" y2="' + ym8 + '" stroke="#f59e0b" stroke-dasharray="3,3" stroke-width="1" />' +
          '<text x="6" y="' + (Number(y20) + 3) + '" fill="#ef4444" font-size="8.6" font-weight="700">+20 GW</text>' +
          '<text x="6" y="' + (Number(y10) + 3) + '" fill="var(--muted)" font-size="8.4">+10 GW</text>' +
          '<text x="10" y="' + (zeroY + 3) + '" fill="var(--fg)" font-size="8.6" font-weight="700">0 GW</text>' +
          '<text x="6" y="' + (Number(ym8) + 3) + '" fill="#f59e0b" font-size="8.6" font-weight="700">-8 GW</text>' +
          '<polyline fill="none" stroke="#ef4444" stroke-width="1.8" stroke-dasharray="5,3" points="' + basePts.join(' ') + '" />' +
          '<polyline fill="none" stroke="#10b981" stroke-width="2.5" points="' + flexPts.join(' ') + '" />';
      }

      return {
        dynamicPct: dyn,
        hemsPct: hems,
        bessPct: bess,
        peakShaveGw: Number(peakShaveGw.toFixed(2)),
        opwekReliefGw: Number(opwekReliefGw.toFixed(2)),
        annualValueEurM: annualValEurM
      };
    }

    function applyAllocatiePreset(presetId) {
      if (presetId === 'legacy') {
        allocSimState.preset = 'legacy';
        allocSimState.dynamicPct = 5;
        allocSimState.hemsPct = 4;
        allocSimState.bessPct = 2;
      } else if (presetId === 'smart2028') {
        allocSimState.preset = 'smart2028';
        allocSimState.dynamicPct = 46;
        allocSimState.hemsPct = 58;
        allocSimState.bessPct = 44;
      } else {
        allocSimState.preset = 'live2026';
        allocSimState.dynamicPct = 12;
        allocSimState.hemsPct = 22;
        allocSimState.bessPct = 14;
      }
      return evalAllocatie2Sim();
    }

    function renderMarketTab(opts = {}) {
      const isNl = currentLangMode === 'nl';
      const isEn = currentLangMode === 'en';
      const edsnGrid = document.getElementById('edsn-modules-grid');
      if (edsnGrid) {
        edsnGrid.innerHTML = EDSN_PLATFORMS.map(p => {
          const title = isNl ? p.title_nl : (isEn ? p.title_en : p.title_ennl);
          const body = isNl ? p.body_nl : (isEn ? p.body_en : p.body_ennl);
          return (
            '<div class="sol-card" data-spotlight>' +
              '<div class="flex items-center justify-between gap-1 mb-2">' +
                '<span class="badge badge-emerald mono">' + escapeHtml(p.code) + '</span>' +
                '<span class="badge">' + escapeHtml(p.badge) + '</span>' +
              '</div>' +
              '<h3 style="font-size:13.5px;" class="mb-1">' + escapeHtml(title) + '</h3>' +
              '<p class="text-muted" style="line-height:1.5;">' + escapeHtml(body) + '</p>' +
            '</div>'
          );
        }).join('');
      }

      const inp = document.getElementById('market-search');
      if (inp && inp.value !== marketQuery) {
        marketQuery = (inp.value || '').trim();
      }
      const filtered = getFilteredMarketEntities();

      const badge = document.getElementById('market-count-badge');
      if (badge) {
        badge.textContent = isNl
          ? ('Toont ' + filtered.length + ' van ' + MARKET_ENTITIES.length + ' partijen')
          : ('Showing ' + filtered.length + ' of ' + MARKET_ENTITIES.length + ' entities');
      }

      const emptyWrap = document.getElementById('market-empty-wrap');
      if (emptyWrap) {
        if (filtered.length === 0) {
          emptyWrap.innerHTML =
            '<div class="empty-state-card mb-3">' +
              '<div class="font-bold text-sm mb-1">' + (isNl ? 'Geen resultaten gevonden' : 'No matching Dutch energy entities') + '</div>' +
              '<p class="text-xs text-muted mb-2">' + (isNl ? 'Geen treffers voor' : 'Zero matches for') + ' "<strong>' + escapeHtml(marketQuery || activeMarketRole) + '</strong>". All 24 verified actors remain intact.</p>' +
              '<button type="button" class="btn-chip active" data-action="reset-active-filters">' + (isNl ? 'Herstel filters' : 'Reset All Filters') + '</button>' +
            '</div>';
          const ec = emptyWrap.querySelector('.empty-state-card');
          if (ec) M.animate(ec, { opacity: [0, 1], y: [12, 0], scale: [0.97, 1] }, { ...SPRING_DEFAULT, scope: 'mkt-empty' });
        } else {
          emptyWrap.innerHTML = '';
        }
      }

      const tbody = document.getElementById('market-table-body');
      if (!tbody) return filtered.length;
      const copyLbl = tUi('copyBtn', 'Copy');
      const srcLbl = isNl ? 'Bron' : 'Portal';

      tbody.innerHTML = filtered.map(({ m, idx }, rowPos) => {
        const own = isNl ? (m.ownership_nl || m.ownership) : m.ownership;
        const sh = isNl ? (m.share_metric_nl || m.share_metric) : m.share_metric;
        const fp = isNl ? (m.footprint_nl || m.footprint) : m.footprint;
        const cg = isNl ? (m.congestion_role_nl || m.congestion_role) : m.congestion_role;
        return (
          '<tr id="mkt-row-' + idx + '" data-entity-idx="' + idx + '" data-roving-item class="clickable-row glossary-row" tabindex="' + (rowPos === 0 ? '0' : '-1') + '">' +
            '<td>' +
              '<div class="font-bold">' + escapeHtml(m.name) + '</div>' +
              '<div class="flex flex-wrap items-center gap-1 mt-1">' +
                '<span class="badge mono">' + escapeHtml(m.id) + '</span>' +
                '<span class="badge ' + marketRoleBadge(m.role) + '">' + escapeHtml(fmtMarketRole(m.role)) + '</span>' +
              '</div>' +
            '</td>' +
            '<td class="text-xs">' + escapeHtml(own) + '</td>' +
            '<td class="text-xs font-semibold">' + escapeHtml(sh) + '</td>' +
            '<td class="text-xs text-muted">' + escapeHtml(fp) + '</td>' +
            '<td class="text-xs">' + escapeHtml(cg) + '</td>' +
            '<td class="text-xs">' +
              '<div class="flex flex-wrap items-center gap-1">' +
                sourceLink(m.url, srcLbl, 'class="btn-chip" style="padding:3px 7px; font-size:11px;"') +
                '<button type="button" class="copy-chip" data-copy-kind="market" data-copy-key="' + idx + '" title="Click: Summary \u2022 Shift+Click: Markdown Row \u2022 Alt+Click: JSON">' + escapeHtml(copyLbl) + '</button>' +
              '</div>' +
            '</td>' +
          '</tr>'
        );
      }).join('');

      if (!bootHydrating && !opts.skipCascade && filtered.length > 0) {
        cascadeReveal('#market-table-body tr', 'mkt-rows');
      }
      evalAllocatie2Sim();
      return filtered.length;
    }

    function resetMarketFilters(silent = false) {
      marketQuery = '';
      const inp = document.getElementById('market-search');
      if (inp) inp.value = '';
      const gInp = document.getElementById('global-quick-search');
      if (gInp) gInp.value = '';
      closeOmniboxPopover();
      setMarketRole('ALL', { immediate: silent, skipCascade: silent });
      if (!silent) {
        showRichToast({
          title: currentLangMode === 'nl' ? 'Filters Hersteld' : 'Market Filters Reset',
          detail: 'Showing all 24 verified Dutch energy entities',
          swatchColor: '#10b981',
          badge: 'RESET'
        });
      }
    }

    // D-16: Fisher-Yates Non-Repeating Entity Discovery
    function runSurpriseMarketDiscovery() {
      const idx = entityBag.next();
      const ent = MARKET_ENTITIES[idx];
      if (!ent) return null;
      if (activeMarketRole !== 'ALL' || marketQuery) {
        resetMarketFilters(true);
      }
      document.querySelectorAll('#market-table-body tr').forEach(r => r.classList.remove('card-discovery-pulse'));
      const row = document.getElementById('mkt-row-' + idx);
      if (row) {
        row.classList.add('card-discovery-pulse');
        if (typeof row.scrollIntoView === 'function') {
          row.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
        }
        if (typeof row.focus === 'function') row.focus();
      }
      const sBtn = document.getElementById('surprise-me-btn');
      if (sBtn) triggerConfirmPop(sBtn);
      updateHoverTelemetryPill(ent.id + ' \u2022 ' + ent.name + ' \u2022 ' + ent.share_metric);
      showRichToast({
        title: 'Entity Discovery (' + entityBag.visitedInCurrentCycle() + '/24): ' + ent.name,
        detail: '[' + ent.role + '] ' + ent.share_metric,
        swatchColor: '#1d4ed8',
        badge: ent.id
      });
      return { entity: ent, index: idx, visitedInCycle: entityBag.visitedInCurrentCycle(), cycle: entityBag.cycle };
    }

    // D-11: Global Omnibox Search (24 Entities + 6 EDSN Platforms + 4 Sections)
    function searchMarketOmnibox(q) {
      const results = [];
      MARKET_ENTITIES.forEach((m, idx) => {
        const hay = (m.id + ' ' + m.name + ' ' + m.role + ' ' + m.ownership + ' ' + m.share_metric + ' ' + m.footprint).toLowerCase();
        if (hay.includes(q)) {
          results.push({
            kind: 'entity',
            key: String(idx),
            badge: m.id,
            badgeClass: marketRoleBadge(m.role) || 'badge-blue',
            title: m.name,
            meta: m.role
          });
        }
      });
      EDSN_PLATFORMS.forEach((p, idx) => {
        const hay = (p.code + ' ' + p.badge + ' ' + p.title_ennl + ' ' + p.body_ennl).toLowerCase();
        if (hay.includes(q)) {
          results.push({
            kind: 'edsn',
            key: String(idx),
            badge: p.code,
            badgeClass: 'badge-emerald',
            title: p.title_ennl,
            meta: p.badge
          });
        }
      });
      [
        { id: 'sec-arch', title: '1. Value Chain & Statutory Unbundling', meta: 'Energiewet 2026' },
        { id: 'sec-edsn', title: '2. EDSN & MFFBAS Clearinghouse', meta: '16.4M+ EANs' },
        { id: 'sec-shares', title: '3. Market-Share Charts (DSO, Retail, Generation)', meta: 'CBS 132 TWh' },
        { id: 'sec-dir', title: '4. 24-Entity Corporate Directory', meta: '24 Actors' }
      ].forEach(sec => {
        if ((sec.title + ' ' + sec.meta).toLowerCase().includes(q)) {
          results.push({
            kind: 'section',
            key: sec.id,
            badge: 'SECTION',
            badgeClass: 'badge-amber',
            title: sec.title,
            meta: sec.meta
          });
        }
      });
      return results;
    }

    function handleMarketOmniboxJump(kind, key) {
      if (kind === 'entity') {
        const idx = Number(key);
        const ent = MARKET_ENTITIES[idx];
        if (!ent) return;
        if (activeMarketRole !== 'ALL' || marketQuery) resetMarketFilters(true);
        const row = document.getElementById('mkt-row-' + idx);
        if (row) {
          row.classList.add('card-discovery-pulse');
          if (typeof row.scrollIntoView === 'function') row.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
          if (typeof row.focus === 'function') row.focus();
        }
        updateHoverTelemetryPill(ent.id + ' \u2022 ' + ent.name + ' \u2022 ' + ent.share_metric);
      } else if (kind === 'edsn') {
        const sec = document.getElementById('sec-edsn');
        if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
      } else if (kind === 'section') {
        const sec = document.getElementById(key);
        if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
      }
    }

    // D-22 & D-23: Modifier-Click Power Copy (Click = Summary, Shift+Click = Markdown, Alt+Click = JSON)
    function buildMarketPowerCopy(kind, key, e) {
      if (kind !== 'market') return null;
      const idx = Number(key);
      const ent = MARKET_ENTITIES[idx];
      if (!ent) return null;
      const sh = currentLangMode === 'nl' ? (ent.share_metric_nl || ent.share_metric) : ent.share_metric;
      const fp = currentLangMode === 'nl' ? (ent.footprint_nl || ent.footprint) : ent.footprint;
      if (e && e.altKey) {
        return { fmt: 'JSON Record', title: ent.name, swatch: '#1d4ed8', text: JSON.stringify(ent, null, 2) };
      }
      if (e && e.shiftKey) {
        return {
          fmt: 'Markdown Row',
          title: ent.name,
          swatch: '#d97706',
          text: '| **' + ent.name + '** | ' + ent.role + ' | ' + sh + ' | ' + fp + ' | [Source](' + ent.url + ') |'
        };
      }
      return {
        fmt: 'Summary',
        title: ent.name,
        swatch: '#059669',
        text: ent.id + ' | ' + ent.name + ' [' + ent.role + '] \u2014 ' + sh + ' (' + ent.url + ')'
      };
    }

    // D-24: 6-Format Offline Export Payload Generator
    function generateMarketExportPayload(fmt = 'json', scope = 'active') {
      const f = String(fmt || 'json').toLowerCase();
      const isAll = scope === 'all';
      const entities = isAll ? Array.from(MARKET_ENTITIES) : getFilteredMarketEntities().map(x => x.m);
      const rows = entities.map(m => ({
        id: m.id,
        role: m.role,
        organization: m.name,
        ownership_en: m.ownership,
        market_share_en: m.share_metric,
        footprint_en: m.footprint,
        congestion_role_en: m.congestion_role,
        primary_url: m.url
      }));

      if (f === 'csv') {
        return {
          filename: 'nl_energy_market_edsn_' + scope + '.csv',
          mime: 'text/csv;charset=utf-8',
          content: rowsToCSV(rows)
        };
      }

      if (f === 'md') {
        const mdRows = rows.map(r => '| `' + r.id + '` | **' + r.organization + '** | ' + r.role + ' | ' + r.market_share_en + ' | ' + r.congestion_role_en + ' |').join('\n');
        const md = [
          '# Dutch Energy Industry, EDSN & Market-Share Directory (' + scope.toUpperCase() + ')',
          '',
          '- **Statutory Framework:** Dutch *Energiewet* (1 Jan 2026) & *Splitsingswet* (2006)',
          '- **EDSN Clearinghouse:** >16.4M EAN-18 connections, *Allocatie 2.0* (1 May 2026)',
          '- **CBS 2025 Output:** 132.0 TWh (+10% YoY, ~49% renewable)',
          '- **Active Filter:** Role `' + activeMarketRole + '`' + (marketQuery ? ', Query `"' + marketQuery + '"`' : ''),
          '',
          '| ID | Organization | Market Layer | NL Share / Scale | Congestion & Settlement Role |',
          '| :--- | :--- | :--- | :--- | :--- |',
          mdRows
        ].join('\n');
        return { filename: 'nl_energy_market_briefing_' + scope + '.md', mime: 'text/markdown;charset=utf-8', content: md };
      }

      if (f === 'css') {
        const found = STUDIO_THEMES.find(t => t.id === currentStudioTheme) || STUDIO_THEMES[0];
        const cssTxt = [
          '/* NL Energy Market & EDSN Studio Theme Tokens (' + found.label + ') */',
          ':root {',
          '  --studio-theme-id: "' + found.id + '";',
          '  --studio-mode: "' + found.mode + '";',
          '  --studio-bg: ' + found.bg + ';',
          '  --studio-accent: ' + found.swatch + ';',
          '  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);',
          '  --ease-spring: cubic-bezier(0.22, 1.12, 0.36, 1);',
          '}',
          '/* W3C Design Tokens JSON:',
          JSON.stringify({
            theme: { $value: found.id, $type: 'string' },
            color: { bg: { $value: found.bg, $type: 'color' }, accent: { $value: found.swatch, $type: 'color' } }
          }, null, 2),
          '*/'
        ].join('\n');
        return { filename: 'nl_energy_market_tokens_' + found.id + '.css', mime: 'text/css;charset=utf-8', content: cssTxt };
      }

      if (f === 'svg') {
        const svgEl = document.getElementById('nl-value-chain-svg') || document.getElementById('nl-dso-concession-svg');
        const rawSvg = svgEl ? svgEl.outerHTML : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 100"></svg>';
        const xmlSvg = rawSvg.includes('xmlns=') ? rawSvg : rawSvg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
        return {
          filename: 'nl_energy_value_chain_edsn.svg',
          mime: 'image/svg+xml;charset=utf-8',
          content: '<?xml version="1.0" encoding="UTF-8"?>\n' + xmlSvg
        };
      }

      if (f === 'html') {
        const trHtml = rows.map(r =>
          '<tr><td><code>' + escapeHtml(r.id) + '</code></td><td><strong>' + escapeHtml(r.organization) + '</strong></td><td>' + escapeHtml(r.role) + '</td><td>' + escapeHtml(r.market_share_en) + '</td></tr>'
        ).join('');
        const docHtml = [
          '<!DOCTYPE html>',
          '<html lang="en"><head><meta charset="UTF-8"><title>NL Energy Industry &amp; EDSN Report</title>',
          '<style>body{font-family:system-ui,sans-serif;max-width:960px;margin:32px auto;padding:0 20px;color:#0f172a;line-height:1.55}table{width:100%;border-collapse:collapse;margin-top:16px}th,td{border:1px solid #cbd5e1;padding:8px 10px;text-align:left;font-size:13px}th{background:#f1f5f9}</style>',
          '</head><body>',
          '<h1>Dutch Energy Industry, EDSN &amp; Market Shares (' + escapeHtml(scope.toUpperCase()) + ')</h1>',
          '<p><strong>132.0 TWh</strong> CBS 2025 output &bull; <strong>16.4M+ EAN-18</strong> in EDSN C-AR &bull; <strong>97.6%</strong> Top-3 DSO share.</p>',
          '<table><thead><tr><th>ID</th><th>Organization</th><th>Market Layer</th><th>NL Market Share / Scale</th></tr></thead><tbody>' + trHtml + '</tbody></table>',
          '</body></html>'
        ].join('\n');
        return { filename: 'nl_energy_market_report_' + scope + '.html', mime: 'text/html;charset=utf-8', content: docHtml };
      }

      const jsonObj = {
        suite: 'Netherlands & Enexis Grid Congestion Research Suite v2.2',
        page: 'energy_market_nl.html',
        scope,
        studio_theme: currentStudioTheme,
        lang_mode: currentLangMode,
        active_market_role: activeMarketRole,
        market_query: marketQuery,
        dso_market_share: DSO_MARKET_SHARE,
        supplier_market_share: SUPPLIER_MARKET_SHARE,
        generation_mix_2025: GENERATION_MIX_2025,
        producer_fleet_share: PRODUCER_FLEET_SHARE,
        edsn_platforms: EDSN_PLATFORMS,
        entities
      };
      return {
        filename: 'nl_energy_market_edsn_' + scope + '.json',
        mime: 'application/json;charset=utf-8',
        content: JSON.stringify(jsonObj, null, 2)
      };
    }

    // D-26 & D-27: Non-Destructive Scenario Import with 1-Click Undo
    function applyImportedMarketScenario(filename, rawText) {
      const prev = {
        theme: currentStudioTheme,
        lang: currentLangMode,
        role: activeMarketRole,
        q: marketQuery
      };
      const undoAction = () => {
        applyStudioTheme(prev.theme, true);
        applyLanguageMode(prev.lang, true);
        marketQuery = prev.q;
        const inp = document.getElementById('market-search');
        if (inp) inp.value = prev.q;
        setMarketRole(prev.role, { immediate: true, skipCascade: true });
        if (delightCtrl) delightCtrl.clearWorkspaceDirty();
      };

      if (/\.csv$/i.test(filename)) {
        const lines = rawText.split(/\r?\n/).map(l => l.trim()).filter(Boolean);
        if (lines.length < 2) return { ok: false, error: 'CSV must include header + at least 1 entity row' };
        const cells = lines[1].split(',').map(c => c.replace(/^"|"$/g, '').trim());
        const roleMatch = ['TSO & DSO', 'Data & Market Hub', 'Supplier', 'Producer'].find(r => cells.includes(r));
        if (roleMatch) setMarketRole(roleMatch, { immediate: true });
        return { ok: true, reason: 'Imported CSV filter (' + (roleMatch || cells[0]) + ')', detail: 'Applied CSV role filter non-destructively', undoAction };
      }

      const data = JSON.parse(rawText);
      if (!data || typeof data !== 'object' || Array.isArray(data)) {
        return { ok: false, error: 'JSON root must be a configuration object' };
      }
      if (data.studio_theme && STUDIO_THEMES.some(t => t.id === data.studio_theme)) {
        applyStudioTheme(data.studio_theme, true);
      }
      if (data.lang_mode && LANG_MODES.includes(data.lang_mode)) {
        applyLanguageMode(data.lang_mode, true);
      }
      if (typeof data.market_query === 'string') {
        marketQuery = data.market_query.slice(0, 80);
        const inp = document.getElementById('market-search');
        if (inp) inp.value = marketQuery;
      }
      if (data.active_market_role && ['ALL', 'TSO & DSO', 'Data & Market Hub', 'Supplier', 'Producer'].includes(data.active_market_role)) {
        setMarketRole(data.active_market_role, { immediate: true });
      } else {
        renderMarketTab({ immediate: true });
      }
      return { ok: true, reason: 'Imported ' + filename, detail: 'Synchronized market filters & studio theme', undoAction };
    }

    function exportMarketCSV() {
      const out = generateMarketExportPayload('csv', 'all');
      downloadBlob('nl_energy_market_edsn_entities_24.csv', out.content, out.mime);
      showRichToast({
        title: 'Exported CSV',
        detail: 'nl_energy_market_edsn_entities_24.csv (24 verified entities)',
        swatchColor: '#1d4ed8',
        badge: 'CSV'
      });
    }

    // Assign stable section anchors to the 4 standalone cards for quick-jump pills & keys 1-4
    (function assignSectionAnchors() {
      const root = document.getElementById('market-standalone-root');
      if (!root) return;
      const topBlocks = Array.from(root.children);
      const ids = ['sec-arch', 'sec-edsn', 'sec-shares', 'sec-dir'];
      topBlocks.forEach((el, i) => {
        if (ids[i]) {
          el.id = ids[i];
          el.setAttribute('data-spotlight', '');
        }
      });
      const tbody = document.getElementById('market-table-body');
      if (tbody) tbody.setAttribute('data-roving-group', 'market-rows');
    })();

    // Initialize shared 50-item Delight Controller
    delightCtrl = createStandaloneDelightController({
      appName: 'NL Energy Industry, EDSN & Market-Share Guide (energy_market_nl.html)',
      themeBtnId: 'theme-toggle-btn',
      diagBtnId: 'mkt-diag-switch',
      getTheme: () => currentStudioTheme,
      setTheme: (id) => applyStudioTheme(id, false),
      cycleTheme: () => cycleStudioTheme(),
      getLang: () => currentLangMode,
      setLang: (m) => applyLanguageMode(m, false),
      cycleLang: () => cycleLanguageMarket(),
      formatDiagLabel: formatMarketDiagLabel,
      getDatasetCounts: () => ({
        entities: MARKET_ENTITIES.length,
        edsnPlatforms: EDSN_PLATFORMS.length,
        dsoShares: DSO_MARKET_SHARE.length,
        supplierGroups: SUPPLIER_MARKET_SHARE.length
      }),
      hasTransientFilters: () => activeMarketRole !== 'ALL' || Boolean(marketQuery),
      onResetFilters: (silent) => resetMarketFilters(Boolean(silent)),
      onSurpriseMe: () => runSurpriseMarketDiscovery(),
      searchOmnibox: searchMarketOmnibox,
      onOmniboxJump: handleMarketOmniboxJump,
      buildPowerCopy: buildMarketPowerCopy,
      generateExportPayload: generateMarketExportPayload,
      applyImportedScenario: applyImportedMarketScenario,
      onRovingActivate: (nextEl) => {
        const idxAttr = nextEl && nextEl.getAttribute ? nextEl.getAttribute('data-entity-idx') : null;
        if (idxAttr !== null) {
          const ent = MARKET_ENTITIES[Number(idxAttr)];
          if (ent) updateHoverTelemetryPill(ent.id + ' \u2022 ' + ent.name + ' \u2022 ' + ent.share_metric);
        }
      },
      onCustomAction: (action, actEl) => {
        if (action === 'set-lang-mode') {
          applyLanguageMode(actEl.getAttribute('data-lang'), false);
        } else if (action === 'set-market-role') {
          setMarketRole(actEl.getAttribute('data-role'));
        } else if (action === 'reset-market-filters') {
          resetMarketFilters(false);
        } else if (action === 'export-market-csv') {
          exportMarketCSV();
        } else if (action === 'set-mkt-preset') {
          const p = actEl.getAttribute('data-preset') || 'live2026';
          applyAllocatiePreset(p);
          triggerConfirmPop(actEl);
          delightCtrl.markWorkspaceDirty('Allocatie 2.0 preset: ' + p);
        } else if (action === 'filter-dso-map') {
          const dsoQ = actEl.getAttribute('data-dso-query') || '';
          const provNm = actEl.getAttribute('data-prov-name') || dsoQ;
          if (marketQuery.toLowerCase() === dsoQ.toLowerCase() && activeMarketRole === 'TSO & DSO') {
            resetMarketFilters(false);
          } else {
            marketQuery = dsoQ;
            const mInp = document.getElementById('market-search');
            if (mInp) mInp.value = dsoQ;
            setMarketRole('TSO & DSO');
            const dirSec = document.getElementById('sec-dir');
            if (dirSec && typeof dirSec.scrollIntoView === 'function') {
              dirSec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
            }
            showRichToast({
              title: 'DSO Territory Filter: ' + dsoQ,
              detail: 'Filtered corporate directory from ' + provNm + ' concession',
              swatchColor: '#1d4ed8',
              badge: 'DSO MAP'
            });
          }
        } else if (action === 'scroll-sec') {
          const sec = document.getElementById(actEl.getAttribute('data-target'));
          if (sec && typeof sec.scrollIntoView === 'function') {
            sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
          }
        }
      },
      onCustomShortcut: (key, e) => {
        if (['1', '2', '3', '4'].includes(key)) {
          e.preventDefault();
          const secIds = ['sec-arch', 'sec-edsn', 'sec-shares', 'sec-dir'];
          const sec = document.getElementById(secIds[Number(key) - 1]);
          if (sec && typeof sec.scrollIntoView === 'function') {
            sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
          }
        }
      }
    });

    delightCtrl.bindSharedInteractions();

    const searchInp = document.getElementById('market-search');
    if (searchInp) {
      searchInp.addEventListener('input', (e) => {
        marketQuery = (e.target.value || '').trim();
        renderMarketTab();
        syncUrlQueryMarket();
      });
    }

    ['mkt-sim-dynamic', 'mkt-sim-hems', 'mkt-sim-bess'].forEach(simId => {
      const sEl = document.getElementById(simId);
      if (sEl) {
        sEl.addEventListener('input', () => {
          allocSimState.preset = 'custom';
          if (simId === 'mkt-sim-dynamic') allocSimState.dynamicPct = Number(sEl.value) || 12;
          else if (simId === 'mkt-sim-hems') allocSimState.hemsPct = Number(sEl.value) || 22;
          else if (simId === 'mkt-sim-bess') allocSimState.bessPct = Number(sEl.value) || 14;
          evalAllocatie2Sim();
          delightCtrl.markWorkspaceDirty('Adjusted Allocatie 2.0 flex slider');
        });
      }
    });

    // D-36: Live Hover/Focus Micro-Telemetry on DSO Map (WGS84 + RD New EPSG:28992) & 24 Entity Rows
    const dsoSvg = document.getElementById('nl-dso-concession-svg');
    if (dsoSvg) {
      dsoSvg.addEventListener('pointermove', (e) => {
        const rect = dsoSvg.getBoundingClientRect();
        if (!rect.width || !rect.height) return;
        const sx = ((e.clientX - rect.left) / rect.width) * 412;
        const sy = ((e.clientY - rect.top) / rect.height) * 476;
        const lon = M.clamp(3.35, 7.23, 3.31 + ((sx - 18) / 376) * (7.23 - 3.31));
        const lat = M.clamp(50.75, 53.55, 53.56 - ((sy - 18) / 440) * (53.56 - 50.74));
        const rdX = Math.round(155000 + (lon - 5.3872) * 63810);
        const rdY = Math.round(463000 + (lat - 52.1552) * 111120);
        updateHoverTelemetryPill(lat.toFixed(2) + '\u00b0N, ' + lon.toFixed(2) + '\u00b0E \u2022 RD (' + rdX.toLocaleString() + ', ' + rdY.toLocaleString() + ')');
      }, { passive: true });
    }

    document.addEventListener('pointerover', (e) => {
      const tr = e.target && e.target.closest ? e.target.closest('tr[data-entity-idx]') : null;
      if (!tr) return;
      const ent = MARKET_ENTITIES[Number(tr.getAttribute('data-entity-idx'))];
      if (ent) updateHoverTelemetryPill(ent.id + ' \u2022 ' + ent.name + ' \u2022 ' + ent.share_metric);
    }, { passive: true });

    // Boot Hydration & Initial Entrance Cascade (D-02, D-10, D-18)
    (function initStandaloneMarketPage() {
      try {
        const params = new URLSearchParams(typeof window !== 'undefined' && window.location ? window.location.search : '');
        const sharedPrefs = (typeof window !== 'undefined' && typeof window.__enexisReadPrefs === 'function')
          ? window.__enexisReadPrefs('academic-light', 'en-nl')
          : null;
        const savedTheme = (sharedPrefs && sharedPrefs.theme) || (typeof localStorage !== 'undefined' ? localStorage.getItem('enexis_studio_theme') : null);
        const savedLang = (sharedPrefs && sharedPrefs.lang) || (typeof localStorage !== 'undefined' ? localStorage.getItem('enexis_lang_mode') : null);
        const initRole = params.get('mrole');
        const initQ = params.get('q');
        if (initQ) {
          marketQuery = initQ;
          if (searchInp) searchInp.value = initQ;
        }
        applyStudioTheme(params.get('theme') || savedTheme || 'academic-light', true);
        const initLang = params.get('lang') || savedLang || 'en-nl';
        applyLanguageMode(LANG_MODES.includes(initLang) ? initLang : 'en-nl', true);
        if (sharedPrefs && (sharedPrefs.hasExplicitTheme || sharedPrefs.hasExplicitLang) && typeof window.__enexisSyncPrefs === 'function') {
          window.__enexisSyncPrefs(currentStudioTheme, currentLangMode);
        }
        if (initRole && ['ALL', 'TSO & DSO', 'Data & Market Hub', 'Supplier', 'Producer'].includes(initRole)) {
          setMarketRole(initRole, { immediate: true, skipCascade: true });
        } else {
          syncFlipGlider('market-roles', true);
        }
      } catch (_) {
        renderMarketTab({ immediate: true, skipCascade: true });
      }
      bootHydrating = false;

      if (canAnimate()) {
        cascadeReveal('#edsn-modules-grid .sol-card', 'boot-edsn');
      }
    })();

    // D-30: Self-Documenting Developer Console API (`window.MarketPortalDev` & `window.AppDev`)
    const MarketPortalDev = Object.freeze({
      help() {
        return [
          'NL Energy Industry & EDSN Console API (window.MarketPortalDev / window.AppDev):',
          '  MarketPortalDev.stats()                   -> Live entity counts, Allocatie 2.0 sim, theme & language',
          '  MarketPortalDev.simulateAllocatie(cfg)    -> Simulate { dynamicPct, hemsPct, bessPct } or preset',
          '  MarketPortalDev.filter({ role, q })       -> Filter 24 Dutch energy actors by role & keyword',
          '  MarketPortalDev.random()                  -> Non-repeating Fisher-Yates discovery across 24 actors',
          '  MarketPortalDev.export(fmt, scope)        -> Generate json|csv|md|css|svg|html ("active"|"all")',
          '  MarketPortalDev.theme(id)                 -> Switch 5 studio themes (academic-light..midnight-oled)',
          '  MarketPortalDev.lang(mode)                -> Switch "nl" | "en" | "en-nl"',
          '  MarketPortalDev.diag()                    -> Cycle luminance / layout inspection mode'
        ].join('\n');
      },
      stats() {
        return {
          entities: MARKET_ENTITIES.length,
          visibleEntities: getFilteredMarketEntities().length,
          edsnPlatforms: EDSN_PLATFORMS.length,
          activeRole: activeMarketRole,
          query: marketQuery,
          theme: currentStudioTheme,
          langMode: currentLangMode,
          diagnosticMode: delightCtrl.getDiagnosticMode(),
          allocatieSim: evalAllocatie2Sim(),
          canAnimate: canAnimate(),
          isFramerMotion: M.isFramerMotion,
          motionEngine: M.isFramerMotion ? ('framer-motion@' + M.version) : 'builtin-spring',
          isDirty: delightCtrl.isDirty(),
          activeTimers: TimerRegistry.activeCount()
        };
      },
      simulateAllocatie(cfg = {}) {
        if (typeof cfg === 'string') return applyAllocatiePreset(cfg);
        allocSimState.preset = 'custom';
        if (typeof cfg.dynamicPct === 'number') allocSimState.dynamicPct = cfg.dynamicPct;
        if (typeof cfg.hemsPct === 'number') allocSimState.hemsPct = cfg.hemsPct;
        if (typeof cfg.bessPct === 'number') allocSimState.bessPct = cfg.bessPct;
        return evalAllocatie2Sim();
      },
      filter({ role = 'ALL', q = '' } = {}) {
        marketQuery = String(q || '');
        if (searchInp) searchInp.value = marketQuery;
        setMarketRole(role || 'ALL');
        return getFilteredMarketEntities().length;
      },
      random() {
        return runSurpriseMarketDiscovery();
      },
      export(fmt = 'json', scope = 'all') {
        return generateMarketExportPayload(fmt, scope);
      },
      theme(id) {
        return applyStudioTheme(id, false);
      },
      lang(mode) {
        return applyLanguageMode(mode, false);
      },
      diag() {
        return delightCtrl.toggleDiagnosticMode(false);
      },
      _internals: Object.freeze({
        canAnimate,
        evalUnderdampedSpring,
        M,
        TimerRegistry,
        AsyncGuard,
        MARKET_ENTITIES,
        EDSN_PLATFORMS,
        DSO_MARKET_SHARE,
        escapePriority: () => delightCtrl.handleEscapePriorityStack(null),
        importScenarioText: (name, txt) => delightCtrl.processImportedScenarioText(name, txt, AsyncGuard.next('file-import')),
        recordFault: (ctx, err) => delightCtrl.recordWorkspaceFault(ctx, err),
        recoverFault: () => delightCtrl.recoverWorkspaceFromFault(),
        handleMediaLoadError
      })
    });

    if (typeof window !== 'undefined') {
      window.MarketPortalDev = MarketPortalDev;
      window.AppDev = MarketPortalDev;
    }
"""


def build_energy_market_page() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    provinces_json = base_dir / "data" / "nl_provinces_pdok_cbs_2024.json"
    with provinces_json.open("r", encoding="utf-8") as f:
        prov_geo = json.load(f)["provinces"]

    # Merge i18n bundles with standalone masthead keys
    merged_i18n = {}
    for mode in ("en-nl", "nl", "en"):
        merged_i18n[mode] = {**I18N_BUNDLE["ui"][mode], **STANDALONE_EXTRA_I18N[mode]}

    market_body_html = build_market_section_html(prov_geo, standalone=True)
    modals_html = build_standalone_modals_html(
        MARKET_SHORTCUT_CARDS_HTML,
        scope_active_label="Scope: Active Filtered Entities & Charts",
        scope_all_label="Scope: Full 24-Entity + EDSN + CBS Dataset",
    )

    runtime_js = (
        MARKET_PAGE_RUNTIME_JS.replace("__RAW_MARKET_ENTITIES__", json.dumps(MARKET_ENTITIES, ensure_ascii=False))
        .replace("__RAW_EDSN_PLATFORMS__", json.dumps(EDSN_PLATFORMS, ensure_ascii=False))
        .replace("__RAW_DSO_SHARE__", json.dumps(DSO_MARKET_SHARE, ensure_ascii=False))
        .replace("__RAW_SUP_SHARE__", json.dumps(SUPPLIER_MARKET_SHARE, ensure_ascii=False))
        .replace("__RAW_GEN_MIX__", json.dumps(GENERATION_MIX_2025, ensure_ascii=False))
        .replace("__RAW_PROD_SHARE__", json.dumps(PRODUCER_FLEET_SHARE, ensure_ascii=False))
        .replace("__RAW_I18N_BUNDLE__", json.dumps(merged_i18n, ensure_ascii=False))
    )

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Dutch Energy Industry Architecture, EDSN, Suppliers, Producers &amp; Market Shares (v2.2)</title>
  {HEAD_DELIGHT_TAGS_SUBPAGE}
  <style>{INLINE_CSS}\n{STANDALONE_EXTRA_DELIGHT_CSS}</style>
</head>
<body>
<div id="scrollProgressBar" aria-hidden="true"></div>
<div id="sr-live-announcer" class="sr-only" aria-live="polite" aria-atomic="true"></div>

<div class="topbar-shell">
  <div class="utility-bar" role="region" aria-label="Dutch Energy Industry Guide Command, Language, Theme &amp; Export Controls">
    <div class="flex flex-wrap items-center gap-2">
      <a href="start.html" class="topbar-brand" style="text-decoration:none; color:inherit;" title="Open Project Starting Portal (pages/start.html)">
        <span class="topbar-mark" aria-hidden="true">NL</span>
        <span>NL Energy Market</span>
        <span class="topbar-sub">&bull; EDSN &amp; 24 Actors</span>
      </a>
      <a href="../index.html" class="btn-chip" data-i18n="saBackAtlas">&larr; Enexis Grid Atlas (10 Modules)</a>
      <a href="congestion_scale_dashboard.html" class="btn-chip">Cost &amp; Scale Bento</a>
      <a href="grid_congestion_nl.html" class="btn-chip">Congestion &amp; Top 5</a>
      <a href="grid_congestion_3d.html" class="btn-chip">3D Congestion Twin</a>
      <a href="powerup_drenthe.html" class="btn-chip">PowerUp Drenthe &apos;26</a>
      <a href="hackathon_winning_ideas.html" class="btn-chip">Winning Ideas (10)</a>
    </div>

    <div class="omnibox-wrap">
      <svg class="omnibox-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
        <circle cx="8.5" cy="8.5" r="5.5"></circle>
        <line x1="13" y1="13" x2="17.5" y2="17.5"></line>
      </svg>
      <label for="global-quick-search" class="sr-only">Quick Search Across 24 Dutch Energy Entities, 6 EDSN Platforms &amp; Market Charts</label>
      <input id="global-quick-search" type="text" class="omnibox-input" autocomplete="off"
             placeholder="Search 24 actors, EDSN, TenneT, Essent, RWE..." />
      <span class="omnibox-kbd"><kbd>/</kbd></span>
      <div id="omnibox-popover" class="omnibox-popover hidden" role="listbox" aria-label="Market Guide Instant Search Results"></div>
    </div>

    <div class="utility-actions">
      <div class="lang-switch-group" role="group" aria-label="Language Mode Switcher (NL, EN, EN+NL)">
        <button type="button" id="lang-btn-nl" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="nl" aria-pressed="false" title="Volledig Nederlands (Shortcut: L)">NL</button>
        <button type="button" id="lang-btn-en" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="en" aria-pressed="false" title="Full International English (Shortcut: L)">EN</button>
        <button type="button" id="lang-btn-en-nl" class="lang-btn active" tabindex="0" data-action="set-lang-mode" data-lang="en-nl" aria-pressed="true" title="English Prose + Preserved Dutch Terms (Shortcut: L)">EN+NL</button>
      </div>

      <button type="button" id="surprise-me-btn" class="btn-chip" data-action="surprise-me" title="Inspect a random unvisited Dutch energy actor (Shortcut: R)">Random</button>

      <button type="button" id="export-studio-btn" class="btn-chip" data-action="open-export-studio" title="Open 6-Format Export &amp; Scenario Import Studio (Shortcut: E)">
        <span id="export-sync-pulse" class="sync-pulse-dot hidden" aria-hidden="true"></span>
        Export
      </button>

      <button type="button" id="mkt-diag-switch" class="btn-chip" role="switch" aria-checked="false" data-action="toggle-diag" title="Toggle contrast / layout grid inspection (Shortcut: D)">Inspect: Off</button>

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
  <header id="market-standalone-hero" class="card hero-card mb-4" data-spotlight>
    <div class="hero-top-ribbon" aria-hidden="true">
      <span style="width:37.6%; background:var(--amber);"></span>
      <span style="width:33.6%; background:var(--blue);"></span>
      <span style="width:26.4%; background:var(--emerald);"></span>
      <span style="width:2.4%; background:var(--red);"></span>
    </div>
    <div class="hero-backdrop-grid" aria-hidden="true"></div>
    <div style="position:relative; z-index:1;">

      <div class="hero-super-kicker" data-i18n="saSuperKicker">Standalone Institutional Reference &bull; Dutch Electricity &amp; Gas Value Chain</div>
      <h1 class="hero-display-title" style="max-width:34ch;" data-i18n="saHeroTitle">How the Dutch energy market works</h1>
<p class="lead-copy hero-lead"><span class="ui-en">Follow electricity from generation to your connection. See who runs the grid, who supplies energy, and how market data is shared.</span><span class="ui-nl">Volg elektriciteit van opwek tot aansluiting. Ontdek wie het net beheert, wie energie levert en hoe marktgegevens worden gedeeld.</span></p>
<details class="reading-details"><summary><span class="ui-en">Market structure &amp; regulatory context</span><span class="ui-nl">Marktstructuur &amp; regelgeving</span></summary><div class="hero-status-bar flex flex-wrap items-center justify-between gap-2">
        <span class="hero-live-pill">
          <span class="hero-live-dot" aria-hidden="true"></span>
          <span data-i18n="saLivePill">Energiewet 2026 &bull; Allocatie 2.0 (May 2026) &bull; CBS 132 TWh</span>
        </span>
        <div class="flex flex-wrap items-center gap-2">
          <span id="mkt-hover-telemetry" class="coord-telemetry-pill" title="Live DSO Map Coordinates &amp; Active Entity Telemetry">MKT-04 &bull; Enexis Netbeheer &bull; 33.6% NL DSO</span>
          <a href="../docs/Dutch_Energy_Industry_and_Market_Structure.md" target="_blank" rel="noopener noreferrer" class="btn-chip" data-i18n="saNavMonograph">Markdown Monograph &nearr;</a>
          <a href="../data/nl_energy_market_and_edsn.json" target="_blank" rel="noopener noreferrer" class="btn-chip" data-i18n="saNavJson">JSON Data &nearr;</a>
        </div>
      </div>      <p class="lead-copy hero-lead" style="max-width:96ch;" data-i18n-html="saHeroLeadHtml">
        A self-contained engineering and institutional guide to how electricity and gas are generated, transported, metered, traded, and settled across the Netherlands under the unified <strong>1 January 2026 <em>Energiewet</em></strong>. Explore the statutory split between <strong>100% public grid operators (<em>Netbeheerders</em>: TenneT, GTS &amp; 6 regional DSOs)</strong> and <strong>commercial market parties (~58 ACM-licensed <em>energieleveranciers</em>, <em>PV</em> balance responsible parties, and power producers)</strong>, alongside <strong>EDSN / MFFBAS</strong> (operating <em>C-AR</em> and 15-minute <em>Allocatie 2.0</em> across &gt;16.4M EANs) and audited market-share distributions.
      </p></details>
      <div class="hero-doc-strip mt-3" data-roving-group="hero-jumps">
        <button type="button" class="hero-doc-pill" data-roving-item tabindex="0" data-action="scroll-sec" data-target="sec-arch" data-i18n="saJumpChains">1. Value Chain &amp; Unbundling</button>
        <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="sec-edsn" data-i18n="saJumpEdsn">2. EDSN &amp; Allocatie 2.0</button>
        <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="sec-shares" data-i18n="saJumpShares">3. Market-Share Charts</button>
        <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-sec" data-target="sec-dir" data-i18n="saJumpDir">4. 24-Entity Directory</button>
      </div>
    </div>
  </header>

  <div id="market-standalone-root">
{market_body_html}
  </div>

  <footer class="card mt-4 text-xs text-muted text-center" style="padding:16px 20px;" data-i18n-html="saFootNoteHtml">
    Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull;
    <a href="../index.html">Open Full 10-Tab Interactive Atlas</a> &bull;
    <a href="powerup_drenthe.html">PowerUp Drenthe 2026 Hackathon</a> &bull;
    <a href="../docs/Dutch_Energy_Industry_and_Market_Structure.md">Read Markdown Monograph</a> &bull;
    <a href="../data/nl_energy_market_and_edsn.json">Download Audited JSON</a>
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

    html_out = base_dir / "pages" / "energy_market_nl.html"
    html_out.parent.mkdir(parents=True, exist_ok=True)
    html_out.write_text(readable_page(html_content, page_id="research.market"), encoding="utf-8", newline="\n")

    md_out = base_dir / "docs" / "Dutch_Energy_Industry_and_Market_Structure.md"
    md_out.write_text(build_markdown_monograph(), encoding="utf-8", newline="\n")

    json_out = base_dir / "data" / "nl_energy_market_and_edsn.json"
    json_out.write_text(
        json.dumps(get_market_api_payload(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    print(f"Successfully generated {html_out} ({html_out.stat().st_size:,} bytes)")
    print(f"Successfully generated {md_out} ({md_out.stat().st_size:,} bytes)")
    print(f"Successfully generated {json_out} ({json_out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_energy_market_page()
