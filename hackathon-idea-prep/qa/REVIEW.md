# Preparation guide verification

## Redesign check · 31 October 2026

- The interface was redesigned: three idea cards with each panel's rank, one accent colour per idea, labelled illustrations, visual panel votes, step cards, an input → output pipeline, a 30-hour bar, phase and role cards, and proof and limit checklists. Each idea's four at-a-glance chips restate existing content. Later the same day, the BuurtSynergie example was reworked to match measured Drenthe large-consumer timing: the profiles now peak at midday and the cost is the group's kW-max charge at a rate the user enters. The other ideas' copy, numbers and models are unchanged.
- A headless Chromium check suite driven through the DevTools protocol passed **244 checks** (61 at each of 1440, 768, 390 and 320 CSS-pixel widths) with zero console errors or uncaught exceptions. It covers:
  - four tabs and panels, one `h2` per panel and no inline styles;
  - no page overflow and no element past the viewport on any tab;
  - step-text width, which fixed the earlier one-word-per-line defect;
  - arrow, Home and End tab keys, and idea cards opening and focusing their tab;
  - fragment links, including a simple explanation and a reference, and browser back;
  - reference search, its empty state and clearing it;
  - the three worked examples: the synchronized counterexample, the 25% and 65% DON-Kompas selections and a station change;
  - the reworked BuurtSynergie charge: the kW-max rate field starts empty, shares sum to 100% with no euros until a rate is entered, and a test rate of 7.5 reconciles the allocated cents to the charge;
  - no remaining €500-bill or evening-window wording;
  - the export seam, and print opening and then restoring the collapsible blocks.
- The screenshots in this folder were retaken at 1440×1000 and 390×844 with exact device metrics. `desktop-cover.png` and `desktop-plan.png` are new.
- The seven model/evidence regression tests pass, including the new midday and rebound test, and so does the repository quality gate.
- Not repeated this time: the Playwright browser script in `../tests/browser-check.js` (Playwright is not installed in this environment), a real JSON file download, the written fallback without JavaScript, and the Python development server. They were last verified on 30 October 2026, before the redesign (below).

## Earlier check · 30 October 2026, before the redesign

- Chromium browser script: **75 checks passed**, zero JavaScript errors, at 1440, 768, 390 and 320 CSS-pixel widths.
- Reviewed desktop and phone screenshots, including the worked examples and reference cards. Fixed table-container overflow, wrapping of long source titles, section-link offsets, deep-tab navigation and chart sizing. Those screenshots were replaced on 31 October.
- Verified keyboard tabs, fragment links, browser back, reference search and its empty state, a real JSON download, model controls, station changes, requested-evidence export, print panel visibility and the written fallback without JavaScript.
- Six model/evidence regression tests pass: energy conservation and cap reporting, bill reconciliation, synchronized-peak counterexample, dependency and budget constraints, preference reversal, source-hash agreement, exact station-row preservation, separate panel votes and public-server routing.
- Both Node and Python development servers return the guide and required assets successfully. Build source remains inaccessible over HTTP.
- All runtime assets are local. Automated direct-file navigation was unavailable because the browser tool rejects the local-file protocol; browser checks used the local HTTP server. No direct-file browser result is claimed.

The screenshots are review evidence, not dependencies of the page. The Playwright script is in `../tests/browser-check.js`; open the guide in a Playwright CLI session and run it from that folder. The model/evidence suite is included in the repository's mandatory quality gate.
