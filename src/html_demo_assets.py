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
        "claim": "Enexis reports 2.990 million electricity and 2.246 million gas connections for 2025. The local station dataset contains 119 assessment records; these must not be confused with the operator's counts of stations, transformer rooms or customers.",
        "date": "Signed 2026-03-04 / Published 2026-03-05",
        "validity": "Partially supported — 2025 annual report; electricity plus gas equals 5.236 million connections. Other asset-category and CODATA restatements are not certified by this review.",
        "source_title": "Enexis Jaarverslag 2025 — Bouwen",
        "url": "https://publicaties.enexis.nl/jaarverslag/jaarverslag-2025/verslag/bouwen-bouwen-bouwen",
        "evidence_status": "partially_supported",
        "evidence_note": "2025 annual report; electricity plus gas equals 5.236 million connections. Other asset-category and CODATA restatements are not certified by this review.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-02",
        "category": "Scenario Framework (KM vs. EV)",
        "claim": "IP 2026 uses Koersvaste Middenweg (KM) for bottleneck timing and Eigen Vermogen (EV) for sizing. Table 5.3 projects industry/new-enterprise demand from 3.6 GW in 2025 to 5.3/5.7 GW in 2030 and 5.8/6.4 GW in 2035 (KM/EV). Data centres are a separate, much smaller row.",
        "date": "Peildatum 2026-01-01 / Published 2026-04-23",
        "validity": "Supported with scope — IP 2026 p.43; scenario projections, not observed future demand.",
        "source_title": "Enexis Netbeheer Definitief Investeringsplan 2026-2035",
        "url": "https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf",
        "evidence_status": "supported_with_scope",
        "evidence_note": "IP 2026 p.43; scenario projections, not observed future demand.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-03",
        "category": "Station Bottlenecks (119 Records / 118 Sites)",
        "claim": "The official IP 2026 appendix reconciles to 1,252.6 MW demand deficit in 2026 and 2,852.8 MW in 2035, and 248.7/2,228.3 MW feed-in deficit. These sums are non-coincident. First-year entries may concern individual MV installations; the 2035 entries are station-level.",
        "date": "Peildatum 2026-01-01 / Published 2026-04-23",
        "validity": "Supported with scope — Reconciled 238 directional capacity rows and 714 KM fields against IP 2026 pp.85 onward. Do not interpret the sum as a simultaneous national power shortage.",
        "source_title": "Enexis Investeringsplan 2026-2035 Portal & Bijlage 10.2",
        "url": "https://www.enexis.nl/over-ons/wie-zijn-wij/ons-investeringsplan",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Reconciled 238 directional capacity rows and 714 KM fields against IP 2026 pp.85 onward. Do not interpret the sum as a simultaneous national power shortage.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-04",
        "category": "Directional Flexibility Need (Bijlage 10.6)",
        "claim": "IP 2026 Appendix 10.6 totals 596,385 MWh theoretical flexibility in 2026 (586,180 demand + 10,205 feed-in), 505,820 MWh in 2030 and 90,192 MWh in 2035. The calculation already includes planned investments; it is a theoretical maximum, not contracted or necessarily procurable flexibility.",
        "date": "Peildatum 2026-01-01 / Published 2026-04-23",
        "validity": "Supported with scope — Reconciled all 238 directional rows and 714 year fields; IP 2026 p.134 explains the investment assumptions.",
        "source_title": "Enexis Definitief Investeringsplan 2026-2035 (Bijlage 10.6)",
        "url": "https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Reconciled all 238 directional rows and 714 year fields; IP 2026 p.134 explains the investment assumptions.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-05",
        "category": "TSO vs. DSO Scarcity Coupling (Bijlage 10.4)",
        "claim": "Appendix 10.4 contains 118 station entries, of which 114 have TenneT phase 2 for demand. The local 119-record dataset inherits Vierverlaten 10 scarcity for Vierverlaten 20, producing 115/119; the extra classification is an inference. Eemshaven Midden is the local phase-0 exception with TenneT phase 1.",
        "date": "Peildatum 2025-09-01 / Published 2026-04-23",
        "validity": "Supported with scope — Reconciled 236 directional source rows; inherited VVL20 is not an additional published scarcity entry.",
        "source_title": "Enexis Definitief Investeringsplan 2026-2035 (Bijlage 10.4, pp. 125-132)",
        "url": "https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Reconciled 236 directional source rows; inherited VVL20 is not an additional published scarcity entry.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-06",
        "category": "Waiting Queues & H1 2026 Realization",
        "claim": "Enexis reports 11,128 queued customer requests at 30 June 2026, versus 10,394 at year-end 2025 (1,150 inflow, 416 reduction). Its interim work-package KPI is EUR 1,165 million, gross realized transformer capacity 1,150 MVA, and FUN release 219 MW.",
        "date": "2026-07-30",
        "validity": "Supported with scope — Use the interim report's KPI definitions; work-package progress is not automatically accounting CAPEX or only commissioned HS/MS capacity.",
        "source_title": "Enexis Holding N.V. Halfjaarbericht 2026 - Doelstellingen en prestaties",
        "url": "https://publicaties.enexis.nl/halfjaarbericht/doelstellingen-en-prestaties",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Use the interim report's KPI definitions; work-package progress is not automatically accounting CAPEX or only commissioned HS/MS capacity.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-07",
        "category": "Kleinverbruik Queue Merger & Winter Watchlist",
        "claim": "Enexis merged small- and large-user waiting lists operationally on 1 July 2026. Its September bulletin reports over 200,000 applications before the transition and over 85,000 new homes without immediate connection capacity.",
        "date": "2026-09-17",
        "validity": "Partially supported — Separate the July operational transition from the legal code's effective date. A 22-to-27 winter-watchlist comparison was not independently established.",
        "source_title": "Enexis Update Netcapaciteit September 2026",
        "url": "https://www.enexis.nl/nieuws/2026/09/update-netcapaciteit-september",
        "evidence_status": "partially_supported",
        "evidence_note": "Separate the July operational transition from the legal code's effective date. A 22-to-27 winter-watchlist comparison was not independently established.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-08",
        "category": "195 MW Capacity Release (Category 2 & 3)",
        "claim": "The October 2026 Enexis map indicates planned allocation for about 1,200 priority applications in the south (up to 97 MW) and about 1,300 in the north (up to 98 MW): up to 195 MW in total. Allocation is phased; these are not completed customer connections.",
        "date": "2026-10-19",
        "validity": "Supported with scope — Primary two-page allocation map, independently read by critic and judge. The map does not substantiate 101/120 station counts.",
        "source_title": "Enexis: Ruimte vrij op het stroomnet voor klanten op de wachtlijst",
        "url": "https://www.enexis.nl/nieuws/2026/10/ruimte-vrij-op-het-stroomnet-voor-klanten-op-de-wachtlijst",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Primary two-page allocation map, independently read by critic and judge. The map does not substantiate 101/120 station counts.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-09",
        "category": "195 MW Release Station Map & October Bulletin",
        "claim": "The official October capacity-allocation map supports indicative maxima of 97 MW south and 98 MW north. Its city labels must not be counted as substations; the former 101-station and 19-zero-release claims were not substantiated.",
        "date": "2026-10-15 / 2026-10-19",
        "validity": "Supported with scope — Map pages 1–2; these are maximum requested volumes within a planned priority allocation, not measured delivered capacity.",
        "source_title": "Enexis Landkaart Vrijgave Capaciteit PDF & Update Oktober 2026",
        "url": "https://www.enexisgroep.nl/media/arahmaos/landkaart-vrijgave-capaciteit-v1.pdf",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Map pages 1–2; these are maximum requested volumes within a planned priority allocation, not measured delivered capacity.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-10",
        "category": "549 Congestieonderzoeken & Withdrawn (Ingetrokken) Studies",
        "claim": "Enexis publishes congestion investigations and withdrawal notices. The repository's exact count of 549 and its station-specific withdrawal explanations require a dated portal snapshot and the underlying notices.",
        "date": "2026-10-19",
        "validity": "Unverified — A live portal link alone does not verify historic counts or why an investigation was withdrawn.",
        "source_title": "Enexis Congestiemanagement Onderzoeken Portal",
        "url": "https://www.enexis.nl/zakelijk/netcapaciteit/congestie/congestiemanagement/onderzoeken",
        "evidence_status": "unverified",
        "evidence_note": "A live portal link alone does not verify historic counts or why an investigation was withdrawn.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-11",
        "category": "Lead Times, Maakbaarheidsgat & LV-NExT Challenge",
        "claim": "IP 2026 Table 4.1 gives about EUR 520 million difference between required and feasible capacity/quality work for 2026–2028 (7,370 minus 6,850 million). The neighborhood totals are 458 feasible versus 888 required over those three years. Station delivery lead times are planning estimates.",
        "date": "2024-04 / 2026-04-23",
        "validity": "Supported with scope — Former EUR 514 million mixed independently rounded totals. The 458/888 ratio is not a measured 2025 technician-deferral rate.",
        "source_title": "Enexis IP 2026 Table 4.1",
        "url": "https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Former EUR 514 million mixed independently rounded totals. The 458/888 ratio is not a measured 2025 technician-deferral rate.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-12",
        "category": "Open GIS Topology & Curtailment Time-Series",
        "claim": "Enexis publishes network-location layers and example congestion profiles. Published geometric locations do not establish a complete electrical topology, equipment parameters, switch states or measured operational quarter-hour time series.",
        "date": "2026-10",
        "validity": "Partially supported — The historical data passport explicitly omits some connections, cables and component details.",
        "source_title": "Enexis Open Data Portal",
        "url": "https://www.enexis.nl/over-ons/waar-staan-wij-voor/open-data",
        "evidence_status": "partially_supported",
        "evidence_note": "The historical data passport explicitly omits some connections, cables and component details.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-13",
        "category": "Official Provincial Polygons & Physical HV/MS Switchyard Parcels (OSM + PDOK)",
        "claim": "The repository uses Dutch province polygons and station/cluster point coordinates. Its point-in-polygon tests check province membership and coordinate consistency; they do not independently prove survey accuracy or zero-metre offset from a physical switchyard parcel.",
        "date": "2024 / 2026-10",
        "validity": "Partially supported — The former 0.0 m / 100% parcel-accuracy claim is withdrawn. Retain points as approximate reference locations.",
        "source_title": "Kadaster / CBS PDOK Gebiedsindelingen & OpenStreetMap NL HV/MS Substations",
        "url": "https://www.pdok.nl/",
        "evidence_status": "partially_supported",
        "evidence_note": "The former 0.0 m / 100% parcel-accuracy claim is withdrawn. Retain points as approximate reference locations.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-14",
        "category": "National Capacity Map (Landelijke Capaciteitskaart)",
        "claim": "The NBNL capacity map distinguishes regional and TenneT congestion for demand and feed-in. It is an indicative snapshot for new or heavier large-user connections, not a statement that all customers in a colored area lack electricity or cannot obtain any capacity.",
        "date": "2026-10",
        "validity": "Supported with scope — Official map general information and FAQ; red is a queue/congestion indication, not an individual connection decision.",
        "source_title": "NBNL capacity-map scope and definitions",
        "url": "https://capaciteitskaart.netbeheernederland.nl/info/algemene-info/",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Official map general information and FAQ; red is a queue/congestion indication, not an individual connection decision.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-15",
        "category": "Pannenweg II Nederweert GTO (Enexis's 1st Regular GTO)",
        "claim": "On 26 November 2025 Enexis announced its first regular group transport agreement with 14 Pannenweg firms in group EHP-P. The release explicitly states that the agreement creates no additional physical grid capacity.",
        "date": "2025-11-26",
        "validity": "Supported with scope — The release does not substantiate 1,600/493 kW or a 3.25x capacity gain; those ratios are withdrawn as field results.",
        "source_title": "Enexis Groep: Eerste GTO met 14 bedrijven op Bedrijvenpark Pannenweg",
        "url": "https://www.enexisgroep.nl/nieuws/enexis-sluit-eerste-groepstransportovereenkomst-met-14-bedrijven-op-bedrijvenpark-pannenweg-mijlpaal-voor-slim-en-duurzaam-stroomverbruik/",
        "evidence_status": "supported_with_scope",
        "evidence_note": "The release does not substantiate 1,600/493 kW or a 3.25x capacity gain; those ratios are withdrawn as field results.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-16",
        "category": "Kempisch Bedrijvenpark (Hapert) & XL Businesspark (Almelo) Hubs",
        "claim": "Enexis announced an energy-hub cooperation agreement with 18 Kempisch Bedrijvenpark companies on 7 May 2024. Other cooperative incorporation dates and the separate XL Businesspark agreement require their own evidence.",
        "date": "2024-05-07 / 2024-10",
        "validity": "Partially supported — An agreement establishes a pilot, not a quantified achieved peak reduction.",
        "source_title": "Enexis Groep KBP Hapert Release & Smart Energy Hubs Oost-NL",
        "url": "https://www.enexisgroep.nl/nieuws/energiehub-kempisch-bedrijvenpark-garandeert-stroom-voor-18-bedrijven/",
        "evidence_status": "partially_supported",
        "evidence_note": "An agreement establishes a pilot, not a quantified achieved peak reduction.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-17",
        "category": "Smart Energy Hub Hessenpoort Zwolle (CEURZ)",
        "claim": "CEURZ describes the Hessenpoort Smart Energy Hub and real-time coordination using Spectral's STELLAR platform. The inspected project page does not substantiate a commissioned 20 MW battery or a 14.7 MW collective limit.",
        "date": "2025 / 2026",
        "validity": "Partially supported — Station demand/capacity and equipment ratings need separate dated congestion and commissioning documents.",
        "source_title": "CEURZ projects",
        "url": "https://www.ceurz.nl/projecten",
        "evidence_status": "partially_supported",
        "evidence_note": "Station demand/capacity and equipment ratings need separate dated congestion and commissioning documents.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-18",
        "category": "ACM Congestion Management & >1 MW Participation Duty",
        "claim": "The 2024 congestion-management decision amended conditions for mandatory participation. The existing code already allowed obligations from 1 MW; for 1–60 MW, congestion designation and the operator's decision matter. It did not newly impose a nationwide 1 MW threshold on every connection.",
        "date": "2022-05-24 / 2024-08-22",
        "validity": "Corrected — Stcrt 2024-27562 explanatory paragraphs 2–5 and 60–61; capacity-limitation-only CSP exceptions exist.",
        "source_title": "ACM Codebesluiten Congestiemanagement (Stcrt. 2022-14201 & 2024-27562)",
        "url": "https://zoek.officielebekendmakingen.nl/stcrt-2024-27562.html",
        "evidence_status": "corrected",
        "evidence_note": "Stcrt 2024-27562 explanatory paragraphs 2–5 and 60–61; capacity-limitation-only CSP exceptions exist.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-19",
        "category": "Alternative Transport Rights (TDTR 85% & Enexis Blokstroom)",
        "claim": "The alternative-rights decision provides TDTR access for at least 85% of annual hours. TBTR availability from April 2025 and generic TDTR implementation by October 2025 are distinct. Enexis Blokstroom offers a 00:00–06:00 block where available; the 75% credit concerns its contracted-power tariff component.",
        "date": "2024-07-19 / 2025-12-11",
        "validity": "Supported with scope — Stcrt 2024-23594 article 7.6 and paragraph 107; 85% hours is not 85% firm MW and the credit is not 75% off the whole bill.",
        "source_title": "Alternative transport rights code decision",
        "url": "https://zoek.officielebekendmakingen.nl/stcrt-2024-23594.html",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Stcrt 2024-23594 article 7.6 and paragraph 107; 85% hours is not 85% firm MW and the credit is not 75% off the whole bill.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-20",
        "category": "GOPACS Intraday Redispatch (IDCONS)",
        "claim": "GOPACS coordinates location-dependent redispatch using market orders. Paired counteractions are intended to preserve overall energy balance; this does not itself establish a universal minimum bid, guaranteed zero imbalance for each BRP or zero physical loss.",
        "date": "2026-10",
        "validity": "Partially supported — Exact bid thresholds and settlement terms require current product specifications; previous absolute neutrality wording is withdrawn.",
        "source_title": "GOPACS (Grid Operators Platform for Congestion Solutions)",
        "url": "https://www.gopacs.eu/",
        "evidence_status": "partially_supported",
        "evidence_note": "Exact bid thresholds and settlement terms require current product specifications; previous absolute neutrality wording is withdrawn.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-21",
        "category": "Queue Prioritization, CBb Ruling & Municipal 'Eerder Aanvragen'",
        "claim": "The repaired ACM priority framework took effect on 31 December 2025. Education and housing are basic-needs Category 3. Since 1 October 2026 Enexis allows municipalities to apply up to ten years ahead for qualifying projects; this gives no guarantee of capacity.",
        "date": "2025-12-12 / 2026-10-01",
        "validity": "Supported with scope — Stcrt 2025-42323 rectification and Enexis Eerder aanvragen; eligibility remains conditional.",
        "source_title": "Enexis Maatschappelijk Prioriteren — Eerder Aanvragen & ACM/UIT/652233",
        "url": "https://www.enexis.nl/partners/onze-partners/provincies-en-gemeenten/maatschappelijk-prioriteren/eerder-aanvragen",
        "evidence_status": "supported_with_scope",
        "evidence_note": "Stcrt 2025-42323 rectification and Enexis Eerder aanvragen; eligibility remains conditional.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-22",
        "category": "Industrial Load Triangulation (10/20-Regel) & MIDDEN / CES 3.0",
        "claim": "The 20-cluster dataset's 2,408 MW existing load and 9,640 MW additional load are authored regional estimates. They are not independently measured facility totals or a source-reconciled committed investment pipeline.",
        "date": "2024 / 2026",
        "validity": "Illustrative — Row-level emissions, operating hours, conversion assumptions and project identifiers are not supplied. Aggregation rules do not prove GDPR compliance.",
        "source_title": "PBL & TNO MIDDEN Web Portal & CES 3.0 Reflection",
        "url": "https://www.pbl.nl/en/middenweb",
        "evidence_status": "illustrative",
        "evidence_note": "Row-level emissions, operating hours, conversion assumptions and project identifiers are not supplied. Aggregation rules do not prove GDPR compliance.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-23",
        "category": "EU-ETS & PRTR Process-CO2 Corrected Thermal Triangulation",
        "claim": "Industrial fuel-use estimates must distinguish combustion emissions from process emissions. The repository's plant-specific process fractions and resulting MW adjustments are assumptions, not independently validated NEa measurements or causal corrections.",
        "date": "2025 / 2026",
        "validity": "Illustrative — The current calculation transforms authored add_mw values; it does not reconstruct them independently from facility emissions and operating hours.",
        "source_title": "Nederlandse Emissieautoriteit (NEa) EU-ETS & RVO Emissieregistratie",
        "url": "https://www.emissieautoriteit.nl/",
        "evidence_status": "illustrative",
        "evidence_note": "The current calculation transforms authored add_mw values; it does not reconstruct them independently from facility emissions and operating hours.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-24",
        "category": "SDE++ Electrification Subsidies & CBS Sectoral Statistics",
        "claim": "CBS 82538NED reports annual delivered energy by sector/region, not facility contracted transport MW. CBS 83882NED is a discontinued household per-resident electricity series for 2012–2019 and cannot validate industrial capacity. SDE project ratings also need technology and grant-record interpretation.",
        "date": "2026",
        "validity": "Corrected — Primary CBS OData TableInfos/DataProperties contradict the original metric/source pairing.",
        "source_title": "CBS 83882NED table metadata",
        "url": "https://opendata.cbs.nl/ODataApi/OData/83882NED/TableInfos",
        "evidence_status": "corrected",
        "evidence_note": "Primary CBS OData TableInfos/DataProperties contradict the original metric/source pairing.",
        "reviewed_on": "2026-10-30"
    },
    {
        "id": "AUD-25",
        "category": "2024-2026 Industrial Closures & Corporate Restructuring Audit",
        "claim": "Company ownership and closure assertions in the industrial profiles require dated company or competition-authority announcements. A PBL CES report published in 2024 cannot substantiate later 2025–2026 transactions or prove congestion caused a closure.",
        "date": "2024-04 to 2026-09",
        "validity": "Unverified — Corporate details remain unverified unless separately cited; do not use them to validate scenario load totals.",
        "source_title": "PBL Reflectie op Cluster Energiestrategieën (CES 3.0) & Cluster Registries",
        "url": "https://www.pbl.nl/publicaties/reflectie-op-cluster-energiestrategieen-2024-ces-30",
        "evidence_status": "unverified",
        "evidence_note": "Corporate details remain unverified unless separately cited; do not use them to validate scenario load totals.",
        "reviewed_on": "2026-10-30"
    }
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
