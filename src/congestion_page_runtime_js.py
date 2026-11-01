"""
Standalone JavaScript Runtime (`CONGESTION_PAGE_RUNTIME_JS`) for `grid_congestion_nl.html`.
Pairs `SHARED_CONGESTION_SIM_JS` with the Universal 50-Item Delight & Motion Controller (`D-01`..`D-50`).
"""

from __future__ import annotations

from congestion_simulators_js import SHARED_CONGESTION_SIM_JS

CONGESTION_PAGE_RUNTIME_JS = (
    r"""
    const CONGESTION_DATA = deepFreezeDataset(__RAW_CONGESTION_DATA__);
    const I18N_BUNDLE = deepFreezeDataset(__RAW_I18N_BUNDLE__);

    let currentStudioTheme = 'academic-light';
    let currentLangMode = 'en-nl';
    let bootHydrating = true;
    let delightCtrl = null;
    const evidenceBag = new ShuffleBag(CONGESTION_DATA.evidence_ledger.length);

    function renderEmptyStateCard(wrapId, count, queryText, itemLabel) {
      const wrap = document.getElementById(wrapId);
      if (!wrap) return;
      if (count > 0) {
        wrap.classList.add('hidden');
        wrap.innerHTML = '';
        return;
      }
      const isNl = currentLangMode === 'nl';
      wrap.classList.remove('hidden');
      wrap.innerHTML =
        '<div class="empty-state-card">' +
          '<div class="font-bold text-sm mb-1">' + (isNl ? 'Geen bewijsrecords gevonden' : 'No matching ' + escapeHtml(itemLabel || 'records')) + '</div>' +
          '<p class="text-xs text-muted mb-2">' + (isNl ? 'Geen treffers voor' : 'Zero matches for') + ' "<strong>' + escapeHtml(String(queryText || 'filter')) + '</strong>". All 28 evidence-qualified records remain available.</p>' +
          '<button type="button" class="btn-chip active" data-action="reset-active-filters">' + (isNl ? 'Herstel alle filters' : 'Reset All Filters') + '</button>' +
        '</div>';
      const ec = wrap.querySelector('.empty-state-card');
      if (ec && canAnimate()) M.animate(ec, { opacity: [0, 1], y: [10, 0], scale: [0.97, 1] }, { ...SPRING_DEFAULT, scope: 'cng-empty' });
    }
"""
    + SHARED_CONGESTION_SIM_JS
    + r"""
    function updateHoverTelemetryPill(text) {
      const el = document.getElementById('cng-hover-telemetry');
      if (el && text) el.textContent = text;
    }

    function syncUrlQueryCongestion() {
      try {
        if (typeof window === 'undefined' || !window.history || typeof window.history.replaceState !== 'function') return;
        const p = new URLSearchParams(window.location.search || '');
        p.set('theme', currentStudioTheme);
        p.set('lang', currentLangMode);
        if (cngSimState.regionFilter !== 'ALL') p.set('creg', cngSimState.regionFilter); else p.delete('creg');
        if (cngSimState.nlVerdict !== 'ALL') p.set('cverd', cngSimState.nlVerdict); else p.delete('cverd');
        if (cngSimState.mcdaPreset !== 'balanced') p.set('preset', cngSimState.mcdaPreset); else p.delete('preset');
        if (cngSimState.ledgerQuery) p.set('q', cngSimState.ledgerQuery); else p.delete('q');
        const qs = p.toString();
        window.history.replaceState(null, '', (window.location.pathname || 'grid_congestion_nl.html') + (qs ? '?' + qs : '') + (window.location.hash || ''));
      } catch (_) {}
    }

    function formatCngDiagLabel(mode) {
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
      document.querySelectorAll('[data-theme-option]').forEach(c => {
        const sel = c.getAttribute('data-theme-option') === found.id;
        c.setAttribute('aria-checked', sel ? 'true' : 'false');
        c.setAttribute('tabindex', sel ? '0' : '-1');
      });
      try { if (typeof localStorage !== 'undefined') localStorage.setItem('enexis_studio_theme', found.id); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(found.id, currentLangMode);
      }
      if (delightCtrl) delightCtrl.syncFaviconAndTitle(found.swatch, 'NL Grid Congestion Economics & Top-5 Solutions (' + found.label + ')');
      syncUrlQueryCongestion();
      if (!silent && !bootHydrating) {
        showRichToast({ title: 'Theme: ' + found.label, detail: 'Synchronized across SVG diagrams, simulators & 28-item ledger', swatchColor: found.swatch, badge: 'THEME' });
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
      const dict = I18N_BUNDLE[next] || I18N_BUNDLE['en-nl'] || {};
      LANG_MODES.forEach(m => {
        const b = document.getElementById('lang-btn-' + m);
        if (b) {
          const act = m === next;
          b.classList.toggle('active', act);
          b.setAttribute('aria-pressed', act ? 'true' : 'false');
          b.setAttribute('tabindex', act ? '0' : '-1');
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
      const dBtn = document.getElementById('cng-diag-switch');
      if (dBtn && delightCtrl) dBtn.textContent = formatCngDiagLabel(delightCtrl.getDiagnosticMode());
      try { if (typeof localStorage !== 'undefined') localStorage.setItem('enexis_lang_mode', next); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(currentStudioTheme, next);
      }
      renderCongestionCardsAndLedger(currentLangMode);
      syncUrlQueryCongestion();
      if (!silent && !bootHydrating) {
        showRichToast({ title: next === 'nl' ? 'Volledig Nederlands' : (next === 'en' ? 'International English' : 'English + Dutch Terms'), detail: 'Updated Top-5 portfolio, benchmarks & 28 claims', swatchColor: '#059669', badge: 'LANG' });
      }
      return next;
    }

    function cycleLanguageCongestion() {
      const order = ['en-nl', 'nl', 'en'];
      return applyLanguageMode(order[(order.indexOf(currentLangMode) + 1) % order.length], false);
    }

    function getFilteredCongestionLedger() {
      const q = (cngSimState.ledgerQuery || '').trim().toLowerCase();
      return CONGESTION_DATA.evidence_ledger.filter(e => {
        if (cngSimState.ledgerCat !== 'ALL' && e.category !== cngSimState.ledgerCat) return false;
        if (!q) return true;
        return (e.id + ' ' + e.category + ' ' + e.metric + ' ' + e.claim + ' ' + e.claim_nl + ' ' + e.source_title).toLowerCase().includes(q);
      });
    }

    function hasTransientCongestionFilters() {
      return cngSimState.regionFilter !== 'ALL' || cngSimState.intlFit !== 'ALL' || cngSimState.nlVerdict !== 'ALL' || cngSimState.ledgerCat !== 'ALL' || Boolean(cngSimState.ledgerQuery);
    }

    function resetCongestionFilters(silent = false) {
      cngSimState.regionFilter = 'ALL';
      cngSimState.intlFit = 'ALL';
      cngSimState.nlVerdict = 'ALL';
      cngSimState.ledgerCat = 'ALL';
      cngSimState.ledgerQuery = '';
      const lInp = document.getElementById('cng-ledger-search');
      if (lInp) lInp.value = '';
      const gInp = document.getElementById('global-quick-search');
      if (gInp) gInp.value = '';
      closeOmniboxPopover();
      renderCongestionCardsAndLedger(currentLangMode);
      ['cng-regions', 'cng-intl-fit', 'cng-verdict', 'cng-ledger-cat'].forEach(g => syncFlipGlider(g, true));
      syncUrlQueryCongestion();
      if (!silent) {
        showRichToast({ title: currentLangMode === 'nl' ? 'Filters Hersteld' : 'All Filters Reset', detail: 'Showing all 6 regions, 12 NL trials & 28 evidence-qualified records', swatchColor: '#10b981', badge: 'RESET' });
      }
    }

    function runSurpriseCongestionDiscovery() {
      const idx = evidenceBag.next();
      const ev = CONGESTION_DATA.evidence_ledger[idx];
      if (!ev) return null;
      if (cngSimState.ledgerCat !== 'ALL' || cngSimState.ledgerQuery) {
        cngSimState.ledgerCat = 'ALL';
        cngSimState.ledgerQuery = '';
        const lInp = document.getElementById('cng-ledger-search');
        if (lInp) lInp.value = '';
        renderCongestionCardsAndLedger(currentLangMode);
      }
      document.querySelectorAll('#cng-ledger-tbody tr').forEach(r => r.classList.remove('card-discovery-pulse'));
      const row = document.getElementById('cng-ev-row-' + idx);
      if (row) {
        row.classList.add('card-discovery-pulse');
        if (typeof row.scrollIntoView === 'function') row.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
        if (typeof row.focus === 'function') row.focus();
      }
      const sBtn = document.getElementById('surprise-me-btn');
      if (sBtn) triggerConfirmPop(sBtn);
      updateHoverTelemetryPill(ev.id + ' \u2022 ' + ev.metric + ' \u2022 ' + ev.category);
      showRichToast({ title: 'Evidence (' + evidenceBag.visitedInCurrentCycle() + '/28): ' + ev.id, detail: ev.metric + ' \u2014 ' + ev.source_title, swatchColor: '#2563eb', badge: ev.category });
      return { claim: ev, index: idx, visitedInCycle: evidenceBag.visitedInCurrentCycle(), cycle: evidenceBag.cycle };
    }

    function searchCongestionOmnibox(q) {
      const res = [];
      CONGESTION_DATA.top_5_ranked_solutions.forEach(t => {
        if ((t.id + ' ' + t.title_ennl + ' ' + t.origin_pool + ' ' + t.why_ranked_ennl).toLowerCase().includes(q)) {
          res.push({ kind: 'sec', key: 'cng-sec-top5', badge: 'RANK #' + t.rank, badgeClass: 'badge-blue', title: t.title_ennl, meta: t.total_score + '/100' });
        }
      });
      CONGESTION_DATA.international_benchmarks.forEach(b => {
        if ((b.country + ' ' + b.model_ennl + ' ' + b.pro_nl_ennl + ' ' + b.con_nl_ennl).toLowerCase().includes(q)) {
          res.push({ kind: 'sec', key: 'cng-sec-intl', badge: b.id, badgeClass: 'badge-emerald', title: b.country + ' \u2014 ' + b.model_ennl, meta: b.fit_tier });
        }
      });
      CONGESTION_DATA.nl_tried_scorecard.forEach(n => {
        if ((n.id + ' ' + n.title_ennl + ' ' + n.verdict + ' ' + n.what_happened_ennl).toLowerCase().includes(q)) {
          res.push({ kind: 'sec', key: 'cng-sec-nltried', badge: n.verdict, badgeClass: n.verdict === 'PROMISING' ? 'badge-emerald' : 'badge-amber', title: n.title_ennl, meta: n.scale_kpi });
        }
      });
      CONGESTION_DATA.evidence_ledger.forEach((e, idx) => {
        if ((e.id + ' ' + e.metric + ' ' + e.claim + ' ' + e.source_title).toLowerCase().includes(q)) {
          res.push({ kind: 'claim', key: String(idx), badge: e.id, badgeClass: 'badge-blue', title: e.metric + ' \u2014 ' + e.source_title, meta: e.category });
        }
      });
      return res.slice(0, 14);
    }

    function handleCongestionOmniboxJump(kind, key) {
      if (kind === 'claim') {
        const idx = Number(key);
        const ev = CONGESTION_DATA.evidence_ledger[idx];
        if (!ev) return;
        if (cngSimState.ledgerCat !== 'ALL' || cngSimState.ledgerQuery) resetCongestionFilters(true);
        const row = document.getElementById('cng-ev-row-' + idx);
        if (row) {
          row.classList.add('card-discovery-pulse');
          if (typeof row.scrollIntoView === 'function') row.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
          if (typeof row.focus === 'function') row.focus();
        }
        updateHoverTelemetryPill(ev.id + ' \u2022 ' + ev.metric);
      } else {
        const sec = document.getElementById(key);
        if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
      }
    }

    function buildCongestionPowerCopy(kind, key, e) {
      if (kind !== 'congestion') return null;
      const ev = CONGESTION_DATA.evidence_ledger[Number(key)];
      if (!ev) return null;
      const claimTxt = (currentLangMode === 'nl' ? ev.claim_nl : ev.claim) + ' [' + (ev.evidence_status || 'unreviewed') + '] ' + (ev.evidence_note || '');
      if (e && e.altKey) return { fmt: 'JSON Record', title: ev.id, swatch: '#2563eb', text: JSON.stringify(ev, null, 2) };
      if (e && e.shiftKey) return { fmt: 'Markdown Row', title: ev.id, swatch: '#d97706', text: '| `' + ev.id + '` | **' + ev.metric + '** | ' + claimTxt + ' | [' + ev.source_title + '](' + ev.url + ') |' };
      return { fmt: 'Citation', title: ev.id, swatch: '#059669', text: ev.id + ' (' + ev.metric + '): ' + claimTxt + ' \u2014 ' + ev.source_title + ' (' + ev.url + ')' };
    }

    function generateCongestionExportPayload(fmt = 'json', scope = 'active') {
      const f = String(fmt || 'json').toLowerCase();
      const claims = scope === 'all' ? Array.from(CONGESTION_DATA.evidence_ledger) : getFilteredCongestionLedger();
      const ranked = evalCongestionMcda(currentLangMode);
      const sim = evalCongestionReliefSim(false);
      if (f === 'csv') {
        const rows = claims.map(c => ({ id: c.id, category: c.category, metric: c.metric, claim: c.claim, evidence_status: c.evidence_status, evidence_note: c.evidence_note, source: c.source_title, date: c.date, url: c.url }));
        return { filename: 'nl_grid_congestion_evidence_' + scope + '.csv', mime: 'text/csv;charset=utf-8', content: rowsToCSV(rows) };
      }
      if (f === 'md') {
        const t5 = ranked.map(r => r.liveRank + '. **' + r.item.title_ennl + '** (`' + r.liveScore.toFixed(1) + '/100`)').join('\n');
        const cRows = claims.map(c => '| `' + c.id + '` | **' + c.metric + '** | ' + c.claim + ' [' + c.evidence_status + '] ' + c.evidence_note + ' | [' + c.source_title + '](' + c.url + ') |').join('\n');
        return {
          filename: 'nl_grid_congestion_top5_' + scope + '.md',
          mime: 'text/markdown;charset=utf-8',
          content: ['# Dutch Network Congestion Economics & Top-5 Solutions (' + scope.toUpperCase() + ')', '', '## Editorial MCDA Top-5 Ranking', t5, '', '## Illustrative uncalibrated scenario (' + sim.horizon + ')', '- Unlocked Headroom: **+' + sim.netUnlockedGw + ' GW** | Avoided Damage: **\u20ac' + sim.avoidedMacroDamageEurBn + 'B/yr**', '', '| ID | Metric | Claim | Primary Source |', '| :--- | :--- | :--- | :--- |', cRows].join('\n')
        };
      }
      if (f === 'css') {
        const found = STUDIO_THEMES.find(t => t.id === currentStudioTheme) || STUDIO_THEMES[0];
        return { filename: 'nl_congestion_tokens_' + found.id + '.css', mime: 'text/css;charset=utf-8', content: ':root {\n  --studio-theme-id: "' + found.id + '";\n  --studio-bg: ' + found.bg + ';\n  --studio-accent: ' + found.swatch + ';\n}\n' };
      }
      if (f === 'svg') {
        const svgEl = document.getElementById('cng-relief-waterfall-svg') || document.getElementById('nl-top5-mcda-svg');
        const raw = svgEl ? svgEl.outerHTML : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 100"></svg>';
        const xml = raw.includes('xmlns=') ? raw : raw.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
        return { filename: 'nl_congestion_relief_waterfall.svg', mime: 'image/svg+xml;charset=utf-8', content: '<?xml version="1.0" encoding="UTF-8"?>\n' + xml };
      }
      if (f === 'html') {
        const trs = claims.map(c => '<tr><td><code>' + escapeHtml(c.id) + '</code></td><td><strong>' + escapeHtml(c.metric) + '</strong></td><td>' + escapeHtml(c.claim) + '</td></tr>').join('');
        return { filename: 'nl_congestion_report_' + scope + '.html', mime: 'text/html;charset=utf-8', content: '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>NL Grid Congestion Report</title></head><body><h1>NL Grid Congestion &amp; Top-5 Solutions</h1><table><thead><tr><th>ID</th><th>Metric</th><th>Claim</th></tr></thead><tbody>' + trs + '</tbody></table></body></html>' };
      }
      return {
        filename: 'nl_grid_congestion_solutions_' + scope + '.json',
        mime: 'application/json;charset=utf-8',
        content: JSON.stringify({
          suite: 'Netherlands & Enexis Grid Congestion Research Suite v2.2',
          page: 'grid_congestion_nl.html',
          studio_theme: currentStudioTheme,
          lang_mode: currentLangMode,
          mcda_preset: cngSimState.mcdaPreset,
          mcda_weights: { ...cngSimState.weights },
          sim_state: { horizon: cngSimState.horizon, region: cngSimState.simRegion, intensityPct: cngSimState.intensityPct, levers: { ...cngSimState.levers } },
          live_ranking: ranked.map(r => ({ liveRank: r.liveRank, id: r.item.id, liveScore: r.liveScore, title: r.item.title_ennl })),
          relief_simulation: sim,
          evidence_ledger: claims
        }, null, 2)
      };
    }

    function applyImportedCongestionScenario(filename, rawText) {
      const prev = JSON.parse(JSON.stringify({ theme: currentStudioTheme, lang: currentLangMode, state: cngSimState }));
      const undoAction = () => {
        Object.assign(cngSimState, prev.state);
        applyStudioTheme(prev.theme, true);
        applyLanguageMode(prev.lang, true);
        if (delightCtrl) delightCtrl.clearWorkspaceDirty();
      };
      if (/\.csv$/i.test(filename)) {
        const lines = rawText.split(/\r?\n/).filter(Boolean);
        if (lines.length < 2) return { ok: false, error: 'CSV requires header + >=1 row' };
        return { ok: true, reason: 'Validated CSV (' + (lines.length - 1) + ' rows)', detail: 'Preserved live simulator state', undoAction };
      }
      const data = JSON.parse(rawText);
      if (!data || typeof data !== 'object' || Array.isArray(data)) return { ok: false, error: 'JSON root must be an object' };
      if (data.studio_theme && STUDIO_THEMES.some(t => t.id === data.studio_theme)) applyStudioTheme(data.studio_theme, true);
      if (data.lang_mode && LANG_MODES.includes(data.lang_mode)) applyLanguageMode(data.lang_mode, true);
      if (data.mcda_weights && typeof data.mcda_weights === 'object') Object.assign(cngSimState.weights, data.mcda_weights);
      if (data.sim_state && typeof data.sim_state === 'object') {
        if (data.sim_state.horizon) cngSimState.horizon = data.sim_state.horizon;
        if (data.sim_state.region) cngSimState.simRegion = data.sim_state.region;
        if (typeof data.sim_state.intensityPct === 'number') cngSimState.intensityPct = data.sim_state.intensityPct;
        if (data.sim_state.levers) Object.assign(cngSimState.levers, data.sim_state.levers);
      }
      renderCongestionCardsAndLedger(currentLangMode);
      return { ok: true, reason: 'Imported ' + filename, detail: 'Applied MCDA weights & relief portfolio', undoAction };
    }

    function applyMcdaPreset(presetKey, shouldAnimate = false) {
      const p = MCDA_PRESETS[presetKey] || MCDA_PRESETS.balanced;
      cngSimState.mcdaPreset = MCDA_PRESETS[presetKey] ? presetKey : 'balanced';
      cngSimState.weights = { cap: p.cap, spd: p.spd, cst: p.cst, fit: p.fit, eq: p.eq };
      const ranked = evalCongestionMcda(currentLangMode, shouldAnimate);
      syncUrlQueryCongestion();
      return ranked;
    }

    delightCtrl = createStandaloneDelightController({
      appName: 'NL Network Congestion Economics & Top-5 Solutions (grid_congestion_nl.html)',
      themeBtnId: 'theme-toggle-btn',
      diagBtnId: 'cng-diag-switch',
      getTheme: () => currentStudioTheme,
      setTheme: (id) => applyStudioTheme(id, false),
      cycleTheme: () => cycleStudioTheme(),
      getLang: () => currentLangMode,
      setLang: (m) => applyLanguageMode(m, false),
      cycleLang: () => cycleLanguageCongestion(),
      formatDiagLabel: formatCngDiagLabel,
      getDatasetCounts: () => ({
        evidenceClaims: CONGESTION_DATA.evidence_ledger.length,
        topSolutions: CONGESTION_DATA.top_5_ranked_solutions.length,
        internationalBenchmarks: CONGESTION_DATA.international_benchmarks.length,
        nlTrials: CONGESTION_DATA.nl_tried_scorecard.length
      }),
      hasTransientFilters: hasTransientCongestionFilters,
      onResetFilters: (silent) => resetCongestionFilters(Boolean(silent)),
      onSurpriseMe: () => runSurpriseCongestionDiscovery(),
      searchOmnibox: searchCongestionOmnibox,
      onOmniboxJump: handleCongestionOmniboxJump,
      buildPowerCopy: buildCongestionPowerCopy,
      generateExportPayload: generateCongestionExportPayload,
      applyImportedScenario: applyImportedCongestionScenario,
      onRovingActivate: (nextEl) => {
        const idx = nextEl && nextEl.getAttribute ? nextEl.getAttribute('data-ev-idx') : null;
        if (idx !== null && CONGESTION_DATA.evidence_ledger[Number(idx)]) {
          const ev = CONGESTION_DATA.evidence_ledger[Number(idx)];
          updateHoverTelemetryPill(ev.id + ' \u2022 ' + ev.metric + ' \u2022 ' + ev.category);
        }
      },
      onCustomAction: (action, actEl) => {
        if (action === 'set-lang-mode') applyLanguageMode(actEl.getAttribute('data-lang'), false);
        else if (action === 'select-cng-region') {
          const rid = actEl.getAttribute('data-region-id') || 'ALL';
          cngSimState.regionFilter = (cngSimState.regionFilter === rid && actEl.tagName.toLowerCase() === 'path') ? 'ALL' : rid;
          cngSimState.simRegion = cngSimState.regionFilter;
          const rSel = document.getElementById('cng-sim-region');
          if (rSel) rSel.value = cngSimState.simRegion;
          renderCongestionCardsAndLedger(currentLangMode);
          animateCongestionGridCascade('cng-regions-grid');
          syncFlipGlider('cng-regions', false);
          syncUrlQueryCongestion();
        } else if (action === 'set-cng-intl-fit') {
          cngSimState.intlFit = actEl.getAttribute('data-fit') || 'ALL';
          renderCongestionCardsAndLedger(currentLangMode);
          animateCongestionGridCascade('cng-intl-grid');
          syncFlipGlider('cng-intl-fit', false);
        } else if (action === 'set-cng-verdict') {
          cngSimState.nlVerdict = actEl.getAttribute('data-verdict') || 'ALL';
          renderCongestionCardsAndLedger(currentLangMode);
          animateCongestionGridCascade('cng-nltried-grid');
          syncFlipGlider('cng-verdict', false);
          syncUrlQueryCongestion();
        } else if (action === 'set-cng-mcda-preset') {
          const pk = actEl.getAttribute('data-preset') || 'balanced';
          applyMcdaPreset(pk, true);
          triggerConfirmPop(actEl);
          delightCtrl.markWorkspaceDirty('MCDA preset: ' + pk);
        } else if (action === 'toggle-cng-lever') {
          const lv = actEl.getAttribute('data-lever');
          if (lv && lv in cngSimState.levers) {
            cngSimState.levers[lv] = !cngSimState.levers[lv];
            evalCongestionReliefSim(true);
            triggerConfirmPop(actEl);
            delightCtrl.markWorkspaceDirty('Toggled ' + lv);
          }
        } else if (action === 'set-cng-ledger-cat') {
          cngSimState.ledgerCat = actEl.getAttribute('data-cat') || 'ALL';
          renderCongestionCardsAndLedger(currentLangMode);
          animateCongestionGridCascade('cng-ledger-tbody');
          syncFlipGlider('cng-ledger-cat', false);
        } else if (action === 'jump-cng-sec' || action === 'scroll-sec') {
          const secId = actEl.getAttribute('data-sec') || actEl.getAttribute('data-target');
          document.querySelectorAll('.section-jump-btn').forEach(b => b.classList.toggle('active', b.getAttribute('data-sec') === secId));
          syncFlipGlider('cng-sec-jumps', false);
          const sec = document.getElementById(secId);
          if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
        }
      },
      onCustomShortcut: (key, e) => {
        if (['1', '2', '3', '4', '5', '6', '7', '8'].includes(key)) {
          e.preventDefault();
          const ids = ['cng-sec-what', 'cng-sec-damage', 'cng-sec-actors', 'cng-sec-intl', 'cng-sec-nltried', 'cng-sec-innov', 'cng-sec-top5', 'cng-sec-ledger'];
          const sec = document.getElementById(ids[Number(key) - 1]);
          if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
        }
      }
    });

    delightCtrl.bindSharedInteractions();

    ['cap', 'spd', 'cst', 'fit', 'eq'].forEach(k => {
      const inp = document.getElementById('mcda-w-' + k);
      if (inp) {
        inp.addEventListener('input', () => {
          cngSimState.mcdaPreset = 'custom';
          cngSimState.weights[k] = Number(inp.value) || 15;
          evalCongestionMcda(currentLangMode);
          delightCtrl.markWorkspaceDirty('Custom MCDA weight ' + k);
        });
      }
    });

    const intInp = document.getElementById('cng-sim-intensity');
    if (intInp) intInp.addEventListener('input', () => { cngSimState.intensityPct = Number(intInp.value) || 80; evalCongestionReliefSim(false); delightCtrl.markWorkspaceDirty('Relief rollout intensity'); });
    const hzSel = document.getElementById('cng-sim-horizon');
    if (hzSel) hzSel.addEventListener('change', () => { cngSimState.horizon = hzSel.value; evalCongestionReliefSim(true); delightCtrl.markWorkspaceDirty('Horizon ' + hzSel.value); });
    const rgSel = document.getElementById('cng-sim-region');
    if (rgSel) rgSel.addEventListener('change', () => { cngSimState.simRegion = rgSel.value; cngSimState.regionFilter = rgSel.value; renderCongestionCardsAndLedger(currentLangMode); });
    const lSearch = document.getElementById('cng-ledger-search');
    if (lSearch) lSearch.addEventListener('input', () => { cngSimState.ledgerQuery = (lSearch.value || '').trim(); renderCongestionCardsAndLedger(currentLangMode); syncUrlQueryCongestion(); });

    const regMap = document.getElementById('nl-regional-congestion-svg');
    if (regMap) {
      regMap.addEventListener('pointermove', (e) => {
        const rect = regMap.getBoundingClientRect();
        if (!rect.width || !rect.height) return;
        const sx = ((e.clientX - rect.left) / rect.width) * 390;
        const sy = ((e.clientY - rect.top) / rect.height) * 452;
        const lon = M.clamp(3.35, 7.23, 3.31 + ((sx - 16) / 358) * (7.23 - 3.31));
        const lat = M.clamp(50.75, 53.55, 53.56 - ((sy - 16) / 420) * (53.56 - 50.74));
        const rdX = Math.round(155000 + (lon - 5.3872) * 63810);
        const rdY = Math.round(463000 + (lat - 52.1552) * 111120);
        updateHoverTelemetryPill(lat.toFixed(2) + '\u00b0N, ' + lon.toFixed(2) + '\u00b0E \u2022 RD (' + rdX.toLocaleString() + ', ' + rdY.toLocaleString() + ')');
      }, { passive: true });
    }

    (function initStandaloneCongestionPage() {
      try {
        const params = new URLSearchParams(typeof window !== 'undefined' && window.location ? window.location.search : '');
        const sharedPrefs = (typeof window !== 'undefined' && typeof window.__enexisReadPrefs === 'function')
          ? window.__enexisReadPrefs('academic-light', 'en-nl')
          : null;
        const savedTheme = (sharedPrefs && sharedPrefs.theme) || (typeof localStorage !== 'undefined' ? localStorage.getItem('enexis_studio_theme') : null);
        const savedLang = (sharedPrefs && sharedPrefs.lang) || (typeof localStorage !== 'undefined' ? localStorage.getItem('enexis_lang_mode') : null);
        if (params.get('creg')) { cngSimState.regionFilter = params.get('creg'); cngSimState.simRegion = params.get('creg'); }
        if (params.get('cverd')) cngSimState.nlVerdict = params.get('cverd');
        if (params.get('q')) { cngSimState.ledgerQuery = params.get('q'); if (lSearch) lSearch.value = cngSimState.ledgerQuery; }
        if (params.get('preset') && MCDA_PRESETS[params.get('preset')]) applyMcdaPreset(params.get('preset'));
        applyStudioTheme(params.get('theme') || savedTheme || 'academic-light', true);
        const initLang = params.get('lang') || savedLang || 'en-nl';
        applyLanguageMode(LANG_MODES.includes(initLang) ? initLang : 'en-nl', true);
        if (sharedPrefs && (sharedPrefs.hasExplicitTheme || sharedPrefs.hasExplicitLang) && typeof window.__enexisSyncPrefs === 'function') {
          window.__enexisSyncPrefs(currentStudioTheme, currentLangMode);
        }
        ['cng-regions', 'cng-intl-fit', 'cng-verdict', 'cng-ledger-cat', 'cng-sec-jumps'].forEach(g => syncFlipGlider(g, true));
      } catch (_) {
        renderCongestionCardsAndLedger('en-nl');
      }
      bootHydrating = false;
      if (canAnimate()) cascadeReveal('#cng-top5-cards-grid .subcard', 'boot-cng-top5');
    })();

    // Scroll-spy active section pill glider on grid_congestion_nl.html
    if (typeof window !== 'undefined' && typeof IntersectionObserver === 'function') {
      const secIds = ['cng-sec-what', 'cng-sec-damage', 'cng-sec-actors', 'cng-sec-intl', 'cng-sec-nltried', 'cng-sec-innov', 'cng-sec-top5', 'cng-sec-ledger'];
      const secEls = secIds.map(id => document.getElementById(id)).filter(Boolean);
      if (secEls.length) {
        const spyObserver = new IntersectionObserver((entries) => {
          const vis = entries.filter(en => en.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio);
          if (vis.length && vis[0].target && vis[0].target.id) {
            const activeId = vis[0].target.id;
            document.querySelectorAll('.section-jump-btn').forEach(b => b.classList.toggle('active', b.getAttribute('data-sec') === activeId));
            syncFlipGlider('cng-sec-jumps', false);
          }
        }, { threshold: [0.2, 0.45], rootMargin: '-84px 0px -45% 0px' });
        secEls.forEach(s => spyObserver.observe(s));
        TimerRegistry.onTeardown(() => spyObserver.disconnect());
      }
    }

    const CongestionPortalDev = Object.freeze({
      help() {
        return 'CongestionPortalDev: stats(), rerank(presetOrWeights), simulateRelief(opts), filter(opts), random(), export(fmt,scope), theme(id), lang(mode), diag()';
      },
      stats() {
        return {
          evidenceClaims: CONGESTION_DATA.evidence_ledger.length,
          visibleClaims: getFilteredCongestionLedger().length,
          top5Leader: evalCongestionMcda(currentLangMode)[0].item.id,
          mcdaPreset: cngSimState.mcdaPreset,
          reliefSim: evalCongestionReliefSim(false),
          theme: currentStudioTheme,
          langMode: currentLangMode,
          diagnosticMode: delightCtrl.getDiagnosticMode(),
          canAnimate: canAnimate(),
          isFramerMotion: M.isFramerMotion,
          motionEngine: M.isFramerMotion ? ('framer-motion@' + M.version) : 'builtin-spring',
          isDirty: delightCtrl.isDirty(),
          activeTimers: TimerRegistry.activeCount()
        };
      },
      rerank(arg = 'balanced') {
        if (typeof arg === 'string') return applyMcdaPreset(arg).map(r => ({ rank: r.liveRank, id: r.item.id, score: r.liveScore }));
        cngSimState.mcdaPreset = 'custom';
        Object.assign(cngSimState.weights, arg);
        return evalCongestionMcda(currentLangMode).map(r => ({ rank: r.liveRank, id: r.item.id, score: r.liveScore }));
      },
      simulateRelief(opts = {}) {
        if (opts.horizon) cngSimState.horizon = String(opts.horizon);
        if (opts.region) cngSimState.simRegion = String(opts.region);
        if (typeof opts.intensityPct === 'number') cngSimState.intensityPct = opts.intensityPct;
        if (opts.levers && typeof opts.levers === 'object') Object.assign(cngSimState.levers, opts.levers);
        return evalCongestionReliefSim(false);
      },
      filter({ region = 'ALL', verdict = 'ALL', cat = 'ALL', q = '' } = {}) {
        cngSimState.regionFilter = region;
        cngSimState.nlVerdict = verdict;
        cngSimState.ledgerCat = cat;
        cngSimState.ledgerQuery = String(q || '');
        if (lSearch) lSearch.value = cngSimState.ledgerQuery;
        renderCongestionCardsAndLedger(currentLangMode);
        return getFilteredCongestionLedger().length;
      },
      random() { return runSurpriseCongestionDiscovery(); },
      export(fmt = 'json', scope = 'all') { return generateCongestionExportPayload(fmt, scope); },
      theme(id) { return applyStudioTheme(id, false); },
      lang(mode) { return applyLanguageMode(mode, false); },
      diag() { return delightCtrl.toggleDiagnosticMode(false); },
      _internals: Object.freeze({
        canAnimate,
        evalUnderdampedSpring,
        M,
        TimerRegistry,
        AsyncGuard,
        CONGESTION_DATA,
        escapePriority: () => delightCtrl.handleEscapePriorityStack(null),
        importScenarioText: (name, txt) => delightCtrl.processImportedScenarioText(name, txt, AsyncGuard.next('file-import')),
        recordFault: (ctx, err) => delightCtrl.recordWorkspaceFault(ctx, err),
        recoverFault: () => delightCtrl.recoverWorkspaceFromFault()
      })
    });

    if (typeof window !== 'undefined') {
      window.CongestionPortalDev = CongestionPortalDev;
      window.AppDev = CongestionPortalDev;
    }
"""
)
