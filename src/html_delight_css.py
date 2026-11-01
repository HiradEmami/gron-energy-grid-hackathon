"""
Editorial Institutional Design System & 50-Item Motion/Delight CSS Layer (`D-01`..`D-50`)
for `enexis_grid_congestion_interactive_demo_v2.html`.
"""

from __future__ import annotations

DELIGHT_CSS = r"""
/* ==========================================================================
   D-48: THREE-LAYER DESIGN SYSTEM TOKENS (PRIMITIVE -> SEMANTIC -> COMPONENT)
   ========================================================================== */
:root {
  /* Layer 1: Motion, Spacing, Radius, Elevation & Z-Index Primitives */
  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-spring: cubic-bezier(0.22, 1.12, 0.36, 1);
  --ease-in-out-soft: cubic-bezier(0.4, 0, 0.2, 1);
  --dur-instant: 90ms;
  --dur-fast: 150ms;
  --dur-med: 250ms;
  --dur-slow: 400ms;

  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;

  --radius-xs: 6px;
  --radius-sm: 8px;
  --radius-md: 10px;
  --radius-lg: 14px;
  --radius-pill: 999px;

  --shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-sm: 0 2px 6px -1px rgba(15, 23, 42, 0.06), 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 8px 20px -6px rgba(15, 23, 42, 0.10), 0 2px 6px -2px rgba(15, 23, 42, 0.05);
  --shadow-lg: 0 18px 38px -10px rgba(15, 23, 42, 0.18), 0 4px 12px -4px rgba(15, 23, 42, 0.08);

  --z-base: 1;
  --z-sticky: 45;
  --z-popover: 70;
  --z-modal: 100;
  --z-toast: 110;

  /* Layer 2: Semantic Surface, Focus & Glider Aliases */
  --focus-ring: #1d4ed8;
  --focus-halo: rgba(29, 78, 216, 0.16);
  --selection-bg: rgba(29, 78, 216, 0.16);
  --selection-fg: #0f172a;
  --glider-bg: rgba(29, 78, 216, 0.085);
  --glider-border: rgba(29, 78, 216, 0.30);
  --tab-glider-bg: #ffffff;
  --tab-glider-border: #cbd5e1;
  --spotlight-color: rgba(29, 78, 216, 0.032);
  --kbd-bg: #f1f5f9;
  --kbd-border: #cbd5e1;

  /* Layer 3: Component Surface & Specular Highlight Tokens */
  --card-inset-sheen: inset 0 1px 0 rgba(255, 255, 255, 0.72);
  --slider-thumb-bg: #ffffff;
  --slider-thumb-border: #1d4ed8;
}

/* ==========================================================================
   D-31: 5 CURATED EDITORIAL DAYLIGHT & GRAPHITE DARK THEMES (ZERO NEON)
   ========================================================================== */
/* Theme 1 (Default): academic-light (Editorial Daylight) */
[data-theme="light"],
[data-studio-theme="academic-light"] {
  color-scheme: light;
}

/* Theme 2: solar-paper (Archival Warm Paper) */
[data-studio-theme="solar-paper"] {
  color-scheme: light;
  --bg: #f5f2eb;
  --fg: #1c1917;
  --fg-soft: #292524;
  --card: #fffdf9;
  --card-elev: #fffdf9;
  --subcard: #f7f4ed;
  --row-hover: rgba(28, 25, 23, 0.03);
  --map-sea: #e9eef0;
  --map-non-enexis: #ded9ce;
  --map-non-enexis-stroke: #c4bdb0;
  --map-enexis-fill: #d8e4f2;
  --map-enexis-stroke: #64748b;
  --map-enexis-hover: #c3d6ec;
  --map-label: #1c1917;
  --map-label-halo: rgba(255, 253, 249, 0.90);
  --map-corridor: #78716c;
  --map-marker-stroke: #fffdf9;
  --map-cluster-fill: #292524;
  --map-graticule: rgba(120, 113, 108, 0.14);
  --border: #e2dcd0;
  --border-strong: #c7bfb0;
  --muted: #57534e;
  --link: #1e40af;
  --blue: #1e40af;
  --blue-text: #1e40af;
  --red-text: #991b1b;
  --amber-text: #92400e;
  --emerald-text: #065f46;
  --purple-text: #3730a3;
  --track: #ebe5d8;
  --glass: rgba(255, 253, 249, 0.96);
  --tab-glider-bg: #fffdf9;
  --tab-glider-border: #c7bfb0;
  --kbd-bg: #efeae0;
  --kbd-border: #c7bfb0;
}

/* Theme 3: control-dark (Graphite Slate Dark — Calm Neutral Charcoal) */
[data-studio-theme="control-dark"] {
  color-scheme: dark;
  --bg: #111317;
  --fg: #f1f5f9;
  --fg-soft: #cbd5e1;
  --card: #181b21;
  --card-elev: #1e222a;
  --subcard: #14171c;
  --row-hover: rgba(255, 255, 255, 0.035);
  --map-sea: #13171e;
  --map-non-enexis: #1f2530;
  --map-non-enexis-stroke: #334155;
  --map-enexis-fill: #223249;
  --map-enexis-stroke: #64748b;
  --map-enexis-hover: #2b405d;
  --map-label: #f1f5f9;
  --map-label-halo: rgba(17, 19, 23, 0.88);
  --map-corridor: #64748b;
  --map-marker-stroke: #0f172a;
  --map-cluster-fill: #e2e8f0;
  --map-graticule: rgba(148, 163, 184, 0.11);
  --border: rgba(255, 255, 255, 0.09);
  --border-strong: rgba(255, 255, 255, 0.17);
  --muted: #94a3b8;
  --link: #60a5fa;
  --blue: #3b82f6;
  --red: #ef4444;
  --amber: #f59e0b;
  --emerald: #10b981;
  --red-text: #fca5a5;
  --amber-text: #fcd34d;
  --emerald-text: #6ee7b7;
  --blue-text: #93c5fd;
  --cyan-text: #cbd5e1;
  --purple-text: #c7d2fe;
  --track: rgba(255, 255, 255, 0.08);
  --glass: rgba(24, 27, 33, 0.95);
  --shadow: 0 2px 8px rgba(0, 0, 0, 0.28);
  --focus-ring: #60a5fa;
  --focus-halo: rgba(96, 165, 250, 0.22);
  --selection-bg: rgba(96, 165, 250, 0.26);
  --selection-fg: #ffffff;
  --glider-bg: rgba(96, 165, 250, 0.14);
  --glider-border: rgba(96, 165, 250, 0.34);
  --tab-glider-bg: #222731;
  --tab-glider-border: rgba(255, 255, 255, 0.15);
  --spotlight-color: rgba(96, 165, 250, 0.045);
  --kbd-bg: #20252e;
  --kbd-border: rgba(255, 255, 255, 0.18);
  --card-inset-sheen: inset 0 1px 0 rgba(255, 255, 255, 0.045);
  --slider-thumb-bg: #1e293b;
  --slider-thumb-border: #60a5fa;
}

/* Theme 4: nordic-slate (Architectural Navy-Slate) */
[data-studio-theme="nordic-slate"] {
  color-scheme: dark;
  --bg: #0f1621;
  --fg: #f1f5f9;
  --fg-soft: #cbd5e1;
  --card: #16202e;
  --card-elev: #1c293a;
  --subcard: #121b27;
  --row-hover: rgba(255, 255, 255, 0.035);
  --map-sea: #101824;
  --map-non-enexis: #1d2a3b;
  --map-non-enexis-stroke: #364961;
  --map-enexis-fill: #243b56;
  --map-enexis-stroke: #64748b;
  --map-enexis-hover: #2d496b;
  --map-label: #f1f5f9;
  --map-label-halo: rgba(15, 22, 33, 0.88);
  --map-corridor: #64748b;
  --map-marker-stroke: #0f172a;
  --map-cluster-fill: #e2e8f0;
  --map-graticule: rgba(148, 163, 184, 0.11);
  --border: rgba(148, 163, 184, 0.16);
  --border-strong: rgba(148, 163, 184, 0.28);
  --muted: #94a3b8;
  --link: #93c5fd;
  --blue: #3b82f6;
  --red-text: #fca5a5;
  --amber-text: #fcd34d;
  --emerald-text: #6ee7b7;
  --blue-text: #93c5fd;
  --cyan-text: #cbd5e1;
  --purple-text: #c7d2fe;
  --track: rgba(148, 163, 184, 0.12);
  --glass: rgba(22, 32, 46, 0.95);
  --shadow: 0 2px 8px rgba(0, 0, 0, 0.28);
  --focus-ring: #60a5fa;
  --focus-halo: rgba(96, 165, 250, 0.22);
  --selection-bg: rgba(96, 165, 250, 0.26);
  --selection-fg: #ffffff;
  --glider-bg: rgba(96, 165, 250, 0.14);
  --glider-border: rgba(96, 165, 250, 0.34);
  --tab-glider-bg: #1e2c3f;
  --tab-glider-border: rgba(148, 163, 184, 0.26);
  --spotlight-color: rgba(96, 165, 250, 0.05);
  --kbd-bg: #1c293a;
  --kbd-border: rgba(148, 163, 184, 0.26);
  --card-inset-sheen: inset 0 1px 0 rgba(255, 255, 255, 0.05);
  --slider-thumb-bg: #1c293a;
  --slider-thumb-border: #60a5fa;
}

/* Theme 5: midnight-oled (Pure Carbon Contrast) */
[data-studio-theme="midnight-oled"] {
  color-scheme: dark;
  --bg: #0a0b0e;
  --fg: #f8fafc;
  --fg-soft: #cbd5e1;
  --card: #12141a;
  --card-elev: #181b23;
  --subcard: #0e1015;
  --row-hover: rgba(255, 255, 255, 0.04);
  --map-sea: #0d1016;
  --map-non-enexis: #181d27;
  --map-non-enexis-stroke: #334155;
  --map-enexis-fill: #1e2d42;
  --map-enexis-stroke: #64748b;
  --map-enexis-hover: #273b57;
  --map-label: #f8fafc;
  --map-label-halo: rgba(10, 11, 14, 0.90);
  --map-corridor: #64748b;
  --map-marker-stroke: #0a0b0e;
  --map-cluster-fill: #f1f5f9;
  --map-graticule: rgba(148, 163, 184, 0.11);
  --border: rgba(255, 255, 255, 0.11);
  --border-strong: rgba(255, 255, 255, 0.22);
  --muted: #94a3b8;
  --link: #93c5fd;
  --blue: #3b82f6;
  --red-text: #fca5a5;
  --amber-text: #fde68a;
  --emerald-text: #6ee7b7;
  --blue-text: #93c5fd;
  --cyan-text: #cbd5e1;
  --purple-text: #c7d2fe;
  --track: rgba(255, 255, 255, 0.10);
  --glass: rgba(18, 20, 26, 0.96);
  --shadow: 0 2px 10px rgba(0, 0, 0, 0.40);
  --focus-ring: #60a5fa;
  --focus-halo: rgba(96, 165, 250, 0.24);
  --selection-bg: rgba(96, 165, 250, 0.28);
  --selection-fg: #ffffff;
  --glider-bg: rgba(96, 165, 250, 0.15);
  --glider-border: rgba(96, 165, 250, 0.38);
  --tab-glider-bg: #1a1e28;
  --tab-glider-border: rgba(255, 255, 255, 0.20);
  --spotlight-color: rgba(96, 165, 250, 0.05);
  --kbd-bg: #181c24;
  --kbd-border: rgba(255, 255, 255, 0.22);
  --card-inset-sheen: inset 0 1px 0 rgba(255, 255, 255, 0.055);
  --slider-thumb-bg: #181c24;
  --slider-thumb-border: #60a5fa;
}

/* ==========================================================================
   D-32, D-33, D-34, D-35, D-39: TYPOGRAPHY, SELECTION, SCROLLBARS & FOCUS
   ========================================================================== */
html {
  scroll-behavior: smooth;
  scroll-padding-top: 84px;
}

h1, h2, h3, .hud-h2 {
  text-wrap: balance;
}

p, li {
  text-wrap: pretty;
}

button,
a,
select,
summary,
input[type="range"],
[role="button"],
[role="switch"],
[role="tab"],
[role="radio"] {
  touch-action: manipulation;
}

button:disabled,
select:disabled,
input:disabled,
[aria-disabled="true"] {
  opacity: 0.45;
  cursor: not-allowed;
  pointer-events: none;
}

body, table, td, th, .kpi-card, .badge, .phase-pill, .mono, code, .tabular-nums {
  font-variant-numeric: tabular-nums lining-nums;
}

::selection {
  background: var(--selection-bg);
  color: var(--selection-fg);
}
::-moz-selection {
  background: var(--selection-bg);
  color: var(--selection-fg);
}

* {
  scrollbar-width: thin;
  scrollbar-color: var(--border-strong) transparent;
}
::-webkit-scrollbar { width: 7px; height: 7px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--border-strong); border-radius: 4px; }

.ellipsis-guard {
  display: inline-block;
  max-width: 100%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  vertical-align: bottom;
}

button:focus-visible,
select:focus-visible,
input:focus-visible,
textarea:focus-visible,
a:focus-visible,
[tabindex]:not([tabindex="-1"]):focus-visible,
.modal-panel button:focus-visible,
.modal-panel input:focus-visible,
.modal-panel [tabindex]:not([tabindex="-1"]):focus-visible {
  outline: 2px solid var(--focus-ring);
  outline-offset: 2px;
  box-shadow: 0 0 0 3px var(--focus-halo);
}

svg [tabindex]:not([tabindex="-1"]):focus-visible {
  outline: 2px solid var(--focus-ring);
  outline-offset: 3px;
}

/* ==========================================================================
   D-04: TOP VIEWPORT GPU SCROLL-PROGRESS RIBBON (SINGLE RESTRAINED ACCENT)
   ========================================================================== */
#scrollProgressBar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  z-index: 95;
  pointer-events: none;
  transform-origin: 0% 50%;
  transform: scaleX(0);
  background: var(--blue);
}

/* ==========================================================================
   TOP APPLICATION HEADER BAR, OMNIBOX SEARCH (D-11) & KBD KEYCAPS (D-12)
   ========================================================================== */
.topbar-shell {
  position: sticky;
  top: 0;
  z-index: var(--z-sticky, 45);
  background: var(--glass, var(--card));
  backdrop-filter: blur(14px) saturate(140%);
  -webkit-backdrop-filter: blur(14px) saturate(140%);
  border-bottom: 1px solid var(--border);
  box-shadow: var(--shadow-xs);
  margin-bottom: 24px;
}
.utility-bar {
  max-width: 1400px;
  margin: 0 auto;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 10px 24px;
}
.topbar-brand {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 13px;
  font-weight: 650;
  color: var(--fg);
  letter-spacing: -0.01em;
}
.topbar-mark {
  width: 22px;
  height: 22px;
  border-radius: 5px;
  background: var(--blue);
  color: #ffffff;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0;
}
.topbar-sub {
  font-weight: 400;
  color: var(--muted);
  font-size: 12px;
}

.omnibox-wrap {
  position: relative;
  flex: 1 1 210px;
  max-width: 300px;
}
.omnibox-input {
  width: 100%;
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 6px 46px 6px 30px;
  font-size: 12.5px;
  color: var(--fg);
  transition: border-color var(--dur-fast) var(--ease-out-expo), background var(--dur-fast) var(--ease-out-expo);
}
.omnibox-input:focus {
  background: var(--card);
  border-color: var(--focus-ring);
}
.omnibox-icon {
  position: absolute;
  left: 9px;
  top: 50%;
  transform: translateY(-50%);
  width: 14px;
  height: 14px;
  color: var(--muted);
  pointer-events: none;
}
.omnibox-kbd {
  position: absolute;
  right: 8px;
  top: 50%;
  transform: translateY(-50%);
  pointer-events: none;
  transition: opacity var(--dur-fast) var(--ease-out-expo);
}
.omnibox-input:focus ~ .omnibox-kbd {
  opacity: 0;
}
.omnibox-popover {
  position: absolute;
  top: calc(100% + 6px);
  left: 0;
  right: 0;
  z-index: 60;
  background: var(--card);
  border: 1px solid var(--border-strong);
  border-radius: 9px;
  box-shadow: 0 12px 28px -6px rgba(15, 23, 42, 0.14);
  max-height: 310px;
  overflow-y: auto;
  padding: 6px;
}
.omnibox-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  width: 100%;
  text-align: left;
  background: transparent;
  border: 1px solid transparent;
  border-radius: 6px;
  padding: 6px 8px;
  font-size: 12px;
  cursor: pointer;
}
.omnibox-item:hover,
.omnibox-item[aria-selected="true"] {
  background: var(--glider-bg);
  border-color: var(--glider-border);
}

kbd, .kbd-cap {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 19px;
  height: 18px;
  padding: 0 5px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 10.5px;
  font-weight: 600;
  line-height: 1;
  color: var(--muted);
  background: var(--kbd-bg);
  border: 1px solid var(--kbd-border);
  border-radius: 4px;
}

.utility-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 5px;
}
.lang-switch-group {
  display: inline-flex;
  align-items: center;
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 2px;
  gap: 2px;
}
.lang-btn {
  background: transparent;
  border: 1px solid transparent;
  border-radius: 5px;
  padding: 3.5px 6.5px;
  font-size: 11px;
  font-weight: 600;
  color: var(--muted);
  cursor: pointer;
  letter-spacing: 0.01em;
  line-height: 1.25;
  white-space: nowrap;
  transition: background var(--dur-fast) var(--ease-out-expo), color var(--dur-fast) var(--ease-out-expo), border-color var(--dur-fast) var(--ease-out-expo);
}
.lang-btn:hover {
  color: var(--fg);
  background: var(--row-hover);
}
.lang-btn.active,
.lang-btn[aria-pressed="true"] {
  background: var(--card);
  border-color: rgba(29, 78, 216, 0.30);
  color: var(--blue-text);
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.06);
}
@media (min-width: 961px) {
  .tab-btn {
    padding: 7px 6.5px;
    font-size: 11.6px;
    gap: 4px;
  }
}
.icon-svg {
  width: 13.5px;
  height: 13.5px;
  flex-shrink: 0;
  vertical-align: -2px;
  color: var(--muted);
}
.theme-split-group {
  display: inline-flex;
  align-items: stretch;
  border-radius: 7px;
}
.theme-split-group > .btn-chip:first-child {
  border-top-right-radius: 0;
  border-bottom-right-radius: 0;
}
.theme-split-group > .btn-chip:last-child {
  border-top-left-radius: 0;
  border-bottom-left-radius: 0;
  border-left: none;
  padding-left: 7px;
  padding-right: 7px;
}

/* ==========================================================================
   D-05: SHARED-LAYOUT SLIDING ACTIVE PILL (FLIP GLIDER)
   ========================================================================== */
[data-flip-group] {
  position: relative;
  isolation: isolate;
}
.flip-glider {
  position: absolute;
  top: 0;
  left: 0;
  z-index: 0;
  pointer-events: none;
  border-radius: 6px;
  background: var(--glider-bg);
  border: 1px solid var(--glider-border);
  opacity: 0;
}
[data-flip-group="main-tabs"] > .flip-glider {
  background: var(--tab-glider-bg);
  border: 1px solid var(--tab-glider-border);
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.06);
}
[data-flip-group] > button {
  position: relative;
  z-index: 1;
}
[data-flip-group].glider-ready > .tab-btn[aria-selected="true"],
[data-flip-group].glider-ready > .btn-chip.active {
  background: transparent;
  border-color: transparent;
  box-shadow: none;
}

/* Count pill inside tabs & filter chips (D-28) */
.count-pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0 5px;
  height: 17px;
  border-radius: 4px;
  font-size: 10.5px;
  font-weight: 600;
  background: var(--track);
  color: var(--muted);
}
.tab-btn[aria-selected="true"] .count-pill,
.btn-chip.active .count-pill {
  background: rgba(29, 78, 216, 0.09);
  color: var(--blue-text);
}

/* ==========================================================================
   D-08: SUBTLE ARCHITECTURAL SURFACE SHEEN (ZERO NEON GLOW)
   ========================================================================== */
[data-spotlight] {
  --mx: 50%;
  --my: 50%;
  --spot-alpha: 0;
  position: relative;
}
[data-spotlight]::after {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: inherit;
  pointer-events: none;
  opacity: var(--spot-alpha, 0);
  transition: opacity var(--dur-med) var(--ease-out-expo);
  background: radial-gradient(
    360px circle at var(--mx, 50%) var(--my, 50%),
    var(--spotlight-color),
    transparent 70%
  );
}
[data-spotlight]:hover {
  --spot-alpha: 1;
}
[data-tilt] {
  transition: transform var(--dur-med) var(--ease-out-expo), border-color var(--dur-fast) var(--ease-out-expo);
}

/* ==========================================================================
   D-09, D-22, D-25, D-26: SHAKE, COPIED MORPH, SYNC PULSE & DROPZONE
   ========================================================================== */
@keyframes microShake {
  0%, 100% { transform: translateX(0); }
  20% { transform: translateX(-5px); }
  40% { transform: translateX(5px); }
  60% { transform: translateX(-3px); }
  80% { transform: translateX(3px); }
}
.is-shaking {
  animation: microShake 0.32s var(--ease-in-out-soft);
}

.copy-chip {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 2px 7px;
  font-size: 11px;
  font-weight: 500;
  border-radius: 5px;
  background: var(--subcard);
  border: 1px solid var(--border);
  color: var(--muted);
  cursor: pointer;
  transition: border-color var(--dur-fast) var(--ease-out-expo), color var(--dur-fast) var(--ease-out-expo), background var(--dur-fast) var(--ease-out-expo);
}
.copy-chip:hover {
  border-color: var(--border-strong);
  color: var(--fg);
  background: var(--card);
}
.copy-chip.is-copied,
.btn-chip.is-copied {
  background: rgba(5, 150, 105, 0.10) !important;
  border-color: rgba(5, 150, 105, 0.35) !important;
  color: var(--emerald-text) !important;
}

@keyframes syncPulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.45; }
}
.sync-pulse-dot {
  display: inline-block;
  width: 7px;
  height: 7px;
  border-radius: 999px;
  background: var(--amber);
  animation: syncPulse 1.8s ease-in-out infinite;
}

.dropzone-box {
  border: 1.5px dashed var(--border-strong);
  border-radius: 9px;
  padding: 14px 16px;
  background: var(--subcard);
  text-align: center;
  cursor: pointer;
  transition: transform var(--dur-fast) var(--ease-spring), border-color var(--dur-fast) var(--ease-out-expo), background var(--dur-fast) var(--ease-out-expo);
}
.dropzone-box:hover,
.dropzone-box.drag-active {
  transform: scale(1.015);
  border-color: var(--focus-ring);
  background: var(--glider-bg);
}

/* ==========================================================================
   D-20: ZERO-DEAD-END EMPTY STATE CARD
   ========================================================================== */
.empty-state-card {
  padding: 32px 20px;
  text-align: center;
  background: var(--subcard);
  border: 1px dashed var(--border-strong);
  border-radius: 10px;
  margin: 12px 0;
}
.empty-state-card svg {
  width: 32px;
  height: 32px;
  color: var(--muted);
  margin-bottom: 8px;
}

/* ==========================================================================
   D-07, D-12, D-17, D-24: MODALS, BACKDROP & EXPORT STUDIO
   ========================================================================== */
.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 100;
  background: rgba(15, 23, 42, 0.42);
  backdrop-filter: blur(4px);
  -webkit-backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
}
.modal-panel {
  width: 100%;
  max-width: 760px;
  max-height: 88vh;
  overflow-y: auto;
  background: var(--card);
  border: 1px solid var(--border-strong);
  border-radius: 12px;
  padding: 22px 24px;
  box-shadow: 0 20px 44px -12px rgba(15, 23, 42, 0.24);
}
.theme-option-card {
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding: 12px 14px;
  border-radius: 8px;
  background: var(--subcard);
  border: 1px solid var(--border);
  text-align: left;
  cursor: pointer;
  transition: border-color var(--dur-fast) var(--ease-out-expo), background var(--dur-fast) var(--ease-out-expo);
}
.theme-option-card:hover {
  border-color: var(--border-strong);
  background: var(--card);
}
.theme-option-card[aria-checked="true"] {
  border-color: var(--focus-ring);
  box-shadow: 0 0 0 2px var(--focus-halo);
}
.code-preview-box {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 12px 14px;
  max-height: 270px;
  overflow: auto;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 11.5px;
  line-height: 1.5;
  white-space: pre;
  color: var(--fg-soft);
}

/* ==========================================================================
   D-21: CONTEXT-AWARE RICH TOAST NOTIFICATIONS
   ========================================================================== */
#toast-stack {
  position: fixed;
  bottom: 20px;
  right: 20px;
  z-index: 110;
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-width: min(380px, calc(100vw - 32px));
  pointer-events: none;
}
.toast-card {
  pointer-events: auto;
  display: flex;
  align-items: center;
  gap: 10px;
  background: var(--card);
  border: 1px solid var(--border-strong);
  border-radius: 9px;
  padding: 10px 13px;
  font-size: 12px;
  box-shadow: 0 10px 24px -6px rgba(15, 23, 42, 0.16);
  position: relative;
  overflow: hidden;
}
.toast-swatch {
  width: 8px;
  height: 8px;
  border-radius: 999px;
  flex-shrink: 0;
}
.toast-progress {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: var(--blue);
  transform-origin: 0% 50%;
}

/* ==========================================================================
   D-36, D-37, D-38, D-45: TELEMETRY HUD, DIAGNOSTICS, ASPECT LOCKS & RECOVERY
   ========================================================================== */
.coord-hud {
  position: absolute;
  bottom: 12px;
  right: 12px;
  background: var(--glass);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 5px 9px;
  font-size: 11px;
  color: var(--muted);
  pointer-events: none;
  box-shadow: var(--shadow-sm);
}

/* D-37 Diagnostic Modes */
html[data-diagnostic="luminance"] body {
  filter: grayscale(100%) contrast(1.08);
}
html[data-diagnostic="wireframe"] .card,
html[data-diagnostic="wireframe"] .subcard,
html[data-diagnostic="wireframe"] .kpi-card,
html[data-diagnostic="wireframe"] .sol-card {
  outline: 1px dashed var(--blue) !important;
  background-image: linear-gradient(rgba(29, 78, 216, 0.03) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(29, 78, 216, 0.03) 1px, transparent 1px) !important;
  background-size: 16px 16px !important;
}

/* D-38 Zero-CLS Aspect Ratio Locks */
#nl-map-svg { aspect-ratio: 620 / 720; }
#distflow-svg { aspect-ratio: 780 / 250; }
#distflow-voltage-svg { aspect-ratio: 780 / 112; }
.iec-cascade-svg { aspect-ratio: 980 / 96; }

/* D-45 Error Boundary Banner */
.error-boundary-banner {
  max-width: 1400px;
  margin: 0 auto 16px auto;
  background: rgba(220, 38, 38, 0.07);
  border: 1px solid rgba(220, 38, 38, 0.35);
  border-radius: 10px;
  padding: 12px 18px;
}

/* ==========================================================================
   D-42: CSS CONTAINER QUERIES FOR ADAPTIVE SUB-VIEWS
   ========================================================================== */
.inspector-cq-wrap {
  container-type: inline-size;
  container-name: inspector-pane;
}
.solutions-cq-wrap {
  container-type: inline-size;
  container-name: solutions-pane;
}
@container inspector-pane (max-width: 440px) {
  .inspector-cq-wrap .grid-2,
  .inspector-cq-wrap .grid-3 {
    grid-template-columns: 1fr;
  }
}
@container solutions-pane (min-width: 1120px) {
  .solutions-grid {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}

.solutions-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 350px), 1fr));
  gap: 16px;
}

/* Glossary of Abbreviations Editorial Styling */
.decoder-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10px;
}
@media (max-width: 960px) {
  .decoder-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 560px) {
  .decoder-grid {
    grid-template-columns: 1fr;
  }
}
.glossary-abbr-code {
  display: inline-flex;
  align-items: center;
  padding: 2px 7px;
  border-radius: 5px;
  background: var(--subcard);
  border: 1px solid var(--border-strong);
  color: var(--fg);
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: -0.01em;
}
tr.glossary-highlight > td {
  background: var(--glider-bg) !important;
  transition: background var(--dur-slow) var(--ease-out-expo);
}
.reg-cell-title {
  font-weight: 600;
  color: var(--fg);
  margin-bottom: 3px;
}
.reg-cell-def {
  font-size: 12px;
  line-height: 1.48;
  color: var(--fg-soft);
}
.badge-purple-soft {
  background: rgba(67, 56, 202, 0.08);
  color: var(--purple-text);
  border-color: rgba(67, 56, 202, 0.22);
}

/* ==========================================================================
   UI-UX-PRO-MAX SURFACE ELEVATION, CUSTOM SLIDERS & EDITORIAL CARDS
   ========================================================================== */
.card {
  box-shadow: var(--shadow-sm), var(--card-inset-sheen, none);
  transition: border-color var(--dur-fast) var(--ease-out-expo), box-shadow var(--dur-med) var(--ease-out-expo);
}
.subcard[data-spotlight],
.card-interactive {
  box-shadow: var(--shadow-xs), var(--card-inset-sheen, none);
  transition:
    border-color var(--dur-fast) var(--ease-out-expo),
    box-shadow var(--dur-med) var(--ease-out-expo),
    background var(--dur-fast) var(--ease-out-expo);
}
.subcard[data-spotlight]:hover,
.card-interactive:hover {
  border-color: var(--border-strong);
  box-shadow: var(--shadow-md), var(--card-inset-sheen, none);
}

/* Precision Custom Range Sliders (MCDA, Rollout Intensity, Allocatie 2.0) */
input[type="range"]:not(.sim-range) {
  -webkit-appearance: none;
  appearance: none;
  height: 26px;
  background: transparent;
  cursor: pointer;
  margin-top: 2px;
}
input[type="range"]:not(.sim-range)::-webkit-slider-runnable-track {
  height: 6px;
  border-radius: 999px;
  background: var(--track);
  border: 1px solid var(--border);
}
input[type="range"]:not(.sim-range)::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 16px;
  height: 16px;
  border-radius: 50%;
  background: var(--slider-thumb-bg, #ffffff);
  border: 2.2px solid var(--slider-thumb-border, var(--blue));
  box-shadow: 0 1px 4px rgba(15, 23, 42, 0.24);
  margin-top: -6px;
  transition: transform var(--dur-fast) var(--ease-spring), box-shadow var(--dur-fast) var(--ease-out-expo);
}
input[type="range"]:not(.sim-range):hover::-webkit-slider-thumb {
  transform: scale(1.15);
  box-shadow: 0 0 0 4px var(--focus-halo);
}
input[type="range"]:not(.sim-range):active::-webkit-slider-thumb {
  transform: scale(0.96);
}
input[type="range"]:not(.sim-range)::-moz-range-track {
  height: 6px;
  border-radius: 999px;
  background: var(--track);
  border: 1px solid var(--border);
}
input[type="range"]:not(.sim-range)::-moz-range-thumb {
  width: 15px;
  height: 15px;
  border-radius: 50%;
  background: var(--slider-thumb-bg, #ffffff);
  border: 2.2px solid var(--slider-thumb-border, var(--blue));
  box-shadow: 0 1px 4px rgba(15, 23, 42, 0.24);
  transition: transform var(--dur-fast) var(--ease-spring);
}

/* Sticky / Inline Section Jump Strip with Shared-Layout Glider */
.section-jump-strip {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 4px;
  padding: 5px 6px;
  margin-bottom: 16px;
  border-radius: var(--radius-md, 10px);
  background: var(--card);
  border: 1px solid var(--border);
  box-shadow: var(--shadow-xs);
}
.section-jump-btn {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 5px 10px;
  border-radius: 7px;
  border: 1px solid transparent;
  background: transparent;
  color: var(--muted);
  font-size: 11.5px;
  font-weight: 600;
  cursor: pointer;
  white-space: nowrap;
  transition: color var(--dur-fast) var(--ease-out-expo);
}
.section-jump-btn:hover {
  color: var(--fg);
}
.section-jump-btn.active {
  color: var(--blue-text);
  font-weight: 650;
}
.section-jump-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 17px;
  height: 17px;
  border-radius: 4px;
  font-size: 10px;
  font-weight: 700;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  background: var(--track);
  color: var(--muted);
}
.section-jump-btn.active .section-jump-num {
  background: rgba(37, 99, 235, 0.14);
  color: var(--blue-text);
}

/* Editorial KPI Stat Cards & Pro-vs-Con Split Panels */
.kpi-stat-card {
  position: relative;
  overflow: hidden;
  border-top: 2.5px solid var(--kpi-accent, var(--blue));
  background: var(--subcard);
  border-radius: var(--radius-md, 10px);
  padding: 12px 14px;
}
.pro-con-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px;
  margin: 8px 0;
}
@media (max-width: 640px) {
  .pro-con-grid {
    grid-template-columns: 1fr;
  }
}
.pro-con-box {
  border-radius: 8px;
  padding: 8px 10px;
  font-size: 11.6px;
  line-height: 1.45;
  border: 1px solid var(--border);
  background: var(--card);
}
.pro-con-box.is-pro {
  border-left: 2.5px solid var(--emerald, #10b981);
}
.pro-con-box.is-con {
  border-left: 2.5px solid var(--red, #ef4444);
}
.score-meter-track {
  width: 100%;
  height: 5px;
  border-radius: 999px;
  background: var(--track);
  overflow: hidden;
  margin: 6px 0 8px 0;
}
.score-meter-fill {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, var(--blue), #10b981);
  transform-origin: 0% 50%;
}

/* ==========================================================================
   D-41: STRICTLY SCOPED MOBILE ERGONOMICS (<= 960px / <= 768px)
   ========================================================================== */
.mobile-inspector-jump {
  display: none;
}
@media (max-width: 960px) {
  html, body {
    overflow-x: hidden;
    max-width: 100vw;
  }
  .container, .utility-bar {
    padding-left: 14px;
    padding-right: 14px;
  }
  .grid-2, .grid-3, .grid-5, .grid-kpi {
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 240px), 1fr));
  }
  .tablist {
    flex-wrap: nowrap;
    overflow-x: auto;
    scroll-snap-type: x proximity;
    -webkit-overflow-scrolling: touch;
    padding: 5px;
  }
  .tab-btn {
    flex: 0 0 auto;
    scroll-snap-align: start;
    min-height: 44px;
    padding: 10px 14px;
  }
  .btn-chip,
  .lang-btn,
  .ctrl-input,
  .zoom-btn,
  .copy-chip {
    min-height: 44px;
    min-width: 44px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }
  .omnibox-input {
    min-height: 44px;
    font-size: 14px;
  }
  .mobile-inspector-jump {
    display: inline-flex;
  }
  .cng-reg-layout {
    grid-template-columns: 1fr !important;
  }
}

@media (max-width: 768px) {
  .card, .hero-card {
    padding: 16px 14px;
  }
  .topbar-sub {
    display: none;
  }
  #nl-map-svg {
    height: auto !important;
    max-height: 430px;
  }
  .coord-hud {
    display: none;
  }
  .legend-box {
    position: static;
    margin-top: 8px;
    pointer-events: auto;
  }
  .modal-panel {
    padding: 16px 14px;
    max-height: 92vh;
  }
}

/* ==========================================================================
   D-40: CLEAN @media print STYLESHEET
   ========================================================================== */
@media print {
  #scrollProgressBar,
  .topbar-shell,
  .utility-bar,
  .zoom-toolbar,
  .coord-hud,
  #toast-stack,
  .modal-backdrop,
  .error-boundary-banner,
  .dropzone-box,
  .mobile-inspector-jump {
    display: none !important;
  }
  html, body {
    background: #ffffff !important;
    color: #0f172a !important;
    padding: 0 !important;
  }
  .card, .subcard, .kpi-card, .sol-card {
    background: #ffffff !important;
    color: #0f172a !important;
    border: 1px solid #cbd5e1 !important;
    box-shadow: none !important;
    break-inside: avoid;
  }
  div[style*="max-height"] {
    max-height: none !important;
    overflow: visible !important;
  }
  a { color: #1d4ed8 !important; text-decoration: underline !important; }
}

/* ==========================================================================
   WCAG 2.3.3 MANDATORY VESTIBULAR SAFETY GUARD (prefers-reduced-motion)
   ========================================================================== */
@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto !important;
  }
  *, *::before, *::after {
    animation-duration: 0.001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.001ms !important;
  }
  .beacon-ring, .sync-pulse-dot {
    animation: none !important;
  }
}
"""


def build_head_delight_tags(
    asset_prefix: str = "", default_theme: str = "academic-light"
) -> str:
    """Returns shared <head> cross-page theme/lang persistence bootstrap + local framer-motion UMD script tag."""
    return f"""
  <meta id="meta-color-scheme" name="color-scheme" content="light dark" />
  <link id="dyn-favicon" rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%231d4ed8'/%3E%3Ccircle cx='16' cy='16' r='9' fill='none' stroke='%23ffffff' stroke-width='2.8'/%3E%3Ccircle cx='16' cy='16' r='3.5' fill='%23ffffff'/%3E%3C/svg%3E" />
  <script>
    (function () {{
      var VALID_THEMES = {{
        'academic-light': 'light',
        'solar-paper': 'light',
        'control-dark': 'dark',
        'nordic-slate': 'dark',
        'midnight-oled': 'dark'
      }};
      var VALID_LANGS = {{ 'en-nl': true, 'nl': true, 'en': true }};

      function readWinNamePrefs() {{
        try {{
          var raw = typeof window !== 'undefined' && typeof window.name === 'string' ? window.name : '';
          if (!raw || raw.charAt(0) !== '{{') return {{}};
          var parsed = JSON.parse(raw);
          return (parsed && typeof parsed === 'object' && parsed.__enexis_prefs) ? parsed.__enexis_prefs : {{}};
        }} catch (_) {{
          return {{}};
        }}
      }}

      function writeWinNamePrefs(th, lg) {{
        try {{
          if (typeof window === 'undefined') return;
          var base = {{}};
          if (typeof window.name === 'string' && window.name.charAt(0) === '{{') {{
            try {{ base = JSON.parse(window.name) || {{}}; }} catch (_) {{ base = {{}}; }}
          }}
          var prev = (base.__enexis_prefs && typeof base.__enexis_prefs === 'object') ? base.__enexis_prefs : {{}};
          base.__enexis_prefs = {{
            theme: (th && VALID_THEMES[th]) ? th : (prev.theme || ''),
            lang: (lg && VALID_LANGS[lg]) ? lg : (prev.lang || '')
          }};
          window.name = JSON.stringify(base);
        }} catch (_) {{}}
      }}

      function decorateHref(rawHref, th, lg) {{
        if (!rawHref || typeof rawHref !== 'string') return rawHref;
        var trimmed = rawHref.trim();
        if (!trimmed || trimmed.charAt(0) === '#' || /^(?:https?:|mailto:|tel:|data:|blob:|javascript:)/i.test(trimmed)) {{
          return rawHref;
        }}
        var hashIdx = trimmed.indexOf('#');
        var hashPart = hashIdx >= 0 ? trimmed.slice(hashIdx) : '';
        var noHash = hashIdx >= 0 ? trimmed.slice(0, hashIdx) : trimmed;
        var qIdx = noHash.indexOf('?');
        var pathPart = qIdx >= 0 ? noHash.slice(0, qIdx) : noHash;
        var queryPart = qIdx >= 0 ? noHash.slice(qIdx + 1) : '';
        if (!/\\.html$/i.test(pathPart)) return rawHref;
        var sp = new URLSearchParams(queryPart);
        if (th && VALID_THEMES[th]) sp.set('theme', th);
        if (lg && VALID_LANGS[lg]) sp.set('lang', lg);
        var qs = sp.toString();
        return pathPart + (qs ? '?' + qs : '') + hashPart;
      }}

      function readPrefs(fbTheme, fbLang) {{
        var defTh = (fbTheme && VALID_THEMES[fbTheme]) ? fbTheme : '{default_theme}';
        var defLg = (fbLang && VALID_LANGS[fbLang]) ? fbLang : 'en-nl';
        var urlTh = null;
        var urlLg = null;
        try {{
          var sp = new URLSearchParams((typeof window !== 'undefined' && window.location && window.location.search) || '');
          var qt = sp.get('theme');
          var ql = sp.get('lang');
          if (qt && VALID_THEMES[qt]) urlTh = qt;
          if (ql && VALID_LANGS[ql]) urlLg = ql;
        }} catch (_) {{}}

        var wn = readWinNamePrefs();
        var wnTh = (wn.theme && VALID_THEMES[wn.theme]) ? wn.theme : null;
        var wnLg = (wn.lang && VALID_LANGS[wn.lang]) ? wn.lang : null;

        var lsTh = null;
        var lsLg = null;
        try {{
          if (typeof localStorage !== 'undefined') {{
            var st = localStorage.getItem('enexis_studio_theme');
            var sl = localStorage.getItem('enexis_lang_mode');
            if (st && VALID_THEMES[st]) lsTh = st;
            if (sl && VALID_LANGS[sl]) lsLg = sl;
          }}
        }} catch (_) {{}}

        // Priority: 1) URL query (?theme=) -> 2) window.name (same-tab cross-file://) -> 3) localStorage -> 4) page default
        var resolvedTh = urlTh || wnTh || lsTh || defTh;
        var resolvedLg = urlLg || wnLg || lsLg || defLg;
        return {{
          theme: resolvedTh,
          lang: resolvedLg,
          hasExplicitTheme: Boolean(urlTh || wnTh || lsTh),
          hasExplicitLang: Boolean(urlLg || wnLg || lsLg)
        }};
      }}

      function decorateAllInternalLinks(th, lg) {{
        try {{
          if (typeof document === 'undefined' || typeof document.querySelectorAll !== 'function') return;
          var links = document.querySelectorAll('a[href]');
          for (var i = 0; i < links.length; i++) {{
            var a = links[i];
            var cur = a.getAttribute('href');
            var next = decorateHref(cur, th, lg);
            if (next && next !== cur) a.setAttribute('href', next);
          }}
        }} catch (_) {{}}
      }}

      function syncPrefs(th, lg) {{
        try {{
          var root = typeof document !== 'undefined' ? document.documentElement : null;
          var curDomTh = root ? root.getAttribute('data-studio-theme') : '';
          var curDomLg = root ? root.getAttribute('data-lang-mode') : '';
          var finalTh = (th && VALID_THEMES[th]) ? th : ((curDomTh && VALID_THEMES[curDomTh]) ? curDomTh : '{default_theme}');
          var finalLg = (lg && VALID_LANGS[lg]) ? lg : ((curDomLg && VALID_LANGS[curDomLg]) ? curDomLg : 'en-nl');
          try {{
            if (typeof localStorage !== 'undefined') {{
              localStorage.setItem('enexis_studio_theme', finalTh);
              localStorage.setItem('enexis_lang_mode', finalLg);
            }}
          }} catch (_) {{}}
          writeWinNamePrefs(finalTh, finalLg);
          decorateAllInternalLinks(finalTh, finalLg);
        }} catch (_) {{}}
      }}

      try {{
        if (typeof window !== 'undefined') {{
          window.__enexisReadPrefs = readPrefs;
          window.__enexisDecorateHref = decorateHref;
          window.__enexisSyncPrefs = syncPrefs;
        }}
        var boot = readPrefs('{default_theme}', 'en-nl');
        var isLt = VALID_THEMES[boot.theme] === 'light';
        var root = document.documentElement;
        root.setAttribute('data-studio-theme', boot.theme);
        root.setAttribute('data-studio-mode', isLt ? 'light' : 'dark');
        if (isLt) root.setAttribute('data-theme', 'light');
        else root.removeAttribute('data-theme');
        root.setAttribute('data-lang-mode', boot.lang);
        root.setAttribute('lang', boot.lang === 'nl' ? 'nl' : 'en');
        var mcs = document.getElementById('meta-color-scheme');
        if (mcs) mcs.setAttribute('content', isLt ? 'light dark' : 'dark light');
        if (boot.hasExplicitTheme || boot.hasExplicitLang) {{
          syncPrefs(boot.theme, boot.lang);
        }}

        function syncAnchorBeforeNav(ev) {{
          try {{
            var t = ev && ev.target;
            var a = (t && typeof t.closest === 'function') ? t.closest('a[href]') : null;
            if (!a) return;
            var domTh = document.documentElement.getAttribute('data-studio-theme') || boot.theme;
            var domLg = document.documentElement.getAttribute('data-lang-mode') || boot.lang;
            syncPrefs(domTh, domLg);
            var raw = a.getAttribute('href');
            var updated = decorateHref(raw, domTh, domLg);
            if (updated && updated !== raw) a.setAttribute('href', updated);
          }} catch (_) {{}}
        }}

        if (typeof document !== 'undefined' && typeof document.addEventListener === 'function') {{
          document.addEventListener('pointerdown', syncAnchorBeforeNav, true);
          document.addEventListener('click', syncAnchorBeforeNav, true);
          document.addEventListener('auxclick', syncAnchorBeforeNav, true);
          document.addEventListener('DOMContentLoaded', function () {{
            var domTh = document.documentElement.getAttribute('data-studio-theme') || boot.theme;
            var domLg = document.documentElement.getAttribute('data-lang-mode') || boot.lang;
            decorateAllInternalLinks(domTh, domLg);
          }});
        }}

        if (typeof window !== 'undefined' && typeof window.addEventListener === 'function') {{
          window.addEventListener('pageshow', function () {{
            try {{
              var latest = readPrefs('{default_theme}', 'en-nl');
              var curTh = document.documentElement.getAttribute('data-studio-theme');
              var curLg = document.documentElement.getAttribute('data-lang-mode');
              if (latest.hasExplicitTheme && latest.theme !== curTh && window.AppDev && typeof window.AppDev.theme === 'function') {{
                window.AppDev.theme(latest.theme);
              }}
              if (latest.hasExplicitLang && latest.lang !== curLg && window.AppDev && typeof window.AppDev.lang === 'function') {{
                window.AppDev.lang(latest.lang);
              }}
            }} catch (_) {{}}
          }});
          window.addEventListener('storage', function (ev) {{
            try {{
              if (!ev) return;
              if (ev.key === 'enexis_studio_theme' && ev.newValue && VALID_THEMES[ev.newValue] && window.AppDev && typeof window.AppDev.theme === 'function') {{
                if (document.documentElement.getAttribute('data-studio-theme') !== ev.newValue) window.AppDev.theme(ev.newValue);
              }}
              if (ev.key === 'enexis_lang_mode' && ev.newValue && VALID_LANGS[ev.newValue] && window.AppDev && typeof window.AppDev.lang === 'function') {{
                if (document.documentElement.getAttribute('data-lang-mode') !== ev.newValue) window.AppDev.lang(ev.newValue);
              }}
            }} catch (_) {{}}
          }});
        }}
      }} catch (_) {{}}
    }})();
  </script>
  <script src="{asset_prefix}assets/vendor/framer-motion.js"></script>
"""


HEAD_DELIGHT_TAGS = build_head_delight_tags("")
HEAD_DELIGHT_TAGS_SUBPAGE = build_head_delight_tags("../")
HEAD_DELIGHT_TAGS_SUBPAGE_DARK = build_head_delight_tags("../", default_theme="control-dark")

UTILITY_BAR_HTML = r"""
  <!-- D-04: TOP VIEWPORT GPU SCROLL-PROGRESS RIBBON -->
  <div id="scrollProgressBar" aria-hidden="true"></div>

  <!-- CLEAN INSTITUTIONAL TOP APPLICATION BAR -->
  <div class="topbar-shell">
    <div class="utility-bar" role="region" aria-label="Workspace Command, Language, Theme & Export Controls">
      <a href="pages/start.html" class="topbar-brand" style="text-decoration:none; color:inherit;" title="Open Project Starting Page (pages/start.html)">
        <span class="topbar-mark" aria-hidden="true">EN</span>
        <span data-i18n="brandTitle">Enexis Grid Research</span>
        <span class="topbar-sub" data-i18n="brandSub">&bull; IP 2026&ndash;2035 Atlas</span>
      </a>

      <div class="omnibox-wrap">
        <svg class="omnibox-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
          <circle cx="8.5" cy="8.5" r="5.5"></circle>
          <line x1="13" y1="13" x2="17.5" y2="17.5"></line>
        </svg>
        <label for="global-quick-search" class="sr-only">Quick Search Across 119 Stations, 20 Clusters, 33 Solutions and 112 Glossary Terms</label>
        <input id="global-quick-search" type="text" class="omnibox-input" autocomplete="off"
               data-i18n-placeholder="omniPlaceholder"
               placeholder="Search stations, clusters, solutions, abbreviations..." />
        <span class="omnibox-kbd"><kbd>/</kbd></span>
        <div id="omnibox-popover" class="omnibox-popover hidden" role="listbox" aria-label="Instant Search Results"></div>
      </div>

      <div class="utility-actions">
        <div class="lang-switch-group" role="group" aria-label="Language and Terminology Mode">
          <button type="button" id="lang-btn-nl" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="nl" aria-pressed="false"
                  title="Volledig Nederlands — 100% Dutch interface, grid terms &amp; definitions (Shortcut: L)">NL</button>
          <button type="button" id="lang-btn-en" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="en" aria-pressed="false"
                  title="Full English — Pure international IEEE / ENTSO-E English without Dutch jargon (Shortcut: L)">EN</button>
          <button type="button" id="lang-btn-en-nl" class="lang-btn active" tabindex="0" data-action="set-lang-mode" data-lang="en-nl" aria-pressed="true"
                  title="English + Dutch Domain Terms Preserved — Professional English retaining authoritative Dutch grid &amp; statutory terminology (Shortcut: L)">EN+NL</button>
        </div>

        <button type="button" id="glossary-quick-btn" class="btn-chip" data-action="open-glossary"
                title="Open Abbreviations &amp; Domain Glossary (Shortcut: G)">
          <svg class="icon-svg" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
            <path d="M4 4.5h5a2 2 0 0 1 2 2v10a1.5 1.5 0 0 0-1.5-1.5H4v-10.5zm12 0h-5a2 2 0 0 0-2 2v10a1.5 1.5 0 0 1 1.5-1.5H16v-10.5z"></path>
          </svg>
          <span class="ml-1" data-i18n="btnGlossary">Glossary</span>
        </button>

        <button type="button" id="market-quick-btn" class="btn-chip" data-action="open-market"
                title="Open Dutch Energy Industry, EDSN &amp; Market Shares (Shortcut: M)">
          <svg class="icon-svg" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
            <circle cx="10" cy="10" r="7"></circle>
            <path d="M10 3v7l4.8 4.8" stroke-linecap="round" stroke-linejoin="round"></path>
          </svg>
          <span class="ml-1" data-i18n="btnMarket">NL Market</span>
        </button>

        <button type="button" id="congestion-quick-btn" class="btn-chip" data-action="open-congestion"
                title="Open Network Congestion Economics, International Benchmarks &amp; Top-5 Solutions (Shortcut: C)">
          <svg class="icon-svg" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
            <path d="M11 2.5L4.5 11h5l-1 6.5L15.5 9h-5l.5-6.5z" stroke-linejoin="round"></path>
          </svg>
          <span class="ml-1" data-i18n="btnCongestion">Congestion &amp; Top 5</span>
        </button>

        <a href="pages/congestion_scale_dashboard.html" id="scale-bento-quick-link" class="btn-chip" style="text-decoration:none;"
           title="Open Standalone Congestion Cost &amp; Scale Bento Dashboard (€10B–€40B/yr &amp; 75.98 GW)">
          <span class="ml-1">Cost &amp; Scale Bento &nearr;</span>
        </a>

        <a href="pages/powerup_drenthe.html" id="powerup-quick-link" class="btn-chip" style="text-decoration:none;"
           title="Open PowerUp Drenthe 2026 Netcongestie Hackathon: 5-Track Coverage Matrix &amp; Live DON-Regio Beslismodel">
          <span class="ml-1">PowerUp Drenthe &apos;26 &nearr;</span>
        </a>

        <a href="pages/hackathon_winning_ideas.html" id="winning-ideas-quick-link" class="btn-chip" style="text-decoration:none;"
           title="Open PowerUp Drenthe 2026 Winning Hackathon Ideas Lab: 10 High-Win-Probability Blueprints &amp; Jury Simulator">
          <span class="ml-1">Winning Ideas Lab &nearr;</span>
        </a>

        <a href="hackathon-idea-prep.html" id="hackathon-prep-quick-link" class="btn-chip" style="text-decoration:none;"
           title="Open the PowerUp Drenthe 2026 hackathon preparation guide: BuurtSynergie, DON-Kompas, MaatregelPaspoort and references">
          <span class="ml-1">Hackathon Prep &nearr;</span>
        </a>

        <a href="hackathon-solution-draft/index.html" id="solution-drafts-quick-link" class="btn-chip" style="text-decoration:none;"
           title="Open the three runnable solution drafts with their presentations (English, Nederlands, فارسی, Español)">
          <span class="ml-1">Solution Drafts &nearr;</span>
        </a>

        <button type="button" id="surprise-me-btn" class="btn-chip" data-action="surprise-me"
                title="Inspect a random unvisited station, cluster, or solution (Shortcut: R)">
          <svg class="icon-svg" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
            <rect x="3.5" y="3.5" width="13" height="13" rx="2.5"></rect>
            <circle cx="7.5" cy="7.5" r="1.1" fill="currentColor"></circle>
            <circle cx="10" cy="10" r="1.1" fill="currentColor"></circle>
            <circle cx="12.5" cy="12.5" r="1.1" fill="currentColor"></circle>
          </svg>
          <span class="ml-1" data-i18n="btnRandom">Random</span>
        </button>

        <button type="button" id="export-studio-btn" class="btn-chip" data-action="open-export-studio"
                title="Export or import data in JSON, CSV, Markdown, CSS Tokens, SVG &amp; HTML (Shortcut: E)">
          <span id="export-sync-pulse" class="sync-pulse-dot hidden" aria-hidden="true"></span>
          <svg class="icon-svg" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
            <path d="M10 3.5v8.5m0 0l-3-3m3 3l3-3M4 14.5v1.8h12v-1.8"></path>
          </svg>
          <span class="ml-1" data-i18n="btnExport">Export</span>
        </button>

        <button type="button" id="diagnostic-switch-btn" class="btn-chip" role="switch" aria-checked="false"
                data-action="toggle-diagnostic"
                title="Toggle contrast grayscale / layout grid inspection (Shortcut: D)">
          Inspect: Off
        </button>

        <div class="theme-split-group">
          <button type="button" id="theme-toggle-btn" class="btn-chip" data-action="theme-cycle"
                  aria-label="Cycle Studio Color Theme or Hold 420ms for Theme Picker"
                  title="Click to cycle themes • Hold 420ms for Theme Gallery (Shortcut: T)">
            <span class="ellipsis-guard" style="max-width:124px;">Editorial Daylight</span>
          </button>
          <button type="button" id="theme-picker-trigger" class="btn-chip" data-action="open-theme-picker"
                  aria-label="Open Studio Theme Visual Picker" title="Choose Appearance Theme">
            &#9662;
          </button>
        </div>

        <button type="button" id="shortcuts-btn" class="btn-chip" data-action="open-shortcuts"
                aria-label="Open Keyboard Shortcuts Cheat-Sheet" title="Keyboard Shortcuts (Shortcut: ?)">
          <kbd>?</kbd>
        </button>
      </div>
    </div>
  </div>

  <!-- D-45: GRACEFUL ERROR-BOUNDARY RECOVERY BANNER -->
  <div id="error-boundary-banner" class="error-boundary-banner hidden" role="alert">
    <div class="flex flex-wrap items-center justify-between gap-2">
      <div>
        <div class="font-bold text-red text-sm">Workspace Fault Isolated (Data Integrity Intact)</div>
        <div id="error-boundary-msg" class="text-xs text-muted mt-1">An unexpected UI error was caught safely.</div>
      </div>
      <div class="flex flex-wrap gap-2">
        <button type="button" class="btn-chip active" data-action="recover-workspace">Recover Workspace</button>
        <button type="button" class="btn-chip" data-action="copy-diagnostic">Copy Diagnostic JSON</button>
        <button type="button" class="btn-chip" data-action="download-diagnostic">Download Diagnostic</button>
      </div>
    </div>
  </div>
"""

STUDIO_MODALS_HTML = r"""
<!-- D-21: CONTEXT-AWARE RICH TOAST NOTIFICATION STACK -->
<div id="toast-stack" role="status" aria-live="polite" aria-atomic="true"></div>

<!-- D-12: KEYBOARD SHORTCUT CHEAT-SHEET MODAL -->
<div id="shortcut-modal" class="modal-backdrop hidden" aria-hidden="true">
  <div class="modal-panel" role="dialog" aria-modal="true" aria-labelledby="shortcut-modal-title">
    <div class="flex items-center justify-between mb-3 pb-2" style="border-bottom:1px solid var(--border);">
      <div>
        <h2 id="shortcut-modal-title" data-i18n="scModalTitle">Keyboard Shortcuts &amp; Navigation</h2>
        <p class="text-xs text-muted" data-i18n-html="scModalSubHtml">Single-key shortcuts never intercept browser modifiers (<code>Ctrl+R</code>, <code>Ctrl+F</code>) or active text fields. Press <kbd>L</kbd> to cycle language modes.</p>
      </div>
      <button type="button" class="btn-chip" data-action="close-modal" data-modal="shortcut-modal" aria-label="Close Shortcuts Modal" data-i18n="btnClose">&times; Close</button>
    </div>

    <div class="grid-2 text-xs">
      <div class="subcard">
        <div class="font-bold mb-2">Navigation &amp; Discovery</div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Focus Global Search</span><span><kbd>/</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Switch Sections (01–10)</span><span><kbd>1</kbd> &ndash; <kbd>9</kbd>, <kbd>0</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Abbreviations Glossary</span><span><kbd>G</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>NL Energy Market &amp; EDSN</span><span><kbd>M</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Congestion Economics &amp; Top 5</span><span><kbd>C</kbd> or <kbd>0</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Language (NL / EN / EN+NL)</span><span><kbd>L</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Step Tabs / Chips / Rows</span><span><kbd>&larr;</kbd> <kbd>&rarr;</kbd> <kbd>&uarr;</kbd> <kbd>&darr;</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0;"><span>Random Unvisited Entity</span><span><kbd>R</kbd></span></div>
      </div>

      <div class="subcard">
        <div class="font-bold mb-2">Map, Appearance &amp; Export</div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Zoom In / Out / Reset NL</span><span><kbd>+</kbd> / <kbd>-</kbd> / <kbd>Z</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Appearance Themes</span><span><kbd>T</kbd> (or hold 420ms)</span></div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Open Export &amp; Import Studio</span><span><kbd>E</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0;"><span>Toggle Contrast / Grid Check</span><span><kbd>D</kbd></span></div>
      </div>

      <div class="subcard">
        <div class="font-bold mb-2">Modifier-Click Power Copy</div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Copy Summary</span><span><kbd>Click</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Copy Markdown Citation / Row</span><span><kbd>Shift</kbd>+<kbd>Click</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0;"><span>Copy Structured JSON Record</span><span><kbd>Alt</kbd>+<kbd>Click</kbd></span></div>
      </div>

      <div class="subcard">
        <div class="font-bold mb-2">Escape Stack &amp; Console API</div>
        <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Popover &rarr; Modal &rarr; Input &rarr; Filters</span><span><kbd>Esc</kbd></span></div>
        <div class="flex justify-between" style="padding:5px 0;"><span>DevTools CLI</span><span><code>window.EnexisDev.help()</code></span></div>
      </div>
    </div>
  </div>
</div>

<!-- D-17 & D-31: CURATED 5-THEME APPEARANCE PICKER -->
<div id="theme-picker-modal" class="modal-backdrop hidden" aria-hidden="true">
  <div class="modal-panel" style="max-width:620px;" role="dialog" aria-modal="true" aria-labelledby="theme-modal-title">
    <div class="flex items-center justify-between mb-3 pb-2" style="border-bottom:1px solid var(--border);">
      <div>
        <h2 id="theme-modal-title" data-i18n="thModalTitle">Appearance Theme</h2>
        <p class="text-xs text-muted" data-i18n="thModalSub">Persisted locally and synchronized with browser color-scheme preferences.</p>
      </div>
      <button type="button" class="btn-chip" data-action="close-modal" data-modal="theme-picker-modal" aria-label="Close Theme Picker" data-i18n="btnClose">&times; Close</button>
    </div>

    <div class="grid-2" role="radiogroup" aria-label="Select Studio Theme" data-roving-group="themes">
      <button type="button" role="radio" aria-checked="true" tabindex="0" class="theme-option-card"
              data-action="pick-studio-theme" data-theme-option="academic-light">
        <div class="flex items-center justify-between w-full">
          <strong class="text-sm">Editorial Daylight</strong>
          <span class="badge badge-blue">Default</span>
        </div>
        <div class="flex gap-1"><span style="width:18px;height:12px;border-radius:3px;background:#f6f8fa;border:1px solid #cbd5e1;"></span><span style="width:18px;height:12px;border-radius:3px;background:#ffffff;border:1px solid #cbd5e1;"></span><span style="width:18px;height:12px;border-radius:3px;background:#1d4ed8;"></span><span style="width:18px;height:12px;border-radius:3px;background:#0f172a;"></span></div>
        <span class="text-xs text-muted">Clean white &amp; slate institutional report surface.</span>
      </button>

      <button type="button" role="radio" aria-checked="false" tabindex="-1" class="theme-option-card"
              data-action="pick-studio-theme" data-theme-option="solar-paper">
        <div class="flex items-center justify-between w-full">
          <strong class="text-sm">Archival Warm Paper</strong>
          <span class="badge">Warm Light</span>
        </div>
        <div class="flex gap-1"><span style="width:18px;height:12px;border-radius:3px;background:#f5f2eb;border:1px solid #c7bfb0;"></span><span style="width:18px;height:12px;border-radius:3px;background:#fffdf9;border:1px solid #c7bfb0;"></span><span style="width:18px;height:12px;border-radius:3px;background:#1e40af;"></span><span style="width:18px;height:12px;border-radius:3px;background:#1c1917;"></span></div>
        <span class="text-xs text-muted">Low-glare warm ivory paper for extended reading.</span>
      </button>

      <button type="button" role="radio" aria-checked="false" tabindex="-1" class="theme-option-card"
              data-action="pick-studio-theme" data-theme-option="control-dark">
        <div class="flex items-center justify-between w-full">
          <strong class="text-sm">Graphite Slate</strong>
          <span class="badge">Neutral Dark</span>
        </div>
        <div class="flex gap-1"><span style="width:18px;height:12px;border-radius:3px;background:#111317;border:1px solid #475569;"></span><span style="width:18px;height:12px;border-radius:3px;background:#181b21;border:1px solid #475569;"></span><span style="width:18px;height:12px;border-radius:3px;background:#3b82f6;"></span><span style="width:18px;height:12px;border-radius:3px;background:#f1f5f9;"></span></div>
        <span class="text-xs text-muted">Calm neutral charcoal surface without glare.</span>
      </button>

      <button type="button" role="radio" aria-checked="false" tabindex="-1" class="theme-option-card"
              data-action="pick-studio-theme" data-theme-option="nordic-slate">
        <div class="flex items-center justify-between w-full">
          <strong class="text-sm">Architectural Navy</strong>
          <span class="badge">Slate Dark</span>
        </div>
        <div class="flex gap-1"><span style="width:18px;height:12px;border-radius:3px;background:#0f1621;border:1px solid #475569;"></span><span style="width:18px;height:12px;border-radius:3px;background:#16202e;border:1px solid #475569;"></span><span style="width:18px;height:12px;border-radius:3px;background:#60a5fa;"></span><span style="width:18px;height:12px;border-radius:3px;background:#e2e8f0;"></span></div>
        <span class="text-xs text-muted">Deep muted slate tailored for technical schematics.</span>
      </button>

      <button type="button" role="radio" aria-checked="false" tabindex="-1" class="theme-option-card"
              data-action="pick-studio-theme" data-theme-option="midnight-oled">
        <div class="flex items-center justify-between w-full">
          <strong class="text-sm">Carbon Contrast</strong>
          <span class="badge">High Contrast</span>
        </div>
        <div class="flex gap-1"><span style="width:18px;height:12px;border-radius:3px;background:#0a0b0e;border:1px solid #475569;"></span><span style="width:18px;height:12px;border-radius:3px;background:#12141a;border:1px solid #475569;"></span><span style="width:18px;height:12px;border-radius:3px;background:#60a5fa;"></span><span style="width:18px;height:12px;border-radius:3px;background:#f8fafc;"></span></div>
        <span class="text-xs text-muted">Deep carbon dark theme for high-contrast displays.</span>
      </button>
    </div>
  </div>
</div>

<!-- D-24 & D-26: MULTI-FORMAT LIVE EXPORT & SCENARIO IMPORT STUDIO -->
<div id="export-studio-modal" class="modal-backdrop hidden" aria-hidden="true">
  <div class="modal-panel" role="dialog" aria-modal="true" aria-labelledby="export-modal-title">
    <div class="flex flex-wrap items-center justify-between gap-2 mb-3 pb-2" style="border-bottom:1px solid var(--border);">
      <div>
        <h2 id="export-modal-title" data-i18n="expModalTitle">Data Export &amp; Scenario Import</h2>
        <p class="text-xs text-muted" data-i18n="expModalSub">Offline export across JSON, RFC-4180 CSV, Markdown, CSS/W3C Tokens, SVG &amp; Standalone HTML.</p>
      </div>
      <button type="button" class="btn-chip" data-action="close-modal" data-modal="export-studio-modal" aria-label="Close Export Studio" data-i18n="btnClose">&times; Close</button>
    </div>

    <div class="flex flex-wrap items-center justify-between gap-2 mb-2">
      <div class="flex flex-wrap gap-1" data-flip-group="export-formats" role="group" aria-label="Select Export Format">
        <button type="button" class="btn-chip active" tabindex="0" id="expfmt-json" data-action="set-export-fmt" data-fmt="json">JSON</button>
        <button type="button" class="btn-chip" tabindex="-1" id="expfmt-csv" data-action="set-export-fmt" data-fmt="csv">CSV</button>
        <button type="button" class="btn-chip" tabindex="-1" id="expfmt-md" data-action="set-export-fmt" data-fmt="md">Markdown</button>
        <button type="button" class="btn-chip" tabindex="-1" id="expfmt-css" data-action="set-export-fmt" data-fmt="css">CSS Tokens</button>
        <button type="button" class="btn-chip" tabindex="-1" id="expfmt-svg" data-action="set-export-fmt" data-fmt="svg">SVG</button>
        <button type="button" class="btn-chip" tabindex="-1" id="expfmt-html" data-action="set-export-fmt" data-fmt="html">HTML Report</button>
      </div>

      <div class="flex items-center gap-2">
        <label for="export-scope-select" class="sr-only">Export Scope</label>
        <select id="export-scope-select" class="ctrl-input">
          <option value="active" data-i18n="optExpActive">Scope: Active Filtered Selection</option>
          <option value="all" data-i18n="optExpAll">Scope: Full 119-Station Dataset</option>
        </select>
      </div>
    </div>

    <div class="flex flex-wrap items-center justify-between gap-2 mb-2 text-xs">
      <span id="export-byte-badge" class="badge mono">enexis_v2_export_active.json</span>
      <div class="flex gap-2">
        <button type="button" class="btn-chip" data-action="copy-export-preview" data-i18n="btnCopyCode">Copy Code</button>
        <button type="button" class="btn-chip active" data-action="download-export-preview" data-i18n="btnDownloadFile">Download File</button>
      </div>
    </div>

    <pre id="export-code-preview" class="code-preview-box mb-3" tabindex="0" aria-label="Live Export Code Preview"></pre>

    <!-- D-26: DRAG-AND-DROP SCENARIO / STATION FILTER DROPZONE -->
    <div id="scenario-dropzone" class="dropzone-box" role="button" tabindex="0" data-action="trigger-file-input"
         aria-label="Drop a .json scenario bundle or .csv station filter list (max 2 MB), or click to browse">
      <input id="scenario-file-input" type="file" accept=".json,.csv" class="hidden" />
      <div class="text-xs font-semibold" data-i18n-html="dropTitleHtml">Drop a Scenario <code>.json</code> or Station Filter <code>.csv</code> here, or click to browse</div>
      <div class="text-xs text-muted mt-1" data-i18n-html="dropSubHtml">Validated client-side (&le; 2.0 MB, non-destructive with 1-click Undo; primary datasets remain immutable).</div>
    </div>
  </div>
</div>
"""
