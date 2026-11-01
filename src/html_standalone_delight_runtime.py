"""
Shared Universal 50-Item Product Delight, Physics Motion & Power-User Runtime
(`D-01` .. `D-50`) for standalone pages (`start.html`, `grid_congestion_3d.html`, and `energy_market_nl.html`).

Strict CSP & Safety Invariants:
  - Zero external CDNs, zero `eval()`, zero `new Function()`, zero string `setTimeout()`.
  - Zero inline HTML event handlers (`onclick`, `oninput`, `onchange`, `onerror`, etc.).
  - Every animation routes through `canAnimate()` (`WCAG 2.3.3` `prefers-reduced-motion: reduce`)
    and `TimerRegistry` (`0` leaked timers on teardown).
"""

from __future__ import annotations

STANDALONE_EXTRA_DELIGHT_CSS = r"""
/* ==========================================================================
   SHARED STANDALONE DELIGHT & ERGONOMICS EXTENSIONS (D-05 .. D-48)
   ========================================================================== */
button,
input,
select,
textarea {
  font-family: inherit;
  color: inherit;
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

.btn-chip {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 5px;
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 5px 10px;
  font-size: 11.8px;
  font-weight: 600;
  line-height: 1.25;
  color: var(--fg-soft);
  cursor: pointer;
  white-space: nowrap;
  transition:
    border-color var(--dur-fast) var(--ease-out-expo),
    color var(--dur-fast) var(--ease-out-expo),
    background var(--dur-fast) var(--ease-out-expo),
    box-shadow var(--dur-fast) var(--ease-out-expo);
}
.btn-chip:hover {
  border-color: var(--border-strong);
  color: var(--fg);
  background: var(--card-elev);
}
.btn-chip.active {
  background: rgba(59, 130, 246, 0.14);
  border-color: rgba(59, 130, 246, 0.38);
  color: var(--blue-text);
  font-weight: 650;
}

.badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 2px 7px;
  border-radius: 999px;
  font-size: 10.5px;
  font-weight: 700;
  line-height: 1.3;
  background: var(--subcard);
  border: 1px solid var(--border);
  color: var(--fg-soft);
  white-space: nowrap;
}
.badge-blue {
  background: rgba(59, 130, 246, 0.14);
  border-color: rgba(59, 130, 246, 0.32);
  color: var(--blue-text);
}
.badge-red {
  background: rgba(239, 68, 68, 0.14);
  border-color: rgba(239, 68, 68, 0.32);
  color: var(--red-text);
}
.badge-amber {
  background: rgba(245, 158, 11, 0.14);
  border-color: rgba(245, 158, 11, 0.32);
  color: var(--amber-text);
}
.badge-emerald {
  background: rgba(16, 185, 129, 0.14);
  border-color: rgba(16, 185, 129, 0.32);
  color: var(--emerald-text);
}

.subcard {
  background: var(--subcard);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 10px 12px;
}

.ctrl-input {
  padding: 5px 9px;
  border-radius: 7px;
  border: 1px solid var(--border-strong);
  background: var(--subcard);
  color: var(--fg);
  font-size: 12px;
}

.grid-2 {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}

.w-full { width: 100%; }
.font-bold { font-weight: 700; }
.font-semibold { font-weight: 600; }
.text-xs { font-size: 11.5px; }
.text-sm { font-size: 12.5px; }
.text-muted { color: var(--muted); }
.text-red { color: var(--red-text); }
.mt-1 { margin-top: 4px; }
.mb-1 { margin-bottom: 4px; }
.mb-2 { margin-bottom: 8px; }
.mb-3 { margin-bottom: 12px; }
.p-2 { padding: 8px; }
.pb-2 { padding-bottom: 8px; }

.filter-toolbar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 14px;
}

.pill-group-flip,
[data-flip-group] {
  position: relative;
}

.pill-group-flip {
  display: inline-flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 4px;
  padding: 3px;
  border-radius: 9px;
  background: var(--subcard);
  border: 1px solid var(--border);
}

.pill-group-flip .flip-glider,
[data-flip-group] > .flip-glider {
  position: absolute;
  top: 0;
  left: 0;
  border-radius: 6px;
  background: rgba(59, 130, 246, 0.14);
  border: 1px solid rgba(59, 130, 246, 0.34);
  pointer-events: none;
  z-index: 0;
  opacity: 0;
}

.pill-group-flip > button,
[data-flip-group] > button {
  position: relative;
  z-index: 1;
}

.inline-filter-wrap {
  position: relative;
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.inline-filter-input {
  padding: 6px 11px;
  border-radius: 8px;
  border: 1px solid var(--border-strong);
  background: var(--card);
  color: var(--fg);
  font-size: 12.5px;
  min-width: 190px;
  transition: border-color var(--dur-fast) var(--ease-out-expo), box-shadow var(--dur-fast) var(--ease-out-expo);
}

.inline-filter-input:focus {
  outline: none;
  border-color: var(--blue);
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.18);
}

.coord-telemetry-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 3px 9px;
  border-radius: 999px;
  font-size: 10.8px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-variant-numeric: tabular-nums;
  background: var(--card);
  border: 1px solid var(--border);
  color: var(--muted);
}

[data-spotlight] {
  position: relative;
  --mx: 50%;
  --my: 50%;
}

[data-spotlight]::after {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: inherit;
  pointer-events: none;
  opacity: 0;
  transition: opacity var(--dur-med) var(--ease-out-expo);
  background: radial-gradient(
    360px circle at var(--mx, 50%) var(--my, 50%),
    rgba(59, 130, 246, 0.085),
    transparent 68%
  );
}

[data-spotlight]:hover::after {
  opacity: 1;
}

.prov-discovery-pulse {
  stroke: var(--blue) !important;
  stroke-width: 2.6px !important;
  fill-opacity: 1 !important;
}

.card-discovery-pulse {
  border-color: var(--blue) !important;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.24), var(--shadow) !important;
}

/* Pro-Max Typographic Balance, Tabular Metrics, Hairline Depth & Non-Obscured Focus */
h1,
h2,
h3,
h4,
.hero-monumental-h1,
.section-h2,
.hud-h2,
.module-title {
  text-wrap: balance;
}

p,
.hero-lead-prose,
.section-sub,
.module-desc,
.chapter-narrative {
  text-wrap: pretty;
}

.ellipsis-guard {
  display: inline-block;
  max-width: 100%;
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  vertical-align: bottom;
}

.mono,
.badge,
.proof-cell-num,
.tel-val,
.pin-tele,
kbd {
  font-variant-numeric: tabular-nums;
}

:focus-visible {
  outline: 2px solid var(--blue);
  outline-offset: 2px;
  scroll-margin-top: 84px;
}

[data-studio-mode="dark"] .s-card,
[data-studio-mode="dark"] .module-launch-card,
[data-studio-mode="dark"] .doc-card,
[data-studio-mode="dark"] .hud-side-panel,
[data-studio-mode="dark"] .hud-topbar {
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.055), var(--shadow);
}

/* Strictly scoped mobile tap-target, >=8px touch spacing & zero-overflow isolation (D-41) */
@media (max-width: 960px) {
  html, body {
    overflow-x: hidden;
    max-width: 100vw;
  }
  .utility-actions,
  .prov-pill-strip,
  .pill-group-flip,
  .actor-grid,
  .mit-list {
    gap: 8px;
  }
  .btn-chip,
  .lang-btn,
  .copy-chip,
  .prov-jump-pill,
  .chapter-btn,
  .mit-toggle,
  .actor-chip,
  .inline-filter-input,
  .omnibox-input {
    min-height: 44px;
    min-width: 44px;
  }
  .inline-filter-input {
    width: 100%;
    min-width: 0;
  }
}
"""


def build_standalone_modals_html(
    shortcut_cards_html: str,
    scope_active_label: str = "Scope: Active Filtered View",
    scope_all_label: str = "Scope: Full Audited Dataset",
) -> str:
    return f"""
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

  <!-- D-21: CONTEXT-AWARE RICH TOAST NOTIFICATION STACK -->
  <div id="toast-stack" role="status" aria-live="polite" aria-atomic="true"></div>

  <!-- D-12: KEYBOARD SHORTCUT CHEAT-SHEET MODAL -->
  <div id="shortcut-modal" class="modal-backdrop hidden" aria-hidden="true">
    <div class="modal-panel" role="dialog" aria-modal="true" aria-labelledby="shortcut-modal-title">
      <div class="flex items-center justify-between mb-3 pb-2" style="border-bottom:1px solid var(--border);">
        <div>
          <h2 id="shortcut-modal-title">Keyboard Shortcuts &amp; Power-User Controls</h2>
          <p class="text-xs text-muted">Single-key shortcuts never hijack browser modifiers (<code>Ctrl+R</code>, <code>Cmd+T</code>) or text inputs.</p>
        </div>
        <button type="button" class="btn-chip" data-action="close-modal" data-modal="shortcut-modal" aria-label="Close Shortcuts Modal">&times; Close</button>
      </div>
      <div class="grid-2 text-xs">
        {shortcut_cards_html}
      </div>
    </div>
  </div>

  <!-- D-17 & D-31: CURATED 5-THEME APPEARANCE PICKER -->
  <div id="theme-picker-modal" class="modal-backdrop hidden" aria-hidden="true">
    <div class="modal-panel" style="max-width:620px;" role="dialog" aria-modal="true" aria-labelledby="theme-modal-title">
      <div class="flex items-center justify-between mb-3 pb-2" style="border-bottom:1px solid var(--border);">
        <div>
          <h2 id="theme-modal-title">Appearance Studio Theme</h2>
          <p class="text-xs text-muted">Persisted in localStorage and synchronized across all pages in the research suite.</p>
        </div>
        <button type="button" class="btn-chip" data-action="close-modal" data-modal="theme-picker-modal" aria-label="Close Theme Picker">&times; Close</button>
      </div>

      <div class="grid-2" role="radiogroup" aria-label="Select Studio Theme" data-roving-group="themes">
        <button type="button" role="radio" aria-checked="true" tabindex="0" class="theme-option-card"
                data-action="pick-studio-theme" data-theme-option="academic-light">
          <div class="flex items-center justify-between w-full">
            <strong class="text-sm">Editorial Daylight</strong>
            <span class="badge badge-blue">Light</span>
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
          <span class="text-xs text-muted">Calm neutral charcoal control-room surface.</span>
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
          <h2 id="export-modal-title">Multi-Format Export &amp; Scenario Import Studio</h2>
          <p class="text-xs text-muted">100% offline export across JSON, RFC-4180 CSV, Markdown, CSS/W3C Tokens, SVG &amp; Standalone HTML.</p>
        </div>
        <button type="button" class="btn-chip" data-action="close-modal" data-modal="export-studio-modal" aria-label="Close Export Studio">&times; Close</button>
      </div>

      <div class="flex flex-wrap items-center justify-between gap-2 mb-2">
        <div class="pill-group-flip" data-flip-group="export-formats" role="group" aria-label="Select Export Format">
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
            <option value="active">{scope_active_label}</option>
            <option value="all">{scope_all_label}</option>
          </select>
        </div>
      </div>

      <div class="flex flex-wrap items-center justify-between gap-2 mb-2 text-xs">
        <span id="export-byte-badge" class="badge mono">export_active.json</span>
        <div class="flex gap-2">
          <button type="button" class="btn-chip" data-action="copy-export-preview">Copy Code</button>
          <button type="button" class="btn-chip active" data-action="download-export-preview">Download File</button>
        </div>
      </div>

      <pre id="export-code-preview" class="code-preview-box mb-3" tabindex="0" aria-label="Live Export Code Preview"></pre>

      <!-- D-26: DRAG-AND-DROP SCENARIO / FILTER DROPZONE -->
      <div id="scenario-dropzone" class="dropzone-box" role="button" tabindex="0" data-action="trigger-file-input"
           aria-label="Drop a .json scenario bundle or .csv filter list (max 2 MB), or click to browse">
        <input id="scenario-file-input" type="file" accept=".json,.csv" class="hidden" />
        <div class="text-xs font-semibold">Drop a Scenario <code>.json</code> or Filter <code>.csv</code> here, or click to browse</div>
        <div class="text-xs text-muted mt-1">Validated client-side (&le; 2.0 MB, non-destructive with 1-click Undo; primary datasets remain frozen).</div>
      </div>
    </div>
  </div>
"""


STANDALONE_DELIGHT_CORE_JS = r"""
    // =========================================================================
    // SHARED UNIVERSAL 50-ITEM DELIGHT & PHYSICS MOTION CORE (D-01 .. D-48)
    // =========================================================================
    function deepFreezeDataset(arrOrObj) {
      if (!arrOrObj || typeof arrOrObj !== 'object') return arrOrObj;
      if (Array.isArray(arrOrObj)) {
        arrOrObj.forEach(item => deepFreezeDataset(item));
      } else {
        Object.values(arrOrObj).forEach(val => {
          if (val && typeof val === 'object' && !Object.isFrozen(val)) {
            deepFreezeDataset(val);
          }
        });
      }
      return Object.freeze(arrOrObj);
    }

    // D-44: Deterministic Timer, rAF & Temporary Listener Registry
    const TimerRegistry = (() => {
      const timers = new Map();
      const intervals = new Map();
      const frames = new Map();
      const listeners = [];
      let seq = 0;

      function setTimer(fn, delayMs, scope = 'global') {
        if (typeof fn !== 'function') return 0;
        const id = ++seq;
        const handle = setTimeout(() => {
          timers.delete(id);
          fn();
        }, Math.max(0, Number(delayMs) || 0));
        timers.set(id, { handle, scope });
        return id;
      }

      function clearTimer(id) {
        const entry = timers.get(id);
        if (entry) {
          clearTimeout(entry.handle);
          timers.delete(id);
        }
      }

      function requestFrame(fn, scope = 'global') {
        if (typeof fn !== 'function') return 0;
        if (typeof window === 'undefined' || typeof window.requestAnimationFrame !== 'function') {
          fn(typeof performance !== 'undefined' ? performance.now() : Date.now());
          return 0;
        }
        const id = ++seq;
        const handle = window.requestAnimationFrame((ts) => {
          frames.delete(id);
          fn(ts);
        });
        frames.set(id, { handle, scope });
        return id;
      }

      function cancelFrame(id) {
        const entry = frames.get(id);
        if (entry && typeof window !== 'undefined' && typeof window.cancelAnimationFrame === 'function') {
          window.cancelAnimationFrame(entry.handle);
        }
        frames.delete(id);
      }

      function addTempListener(target, type, handler, options, scope = 'global') {
        if (!target || typeof target.addEventListener !== 'function') return () => {};
        target.addEventListener(type, handler, options);
        const rec = { target, type, handler, options, scope };
        listeners.push(rec);
        return () => {
          try { target.removeEventListener(type, handler, options); } catch (_) {}
          const idx = listeners.indexOf(rec);
          if (idx >= 0) listeners.splice(idx, 1);
        };
      }

      function clearScope(scope) {
        for (const [id, entry] of Array.from(timers.entries())) {
          if (entry.scope === scope) {
            clearTimeout(entry.handle);
            timers.delete(id);
          }
        }
        for (const [id, entry] of Array.from(intervals.entries())) {
          if (entry.scope === scope) {
            clearInterval(entry.handle);
            intervals.delete(id);
          }
        }
        for (const [id, entry] of Array.from(frames.entries())) {
          if (entry.scope === scope) {
            if (typeof window !== 'undefined' && typeof window.cancelAnimationFrame === 'function') {
              window.cancelAnimationFrame(entry.handle);
            }
            frames.delete(id);
          }
        }
        for (let i = listeners.length - 1; i >= 0; i--) {
          if (listeners[i].scope === scope) {
            const rec = listeners[i];
            try { rec.target.removeEventListener(rec.type, rec.handler, rec.options); } catch (_) {}
            listeners.splice(i, 1);
          }
        }
      }

      const teardownHooks = [];
      function onTeardown(fn) {
        if (typeof fn === 'function') teardownHooks.push(fn);
      }

      function teardownAll() {
        for (const entry of timers.values()) clearTimeout(entry.handle);
        timers.clear();
        for (const entry of intervals.values()) clearInterval(entry.handle);
        intervals.clear();
        if (typeof window !== 'undefined' && typeof window.cancelAnimationFrame === 'function') {
          for (const entry of frames.values()) window.cancelAnimationFrame(entry.handle);
        }
        frames.clear();
        while (listeners.length) {
          const rec = listeners.pop();
          try { rec.target.removeEventListener(rec.type, rec.handler, rec.options); } catch (_) {}
        }
        teardownHooks.forEach(fn => { try { fn(); } catch (_) {} });
      }

      function activeCount() {
        return timers.size + intervals.size + frames.size + listeners.length;
      }

      return { setTimer, clearTimer, requestFrame, cancelFrame, addTempListener, clearScope, teardownAll, onTeardown, activeCount };
    })();

    // D-43: Monotonic Async Request-ID Race Guard
    const AsyncGuard = (() => {
      const state = { latestReqId: 0, channels: Object.create(null) };
      return {
        state,
        next(channel = 'default') {
          const reqId = ++state.latestReqId;
          state.channels[channel] = reqId;
          return reqId;
        },
        isCurrent(reqId, channel = 'default') {
          return state.channels[channel] === reqId;
        }
      };
    })();

    // D-01 & D-46: Centralized Motion Adapter & WCAG 2.3.3 canAnimate() Guard
    const SPRING_DEFAULT = Object.freeze({ type: 'spring', stiffness: 290, damping: 24, mass: 1 });
    const SPRING_SNAPPY  = Object.freeze({ type: 'spring', stiffness: 390, damping: 28, mass: 0.9 });
    const SPRING_POP     = Object.freeze({ type: 'spring', stiffness: 420, damping: 18, mass: 0.85 });

    function canAnimate() {
      if (typeof window === 'undefined' || typeof document === 'undefined') return false;
      if (window.__FORCE_REDUCED_MOTION__ === true) return false;
      if (document.documentElement && document.documentElement.getAttribute('data-reduced-motion') === 'true') {
        return false;
      }
      if (typeof window.matchMedia === 'function') {
        try {
          const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
          if (mq && mq.matches) return false;
        } catch (_) {}
      }
      return typeof window.requestAnimationFrame === 'function';
    }

    function resolveElements(target) {
      if (!target) return [];
      if (typeof target === 'string') {
        if (typeof document === 'undefined' || !document.querySelectorAll) return [];
        return Array.from(document.querySelectorAll(target));
      }
      if (Array.isArray(target)) return target.filter(Boolean);
      if (typeof NodeList !== 'undefined' && target instanceof NodeList) return Array.from(target);
      if (typeof target === 'object' && target.nodeType === 1) return [target];
      return [];
    }

    function finalKeyframeVal(v) {
      return Array.isArray(v) ? v[v.length - 1] : v;
    }

    function startKeyframeVal(v, fallback) {
      return Array.isArray(v) && v.length > 0 ? v[0] : fallback;
    }

    function evalUnderdampedSpring(tSec, stiffness = 290, damping = 24, mass = 1) {
      if (tSec <= 0) return 0;
      const w0 = Math.sqrt(stiffness / mass);
      const zeta = damping / (2 * Math.sqrt(stiffness * mass));
      if (zeta < 1) {
        const wd = w0 * Math.sqrt(1 - zeta * zeta);
        const env = Math.exp(-zeta * w0 * tSec);
        return 1 - env * (Math.cos(wd * tSec) + ((zeta * w0) / wd) * Math.sin(wd * tSec));
      }
      const env = Math.exp(-w0 * tSec);
      return 1 - env * (1 + w0 * tSec);
    }

    function composeGpuTransform(tx, ty, sc, sx = 1) {
      const x = Math.abs(tx) < 0.01 ? 0 : tx;
      const y = Math.abs(ty) < 0.01 ? 0 : ty;
      const s = Math.abs(sc - 1) < 0.001 ? 1 : sc;
      const xScale = Math.abs(sx - 1) < 0.001 ? 1 : sx;
      if (x === 0 && y === 0 && s === 1 && xScale === 1) return '';
      const scalePart = xScale === 1
        ? `scale(${s.toFixed(4)})`
        : (s === 1 ? `scaleX(${xScale.toFixed(4)})` : `scale(${(s * xScale).toFixed(4)}, ${s.toFixed(4)})`);
      return `translate3d(${x.toFixed(2)}px, ${y.toFixed(2)}px, 0) ${scalePart}`;
    }

    function applyFinalStaticState(els, keyframes) {
      if (!keyframes || typeof keyframes !== 'object') return;
      els.forEach(el => {
        if (!el || !el.style) return;
        if ('opacity' in keyframes) el.style.opacity = String(finalKeyframeVal(keyframes.opacity));
        if ('width' in keyframes) el.style.width = typeof finalKeyframeVal(keyframes.width) === 'number' ? `${finalKeyframeVal(keyframes.width)}px` : String(finalKeyframeVal(keyframes.width));
        if ('height' in keyframes) el.style.height = typeof finalKeyframeVal(keyframes.height) === 'number' ? `${finalKeyframeVal(keyframes.height)}px` : String(finalKeyframeVal(keyframes.height));
        const fx = 'x' in keyframes ? Number(finalKeyframeVal(keyframes.x)) : 0;
        const fy = 'y' in keyframes ? Number(finalKeyframeVal(keyframes.y)) : 0;
        const fs = 'scale' in keyframes ? Number(finalKeyframeVal(keyframes.scale)) : 1;
        const fsx = 'scaleX' in keyframes ? Number(finalKeyframeVal(keyframes.scaleX)) : 1;
        if ('x' in keyframes || 'y' in keyframes || 'scale' in keyframes || 'scaleX' in keyframes) {
          el.style.transform = composeGpuTransform(fx, fy, fs, fsx);
        }
        el.style.willChange = '';
      });
    }

    const RawMotion = (typeof window !== 'undefined' && window.Motion) ? window.Motion : null;

    const M = (() => {
      const isFramerMotion = Boolean(RawMotion && typeof RawMotion.animate === 'function');
      const version = (RawMotion && RawMotion.version) ? String(RawMotion.version) : 'builtin-spring';
      const engine = (RawMotion && RawMotion.engine) ? String(RawMotion.engine) : (isFramerMotion ? 'framer-motion/dom' : 'builtin-spring');
      const activeMotionSet = new Set();
      const activeElScopeMap = new WeakMap();

      function stopAll() {
        for (const ctrl of Array.from(activeMotionSet)) {
          try { if (ctrl && typeof ctrl.stop === 'function') ctrl.stop(); } catch (_) {}
        }
        activeMotionSet.clear();
      }
      TimerRegistry.onTeardown(stopAll);

      function clamp(min, max, v) {
        if (RawMotion && typeof RawMotion.clamp === 'function') return RawMotion.clamp(min, max, v);
        return Math.min(max, Math.max(min, v));
      }

      function transform(value, inputRange, outputRange) {
        if (RawMotion && typeof RawMotion.transform === 'function') {
          try { return RawMotion.transform(value, inputRange, outputRange); } catch (_) {}
        }
        if (!Array.isArray(inputRange) || !Array.isArray(outputRange) || inputRange.length < 2) return outputRange[0] || 0;
        const n = Math.min(inputRange.length, outputRange.length);
        if (value <= inputRange[0]) return outputRange[0];
        if (value >= inputRange[n - 1]) return outputRange[n - 1];
        for (let i = 0; i < n - 1; i++) {
          const a = inputRange[i], b = inputRange[i + 1];
          if (value >= a && value <= b) {
            const t = b === a ? 0 : (value - a) / (b - a);
            return outputRange[i] + t * (outputRange[i + 1] - outputRange[i]);
          }
        }
        return outputRange[n - 1];
      }

      function stagger(step = 0.035, opts = {}) {
        const startDelay = Number(opts.startDelay ?? opts.start ?? 0);
        if (RawMotion && typeof RawMotion.stagger === 'function') {
          try { return RawMotion.stagger(step, { ...opts, startDelay }); } catch (_) {}
        }
        return (index) => startDelay + index * step;
      }

      function spring(opts = {}) {
        if (RawMotion && typeof RawMotion.spring === 'function') {
          try { return RawMotion.spring(opts); } catch (_) {}
        }
        return {
          next(tMs) {
            const kfs = Array.isArray(opts.keyframes) ? opts.keyframes : [0, 1];
            const p = evalUnderdampedSpring(tMs / 1000, opts.stiffness || 290, opts.damping || 24, opts.mass || 1);
            return { done: tMs >= 900, value: kfs[0] + (kfs[kfs.length - 1] - kfs[0]) * p };
          }
        };
      }

      function hover(target, onHoverStart) {
        if (!canAnimate() || typeof onHoverStart !== 'function') return () => {};
        if (RawMotion && typeof RawMotion.hover === 'function' && typeof Element !== 'undefined') {
          try {
            const cancel = RawMotion.hover(target, onHoverStart);
            return typeof cancel === 'function' ? cancel : () => {};
          } catch (_) {}
        }
        return () => {};
      }

      function press(target, onPressStart) {
        if (!canAnimate() || typeof onPressStart !== 'function') return () => {};
        if (RawMotion && typeof RawMotion.press === 'function' && typeof Element !== 'undefined') {
          try {
            const cancel = RawMotion.press(target, onPressStart);
            return typeof cancel === 'function' ? cancel : () => {};
          } catch (_) {}
        }
        return () => {};
      }

      function motionValue(initial) {
        if (RawMotion && typeof RawMotion.motionValue === 'function') {
          try { return RawMotion.motionValue(initial); } catch (_) {}
        }
        let cur = initial;
        const subs = new Set();
        return {
          get: () => cur,
          set(v) { cur = v; subs.forEach(fn => fn(cur)); },
          on(ev, fn) {
            if (ev === 'change' && typeof fn === 'function') {
              subs.add(fn);
              return () => subs.delete(fn);
            }
            return () => {};
          }
        };
      }

      function animate(target, keyframes, opts = {}) {
        if (typeof target === 'number' && typeof keyframes === 'number') {
          const from = target, to = keyframes;
          const cfg = opts || {};
          const cbUpdate = typeof cfg.onUpdate === 'function' ? cfg.onUpdate : () => {};
          const cbDone = typeof cfg.onComplete === 'function' ? cfg.onComplete : () => {};
          if (!canAnimate() || Math.abs(to - from) < 1e-9) {
            cbUpdate(to);
            cbDone();
            return { stop() {}, finished: Promise.resolve() };
          }
          if (RawMotion && typeof RawMotion.animate === 'function' && (typeof Element !== 'undefined' || typeof requestAnimationFrame === 'function')) {
            try {
              const { scope: _sc, onComplete: _oc, ...fmNumOpts } = cfg;
              const ctrl = RawMotion.animate(from, to, {
                type: cfg.type || 'spring',
                stiffness: cfg.stiffness || 310,
                damping: cfg.damping || 26,
                mass: cfg.mass || 0.9,
                duration: cfg.duration || 0.38,
                ...fmNumOpts,
                onUpdate: cbUpdate
              });
              activeMotionSet.add(ctrl);
              const done = ctrl && ctrl.finished ? Promise.resolve(ctrl.finished) : Promise.resolve();
              done.finally(() => {
                activeMotionSet.delete(ctrl);
                cbDone();
              });
              return {
                stop() { activeMotionSet.delete(ctrl); if (ctrl && typeof ctrl.stop === 'function') ctrl.stop(); },
                finished: done
              };
            } catch (_) {}
          }
          const durMs = Math.max(80, (Number(cfg.duration) || 0.42) * 1000);
          const startTs = typeof performance !== 'undefined' ? performance.now() : Date.now();
          let stopped = false;
          let frameId = 0;
          let resolveDone;
          const finished = new Promise(res => { resolveDone = res; });
          const stepFn = (now) => {
            if (stopped) return;
            const elapsed = Math.max(0, now - startTs);
            const p = Math.min(1, elapsed / durMs);
            const eased = cfg.type === 'spring'
              ? evalUnderdampedSpring(elapsed / 1000, cfg.stiffness || 290, cfg.damping || 24, cfg.mass || 1)
              : (1 - Math.pow(1 - p, 3));
            cbUpdate(p >= 1 ? to : (from + (to - from) * eased));
            if (p < 1) {
              frameId = TimerRegistry.requestFrame(stepFn, cfg.scope || 'counter');
            } else {
              cbDone();
              resolveDone();
            }
          };
          frameId = TimerRegistry.requestFrame(stepFn, cfg.scope || 'counter');
          return {
            stop() { stopped = true; TimerRegistry.cancelFrame(frameId); resolveDone(); },
            finished
          };
        }

        const els = resolveElements(target);
        const cbDone = typeof opts.onComplete === 'function' ? opts.onComplete : null;
        if (!els.length) {
          if (cbDone) cbDone();
          return { stop() {}, finished: Promise.resolve() };
        }

        if (!canAnimate()) {
          applyFinalStaticState(els, keyframes);
          if (cbDone) cbDone();
          return { stop() {}, finished: Promise.resolve() };
        }

        const scopeKey = opts.scope || 'motion';
        els.forEach(el => {
          const map = activeElScopeMap.get(el);
          if (map && map[scopeKey]) {
            try { map[scopeKey].stop(); } catch (_) {}
            delete map[scopeKey];
          }
        });

        if (RawMotion && typeof RawMotion.animate === 'function' && typeof Element !== 'undefined' && els[0] instanceof Element) {
          try {
            const { scope: _timerScope, onComplete: _userDone, ...fmOpts } = opts;
            els.forEach(el => { if (el.style) el.style.willChange = 'transform, opacity'; });
            const ctrl = RawMotion.animate(els, keyframes, fmOpts);
            activeMotionSet.add(ctrl);
            els.forEach(el => {
              let map = activeElScopeMap.get(el);
              if (!map) { map = Object.create(null); activeElScopeMap.set(el, map); }
              map[scopeKey] = ctrl;
            });
            const done = ctrl && ctrl.finished ? Promise.resolve(ctrl.finished) : Promise.resolve();
            done.finally(() => {
              activeMotionSet.delete(ctrl);
              els.forEach(el => {
                if (el.style) el.style.willChange = '';
                const map = activeElScopeMap.get(el);
                if (map && map[scopeKey] === ctrl) delete map[scopeKey];
              });
              if (cbDone) cbDone();
            });
            return {
              stop: () => {
                activeMotionSet.delete(ctrl);
                if (ctrl && typeof ctrl.stop === 'function') ctrl.stop();
              },
              finished: done
            };
          } catch (_) {}
        }

        const isSpring = (opts.type || 'spring') === 'spring' && !Array.isArray(keyframes.x && keyframes.x.length > 2 ? keyframes.x : null);
        const durMs = opts.duration ? opts.duration * 1000 : (isSpring ? 460 : 280);
        const delayFn = typeof opts.delay === 'function' ? opts.delay : (() => (Number(opts.delay) || 0));
        const scope = opts.scope || 'motion';
        const startTs = typeof performance !== 'undefined' ? performance.now() : Date.now();
        let stopped = false;
        let frameId = 0;
        let resolveDone;
        const finished = new Promise(res => { resolveDone = res; });

        const states = els.map((el, idx) => {
          const stObj = {
            el,
            delayMs: Math.max(0, delayFn(idx, els.length) * 1000),
            op0: 'opacity' in keyframes ? Number(startKeyframeVal(keyframes.opacity, parseFloat(el.style.opacity || '1'))) : null,
            op1: 'opacity' in keyframes ? Number(finalKeyframeVal(keyframes.opacity)) : null,
            xArr: Array.isArray(keyframes.x) ? keyframes.x.map(Number) : ('x' in keyframes ? [0, Number(keyframes.x)] : null),
            yArr: Array.isArray(keyframes.y) ? keyframes.y.map(Number) : ('y' in keyframes ? [0, Number(keyframes.y)] : null),
            sArr: Array.isArray(keyframes.scale) ? keyframes.scale.map(Number) : ('scale' in keyframes ? [1, Number(keyframes.scale)] : null),
            sxArr: Array.isArray(keyframes.scaleX) ? keyframes.scaleX.map(Number) : ('scaleX' in keyframes ? [1, Number(keyframes.scaleX)] : null),
            w0: Array.isArray(keyframes.width) ? Number(keyframes.width[0]) : null,
            w1: 'width' in keyframes ? Number(finalKeyframeVal(keyframes.width)) : null,
            h0: Array.isArray(keyframes.height) ? Number(keyframes.height[0]) : null,
            h1: 'height' in keyframes ? Number(finalKeyframeVal(keyframes.height)) : null
          };
          if (el.style) {
            el.style.willChange = 'transform, opacity';
            if (stObj.op0 !== null) el.style.opacity = stObj.op0.toFixed(3);
            if (stObj.xArr || stObj.yArr || stObj.sArr || stObj.sxArr) {
              const tx0 = stObj.xArr ? stObj.xArr[0] : 0;
              const ty0 = stObj.yArr ? stObj.yArr[0] : 0;
              const sc0 = stObj.sArr ? stObj.sArr[0] : 1;
              const sx0 = stObj.sxArr ? stObj.sxArr[0] : 1;
              el.style.transform = composeGpuTransform(tx0, ty0, sc0, sx0);
            }
          }
          return stObj;
        });

        function sampleArray(arr, p, springVal, useSp) {
          if (!arr) return null;
          if (arr.length === 2 && useSp) return arr[0] + (arr[1] - arr[0]) * springVal;
          const scaled = clamp(0, 1, p) * (arr.length - 1);
          const idx = Math.min(arr.length - 2, Math.floor(scaled));
          const frac = scaled - idx;
          return arr[idx] + (arr[idx + 1] - arr[idx]) * frac;
        }

        const tick = (now) => {
          if (stopped) return;
          let allDone = true;
          for (const st of states) {
            const localMs = now - startTs - st.delayMs;
            if (localMs < 0) {
              allDone = false;
              continue;
            }
            const p = Math.min(1, localMs / durMs);
            if (p < 1) allDone = false;
            const sp = evalUnderdampedSpring(localMs / 1000, opts.stiffness || 290, opts.damping || 24, opts.mass || 1);
            const easeP = 1 - Math.pow(1 - p, 3);
            const k = (opts.type || 'spring') === 'spring' ? sp : easeP;

            if (st.op0 !== null) {
              const op = p >= 1 ? st.op1 : clamp(0, 1, st.op0 + (st.op1 - st.op0) * easeP);
              st.el.style.opacity = op.toFixed(3);
            }
            if (st.w0 !== null && st.w1 !== null) {
              st.el.style.width = `${(p >= 1 ? st.w1 : st.w0 + (st.w1 - st.w0) * k).toFixed(1)}px`;
            }
            if (st.h0 !== null && st.h1 !== null) {
              st.el.style.height = `${(p >= 1 ? st.h1 : st.h0 + (st.h1 - st.h0) * k).toFixed(1)}px`;
            }
            if (st.xArr || st.yArr || st.sArr || st.sxArr) {
              const useSp = (opts.type || 'spring') === 'spring';
              const tx = st.xArr ? (p >= 1 ? st.xArr[st.xArr.length - 1] : sampleArray(st.xArr, p, sp, useSp && st.xArr.length === 2)) : 0;
              const ty = st.yArr ? (p >= 1 ? st.yArr[st.yArr.length - 1] : sampleArray(st.yArr, p, sp, useSp && st.yArr.length === 2)) : 0;
              const sc = st.sArr ? (p >= 1 ? st.sArr[st.sArr.length - 1] : sampleArray(st.sArr, p, sp, useSp && st.sArr.length === 2)) : 1;
              const sx = st.sxArr ? (p >= 1 ? st.sxArr[st.sxArr.length - 1] : sampleArray(st.sxArr, p, sp, useSp && st.sxArr.length === 2)) : 1;
              st.el.style.transform = composeGpuTransform(tx, ty, sc, sx);
            }
          }

          if (!allDone) {
            frameId = TimerRegistry.requestFrame(tick, scope);
          } else {
            applyFinalStaticState(els, keyframes);
            if (cbDone) cbDone();
            resolveDone();
          }
        };

        frameId = TimerRegistry.requestFrame(tick, scope);
        return {
          stop() {
            stopped = true;
            TimerRegistry.cancelFrame(frameId);
            applyFinalStaticState(els, keyframes);
            resolveDone();
          },
          finished
        };
      }

      const revealedWeak = new WeakSet();
      function inView(target, callback, opts = { amount: 0.15 }) {
        const els = resolveElements(target);
        if (!els.length) return () => {};
        if (!canAnimate() || typeof IntersectionObserver !== 'function') {
          els.forEach(el => {
            if (!revealedWeak.has(el)) {
              revealedWeak.add(el);
              el.setAttribute('data-revealed', 'true');
              callback(el);
            }
          });
          return () => {};
        }
        if (RawMotion && typeof RawMotion.inView === 'function' && typeof Element !== 'undefined' && els[0] instanceof Element) {
          try {
            const stopInView = RawMotion.inView(els, (targetEl, entry) => {
              if (!revealedWeak.has(targetEl)) {
                revealedWeak.add(targetEl);
                targetEl.setAttribute('data-revealed', 'true');
                callback(targetEl, entry);
              }
            }, { amount: opts.amount || 0.15 });
            return typeof stopInView === 'function' ? stopInView : () => {};
          } catch (_) {}
        }
        const io = new IntersectionObserver((entries) => {
          entries.forEach(entry => {
            if (entry.isIntersecting && !revealedWeak.has(entry.target)) {
              revealedWeak.add(entry.target);
              entry.target.setAttribute('data-revealed', 'true');
              io.unobserve(entry.target);
              callback(entry.target);
            }
          });
        }, { threshold: opts.amount || 0.15 });
        els.forEach(el => {
          if (!revealedWeak.has(el)) io.observe(el);
        });
        return () => io.disconnect();
      }

      function scroll(callback) {
        if (typeof window === 'undefined' || typeof document === 'undefined') return () => {};
        if (RawMotion && typeof RawMotion.scroll === 'function' && typeof Element !== 'undefined' && document.scrollingElement) {
          try {
            const stopScroll = RawMotion.scroll((prog, info) => {
              callback(clamp(0, 1, Number(prog) || 0), info);
            });
            if (typeof stopScroll === 'function') {
              TimerRegistry.onTeardown(stopScroll);
              return stopScroll;
            }
          } catch (_) {}
        }
        let ticking = false;
        const update = () => {
          ticking = false;
          const doc = document.documentElement;
          const maxScroll = Math.max(1, (doc.scrollHeight || 1) - (window.innerHeight || doc.clientHeight || 1));
          const current = window.scrollY || doc.scrollTop || 0;
          callback(clamp(0, 1, current / maxScroll));
        };
        const handleScr = () => {
          if (!ticking) {
            ticking = true;
            TimerRegistry.requestFrame(update, 'scroll-ribbon');
          }
        };
        window.addEventListener('scroll', handleScr, { passive: true });
        window.addEventListener('resize', handleScr, { passive: true });
        update();
        return () => {
          window.removeEventListener('scroll', handleScr);
          window.removeEventListener('resize', handleScr);
        };
      }

      return {
        isFramerMotion,
        version,
        engine,
        canAnimate,
        animate,
        spring,
        stagger,
        inView,
        scroll,
        hover,
        press,
        motionValue,
        transform,
        clamp,
        stopAll,
        presets: { SPRING_DEFAULT, SPRING_SNAPPY, SPRING_POP }
      };
    })();

    // Choreography Helpers (D-02, D-05, D-06, D-09, D-10)
    function cascadeReveal(selectorOrEls, scope = 'cascade') {
      const els = resolveElements(selectorOrEls).slice(0, 20);
      if (!els.length) return;
      M.animate(
        els,
        { opacity: [0, 1], y: [20, 0], scale: [0.96, 1] },
        { ...SPRING_DEFAULT, delay: M.stagger(0.035), scope }
      );
    }

    const gliderCache = new Map();
    function syncFlipGlider(groupIdOrEl, immediate = false) {
      const group = typeof groupIdOrEl === 'string'
        ? document.querySelector(`[data-flip-group="${groupIdOrEl}"]`)
        : groupIdOrEl;
      if (!group) return;
      let glider = group.querySelector(':scope > .flip-glider');
      if (!glider) {
        glider = document.createElement('span');
        glider.className = 'flip-glider';
        glider.setAttribute('aria-hidden', 'true');
        group.insertBefore(glider, group.firstChild);
      }
      const activeBtn = group.querySelector('[aria-selected="true"], .btn-chip.active, .lang-btn.active, .section-jump-btn.active');
      if (!activeBtn) {
        glider.style.opacity = '0';
        return;
      }
      const nextBox = {
        x: activeBtn.offsetLeft || 0,
        y: activeBtn.offsetTop || 0,
        w: activeBtn.offsetWidth || 0,
        h: activeBtn.offsetHeight || 0
      };
      if (nextBox.w <= 0 || nextBox.h <= 0) {
        gliderCache.set(group, nextBox);
        return;
      }
      const prevBox = gliderCache.get(group) || nextBox;
      gliderCache.set(group, nextBox);
      group.classList.add('glider-ready');
      glider.style.opacity = '1';

      if (immediate || !canAnimate() || (prevBox.x === nextBox.x && prevBox.y === nextBox.y && prevBox.w === nextBox.w)) {
        glider.style.width = `${nextBox.w}px`;
        glider.style.height = `${nextBox.h}px`;
        glider.style.transform = `translate3d(${nextBox.x}px, ${nextBox.y}px, 0)`;
        return;
      }
      M.animate(
        glider,
        { x: [prevBox.x, nextBox.x], y: [prevBox.y, nextBox.y], width: [prevBox.w, nextBox.w], height: [prevBox.h, nextBox.h] },
        { ...SPRING_SNAPPY, scope: 'glider' }
      );
    }

    function syncAllFlipGliders(immediate = false) {
      document.querySelectorAll('[data-flip-group]').forEach(g => syncFlipGlider(g, immediate));
    }

    function triggerTactilePress(el) {
      if (!el || !canAnimate()) return;
      M.animate(el, { scale: [1, 0.96, 1] }, { duration: 0.16, type: 'tween', scope: 'press' });
    }

    function triggerConfirmPop(el) {
      if (!el) return;
      M.animate(el, { scale: [1, 1.24, 0.94, 1] }, { duration: 0.34, type: 'tween', scope: 'pop' });
    }

    function triggerMicroShake(el) {
      if (!el) return;
      if (canAnimate()) {
        M.animate(el, { x: [0, -5, 5, -3, 3, 0] }, { duration: 0.32, type: 'tween', scope: 'shake' });
      } else if (el.classList) {
        el.classList.remove('is-shaking');
        el.classList.add('is-shaking');
        TimerRegistry.setTimer(() => el.classList.remove('is-shaking'), 320, 'shake');
      }
    }

    const activeCounterMap = new WeakMap();
    function animateCounter(el, targetVal, formatFn) {
      if (!el) return;
      const prevCtrl = activeCounterMap.get(el);
      if (prevCtrl && typeof prevCtrl.stop === 'function') {
        try { prevCtrl.stop(); } catch (_) {}
      }
      const prev = el.dataset && el.dataset.numVal !== undefined ? parseFloat(el.dataset.numVal) : targetVal;
      if (el.dataset) el.dataset.numVal = String(targetVal);
      const ctrl = M.animate(prev, targetVal, {
        duration: 0.38,
        type: 'spring',
        stiffness: 290,
        damping: 24,
        scope: 'counter',
        onUpdate(val) {
          el.textContent = formatFn ? formatFn(val) : Math.round(val).toLocaleString();
        }
      });
      activeCounterMap.set(el, ctrl);
      return ctrl;
    }

    function animateContentSwap(el, scope = 'content-swap') {
      if (!el || !canAnimate()) return;
      M.animate(el, { opacity: [0.38, 1], y: [6, 0] }, { ...SPRING_SNAPPY, scope });
    }

    // D-16: Non-Repeating Fisher-Yates Discovery ShuffleBag
    class ShuffleBag {
      constructor(totalCount) {
        this.totalCount = Math.max(0, Number(totalCount) || 0);
        this.bag = [];
        this.cycle = 0;
      }
      _refill() {
        this.bag = Array.from({ length: this.totalCount }, (_, i) => i);
        for (let i = this.bag.length - 1; i > 0; i--) {
          const j = Math.floor(Math.random() * (i + 1));
          const tmp = this.bag[i];
          this.bag[i] = this.bag[j];
          this.bag[j] = tmp;
        }
        this.cycle += 1;
      }
      next() {
        if (this.totalCount === 0) return -1;
        if (this.bag.length === 0) this._refill();
        return this.bag.pop();
      }
      visitedInCurrentCycle() {
        return this.bag.length === 0 && this.cycle === 0 ? 0 : (this.totalCount - this.bag.length);
      }
    }

    // D-31: Curated 5-Theme Studio Palette
    const STUDIO_THEMES = Object.freeze([
      { id: 'academic-light', mode: 'light', label: 'Editorial Daylight', swatch: '#1d4ed8', bg: '#f6f8fa' },
      { id: 'solar-paper',    mode: 'light', label: 'Archival Warm Paper', swatch: '#1e40af', bg: '#f5f2eb' },
      { id: 'control-dark',   mode: 'dark',  label: 'Graphite Slate',     swatch: '#3b82f6', bg: '#111317' },
      { id: 'nordic-slate',   mode: 'dark',  label: 'Architectural Navy', swatch: '#60a5fa', bg: '#0f1621' },
      { id: 'midnight-oled',  mode: 'dark',  label: 'Carbon Contrast',    swatch: '#60a5fa', bg: '#0a0b0e' }
    ]);
    const LANG_MODES = Object.freeze(['nl', 'en', 'en-nl']);
    const DIAGNOSTIC_MODES = Object.freeze(['off', 'luminance', 'wireframe']);

    function syncColorSchemeMeta(mode) {
      if (typeof document === 'undefined') return;
      const mcs = document.getElementById('meta-color-scheme');
      if (mcs) mcs.setAttribute('content', mode === 'light' ? 'light dark' : 'dark light');
    }

    function escapeHtml(str) {
      return String(str ?? '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
    }

    // D-21: Context-Aware Rich Toast Notifications
    let activeToastTimer = 0;
    function showRichToast({ title, detail = '', swatchColor = '#38bdf8', badge = 'INFO', undoLabel = '', undoAction = null }) {
      const stack = document.getElementById('toast-stack');
      if (!stack) return;
      TimerRegistry.clearTimer(activeToastTimer);
      stack.innerHTML = '';

      const card = document.createElement('div');
      card.className = 'toast-card';
      const safeTitle = escapeHtml(title || 'Updated');
      const safeDetail = escapeHtml(detail || '');
      const safeBadge = escapeHtml(badge || 'INFO');

      card.innerHTML =
        '<span class="toast-swatch" style="background:' + swatchColor + '; color:' + swatchColor + ';"></span>' +
        '<div style="flex:1; min-width:0;">' +
          '<div class="flex items-center gap-1">' +
            '<span class="badge badge-blue" style="font-size:9.5px; padding:1px 6px;">' + safeBadge + '</span>' +
            '<strong class="ellipsis-guard">' + safeTitle + '</strong>' +
          '</div>' +
          (safeDetail ? '<div class="text-muted ellipsis-guard" style="font-size:11px; margin-top:2px;" title="' + safeDetail + '">' + safeDetail + '</div>' : '') +
        '</div>' +
        (undoLabel && typeof undoAction === 'function' ? '<button type="button" class="copy-chip" id="toast-undo-btn">' + escapeHtml(undoLabel) + '</button>' : '') +
        '<span class="toast-progress" id="toast-prog-bar"></span>';
      stack.appendChild(card);

      if (undoLabel && typeof undoAction === 'function') {
        const uBtn = card.querySelector('#toast-undo-btn');
        if (uBtn) {
          uBtn.addEventListener('click', () => {
            TimerRegistry.clearTimer(activeToastTimer);
            stack.innerHTML = '';
            undoAction();
          });
        }
      }

      M.animate(card, { opacity: [0, 1], y: [14, 0], scale: [0.96, 1] }, { ...SPRING_SNAPPY, scope: 'toast' });
      const prog = card.querySelector('#toast-prog-bar');
      if (prog && canAnimate()) {
        prog.style.transition = 'transform 3.2s linear';
        TimerRegistry.requestFrame(() => { prog.style.transform = 'scaleX(0)'; }, 'toast');
      }

      activeToastTimer = TimerRegistry.setTimer(() => {
        M.animate(card, { opacity: [1, 0], y: [0, 8], scale: [1, 0.97] }, {
          duration: 0.18,
          type: 'tween',
          scope: 'toast',
          onComplete() { if (card.parentNode === stack) stack.removeChild(card); }
        });
      }, 3200, 'toast');
    }

    // D-07 & D-19: Modal Spring Enter/Exit + Focus Trap & Opener Restoration
    const openModalStack = [];
    function getFocusableInside(root) {
      if (!root || !root.querySelectorAll) return [];
      return Array.from(root.querySelectorAll(
        'button:not([disabled]), a[href], input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
      )).filter(el => !el.closest('.hidden'));
    }

    function openModal(modalId, explicitOpener = null) {
      const backdrop = document.getElementById(modalId);
      if (!backdrop) return;
      let opener = explicitOpener || (typeof document !== 'undefined' ? document.activeElement : null);
      const closedMenu = opener && opener.closest ? opener.closest('.workspace-menu:not([open])') : null;
      if (closedMenu) opener = closedMenu.querySelector('summary');
      const existingIdx = openModalStack.findIndex(m => m.id === modalId);
      if (existingIdx >= 0) openModalStack.splice(existingIdx, 1);
      openModalStack.push({ id: modalId, opener });

      backdrop.classList.remove('hidden');
      backdrop.setAttribute('aria-hidden', 'false');
      const panel = backdrop.querySelector('.modal-panel');
      M.animate(backdrop, { opacity: [0, 1] }, { duration: 0.22, type: 'tween', ease: 'easeOut', scope: 'modal' });
      if (panel) {
        M.animate(panel, { opacity: [0, 1], y: [14, 0], scale: [0.965, 1] }, { ...SPRING_SNAPPY, scope: 'modal' });
      }
      const focusables = getFocusableInside(panel || backdrop);
      if (focusables.length && typeof focusables[0].focus === 'function') {
        focusables[0].focus();
      }
    }

    function closeModal(modalId) {
      const idx = modalId
        ? openModalStack.findIndex(m => m.id === modalId)
        : (openModalStack.length - 1);
      if (idx < 0) return false;
      const entry = openModalStack.splice(idx, 1)[0];
      const backdrop = document.getElementById(entry.id);
      if (!backdrop) return false;

      const panel = backdrop.querySelector('.modal-panel');
      backdrop.setAttribute('aria-hidden', 'true');
      if (entry.opener && typeof entry.opener.focus === 'function') {
        try { entry.opener.focus(); } catch (_) {}
      }
      const finalize = () => {
        if (!openModalStack.some(m => m.id === entry.id)) {
          backdrop.classList.add('hidden');
        }
      };
      if (!canAnimate()) {
        finalize();
      } else {
        if (panel) M.animate(panel, { opacity: [1, 0], y: [0, 8], scale: [1, 0.98] }, { duration: 0.14, type: 'tween', ease: 'easeIn', scope: 'modal' });
        M.animate(backdrop, { opacity: [1, 0] }, { duration: 0.15, type: 'tween', ease: 'easeIn', scope: 'modal', onComplete: finalize });
      }
      return true;
    }

    // D-22: Clipboard & Inline "Copied ✓" Morph + Offline Blob Download
    function copyTextToClipboard(text) {
      const str = String(text ?? '');
      if (typeof navigator !== 'undefined' && navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
        return navigator.clipboard.writeText(str).catch(() => fallbackExecCopy(str));
      }
      return Promise.resolve(fallbackExecCopy(str));
    }

    function fallbackExecCopy(str) {
      try {
        if (typeof document === 'undefined') return str;
        const ta = document.createElement('textarea');
        ta.value = str;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        if (typeof document.execCommand === 'function') document.execCommand('copy');
        document.body.removeChild(ta);
      } catch (_) {}
      return str;
    }

    const copyBtnTimers = new WeakMap();
    function morphCopyButton(btn, morphLabel = 'Copied \u2713') {
      if (!btn) return;
      if (!btn.dataset.origHtml) btn.dataset.origHtml = btn.innerHTML;
      const prevTimer = copyBtnTimers.get(btn);
      if (prevTimer) TimerRegistry.clearTimer(prevTimer);

      btn.innerHTML = escapeHtml(morphLabel);
      btn.classList.add('is-copied');
      triggerConfirmPop(btn);

      const tid = TimerRegistry.setTimer(() => {
        btn.classList.remove('is-copied');
        if (btn.dataset.origHtml) btn.innerHTML = btn.dataset.origHtml;
        copyBtnTimers.delete(btn);
      }, 1200, 'copy-morph');
      copyBtnTimers.set(btn, tid);
    }

    function downloadBlob(filename, content, mime = 'text/plain;charset=utf-8') {
      try {
        if (typeof Blob === 'undefined' || typeof URL === 'undefined' || typeof document === 'undefined') return;
        const blob = new Blob([content], { type: mime });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
      } catch (_) {}
    }

    function rowsToCSV(rows) {
      if (!Array.isArray(rows) || !rows.length) return '';
      const cols = Object.keys(rows[0]);
      const esc = (v) => {
        const s = String(v ?? '');
        return /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;
      };
      return [cols.join(','), ...rows.map(r => cols.map(c => esc(r[c])).join(','))].join('\n');
    }

    // D-13: Strict Input & Modifier Non-Hijack Guards
    function isEditableTarget(el) {
      if (!el || typeof el !== 'object') return false;
      const tag = String(el.tagName || '').toUpperCase();
      if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return true;
      if (el.isContentEditable === true) return true;
      return false;
    }

    function hasCommandModifier(e) {
      return Boolean(e.ctrlKey || e.metaKey || e.altKey);
    }

    // D-38: Capture-Phase Broken-Media Inline SVG Fallback (CLS = 0, zero inline handlers)
    function handleMediaLoadError(e) {
      const t = e && e.target;
      if (!t || String(t.tagName || '').toUpperCase() !== 'IMG') return;
      if (t.dataset && t.dataset.fallbackApplied === 'true') return;
      if (t.dataset) t.dataset.fallbackApplied = 'true';
      const alt = escapeHtml(t.getAttribute('alt') || 'Diagram unavailable offline');
      const fallbackSvg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 120"><rect width="320" height="120" rx="10" fill="#0f172a" stroke="#334155"/><text x="160" y="64" fill="#94a3b8" font-family="sans-serif" font-size="12" text-anchor="middle">' + alt + '</text></svg>';
      t.src = 'data:image/svg+xml,' + encodeURIComponent(fallbackSvg);
    }

    function closeOmniboxPopover() {
      const pop = document.getElementById('omnibox-popover');
      if (pop && !pop.classList.contains('hidden')) {
        pop.classList.add('hidden');
        return true;
      }
      return false;
    }

    function focusGlobalSearch() {
      const inp = document.getElementById('global-quick-search');
      if (inp && typeof inp.focus === 'function') {
        inp.focus();
        if (typeof inp.select === 'function') inp.select();
      }
    }
"""

STANDALONE_DELIGHT_CONTROLLER_JS = r"""
    function createStandaloneDelightController(cfg) {
      const faultLog = [];
      let isDirty = false;
      let dirtyReason = '';
      let currentExportFormat = 'json';
      let currentExportScope = 'active';
      let diagnosticMode = 'off';

      function markWorkspaceDirty(reason) {
        isDirty = true;
        dirtyReason = reason || 'Modified workspace parameters';
        const dot = document.getElementById('export-sync-pulse');
        if (dot) {
          dot.classList.remove('hidden');
          dot.setAttribute('title', 'Unsaved scenario changes: ' + dirtyReason);
        }
      }

      function clearWorkspaceDirty() {
        isDirty = false;
        dirtyReason = '';
        const dot = document.getElementById('export-sync-pulse');
        if (dot) dot.classList.add('hidden');
      }

      function syncFaviconAndTitle(ringColor, pageTitle) {
        if (typeof document === 'undefined') return;
        if (pageTitle) document.title = pageTitle;
        const fav = document.getElementById('dyn-favicon');
        if (fav) {
          const svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="' + (ringColor || '#1d4ed8') + '"/><circle cx="16" cy="16" r="9" fill="none" stroke="#ffffff" stroke-width="2.8"/><circle cx="16" cy="16" r="3.5" fill="#ffffff"/></svg>';
          fav.setAttribute('href', 'data:image/svg+xml,' + encodeURIComponent(svg));
        }
      }

      function recordWorkspaceFault(contextLabel, errObj) {
        const msg = errObj && errObj.message ? errObj.message : String(errObj || 'Unknown runtime error');
        faultLog.push({
          ts: new Date().toISOString(),
          context: String(contextLabel || 'runtime'),
          message: msg.slice(0, 240)
        });
        const banner = document.getElementById('error-boundary-banner');
        const msgEl = document.getElementById('error-boundary-msg');
        if (banner && msgEl) {
          msgEl.textContent = 'Workspace caught an unexpected UI fault in ' + contextLabel + ': ' + msg;
          banner.classList.remove('hidden');
        }
      }

      function safeExec(contextLabel, fn) {
        try {
          return fn();
        } catch (err) {
          recordWorkspaceFault(contextLabel, err);
          return null;
        }
      }

      function buildPiiFreeDiagnosticBundle() {
        return {
          app: cfg.appName || 'Netherlands & Enexis Grid Research Suite v2.2',
          generated_at: new Date().toISOString(),
          pii_scrubbed: true,
          studio_theme: cfg.getTheme(),
          lang_mode: cfg.getLang(),
          diagnostic_mode: diagnosticMode,
          can_animate: canAnimate(),
          active_timers: TimerRegistry.activeCount(),
          latest_req_id: AsyncGuard.state.latestReqId,
          is_dirty: isDirty,
          dataset_counts: cfg.getDatasetCounts ? cfg.getDatasetCounts() : {},
          recent_faults: faultLog.slice(-5)
        };
      }

      function recoverWorkspaceFromFault() {
        TimerRegistry.teardownAll();
        while (openModalStack.length) closeModal();
        const banner = document.getElementById('error-boundary-banner');
        if (banner) banner.classList.add('hidden');
        clearWorkspaceDirty();
        if (typeof cfg.onResetFilters === 'function') cfg.onResetFilters(true);
        if (typeof cfg.onRecoverExtra === 'function') cfg.onRecoverExtra();
        showRichToast({
          title: 'Workspace Recovered Cleanly',
          detail: 'All timers torn down and audited views re-synchronized',
          swatchColor: '#10b981',
          badge: 'RECOVERED'
        });
      }

      function toggleDiagnosticMode(silent = false) {
        const idx = DIAGNOSTIC_MODES.indexOf(diagnosticMode);
        diagnosticMode = DIAGNOSTIC_MODES[(idx + 1) % DIAGNOSTIC_MODES.length];
        const root = document.documentElement;
        if (diagnosticMode === 'off') root.removeAttribute('data-diagnostic');
        else root.setAttribute('data-diagnostic', diagnosticMode);

        const btn = document.getElementById(cfg.diagBtnId);
        if (btn) {
          btn.setAttribute('aria-checked', diagnosticMode === 'off' ? 'false' : 'true');
          btn.classList.toggle('active', diagnosticMode !== 'off');
          if (typeof cfg.formatDiagLabel === 'function') {
            btn.textContent = cfg.formatDiagLabel(diagnosticMode);
          } else {
            btn.textContent = diagnosticMode === 'off' ? 'Inspect: Off' : (diagnosticMode === 'luminance' ? 'Inspect: Contrast' : 'Inspect: Grid');
          }
        }
        if (!silent) {
          showRichToast({
            title: 'Inspection Mode: ' + diagnosticMode.toUpperCase(),
            detail: diagnosticMode === 'off' ? 'Standard publication rendering restored' : (diagnosticMode === 'luminance' ? 'Grayscale contrast inspection active' : 'Layout grid inspection active'),
            swatchColor: diagnosticMode === 'off' ? '#059669' : '#1d4ed8',
            badge: 'VIEW'
          });
        }
        return diagnosticMode;
      }

      function renderExportStudio() {
        const reqId = AsyncGuard.next('export-preview');
        const out = cfg.generateExportPayload(currentExportFormat, currentExportScope);
        if (!AsyncGuard.isCurrent(reqId, 'export-preview')) return;

        const previewEl = document.getElementById('export-code-preview');
        if (previewEl) {
          previewEl.textContent = out.content.length > 14000
            ? out.content.slice(0, 14000) + '\n\n/* ... Preview truncated at 14 KB (' + out.content.length.toLocaleString() + ' chars total — Copy/Download exports 100% full file) ... */'
            : out.content;
        }
        const bytes = typeof TextEncoder !== 'undefined' ? new TextEncoder().encode(out.content).length : out.content.length;
        const lines = out.content.split('\n').length;
        const metaBadge = document.getElementById('export-byte-badge');
        if (metaBadge) {
          const kb = bytes >= 1024 ? (bytes / 1024).toFixed(1) + ' KB' : bytes + ' B';
          metaBadge.textContent = out.filename + ' \u2022 ' + kb + ' \u2022 ' + lines.toLocaleString() + ' lines';
        }
        ['json', 'csv', 'md', 'css', 'svg', 'html'].forEach(f => {
          const btn = document.getElementById('expfmt-' + f);
          if (btn) {
            const isAct = f === currentExportFormat;
            btn.classList.toggle('active', isAct);
            btn.setAttribute('tabindex', isAct ? '0' : '-1');
          }
        });
        syncFlipGlider('export-formats');
      }

      function openExportStudio(triggerEl) {
        renderExportStudio();
        openModal('export-studio-modal', triggerEl || document.getElementById('export-studio-btn'));
      }

      function processImportedScenarioText(filename, rawText, reqId) {
        if (!AsyncGuard.isCurrent(reqId, 'file-import')) return false;
        const dropEl = document.getElementById('scenario-dropzone');
        try {
          const res = cfg.applyImportedScenario(String(filename || ''), String(rawText || ''));
          if (!res || !res.ok) {
            throw new Error((res && res.error) || 'Invalid scenario structure');
          }
          markWorkspaceDirty(res.reason || ('Imported ' + filename));
          showRichToast({
            title: 'Imported ' + filename,
            detail: res.detail || 'Scenario parameters applied non-destructively',
            swatchColor: '#10b981',
            badge: 'IMPORT',
            undoLabel: res.undoAction ? 'Undo' : '',
            undoAction: res.undoAction || null
          });
          renderExportStudio();
          return true;
        } catch (err) {
          triggerMicroShake(dropEl);
          showRichToast({
            title: 'Import Validation Failed',
            detail: err && err.message ? err.message : 'Invalid file structure',
            swatchColor: '#ef4444',
            badge: 'ERROR'
          });
          return false;
        }
      }

      function handleScenarioFileObject(file) {
        const dropEl = document.getElementById('scenario-dropzone');
        if (!file) return false;
        const name = String(file.name || '');
        const maxBytes = 2 * 1024 * 1024;
        if (!/\.(json|csv)$/i.test(name)) {
          triggerMicroShake(dropEl);
          showRichToast({ title: 'Unsupported File Type', detail: '"' + name + '" rejected — only .json or .csv allowed', swatchColor: '#ef4444', badge: 'INVALID' });
          return false;
        }
        if (!file.size || file.size <= 0 || file.size > maxBytes) {
          triggerMicroShake(dropEl);
          showRichToast({ title: 'File Size Out of Bounds', detail: 'File must be between 1 B and 2.0 MB', swatchColor: '#ef4444', badge: 'SIZE' });
          return false;
        }
        const reqId = AsyncGuard.next('file-import');
        if (typeof file.text === 'function') {
          file.text().then(txt => processImportedScenarioText(name, txt, reqId)).catch(() => triggerMicroShake(dropEl));
        } else if (typeof FileReader !== 'undefined') {
          const reader = new FileReader();
          reader.onload = () => processImportedScenarioText(name, String(reader.result || ''), reqId);
          reader.onerror = () => triggerMicroShake(dropEl);
          reader.readAsText(file);
        }
        return true;
      }

      // D-11: Global Omnibox Search Results Renderer
      function renderOmniboxResults(rawQuery) {
        const reqId = AsyncGuard.next('omnibox');
        const pop = document.getElementById('omnibox-popover');
        if (!pop) return;
        const q = String(rawQuery || '').trim().toLowerCase();
        if (!q) {
          pop.classList.add('hidden');
          pop.innerHTML = '';
          return;
        }
        if (!AsyncGuard.isCurrent(reqId, 'omnibox')) return;

        const wasHidden = pop.classList.contains('hidden');
        const matches = cfg.searchOmnibox ? cfg.searchOmnibox(q) : [];
        if (!matches.length) {
          pop.innerHTML =
            '<div class="p-2 text-xs text-muted flex items-center justify-between">' +
              '<span>0 matches for "<strong>' + escapeHtml(rawQuery) + '</strong>"</span>' +
              '<button type="button" class="copy-chip" data-action="clear-omnibox">Clear</button>' +
            '</div>';
          pop.classList.remove('hidden');
          if (wasHidden) M.animate(pop, { opacity: [0, 1], y: [-6, 0], scale: [0.985, 1] }, { ...SPRING_SNAPPY, scope: 'omnibox' });
          return;
        }

        pop.innerHTML = matches.slice(0, 12).map((m, i) => (
          '<button type="button" class="omnibox-item" role="option" aria-selected="' + (i === 0 ? 'true' : 'false') + '" ' +
          'tabindex="' + (i === 0 ? '0' : '-1') + '" data-action="omnibox-jump" data-jump-kind="' + escapeHtml(m.kind) + '" data-jump-key="' + escapeHtml(m.key) + '">' +
            '<span class="ellipsis-guard"><span class="badge ' + escapeHtml(m.badgeClass || 'badge-blue') + '" style="margin-right:6px;">' + escapeHtml(m.badge) + '</span><strong>' + escapeHtml(m.title) + '</strong></span>' +
            '<span class="text-muted text-xs" style="flex-shrink:0;">' + escapeHtml(m.meta || '') + '</span>' +
          '</button>'
        )).join('');
        pop.classList.remove('hidden');
        if (wasHidden) M.animate(pop, { opacity: [0, 1], y: [-6, 0], scale: [0.985, 1] }, { ...SPRING_SNAPPY, scope: 'omnibox' });
      }

      // D-15: Deterministic Escape Priority Stack (1 layer per press)
      function handleEscapePriorityStack(e) {
        if (closeOmniboxPopover()) {
          if (e) e.preventDefault();
          return 'popover';
        }
        if (openModalStack.length > 0) {
          closeModal();
          if (e) e.preventDefault();
          return 'modal';
        }
        const activeEl = typeof document !== 'undefined' ? document.activeElement : null;
        if (activeEl && String(activeEl.tagName || '').toUpperCase() === 'INPUT' && (activeEl.type === 'text' || activeEl.type === 'search')) {
          if (activeEl.value) {
            activeEl.value = '';
            activeEl.dispatchEvent(new Event('input', { bubbles: true }));
          }
          if (typeof activeEl.blur === 'function') {
            activeEl.blur();
          }
          if (e) e.preventDefault();
          return 'input';
        }
        if (cfg.hasTransientFilters && cfg.hasTransientFilters()) {
          cfg.onResetFilters(false);
          if (e) e.preventDefault();
          return 'filters';
        }
        return 'none';
      }

      // D-14: Arrow-Key Roving Tabindex with Wrap-Around
      function handleRovingArrowNavigation(e) {
        const key = e.key;
        if (!['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Home', 'End'].includes(key)) return false;
        const target = e.target;
        if (!target || isEditableTarget(target)) return false;

        let items = null;
        let groupType = '';
        const langGroup = target.closest('.lang-switch-group');
        const flipGroup = target.closest('[data-flip-group]');
        const themeGrid = target.closest('[data-roving-group="themes"]');
        const omniPop = target.closest('#omnibox-popover');
        const rovGroup = target.closest('[data-roving-group]');

        if (langGroup) { items = Array.from(langGroup.querySelectorAll('.lang-btn')); groupType = 'lang'; }
        else if (flipGroup) { items = Array.from(flipGroup.querySelectorAll('button')); groupType = 'flip'; }
        else if (themeGrid) { items = Array.from(themeGrid.querySelectorAll('[data-theme-option]')); groupType = 'theme'; }
        else if (omniPop) { items = Array.from(omniPop.querySelectorAll('.omnibox-item')); groupType = 'omni'; }
        else if (rovGroup) { items = Array.from(rovGroup.querySelectorAll('[data-roving-item]')); groupType = 'custom'; }

        if (!items || items.length < 2) return false;
        const curIdx = items.indexOf(target);
        if (curIdx < 0) return false;

        e.preventDefault();
        let nextIdx = curIdx;
        if (key === 'Home') nextIdx = 0;
        else if (key === 'End') nextIdx = items.length - 1;
        else if (key === 'ArrowRight' || key === 'ArrowDown') nextIdx = (curIdx + 1) % items.length;
        else if (key === 'ArrowLeft' || key === 'ArrowUp') nextIdx = (curIdx - 1 + items.length) % items.length;

        items.forEach((el, idx) => el.setAttribute('tabindex', idx === nextIdx ? '0' : '-1'));
        const nextEl = items[nextIdx];
        if (nextEl && typeof nextEl.focus === 'function') nextEl.focus();
        if (groupType === 'lang' && nextEl) {
          const lMode = nextEl.getAttribute('data-lang');
          if (lMode && cfg.setLang) cfg.setLang(lMode);
        } else if (groupType === 'custom' && cfg.onRovingActivate) {
          cfg.onRovingActivate(nextEl);
        }
        return true;
      }

      // Bind shared DOM listeners (420ms long-press, spotlight, dropzone, modals, Escape/Tab/Shortcuts, Error boundary)
      function bindSharedInteractions() {
        if (typeof document === 'undefined') return;

        // D-17: 420ms Long-Press vs Short-Click on Theme Button
        const themeBtn = document.getElementById(cfg.themeBtnId);
        let longPressTimer = 0;
        let longPressTriggered = false;
        if (themeBtn) {
          themeBtn.addEventListener('pointerdown', (e) => {
            if (e.button && e.button !== 0) return;
            longPressTriggered = false;
            TimerRegistry.clearTimer(longPressTimer);
            longPressTimer = TimerRegistry.setTimer(() => {
              longPressTriggered = true;
              openModal('theme-picker-modal', themeBtn);
            }, 420, 'long-press');
          });
          const cancelHold = () => TimerRegistry.clearTimer(longPressTimer);
          themeBtn.addEventListener('pointerup', cancelHold);
          themeBtn.addEventListener('pointerleave', cancelHold);
          themeBtn.addEventListener('pointercancel', cancelHold);
        }

        // Delegated Click Handler
        document.addEventListener('click', (e) => {
          const target = e.target;
          if (!target || typeof target.closest !== 'function') return;

          if (target.classList && target.classList.contains('modal-backdrop')) {
            closeModal(target.id);
            return;
          }
          if (!target.closest('.omnibox-wrap')) {
            closeOmniboxPopover();
          }

          const btnLike = target.closest('.btn-chip, .lang-btn, .copy-chip, .chapter-btn, .mit-toggle, .actor-chip, .prov-jump-pill');
          if (btnLike) triggerTactilePress(btnLike);

          // D-22 & D-23: Modifier-Click Power Copy
          const copyEl = target.closest('[data-copy-kind]');
          if (copyEl && typeof cfg.buildPowerCopy === 'function') {
            e.preventDefault();
            e.stopPropagation();
            const kind = copyEl.getAttribute('data-copy-kind');
            const key = copyEl.getAttribute('data-copy-key');
            const payload = cfg.buildPowerCopy(kind, key, e);
            if (payload) {
              copyTextToClipboard(payload.text);
              const isNl = cfg.getLang() === 'nl';
              const cpLbl = isNl
                ? ('Gekopieerd ' + (payload.fmt === 'JSON Record' ? 'JSON' : '\u2713'))
                : ('Copied ' + (payload.fmt === 'JSON Record' ? 'JSON' : '\u2713'));
              morphCopyButton(copyEl, cpLbl);
              showRichToast({
                title: (isNl ? 'Gekopieerd ' : 'Copied ') + payload.fmt + ': ' + payload.title,
                detail: payload.text.slice(0, 92),
                swatchColor: payload.swatch || '#10b981',
                badge: 'CLIPBOARD'
              });
            }
            return;
          }

          const actEl = target.closest('[data-action]');
          if (!actEl) return;
          const action = actEl.getAttribute('data-action');

          safeExec(action, () => {
            if (action === 'cycle-theme' || action === 'cycle-theme-3d' || action === 'theme-cycle') {
              if (longPressTriggered) { longPressTriggered = false; return; }
              cfg.cycleTheme();
            } else if (action === 'open-theme-picker') {
              openModal('theme-picker-modal', actEl);
            } else if (action === 'pick-studio-theme') {
              cfg.setTheme(actEl.getAttribute('data-theme-option'));
              closeModal('theme-picker-modal');
            } else if (action === 'open-shortcuts') {
              openModal('shortcut-modal', actEl);
            } else if (action === 'open-export-studio') {
              openExportStudio(actEl);
            } else if (action === 'close-modal') {
              closeModal(actEl.getAttribute('data-modal'));
            } else if (action === 'surprise-me') {
              if (cfg.onSurpriseMe) cfg.onSurpriseMe();
            } else if (action === 'toggle-diag' || action === 'toggle-diagnostic') {
              toggleDiagnosticMode(false);
            } else if (action === 'set-export-fmt') {
              currentExportFormat = actEl.getAttribute('data-fmt') || 'json';
              renderExportStudio();
            } else if (action === 'copy-export-preview') {
              const out = cfg.generateExportPayload(currentExportFormat, currentExportScope);
              copyTextToClipboard(out.content);
              morphCopyButton(actEl, 'Copied \u2713');
              clearWorkspaceDirty();
              showRichToast({ title: 'Copied ' + currentExportFormat.toUpperCase() + ' Preview', detail: out.filename, swatchColor: '#10b981', badge: 'EXPORT' });
            } else if (action === 'download-export-preview') {
              const out = cfg.generateExportPayload(currentExportFormat, currentExportScope);
              downloadBlob(out.filename, out.content, out.mime);
              morphCopyButton(actEl, 'Downloaded \u2713');
              clearWorkspaceDirty();
              showRichToast({ title: 'Downloaded ' + out.filename, detail: '100% offline Blob export complete', swatchColor: '#38bdf8', badge: 'SAVED' });
            } else if (action === 'trigger-file-input') {
              const fi = document.getElementById('scenario-file-input');
              if (fi) fi.click();
            } else if (action === 'clear-omnibox') {
              const inp = document.getElementById('global-quick-search');
              if (inp) { inp.value = ''; inp.focus(); }
              closeOmniboxPopover();
            } else if (action === 'omnibox-jump') {
              const jk = actEl.getAttribute('data-jump-kind');
              const jKey = actEl.getAttribute('data-jump-key');
              closeOmniboxPopover();
              if (cfg.onOmniboxJump) cfg.onOmniboxJump(jk, jKey);
            } else if (action === 'reset-active-filters') {
              triggerConfirmPop(actEl);
              if (cfg.onResetFilters) cfg.onResetFilters(false);
            } else if (action === 'recover-workspace') {
              recoverWorkspaceFromFault();
            } else if (action === 'copy-diagnostic') {
              const diag = JSON.stringify(buildPiiFreeDiagnosticBundle(), null, 2);
              copyTextToClipboard(diag);
              morphCopyButton(actEl, 'Copied \u2713');
              showRichToast({ title: 'Diagnostic JSON Copied', detail: 'Zero PII \u2022 Ready for bug report', swatchColor: '#38bdf8', badge: 'DIAG' });
            } else if (action === 'download-diagnostic') {
              const diag = JSON.stringify(buildPiiFreeDiagnosticBundle(), null, 2);
              downloadBlob('grid_suite_diagnostic_bundle.json', diag, 'application/json;charset=utf-8');
            } else if (cfg.onCustomAction) {
              cfg.onCustomAction(action, actEl, e);
            }
          });
        });

        // Shared Input Listeners
        const omniInp = document.getElementById('global-quick-search');
        if (omniInp) {
          omniInp.addEventListener('input', (e) => renderOmniboxResults(e.target.value));
        }
        const scopeSel = document.getElementById('export-scope-select');
        if (scopeSel) {
          scopeSel.addEventListener('change', (e) => {
            currentExportScope = e.target.value;
            renderExportStudio();
          });
        }
        const fileInp = document.getElementById('scenario-file-input');
        if (fileInp) {
          fileInp.addEventListener('change', (e) => {
            const f = e.target.files && e.target.files[0];
            if (f) handleScenarioFileObject(f);
            e.target.value = '';
          });
        }

        // D-26: Dropzone Drag-and-Drop Elevation
        const dropEl = document.getElementById('scenario-dropzone');
        if (dropEl) {
          ['dragenter', 'dragover'].forEach(ev => {
            dropEl.addEventListener(ev, (e) => {
              e.preventDefault();
              dropEl.classList.add('drag-active');
            });
          });
          ['dragleave', 'drop'].forEach(ev => {
            dropEl.addEventListener(ev, (e) => {
              e.preventDefault();
              dropEl.classList.remove('drag-active');
            });
          });
          dropEl.addEventListener('drop', (e) => {
            const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
            if (f) handleScenarioFileObject(f);
          });
        }

        // D-08: Cursor-Tracked Radial Spotlight Sheen & Micro-Parallax
        document.addEventListener('pointermove', (e) => {
          if (!canAnimate()) return;
          const card = e.target && e.target.closest ? e.target.closest('[data-spotlight]') : null;
          if (!card) return;
          const rect = card.getBoundingClientRect();
          if (!rect.width || !rect.height) return;
          const px = M.clamp(0, 100, ((e.clientX - rect.left) / rect.width) * 100);
          const py = M.clamp(0, 100, ((e.clientY - rect.top) / rect.height) * 100);
          card.style.setProperty('--mx', px.toFixed(1) + '%');
          card.style.setProperty('--my', py.toFixed(1) + '%');
          if (card.hasAttribute('data-tilt')) {
            const ry = M.transform(px, [0, 100], [-1.8, 1.8]);
            const rx = M.transform(py, [0, 100], [1.8, -1.8]);
            card.style.transform = 'perspective(720px) rotateX(' + rx.toFixed(2) + 'deg) rotateY(' + ry.toFixed(2) + 'deg)';
          }
        }, { passive: true });

        document.addEventListener('pointerout', (e) => {
          const spotCard = e.target && e.target.closest ? e.target.closest('[data-spotlight]') : null;
          if (spotCard && (!e.relatedTarget || !spotCard.contains(e.relatedTarget))) {
            spotCard.style.setProperty('--mx', '50%');
            spotCard.style.setProperty('--my', '50%');
            if (spotCard.hasAttribute('data-tilt')) {
              spotCard.style.transform = '';
            }
          }
        }, { passive: true });

        // D-11..D-15 & D-19: Global Keyboard Choreography
        document.addEventListener('keydown', (e) => {
          // Ctrl/Cmd + K always focuses global search (D-11)
          if ((e.ctrlKey || e.metaKey) && !e.altKey && (e.key === 'k' || e.key === 'K')) {
            e.preventDefault();
            focusGlobalSearch();
            return;
          }

          // Deterministic Escape Priority Stack (D-15)
          if (e.key === 'Escape') {
            handleEscapePriorityStack(e);
            return;
          }

          // Modal Focus Trap (D-19)
          if (openModalStack.length > 0 && e.key === 'Tab') {
            const top = openModalStack[openModalStack.length - 1];
            const backdrop = document.getElementById(top.id);
            const focusables = getFocusableInside(backdrop);
            if (focusables.length > 0) {
              const first = focusables[0];
              const last = focusables[focusables.length - 1];
              if (e.shiftKey && document.activeElement === first) {
                e.preventDefault();
                last.focus();
              } else if (!e.shiftKey && document.activeElement === last) {
                e.preventDefault();
                first.focus();
              }
            }
            return;
          }

          // Enter / Space on non-button focusable elements (e.g. SVG province paths)
          if ((e.key === 'Enter' || e.key === ' ') && e.target && !isEditableTarget(e.target)) {
            const tag = String(e.target.tagName || '').toUpperCase();
            if (tag !== 'BUTTON' && tag !== 'A' && e.target.hasAttribute && e.target.hasAttribute('data-action')) {
              e.preventDefault();
              e.target.click();
              return;
            }
          }

          // Arrow-key roving tabindex navigation (D-14)
          if (handleRovingArrowNavigation(e)) return;

          // D-13 Strict Non-Hijack Guard: Never fire single-key shortcuts with modifiers or inside inputs/modals
          if (hasCommandModifier(e) || isEditableTarget(e.target) || openModalStack.length > 0) {
            return;
          }

          const key = e.key;
          if (key === '/') {
            e.preventDefault();
            focusGlobalSearch();
          } else if (key === '?') {
            e.preventDefault();
            openModal('shortcut-modal', document.getElementById('shortcuts-btn'));
          } else if (key === 'l' || key === 'L') {
            e.preventDefault();
            cfg.cycleLang();
          } else if (key === 't' || key === 'T') {
            e.preventDefault();
            cfg.cycleTheme();
          } else if (key === 'd' || key === 'D') {
            e.preventDefault();
            toggleDiagnosticMode(false);
          } else if (key === 'e' || key === 'E') {
            e.preventDefault();
            openExportStudio();
          } else if (key === 'r' || key === 'R') {
            e.preventDefault();
            if (cfg.onSurpriseMe) cfg.onSurpriseMe();
          } else if (cfg.onCustomShortcut) {
            cfg.onCustomShortcut(key, e);
          }
        });

        // D-38 & D-45: Global Error Boundary & Broken-Media Fallback
        if (typeof window !== 'undefined') {
          window.addEventListener('error', (e) => {
            if (e && e.target && e.target !== window) {
              handleMediaLoadError(e);
            } else if (e && e.error) {
              recordWorkspaceFault('window.onerror', e.error);
            }
          }, true);
          window.addEventListener('unhandledrejection', (e) => {
            recordWorkspaceFault('unhandledrejection', e && e.reason ? e.reason : 'Unhandled promise rejection');
          });
          window.addEventListener('resize', () => syncAllFlipGliders(true), { passive: true });
        }

        // D-04 & D-03: Top Scroll-Progress Ribbon & Latching Viewport Scroll Reveal
        const ribbon = document.getElementById('scrollProgressBar');
        if (ribbon && !cfg.customScrollRibbon) {
          M.scroll((prog) => {
            ribbon.style.transform = 'scaleX(' + prog.toFixed(4) + ')';
          });
        }
        M.inView('[data-scroll-reveal]', (el) => {
          M.animate(el, { opacity: [0.85, 1], y: [12, 0] }, { ...SPRING_DEFAULT, scope: 'inview' });
        }, { amount: 0.15 });

        // Framer Motion Hover-Lift & Tactile Press Micro-Choreography
        M.hover('.subcard[data-spotlight], .card-interactive, .module-card, .module-launch-card, .kpi-stat-card, .doc-card, .story-3d-pill, .cta-primary-lg, .cta-secondary-lg, .prov-jump-pill, .dso-row', (el) => {
          if (el.hasAttribute('data-tilt')) return;
          M.animate(el, { y: -2.5 }, { ...SPRING_SNAPPY, scope: 'hover-lift' });
          return () => {
            M.animate(el, { y: 0 }, { ...SPRING_DEFAULT, scope: 'hover-lift' });
          };
        });
        M.press('.btn-chip, .lang-btn, .copy-chip, .chapter-btn, .mit-toggle, .actor-chip, .section-jump-btn, .hud-pill-link, .cta-primary-lg, .cta-secondary-lg, .story-3d-pill', (el) => {
          M.animate(el, { scale: 0.965 }, { ...SPRING_SNAPPY, scope: 'press' });
          return () => {
            M.animate(el, { scale: 1 }, { ...SPRING_POP, scope: 'press' });
          };
        });
      }

      return {
        markWorkspaceDirty,
        clearWorkspaceDirty,
        isDirty: () => isDirty,
        getDiagnosticMode: () => diagnosticMode,
        toggleDiagnosticMode,
        syncFaviconAndTitle,
        recordWorkspaceFault,
        safeExec,
        recoverWorkspaceFromFault,
        buildPiiFreeDiagnosticBundle,
        renderExportStudio,
        openExportStudio,
        processImportedScenarioText,
        handleScenarioFileObject,
        renderOmniboxResults,
        handleEscapePriorityStack,
        handleRovingArrowNavigation,
        bindSharedInteractions
      };
    }
"""
