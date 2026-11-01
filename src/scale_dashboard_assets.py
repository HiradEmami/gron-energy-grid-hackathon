"""
Bento Visual System CSS, Multi-Horizon Audited Cost & Scale Trajectories,
and 3-Mode Localization Assets (`src/scale_dashboard_assets.py`) for
`pages/congestion_scale_dashboard.html`.

Strict Invariants:
  - 100% offline-capable (zero external Google Fonts, Unsplash images, or CDNs).
  - Synchronized across all 5 Studio Themes (`academic-light`, `solar-paper`,
    `control-dark`, `nordic-slate`, `midnight-oled`) with WCAG 2.2 AA >= 4.5:1 contrast.
  - Backed strictly by audited figures from `src/congestion_economics_data.py`,
    `src/congestion_evidence_ledger.py`, `src/congestion_benchmarks_and_top5.py`,
    and `data/enexis_hs_ms_stations_ip2026_matrix.csv`.
"""

from __future__ import annotations

from typing import Any, Dict, List

from congestion_benchmarks_and_top5 import TOP_5_RANKED_SOLUTIONS
from congestion_economics_data import (
    ECONOMIC_DAMAGE_CHANNELS,
    NATIONAL_KPIS,
    REGIONAL_DAMAGE_PROFILES,
)
from congestion_evidence_ledger import CONGESTION_EVIDENCE_LEDGER

SCALE_DASHBOARD_CSS = r"""
/* ==========================================================================
   CONGESTION SCALE & COST BENTO DASHBOARD (5-THEME ADAPTIVE + ZERO NEON)
   ========================================================================== */
:root,
[data-studio-mode="light"] {
  --bento-canvas-bg: #eef2f7;
  --bento-canvas-border: #cbd5e1;
  --bento-t1: #0f172a;
  --bento-t2: #334155;
  --bento-t3: #475569;
  --bento-hair: rgba(15, 23, 42, 0.13);
  --bento-hair-strong: rgba(15, 23, 42, 0.24);
  --bento-glass-bg: rgba(255, 255, 255, 0.92);
  --bento-glass-border: #cbd5e1;
  --bento-rim-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85), 0 4px 16px -6px rgba(15, 23, 42, 0.08);
  --bento-seg-bg: #e2e8f0;
  --bento-seg-border: #cbd5e1;
  --bento-seg-active-bg: #0f172a;
  --bento-seg-active-fg: #ffffff;
  --bento-solid-bg: #1e3a8a;
  --bento-solid-fg: #ffffff;
  --bento-solid-sub: #dbeafe;
  --bento-solid-chip-bg: rgba(15, 23, 42, 0.86);
  --bento-solid-chip-fg: #ffffff;
  --bento-acc: #1d4ed8;
  --bento-acc-soft: rgba(29, 78, 216, 0.14);
  --bento-band-ind: #dc2626;
  --bento-band-hsg: #d97706;
  --bento-band-sys: #2563eb;
  --bento-q-dbl: #dc2626;
  --bento-q-tso: #ea580c;
  --bento-q-dso: #ca8a04;
  --bento-q-open: #059669;
  --bento-dot-on: #0f172a;
  --bento-dot-off: rgba(15, 23, 42, 0.12);
  --bento-track-tick: rgba(15, 23, 42, 0.14);
  --bento-pill-bg: rgba(15, 23, 42, 0.88);
  --bento-pill-fg: #ffffff;
  --bento-tip-bg: rgba(15, 23, 42, 0.95);
  --bento-tip-fg: #f8fafc;
  --bento-tip-sub: #cbd5e1;
  --bento-stream-grad: linear-gradient(155deg, #ffffff 0%, #f1f5f9 55%, #e8effa 100%);
  --bento-stream-core: radial-gradient(ellipse at 52% 66%, rgba(37, 99, 235, 0.14) 0%, rgba(220, 38, 38, 0.08) 52%, transparent 76%);
  --bento-gauge-grad: linear-gradient(160deg, #ffffff 0%, #f8fafc 55%, #fef2f2 100%);
  --bento-gauge-core: radial-gradient(ellipse at 50% 72%, rgba(220, 38, 38, 0.12) 0%, rgba(217, 119, 6, 0.08) 52%, transparent 76%);
  --bento-waves-grad: linear-gradient(160deg, #ffffff 0%, #f8fafc 52%, #eff6ff 100%);
  --bento-waves-core: radial-gradient(ellipse at 50% 56%, rgba(37, 99, 235, 0.11) 0%, rgba(5, 150, 105, 0.08) 55%, transparent 76%);
  --bento-regions-grad: linear-gradient(160deg, #ffffff 0%, #f8fafc 54%, #f5f3ff 100%);
  --bento-regions-core: radial-gradient(ellipse at 52% 66%, rgba(124, 58, 237, 0.10) 0%, rgba(217, 119, 6, 0.07) 55%, transparent 76%);
  --bento-caps-grad: linear-gradient(165deg, #ffffff 0%, #f1f5f9 55%, #ecfdf5 100%);
  --bento-caps-core: radial-gradient(ellipse at 50% 74%, rgba(5, 150, 105, 0.13) 0%, rgba(29, 78, 216, 0.08) 55%, transparent 76%);
}

[data-studio-theme="solar-paper"] {
  --bento-canvas-bg: #ede7db;
  --bento-canvas-border: #cfc7b6;
  --bento-t1: #1c1917;
  --bento-t2: #292524;
  --bento-t3: #57534e;
  --bento-glass-bg: rgba(255, 253, 249, 0.94);
  --bento-glass-border: #d6cfc1;
  --bento-seg-bg: #e4ddd0;
  --bento-seg-border: #cfc7b6;
  --bento-seg-active-bg: #1c1917;
  --bento-seg-active-fg: #fffdf9;
  --bento-solid-bg: #1e3a8a;
  --bento-dot-on: #1c1917;
  --bento-dot-off: rgba(28, 25, 23, 0.13);
  --bento-stream-grad: linear-gradient(155deg, #fffdf9 0%, #f7f3ea 58%, #efe9dc 100%);
  --bento-gauge-grad: linear-gradient(160deg, #fffdf9 0%, #f8f3eb 58%, #f7ebe8 100%);
  --bento-waves-grad: linear-gradient(160deg, #fffdf9 0%, #f6f2e9 58%, #ebf1f6 100%);
  --bento-regions-grad: linear-gradient(160deg, #fffdf9 0%, #f6f2e9 58%, #f1edf6 100%);
  --bento-caps-grad: linear-gradient(165deg, #fffdf9 0%, #f6f2e9 58%, #eaf3ee 100%);
}

[data-studio-mode="dark"] {
  --bento-canvas-bg: #0b0e14;
  --bento-canvas-border: rgba(255, 255, 255, 0.11);
  --bento-t1: #f8fafc;
  --bento-t2: #cbd5e1;
  --bento-t3: #94a3b8;
  --bento-hair: rgba(255, 255, 255, 0.13);
  --bento-hair-strong: rgba(255, 255, 255, 0.24);
  --bento-glass-bg: rgba(255, 255, 255, 0.055);
  --bento-glass-border: rgba(255, 255, 255, 0.12);
  --bento-rim-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.18), inset 0 0 0 1px rgba(255, 255, 255, 0.06), 0 16px 36px -14px rgba(0, 0, 0, 0.55);
  --bento-seg-bg: rgba(255, 255, 255, 0.075);
  --bento-seg-border: rgba(255, 255, 255, 0.13);
  --bento-seg-active-bg: #f8fafc;
  --bento-seg-active-fg: #0b0e14;
  --bento-solid-bg: #fbbf24;
  --bento-solid-fg: #0f172a;
  --bento-solid-sub: rgba(15, 23, 42, 0.72);
  --bento-solid-chip-bg: #0f172a;
  --bento-solid-chip-fg: #f8fafc;
  --bento-acc: #fbbf24;
  --bento-acc-soft: rgba(251, 191, 36, 0.16);
  --bento-band-ind: #f87171;
  --bento-band-hsg: #fbbf24;
  --bento-band-sys: #93c5fd;
  --bento-q-dbl: #f87171;
  --bento-q-tso: #fb923c;
  --bento-q-dso: #facc15;
  --bento-q-open: #34d399;
  --bento-dot-on: #ffffff;
  --bento-dot-off: rgba(255, 255, 255, 0.15);
  --bento-track-tick: rgba(255, 255, 255, 0.15);
  --bento-pill-bg: rgba(10, 12, 18, 0.88);
  --bento-pill-fg: #f8fafc;
  --bento-tip-bg: rgba(12, 15, 22, 0.94);
  --bento-tip-fg: #f8fafc;
  --bento-tip-sub: #cbd5e1;
  --bento-stream-grad: linear-gradient(155deg, #161b2e 0%, #1d2540 52%, #291d36 100%);
  --bento-stream-core: radial-gradient(ellipse at 52% 68%, rgba(96, 165, 250, 0.30) 0%, rgba(244, 114, 182, 0.18) 48%, transparent 74%);
  --bento-gauge-grad: linear-gradient(160deg, #1a1829 0%, #261c2e 52%, #2d1f24 100%);
  --bento-gauge-core: radial-gradient(ellipse at 50% 72%, rgba(248, 113, 113, 0.28) 0%, rgba(251, 191, 36, 0.16) 50%, transparent 75%);
  --bento-waves-grad: linear-gradient(160deg, #131c2e 0%, #18273e 54%, #152b34 100%);
  --bento-waves-core: radial-gradient(ellipse at 50% 56%, rgba(96, 165, 250, 0.26) 0%, rgba(52, 211, 153, 0.16) 52%, transparent 76%);
  --bento-regions-grad: linear-gradient(160deg, #191829 0%, #241f38 54%, #2b2133 100%);
  --bento-regions-core: radial-gradient(ellipse at 52% 66%, rgba(167, 139, 250, 0.26) 0%, rgba(251, 179, 122, 0.18) 52%, transparent 76%);
  --bento-caps-grad: linear-gradient(165deg, #131f28 0%, #172a3a 54%, #1a3130 100%);
  --bento-caps-core: radial-gradient(ellipse at 50% 74%, rgba(52, 211, 153, 0.26) 0%, rgba(96, 165, 250, 0.20) 52%, transparent 76%);
}

[data-studio-theme="nordic-slate"] {
  --bento-canvas-bg: #0c131d;
}

[data-studio-theme="midnight-oled"] {
  --bento-canvas-bg: #05070a;
}

.bento-shell {
  width: 100%;
  border-radius: 26px;
  padding: 20px 22px 24px;
  background: var(--bento-canvas-bg);
  border: 1px solid var(--bento-canvas-border);
  color: var(--bento-t1);
  box-shadow: var(--shadow-md);
  transition: background var(--dur-med) var(--ease-out-expo), border-color var(--dur-med) var(--ease-out-expo);
}

.bento-top {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px 16px;
  margin-bottom: 16px;
}

.bento-title-block h1 {
  margin: 0;
  font-size: clamp(1.32rem, 2.2vw, 1.72rem);
  font-weight: 750;
  letter-spacing: -0.03em;
  line-height: 1.15;
  color: var(--bento-t1);
}

.bento-title-sub {
  display: inline-block;
  font-size: 13px;
  font-weight: 500;
  color: var(--bento-t3);
  letter-spacing: -0.01em;
  margin-left: 10px;
}

.bento-ctrls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.bento-seg {
  position: relative;
  display: inline-flex;
  align-items: center;
  padding: 3px;
  gap: 2px;
  border-radius: 13px;
  background: var(--bento-seg-bg);
  border: 1px solid var(--bento-seg-border);
}

.bento-seg button {
  position: relative;
  z-index: 1;
  border: 0;
  min-height: 30px;
  min-width: 44px;
  padding: 0 11px;
  border-radius: 10px;
  background: transparent;
  color: var(--bento-t2);
  font-size: 12px;
  font-weight: 650;
  cursor: pointer;
  white-space: nowrap;
  transition: background 0.22s var(--ease-out-expo), color 0.22s var(--ease-out-expo);
}

.bento-seg button:hover {
  color: var(--bento-t1);
}

.bento-seg button[aria-pressed="true"] {
  background: var(--bento-seg-active-bg);
  color: var(--bento-seg-active-fg);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.16);
}

.bento-seg button:focus-visible {
  outline: 2px solid var(--focus-ring);
  outline-offset: 2px;
}

.bento-grid {
  display: grid;
  grid-template-columns: repeat(12, minmax(0, 1fr));
  gap: 14px;
}

.bento-card {
  position: relative;
  border-radius: 24px;
  overflow: hidden;
  background: var(--bento-glass-bg);
  border: 1px solid var(--bento-glass-border);
  box-shadow: var(--bento-rim-shadow);
  transition:
    transform 0.32s var(--ease-out-expo),
    border-color 0.24s var(--ease-out-expo),
    box-shadow 0.24s var(--ease-out-expo);
}

.bento-card:hover {
  border-color: var(--bento-hair-strong);
}

.bento-card .bento-bg {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 0;
}

.bento-card .bento-core {
  position: absolute;
  inset: 8% 6% -8% 6%;
  pointer-events: none;
  z-index: 0;
  filter: blur(28px);
}

.bento-card .bento-rim {
  position: absolute;
  inset: 0;
  border-radius: inherit;
  box-shadow: var(--bento-rim-shadow);
  pointer-events: none;
  z-index: 4;
}

.bento-card.bento-solid {
  background: var(--bento-solid-bg);
  color: var(--bento-solid-fg);
  border-color: transparent;
}

.bento-card.bento-solid svg {
  transition: transform 0.28s var(--ease-out-expo);
}

.bento-card.bento-solid:hover svg {
  transform: translate(3px, -3px);
}

.bento-in {
  position: absolute;
  inset: 0;
  z-index: 2;
  padding: 20px 22px;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

/* Grid Spans & Strict Fixed Heights (Zero Vertical Drift) */
.bento-h1 { height: 392px; }
.bento-h2 { height: 192px; }
.bento-h3 { height: 356px; }

#bento-stream { grid-column: span 8; }
#bento-gauge { grid-column: span 4; }
.bento-kpi { grid-column: span 3; }
#bento-waves { grid-column: span 5; }
#bento-regions { grid-column: span 4; }
#bento-capsules { grid-column: span 3; }

#bento-stream .bento-bg { background: var(--bento-stream-grad); }
#bento-stream .bento-core { background: var(--bento-stream-core); }
#bento-gauge .bento-bg { background: var(--bento-gauge-grad); }
#bento-gauge .bento-core { background: var(--bento-gauge-core); }
#bento-waves .bento-bg { background: var(--bento-waves-grad); }
#bento-waves .bento-core { background: var(--bento-waves-core); }
#bento-regions .bento-bg { background: var(--bento-regions-grad); }
#bento-regions .bento-core { background: var(--bento-regions-core); }
#bento-capsules .bento-bg { background: var(--bento-caps-grad); }
#bento-capsules .bento-core { background: var(--bento-caps-core); }

.bento-ttl {
  font-size: 16.5px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--bento-t1);
  display: flex;
  align-items: center;
  gap: 8px;
}

.bento-cap {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.055em;
  text-transform: uppercase;
  color: var(--bento-t2);
}

.bento-solid .bento-cap {
  color: var(--bento-solid-sub);
}

.bento-big {
  font-size: clamp(1.9rem, 2.6vw, 2.45rem);
  font-weight: 300;
  letter-spacing: -0.04em;
  line-height: 1.02;
  font-variant-numeric: tabular-nums;
}

.bento-delta {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 12px;
  font-weight: 700;
  color: var(--bento-acc);
  letter-spacing: -0.02em;
  font-variant-numeric: tabular-nums;
}

.bento-muted {
  font-size: 12px;
  color: var(--bento-t3);
  font-weight: 500;
  letter-spacing: -0.01em;
}

.bento-chip-dark {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  min-height: 23px;
  padding: 2px 9px;
  border-radius: 999px;
  background: var(--bento-solid-chip-bg);
  color: var(--bento-solid-chip-fg);
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 11px;
  font-weight: 650;
  letter-spacing: -0.02em;
}

.bento-legend {
  display: flex;
  flex-wrap: wrap;
  gap: 10px 14px;
  font-size: 11.5px;
  font-weight: 600;
  color: var(--bento-t2);
}

.bento-legend span {
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.bento-legend i {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  display: inline-block;
  flex-shrink: 0;
}

.bento-dots circle {
  transition: opacity 0.24s ease, transform 0.24s ease;
  transform-box: fill-box;
  transform-origin: center;
}

.bento-plot-stage {
  position: relative;
  flex: 1 1 0%;
  min-height: 0;
  width: 100%;
  margin-top: 8px;
  overflow: hidden;
}

.bento-plot-stage > svg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  display: block;
}

.bento-callouts {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 3;
}

.bento-callout-pill {
  position: absolute;
  transform: translate(-50%, -50%);
  padding: 3px 9px;
  border-radius: 999px;
  background: var(--bento-pill-bg);
  color: var(--bento-pill-fg);
  border: 1px solid rgba(255, 255, 255, 0.16);
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 10.8px;
  font-weight: 650;
  white-space: nowrap;
  box-shadow: 0 6px 18px -6px rgba(0, 0, 0, 0.45);
  transition: opacity 0.38s var(--ease-out-expo), transform 0.44s var(--ease-out-expo);
}

/* Unit Ledger Monogram Rows */
.bento-ledger-list {
  display: flex;
  flex-direction: column;
  gap: 9px;
  margin-top: auto;
}

.bento-ledger-row {
  display: flex;
  align-items: center;
  gap: 10px;
}

.bento-monogram {
  width: 30px;
  height: 30px;
  border-radius: 9px;
  background: var(--bento-seg-bg);
  border: 1px solid var(--bento-hair);
  display: grid;
  place-items: center;
  font-size: 11.5px;
  font-weight: 750;
  color: var(--bento-t1);
  flex: 0 0 auto;
}

/* Regional Split Bar & Rows */
.bento-split-bar {
  display: flex;
  gap: 4px;
  height: 9px;
  margin: 12px 0 14px;
}

.bento-split-seg {
  height: 100%;
  border-radius: 5px;
  transform-origin: left center;
  transition: flex-grow 0.45s var(--ease-out-expo), transform 0.55s var(--ease-out-expo);
}

.bento-region-rows {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
  flex: 1;
}

.bento-region-row {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(96px, 1fr) auto;
  align-items: center;
  gap: 10px;
  padding: 6px 8px;
  border-radius: 12px;
  background: rgba(148, 163, 184, 0.07);
  border: 1px solid var(--bento-hair);
}

/* Scale Comparator Strip below Bento */
.scale-comp-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
}

.scale-comp-card {
  position: relative;
  border-radius: 16px;
  padding: 14px 16px;
  background: var(--card);
  border: 1px solid var(--border);
  cursor: pointer;
  text-align: left;
  transition: transform var(--dur-fast) var(--ease-out-expo), border-color var(--dur-fast) var(--ease-out-expo), box-shadow var(--dur-fast) var(--ease-out-expo);
}

.scale-comp-card:hover {
  border-color: var(--blue);
  box-shadow: var(--shadow-sm);
}

/* Floating Glass Tooltip */
.bento-tip {
  position: fixed;
  z-index: 95;
  pointer-events: none;
  background: var(--bento-tip-bg);
  color: var(--bento-tip-fg);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 13px;
  padding: 9px 12px;
  font-size: 11.8px;
  backdrop-filter: blur(14px);
  box-shadow: 0 14px 32px -10px rgba(0, 0, 0, 0.58);
  opacity: 0;
  transform: translateY(4px);
  transition: opacity 0.14s ease, transform 0.14s ease;
  min-width: 185px;
  max-width: 290px;
}

.bento-tip.on {
  opacity: 1;
  transform: none;
}

.bento-tip .tip-title {
  color: var(--bento-tip-sub);
  font-weight: 650;
  margin-bottom: 5px;
  font-size: 11.2px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.12);
  padding-bottom: 4px;
}

.bento-tip .tip-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  line-height: 1.55;
}

.bento-tip .tip-row span {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: var(--bento-tip-sub);
}

.bento-tip .tip-row i {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  display: inline-block;
}

.bento-tip .tip-row b {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-weight: 650;
  color: #ffffff;
  font-variant-numeric: tabular-nums;
}

/* Responsive Breakpoints (Zero Overflow & Zero Height Drift Down to 320px) */
@media (max-width: 1199px) {
  #bento-stream { grid-column: span 12; height: 392px; }
  #bento-gauge { grid-column: span 6; grid-row: span 2; height: 398px; }
  .bento-kpi { grid-column: span 6; height: 192px; }
  #bento-waves { grid-column: span 12; height: 356px; }
  #bento-regions, #bento-capsules { grid-column: span 6; height: 356px; }
  .scale-comp-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

@media (max-width: 767px) {
  .bento-shell { padding: 14px 12px 18px; border-radius: 20px; }
  .bento-title-sub { display: block; margin: 4px 0 0; }
  .bento-seg button { min-height: 40px; padding: 0 9px; font-size: 11.5px; }
  #bento-stream { height: 424px; }
  #bento-gauge { grid-column: span 12; grid-row: auto; height: 376px; }
  .bento-kpi { grid-column: span 6; height: 196px; }
  #bento-waves, #bento-regions, #bento-capsules { grid-column: span 12; height: 364px; }
  .bento-grid { gap: 12px; }
  .scale-comp-grid { grid-template-columns: 1fr; }
}

@media (max-width: 540px) {
  .bento-kpi { grid-column: span 12; height: 196px; }
  #bento-regions { height: 416px; }
  .bento-region-row { grid-template-columns: 1fr auto; }
  .bento-region-spark { grid-column: span 2; }
}

@media (prefers-reduced-motion: reduce) {
  .bento-card,
  .bento-card.bento-solid svg,
  .bento-callout-pill,
  .bento-dots circle,
  .bento-split-seg,
  .bento-tip {
    transition: none !important;
  }
}
"""

SCALE_DASHBOARD_UI_STRINGS = {'en-nl': {'sdBackAtlas': '← 10-Tab Grid Atlas',
           'sdNavCongestion': 'Congestion & Top-5',
           'sdNavMarket': 'NL Energy Market',
           'sdNav3d': '3D Substation Twin',
           'sdHeroTitle': 'Dutch Grid Congestion: Cost & Scale Bento',
           'sdHeroSub': 'Source evidence and illustrative scenarios — reviewed 30 October 2026',
           'sdStreamTitle': 'Illustrative annual cost and queue scenarios',
           'sdLegInd': 'Industry (assumed share)',
           'sdLegHsg': 'Housing (assumed share)',
           'sdLegSys': 'Other (assumed share)',
           'sdGaugeTitle': 'Unverified postcode snapshot',
           'sdGaugeSub': 'Archived values; raw snapshot not reproduced',
           'sdKpiCapexCap': 'Historical 2025 IBO forecast to 2040',
           'sdKpiCapexChip': 'Ecorys modeled fast-build benefit',
           'sdKpiBacklogCap': 'Queue counts and assumed timing',
           'sdKpiLedgerCap': 'Unit Welfare & Tariff Ledger',
           'sdKpiReliefCap': 'Assumed relief and execution',
           'sdWavesTitle': 'Illustrative seasonal profiles',
           'sdWavesSub': 'Authored shapes; no measured station time series',
           'sdRegionsTitle': 'Illustrative regional trajectories',
           'sdCapsulesTitle': 'Assumed portfolio yields',
           'sdCompHeading': 'Study estimates and scope comparisons',
           'sdCompSub': 'Click any card to copy summary • Shift+Click for Markdown citation • Alt+Click for JSON '
                        'record',
           'sdLedgerHeading': '28 reviewed claims — evidence status and limitations',
           'sdFootHtml': 'Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull; <a '
                         'href="../index.html">Open Full 10-Tab Interactive Atlas</a> &bull; <a '
                         'href="grid_congestion_nl.html">Congestion Economics &amp; Top-5 Guide</a> &bull; <a '
                         'href="energy_market_nl.html">NL Energy Market &amp; EDSN</a> &bull; <a '
                         'href="grid_congestion_3d.html">3D Substation Twin</a> &bull; <a '
                         'href="../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md">Read Markdown '
                         'Monograph</a> &bull; <a '
                         'href="../data/nl_grid_congestion_economics_and_solutions.json">Download Audited JSON</a>'},
 'nl': {'sdBackAtlas': '← 10-Tab Netatlas',
        'sdNavCongestion': 'Congestie & Top-5',
        'sdNavMarket': 'NL Energiemarkt',
        'sdNav3d': '3D-Onderstation',
        'sdHeroTitle': 'Schaal & Kosten van Netcongestie',
        'sdHeroSub': 'Bronbevindingen en illustratieve scenario’s — controle 30 oktober 2026',
        'sdStreamTitle': 'Illustratieve jaarlijkse kosten- en wachtrijscenario’s',
        'sdLegInd': 'Industrie (aangenomen aandeel)',
        'sdLegHsg': 'Wonen (aangenomen aandeel)',
        'sdLegSys': 'Overig (aangenomen aandeel)',
        'sdGaugeTitle': 'Ongeverifieerde postcodemomentopname',
        'sdGaugeSub': 'Bewaarde waarden; bronexport niet gereproduceerd',
        'sdKpiCapexCap': 'Historische IBO-raming uit 2025 tot 2040',
        'sdKpiCapexChip': 'Ecorys-model: voordeel van sneller bouwen',
        'sdKpiBacklogCap': 'Wachtrij en aangenomen planning',
        'sdKpiLedgerCap': 'Welvaartsverlies & Nettarief',
        'sdKpiReliefCap': 'Aangenomen verlichting en uitvoering',
        'sdWavesTitle': 'Illustratieve seizoensprofielen',
        'sdWavesSub': 'Zelfgekozen patronen; geen gemeten stationsreeksen',
        'sdRegionsTitle': 'Illustratieve regionale paden',
        'sdCapsulesTitle': 'Aangenomen portefeuilleresultaten',
        'sdCompHeading': 'Onderzoeksramingen en vergelijkingen',
        'sdCompSub': 'Klik voor samenvatting • Shift+Klik voor Markdown-citaat • Alt+Klik voor JSON-record',
        'sdLedgerHeading': '28 beoordeelde claims — bronstatus en beperkingen',
        'sdFootHtml': 'Onderdeel van de <strong>Nederland &amp; Enexis Netcongestie-Atlas (v2.2)</strong> &bull; <a '
                      'href="../index.html">Open Volledige Atlas (10 Tabbladen)</a> &bull; <a '
                      'href="grid_congestion_nl.html">Congestie-Economie &amp; Top-5</a> &bull; <a '
                      'href="energy_market_nl.html">NL Energiemarkt &amp; EDSN</a> &bull; <a '
                      'href="grid_congestion_3d.html">3D-Onderstation Twin</a> &bull; <a '
                      'href="../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md">Lees '
                      'Markdown-Monografie</a> &bull; <a '
                      'href="../data/nl_grid_congestion_economics_and_solutions.json">Download JSON met bronstatus</a>'},
 'en': {'sdBackAtlas': '← 10-Tab Grid Atlas',
        'sdNavCongestion': 'Congestion & Top-5',
        'sdNavMarket': 'NL Energy Market',
        'sdNav3d': '3D Substation Twin',
        'sdHeroTitle': 'Dutch Grid Congestion: Cost & Scale Bento',
        'sdHeroSub': 'Source evidence and illustrative scenarios — reviewed 30 October 2026',
        'sdStreamTitle': 'Illustrative annual cost and queue scenarios',
        'sdLegInd': 'Industry (assumed share)',
        'sdLegHsg': 'Housing (assumed share)',
        'sdLegSys': 'Other (assumed share)',
        'sdGaugeTitle': 'Unverified postcode snapshot',
        'sdGaugeSub': 'Archived values; raw snapshot not reproduced',
        'sdKpiCapexCap': 'Historical 2025 IBO forecast to 2040',
        'sdKpiCapexChip': 'Ecorys modeled fast-build benefit',
        'sdKpiBacklogCap': 'Queue counts and assumed timing',
        'sdKpiLedgerCap': 'Unit Welfare & Tariff Ledger',
        'sdKpiReliefCap': 'Assumed relief and execution',
        'sdWavesTitle': 'Illustrative seasonal profiles',
        'sdWavesSub': 'Authored shapes; no measured station time series',
        'sdRegionsTitle': 'Illustrative regional trajectories',
        'sdCapsulesTitle': 'Assumed portfolio yields',
        'sdCompHeading': 'Study estimates and scope comparisons',
        'sdCompSub': 'Click any card to copy summary • Shift+Click for Markdown citation • Alt+Click for JSON record',
        'sdLedgerHeading': '28 reviewed claims — evidence status and limitations',
        'sdFootHtml': 'Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull; <a '
                      'href="../index.html">Open Full 10-Tab Interactive Atlas</a> &bull; <a '
                      'href="grid_congestion_nl.html">Congestion Economics &amp; Top-5 Guide</a> &bull; <a '
                      'href="energy_market_nl.html">NL Energy Market &amp; EDSN</a> &bull; <a '
                      'href="grid_congestion_3d.html">3D Substation Twin</a> &bull; <a '
                      'href="../docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md">Read Markdown '
                      'Monograph</a> &bull; <a href="../data/nl_grid_congestion_economics_and_solutions.json">Download '
                      'Audited JSON</a>'}}


def build_scale_dashboard_payload() -> Dict[str, Any]:
    """Build illustrative cost/queue trajectories and explicitly scoped source comparisons.

    Annual paths, shares, seasonal waves, model relief and household denominator are
    authored assumptions, not measured history, calibrated forecasts or confidence intervals.
    The linked evidence ledger supplies separately verified source scope and dates.
    """
    # 17 annual milestones (2019..2035) tracing historical Dutch congestion onset -> 2030/2032 pre-IBN peak -> 2035
    history_series = [{'year': 2019,
      'label': '2019',
      'ind_b': 0.7,
      'hsg_b': 0.3,
      'sys_b': 0.8,
      'mit_factor': 0.92,
      'queue_gw': 6.4,
      'enexis_mw': 140.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. Initial rural PV Opwek pockets (Drenthe / '
              'Groningen)',
      'evidence_status': 'illustrative'},
     {'year': 2020,
      'label': '2020',
      'ind_b': 1.4,
      'hsg_b': 0.6,
      'sys_b': 1.3,
      'mit_factor': 0.9,
      'queue_gw': 11.8,
      'enexis_mw': 245.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. Utility SDE+ solar boom + first MV export '
              'queues',
      'evidence_status': 'illustrative'},
     {'year': 2021,
      'label': '2021',
      'ind_b': 2.9,
      'hsg_b': 1.3,
      'sys_b': 2.2,
      'mit_factor': 0.88,
      'queue_gw': 21.5,
      'enexis_mw': 420.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. Post-COVID industrial rebound & '
              'Noord-Brabant MV pinch',
      'evidence_status': 'illustrative'},
     {'year': 2022,
      'label': '2022',
      'ind_b': 5.1,
      'hsg_b': 2.6,
      'sys_b': 3.8,
      'mit_factor': 0.84,
      'queue_gw': 34.8,
      'enexis_mw': 690.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. June 2022 Noord-Brabant / Limburg + FGU '
              'TenneT HV Afname lock',
      'evidence_status': 'illustrative'},
     {'year': 2023,
      'label': '2023',
      'ind_b': 7.2,
      'hsg_b': 3.8,
      'sys_b': 5.1,
      'mit_factor': 0.78,
      'queue_gw': 48.2,
      'enexis_mw': 890.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. Gas-crisis heat-pump & rooftop PV surge '
              '(24 GWp)',
      'evidence_status': 'illustrative'},
     {'year': 2024,
      'label': '2024',
      'ind_b': 8.7,
      'hsg_b': 4.7,
      'sys_b': 6.3,
      'mit_factor': 0.7,
      'queue_gw': 60.4,
      'enexis_mw': 1065.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. Randstad / Utrecht warnings; CBb priority '
              'review initiated',
      'evidence_status': 'illustrative'},
     {'year': 2025,
      'label': '2025',
      'ind_b': 10.0,
      'hsg_b': 5.4,
      'sys_b': 7.2,
      'mit_factor': 0.6,
      'queue_gw': 69.1,
      'enexis_mw': 1170.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. 584 negative-EPEX hours; >70 GW '
              'speculative BESS queue',
      'evidence_status': 'illustrative'},
     {'year': 2026,
      'label': '2026',
      'ind_b': 11.0,
      'hsg_b': 6.0,
      'sys_b': 8.0,
      'mit_factor': 0.48,
      'queue_gw': 75.98,
      'enexis_mw': 1252.6,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. 93.96% PC6 Afname lock • €25.0B/yr '
              'central (€10B–€40B range)',
      'evidence_status': 'illustrative'},
     {'year': 2027,
      'label': '2027',
      'ind_b': 12.1,
      'hsg_b': 6.7,
      'sys_b': 8.8,
      'mit_factor': 0.46,
      'queue_gw': 81.4,
      'enexis_mw': 1490.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. 1 Jan 2027 Salderingsregeling repeal & LV '
              'home-battery noon cliff',
      'evidence_status': 'illustrative'},
     {'year': 2028,
      'label': '2028',
      'ind_b': 13.2,
      'hsg_b': 7.3,
      'sys_b': 9.4,
      'mit_factor': 0.44,
      'queue_gw': 86.2,
      'enexis_mw': 1760.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. ACM time-differentiated peak tariffs & '
              'ZES freight corridor ramp',
      'evidence_status': 'illustrative'},
     {'year': 2029,
      'label': '2029',
      'ind_b': 14.0,
      'hsg_b': 7.7,
      'sys_b': 9.9,
      'mit_factor': 0.43,
      'queue_gw': 89.5,
      'enexis_mw': 2020.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. Pre-2030 substation commissioning '
              'bottleneck crest',
      'evidence_status': 'illustrative'},
     {'year': 2030,
      'label': '2030',
      'ind_b': 14.4,
      'hsg_b': 7.9,
      'sys_b': 10.5,
      'mit_factor': 0.42,
      'queue_gw': 91.2,
      'enexis_mw': 2260.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. 2030 Climate Target • First wave of 84% '
              '>=2030 HV/MS IBN stations',
      'evidence_status': 'illustrative'},
     {'year': 2031,
      'label': '2031',
      'ind_b': 14.1,
      'hsg_b': 7.6,
      'sys_b': 10.2,
      'mit_factor': 0.4,
      'queue_gw': 88.6,
      'enexis_mw': 2410.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. 380 kV TenneT & modular Enexis FUN '
              'stations begin relieving queues',
      'evidence_status': 'illustrative'},
     {'year': 2032,
      'label': '2032',
      'ind_b': 13.6,
      'hsg_b': 7.3,
      'sys_b': 9.8,
      'mit_factor': 0.39,
      'queue_gw': 84.9,
      'enexis_mw': 2545.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. Industrial cluster electrification wave '
              'vs. HV bay deliveries',
      'evidence_status': 'illustrative'},
     {'year': 2033,
      'label': '2033',
      'ind_b': 13.1,
      'hsg_b': 7.0,
      'sys_b': 9.5,
      'mit_factor': 0.38,
      'queue_gw': 81.0,
      'enexis_mw': 2660.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. 10->20 kV MV uprating & GTO 2.0 '
              'industrial parks at scale',
      'evidence_status': 'illustrative'},
     {'year': 2034,
      'label': '2034',
      'ind_b': 12.7,
      'hsg_b': 6.8,
      'sys_b': 9.2,
      'mit_factor': 0.37,
      'queue_gw': 77.4,
      'enexis_mw': 2765.0,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. Offshore wind + hydrogen backbone partial '
              'load-shedding',
      'evidence_status': 'illustrative'},
     {'year': 2035,
      'label': '2035',
      'ind_b': 12.5,
      'hsg_b': 6.8,
      'sys_b': 9.1,
      'mit_factor': 0.36,
      'queue_gw': 74.2,
      'enexis_mw': 2852.8,
      'note': 'Authored scenario, not an observed or calibrated annual estimate. Enexis IP2026 horizon: 2,852.8 MW Afname '
              '+ 2,228.3 MW Opwek unmitigated',
      'evidence_status': 'illustrative'}]

    pc6_quadrants = [
        {
            "id": "Q-DBL",
            "ticks": 26,
            "pct": 47.30,
            "postcodes": 218981,
            "color_var": "var(--bento-q-dbl)",
            "hex": "#f87171",
            "label_ennl": "Double Lock (TenneT + DSO)",
            "label_nl": "Dubbel Slot (TenneT + RNB)",
            "label_en": "Dual TSO + DSO Lock",
        },
        {
            "id": "Q-TSO",
            "ticks": 18,
            "pct": 32.61,
            "postcodes": 150974,
            "color_var": "var(--bento-q-tso)",
            "hex": "#fb923c",
            "label_ennl": "TenneT HV Bottleneck Only",
            "label_nl": "Alleen TenneT HS-Knelpunt",
            "label_en": "TenneT HV Bottleneck Only",
        },
        {
            "id": "Q-DSO",
            "ticks": 8,
            "pct": 14.05,
            "postcodes": 65034,
            "color_var": "var(--bento-q-dso)",
            "hex": "#facc15",
            "label_ennl": "Regional DSO Bottleneck Only",
            "label_nl": "Alleen Regionaal RNB-Slot",
            "label_en": "Regional DSO Bottleneck Only",
        },
        {
            "id": "Q-OPEN",
            "ticks": 4,
            "pct": 6.04,
            "postcodes": 27951,
            "color_var": "var(--bento-q-open)",
            "hex": "#34d399",
            "label_ennl": "Open Firm Access (Fase 0)",
            "label_nl": "Vrije Transportruimte (Fase 0)",
            "label_en": "Uncongested Firm Access",
        },
    ]

    unit_ledger = [
        {
            "mono": "W",
            "claim_id": "CNG-08",
            "name_ennl": "Unserved Load Welfare Loss",
            "name_nl": "Welvaartsverlies Niet-Geleverde MWh",
            "name_en": "Unserved Electricity Welfare Loss",
            "sub_ennl": "Ecorys / VNO-NCW (€3,500 gross)",
            "sub_nl": "Ecorys / VNO-NCW (€3.500 bruto)",
            "sub_en": "Ecorys / VNO-NCW (€3,500 gross)",
            "val_eur_b": "€2,500/MWh",
            "val_eur_hh": "€2.50/kWh",
            "val_phys": "596.4 GWh",
        },
        {
            "mono": "T",
            "claim_id": "CNG-09",
            "name_ennl": "Household Grid Tariff ('30)",
            "name_nl": "Netbeheerkosten Huishouden ('30)",
            "name_en": "Household Grid Bill (2030 Est.)",
            "sub_ennl": "Up from ~€565/yr (+8–12%/yr ACM)",
            "sub_nl": "Vanaf ~€565/jr (+8–12%/jr ACM)",
            "sub_en": "Up from ~€565/yr (+8–12%/yr ACM)",
            "val_eur_b": "€1,220/yr",
            "val_eur_hh": "+€655/HH",
            "val_phys": "8.4M HH",
        },
        {
            "mono": "F",
            "claim_id": "CNG-03",
            "name_ennl": "Enexis Annual Flex Need ('26)",
            "name_nl": "Enexis Flexbehoefte 2026 (IP2026)",
            "name_en": "Enexis 2026 Flex Volume (119 Stn)",
            "sub_ennl": "78.8% on 12 chronic >400h stations",
            "sub_nl": "78,8% op 12 chronische >400u stations",
            "sub_en": "78.8% on 12 chronic >400h stations",
            "val_eur_b": "€1.49B eq",
            "val_eur_hh": "€177/HH",
            "val_phys": "596.4 GWh",
        },
    ]

    # Bi-monthly mirrored seasonal stress: Afname winter peak (up) vs Opwek spring/summer curtailment (down)
    # Rows correspond to [Selected/2026, 2030, 2035] in €B annualized seasonal run-rate & GW physical equivalent
    seasonal_waves = {
        "months_en": ["Jan", "Mar", "May", "Jul", "Sep", "Nov"],
        "months_nl": ["Jan", "Mrt", "Mei", "Jul", "Sep", "Nov"],
        # Afname demand-scarcity annualized run-rate (€B/yr equivalent per bi-monthly season): [2026, 2030, 2035]
        "afname_eur_b": [
            [24.2, 17.8, 12.4, 11.2, 15.6, 22.8],  # 2026 (avg ~17.3B demand-side share)
            [31.8, 23.4, 16.5, 14.9, 20.6, 29.8],  # 2030
            [27.6, 20.4, 14.4, 13.1, 18.0, 26.1],  # 2035
        ],
        # Opwek curtailment & negative-EPEX annualized run-rate (€B/yr equivalent): [2026, 2030, 2035]
        "opwek_eur_b": [
            [3.1, 6.8, 12.9, 13.6, 7.2, 2.8],     # 2026 (avg ~7.7B feed-in/redispatch share; 17.3+7.7 = 25.0B)
            [4.2, 9.1, 17.2, 18.4, 9.6, 3.8],     # 2030
            [3.8, 8.2, 15.4, 16.5, 8.6, 3.4],     # 2035
        ],
        # Physical Enexis HS/MS seasonal peak deficit MW trajectory: [2026, 2030, 2035]
        "afname_gw": [
            [1.25, 0.94, 0.68, 0.61, 0.85, 1.19],
            [2.26, 1.71, 1.24, 1.12, 1.54, 2.14],
            [2.85, 2.16, 1.58, 1.42, 1.96, 2.71],
        ],
        "opwek_gw": [
            [0.05, 0.14, 0.24, 0.25, 0.15, 0.04],
            [0.32, 0.84, 1.38, 1.46, 0.88, 0.26],
            [0.48, 1.28, 2.11, 2.23, 1.34, 0.39],
        ],
    }

    regional_trajectories = [
        {
            "code": "FGU+R",
            "share": 41,
            "eur_2026_b": 10.3,
            "gw_2026": 19.8,
            "change_badge": "99.3% FGU Lock",
            "color": "#f87171",
            "name_ennl": "FGU & Randstad (UT/GE/FL/NH/ZH)",
            "name_nl": "FGU & Randstad (UT/GE/FL/NH/ZH)",
            "name_en": "FGU & Randstad Conurbation",
            "sub_ennl": "Utrecht Jul '26 LV pause • 4.94 GW Randstad/DC",
            "sub_nl": "Utrecht jul '26 LS-stop • 4,94 GW Randstad/DC",
            "sub_en": "Utrecht Jul '26 LV pause • 4.94 GW Randstad/DC",
            "series": [1.8, 3.9, 6.8, 10.3, 13.4, 12.1, 11.4],
        },
        {
            "code": "NB+LI",
            "share": 38,
            "eur_2026_b": 9.5,
            "gw_2026": 14.9,
            "change_badge": "75.7% Enexis MW",
            "color": "#fbbf24",
            "name_ennl": "South High-Tech & Chemical (NB + LI)",
            "name_nl": "Zuid-NL Hightech & Chemie (NB + LI)",
            "name_en": "South High-Tech & Chemical (NB + LI)",
            "sub_ennl": "947.7 MW Enexis ('26) • Brainport & Chemelot",
            "sub_nl": "947,7 MW Enexis ('26) • Brainport & Chemelot",
            "sub_en": "947.7 MW Enexis ('26) • Brainport & Chemelot",
            "series": [2.1, 4.5, 7.1, 9.5, 12.2, 11.3, 10.8],
        },
        {
            "code": "NO+ZE",
            "share": 21,
            "eur_2026_b": 5.2,
            "gw_2026": 13.4,
            "change_badge": "+322% OV Surge",
            "color": "#60a5fa",
            "name_ennl": "North, East & Zeeland (OV/GR/DR/ZE)",
            "name_nl": "Noord, Oost & Zeeland (OV/GR/DR/ZE)",
            "name_en": "North, East & Zeeland Corridors",
            "sub_ennl": "Overijssel 857 MW ('35) • Eemshaven 8 GW • ZE 24×",
            "sub_nl": "Overijssel 857 MW ('35) • Eemshaven 8 GW • ZE 24×",
            "sub_en": "Overijssel 857 MW ('35) • Eemshaven 8 GW • ZE 24×",
            "series": [1.1, 2.2, 3.6, 5.2, 7.2, 6.8, 6.2],
        },
    ]

    # Top-5 Solutions Capsule Bars (reconciled with TOP_5_RANKED_SOLUTIONS)
    capsule_yields = []
    gw_unlocks = [12.1, 6.8, 5.4, 4.9, 8.6]
    eur_saves = [5.2, 3.6, 2.8, 2.1, 3.3]
    short_labels = ["Gate2+ATR", "§14a+DOE", "GTO 2.0", "DistFlow", "ToU+FUN"]
    for idx, sol in enumerate(TOP_5_RANKED_SOLUTIONS):
        capsule_yields.append(
            {
                "rank": sol["rank"],
                "id": sol["id"],
                "short": short_labels[idx],
                "score": sol["total_score"],
                "gw_unlock": gw_unlocks[idx],
                "eur_save_b": eur_saves[idx],
                "title_ennl": sol["title_ennl"],
                "title_nl": sol["title_nl"],
                "title_en": sol["title_en"],
                "why_ennl": sol["why_ranked_ennl"],
                "why_nl": sol["why_ranked_nl"],
                "why_en": sol["why_ranked_en"],
            }
        )

    scale_comparators = [{'id': 'CMP-GDP',
      'claim_id': 'CNG-07',
      'badge': 'EVIDENCE SCOPE',
      'kpi': 'Study midpoint',
      'sub_kpi': 'Illustrative EUR 25 billion',
      'title_ennl': 'BCG range is a study estimate',
      'title_nl': 'BCG range is a study estimate',
      'title_en': 'BCG range is a study estimate',
      'body_ennl': "The EUR 25 billion midpoint is illustrative, not measured 2026 net welfare damage. BCG's 2024 "
                   'potential estimate excludes some substitution and implementation constraints.',
      'body_nl': "The EUR 25 billion midpoint is illustrative, not measured 2026 net welfare damage. BCG's 2024 potential "
                 'estimate excludes some substitution and implementation constraints.',
      'body_en': "The EUR 25 billion midpoint is illustrative, not measured 2026 net welfare damage. BCG's 2024 potential "
                 'estimate excludes some substitution and implementation constraints.'},
     {'id': 'CMP-GW',
      'claim_id': 'CNG-02',
      'badge': 'EVIDENCE SCOPE',
      'kpi': '15,498 requests',
      'sub_kpi': '9.986 GW regional demand',
      'title_ennl': 'Queue rights are not peak load',
      'title_nl': 'Queue rights are not peak load',
      'title_en': 'Queue rights are not peak load',
      'body_ennl': 'LAN H1 2026: regional demand 9.986 GW; TenneT demand 34.2 GW and feed-in 26.1 GW. No verified '
                   'net-demand deduction or peak-load equivalent is available.',
      'body_nl': 'LAN H1 2026: regional demand 9.986 GW; TenneT demand 34.2 GW and feed-in 26.1 GW. No verified net-demand '
                 'deduction or peak-load equivalent is available.',
      'body_en': 'LAN H1 2026: regional demand 9.986 GW; TenneT demand 34.2 GW and feed-in 26.1 GW. No verified net-demand '
                 'deduction or peak-load equivalent is available.'},
     {'id': 'CMP-HOMES',
      'claim_id': 'CNG-11',
      'badge': 'EVIDENCE SCOPE',
      'kpi': '>85,000 homes',
      'sub_kpi': 'Enexis September 2026 report',
      'title_ennl': 'Homes without immediate capacity',
      'title_nl': 'Homes without immediate capacity',
      'title_en': 'Homes without immediate capacity',
      'body_ennl': 'Enexis reported over 85,000 new-build homes without immediate connection capacity. The former national '
                   '180,000 extrapolation is unverified.',
      'body_nl': 'Enexis reported over 85,000 new-build homes without immediate connection capacity. The former national '
                 '180,000 extrapolation is unverified.',
      'body_en': 'Enexis reported over 85,000 new-build homes without immediate connection capacity. The former national '
                 '180,000 extrapolation is unverified.'},
     {'id': 'CMP-PARETO',
      'claim_id': 'CNG-03',
      'badge': 'EVIDENCE SCOPE',
      'kpi': '12 selected records',
      'sub_kpi': '78.8% of demand-flex MWh',
      'title_ennl': 'Annual energy concentration',
      'title_nl': 'Annual energy concentration',
      'title_en': 'Annual energy concentration',
      'body_ennl': 'Selected records account for 461.9 GWh of 586.18 GWh demand-flex energy. Equivalent hours do not '
                   'establish event duration, recharge windows or a physical flexibility cap.',
      'body_nl': 'Selected records account for 461.9 GWh of 586.18 GWh demand-flex energy. Equivalent hours do not '
                 'establish event duration, recharge windows or a physical flexibility cap.',
      'body_en': 'Selected records account for 461.9 GWh of 586.18 GWh demand-flex energy. Equivalent hours do not '
                 'establish event duration, recharge windows or a physical flexibility cap.'}]

    return {
        "dataset_id": "nl_congestion_scale_and_cost_bento",
        "evidence_status": "illustrative_trajectories_with_separate_source_ledger",
        "evidence_note": "Annual cost, queue, regional, seasonal and relief paths are authored scenarios; postcode percentages are an unreproduced historical snapshot. No net physical backlog is established.",
        "version": "2.2.0",
        "households_nl_millions": 8.40,
        "national_kpis": NATIONAL_KPIS,
        "damage_channels": ECONOMIC_DAMAGE_CHANNELS,
        "regional_profiles": REGIONAL_DAMAGE_PROFILES,
        "history_series": history_series,
        "pc6_quadrants": pc6_quadrants,
        "unit_ledger": unit_ledger,
        "seasonal_waves": seasonal_waves,
        "regional_trajectories": regional_trajectories,
        "capsule_yields": capsule_yields,
        "scale_comparators": scale_comparators,
        "evidence_ledger": CONGESTION_EVIDENCE_LEDGER,
    }
