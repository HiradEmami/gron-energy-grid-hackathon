# Third-Party & Open-Data Notices (`THIRD_PARTY_NOTICES.md`)

## 1. Runtime Software Dependencies

The canonical repository (`index.html`, `pages/start.html`, `pages/congestion_scale_dashboard.html`, `pages/grid_congestion_nl.html`, `pages/powerup_drenthe.html`, `pages/hackathon_winning_ideas.html`, `pages/energy_market_nl.html`, `pages/grid_congestion_3d.html`, `assets/enexis_congestion_map_inline_widget.html`, `src/*.py`, `scripts/*.mjs`, `scripts/*.py`, and `server.py`) operates **100% offline with zero external CDN requests**. Python (`>= 3.10`) and Node.js (`>= 20.0.0`) scripts use standard libraries plus one locally vendored MIT-licensed physics motion engine:

1. **Motion / Framer Motion (`framer-motion` `v14.6.0` — `framer-motion/dom`)**
   - *Bundled Artifact:* `assets/vendor/framer-motion.js` (compiled deterministically via `scripts/bundle_framer_motion.mjs` with `esbuild`, exposing `window.Motion` under `'self'` CSP with `0` `eval()` / `0` `new Function()`).
   - *Package:* <https://www.npmjs.com/package/framer-motion>
   - *License:* MIT License — Copyright (c) 2018 Framer B.V. (`motion-dom` & `motion-utils` MIT licensed).

---

## 2. Open-Data & Institutional Source Attributions

This research project curates, geocodes, and analyzes public-sector datasets published by Dutch governmental, statistical, regulatory, and grid-operator institutions:

1. **Enexis Netbeheer B.V.**
   - *Sources:* *Definitief Investeringsplan Net op land Elektriciteit en Gas 2026–2035* (`Bijlage 10.2–10.16`), Enexis Open Data Portal (*Liggingsgegevens elektriciteitsnet*, *Profiel station congestiemanagement*), and published *Congestieonderzoeken*.
   - *URL:* <https://www.enexis.nl/over-ons/open-data>
   - *Attribution:* Data transcribed and analyzed with attribution to Enexis Netbeheer B.V.

2. **Kadaster / Publieke Dienstverlening op de Kaart (PDOK) & Centraal Bureau voor de Statistiek (CBS)**
   - *Sources:* *CBS Gebiedsindelingen 2024 WFS* (`provincie_gegeneraliseerd`), *Basisregistratie Adressen en Gebouwen (BAG)*, *Nationaal Wegenbestand (NWB)*, *IBIS Bedrijventerreinen*, and *CBS StatLine* (`82538NED`, `83882NED`).
   - *URL:* <https://www.pdok.nl/> · <https://www.cbs.nl/>
   - *License:* Creative Commons Attribution 4.0 International (`CC-BY 4.0`) / Public Domain (`CC0 1.0`) under Dutch *Wet hergebruik van overheidsinformatie (Who)*.

3. **PBL Planbureau voor de Leefomgeving & TNO**
   - *Source:* *Manufacturing Industry Decarbonisation Data Exchange Network (MIDDEN)* industrial sector and plant decarbonization reports.
   - *URL:* <https://www.pbl.nl/middenweb>
   - *License:* Public research reports attributed to PBL & TNO.

4. **Nederlandse Emissieautoriteit (NEa) & Rijksdienst voor Ondernemend Nederland (RVO)**
   - *Sources:* EU-ETS Verified Emissions Registry, *Emissieregistratie* (PRTR), and *SDE++ Projecten in Beheer*.
   - *URL:* <https://www.emissieautoriteit.nl/> · <https://www.emissieregistratie.nl/> · <https://www.rvo.nl/>
   - *License:* Dutch Public Sector Open Data (*Who* / `CC0` / `CC-BY 4.0`).

5. **Autoriteit Consument & Markt (ACM), TenneT TSO B.V., N.V. RENDO, Netbeheer Nederland & PowerUp Drenthe**
   - *Sources:* ACM Code Decisions (`ACM/UIT/577139`, `618381`, `619367`, `626951`, `636594`, `652233`), TenneT Investment Plans, N.V. RENDO / *DON-regio* (*Drents Overijsselse Netversterking*) documentation, Netbeheer Nederland *Landelijke Capaciteitskaart*, GOPACS market publications, and PowerUp Drenthe *HackPack v0.8*.
   - *URL:* <https://www.acm.nl/> · <https://www.tennet.eu/> · <https://capaciteitskaart.netbeheernederland.nl/> · <https://www.powerup-drenthe.nl/deelnemers>
