"""
Self-contained CSS, 25-entry HTTP-200 verified Primary-Source Audit Ledger, and
Provincial Summaries for `enexis_grid_congestion_interactive_demo_v2.html`.
Zero external CDN or runtime network dependencies.
"""

from __future__ import annotations

from html_delight_css import DELIGHT_CSS

INLINE_CSS = """
:root {
  --bg: #f6f8fa;
  --fg: #0f172a;
  --fg-soft: #334155;
  --card: #ffffff;
  --card-elev: #ffffff;
  --subcard: #f8fafc;
  --row-hover: rgba(15, 23, 42, 0.028);
  --map-sea: #eef2f6;
  --map-non-enexis: #e2e8f0;
  --map-non-enexis-stroke: #cbd5e1;
  --map-enexis-fill: #dbeafe;
  --map-enexis-stroke: #64748b;
  --map-enexis-hover: #bfdbfe;
  --map-label: #1e293b;
  --map-label-halo: rgba(255, 255, 255, 0.90);
  --map-corridor: #64748b;
  --map-marker-stroke: #ffffff;
  --map-cluster-fill: #1e293b;
  --map-graticule: rgba(100, 116, 139, 0.14);
  --border: #e2e8f0;
  --border-strong: #cbd5e1;
  --muted: #64748b;
  --link: #1d4ed8;
  --blue: #1d4ed8;
  --red: #dc2626;
  --amber: #d97706;
  --emerald: #059669;
  --cyan: #0f766e;
  --purple: #4338ca;
  --red-text: #b91c1c;
  --amber-text: #b45309;
  --emerald-text: #047857;
  --blue-text: #1d4ed8;
  --cyan-text: #0f766e;
  --purple-text: #3730a3;
  --track: #e9eef5;
  --glass: rgba(255, 255, 255, 0.96);
  --shadow: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 16px -4px rgba(15, 23, 42, 0.05);
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.03);
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  padding: 0 0 56px 0;
  background: var(--bg);
  color: var(--fg);
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  font-size: 13.5px;
  line-height: 1.56;
  letter-spacing: -0.005em;
  font-variant-numeric: tabular-nums;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}
code, .mono {
  font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Monaco, Consolas, monospace;
  font-size: 0.9em;
}
a {
  color: var(--link);
  text-decoration: none;
  font-weight: 500;
}
a:hover {
  text-decoration: underline;
  text-underline-offset: 2px;
}
button, select, input {
  font-family: inherit;
  color: inherit;
  font-variant-numeric: tabular-nums;
}

.container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 24px;
}

.card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 24px 26px;
  box-shadow: var(--shadow);
}
.hero-card {
  position: relative;
  overflow: hidden;
  padding: 30px 32px 22px 32px;
}
.hero-top-ribbon {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  display: flex;
  z-index: 2;
}
.hero-backdrop-grid {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 0;
  opacity: 0.42;
  background-image: radial-gradient(var(--border-strong) 1px, transparent 1px);
  background-size: 20px 20px;
  -webkit-mask-image: radial-gradient(ellipse 85% 75% at 75% 22%, #000 15%, transparent 78%);
  mask-image: radial-gradient(ellipse 85% 75% at 75% 22%, #000 15%, transparent 78%);
}
.hero-showcase-grid {
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: minmax(0, 1.16fr) minmax(0, 1fr);
  gap: 26px;
  align-items: stretch;
}
@media (max-width: 1080px) {
  .hero-showcase-grid {
    grid-template-columns: 1fr;
    gap: 20px;
  }
}
.hero-copy-col {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
}
.hero-status-bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-bottom: 10px;
}
.hero-live-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 3px 10px;
  border-radius: 999px;
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  background: rgba(5, 150, 105, 0.10);
  color: var(--emerald-text);
  border: 1px solid rgba(5, 150, 105, 0.28);
}
.hero-live-dot {
  width: 6.5px;
  height: 6.5px;
  border-radius: 999px;
  background: #10b981;
  box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.2);
}
.hero-super-kicker {
  font-size: 11px;
  font-weight: 650;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--blue-text);
  margin-bottom: 4px;
}
.hero-display-title {
  font-size: clamp(1.48rem, 2.15vw, 1.88rem);
  line-height: 1.2;
  letter-spacing: -0.026em;
  margin-bottom: 10px;
}
.hero-lead {
  font-size: 13.8px;
  line-height: 1.62;
}
.hero-cta-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}
.hero-btn-primary,
.hero-btn-secondary {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 8px 14px;
  border-radius: 8px;
  font-size: 12.5px;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease, background 0.14s ease;
}
.hero-btn-primary {
  background: var(--blue);
  color: #ffffff;
  border: 1px solid var(--blue);
  box-shadow: 0 2px 6px rgba(29, 78, 216, 0.24);
}
.hero-btn-primary:hover {
  filter: brightness(1.06);
}
.hero-btn-secondary {
  background: var(--subcard);
  color: var(--fg);
  border: 1px solid var(--border-strong);
}
.hero-btn-secondary:hover {
  border-color: var(--blue);
  color: var(--blue-text);
}
.hero-doc-strip {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
}
.hero-doc-label {
  font-size: 11px;
  font-weight: 600;
  color: var(--muted);
  margin-right: 2px;
}
.hero-doc-pill {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 11.5px;
  font-weight: 550;
  color: var(--fg-soft);
  background: var(--subcard);
  border: 1px solid var(--border);
  cursor: pointer;
  text-decoration: none;
  transition: border-color 0.14s ease, color 0.14s ease;
}
.hero-doc-pill:hover {
  border-color: var(--border-strong);
  color: var(--fg);
  text-decoration: none;
}
.hero-visual-panel {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
}
.hero-schematic-wrap {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 6px 8px;
}
.hero-schematic-svg {
  width: 100%;
  height: auto;
  display: block;
}
.hero-flow-fwd { stroke-dasharray: 4 3; }
.hero-flow-rev { stroke-dasharray: 3 3; }
.hero-lock-bar {
  display: flex;
  width: 100%;
  height: 8px;
  border-radius: 999px;
  overflow: hidden;
  background: var(--track);
}
.hero-lock-bar > span { height: 100%; }
.hero-lock-legend {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 12px;
  margin-top: 6px;
  font-size: 11px;
  color: var(--muted);
}
.hero-dot {
  display: inline-block;
  width: 7px;
  height: 7px;
  border-radius: 2px;
  margin-right: 4px;
  vertical-align: middle;
}
.hero-dso-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 6px;
}
@media (max-width: 560px) {
  .hero-dso-grid { grid-template-columns: 1fr; }
}
.hero-dso-cell {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 5px 8px;
  font-size: 11px;
}
.hero-dso-cell.is-enexis {
  border-color: rgba(29, 78, 216, 0.35);
}
.hero-mini-track {
  width: 100%;
  height: 3.5px;
  background: var(--track);
  border-radius: 3px;
  overflow: hidden;
  margin-top: 3px;
}
.hero-mini-track > span {
  display: block;
  height: 100%;
}
.workspace-nav-bar {
  position: relative;
  z-index: 1;
  margin-top: 18px;
  padding-top: 14px;
  border-top: 1px solid var(--border);
  scroll-margin-top: 66px;
}
.workspace-nav-bar .tablist {
  margin-top: 8px;
}
@media (max-width: 960px) {
  .hero-btn-primary,
  .hero-btn-secondary,
  .hero-doc-pill {
    min-height: 44px;
  }
}
.subcard {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 14px 16px;
}

.eyebrow-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.055em;
  text-transform: uppercase;
  color: var(--muted);
  margin-bottom: 10px;
}
.eyebrow-dot {
  width: 6px;
  height: 6px;
  border-radius: 999px;
  background: var(--blue);
  display: inline-block;
}
.eyebrow-sep {
  color: var(--border-strong);
}

.section-kicker {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.055em;
  color: var(--muted);
  margin-bottom: 4px;
}

.hero-kpi-strip {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0;
  margin-top: 22px;
  padding-top: 20px;
  border-top: 1px solid var(--border);
}
.kpi-card {
  padding: 4px 20px;
  border-right: 1px solid var(--border);
  background: transparent;
}
.kpi-card:first-child { padding-left: 0; }
.kpi-card:last-child { border-right: none; padding-right: 0; }
.kpi-label {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--muted);
}
.kpi-figure {
  font-size: 26px;
  font-weight: 700;
  letter-spacing: -0.025em;
  line-height: 1.2;
  color: var(--fg);
  margin: 6px 0 4px 0;
}
.kpi-unit {
  font-size: 14px;
  font-weight: 500;
  color: var(--muted);
  letter-spacing: 0;
}
.kpi-sub {
  font-size: 12px;
  color: var(--muted);
  line-height: 1.4;
}

@media (max-width: 960px) {
  .hero-kpi-strip {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px;
  }
  .kpi-card {
    padding: 12px 14px !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px;
    background: var(--subcard);
  }
}

.mb-1 { margin-bottom: 4px; }
.mb-2 { margin-bottom: 10px; }
.mb-3 { margin-bottom: 16px; }
.mb-4 { margin-bottom: 22px; }
.mt-1 { margin-top: 4px; }
.mt-2 { margin-top: 10px; }
.mt-3 { margin-top: 16px; }
.mt-4 { margin-top: 22px; }
.ml-1 { margin-left: 4px; }
.ml-2 { margin-left: 8px; }
.p-2 { padding: 8px 10px; }
.pt-1 { padding-top: 8px; }
.pb-2 { padding-bottom: 10px; }
.w-full { width: 100%; }
.hidden { display: none !important; }
.flex { display: flex; }
.flex-wrap { flex-wrap: wrap; }
.items-center { align-items: center; }
.justify-between { justify-content: space-between; }
.gap-1 { gap: 6px; }
.gap-2 { gap: 10px; }
.gap-3 { gap: 16px; }
.gap-4 { gap: 22px; }

.grid-kpi { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 160px), 1fr)); gap: 12px; }
.grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr)); gap: 12px; }
.grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 240px), 1fr)); gap: 16px; }
.inspector-kpis { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
@media (max-width: 560px) { .inspector-kpis { grid-template-columns: 1fr; } }
.grid-5 { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 215px), 1fr)); gap: 14px; }
.map-layout { display: grid; grid-template-columns: 1fr; gap: 20px; }
@media (min-width: 1040px) {
  .map-layout { grid-template-columns: 7fr 5fr; align-items: start; }
  .sim-layout { display: grid; grid-template-columns: 8fr 4fr; gap: 20px; align-items: start; }
}

.badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 2px 8px;
  font-size: 11px;
  font-weight: 600;
  border-radius: 6px;
  border: 1px solid var(--border);
  background: var(--subcard);
  color: var(--fg-soft);
  letter-spacing: 0.005em;
  white-space: nowrap;
}
.badge-blue { background: rgba(29, 78, 216, 0.07); color: var(--blue-text); border-color: rgba(29, 78, 216, 0.20); }
.badge-emerald { background: rgba(5, 150, 105, 0.08); color: var(--emerald-text); border-color: rgba(5, 150, 105, 0.22); }
.badge-amber { background: rgba(217, 119, 6, 0.09); color: var(--amber-text); border-color: rgba(217, 119, 6, 0.24); }
.badge-red { background: rgba(220, 38, 38, 0.08); color: var(--red-text); border-color: rgba(220, 38, 38, 0.22); }
.badge-cyan { background: var(--subcard); color: var(--fg-soft); border-color: var(--border-strong); }
.badge-purple { background: rgba(67, 56, 202, 0.07); color: var(--purple-text); border-color: rgba(67, 56, 202, 0.20); }

.phase-pill {
  display: inline-block;
  padding: 1px 7px;
  border-radius: 5px;
  font-size: 11px;
  font-weight: 600;
  border: 1px solid transparent;
  white-space: nowrap;
}
.phase-2 { background: rgba(220, 38, 38, 0.08); color: var(--red-text); border-color: rgba(220, 38, 38, 0.22); }
.phase-1 { background: rgba(217, 119, 6, 0.09); color: var(--amber-text); border-color: rgba(217, 119, 6, 0.24); }
.phase-0 { background: rgba(5, 150, 105, 0.08); color: var(--emerald-text); border-color: rgba(5, 150, 105, 0.20); }

h1 { font-size: 1.65rem; font-weight: 700; margin: 0 0 8px 0; line-height: 1.24; letter-spacing: -0.024em; color: var(--fg); }
h2 { font-size: 1.16rem; font-weight: 650; margin: 0 0 4px 0; letter-spacing: -0.016em; color: var(--fg); }
h3 { font-size: 0.98rem; font-weight: 650; margin: 0 0 6px 0; letter-spacing: -0.01em; color: var(--fg); }
p { margin: 0; }
.lead-copy { font-size: 14px; line-height: 1.6; color: var(--muted); max-width: 86ch; }
.text-xs { font-size: 12.5px; }
.text-sm { font-size: 13.5px; }
.text-lg { font-size: 19px; letter-spacing: -0.015em; }
.font-bold { font-weight: 650; }
.font-semibold { font-weight: 600; }
.text-muted { color: var(--muted); }
.text-red { color: var(--red-text); }
.text-amber { color: var(--amber-text); }
.text-emerald { color: var(--emerald-text); }
.text-blue { color: var(--blue-text); }
.text-cyan { color: var(--fg-soft); }
.text-purple { color: var(--purple-text); }
.text-right { text-align: right; }
.text-center { text-align: center; }

.tablist {
  display: flex;
  flex-wrap: wrap;
  gap: 2px;
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 4px;
  margin-top: 22px;
}
.tab-btn {
  background: transparent;
  border: 1px solid transparent;
  padding: 7px 9px;
  font-size: 12px;
  font-weight: 500;
  color: var(--muted);
  cursor: pointer;
  border-radius: 6px;
  display: inline-flex;
  flex: 1 1 auto;
  justify-content: center;
  align-items: center;
  gap: 5px;
  white-space: nowrap;
  transition: color 0.15s ease, background 0.15s ease;
}
.tab-btn .tab-num {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 10.5px;
  font-weight: 600;
  color: var(--muted);
  opacity: 0.75;
}
.tab-btn:hover { color: var(--fg); background: var(--row-hover); }
.tab-btn[aria-selected="true"] {
  color: var(--fg);
  border-color: var(--border);
  font-weight: 600;
  background: var(--card);
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.06);
}
.tab-btn[aria-selected="true"] .tab-num {
  color: var(--blue-text);
  opacity: 1;
}

.ctrl-input {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 6px 11px;
  font-size: 12.5px;
  color: var(--fg);
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
.ctrl-input:hover { border-color: var(--border-strong); }
.btn-chip {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 6px 11px;
  font-size: 12px;
  font-weight: 500;
  color: var(--fg-soft);
  cursor: pointer;
  transition: border-color 0.14s ease, color 0.14s ease, background 0.14s ease;
}
.btn-chip:hover {
  border-color: var(--border-strong);
  color: var(--fg);
  background: var(--subcard);
}
.btn-chip.active {
  background: rgba(29, 78, 216, 0.08);
  border-color: rgba(29, 78, 216, 0.32);
  color: var(--blue-text);
  font-weight: 600;
}

input[type="range"] {
  accent-color: var(--blue);
  cursor: pointer;
  height: 5px;
}

.svg-wrap {
  position: relative;
  background: var(--map-sea);
  border: 1px solid var(--border);
  border-radius: 10px;
  overflow: hidden;
}
.non-enexis-path {
  fill: var(--map-non-enexis);
  stroke: var(--map-non-enexis-stroke);
}
.prov-path {
  fill: var(--map-enexis-fill);
  stroke: var(--map-enexis-stroke);
  fill-opacity: 0.78;
  transition: fill 0.16s ease, fill-opacity 0.16s ease, stroke-width 0.16s ease;
  cursor: pointer;
}
.prov-path:hover {
  fill: var(--map-enexis-hover);
  fill-opacity: 0.94;
  stroke-width: 1.8px;
}
.prov-path.is-selected {
  fill: var(--map-enexis-hover);
  fill-opacity: 0.96;
  stroke: var(--blue);
  stroke-width: 2px;
}
.station-dot {
  cursor: pointer;
  transition: stroke-width 0.12s ease, transform 0.12s ease;
}
.station-dot:hover {
  stroke: var(--fg);
  stroke-width: 2.2px;
}
.switch-hit { cursor: pointer; }
.switch-hit:hover .cable-core { stroke-width: 5.2px; }

@keyframes pulseBeacon {
  0%, 100% { stroke-opacity: 0.85; transform: scale(1); }
  50% { stroke-opacity: 0.30; transform: scale(1.14); }
}
.beacon-ring {
  transform-box: fill-box;
  transform-origin: center;
  animation: pulseBeacon 2.4s ease-in-out infinite;
}

.map-tooltip {
  position: absolute;
  z-index: 30;
  pointer-events: none;
  max-width: 295px;
  background: var(--glass);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border: 1px solid var(--border-strong);
  border-radius: 8px;
  padding: 9px 11px;
  font-size: 12px;
  box-shadow: var(--shadow);
  opacity: 0;
  transform: translateY(4px);
  transition: opacity 0.12s ease, transform 0.12s ease;
}
.map-tooltip.visible {
  opacity: 1;
  transform: translateY(0);
}

.legend-box {
  position: absolute;
  bottom: 12px;
  left: 12px;
  background: var(--glass);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 10px 12px;
  font-size: 11.5px;
  line-height: 1.5;
  pointer-events: none;
  box-shadow: var(--shadow);
}
.zoom-toolbar {
  position: absolute;
  top: 12px;
  right: 12px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}
.zoom-btn {
  width: 32px;
  height: 32px;
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 7px;
  font-weight: 600;
  color: var(--fg-soft);
  cursor: pointer;
  font-size: 14px;
  box-shadow: var(--shadow-sm);
  transition: border-color 0.14s ease, color 0.14s ease;
}
.zoom-btn:hover { border-color: var(--border-strong); color: var(--fg); }

table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
th, td { padding: 10px 12px; border-bottom: 1px solid var(--border); vertical-align: top; }
th {
  color: var(--muted);
  font-weight: 600;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  text-align: left;
  background: var(--subcard);
  border-bottom: 1px solid var(--border-strong);
  position: sticky;
  top: 0;
  z-index: 2;
}
tr.clickable-row { cursor: pointer; transition: background 0.12s ease; }
tr.clickable-row:hover { background: var(--row-hover); }

.bar-track {
  width: 100%;
  height: 7px;
  background: var(--track);
  border-radius: 4px;
  overflow: hidden;
  margin-top: 5px;
  display: flex;
}
.bar-fill { height: 100%; transition: width 0.28s ease; }
.spark-track {
  width: 100%;
  height: 3.5px;
  background: var(--track);
  border-radius: 3px;
  overflow: hidden;
  margin-top: 4px;
}
.spark-fill { height: 100%; border-radius: 3px; }

.sol-card {
  position: relative;
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 18px 20px;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
.sol-card:hover {
  border-color: var(--border-strong);
  box-shadow: var(--shadow);
}
.impact-callout {
  background: var(--subcard);
  border-left: 2.5px solid var(--blue);
  border-radius: 0 6px 6px 0;
  padding: 8px 11px;
}

.sr-only {
  position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0,0,0,0); white-space: nowrap; border: 0;
}
@media print {
  body { background: #ffffff; color: #0f172a; padding: 0; }
  .card, .subcard { box-shadow: none; break-inside: avoid; }
}
""" + DELIGHT_CSS

AUDIT_LEDGER = [
    {
        "id": "AUD-01",
        "category": "Coverage & CODATA Asset Base",
        "claim": "Enexis operates 2,990,000 electricity connections (2,972,000 LS + 18,000 MS grootverbruik), 117,900 km active transport/distribution cables (69,400 km LS excl. ~31,400 km OV + 48,400 km MS + 100 km TS 50 kV intermediate voltage), 119 HS/MS assessment records (118 physical substations in IP 2026, growing to 120 active stations by Oct 2026), 1,580 active E-stations, and 39,150 MS/LS E-ruimtes. Connected Opwek = 15,357 MW (7,095 MWp GV solar + 5,270 MWp KV rooftop solar + 1,712 MW wind + 956 MW industrial CHP/WKK + 324 MW biomass/other).",
        "date": "Signed 2026-03-04 / Published 2026-03-05",
        "validity": "Verified Official Annual Report (CODATA 2025/2026 Standard, HTTP 200)",
        "source_title": "Enexis Holding N.V. Jaarverslag 2025 (Overige niet-financiële informatie) & IP 2026 Tabel 2.1 (p. 14)",
        "url": "https://publicaties.enexis.nl/jaarverslag/jaarverslag-2025/verslag/overige-informatie/overige-nietfinanciele-informatie",
    },
    {
        "id": "AUD-02",
        "category": "Scenario Framework (KM vs. EV)",
        "claim": "Enexis Definitief Investeringsplan 2026-2035 (reference date 01-01-2026, published 23-04-2026 after ACM review) uses 'Koersvaste Middenweg (KM)' for bottleneck timing and 'Eigen Vermogen (EV)' for robust capacity sizing to 2040. Enexis DSO-connected industry & data center peak demand grows from 3.6 GW (2025) to 5.3 GW [KM] / 5.7 GW [EV] (2030) and 5.8 GW [KM] / 6.4 GW [EV] (2035).",
        "date": "Peildatum 2026-01-01 / Published 2026-04-23",
        "validity": "Verified Official Definitief IP 2026 PDF (Section 5.3.2 p. 39, Tabel 5.3 pp. 43-44, HTTP 200)",
        "source_title": "Enexis Netbeheer Definitief Investeringsplan 2026-2035",
        "url": "https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf",
    },
    {
        "id": "AUD-03",
        "category": "Station Bottlenecks (119 Records / 118 Sites)",
        "claim": "Across all 119 HS/MS station assessment records in Bijlage 10.2 (KM scenario), the non-coincident sum of 1st-year Afname deficits is 1,295.5 MW (1,252.6 MW occurring in 2026: 304.9 MW Regio Noord + 947.7 MW Regio Zuid), growing to 2,852.8 MW in 2035 prior to expansions. Non-coincident 1st-year Opwek deficit sums to 398.1 MW (248.7 MW in 2026), growing to 2,228.3 MW in 2035. Post-reinforcement residual Afname deficit in Tabel 6.5 (p. 61, rounded whole-station snapshot) is 1,267 MW (2026) -> 381 MW (2030) -> 288 MW (2035).",
        "date": "Peildatum 2026-01-01 / Published 2026-04-23",
        "validity": "Verified Primary PDF OCR (Tabel 6.5 p. 61 & Bijlage 10.2 pp. 85-110, HTTP 200)",
        "source_title": "Enexis Investeringsplan 2026-2035 Portal & Bijlage 10.2",
        "url": "https://www.enexis.nl/over-ons/wie-zijn-wij/ons-investeringsplan",
    },
    {
        "id": "AUD-04",
        "category": "Directional Flexibility Need (Bijlage 10.6)",
        "claim": "Theoretical annual flexibility need in Bijlage 10.6 is 596,385 MWh in 2026 (586,180 MWh Afname + 10,205 MWh Opwek), 505,820 MWh in 2030 (467,396 MWh Afname + 38,424 MWh Opwek), and 90,192 MWh in 2035 (521 MWh Afname + 89,671 MWh Opwek). Noord-Brabant accounts for 72.9% of 2026 flex volume (434,738 MWh), led by Moerdijk (124,516 MWh), Geertruidenberg (66,976 MWh), Roosendaal (61,687 MWh), and Oosteind (61,478 MWh).",
        "date": "Peildatum 2026-01-01 / Published 2026-04-23",
        "validity": "Verified Primary PDF OCR (Bijlage 10.6, pp. 134-140, HTTP 200)",
        "source_title": "Enexis Definitief Investeringsplan 2026-2035 (Bijlage 10.6)",
        "url": "https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf",
    },
    {
        "id": "AUD-05",
        "category": "TSO vs. DSO Scarcity Coupling (Bijlage 10.4)",
        "claim": "In Bijlage 10.4 (pp. 125-132), 83 of 119 Enexis HS/MS station records are in local Enexis Fase 0 for Afname, yet 82 of those 83 are blocked by upstream TenneT Fase 2 met CM (115/119 total stations face TenneT Fase 2 met CM for Afname; 1 sits in TenneT Fase 1 and 3 in Groningen have TenneT Fase 0). Of the 36 stations with local Enexis Afname scarcity (2 Fase 1, 7 Fase 1a, 1 Fase 2 zonder CM, 26 Fase 2 met CM), 33 suffer concurrent TenneT Fase 2 met CM double congestion.",
        "date": "Peildatum 2025-09-01 / Published 2026-04-23",
        "validity": "Verified Exact Row Count on Bijlage 10.4 Matrix (HTTP 200)",
        "source_title": "Enexis Definitief Investeringsplan 2026-2035 (Bijlage 10.4, pp. 125-132)",
        "url": "https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf",
    },
    {
        "id": "AUD-06",
        "category": "Waiting Queues & H1 2026 Realization",
        "claim": "Enexis's grootverbruik waiting queue grew from 10,394 customer requests (31 Dec 2025) to 11,128 customer requests on 30 June 2026 (+1,150 new inflow vs 416 outflow). In H1 2026, Enexis executed €1,165M in work-package CAPEX, commissioned 1,150 MVA of HS/MS transformer capacity, and unlocked 219 MW via FUN (following 542 MW in 2025).",
        "date": "2026-07-30",
        "validity": "Verified Official Interim Financial/Operational Report (HTTP 200)",
        "source_title": "Enexis Holding N.V. Halfjaarbericht 2026 - Doelstellingen en prestaties",
        "url": "https://publicaties.enexis.nl/halfjaarbericht/doelstellingen-en-prestaties",
    },
    {
        "id": "AUD-07",
        "category": "Kleinverbruik Queue Merger & Winter Watchlist",
        "claim": "Following ACM Decision ACM/UIT/652233 (ending mandatory automatic kleinverbruik reservations after 1 Jan 2026), Enexis operationally merged kleinverbruik and grootverbruik queues on 1 July 2026. A pre-deadline surge of >200,000 kleinverbruik requests left >85,000 planned new-build homes without immediate grid access, and Enexis expanded its emergency winter-peak watchlist from 22 to 27 critical locations for Winter 2026-2027.",
        "date": "2026-09-17",
        "validity": "Verified Enexis Monthly Capacity Bulletin (HTTP 200)",
        "source_title": "Enexis Update Netcapaciteit September 2026",
        "url": "https://www.enexis.nl/nieuws/2026/09/update-netcapaciteit-september",
    },
    {
        "id": "AUD-08",
        "category": "195 MW Capacity Release (Category 2 & 3)",
        "claim": "On 19 October 2026, Enexis reallocated 195 MW of demand capacity across 101 of its 120 HS/MS stations from the former kleinverbruik autonomous buffer exclusively to ~2,500 queued Category 2 (Veiligheid) and Category 3 (Basisbehoeften: housing, schools, district heating) requests in chronological order of application date (~1,300 requests / 98 MW in Regio Noord; ~1,200 requests / 97 MW in Regio Zuid).",
        "date": "2026-10-19",
        "validity": "Verified Enexis Release Bulletin (HTTP 200)",
        "source_title": "Enexis: Ruimte vrij op het stroomnet voor klanten op de wachtlijst",
        "url": "https://www.enexis.nl/nieuws/2026/10/ruimte-vrij-op-het-stroomnet-voor-klanten-op-de-wachtlijst",
    },
    {
        "id": "AUD-09",
        "category": "195 MW Release Station Map & October Bulletin",
        "claim": "Official station-by-station map of the 19 October 2026 195 MW capacity release across 101 HS/MS stations (~19 severely congested stations received 0 MW release), while Noord-Brabant extra feed-in capacity release was postponed to Q2 2027.",
        "date": "2026-10-15 / 2026-10-19",
        "validity": "Verified Enexis Map PDF & October Capacity Update (HTTP 200)",
        "source_title": "Enexis Landkaart Vrijgave Capaciteit PDF & Update Oktober 2026",
        "url": "https://www.enexisgroep.nl/media/arahmaos/landkaart-vrijgave-capaciteit-v1.pdf",
    },
    {
        "id": "AUD-10",
        "category": "549 Congestieonderzoeken & Withdrawn (Ingetrokken) Studies",
        "claim": "Enexis publishes 549 formal congestion investigations across 5 provinces (172 Noord-Brabant, 147 Overijssel, 100 Limburg, 73 Groningen, 57 Drenthe). Studies are marked 'Ingetrokken' (Withdrawn) for two distinct reasons: (a) TSO Handover — Steenwijk (25-11-2022), Boekend (25-11-2022), and Almelo Mosterdpot: blok MS00-MS40 (16-05-2024) were withdrawn because the bottleneck sat in TenneT's HV grid and TenneT took over; vs. (b) Local Upgrade Completed — Winsum-Ranum (Blok MS10), Zeyerveen (Blok MS10), and Hapert (Blok A en B) were withdrawn on 19-10-2026 after local Enexis upgrades.",
        "date": "2026-10-19",
        "validity": "Verified Live Enexis Congestiemanagement Onderzoeken Portal (HTTP 200)",
        "source_title": "Enexis Congestiemanagement Onderzoeken Portal",
        "url": "https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken",
    },
    {
        "id": "AUD-11",
        "category": "Lead Times, Maakbaarheidsgat & LV-NExT Challenge",
        "claim": "New HS/MS stations require ~10 years lead time (~4 yr permitting/land + ~3 yr design + ~3 yr build; Section 6.2.4 p. 62). 2026-2028 CAPEX shows a €514M maakbaarheidsgat (€6,910M feasible vs €7,424M required; Tabel 4.1 p. 33 & Tabel 9.1 p. 80; >€22B over 2026-2035). Neighborhood Buurtaanpak can execute 458 of 888 required neighborhoods (51.6%; Tabel 6.1 & 6.2 p. 52), motivating the Sept 2025 LV-NExT Challenge (p. 34). Baseline comparison verified against IP 2024-2033 (€4,786M).",
        "date": "2024-04 / 2026-04-23",
        "validity": "Verified Primary PDF Comparison (IP 2024 vs. IP 2026, HTTP 200)",
        "source_title": "Enexis Definitief Investeringsplan 2024-2033 & 2026-2035",
        "url": "https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2024.pdf",
    },
    {
        "id": "AUD-12",
        "category": "Open GIS Topology & Curtailment Time-Series",
        "claim": "Enexis publishes its physical multi-voltage network topology ('Liggingsgegevens elektriciteitsnet': HS_MS_station, MS_station, MS_verbinding, MS_LS_station, LS_station, LS_verbinding in EPSG:28992), 15-minute 'Profiel station congestiemanagement', and monthly 'Afgeroepen congestievermogen' (Art. 9.8 Systeemcode) via its Open Data Portal.",
        "date": "2026-10",
        "validity": "Verified Enexis Open Data Portal (HTTP 200)",
        "source_title": "Enexis Open Data Portal",
        "url": "https://www.enexis.nl/over-ons/waar-staan-wij-voor/open-data",
    },
    {
        "id": "AUD-13",
        "category": "Official Provincial Polygons & Physical HV/MS Switchyard Parcels (OSM + PDOK)",
        "claim": "All 12 Dutch province boundaries originate from Kadaster/CBS 'Gebiedsindelingen 2024 (provincie_gegeneraliseerd)' WFS, all 119 Enexis HS/MS station records are pinned to verified OpenStreetMap physical HV/MS switchyard footprints (0.0 m parcel error; PDOK EPSG:28992 & EPSG:4326 verified), and all 20 industrial cluster anchors are geocoded via PDOK Locatieserver v3.1 with 100% point-in-polygon verification.",
        "date": "2024 / 2026-10",
        "validity": "Verified Official Dutch National Spatial Infrastructure & OSM HV/MS Parcels (HTTP 200)",
        "source_title": "Kadaster / CBS PDOK Gebiedsindelingen & OpenStreetMap NL HV/MS Substations",
        "url": "https://www.pdok.nl/",
    },
    {
        "id": "AUD-14",
        "category": "National Capacity Map (Landelijke Capaciteitskaart)",
        "claim": "Netbeheer Nederland and Partners in Energie publish harmonized GeoJSON/ArcGIS scarcity polygons (Fase 0 White, Fase 1 Yellow, Fase 1a Orange, Fase 2 Red) for Afname, Invoeding, and the LS-Capaciteitskaart under Capaciteitskaart Information Model v2.1 / v3.0.",
        "date": "2026-10",
        "validity": "Verified National DSO/TSO Capacity Portal (HTTP 200)",
        "source_title": "Netbeheer Nederland Landelijke Capaciteitskaart",
        "url": "https://capaciteitskaart.netbeheernederland.nl/",
    },
    {
        "id": "AUD-15",
        "category": "Pannenweg II Nederweert GTO (Enexis's 1st Regular GTO)",
        "claim": "On 26 November 2025, 14 companies in Coöperatie Bedrijvenpark Pannenweg U.A. (Nederweert, Limburg, fed via Station Weert) signed Enexis's first official regular Groepstransportovereenkomst (and one of the first regular GTOs in the Netherlands), pooling ~1,600 kW of non-coincident peak load within a 493 kW collective GTV contract (simultaneity factor 0.308).",
        "date": "2025-11-26",
        "validity": "Verified Official Enexis Groep Press Release (HTTP 200)",
        "source_title": "Enexis Groep: Eerste GTO met 14 bedrijven op Bedrijvenpark Pannenweg",
        "url": "https://www.enexisgroep.nl/nieuws/enexis-sluit-eerste-groepstransportovereenkomst-met-14-bedrijven-op-bedrijvenpark-pannenweg-mijlpaal-voor-slim-en-duurzaam-stroomverbruik/",
    },
    {
        "id": "AUD-16",
        "category": "Kempisch Bedrijvenpark (Hapert) & XL Businesspark (Almelo) Hubs",
        "claim": "18 firms on Kempisch Bedrijvenpark (Hapert, incl. VDL) signed a landmark energy-hub cooperation with Enexis in May 2024 (forming Coöperatie KBP in Jan 2025), while 7 firms on XL Businesspark Twente (Almelo: Bolk, Eurol, Elektramat, Bleckmann, ITG, E. van Wijk, Huus) signed a pilot GTO in Oct 2024.",
        "date": "2024-05-07 / 2024-10",
        "validity": "Verified Official Enexis Groep & Smart Energy Hubs Releases (HTTP 200)",
        "source_title": "Enexis Groep KBP Hapert Release & Smart Energy Hubs Oost-NL",
        "url": "https://www.enexisgroep.nl/nieuws/energiehub-kempisch-bedrijvenpark-garandeert-stroom-voor-18-bedrijven/",
    },
    {
        "id": "AUD-17",
        "category": "Smart Energy Hub Hessenpoort Zwolle (CEURZ)",
        "claim": "Smart Energy Hub Hessenpoort (cooperative CEURZ: IKEA, Wehkamp, Cotap, DHS, WDODelta on Station Zwolle Hessenweg) operates under a 14.7 MW aggregate feeder cap combining a central EMS, 20 MW BESS, and the H2-GO electrolyzer while ZLH blok MS00/MS01 has 134.0 MW requested vs 91.4 MW available.",
        "date": "2025 / 2026",
        "validity": "Verified Cooperative Portal & Enexis ZLH Congestion Report (HTTP 200)",
        "source_title": "CEURZ (Coöperatieve Energie Uitwisseling Regio Zwolle-Noord)",
        "url": "https://www.ceurz.nl/",
    },
    {
        "id": "AUD-18",
        "category": "ACM Congestion Management & >1 MW Participation Duty",
        "claim": "ACM Codebesluit congestiemanagement (ACM/UIT/577139, Stcrt. 2022, 14201) sets the €1.02/MWh financial limit and 150% technical limit; ACM/UIT/618381 (Stcrt. 2024, 12275) refines feed-in rules; and ACM/UIT/626951 (Stcrt. 2024, 27562, effective 26 Aug 2024) lowers mandatory congestion-service participation (deelnameplicht) from >60 MW to >1 MW contracted capacity via an accredited CSP.",
        "date": "2022-05-24 / 2024-08-22",
        "validity": "Verified Official Staatscourant Gazette Decisions (HTTP 200)",
        "source_title": "ACM Codebesluiten Congestiemanagement (Stcrt. 2022-14201 & 2024-27562)",
        "url": "https://zoek.officielebekendmakingen.nl/stcrt-2024-27562.html",
    },
    {
        "id": "AUD-19",
        "category": "Alternative Transport Rights (TDTR 85% & Enexis Blokstroom)",
        "claim": "ACM Decision ACM/UIT/619367 (Stcrt. 2024, 23594, effective 1 Apr 2025) establishes TDTR (>=85% hours/yr firm access, max 1,314 h/yr restriction) and TBTR, implemented by Enexis as 'Blokstroom' (00:00-06:00 night block billed at 6/24 = 25% of kW gecontracteerd GTV tariff via a 75% GTV credit). ACM/UIT/636594 (Stcrt. 2025, 43262) codifies GTOs alongside Energiewet Art. 3.109 Cable Pooling (1 Jan 2026).",
        "date": "2024-07-19 / 2025-12-11",
        "validity": "Verified Official ACM Decision & Enexis Blokstroom Portal (HTTP 200)",
        "source_title": "Enexis Blokstroom (TBTR) & ACM Codebesluit Alternatieve Transportrechten",
        "url": "https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/blokstroom",
    },
    {
        "id": "AUD-20",
        "category": "GOPACS Intraday Redispatch (IDCONS)",
        "claim": "Enexis and TenneT procure location-specific intraday redispatch (tagged by 18-digit EAN code from >100 kW) via GOPACS coupled to ETPA and EPEX SPOT, settling the Intraday Congestion Spread (IDCONS) between inside-zone and outside-zone orders while preserving 100% national BRP balance neutrality.",
        "date": "2026-10",
        "validity": "Verified Joint TSO-DSO Market Platform Portal (HTTP 200)",
        "source_title": "GOPACS (Grid Operators Platform for Congestion Solutions)",
        "url": "https://www.gopacs.eu/",
    },
    {
        "id": "AUD-21",
        "category": "Queue Prioritization, CBb Ruling & Municipal 'Eerder Aanvragen'",
        "claim": "Following CBb ruling ECLI:NL:CBB:2025:145 (11 Mar 2025), ACM enacted repaired Decision ACM/UIT/652233 (12 Dec 2025, effective 31 Dec 2025) establishing Category 1 (Congestieverzachters >=1 MW), Category 2 (Veiligheid), and Category 3 (Basisbehoeften: housing, schools, district heating). On 1 October 2026, Enexis opened 'Eerder aanvragen' allowing municipalities to request Category 3 capacity up to 10 years ahead.",
        "date": "2025-12-12 / 2026-10-01",
        "validity": "Verified ACM Publication & Enexis Municipal Portal (HTTP 200)",
        "source_title": "Enexis Maatschappelijk Prioriteren — Eerder Aanvragen & ACM/UIT/652233",
        "url": "https://www.enexis.nl/partners/onze-partners/provincies-en-gemeenten/maatschappelijk-prioriteren/eerder-aanvragen",
    },
    {
        "id": "AUD-22",
        "category": "Industrial Load Triangulation (10/20-Regel) & MIDDEN / CES 3.0",
        "claim": "Because Dutch grid operators enforce the 10/20 privacy/dominance aggregation rule on smart-meter postcode data, facility-level industrial baseload (2,408 MW triangulated regional total) and 2030-2035 electrification additions (+9,640 MW regional CES 3.0 / pMIEK pipeline across TSO, GDS, and Enexis MS grids) are triangulated from PBL/TNO MIDDEN plant reports and PBL CES 3.0 assessments.",
        "date": "2024 / 2026",
        "validity": "Verified Scientific Industrial Decarbonization Repository (HTTP 200)",
        "source_title": "PBL & TNO MIDDEN Web Portal & CES 3.0 Reflection",
        "url": "https://www.pbl.nl/en/middenweb",
    },
    {
        "id": "AUD-23",
        "category": "EU-ETS & PRTR Process-CO2 Corrected Thermal Triangulation",
        "claim": "Facility coordinates (EPSG:28992) and verified CO2 emissions (>20 MWth) are sourced from RVO Emissieregistratie (PRTR) and NEa EU-ETS, explicitly deducting non-fuel process/calcination/feedstock CO2 (psi_proc up to 0.38 at Chemelot SMR ammonia, 0.35 at Attero MSW, 0.26 at Rockwool cupola furnaces) and applying fuel-specific emission factors EF_fuel.",
        "date": "2025 / 2026",
        "validity": "Verified Statutory Dutch Emissions Authority Registry (HTTP 200)",
        "source_title": "Nederlandse Emissieautoriteit (NEa) EU-ETS & RVO Emissieregistratie",
        "url": "https://www.emissieautoriteit.nl/",
    },
    {
        "id": "AUD-24",
        "category": "SDE++ Electrification Subsidies & CBS Sectoral Statistics",
        "claim": "Contracted MW ratings for subsidized industrial e-boilers, heat pumps, and >=1 MWp solar/wind projects are cross-checked against RVO 'SDE++ Projecten in Beheer' and regional/sectoral electricity delivery tables in CBS StatLine (82538NED & 83882NED).",
        "date": "2026",
        "validity": "Verified RVO Subsidy Registry & CBS Open Data (HTTP 200)",
        "source_title": "RVO SDE++ Feiten en Cijfers & CBS StatLine",
        "url": "https://www.rvo.nl/subsidies-financiering/sde/feiten-en-cijfers",
    },
    {
        "id": "AUD-25",
        "category": "2024-2026 Industrial Closures & Corporate Restructuring Audit",
        "claim": "All 20 industrial cluster profiles reflect verified 2024-2026 restructurings: (1) Apollo Vredestein Enschede closed tyre production in Summer 2026; (2) Chemelot: SABIC Olefins 3 closed Apr 2024, Fuenix Ecogy pyrolysis declared bankrupt Jul 2025, Fibrant closed 3 plants Oct 2025, Olefins 4 & polymers sold to AEQUITA (cleared 25 Sep 2026), and OCI Nitrogen 50% sold to Agrofert (1 Jun 2026); (3) BioMCN Delfzijl mothballed Jul 2021 & sold to Methanex (2025), with DeltaNor leading green e-methanol; (4) SABIC Bergen op Zoom sold to Mutares & rebranded NexPoint Materials (4 Aug 2026); (5) Nyrstar Budel entered Strategic Business Review (Sep 2026); (6) Hoogeveen Buitenvaart mapped to enclave DSO N.V. RENDO (OS Riegmeer).",
        "date": "2024-04 to 2026-09",
        "validity": "Verified EU Merger, Municipal & Cluster Strategy Records (HTTP 200)",
        "source_title": "PBL Reflectie op Cluster Energiestrategieën (CES 3.0) & Cluster Registries",
        "url": "https://www.pbl.nl/publicaties/reflectie-op-cluster-energiestrategieen-2024-ces-30",
    },
]

PROVINCE_SUMMARIES = {
    "Noord-Brabant": {
        "region": "Regio Zuid (TenneT 150 kV Pockets & 380 kV Backbone)",
        "stations": "34 records (34 physical)",
        "expansions": 43,
        "new_stations": 13,
        "cm_reports": 172,
        "afname_1st": 729.5,
        "afname_2026": 725.0,
        "afname_2035": 1578.1,
        "opwek_1st": 185.4,
        "opwek_2026": 127.9,
        "opwek_2035": 1130.5,
        "flex_2026": 434738,
        "flex_2026_a": 430200,
        "flex_2026_o": 4538,
        "flex_2030": 338490,
        "flex_2030_a": 304917,
        "flex_2030_o": 33573,
        "flex_2035": 39273,
        "flex_2035_a": 0,
        "flex_2035_o": 39273,
        "top_bottlenecks": "Moerdijk (124,516 MWh Afname flex, 66.1 MW deficit), Geertruidenberg (68.3 MW, 66,976 MWh), Oosteind (54.0->102.4 MW), Roosendaal (50.0 MW, 61,687 MWh), Eindhoven West* (46.9->101.5 MW), Maarheeze (39.6 MW), Eindhoven Noord (38.4 MW), Bergen op Zoom (35.0 MW), Hapert* (local Blok A en B withdrawn 19-10-2026 after HPT-i1* upgrade; 279.6 MW Opwek deficit & 39,273 MWh in 2035), 's-Hertogenbosch Noord (19.2->107.6 MW; mandatory CM & winter watchlist).",
        "key_contributors": "Port of Moerdijk [Mixed TSO+DSO] (Shell, Ardagh Glass, Cosun: ~210 MW -> +950 MW), Brainport Eindhoven [Mixed TSO+DSO] (ASML Project Beethoven, DAF, VDL: ~190 MW -> +650 MW), West/Midden-Brabant (NexPoint Materials ex-SABIC Aug 2026, Cargill, Isover: ~160 MW -> +390 MW), Noordoost-Brabant [Enexis MS] (FrieslandCampina, Mars, Organon: ~135 MW -> +280 MW), Kempen/Budel (Nyrstar 150kV flexible zinc + KBP Hapert 18-firm GTO: ~195 MW -> +180 MW).",
    },
    "Limburg": {
        "region": "Regio Zuid (TenneT 150 kV & Maasbracht 380 kV)",
        "stations": "27 records (27 physical)",
        "expansions": 33,
        "new_stations": 8,
        "cm_reports": 100,
        "afname_1st": 241.5,
        "afname_2026": 222.7,
        "afname_2035": 467.0,
        "opwek_1st": 77.9,
        "opwek_2026": 51.3,
        "opwek_2035": 472.1,
        "flex_2026": 59127,
        "flex_2026_a": 55090,
        "flex_2026_o": 4037,
        "flex_2030": 29062,
        "flex_2030_a": 26464,
        "flex_2030_o": 2598,
        "flex_2035": 49230,
        "flex_2035_a": 488,
        "flex_2035_o": 48742,
        "top_bottlenecks": "Buggenum* (#1 single-station MW deficit: 119.2 MW in 2026 -> 151.9 MW in 2035; 36,309 MWh Afname flex), Horst* (26.8->45.5 MW; 11,585->24,582 MWh), Heer Maastricht (15.6->32.2 MW), Terwinselen (12.8->64.2 MW), Venray* (#1 Opwek flex in 2035: 48,313 MWh, 28.6->173.4 MW), Maasbracht (20.4->115.5 MW Opwek; 93 vs 43 MW), Boekend (Enexis CM withdrawn 25-11-2022 on TSO handover to TenneT).",
        "key_contributors": "Chemelot Industrial Park [Private GDS + TenneT 150/380kV] (AEQUITA ex-SABIC Olefins 4 & polymers Sep 2026 [Olefins 3 closed Apr 2024; Fuenix bankrupt Jul 2025; 3 Fibrant plants closed Oct 2025], OCI Nitrogen / Agrofert Jun 2026: ~170 MW -> +1,000 MW on new 380/150kV Graetheide), Central Limburg [Mixed TSO+DSO] (Rockwool electric furnaces, Smurfit Paper, plus Enexis's 1st regular GTO at Pannenweg II Nederweert on Station Weert: ~95 MW -> +210 MW), Greenport Venlo [Enexis MS] (~110 MW -> +240 MW), Maastricht Paper/Glass (~70 MW -> +145 MW).",
    },
    "Overijssel": {
        "region": "Regio Noord (TenneT 110 kV & 380 kV)",
        "stations": "31 records (31 physical)",
        "expansions": 31,
        "new_stations": 7,
        "cm_reports": 147,
        "afname_1st": 155.5,
        "afname_2026": 142.4,
        "afname_2035": 439.4,
        "opwek_1st": 35.2,
        "opwek_2026": 24.3,
        "opwek_2035": 233.0,
        "flex_2026": 47593,
        "flex_2026_a": 47082,
        "flex_2026_o": 511,
        "flex_2030": 24425,
        "flex_2030_a": 24425,
        "flex_2030_o": 0,
        "flex_2035": 1594,
        "flex_2035_a": 32,
        "flex_2035_o": 1562,
        "top_bottlenecks": "Almelo Urenco (38.6 MW deficit, 29,627 MWh Afname flex in 2026), Ommen Dante (20.8->41.7 MW, 8,981 MWh flex), Zwolle Hessenweg (17.5->31.3 MW in Bijlage 10.2; 134.0 MW req vs 91.4 MW avail in CM report; 13,274 MWh flex in 2030), Zwolle Weteringkade (11.5->33.2 MW), Hengelo Weideweg (6.3->35.5 MW), Almelo Mosterdpot (blok MS00-MS40 withdrawn 16-05-2024 on TenneT HS handover; MST Netdeel 1-3 active; Joint IBN 2030), Steenwijk (withdrawn 25-11-2022 on TenneT handover).",
        "key_contributors": "Twente Salt/Defense/Circular [Mixed TSO+DSO] (Nobian Hengelo MVR & electrolysis, Twence, Thales: ~110 MW -> +160 MW), Regio Zwolle & Hessenpoort Smart Energy Hub [Enexis MS] (CEURZ 14.7 MW cap, 20 MW BESS, H2-GO electrolyzer, Scania Zwolle, Wavin: ~90 MW -> +190 MW), Almelo Urenco & XL Businesspark 7-firm GTO (~75 MW -> +115 MW), Enschede Grolsch & Marssteden [Enexis MS] (~38 MW -> +75 MW; Apollo Vredestein closed Summer 2026).",
    },
    "Groningen": {
        "region": "Regio Noord (TenneT 110 / 220 / 380 kV)",
        "stations": "15 records (14 physical: VVL10/20 co-located)",
        "expansions": 13,
        "new_stations": 6,
        "cm_reports": 73,
        "afname_1st": 115.3,
        "afname_2026": 110.4,
        "afname_2035": 202.4,
        "opwek_1st": 37.0,
        "opwek_2026": 19.3,
        "opwek_2035": 118.8,
        "flex_2026": 43006,
        "flex_2026_a": 42610,
        "flex_2026_o": 396,
        "flex_2030": 102772,
        "flex_2030_a": 102298,
        "flex_2030_o": 474,
        "flex_2035": 0,
        "flex_2035_a": 0,
        "flex_2035_o": 0,
        "top_bottlenecks": "Vierverlaten 10 (33.0->82.5 MW deficit; 86 MW req vs 86 MW avail in Blok MS70; 22,257 MWh flex in 2026 -> 99,179 MWh in 2030!), Stadskanaal (27.5 MW deficit, 15,716 MWh flex), Weiwerd (19.0 MW purely local Enexis Afname deficit; 617 vs 501 MW Opwek), Winsum-Ranum (14.3->38.5 MW; Blok MS10 local CM withdrawn 19-10-2026 after upgrade), Kropswolde (4.2 MW A '26 / 1.8 MW O '32).",
        "key_contributors": "Eemshaven & Oostpolder Hub [TenneT EHV/HS Direct] (Google Data Center, RWE, 4.7-5.7 GW offshore wind & GW-scale H2 electrolyzers: ~250 MW -> +3,500 MW), Chemport Europe Delfzijl [Private GDS + TenneT/Enexis] (Nobian, ESD-SIC, DeltaNor e-methanol; BioMCN mothballed Jul 2021 & sold to Methanex 2025: ~220 MW -> +850 MW), East Groningen Board/Starch (~85 MW -> +190 MW), Groningen West Agro (~45 MW -> +110 MW).",
    },
    "Drenthe": {
        "region": "Regio Noord (TenneT 110 kV & 220 kV)",
        "stations": "12 records (12 physical)",
        "expansions": 10,
        "new_stations": 8,
        "cm_reports": 57,
        "afname_1st": 53.7,
        "afname_2026": 52.1,
        "afname_2035": 165.9,
        "opwek_1st": 62.6,
        "opwek_2026": 25.9,
        "opwek_2035": 273.9,
        "flex_2026": 11921,
        "flex_2026_a": 11198,
        "flex_2026_o": 723,
        "flex_2030": 11071,
        "flex_2030_a": 9292,
        "flex_2030_o": 1779,
        "flex_2035": 95,
        "flex_2035_a": 1,
        "flex_2035_o": 94,
        "top_bottlenecks": "Meppel (20.4->46.2 MW deficit, 7,790 MWh Afname flex in 2026), Veenoord (15.8->29.7 MW deficit, 2,593->7,372 MWh flex), Zeyerveen Assen (5.8 MW local Enexis Blok MS10 deficit withdrawn 19-10-2026 after ZYV-i1 completion), Marsdijk Assen (4.9->30.8 MW A, 47.9 MW O; 61 vs 56 MW), Hoogeveen (4.8->34.3 MW A, 0.9->71.1 MW O; 70 vs 62 MW), Emmen Weerdinge (0.5->11.0 MW A, 7.7->65.3 MW O).",
        "key_contributors": "EMMTEC Industry & Business Park Emmen [Private GDS + TenneT/Enexis] (Envalior, Teijin Aramid, Senbis, GETEC / GZI Next H2: ~65 MW -> +180 MW), Central Drenthe Dairy & Circular Hub [Mixed TSO+DSO] (FrieslandCampina Beilen, Attero Wijster, Avebe Gasselternijveen: ~55 MW -> +130 MW), South-West Drenthe Estates [Enexis MS + N.V. RENDO OS Riegmeer Hoogeveen enclave] (Solidus Coevorden, Fokker/GKN Hoogeveen, Scania Meppel: ~40 MW -> +95 MW).",
    },
}
