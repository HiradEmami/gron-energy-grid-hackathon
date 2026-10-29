# Privacy & Data Protection Statement (`PRIVACY.md`)

## 1. Zero Telemetry, Zero Cookies & Offline Operation

- [`index.html`](./index.html), all six standalone applications in [`pages/`](./pages), and [`assets/enexis_congestion_map_inline_widget.html`](./assets/enexis_congestion_map_inline_widget.html) execute 100% locally in the user's browser.
- **Zero analytics, tracking pixels, cookies, fingerprinting scripts, or outbound network requests** are performed at runtime.
- Scenario files imported via drag-and-drop (`.json` / `.csv`) are parsed exclusively in browser memory and are never transmitted over the network.

---

## 2. Browser Local Storage Inventory

Only two non-identifying UI preference keys are persisted in `window.localStorage` when available:

| Key | Purpose | Stored Value | Retention |
| :--- | :--- | :--- | :--- |
| `enexis_studio_theme` | Remembers the user's selected color theme across page reloads | Enum string (`editorial-daylight`, `nordic-slate`, `midnight-oled`, `high-contrast`, etc.) | Until cleared by user or browser |
| `enexis_lang_mode` | Remembers the user's selected language mode across page reloads | Enum string (`en-nl`, `nl`, `en`) | Until cleared by user or browser |

Diagnostic bundles exported via `window.EnexisDev.diagnostic()` explicitly scrub environment paths and user-identifiable strings (`pii_scrubbed: true`).

---

## 3. Public-Sector Open Data & `10/20-regel` Confidentiality

- All datasets in [`data/`](./data) derive exclusively from publicly published Dutch institutional records (**Enexis Netbeheer**, **Kadaster / PDOK**, **CBS**, **TenneT**, **ACM**, **PBL / TNO MIDDEN**, **NEa EU-ETS**, and **RVO**).
- No personal data (GDPR Art. 4(1)) or smart-meter household data is stored or processed in this repository.
- Industrial cluster load estimates in [`data/enexis_grootverbruikers_industrial_clusters.csv`](./data/enexis_grootverbruikers_industrial_clusters.csv) respect Dutch CBS/DSO `10/20-regel` connection confidentiality by reporting multi-source public-domain triangulated cluster ranges rather than private utility billing records.
