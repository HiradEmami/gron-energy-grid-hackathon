# Accessibility Conformance Statement (`ACCESSIBILITY.md`)

The **Enexis Grid Congestion Interactive GIS & AC DistFlow Workbench** ([`index.html`](./index.html)) and all seven standalone applications in [`pages/`](./pages) are engineered and tested against **WCAG 2.2 Level AA** and **EN 301 549** technical requirements.

---

## Implemented Accessibility Controls

1. **Semantic Landmarks & WAI-ARIA Widget Patterns:**
   - Explicit `<html lang="en">`, descriptive document `<title>` dynamically synchronized with active context, and structured headings.
   - Accessible 10-tab navigation implementing `role="tablist"`, `role="tab"`, `aria-selected`, `aria-controls`, and `role="tabpanel"`.
   - Accessible dialogs (`role="dialog"`, `aria-modal="true"`) with deterministic 4-layer `Escape` dismissal and focus restoration.
   - Accessible diagnostic toggle (`role="switch"`, `aria-checked="true|false"`).

2. **Full Keyboard Operability & Roving Tabindex:**
   - Every interactive control — including all **119 SVG substation markers**, **20 industrial cluster markers**, **5 Enexis province polygons**, AC DistFlow ring switches, data tables, and export tools — is operable via keyboard alone (`Tab`, `Enter`, `Space`, and roving arrow keys).
   - Keyboard focus on GIS markers updates the live `WGS84` + `EPSG:28992` coordinate HUD identically to pointer hover.
   - Global power-user shortcuts (`/` or `Ctrl/Cmd+K` omnibox, `?` shortcut reference, `T` theme switcher) automatically yield when focus is inside `<input>`, `<select>`, `<textarea>`, or `contentEditable` elements.

3. **Motion Sensitivity (`WCAG 2.3.3` / `prefers-reduced-motion`):**
   - Respects `@media (prefers-reduced-motion: reduce)` across CSS transitions, SVG viewBox camera flights, KPI counter animations, and staggered reveal cascades.

4. **Visual Contrast, Non-Color Cues & Responsive Reflow:**
   - Curated Daylight and Dark studio themes (including high-contrast palettes) pair semantic colors with explicit text badges (`Fase 0`, `Fase 1`, `Fase 2 met CM`), numeric values, and distinct geometric markers (circles for substations vs. diamonds/squares for industrial clusters).
   - Embedded widget typography maintains a strict `>= 12px` minimum font-size floor.

---

## Automated Verification

Accessibility invariants are continuously enforced by [`tests/test_delight_and_motion.test.mjs`](./tests/test_delight_and_motion.test.mjs) and [`tests/test_adversarial_quality_gate.py`](./tests/test_adversarial_quality_gate.py) (`npm run quality:gate`).
