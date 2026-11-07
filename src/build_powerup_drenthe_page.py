"""
Deterministic Compiler for the Standalone PowerUp Drenthe Netcongestie Hackathon
(12 & 13 November 2026) 5-Track Coverage & DON-Regio Interactive Decision Page:
  - `pages/powerup_drenthe.html`
  - `data/powerup_drenthe_hackathon_tracks.json`

Maintains 100% parity with the suite's offline CSP invariants (zero external CDNs,
zero inline `on*=` attributes, local `../assets/vendor/framer-motion.js`), 5 Studio
Themes, 3-mode localization (`nl` | `en` | `en-nl`), 6-format Export Studio, and
`TimerRegistry` zero-leak teardown.
"""

from __future__ import annotations

from html_readability import readable_page

import json
from pathlib import Path

from html_delight_css import HEAD_DELIGHT_TAGS_SUBPAGE
from html_demo_assets import INLINE_CSS
from html_i18n_assets import I18N_BUNDLE
from html_standalone_delight_runtime import (
    STANDALONE_DELIGHT_CONTROLLER_JS,
    STANDALONE_DELIGHT_CORE_JS,
    STANDALONE_EXTRA_DELIGHT_CSS,
    build_standalone_modals_html,
)
from powerup_drenthe_assets import (
    POWERUP_CSS,
    POWERUP_UI_STRINGS,
    build_powerup_drenthe_payload,
)

POWERUP_SHORTCUT_CARDS_HTML = r"""
        <div class="subcard">
          <div class="font-bold mb-2">5 Challenge Tracks, DON Beslismodel &amp; Pubquiz</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Inspect Challenge Track (01&ndash;05)</span><span><kbd>1</kbd> &ndash; <kbd>5</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle DON Policy Preset</span><span><kbd>P</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Toggle Map Scope (DON 21 / All 43)</span><span><kbd>M</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Next Pubquiz Practice Question</span><span><kbd>Q</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Omnibox, Themes, Export &amp; Power Copy</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Focus Global Omnibox</span><span><kbd>/</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Theme / Language (NL/EN/EN+NL)</span><span><kbd>T</kbd> / <kbd>L</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Open 6-Format Export / Surprise</span><span><kbd>E</kbd> / <kbd>R</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Power Copy (Summary / MD / JSON)</span><span><kbd>Click</kbd> / <kbd>Shift</kbd> / <kbd>Alt</kbd></span></div>
        </div>
"""

POWERUP_RUNTIME_JS = r"""
    const PU_DATA = deepFreezeDataset(__RAW_POWERUP_DATA__);
    const PU_I18N = deepFreezeDataset(__RAW_I18N_BUNDLE__);
    const PU_EVENT_NOTE = 'Published event: 12–13 November 2026, 30 hours online. Not confirmed in the public sources checked on 30 October 2026: exact times, submission rules, track owners and eligibility of pre-existing work.';
    const PU_SCENARIO_NOTE = 'Authored synthetic planning illustration. Package benefits, costs, technician effort, weights and phase allocations are assumptions, not measured outcomes, an operator plan or legal connection priority.';

    const puState = {
      selectedTrackId: 'TRK-05',
      trackTierFilter: 'ALL',
      mapScope: 'DON_CORE',
      selectedStationCode: 'HGV',
      preset: 'balanced',
      wTech: 30,
      wCost: 25,
      wExec: 25,
      wSoc: 20,
      fteCapPct: 100,
      ttFilter: 'ALL',
      quizIdx: 0,
      quizSelectedOpt: -1,
      quizScore: 0,
      quizAnsweredCount: 0
    };

    const answeredQuizSet = new Set();
    const surpriseBag = new ShuffleBag(PU_DATA.don_regio_stations.length + PU_DATA.challenge_tracks.length);

    let currentStudioTheme = 'academic-light';
    let currentLangMode = 'en-nl';
    let bootHydrating = true;
    let delightCtrl = null;

    function pickLangField(obj, stem) {
      if (!obj) return '';
      if (currentLangMode === 'nl' && obj[stem + '_nl'] !== undefined) return obj[stem + '_nl'];
      if (currentLangMode === 'en' && obj[stem + '_en'] !== undefined) return obj[stem + '_en'];
      return obj[stem + '_ennl'] !== undefined ? obj[stem + '_ennl'] : (obj[stem + '_en'] || obj[stem + '_nl'] || '');
    }

    function syncUrlState() {
      if (bootHydrating || typeof window === 'undefined' || !window.history || typeof window.history.replaceState !== 'function') {
        return;
      }
      try {
        const sp = new URLSearchParams(window.location.search || '');
        sp.set('theme', currentStudioTheme);
        sp.set('lang', currentLangMode);
        sp.set('track', puState.selectedTrackId);
        sp.set('st', puState.selectedStationCode);
        if (puState.preset !== 'balanced') sp.set('preset', puState.preset);
        else sp.delete('preset');
        const qs = sp.toString();
        const nextUrl = (window.location.pathname || 'powerup_drenthe.html') + (qs ? '?' + qs : '') + (window.location.hash || '');
        window.history.replaceState(null, '', nextUrl);
      } catch (_) {}
    }

    function syncThemeRadioCards(themeId) {
      document.querySelectorAll('[data-theme-option]').forEach(card => {
        const isSel = card.getAttribute('data-theme-option') === themeId;
        card.setAttribute('aria-checked', isSel ? 'true' : 'false');
        card.setAttribute('tabindex', isSel ? '0' : '-1');
      });
    }

    function applyStudioTheme(themeId, silent) {
      const found = STUDIO_THEMES.find(t => t.id === themeId) || STUDIO_THEMES[0];
      currentStudioTheme = found.id;
      const root = document.documentElement;
      root.setAttribute('data-studio-theme', found.id);
      root.setAttribute('data-studio-mode', found.mode);
      if (found.mode === 'light') root.setAttribute('data-theme', 'light');
      else root.removeAttribute('data-theme');
      syncColorSchemeMeta(found.mode);

      const lbl = document.getElementById('theme-label-text');
      if (lbl) lbl.textContent = found.label;
      const dot = document.getElementById('theme-swatch-dot');
      if (dot) dot.style.background = found.swatch;
      syncThemeRadioCards(found.id);

      try { localStorage.setItem('enexis_studio_theme', found.id); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(found.id, currentLangMode);
      }
      if (delightCtrl) {
        delightCtrl.syncFaviconAndTitle(found.swatch, 'PowerUp Drenthe 2026 (' + puState.selectedTrackId + ') \u2014 NL Grid Research');
      }
      syncUrlState();
      if (!silent && !bootHydrating) {
        showRichToast({
          title: 'Theme: ' + found.label,
          detail: 'Synchronized across all 7 interactive suite pages',
          swatchColor: found.swatch,
          badge: 'THEME'
        });
      }
      return found.id;
    }

    function cycleStudioTheme() {
      const idx = STUDIO_THEMES.findIndex(t => t.id === currentStudioTheme);
      return applyStudioTheme(STUDIO_THEMES[(idx + 1) % STUDIO_THEMES.length].id, false);
    }

    function applyLanguageMode(mode, silent) {
      const valid = ['nl', 'en', 'en-nl'];
      currentLangMode = valid.includes(mode) ? mode : 'en-nl';
      document.documentElement.setAttribute('data-lang-mode', currentLangMode);
    document.documentElement.setAttribute('lang', currentLangMode === 'nl' ? 'nl' : 'en');
      const dict = PU_I18N[currentLangMode] || PU_I18N['en-nl'];

      ['nl', 'en', 'en-nl'].forEach(m => {
        const b = document.getElementById('lang-btn-' + m);
        if (b) {
          const act = m === currentLangMode;
          b.classList.toggle('active', act);
          b.setAttribute('aria-pressed', act ? 'true' : 'false');
          b.setAttribute('tabindex', act ? '0' : '-1');
        }
      });

      document.querySelectorAll('[data-i18n]').forEach(el => {
        const k = el.getAttribute('data-i18n');
        if (k && dict[k] !== undefined) el.textContent = dict[k];
      });
      document.querySelectorAll('[data-i18n-html]').forEach(el => {
        const k = el.getAttribute('data-i18n-html');
        if (k && dict[k] !== undefined) el.innerHTML = dict[k];
      });

      try { localStorage.setItem('enexis_lang_mode', currentLangMode); } catch (_) {}
      if (!silent && !bootHydrating && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(currentStudioTheme, currentLangMode);
      }

      renderAllPowerUpViews(true);
      syncUrlState();
      if (!silent && !bootHydrating) {
        showRichToast({
          title: currentLangMode === 'nl' ? 'Taal: Nederlands (NL)' : (currentLangMode === 'en' ? 'Language: English (EN)' : 'Mode: EN + NL Grid Terms'),
          detail: '5 Challenge Tracks, DON Beslismodel & Pubquiz localized',
          swatchColor: '#2563eb',
          badge: currentLangMode.toUpperCase()
        });
      }
      return currentLangMode;
    }

    function cycleLanguageMode() {
      const order = ['en-nl', 'nl', 'en'];
      const next = order[(order.indexOf(currentLangMode) + 1) % order.length];
      return applyLanguageMode(next, false);
    }

    /* ------------------------------------------------------------------ */
    /*  Section 1: Verified Event Basics & Preparation Questions          */
    /* ------------------------------------------------------------------ */
    function renderEventFacts() {
      // Dates and duration are published; no exact start or deadline is verified.
      const values = { 'pu-cd-days': 12, 'pu-cd-hrs': 13,
        'pu-cd-mins': PU_DATA.event_metadata.duration_hours,
        'pu-cd-secs': PU_DATA.event_metadata.partners.length };
      Object.entries(values).forEach(([id, value]) => {
        const el = document.getElementById(id);
        if (el) el.textContent = String(value);
      });
      const pEl = document.getElementById('pu-cd-phase');
      if (pEl) pEl.textContent = currentLangMode === 'nl'
        ? '12–13 november 2026 • exacte tijden en inzenddeadline niet bevestigd op 30 oktober 2026'
        : '12–13 November 2026 • exact times and submission deadline not confirmed on 30 October 2026';
    }

    function renderJuryCriteria() {
      const wrap = document.getElementById('pu-jury-cards');
      if (!wrap) return;
      wrap.innerHTML = PU_DATA.jury_criteria.map(c => (
        '<div class="subcard" data-spotlight>' +
          '<div class="flex items-center justify-between gap-1 mb-1">' +
            '<span class="badge badge-blue">' + escapeHtml(c.weight_label) + '</span>' +
            '<button type="button" class="copy-chip" data-copy-kind="jury" data-copy-key="' + escapeHtml(c.id) + '" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">' + escapeHtml(c.id) + '</button>' +
          '</div>' +
          '<div class="font-bold text-sm mb-1">' + escapeHtml(pickLangField(c, 'title')) + '</div>' +
          '<p class="text-xs text-muted" style="margin:0; line-height:1.5;">' + escapeHtml(pickLangField(c, 'desc')) + '</p>' +
        '</div>'
      )).join('');
    }

    /* ------------------------------------------------------------------ */
    /*  Section 2: Public Tracks & Available Inputs                      */
    /* ------------------------------------------------------------------ */
    const trackInputGroups = Object.freeze({
      PLANNING: ['TRK-02', 'TRK-05'], SCENARIOS: ['TRK-01', 'TRK-03'], SPATIAL: ['TRK-04']
    });

    function matchesTrackInputFilter(track) {
      return puState.trackTierFilter === 'ALL' ||
        (trackInputGroups[puState.trackTierFilter] || []).includes(track.id);
    }

    function renderTracksMatrix() {
      const listEl = document.getElementById('pu-tracks-list');
      const detailEl = document.getElementById('pu-track-inspector');
      if (!listEl || !detailEl) return;

      if (puState.trackTierFilter !== 'ALL' && !trackInputGroups[puState.trackTierFilter]) puState.trackTierFilter = 'ALL';
      ['ALL', 'PLANNING', 'SCENARIOS', 'SPATIAL'].forEach(f => {
        const btn = document.getElementById('pu-tf-' + f);
        if (btn) {
          const isAct = puState.trackTierFilter === f;
          btn.classList.toggle('active', isAct);
          btn.setAttribute('aria-pressed', isAct ? 'true' : 'false');
          btn.setAttribute('tabindex', isAct ? '0' : '-1');
        }
      });

      const visibleTracks = PU_DATA.challenge_tracks.filter(matchesTrackInputFilter);
      if (visibleTracks.length > 0 && !visibleTracks.some(t => t.id === puState.selectedTrackId)) {
        puState.selectedTrackId = visibleTracks[0].id;
      }

      listEl.innerHTML = visibleTracks.map(t => {
        const isSel = t.id === puState.selectedTrackId;
        const covLbl = currentLangMode === 'nl' ? 'Bronnen en open vragen' : 'Inputs and open questions';
        return (
          '<button type="button" class="pu-track-card' + (isSel ? ' active' : '') + '" ' +
          'id="pu-card-' + escapeHtml(t.id) + '" data-action="select-pu-track" data-track-id="' + escapeHtml(t.id) + '" ' +
          'aria-pressed="' + (isSel ? 'true' : 'false') + '">' +
            '<div class="flex flex-wrap items-center justify-between gap-1 mb-1">' +
              '<span class="mono text-xs font-bold" style="color:var(--blue-text);">Track 0' + t.track_num + ' &bull; Track owner unconfirmed</span>' +
              '<span class="badge badge-blue">' + escapeHtml(covLbl) + '</span>' +
            '</div>' +
            '<div class="font-bold text-sm mb-2">' + escapeHtml(pickLangField(t, 'title')) + '</div>' +
            '<div class="text-xs text-muted">' + escapeHtml(pickLangField(t, 'covered_evidence')) + '</div>' +
          '</button>'
        );
      }).join('');

      const sel = PU_DATA.challenge_tracks.find(t => t.id === puState.selectedTrackId) || PU_DATA.challenge_tracks[0];
      const lblPrompt = currentLangMode === 'nl' ? 'Publieke track in eigen woorden' : 'Public track paraphrase';
      const lblHave = currentLangMode === 'nl' ? 'Beschikbare invoer en beperkingen' : 'Available inputs and limitations';
      const lblGap = currentLangMode === 'nl' ? 'Voorgestelde toepassing en open vragen' : 'Suggested application and remaining questions';
      const lblLinks = currentLangMode === 'nl' ? 'Directe Bewijsstukken & Interactieve Modules:' : 'Direct Supporting Modules, PDFs & Datasets:';

      const linksHtml = sel.repo_links.map(lnk => {
        const href = (typeof window !== 'undefined' && typeof window.__enexisDecorateHref === 'function')
          ? window.__enexisDecorateHref(lnk.href, currentStudioTheme, currentLangMode)
          : lnk.href;
        return '<a href="' + escapeHtml(href) + '" class="btn-chip" style="text-decoration:none;">' + escapeHtml(lnk.label) + ' &rarr;</a>';
      }).join('');

      detailEl.innerHTML =
        '<div class="flex flex-wrap items-center justify-between gap-2 mb-2">' +
          '<div class="flex flex-wrap items-center gap-2">' +
            '<span class="badge badge-blue">Track 0' + sel.track_num + ' &bull; Public scope</span>' +
            '<span class="badge">Track owner unconfirmed</span>' +
          '</div>' +
          '<button type="button" class="copy-chip" data-copy-kind="track" data-copy-key="' + escapeHtml(sel.id) + '" title="Click: Summary • Shift+Click: Markdown • Alt+Click: JSON">Copy ' + escapeHtml(sel.id) + '</button>' +
        '</div>' +
        '<h3 style="margin:0 0 10px 0; font-size:18px;">' + escapeHtml(pickLangField(sel, 'title')) + '</h3>' +
        '<div class="subcard mb-2">' +
          '<div class="text-xs font-bold mb-1" style="color:var(--blue-text);">' + escapeHtml(lblPrompt) + '</div>' +
          '<p class="text-xs" style="margin:0; line-height:1.55;">' + escapeHtml(pickLangField(sel, 'prompt')) + '</p>' +
        '</div>' +
        '<div class="subcard mb-2" style="border-left:3px solid var(--emerald);">' +
          '<div class="text-xs font-bold mb-1" style="color:var(--emerald-text);">' + escapeHtml(lblHave) + '</div>' +
          '<p class="text-xs" style="margin:0; line-height:1.55;">' + escapeHtml(pickLangField(sel, 'covered_evidence')) + '</p>' +
        '</div>' +
        '<div class="subcard mb-3" style="border-left:3px solid var(--amber);">' +
          '<div class="text-xs font-bold mb-1" style="color:var(--amber-text);">' + escapeHtml(lblGap) + '</div>' +
          '<p class="text-xs" style="margin:0; line-height:1.55;">' + escapeHtml(pickLangField(sel, 'gap_delta')) + '</p>' +
        '</div>' +
        '<p class="text-xs text-muted mb-3">' + escapeHtml(currentLangMode === 'nl'
          ? 'Geen officiële juryscore of gemeten dekkingspercentage beschikbaar. De toepassingen zijn eigen voorstellen.'
          : 'No official jury score or measured coverage percentage is available. Applications are authored suggestions.') + '</p>' +
        '<div class="text-xs font-semibold text-muted mb-1">' + escapeHtml(lblLinks) + '</div>' +
        '<div class="flex flex-wrap gap-1">' + linksHtml + '</div>';
    }

    function selectPowerUpTrack(trackId, silent) {
      const found = PU_DATA.challenge_tracks.find(t => t.id === trackId);
      if (!found) return null;
      puState.selectedTrackId = found.id;
      if (!matchesTrackInputFilter(found)) {
        puState.trackTierFilter = 'ALL';
      }
      renderTracksMatrix();
      const det = document.getElementById('pu-track-inspector');
      if (det && !silent && !bootHydrating) animateContentSwap(det, 'pu-trk');
      syncUrlState();
      return found;
    }

    /* ------------------------------------------------------------------ */
    /*  Section 3: DON-Regio Interactive Map + Track 5 Beslismodel        */
    /* ------------------------------------------------------------------ */
    function computeRankedWorkPackages() {
      const wSum = Math.max(1, puState.wTech + puState.wCost + puState.wExec + puState.wSoc);
      const ranked = PU_DATA.don_work_packages.map(wp => {
        const composite = (
          wp.scores.tech * puState.wTech +
          wp.scores.cost * puState.wCost +
          wp.scores.exec * puState.wExec +
          wp.scores.soc * puState.wSoc
        ) / wSum;
        const bcRatio = wp.avoided_damage_eur_m / Math.max(0.1, wp.capex_eur_m);
        return {
          ...wp,
          composite: Number(composite.toFixed(1)),
          bcRatio: Number(bcRatio.toFixed(2))
        };
      }).sort((a, b) => (b.composite - a.composite) || (b.bcRatio - a.bcRatio));

      // Authored greedy phase allocation; assumed budgets, not an operator schedule or optimization proof.
      const p1Budget = Math.round(52 * (puState.fteCapPct / 100));
      const p2Budget = Math.round(58 * (puState.fteCapPct / 100));
      let cumFte = 0;
      return ranked.map((item, idx) => {
        cumFte += item.fte_months;
        let phase = '2027–2029';
        if (cumFte > p1Budget + p2Budget || item.earliest_year >= 2031) {
          phase = '2033–2035';
        } else if (cumFte > p1Budget || item.earliest_year >= 2029) {
          phase = '2030–2032';
        }
        return { ...item, rank: idx + 1, phase };
      });
    }

    function renderDonMapAndInspector(rankedWps) {
      ['DON_CORE', 'DRENTHE', 'RENDO', 'ALL_43'].forEach(sc => {
        const b = document.getElementById('pu-mapscope-' + sc);
        if (b) {
          const act = puState.mapScope === sc;
          b.classList.toggle('active', act);
          b.setAttribute('aria-pressed', act ? 'true' : 'false');
        }
      });

      const topStationCodes = new Set();
      rankedWps.slice(0, 3).forEach(w => w.station_codes.forEach(c => topStationCodes.add(c)));

      const nodesLayer = document.getElementById('pu-don-stations-layer');
      const clustersLayer = document.getElementById('pu-don-clusters-layer');
      if (clustersLayer && !clustersLayer.innerHTML) {
        clustersLayer.innerHTML = PU_DATA.don_regio_clusters.map(cl => {
          const sz = 6.2;
          const x0 = (cl.svg_x - sz / 2).toFixed(1);
          const y0 = (cl.svg_y - sz / 2).toFixed(1);
          return (
            '<g pointer-events="none">' +
              '<rect x="' + x0 + '" y="' + y0 + '" width="' + sz + '" height="' + sz + '" ' +
              'transform="rotate(45 ' + cl.svg_x + ' ' + cl.svg_y + ')" fill="var(--map-cluster-fill)" stroke="var(--map-marker-stroke)" stroke-width="1" />' +
            '</g>'
          );
        }).join('');
      }

      if (nodesLayer) {
        nodesLayer.innerHTML = PU_DATA.don_regio_stations.map(st => {
          const inScope =
            puState.mapScope === 'ALL_43' ||
            (puState.mapScope === 'DON_CORE' && st.is_don_core) ||
            (puState.mapScope === 'DRENTHE' && st.province === 'Drenthe') ||
            (puState.mapScope === 'RENDO' && st.is_rendo_border);

          const isSel = st.code === puState.selectedStationCode;
          const isTopPriority = topStationCodes.has(st.code);
          const fillCol = st.is_rendo_enclave
            ? '#7c3aed'
            : (st.deficit_2026_afname_mw >= 15 ? '#dc2626' : (st.deficit_2026_afname_mw > 0 || st.deficit_2026_opwek_mw > 0 ? '#d97706' : '#059669'));
          const r = st.is_don_core ? Math.max(4.6, Math.min(8.6, 4.4 + Math.sqrt(st.deficit_2026_afname_mw) * 0.65)) : 3.5;

          let rings = '';
          if (st.is_rendo_enclave) {
            rings += '<circle cx="' + st.svg_x + '" cy="' + st.svg_y + '" r="' + (r + 4.2).toFixed(1) + '" fill="none" stroke="#7c3aed" stroke-width="1.5" stroke-dasharray="2.5,2" pointer-events="none" />';
          }
          if (isTopPriority && inScope) {
            rings += '<circle cx="' + st.svg_x + '" cy="' + st.svg_y + '" r="' + (r + 6.8).toFixed(1) + '" fill="none" stroke="var(--emerald)" stroke-width="1.4" opacity="0.82" pointer-events="none" />';
          }
          if (isSel) {
            rings += '<circle cx="' + st.svg_x + '" cy="' + st.svg_y + '" r="' + (r + 9.4).toFixed(1) + '" fill="none" stroke="var(--blue)" stroke-width="2.1" pointer-events="none" />';
          }

          const showLbl = isSel || st.is_rendo_enclave || (inScope && (st.code === 'MP' || st.code === 'CVD' || st.code === 'VO' || st.code === 'EMW' || st.code === 'MAK' || st.code === 'OMD' || st.code === 'HDB' || st.code === 'ZLH'));
          const lblSvg = showLbl
            ? ('<text x="' + st.svg_x + '" y="' + (st.svg_y - r - 4.5).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="700" fill="var(--fg)" stroke="var(--card)" stroke-width="2.4" paint-order="stroke" pointer-events="none">' + escapeHtml(st.code) + '</text>')
            : '';

          return (
            '<g class="pu-st-node' + (inScope ? '' : ' dimmed') + '" role="button" tabindex="' + (isSel ? '0' : '-1') + '" ' +
            'data-action="select-don-station" data-st-code="' + escapeHtml(st.code) + '" ' +
            'aria-label="' + escapeHtml(st.station_name + ' (' + st.code + ')') + '">' +
              rings +
              '<circle cx="' + st.svg_x + '" cy="' + st.svg_y + '" r="' + r.toFixed(1) + '" fill="' + fillCol + '" stroke="var(--card)" stroke-width="1.2" />' +
              lblSvg +
            '</g>'
          );
        }).join('');
      }

      const st = PU_DATA.don_regio_stations.find(s => s.code === puState.selectedStationCode) || PU_DATA.don_regio_stations[0];
      const insp = document.getElementById('pu-station-hud');
      const telEl = document.getElementById('pu-hover-telemetry');
      if (telEl && st) {
        telEl.textContent = st.code + ' \u2022 ' + st.station_name + ' \u2022 RD (' + Math.round(st.rd_x) + ', ' + Math.round(st.rd_y) + ')';
      }
      if (insp && st) {
        const coupledWp = rankedWps.find(w => w.station_codes.includes(st.code));
        const enclaveBadge = st.is_rendo_enclave
          ? '<span class="badge badge-amber">N.V. RENDO Net-op-Net Enclave</span>'
          : (st.is_don_core ? '<span class="badge badge-blue">DON-Regio Core Station</span>' : '<span class="badge">Overijssel Context</span>');
        const atlasHref = (typeof window !== 'undefined' && typeof window.__enexisDecorateHref === 'function')
          ? window.__enexisDecorateHref('../index.html?prov=' + encodeURIComponent(st.province), currentStudioTheme, currentLangMode)
          : ('../index.html?prov=' + encodeURIComponent(st.province));

        insp.innerHTML =
          '<div class="flex flex-wrap items-center justify-between gap-1 mb-1">' +
            '<div class="flex flex-wrap items-center gap-1">' +
              '<strong>' + escapeHtml(st.station_name) + ' (' + escapeHtml(st.code) + ')</strong>' +
              '<span class="badge">' + escapeHtml(st.province + ' \u2022 ' + st.voltage_kv) + '</span>' +
              enclaveBadge +
            '</div>' +
            '<button type="button" class="copy-chip" data-copy-kind="station" data-copy-key="' + escapeHtml(st.code) + '">Copy ' + escapeHtml(st.code) + '</button>' +
          '</div>' +
          '<div class="grid-2 text-xs mb-2">' +
            '<div><strong>\'26 / \'35 Afname Deficit:</strong> <span class="mono" style="color:var(--red-text);">' + st.deficit_2026_afname_mw.toFixed(1) + ' &rarr; ' + st.deficit_2035_afname_mw.toFixed(1) + ' MW</span></div>' +
            '<div><strong>\'26 / \'35 Opwek Deficit:</strong> <span class="mono" style="color:var(--amber-text);">' + st.deficit_2026_opwek_mw.toFixed(1) + ' &rarr; ' + st.deficit_2035_opwek_mw.toFixed(1) + ' MW</span></div>' +
            '<div><strong>2026 Flex Need:</strong> <span class="mono">' + st.flex_2026_mwh.toLocaleString('en-US') + ' MWh</span></div>' +
            '<div><strong>Joint IBN:</strong> <span class="mono">' + escapeHtml(st.joint_ibn_year) + '</span> (' + escapeHtml(st.investment_status) + ')</div>' +
          '</div>' +
          '<div class="text-xs text-muted mb-2"><strong>IP2026 Measure (' + escapeHtml(st.investment_ids) + '):</strong> ' + escapeHtml(st.planned_measure) + '</div>' +
          '<p class="text-xs text-muted">Planning quantities; no metered shortage, hourly profile or connection entitlement is established. Map anchors are approximate.</p>' +
          '<div class="flex flex-wrap items-center justify-between gap-1 text-xs">' +
            '<span>' + (coupledWp ? ('<strong>Illustrative package rank #' + coupledWp.rank + ' (' + coupledWp.phase + '):</strong> Authored weighted score ' + coupledWp.composite + '/100 &bull; Assumed benefit/cost ' + coupledWp.bcRatio + 'x') : 'Contextual Overijssel HS/MS switchyard') + '</span>' +
            '<a href="' + escapeHtml(atlasHref) + '" class="btn-chip" style="text-decoration:none;">Open in GIS Atlas &rarr;</a>' +
          '</div>';
      }
    }

    function renderDonBeslismodel() {
      const ranked = computeRankedWorkPackages();

      const setTxt = (id, txt) => {
        const el = document.getElementById(id);
        if (el) el.textContent = txt;
      };
      setTxt('pu-val-wtech', puState.wTech + '%');
      setTxt('pu-val-wcost', puState.wCost + '%');
      setTxt('pu-val-wexec', puState.wExec + '%');
      setTxt('pu-val-wsoc', puState.wSoc + '%');
      setTxt('pu-val-fte', puState.fteCapPct + '%');

      const syncSlider = (id, v) => {
        const s = document.getElementById(id);
        if (s && Number(s.value) !== Number(v)) s.value = String(v);
      };
      syncSlider('pu-sl-tech', puState.wTech);
      syncSlider('pu-sl-cost', puState.wCost);
      syncSlider('pu-sl-exec', puState.wExec);
      syncSlider('pu-sl-soc', puState.wSoc);
      syncSlider('pu-sl-fte', puState.fteCapPct);

      ['balanced', 'exec_first', 'housing_care', 'industrial'].forEach(p => {
        const pb = document.getElementById('pu-preset-' + p);
        if (pb) {
          const act = puState.preset === p;
          pb.classList.toggle('active', act);
          pb.setAttribute('aria-pressed', act ? 'true' : 'false');
        }
      });

      const p1 = ranked.filter(w => w.phase === '2027–2029');
      const p2 = ranked.filter(w => w.phase === '2030–2032');
      const p3 = ranked.filter(w => w.phase === '2033–2035');

      const sumMw = arr => arr.reduce((s, x) => s + x.mw_unlocked, 0).toFixed(1);
      const sumHomes = arr => arr.reduce((s, x) => s + x.homes_eq, 0).toLocaleString('en-US');

      const phaseWrap = document.getElementById('pu-roadmap-phases');
      if (phaseWrap) {
        const phases = [
          { lbl: 'Illustrative phase 1: 2027–2029', col: 'var(--emerald)', items: p1 },
          { lbl: 'Illustrative phase 2: 2030–2032', col: 'var(--blue)', items: p2 },
          { lbl: 'Illustrative phase 3: 2033–2035', col: 'var(--amber)', items: p3 }
        ];
        phaseWrap.innerHTML = phases.map(ph => (
          '<div class="subcard" style="border-top:3px solid ' + ph.col + ';">' +
            '<div class="text-xs font-bold mb-1">' + escapeHtml(ph.lbl) + '</div>' +
            '<div class="mono font-bold text-sm" style="color:var(--fg);">Assumed ' + sumMw(ph.items) + ' MW &bull; ' + sumHomes(ph.items) + ' home equivalents</div>' +
            '<div class="text-xs text-muted mt-1">' +
              (ph.items.length ? ph.items.map(i => '#' + i.rank + ' ' + i.municipality.split(' (')[0]).join(' • ') : '0 queued in window') +
            '</div>' +
          '</div>'
        )).join('');
      }

      const listWrap = document.getElementById('pu-wp-ranked-list');
      if (listWrap) {
        listWrap.innerHTML = ranked.map(wp => {
          const phCls = wp.phase === '2027–2029' ? 'badge-emerald' : (wp.phase === '2030–2032' ? 'badge-blue' : 'badge-amber');
          return (
            '<div class="pu-wp-row" data-action="focus-wp-station" data-st-code="' + escapeHtml(wp.station_codes[0]) + '" style="cursor:pointer;">' +
              '<div class="flex flex-wrap items-center justify-between gap-1 mb-1">' +
                '<div class="flex flex-wrap items-center gap-1">' +
                  '<span class="badge badge-blue">Scenario #' + wp.rank + '</span>' +
                  '<strong class="text-xs">' + escapeHtml(wp.municipality) + '</strong>' +
                  '<span class="badge">' + escapeHtml(wp.dso_zone) + '</span>' +
                '</div>' +
                '<div class="flex items-center gap-1">' +
                  '<span class="badge ' + phCls + '">' + escapeHtml(wp.phase) + '</span>' +
                  '<span class="mono text-xs font-bold">Authored score ' + wp.composite.toFixed(1) + '/100</span>' +
                  '<button type="button" class="copy-chip" data-copy-kind="wp" data-copy-key="' + escapeHtml(wp.id) + '">' + escapeHtml(wp.id) + '</button>' +
                '</div>' +
              '</div>' +
              '<div class="text-xs mb-1">' + escapeHtml(pickLangField(wp, 'title')) + '</div>' +
              '<div class="flex flex-wrap items-center justify-between gap-1 text-xs text-muted">' +
                '<span>Assumed inputs: <strong>' + wp.mw_unlocked.toFixed(1) + ' MW</strong> &bull; ' + wp.homes_eq.toLocaleString('en-US') + ' home equivalents &bull; Cost €' + wp.capex_eur_m.toFixed(1) + 'M &bull; Benefit/cost ' + wp.bcRatio + 'x &bull; ' + wp.fte_months + ' FTE-months</span>' +
                '<span>Eligibility and deliverable benefits unassessed</span>' +
              '</div>' +
            '</div>'
          );
        }).join('');
      }

      renderDonMapAndInspector(ranked);
      return ranked;
    }

    function applyDonPreset(presetId, silent) {
      puState.preset = presetId;
      if (presetId === 'exec_first') {
        puState.wTech = 20; puState.wCost = 25; puState.wExec = 40; puState.wSoc = 15;
      } else if (presetId === 'housing_care') {
        puState.wTech = 20; puState.wCost = 15; puState.wExec = 20; puState.wSoc = 45;
      } else if (presetId === 'industrial') {
        puState.wTech = 45; puState.wCost = 30; puState.wExec = 15; puState.wSoc = 10;
      } else {
        puState.preset = 'balanced';
        puState.wTech = 30; puState.wCost = 25; puState.wExec = 25; puState.wSoc = 20;
      }
      const ranked = renderDonBeslismodel();
      if (!silent && !bootHydrating && delightCtrl) {
        delightCtrl.markWorkspaceDirty();
      }
      syncUrlState();
      return ranked;
    }

    /* ------------------------------------------------------------------ */
    /*  Section 4: 30-Hour Sprint Timetable                               */
    /* ------------------------------------------------------------------ */
    function renderTimetable() {
      const wrap = document.getElementById('pu-tt-cards');
      if (!wrap) return;
      if (!['ALL', 'THU', 'FRI', 'BOTH'].includes(puState.ttFilter)) puState.ttFilter = 'ALL';
      ['ALL', 'THU', 'FRI', 'BOTH'].forEach(f => {
        const b = document.getElementById('pu-ttbtn-' + f);
        if (b) {
          const act = puState.ttFilter === f;
          b.classList.toggle('active', act);
          b.setAttribute('aria-pressed', act ? 'true' : 'false');
        }
      });

      const items = PU_DATA.timetable.filter(s => {
        if (puState.ttFilter === 'THU') return s.day === 'THU' || s.day === 'BOTH';
        if (puState.ttFilter === 'FRI') return s.day === 'FRI' || s.day === 'BOTH';
        if (puState.ttFilter === 'BOTH') return s.day === 'BOTH';
        return true;
      });

      wrap.innerHTML = items.map(s => {
        const tTitle = currentLangMode === 'nl' ? s.title_nl : s.title_en;
        const tDet = currentLangMode === 'nl' ? s.detail_nl : s.detail_en;
        return (
          '<div class="pu-tt-card" data-spotlight>' +
            '<div>' +
              '<div class="flex items-center justify-between gap-1 mb-1">' +
                '<span class="mono text-xs font-bold">' + escapeHtml(s.date_label + ' \u2022 ' + (s.time || 'Exact time unconfirmed')) + '</span>' +
                '<span class="badge badge-blue">Public program phase</span>' +
              '</div>' +
              '<div class="font-bold text-sm mb-1">' + escapeHtml(tTitle) + '</div>' +
              '<p class="text-xs text-muted" style="margin:0; line-height:1.48;">' + escapeHtml(tDet) + '</p>' +
            '</div>' +
          '</div>'
        );
      }).join('');
    }

    /* ------------------------------------------------------------------ */
    /*  Section 5: Evidence Notes & Optional Practice Quiz               */
    /* ------------------------------------------------------------------ */
    function renderReconciliationAndQuiz() {
      const tbody = document.getElementById('pu-rec-tbody');
      if (tbody) {
        tbody.innerHTML = PU_DATA.baseline_reconciliation.map(r => {
          const mLbl = currentLangMode === 'nl' ? r.metric_nl : r.metric_en;
          const recLbl = currentLangMode === 'nl' ? r.reconciliation_nl : r.reconciliation_en;
          return (
            '<tr>' +
              '<td><strong>' + escapeHtml(mLbl) + '</strong></td>' +
              '<td class="mono text-xs">' + escapeHtml(r.hackpack_val) + '</td>' +
              '<td class="mono text-xs" style="color:var(--blue-text);">' + escapeHtml(r.repo_val) + '</td>' +
              '<td class="text-xs text-muted">' + escapeHtml(recLbl) + '</td>' +
            '</tr>'
          );
        }).join('');
      }

      const qBox = document.getElementById('pu-quiz-stage');
      if (!qBox) return;
      const total = PU_DATA.pubquiz_questions.length;
      const q = PU_DATA.pubquiz_questions[puState.quizIdx % total];
      const qText = currentLangMode === 'nl' ? q.q_nl : q.q_en;
      const opts = currentLangMode === 'nl' ? q.options_nl : q.options_en;
      const explain = currentLangMode === 'nl' ? q.explain_nl : q.explain_en;
      const hasAnswered = puState.quizSelectedOpt >= 0;

      const scoreBadge = document.getElementById('pu-quiz-score-badge');
      if (scoreBadge) {
        scoreBadge.textContent = 'Score: ' + puState.quizScore + ' / ' + puState.quizAnsweredCount + ' (' + (puState.quizIdx + 1) + '/' + total + ')';
      }

      qBox.innerHTML =
        '<div class="text-xs font-bold mb-1" style="color:var(--amber-text);">Question ' + (puState.quizIdx + 1) + ' of ' + total + ' &bull; ' + escapeHtml(q.id) + '</div>' +
        '<div class="font-bold text-sm mb-3" style="line-height:1.45;">' + escapeHtml(qText) + '</div>' +
        '<div style="display:flex; flex-direction:column; gap:7px;">' +
          opts.map((optTxt, idx) => {
            let cls = 'pu-quiz-opt';
            if (hasAnswered) {
              if (idx === q.correct_idx) cls += ' is-correct';
              else if (idx === puState.quizSelectedOpt) cls += ' is-wrong';
            }
            const letter = String.fromCharCode(65 + idx);
            return (
              '<button type="button" class="' + cls + '" data-action="answer-pu-quiz" data-opt-idx="' + idx + '">' +
                '<span class="badge">' + letter + '</span>' +
                '<span>' + escapeHtml(optTxt) + '</span>' +
              '</button>'
            );
          }).join('') +
        '</div>' +
        (hasAnswered
          ? ('<div class="subcard mt-3 text-xs" style="border-left:3px solid ' + (puState.quizSelectedOpt === q.correct_idx ? 'var(--emerald)' : 'var(--red)') + ';">' +
              '<strong>' + (puState.quizSelectedOpt === q.correct_idx ? (currentLangMode === 'nl' ? 'Correct! ' : 'Correct! ') : (currentLangMode === 'nl' ? 'Let op: ' : 'Key Insight: ')) + '</strong>' +
              escapeHtml(explain) +
            '</div>')
          : '') +
        '<div class="flex items-center justify-between mt-3">' +
          '<button type="button" class="btn-chip" data-action="prev-pu-quiz">&larr; Prev</button>' +
          '<button type="button" class="btn-chip active" data-action="next-pu-quiz">' + (currentLangMode === 'nl' ? 'Volgende Vraag (Q) &rarr;' : 'Next Question (Q) &rarr;') + '</button>' +
        '</div>';
    }

    function answerQuizOption(optIdx) {
      const q = PU_DATA.pubquiz_questions[puState.quizIdx % PU_DATA.pubquiz_questions.length];
      puState.quizSelectedOpt = optIdx;
      if (!answeredQuizSet.has(q.id)) {
        answeredQuizSet.add(q.id);
        puState.quizAnsweredCount += 1;
        if (optIdx === q.correct_idx) puState.quizScore += 1;
      }
      renderReconciliationAndQuiz();
      return optIdx === q.correct_idx;
    }

    function renderAllPowerUpViews() {
      renderEventFacts();
      renderJuryCriteria();
      renderTracksMatrix();
      renderDonBeslismodel();
      renderTimetable();
      renderReconciliationAndQuiz();
    }

    /* ------------------------------------------------------------------ */
    /*  Power Copy, Omnibox, 6-Format Export & Surprise Discovery         */
    /* ------------------------------------------------------------------ */
    function buildPowerUpCopy(kind, key, ev) {
      const isShift = Boolean(ev && ev.shiftKey);
      const isAlt = Boolean(ev && ev.altKey);
      let record = null;
      let title = key;
      let summary = '';

      if (kind === 'track') {
        record = PU_DATA.challenge_tracks.find(t => t.id === key);
        if (record) {
          title = record.id + ' (' + record.owner + ')';
          summary = record.id + ' — ' + pickLangField(record, 'title') + ': ' + pickLangField(record, 'covered_evidence') + ' Suggested application: ' + pickLangField(record, 'gap_delta') + ' ' + PU_EVENT_NOTE;
        }
      } else if (kind === 'station') {
        record = PU_DATA.don_regio_stations.find(s => s.code === key);
        if (record) {
          title = record.station_name + ' (' + record.code + ')';
          summary = record.station_name + ' (' + record.province + ', ' + record.code + '): planning demand deficit, 2026 ' + record.deficit_2026_afname_mw + ' MW -> 2035 ' + record.deficit_2035_afname_mw + ' MW; theoretical flexibility energy ' + record.flex_2026_mwh + ' MWh; planned IBN ' + record.joint_ibn_year + '. Different planning bases; no metered shortage, hourly chronology or connection entitlement is established.';
        }
      } else if (kind === 'wp') {
        record = computeRankedWorkPackages().find(w => w.id === key);
        if (record) {
          title = record.id + ' #' + record.rank;
          summary = record.id + ' (Illustrative rank #' + record.rank + ', ' + record.phase + ') — ' + record.municipality + ': assumed ' + record.mw_unlocked + ' MW, assumed benefit/cost ' + record.bcRatio + 'x, authored score ' + record.composite + '/100. ' + PU_SCENARIO_NOTE;
        }
      } else if (kind === 'jury') {
        record = PU_DATA.jury_criteria.find(j => j.id === key);
        if (record) {
          title = record.id;
          summary = 'Authored preparation question, not an official judging criterion. ' + pickLangField(record, 'title') + ': ' + pickLangField(record, 'desc');
        }
      }
      if (!record) return null;
      const sourceContext = kind === 'track'
        ? 'Public track paraphrase: https://www.powerup-drenthe.nl/ ; repository applications are authored.'
        : (kind === 'station'
          ? 'Enexis IP2026 planning context; see ../data/enexis_v2_data_schema_and_lineage.json for field provenance and limits.'
          : 'Repository-authored ' + (kind === 'wp' ? 'synthetic scenario; not an empirical benefit-cost analysis.' : 'preparation advice; no official rubric established.'));
      if (isAlt) {
        return { fmt: 'JSON Record', title, text: JSON.stringify({ ...record, source_context: sourceContext, evidence_note: summary }, null, 2), swatch: '#38bdf8' };
      }
      if (isShift) {
        return { fmt: 'Markdown Citation', title, text: '- **' + title + '**: ' + summary + '\n\n' + sourceContext, swatch: '#a855f7' };
      }
      return { fmt: 'Summary', title, text: summary, swatch: '#10b981' };
    }

    function searchPowerUpOmnibox(q) {
      const results = [];
      PU_DATA.challenge_tracks.forEach(t => {
        const hay = (t.id + ' ' + t.owner + ' ' + t.title_nl + ' ' + t.title_en + ' ' + t.prompt_nl).toLowerCase();
        if (hay.includes(q)) {
          results.push({ kind: 'track', key: t.id, badge: t.id, badgeClass: 'badge-blue', title: pickLangField(t, 'title'), meta: 'Public scope; application authored • ' + t.owner });
        }
      });
      PU_DATA.don_work_packages.forEach(wp => {
        const hay = (wp.id + ' ' + wp.municipality + ' ' + wp.dso_zone + ' ' + wp.title_nl + ' ' + wp.title_en).toLowerCase();
        if (hay.includes(q)) {
          results.push({ kind: 'wp', key: wp.station_codes[0], badge: wp.id, badgeClass: 'badge-emerald', title: wp.municipality, meta: 'Synthetic package • assumed ' + wp.mw_unlocked + ' MW; benefits unverified' });
        }
      });
      PU_DATA.don_regio_stations.forEach(s => {
        const hay = (s.code + ' ' + s.station_name + ' ' + s.province + ' ' + s.planned_measure).toLowerCase();
        if (hay.includes(q)) {
          results.push({ kind: 'station', key: s.code, badge: s.code, badgeClass: s.is_rendo_enclave ? 'badge-amber' : 'badge-blue', title: s.station_name, meta: s.province + ' • IBN ' + s.joint_ibn_year });
        }
      });
      return results;
    }

    function handlePowerUpOmniboxJump(kind, key) {
      if (kind === 'track') {
        selectPowerUpTrack(key, false);
        const sec = document.getElementById('pu-sec-tracks');
        if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: 'smooth', block: 'start' });
      } else if (kind === 'station' || kind === 'wp') {
        puState.selectedStationCode = key;
        puState.mapScope = 'ALL_43';
        renderDonBeslismodel();
        const sec = document.getElementById('pu-sec-don');
        if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }

    function generatePowerUpExport(fmt, scope) {
      const ranked = computeRankedWorkPackages();
      const tracks = scope === 'active'
        ? PU_DATA.challenge_tracks.filter(t => t.id === puState.selectedTrackId)
        : PU_DATA.challenge_tracks;
      const stem = 'powerup_drenthe_2026_' + (scope === 'active' ? puState.selectedTrackId.toLowerCase() : 'full_suite');

      if (fmt === 'csv') {
        const header = 'illustrative_rank,id,assumed_phase,municipality,dso_zone,assumed_mw,assumed_home_equivalents,assumed_cost_eur_m,assumed_benefit_cost_ratio,authored_score,evidence_note,event_note';
        const csvCell = value => '"' + String(value).replace(/"/g, '""') + '"';
        const rows = ranked.map(w =>
          [w.rank, w.id, w.phase, w.municipality, w.dso_zone, w.mw_unlocked, w.homes_eq, w.capex_eur_m, w.bcRatio, w.composite, PU_SCENARIO_NOTE, PU_EVENT_NOTE].map(csvCell).join(',')
        );
        return { filename: stem + '_don_roadmap.csv', mime: 'text/csv;charset=utf-8', content: [header, ...rows].join('\n') };
      }
      if (fmt === 'md') {
        const mdTracks = tracks.map(t => '- **' + t.id + ':** ' + pickLangField(t, 'title') + ' — ' + t.owner + '. Available inputs: ' + pickLangField(t, 'covered_evidence') + ' ' + pickLangField(t, 'gap_delta')).join('\n');
        const mdWps = ranked.map(w => '| #' + w.rank + ' | `' + w.id + '` | ' + w.phase + ' | ' + w.municipality + ' | +' + w.mw_unlocked + ' MW | ' + w.bcRatio + 'x | **' + w.composite + '** |').join('\n');
        const content = '# PowerUp Drenthe 2026 — Public tracks and illustrative planning\n\n' + PU_EVENT_NOTE + '\n\nOfficial portal: https://www.powerup-drenthe.nl/\n\n## Selected public track paraphrases\n\n' + mdTracks +
          '\n\n## Authored DON scenario (2027–2035)\n\n' + PU_SCENARIO_NOTE + '\n\n| Illustrative rank | ID | Assumed phase | Municipality | Assumed MW | Assumed benefit/cost | Authored score |\n|---|---|---|---|---|---|---|\n' + mdWps + '\n';
        return { filename: stem + '.md', mime: 'text/markdown;charset=utf-8', content };
      }
      if (fmt === 'css') {
        return {
          filename: 'powerup_drenthe_tokens.css',
          mime: 'text/css;charset=utf-8',
          content: '/* Appearance and authored scenario settings; no measured technician capacity. */\n:root {\n  --pu-theme: "' + currentStudioTheme + '";\n  --pu-lang: "' + currentLangMode + '";\n  --pu-don-fte-pct: ' + puState.fteCapPct + '%;\n}\n'
        };
      }
      if (fmt === 'svg') {
        const svgEl = document.getElementById('pu-don-svg');
        const rawSvg = svgEl ? svgEl.outerHTML : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 548"></svg>';
        const annotatedSvg = rawSvg.replace(/(<svg\b[^>]*>)/, '$1<title>DON planning context and illustrative package ranking</title><desc>Approximate map anchors and authored DON selection. Planning fields are not telemetry; rank highlights represent a synthetic scenario, not connection priority.</desc>');
        return { filename: stem + '_don_map.svg', mime: 'image/svg+xml;charset=utf-8', content: annotatedSvg };
      }
      if (fmt === 'html') {
        return {
          filename: stem + '_brief.html',
          mime: 'text/html;charset=utf-8',
          content: '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>PowerUp Drenthe Scenario Brief</title></head><body><h1>Illustrative DON scenario rank #1: ' +
            escapeHtml(ranked[0].municipality) + '</h1><p>Authored weighted score: ' + ranked[0].composite + '/100; assumed phase: ' + ranked[0].phase + '</p><p>' + escapeHtml(PU_SCENARIO_NOTE) + '</p><p>' + escapeHtml(PU_EVENT_NOTE) + '</p><p><a href="https://www.powerup-drenthe.nl/">Official event portal</a></p></body></html>'
        };
      }
      return {
        filename: stem + '.json',
        mime: 'application/json;charset=utf-8',
        content: JSON.stringify({
          dataset: PU_DATA.dataset_id,
          event_metadata: PU_DATA.event_metadata,
          event_note: PU_EVENT_NOTE,
          scenario_note: PU_SCENARIO_NOTE,
          state: { ...puState, theme: currentStudioTheme, lang: currentLangMode },
          tracks,
          don_ranked_roadmap: ranked
        }, null, 2)
      };
    }

    function applyPowerUpImport(filename, rawText) {
      const prev = { ...puState };
      if (/\.json$/i.test(filename)) {
        const parsed = JSON.parse(rawText);
        const st = parsed.state || parsed;
        if (st.selectedTrackId && PU_DATA.challenge_tracks.some(t => t.id === st.selectedTrackId)) {
          puState.selectedTrackId = st.selectedTrackId;
        }
        if (st.selectedStationCode && PU_DATA.don_regio_stations.some(s => s.code === st.selectedStationCode)) {
          puState.selectedStationCode = st.selectedStationCode;
        }
        if (typeof st.wTech === 'number') puState.wTech = M.clamp(0, 100, st.wTech);
        if (typeof st.wCost === 'number') puState.wCost = M.clamp(0, 100, st.wCost);
        if (typeof st.wExec === 'number') puState.wExec = M.clamp(0, 100, st.wExec);
        if (typeof st.wSoc === 'number') puState.wSoc = M.clamp(0, 100, st.wSoc);
        if (typeof st.fteCapPct === 'number') puState.fteCapPct = M.clamp(60, 140, st.fteCapPct);
        renderAllPowerUpViews();
        return {
          ok: true,
          reason: 'Imported ' + filename,
          detail: 'Restored Track ' + puState.selectedTrackId + ' & DON weights',
          undoAction: () => {
            Object.assign(puState, prev);
            renderAllPowerUpViews();
          }
        };
      }
      return { ok: false, error: 'Unsupported scenario file' };
    }

    function triggerPowerUpSurprise() {
      const pick = surpriseBag.next();
      if (pick < PU_DATA.challenge_tracks.length) {
        const trk = PU_DATA.challenge_tracks[pick];
        selectPowerUpTrack(trk.id, false);
        showRichToast({
          title: 'Track 0' + trk.track_num + ': ' + pickLangField(trk, 'title'),
          detail: trk.owner + ' \u2022 Public scope; repository application is authored',
          swatchColor: '#2563eb',
          badge: trk.id
        });
      } else {
        const st = PU_DATA.don_regio_stations[(pick - PU_DATA.challenge_tracks.length) % PU_DATA.don_regio_stations.length];
        puState.selectedStationCode = st.code;
        puState.mapScope = 'ALL_43';
        renderDonBeslismodel();
        showRichToast({
          title: st.station_name + ' (' + st.code + ')',
          detail: st.province + ' \u2022 IBN ' + st.joint_ibn_year + ' \u2022 Flex ' + st.flex_2026_mwh + ' MWh',
          swatchColor: st.is_rendo_enclave ? '#7c3aed' : '#10b981',
          badge: 'DON STATION'
        });
      }
    }

    /* ------------------------------------------------------------------ */
    /*  Initialize Delight Controller, Listeners & Console API            */
    /* ------------------------------------------------------------------ */
    delightCtrl = createStandaloneDelightController({
      appName: 'PowerUp Drenthe 2026 & DON-Regio Suite v2.2',
      themeBtnId: 'theme-toggle-btn',
      diagBtnId: 'pu-diag-switch',
      getTheme: () => currentStudioTheme,
      setTheme: (id) => applyStudioTheme(id, false),
      cycleTheme: () => cycleStudioTheme(),
      getLang: () => currentLangMode,
      setLang: (m) => applyLanguageMode(m, false),
      cycleLang: () => cycleLanguageMode(),
      getDatasetCounts: () => ({
        challenge_tracks: PU_DATA.challenge_tracks.length,
        don_stations: PU_DATA.don_regio_stations.length,
        don_work_packages: PU_DATA.don_work_packages.length,
        timetable_slots: PU_DATA.timetable.length,
        pubquiz_questions: PU_DATA.pubquiz_questions.length
      }),
      hasTransientFilters: () => puState.trackTierFilter !== 'ALL' || puState.mapScope !== 'DON_CORE' || puState.preset !== 'balanced' || puState.ttFilter !== 'ALL',
      onResetFilters: (silent) => {
        puState.trackTierFilter = 'ALL';
        puState.mapScope = 'DON_CORE';
        puState.ttFilter = 'ALL';
        puState.fteCapPct = 100;
        applyDonPreset('balanced', true);
        renderAllPowerUpViews();
        if (!silent) {
          showRichToast({ title: 'Filters & DON Weights Reset', detail: 'Restored authored DON selection and example preference weights', swatchColor: '#10b981', badge: 'RESET' });
        }
      },
      generateExportPayload: generatePowerUpExport,
      applyImportedScenario: applyPowerUpImport,
      buildPowerCopy: buildPowerUpCopy,
      searchOmnibox: searchPowerUpOmnibox,
      onOmniboxJump: handlePowerUpOmniboxJump,
      onSurpriseMe: triggerPowerUpSurprise,
      onCustomAction: (action, el) => {
        if (action === 'set-lang-mode') {
          applyLanguageMode(el.getAttribute('data-lang'), false);
        } else if (action === 'scroll-pu-sec') {
          const sec = document.getElementById(el.getAttribute('data-target'));
          if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: 'smooth', block: 'start' });
        } else if (action === 'select-pu-track') {
          selectPowerUpTrack(el.getAttribute('data-track-id'), false);
        } else if (action === 'filter-pu-tracks') {
          puState.trackTierFilter = el.getAttribute('data-tier') || 'ALL';
          renderTracksMatrix();
        } else if (action === 'set-pu-mapscope') {
          puState.mapScope = el.getAttribute('data-scope') || 'DON_CORE';
          renderDonBeslismodel();
        } else if (action === 'select-don-station' || action === 'focus-wp-station') {
          const code = el.getAttribute('data-st-code');
          if (code) {
            puState.selectedStationCode = code;
            renderDonBeslismodel();
          }
        } else if (action === 'set-don-preset') {
          applyDonPreset(el.getAttribute('data-preset') || 'balanced', false);
        } else if (action === 'filter-pu-tt') {
          puState.ttFilter = el.getAttribute('data-tt') || 'ALL';
          renderTimetable();
        } else if (action === 'answer-pu-quiz') {
          answerQuizOption(Number(el.getAttribute('data-opt-idx')));
        } else if (action === 'next-pu-quiz') {
          puState.quizIdx = (puState.quizIdx + 1) % PU_DATA.pubquiz_questions.length;
          puState.quizSelectedOpt = -1;
          renderReconciliationAndQuiz();
        } else if (action === 'prev-pu-quiz') {
          puState.quizIdx = (puState.quizIdx - 1 + PU_DATA.pubquiz_questions.length) % PU_DATA.pubquiz_questions.length;
          puState.quizSelectedOpt = -1;
          renderReconciliationAndQuiz();
        }
      },
      onCustomShortcut: (key, ev) => {
        if (['1', '2', '3', '4', '5'].includes(key)) {
          ev.preventDefault();
          selectPowerUpTrack('TRK-0' + key, false);
        } else if (key === 'p' || key === 'P') {
          ev.preventDefault();
          const presets = ['balanced', 'exec_first', 'housing_care', 'industrial'];
          const next = presets[(presets.indexOf(puState.preset) + 1) % presets.length];
          applyDonPreset(next, false);
        } else if (key === 'm' || key === 'M') {
          ev.preventDefault();
          puState.mapScope = puState.mapScope === 'DON_CORE' ? 'ALL_43' : 'DON_CORE';
          renderDonBeslismodel();
        } else if (key === 'q' || key === 'Q') {
          ev.preventDefault();
          puState.quizIdx = (puState.quizIdx + 1) % PU_DATA.pubquiz_questions.length;
          puState.quizSelectedOpt = -1;
          renderReconciliationAndQuiz();
        }
      }
    });

    delightCtrl.bindSharedInteractions();

    // Bind live DON-Regio MCDA weight sliders
    [
      ['pu-sl-tech', 'wTech'],
      ['pu-sl-cost', 'wCost'],
      ['pu-sl-exec', 'wExec'],
      ['pu-sl-soc', 'wSoc'],
      ['pu-sl-fte', 'fteCapPct']
    ].forEach(([sliderId, prop]) => {
      const sl = document.getElementById(sliderId);
      if (sl) {
        sl.addEventListener('input', (e) => {
          puState[prop] = Number(e.target.value);
          if (prop !== 'fteCapPct') puState.preset = 'custom';
          renderDonBeslismodel();
          delightCtrl.markWorkspaceDirty();
        });
      }
    });

    // Boot Hydration from URL / window.name / localStorage
    (function hydrateBoot() {
      let initTheme = 'academic-light';
      let initLang = 'en-nl';
      let sharedPrefs = null;
      try {
        const sp = new URLSearchParams((typeof window !== 'undefined' && window.location && window.location.search) || '');
        sharedPrefs = (typeof window !== 'undefined' && typeof window.__enexisReadPrefs === 'function')
          ? window.__enexisReadPrefs('academic-light', 'en-nl')
          : null;
        const storedTh = (sharedPrefs && sharedPrefs.theme) || (typeof localStorage !== 'undefined' ? localStorage.getItem('enexis_studio_theme') : null);
        const storedLg = (sharedPrefs && sharedPrefs.lang) || (typeof localStorage !== 'undefined' ? localStorage.getItem('enexis_lang_mode') : null);
        initTheme = sp.get('theme') || storedTh || 'academic-light';
        initLang = sp.get('lang') || storedLg || 'en-nl';
        const qTrk = sp.get('track');
        if (qTrk && PU_DATA.challenge_tracks.some(t => t.id === qTrk)) puState.selectedTrackId = qTrk;
        const qSt = sp.get('st');
        if (qSt && PU_DATA.don_regio_stations.some(s => s.code === qSt)) puState.selectedStationCode = qSt;
        const qPr = sp.get('preset');
        if (qPr && ['balanced', 'exec_first', 'housing_care', 'industrial'].includes(qPr)) {
          applyDonPreset(qPr, true);
        }
      } catch (_) {}

      applyStudioTheme(initTheme, true);
      applyLanguageMode(initLang, true);
      if (sharedPrefs && (sharedPrefs.hasExplicitTheme || sharedPrefs.hasExplicitLang) && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(currentStudioTheme, currentLangMode);
      }

      syncAllFlipGliders(true);
      bootHydrating = false;
    })();

    const PowerUpDev = Object.freeze({
      help() {
        return 'PowerUpDev: stats(), selectTrack("TRK-01".."TRK-05"), filterTracks("ALL"|"PLANNING"|"SCENARIOS"|"SPATIAL"), selectStation(code), setMapScope(scope), setPreset(id), applyPreset(id), setWeights({tech,cost,exec,soc,ftePct}), filterSchedule("ALL"|"THU"|"FRI"|"BOTH"), answerQuiz(optIdx), random(), export(fmt,scope), theme(id), lang(mode), diag()';
      },
      stats() {
        const ranked = computeRankedWorkPackages();
        return {
          theme: currentStudioTheme,
          lang: currentLangMode,
          langMode: currentLangMode,
          selectedTrack: puState.selectedTrackId,
          selectedStation: puState.selectedStationCode,
          mapScope: puState.mapScope,
          preset: puState.preset,
          topWorkPackage: ranked[0] ? ranked[0].id : '',
          topWorkPackageScore: ranked[0] ? ranked[0].composite : 0,
          tracksCount: PU_DATA.challenge_tracks.length,
          stationsCount: PU_DATA.don_regio_stations.length,
          donStationsCount: PU_DATA.don_regio_stations.length,
          workPackagesCount: PU_DATA.don_work_packages.length,
          timetableCount: PU_DATA.timetable.length,
          quizCount: PU_DATA.pubquiz_questions.length,
          quizScore: puState.quizScore,
          isFramerMotion: M.isFramerMotion,
          motionEngine: M.isFramerMotion ? ('framer-motion@' + M.version) : 'builtin-spring',
          activeTimers: TimerRegistry.activeCount(),
          isDirty: delightCtrl.isDirty()
        };
      },
      selectTrack: (id) => selectPowerUpTrack(id, false),
      filterTracks: (tier) => { puState.trackTierFilter = tier || 'ALL'; renderTracksMatrix(); return puState.trackTierFilter; },
      selectStation: (code) => { puState.selectedStationCode = code; return renderDonBeslismodel(); },
      setMapScope: (sc) => { puState.mapScope = sc; return renderDonBeslismodel(); },
      setPreset: (id) => applyDonPreset(id, false),
      applyPreset: (id) => applyDonPreset(id, false),
      setWeights({ tech, cost, exec, soc, ftePct } = {}) {
        if (typeof tech === 'number') puState.wTech = M.clamp(0, 100, tech);
        if (typeof cost === 'number') puState.wCost = M.clamp(0, 100, cost);
        if (typeof exec === 'number') puState.wExec = M.clamp(0, 100, exec);
        if (typeof soc === 'number') puState.wSoc = M.clamp(0, 100, soc);
        if (typeof ftePct === 'number') puState.fteCapPct = M.clamp(60, 140, ftePct);
        puState.preset = 'custom';
        return renderDonBeslismodel();
      },
      filterSchedule: (m) => { puState.ttFilter = m || 'ALL'; renderTimetable(); return puState.ttFilter; },
      answerQuiz: (optIdx) => answerQuizOption(optIdx),
      random: () => triggerPowerUpSurprise(),
      export: (fmt = 'json', scope = 'active') => generatePowerUpExport(fmt, scope),
      theme: (id) => applyStudioTheme(id, false),
      lang: (m) => applyLanguageMode(m, false),
      diag: () => delightCtrl.buildPiiFreeDiagnosticBundle(),
      _internals: Object.freeze({ M, canAnimate, TimerRegistry, AsyncGuard, delightCtrl, puState, PU_DATA })
    });

    if (typeof window !== 'undefined') {
      window.PowerUpDev = PowerUpDev;
      window.AppDev = PowerUpDev;
    }
"""


def build_powerup_drenthe_page() -> Path:
    """Compile `data/powerup_drenthe_hackathon_tracks.json` and `pages/powerup_drenthe.html`."""
    base_dir = Path(__file__).resolve().parent.parent
    payload, svg_layers = build_powerup_drenthe_payload(base_dir)

    json_out = base_dir / "data" / "powerup_drenthe_hackathon_tracks.json"
    json_out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    merged_i18n = {}
    for mode in ("en-nl", "nl", "en"):
        merged_i18n[mode] = {
            **I18N_BUNDLE["ui"][mode],
            **POWERUP_UI_STRINGS[mode],
        }

    modals_html = build_standalone_modals_html(
        POWERUP_SHORTCUT_CARDS_HTML,
        scope_active_label="Scope: Selected Challenge Track & Ranked DON Roadmap",
        scope_all_label="Scope: All 5 Tracks, 43 Regional Stations & 10 DON Packages",
    )

    runtime_js = POWERUP_RUNTIME_JS.replace(
        "__RAW_POWERUP_DATA__", json.dumps(payload, ensure_ascii=False)
    ).replace("__RAW_I18N_BUNDLE__", json.dumps(merged_i18n, ensure_ascii=False))

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PowerUp Drenthe 2026 — Public Tracks, Evidence &amp; Illustrative Planning</title>
  {HEAD_DELIGHT_TAGS_SUBPAGE}
  <style>{INLINE_CSS}\n{STANDALONE_EXTRA_DELIGHT_CSS}\n{POWERUP_CSS}</style>
</head>
<body>
<div id="scrollProgressBar" aria-hidden="true"></div>
<div id="sr-live-announcer" class="sr-only" aria-live="polite" aria-atomic="true"></div>

<div class="topbar-shell">
  <div class="utility-bar" role="region" aria-label="PowerUp Drenthe Hackathon Navigation, Omnibox &amp; Export Controls">
    <div class="flex flex-wrap items-center gap-2">
      <a href="start.html" class="topbar-brand" style="text-decoration:none; color:inherit;" title="Open Project Starting Portal (pages/start.html)">
        <span class="topbar-mark" aria-hidden="true">PU</span>
        <span data-i18n="puBrand">PowerUp Drenthe '26</span>
        <span class="topbar-sub" data-i18n="puBrandSub">&bull; 5 Tracks &amp; DON-Regio</span>
      </a>
      <a href="../index.html" class="btn-chip" data-i18n="puBackAtlas">&larr; 10-Tab Grid Atlas</a>
      <a href="hackathon_winning_ideas.html" class="btn-chip active">Scoped Ideas &amp; Reviews (10)</a>
      <a href="congestion_scale_dashboard.html" class="btn-chip" data-i18n="puNavScale">Cost &amp; Scale Bento</a>
      <a href="grid_congestion_nl.html" class="btn-chip" data-i18n="puNavCongestion">Congestion &amp; Top-5</a>
      <a href="energy_market_nl.html" class="btn-chip" data-i18n="puNavMarket">NL Energy Market</a>
      <a href="grid_congestion_3d.html" class="btn-chip" data-i18n="puNav3d">3D Twin</a>
    </div>

    <div class="omnibox-wrap">
      <svg class="omnibox-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
        <circle cx="8.5" cy="8.5" r="5.5"></circle>
        <line x1="13" y1="13" x2="17.5" y2="17.5"></line>
      </svg>
      <label for="global-quick-search" class="sr-only">Quick Search Across 5 PowerUp Tracks, 21 DON Stations &amp; 10 Municipal Packages</label>
      <input id="global-quick-search" type="text" class="omnibox-input" autocomplete="off"
             placeholder="Search Track 1..5, DON-regio, RENDO, Hoogeveen, Meppel, EMMTEC..." />
      <span class="omnibox-kbd"><kbd>/</kbd></span>
      <div id="omnibox-popover" class="omnibox-popover hidden" role="listbox" aria-label="PowerUp Instant Search Results"></div>
    </div>

    <div class="utility-actions">
      <div class="lang-switch-group" role="group" aria-label="Language Mode Switcher (NL, EN, EN+NL)">
        <button type="button" id="lang-btn-nl" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="nl" aria-pressed="false" title="Volledig Nederlands (Shortcut: L)">NL</button>
        <button type="button" id="lang-btn-en" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="en" aria-pressed="false" title="Full International English (Shortcut: L)">EN</button>
        <button type="button" id="lang-btn-en-nl" class="lang-btn active" tabindex="0" data-action="set-lang-mode" data-lang="en-nl" aria-pressed="true" title="English Prose + Preserved Dutch Terms (Shortcut: L)">EN+NL</button>
      </div>
      <button type="button" id="surprise-me-btn" class="btn-chip" data-action="surprise-me" title="Inspect a random Challenge Track or DON Substation (Shortcut: R)">Random</button>
      <button type="button" id="export-studio-btn" class="btn-chip" data-action="open-export-studio" title="Open 6-Format Export &amp; Scenario Import Studio (Shortcut: E)">
        <span id="export-sync-pulse" class="sync-pulse-dot hidden" aria-hidden="true"></span>
        Export
      </button>
      <button type="button" id="pu-diag-switch" class="btn-chip" role="switch" aria-checked="false" data-action="toggle-diag" title="Toggle contrast / layout grid inspection (Shortcut: D)">Inspect: Off</button>
      <div class="theme-split-group">
        <button type="button" id="theme-toggle-btn" class="btn-chip" data-action="cycle-theme" title="Click to cycle themes &bull; Hold 420ms for Theme Gallery (Shortcut: T)">
          <span id="theme-swatch-dot" style="width:8px; height:8px; border-radius:999px; background:var(--blue); display:inline-block; margin-right:5px;"></span>
          <span id="theme-label-text" class="ellipsis-guard" style="max-width:118px;">Editorial Daylight</span>
        </button>
        <button type="button" id="theme-picker-trigger" class="btn-chip" data-action="open-theme-picker" aria-label="Open Studio Theme Visual Picker" title="Choose Appearance Theme">&#9662;</button>
      </div>
      <button type="button" id="shortcuts-btn" class="btn-chip" data-action="open-shortcuts" aria-label="Open Keyboard Shortcuts Cheat-Sheet" title="Keyboard Shortcuts (Shortcut: ?)"><kbd>?</kbd></button>
    </div>
  </div>
</div>

<main class="container" style="padding-top:18px; padding-bottom:44px;" id="powerup-drenthe-root">
  <!-- SECTION JUMP BAR -->
  <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
    <div class="hero-doc-strip" data-roving-group="pu-jumps" style="margin:0;">
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="0" data-action="scroll-pu-sec" data-target="pu-sec-hero" data-i18n="puJump1">1. Mission Control</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-pu-sec" data-target="pu-sec-tracks" data-i18n="puJump2">2. Public tracks &amp; available inputs</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-pu-sec" data-target="pu-sec-don" data-i18n="puJump3">3. Live DON-Regio Beslismodel</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-pu-sec" data-target="pu-sec-schedule" data-i18n="puJump4">4. Public program overview</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-pu-sec" data-target="pu-sec-quiz" data-i18n="puJump5">5. Evidence &amp; practice quiz</button>
    </div>
    <div class="flex flex-wrap items-center gap-2">
      <span id="pu-hover-telemetry" class="coord-telemetry-pill">HGV &bull; Hoogeveen &bull; RD (228525, 528330)</span>
      <a href="../data/powerup_drenthe_hackathon_tracks.json" target="_blank" rel="noopener noreferrer" class="btn-chip">PowerUp JSON &nearr;</a>
      <a href="https://www.powerup-drenthe.nl/" target="_blank" rel="noopener noreferrer" class="btn-chip active">Official event portal &nearr;</a>
    </div>
  </div>

  <!-- =====================================================================
       SECTION 01: EVENT BASICS & AUTHORED PREPARATION QUESTIONS
       ===================================================================== -->
  <header id="pu-sec-hero" class="pu-hero-card mb-4" data-spotlight>
    <div class="pu-hero-ribbon" aria-hidden="true">
      <span style="width:20%; background:var(--blue);"></span>
      <span style="width:20%; background:var(--emerald);"></span>
      <span style="width:20%; background:var(--amber);"></span>
      <span style="width:20%; background:#7c3aed;"></span>
      <span style="width:20%; background:var(--red);"></span>
    </div>

    <div class="pu-hero-grid">
      <div>
        <div class="flex flex-wrap items-center gap-2 mb-2">
          <span class="badge badge-red">12 &amp; 13 Nov 2026 &bull; 30 Hours Online</span>
          <span class="badge badge-emerald">Teams retain solution IP</span>
          <span class="badge badge-blue">€3,250 published cash prizes</span>
          <span class="badge badge-amber">Submission rules not confirmed on 30 Oct 2026</span>
        </div>
        <div class="section-kicker" data-i18n="puKicker">Where the questions came from &bull; PowerUp Drenthe, 12–13 November 2026</div>
        <h1 style="font-size:clamp(1.6rem, 2.5vw, 2.25rem); line-height:1.15; margin:4px 0 10px 0;" data-i18n="puHeroTitle">PowerUp Drenthe: public tracks, evidence and illustrative planning</h1>
        <p class="text-sm text-muted" style="line-height:1.62; margin:0 0 14px 0;" data-i18n="puHeroLead">
          The public event has five broad tracks and a 30-hour online format. Detailed rules, track owners and eligibility of pre-existing work were not confirmed in the public sources checked on 30 October 2026. Repository models and suggested applications are authored demonstrations.
        </p>

        <div class="flex flex-wrap items-center gap-2">
          <a href="hackathon_winning_ideas.html" class="btn-chip active" style="text-decoration:none;">10 scoped ideas &amp; reviewer comparison &rarr;</a>
          <a href="https://www.powerup-drenthe.nl/" target="_blank" rel="noopener noreferrer" class="btn-chip" style="text-decoration:none;">Official event portal &nearr;</a>
          <a href="https://www.powerup-drenthe.nl/aanmelden" target="_blank" rel="noopener noreferrer" class="btn-chip" style="text-decoration:none;">Registration &nearr;</a>
        </div>
      </div>

      <aside class="pu-countdown-box" aria-label="Verified Event Dates, Duration, Partners and Prizes">
        <div>
          <div class="flex items-center justify-between gap-1 mb-2">
            <span class="text-xs font-bold" id="pu-cd-phase">12–13 November 2026 &bull; exact times and submission deadline not confirmed on 30 October 2026</span>
            <span class="badge badge-blue">Online</span>
          </div>
          <div class="pu-clock-cells">
            <div class="pu-clock-cell"><div class="pu-clock-num" id="pu-cd-days">12</div><div class="pu-clock-lbl">Nov start</div></div>
            <div class="pu-clock-cell"><div class="pu-clock-num" id="pu-cd-hrs">13</div><div class="pu-clock-lbl">Nov finale</div></div>
            <div class="pu-clock-cell"><div class="pu-clock-num" id="pu-cd-mins">30</div><div class="pu-clock-lbl">Hours</div></div>
            <div class="pu-clock-cell"><div class="pu-clock-num" id="pu-cd-secs">5</div><div class="pu-clock-lbl">Partners</div></div>
          </div>
        </div>

        <div class="subcard text-xs">
          <div class="font-bold mb-1">Published prizes (€3,250)</div>
          <div class="text-muted" style="line-height:1.5;">
            <strong>€1,000</strong> Overall &bull; <strong>€1,000</strong> Best Student Team &bull; <strong>€500</strong> Best Design &bull; <strong>€500</strong> Most Impact &bull; <strong>€250</strong> Public Vote.<br/>
            <strong>Not confirmed in the public sources checked on 30 October 2026:</strong> submission format, deadline, finalist selection and eligibility of pre-existing work. Team IP retention does not settle these questions.
          </div>
        </div>
      </aside>
    </div>

    <p class="text-xs text-muted mt-3">The questions below were authored while preparing the ideas. They are not an official jury rubric.</p>
    <div class="pu-jury-grid" id="pu-jury-cards" aria-label="Authored Preparation Questions"></div>
  </header>

  <!-- =====================================================================
       SECTION 02: PUBLIC TRACKS & AVAILABLE INPUTS
       ===================================================================== -->
  <section id="pu-sec-tracks" class="card mb-4" data-scroll-reveal aria-label="Public Tracks and Available Repository Inputs">
    <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
      <div>
        <div class="section-kicker" data-i18n="puSec2Kicker">02 &bull; Public track paraphrases and suggested applications</div>
        <h2 data-i18n="puSec2Title">Five tracks: available inputs and remaining questions</h2>
      </div>
      <div class="flex flex-wrap gap-1" role="group" aria-label="Filter Suggested Applications by Input Type">
        <button type="button" id="pu-tf-ALL" class="btn-chip active" data-action="filter-pu-tracks" data-tier="ALL" aria-pressed="true" tabindex="0">All public tracks</button>
        <button type="button" id="pu-tf-PLANNING" class="btn-chip" data-action="filter-pu-tracks" data-tier="PLANNING" aria-pressed="false" tabindex="-1">Planning records</button>
        <button type="button" id="pu-tf-SCENARIOS" class="btn-chip" data-action="filter-pu-tracks" data-tier="SCENARIOS" aria-pressed="false" tabindex="-1">Educational scenarios</button>
        <button type="button" id="pu-tf-SPATIAL" class="btn-chip" data-action="filter-pu-tracks" data-tier="SPATIAL" aria-pressed="false" tabindex="-1">Spatial inputs</button>
      </div>
    </div>

    <div class="pu-tracks-layout">
      <div id="pu-tracks-list" style="display:flex; flex-direction:column; gap:9px;"></div>
      <div id="pu-track-inspector" class="card" style="margin:0; padding:18px 20px;" data-spotlight></div>
    </div>
  </section>

  <!-- =====================================================================
       SECTION 03: LIVE DON-REGIO MAP & TRACK 5 BESLISMODEL SIMULATOR
       ===================================================================== -->
  <section id="pu-sec-don" class="card mb-4" data-scroll-reveal aria-label="Interactive DON-Regio Map and Track 5 Smart Prioritization Simulator">
    <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
      <div>
        <div class="section-kicker" data-i18n="puSec3Kicker">03 &bull; Authored planning demonstration</div>
        <h2 data-i18n="puSec3Title">Station context and illustrative work-package comparison</h2>
        <p class="text-xs text-muted mt-1">
          Public province boundaries and <strong>43 Drenthe/Overijssel station records</strong> provide planning context. The <strong>21-record DON subset</strong>, envelope and connecting lines are authored map selections; they are not a complete electrical topology. Coordinates are approximate.
        </p>
      </div>
      <div class="flex flex-wrap gap-1" role="group" aria-label="DON Map Station Scope">
        <button type="button" id="pu-mapscope-DON_CORE" class="btn-chip active" data-action="set-pu-mapscope" data-scope="DON_CORE" aria-pressed="true">DON-Regio Core (21)</button>
        <button type="button" id="pu-mapscope-DRENTHE" class="btn-chip" data-action="set-pu-mapscope" data-scope="DRENTHE" aria-pressed="false">Drenthe Only (12)</button>
        <button type="button" id="pu-mapscope-RENDO" class="btn-chip" data-action="set-pu-mapscope" data-scope="RENDO" aria-pressed="false">RENDO Enclaves &amp; Border (5)</button>
        <button type="button" id="pu-mapscope-ALL_43" class="btn-chip" data-action="set-pu-mapscope" data-scope="ALL_43" aria-pressed="false">All DR + OV (43)</button>
      </div>
    </div>

    <div class="pu-don-layout">
      <!-- LEFT: PDOK DRENTHE + OVERIJSSEL DON-REGIO SVG MAP -->
      <div>
        <div class="pu-map-stage">
          <svg id="pu-don-svg" viewBox="0 0 540 548" style="width:100%; height:auto; display:block; user-select:none;" role="img" aria-label="Drenthe and Overijssel planning map with approximate station anchors and an authored DON selection; lines are illustrative">
            <path d="{svg_layers['overijssel_path']}" class="pu-don-prov-ov" />
            <path d="{svg_layers['drenthe_path']}" class="pu-don-prov" />
            <polygon points="{svg_layers['don_envelope_points']}" fill="rgba(124, 58, 237, 0.07)" stroke="#7c3aed" stroke-width="1.3" stroke-dasharray="5,4" pointer-events="none" />
            <g id="pu-don-hv-corridors">{svg_layers['hv_lines_svg']}</g>
            <g id="pu-don-clusters-layer"></g>
            <g id="pu-don-stations-layer"></g>
            <g pointer-events="none">
              <text x="305" y="138" font-size="11" font-weight="800" letter-spacing="0.08em" fill="var(--blue-text)" stroke="var(--card)" stroke-width="3" paint-order="stroke" text-anchor="middle">DRENTHE (12 HS/MS)</text>
              <text x="275" y="252" font-size="9.5" font-weight="700" fill="#7c3aed" stroke="var(--card)" stroke-width="2.6" paint-order="stroke" text-anchor="middle">DON-REGIO (ZUID-DR &amp; NOORD-OV)</text>
              <text x="335" y="420" font-size="10.5" font-weight="700" letter-spacing="0.06em" fill="var(--muted)" stroke="var(--card)" stroke-width="2.6" paint-order="stroke" text-anchor="middle">OVERIJSSEL (31 HS/MS)</text>
              <line x1="24" y1="526" x2="119" y2="526" stroke="var(--fg-soft)" stroke-width="1.8" />
              <line x1="24" y1="522" x2="24" y2="530" stroke="var(--fg-soft)" stroke-width="1.8" />
              <line x1="119" y1="522" x2="119" y2="530" stroke="var(--fg-soft)" stroke-width="1.8" />
              <text x="71.5" y="519" font-size="8.5" font-weight="700" fill="var(--fg-soft)" text-anchor="middle">25 km (EPSG:28992)</text>
            </g>
          </svg>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-1 text-xs text-muted mt-2 mb-2">
          <span><i style="display:inline-block;width:9px;height:9px;border-radius:99px;background:#7c3aed;margin-right:4px;"></i>N.V. RENDO Enclave (HGV, SW)</span>
          <span><i style="display:inline-block;width:9px;height:9px;border-radius:99px;background:#dc2626;margin-right:4px;"></i>&ge;15 MW '26 Deficit</span>
          <span><i style="display:inline-block;width:9px;height:9px;border-radius:99px;background:#d97706;margin-right:4px;"></i>Planning scarcity classification</span>
          <span><i style="display:inline-block;width:9px;height:9px;border-radius:99px;border:2px solid var(--emerald);margin-right:4px;"></i>Top-3 synthetic packages</span>
        </div>

        <div id="pu-station-hud" class="subcard" data-spotlight aria-live="polite"></div>
      </div>

      <!-- RIGHT: TRACK 5 BESLISMODEL SLIDERS + 2027-2035 ROADMAP & CBA -->
      <div>
        <div class="subcard mb-3" data-spotlight>
          <div class="flex flex-wrap items-center justify-between gap-1 mb-2">
            <strong class="text-sm">Illustrative preference weights &amp; assumed technician budget (Shortcut: <kbd>P</kbd>)</strong>
            <div class="flex flex-wrap gap-1">
              <button type="button" id="pu-preset-balanced" class="btn-chip active" data-action="set-don-preset" data-preset="balanced">Balanced example</button>
              <button type="button" id="pu-preset-exec_first" class="btn-chip" data-action="set-don-preset" data-preset="exec_first">Monteurs-First</button>
              <button type="button" id="pu-preset-housing_care" class="btn-chip" data-action="set-don-preset" data-preset="housing_care">Woningbouw &amp; Zorg</button>
              <button type="button" id="pu-preset-industrial" class="btn-chip" data-action="set-don-preset" data-preset="industrial">Industrie &amp; Hubs</button>
            </div>
          </div>

          <p class="text-xs text-muted">Authored synthetic scenario: benefits, costs, effort, scores and phase budgets are assumptions. The weighted ordering and simple phase allocation are not an operator plan, an optimization proof or legal connection priority.</p>
          <div class="grid-2 text-xs" style="gap:10px 14px;">
            <div>
              <div class="flex justify-between mb-1"><label for="pu-sl-tech">1. Assumed technical benefit score</label><span id="pu-val-wtech" class="mono font-bold">30%</span></div>
              <input id="pu-sl-tech" type="range" min="0" max="100" step="5" value="30" class="w-full" />
            </div>
            <div>
              <div class="flex justify-between mb-1"><label for="pu-sl-cost">2. Authored cost score</label><span id="pu-val-wcost" class="mono font-bold">25%</span></div>
              <input id="pu-sl-cost" type="range" min="0" max="100" step="5" value="25" class="w-full" />
            </div>
            <div>
              <div class="flex justify-between mb-1"><label for="pu-sl-exec">3. Assumed execution score</label><span id="pu-val-wexec" class="mono font-bold">25%</span></div>
              <input id="pu-sl-exec" type="range" min="0" max="100" step="5" value="25" class="w-full" />
            </div>
            <div>
              <div class="flex justify-between mb-1"><label for="pu-sl-soc">4. Illustrative social preference</label><span id="pu-val-wsoc" class="mono font-bold">20%</span></div>
              <input id="pu-sl-soc" type="range" min="0" max="100" step="5" value="20" class="w-full" />
            </div>
          </div>

          <div class="mt-2 pt-2 text-xs" style="border-top:1px solid var(--border);">
            <div class="flex justify-between mb-1">
              <label for="pu-sl-fte"><strong>Assumed technician budget relative to the example baseline:</strong></label>
              <span id="pu-val-fte" class="mono font-bold">100%</span>
            </div>
            <input id="pu-sl-fte" type="range" min="60" max="140" step="5" value="100" class="w-full" />
          </div>
        </div>

        <div id="pu-roadmap-phases" class="pu-phase-grid mb-3"></div>
        <div id="pu-wp-ranked-list" style="display:flex; flex-direction:column; gap:8px; max-height:430px; overflow-y:auto;"></div>
      </div>
    </div>
  </section>

  <!-- =====================================================================
       SECTION 04: 30-HOUR SPRINT TIMETABLE (THU 12 & FRI 13 NOV 2026)
       ===================================================================== -->
  <section id="pu-sec-schedule" class="card mb-4" data-scroll-reveal aria-label="PowerUp Drenthe 30-Hour Timetable">
    <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
      <div>
        <div class="section-kicker" data-i18n="puSec4Kicker">04 &bull; Public phases; exact times not confirmed on 30 October 2026</div>
        <h2 data-i18n="puSec4Title">Program overview and unconfirmed details</h2>
      </div>
      <div class="flex flex-wrap gap-1" role="group" aria-label="Filter Timetable Slots">
        <button type="button" id="pu-ttbtn-ALL" class="btn-chip active" data-action="filter-pu-tt" data-tt="ALL" aria-pressed="true">All public phases</button>
        <button type="button" id="pu-ttbtn-THU" class="btn-chip" data-action="filter-pu-tt" data-tt="THU" aria-pressed="false">Thu 12 Nov</button>
        <button type="button" id="pu-ttbtn-FRI" class="btn-chip" data-action="filter-pu-tt" data-tt="FRI" aria-pressed="false">Fri 13 Nov</button>
        <button type="button" id="pu-ttbtn-BOTH" class="btn-chip" data-action="filter-pu-tt" data-tt="BOTH" aria-pressed="false">Across both days</button>
      </div>
    </div>

    <div id="pu-tt-cards" class="pu-tt-grid"></div>
  </section>

  <!-- =====================================================================
       SECTION 05: EVIDENCE COMPARISON & OPTIONAL PRACTICE
       ===================================================================== -->
  <section id="pu-sec-quiz" class="card mb-4" data-scroll-reveal aria-label="Evidence Comparison and Optional Practice Quiz">
    <div class="mb-3">
      <div class="section-kicker" data-i18n="puSec5Kicker">05 &bull; Evidence comparison and optional practice</div>
      <h2 data-i18n="puSec5Title">Source notes and grid-knowledge practice quiz</h2>
    </div>

    <div class="pu-quiz-layout">
      <div style="overflow-x:auto;">
        <table>
          <thead>
            <tr>
              <th>Metric</th>
              <th>Participant-pack attribution</th>
              <th>Repository evidence and estimates</th>
              <th>Scope and uncertainty</th>
            </tr>
          </thead>
          <tbody id="pu-rec-tbody"></tbody>
        </table>
      </div>

      <aside class="card" style="margin:0; padding:18px 20px;" data-spotlight aria-label="Optional Grid-Knowledge Practice Quiz">
        <div class="flex flex-wrap items-center justify-between gap-1 mb-2">
          <span class="badge badge-amber">Authored practice; not an event qualification</span>
          <span id="pu-quiz-score-badge" class="badge badge-blue">Practice score</span>
        </div>
        <div id="pu-quiz-stage"></div>
      </aside>
    </div>
  </section>

  <footer class="card mt-4 text-xs text-muted text-center" style="padding:16px 20px;">
    Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull;
    <a href="start.html">Starting Portal</a> &bull;
    <a href="../index.html">10-Tab Interactive Atlas</a> &bull;
    <a href="congestion_scale_dashboard.html">Cost &amp; Scale Bento</a> &bull;
    <a href="grid_congestion_nl.html">Congestion &amp; Top-5</a> &bull;
    <a href="energy_market_nl.html">NL Energy Market &amp; EDSN</a> &bull;
    <a href="grid_congestion_3d.html">3D Substation Twin</a> &bull;
    <a href="hackathon_winning_ideas.html">10 Scoped Hackathon Ideas</a> &bull;
    <a href="../data/powerup_drenthe_hackathon_tracks.json">Download PowerUp JSON</a>
  </footer>
</main>

{modals_html}

<script>
(function () {{
  'use strict';
{STANDALONE_DELIGHT_CORE_JS}
{STANDALONE_DELIGHT_CONTROLLER_JS}
{runtime_js}
}})();
</script>
</body>
</html>
"""

    html_out = base_dir / "pages" / "powerup_drenthe.html"
    html_out.parent.mkdir(parents=True, exist_ok=True)
    html_out.write_text(readable_page(html_content, page_id="prep.powerup"), encoding="utf-8", newline="\n")
    print(f"Successfully generated {html_out} ({html_out.stat().st_size:,} bytes) & {json_out.name}")
    return html_out


if __name__ == "__main__":
    build_powerup_drenthe_page()
