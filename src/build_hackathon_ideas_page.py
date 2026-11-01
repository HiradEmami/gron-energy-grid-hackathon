"""
Deterministic Compiler for the Standalone PowerUp Drenthe 2026 Hackathon Ideas
Lab, Reviewer Preference Simulator & 30-Hour Blueprint Inspector:
  - `pages/hackathon_winning_ideas.html`
  - `data/powerup_winning_ideas.json`

Maintains 100% parity with all suite invariants:
  - Zero external CDNs & zero inline `on*=` attributes (strict CSP)
  - Local `../assets/vendor/framer-motion.js` spring choreography
  - 5 Studio Themes + 3-mode localization (`nl` | `en` | `en-nl`)
  - 6-format Export Studio + JSON scenario import with undo
  - `TimerRegistry` zero-leak teardown (`0` persistent background intervals)
"""

from __future__ import annotations

from html_readability import readable_page

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True

from hackathon_ideas_assets import (  # noqa: E402
    IDEAS_CSS,
    IDEAS_UI_STRINGS,
    build_winning_ideas_payload,
)
from html_delight_css import HEAD_DELIGHT_TAGS_SUBPAGE  # noqa: E402
from html_demo_assets import INLINE_CSS  # noqa: E402
from html_i18n_assets import I18N_BUNDLE  # noqa: E402
from html_standalone_delight_runtime import (  # noqa: E402
    STANDALONE_DELIGHT_CONTROLLER_JS,
    STANDALONE_DELIGHT_CORE_JS,
    STANDALONE_EXTRA_DELIGHT_CSS,
    build_standalone_modals_html,
)

IDEAS_SHORTCUT_CARDS_HTML = r"""
        <div class="subcard">
          <div class="font-bold mb-2">Hackathon Ideas Lab, Preference Weights &amp; Blueprints</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Filter by Track (All / TRK-01..05)</span><span><kbd>0</kbd> / <kbd>1</kbd>&ndash;<kbd>5</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Comparison Preset</span><span><kbd>P</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Blueprint Inspector Tab</span><span><kbd>B</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Next / Previous Ranked Idea</span><span><kbd>J</kbd> / <kbd>K</kbd></span></div>
        </div>
        <div class="subcard">
          <div class="font-bold mb-2">Omnibox, Themes, Export &amp; Power Copy</div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Focus Global Omnibox</span><span><kbd>/</kbd> or <kbd>Ctrl</kbd>+<kbd>K</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Cycle Theme / Language (NL/EN/EN+NL)</span><span><kbd>T</kbd> / <kbd>L</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0; border-bottom:1px solid var(--border);"><span>Open 6-Format Export / Surprise</span><span><kbd>E</kbd> / <kbd>R</kbd></span></div>
          <div class="flex justify-between" style="padding:5px 0;"><span>Power Copy (Summary / MD / JSON)</span><span><kbd>Click</kbd> / <kbd>Shift</kbd> / <kbd>Alt</kbd></span></div>
        </div>
"""

IDEAS_RUNTIME_JS = r"""
    const IDEAS_DATA = deepFreezeDataset(__RAW_IDEAS_DATA__);
    const IDEAS_I18N = deepFreezeDataset(__RAW_I18N_BUNDLE__);

    const TRACK_COLORS = Object.freeze({
      'TRK-01': '#2563eb',
      'TRK-02': '#0891b2',
      'TRK-03': '#d97706',
      'TRK-04': '#059669',
      'TRK-05': '#7c3aed'
    });

    const PRIZE_LABELS = Object.freeze({
      OVERALL_1000: '€1k Overall',
      STUDENT_1000: '€1k Student',
      DESIGN_500: '€500 Design',
      IMPACT_500: '€500 Impact',
      PUBLIC_250: '€250 Public',
      PARTNER_PILOT: 'DSO Pilot'
    });

    const ideasState = {
      selectedIdeaId: IDEAS_DATA.review_meta.top_pick,
      trackFilter: 'ALL',
      presetId: 'overall_winner',
      blueprintTab: 'arch',
      wKnelpunt: 26,
      wArch: 26,
      wImpact: 26,
      wMvp: 14,
      wBlue: 8,
      activeSkills: ['SKILL_DATA_GIS', 'SKILL_POWER_MATH', 'SKILL_UI_3D'],
      checkedIds: []
    };

    const surpriseBag = new ShuffleBag(IDEAS_DATA.winning_ideas.length);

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
        sp.set('idea', ideasState.selectedIdeaId);
        if (ideasState.trackFilter !== 'ALL') sp.set('track', ideasState.trackFilter);
        else sp.delete('track');
        if (ideasState.presetId !== 'overall_winner') sp.set('preset', ideasState.presetId);
        else sp.delete('preset');
        const qs = sp.toString();
        const nextUrl = (window.location.pathname || 'hackathon_winning_ideas.html') + (qs ? '?' + qs : '') + (window.location.hash || '');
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
        delightCtrl.syncFaviconAndTitle(found.swatch, 'Hackathon Ideas (' + ideasState.selectedIdeaId + ') \u2014 PowerUp Drenthe 2026');
      }
      syncUrlState();
      if (!silent && !bootHydrating) {
        showRichToast({
          title: 'Theme: ' + found.label,
          detail: 'Synchronized across all 8 interactive suite pages',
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
      const dict = IDEAS_I18N[currentLangMode] || IDEAS_I18N['en-nl'];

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

      renderAllIdeasViews();
      syncUrlState();
      if (!silent && !bootHydrating) {
        showRichToast({
          title: currentLangMode === 'nl' ? 'Taal: Nederlands (NL)' : (currentLangMode === 'en' ? 'Language: English (EN)' : 'Mode: EN + NL Grid Terms'),
          detail: '10 Hackathon Ideas, 30h Sprints & practice pitches localized',
          swatchColor: '#10b981',
          badge: currentLangMode.toUpperCase()
        });
      }
      return currentLangMode;
    }

    function cycleLanguageMode() {
      const order = ['en-nl', 'nl', 'en'];
      return applyLanguageMode(order[(order.indexOf(currentLangMode) + 1) % order.length], false);
    }

    /* ------------------------------------------------------------------ */
    /*  Reviewer Preference & Team-Synergy Scoring Engine                */
    /* ------------------------------------------------------------------ */
    function computeRankedIdeas(applyTrackFilter) {
      const wSum = Math.max(1, ideasState.wKnelpunt + ideasState.wArch + ideasState.wImpact + ideasState.wMvp + ideasState.wBlue);
      const activeSet = new Set(ideasState.activeSkills);

      const scored = IDEAS_DATA.winning_ideas.map(idea => {
        const sc = idea.scores;
        let base = (
          sc.knelpunt * ideasState.wKnelpunt +
          sc.architecture * ideasState.wArch +
          sc.impact * ideasState.wImpact +
          sc.mvp_30h * ideasState.wMvp +
          sc.blue_ocean * ideasState.wBlue
        ) / wSum;

        // Preset category alignment bonus (up to +1.8 pts)
        if (ideasState.presetId === 'student_prize') {
          base = base * 0.85 + sc.student_fit * 0.15;
        } else if (ideasState.presetId === 'design_prize') {
          base = base * 0.80 + sc.design_ux * 0.20;
        }

        // Team skill-mix coverage ratio (0..1 -> -1.2 to +1.5 synergy delta)
        const matchedSkills = idea.ideal_skills.filter(sk => activeSet.has(sk)).length;
        const skillFitPct = Math.round((matchedSkills / Math.max(1, idea.ideal_skills.length)) * 100);
        const synergyDelta = ((skillFitPct / 100) - 0.5) * 2.2;

        const winScore = Number(M.clamp(0, 100, base + synergyDelta).toFixed(1));
        return {
          ...idea,
          winScore,
          skillFitPct,
          matchedSkills
        };
      });

      scored.sort((a, b) => (b.winScore - a.winScore) || (b.scores.blue_ocean - a.scores.blue_ocean));
      scored.forEach((item, idx) => {
        item.globalRank = idx + 1;
      });

      if (applyTrackFilter && ideasState.trackFilter !== 'ALL') {
        return scored.filter(it => it.track_id === ideasState.trackFilter);
      }
      return scored;
    }

    function applyStrategyPreset(presetId, silent) {
      const found = IDEAS_DATA.strategy_presets.find(p => p.id === presetId) || IDEAS_DATA.strategy_presets[0];
      ideasState.presetId = found.id;
      ideasState.wKnelpunt = found.weights.knelpunt;
      ideasState.wArch = found.weights.architecture;
      ideasState.wImpact = found.weights.impact;
      ideasState.wMvp = found.weights.mvp_30h;
      ideasState.wBlue = found.weights.blue_ocean;

      syncWeightSlidersDom();
      const ranked = computeRankedIdeas(true);
      if (ranked.length > 0 && !ranked.some(r => r.id === ideasState.selectedIdeaId)) {
        ideasState.selectedIdeaId = ranked[0].id;
      }
      renderAllIdeasViews();
      syncUrlState();
      if (!silent && !bootHydrating) {
        showRichToast({
          title: pickLangField(found, 'label'),
          detail: '#1 Ranked Concept: ' + (ranked[0] ? ranked[0].id + ' (' + ranked[0].winScore + ')' : ideasState.selectedIdeaId),
          swatchColor: '#10b981',
          badge: found.prize_eur
        });
      }
      return found.id;
    }

    function syncWeightSlidersDom() {
      const pairs = [
        ['ideas-sl-knelpunt', 'ideas-val-knelpunt', ideasState.wKnelpunt],
        ['ideas-sl-arch', 'ideas-val-arch', ideasState.wArch],
        ['ideas-sl-impact', 'ideas-val-impact', ideasState.wImpact],
        ['ideas-sl-mvp', 'ideas-val-mvp', ideasState.wMvp],
        ['ideas-sl-blue', 'ideas-val-blue', ideasState.wBlue]
      ];
      pairs.forEach(([slId, valId, val]) => {
        const sl = document.getElementById(slId);
        if (sl) sl.value = String(val);
        const sp = document.getElementById(valId);
        if (sp) sp.textContent = val + ' weight';
      });
    }

    /* ------------------------------------------------------------------ */
    /*  Renderers: Presets, Skills, SVG Quadrant, Ranked Cards, Blueprint */
    /* ------------------------------------------------------------------ */
    function panelVoteText(idea) {
      const r = idea.review;
      return 'Astra panel (3 reviewers): ' + r.votes.support + ' support / ' + r.votes.conditional + ' conditional / ' + r.votes.oppose + ' oppose; confidence ' + r.confidence.min + '–' + r.confidence.max + '/5';
    }

    function argonVoteText(idea) {
      const a = idea.review_argon;
      return 'Argon panel (4 reviewers): ' + a.votes.support + ' support / ' + a.votes.conditional + ' conditional / ' + a.votes.oppose + ' oppose; confidence ' + a.confidence.min + '–' + a.confidence.max + '/5; rank ' + a.group_rank;
    }

    function fableVoteText(idea) {
      const f = idea.review_fable;
      const b = f.ballots[0];
      return 'Fable panel (1 reviewer, solo): ' + b.vote + '; confidence ' + b.confidence + '/5; rank ' + f.group_rank;
    }

    function renderArgonPanelReview() {
      const host = document.getElementById('ideas-panel-votes-argon');
      if (!host) return;
      host.innerHTML = [...IDEAS_DATA.winning_ideas].sort((a, b) => a.review_argon.group_rank - b.review_argon.group_rank).map(idea => {
        const a = idea.review_argon;
        const cells = ['coordinator', 'critic', 'skeptic', 'judge'].map(role => {
          const b = a.ballots.find(v => v.reviewer === role);
          return '<td>' + escapeHtml(b.vote) + '<br><span class="text-xs">confidence ' + b.confidence + '/5 · rank ' + b.rank + ' · initial ' + escapeHtml(String(b.initial_vote)) + ' #' + b.initial_rank + '</span></td>';
        }).join('');
        return '<tr><td>' + a.group_rank + '</td><th scope="row"><button type="button" class="btn-chip" data-action="select-win-idea" data-idea-id="' + idea.id + '">' + escapeHtml(idea.id + ' · ' + pickLangField(idea, 'title')) + '</button></th>' +
          cells + '<td>' + a.evidence_readiness + '/5</td><td>' + a.build_feasibility + '/5</td><td>' + idea.review.group_rank + '</td></tr>';
      }).join('');
    }

    function renderFablePanelReview() {
      const host = document.getElementById('ideas-panel-votes-fable');
      if (host) {
        host.innerHTML = [...IDEAS_DATA.winning_ideas].sort((a, b) => a.review_fable.group_rank - b.review_fable.group_rank).map(idea => {
          const f = idea.review_fable;
          const b = f.ballots[0];
          return '<tr><td>' + f.group_rank + '</td><th scope="row"><button type="button" class="btn-chip" data-action="select-win-idea" data-idea-id="' + idea.id + '">' + escapeHtml(idea.id + ' · ' + pickLangField(idea, 'title')) + '</button></th>' +
            '<td>' + escapeHtml(b.vote) + '<br><span class="text-xs">confidence ' + b.confidence + '/5 · initial ' + escapeHtml(String(b.initial_vote)) + ' rank ' + b.initial_rank + '</span></td>' +
            '<td>' + f.evidence_readiness + '/5</td><td>' + f.build_feasibility + '/5</td><td>' + idea.review.group_rank + '</td></tr>';
        }).join('');
      }
      const picks = document.getElementById('ideas-panel-picks');
      if (picks) {
        const p = IDEAS_DATA.review_panels;
        picks.innerHTML = '<span class="ideas-pill blue">' + escapeHtml(p.astra.label + ' (' + p.astra.reviewer_count + ' reviewers): ' + p.astra.top_pick) + '</span>' +
          '<span class="ideas-pill violet">' + escapeHtml(p.argon.label + ' (' + p.argon.reviewer_count + ' reviewers): ' + p.argon.top_pick) + '</span>' +
          '<span class="ideas-pill emerald">' + escapeHtml(p.fable.label + ' (' + p.fable.reviewer_count + ' reviewer, solo): ' + p.fable.top_pick) + '</span>' +
          '<span class="ideas-pill">' + escapeHtml(p.pooling) + '</span>';
      }
    }

    function renderPanelReview() {
      renderArgonPanelReview();
      renderFablePanelReview();
      const host = document.getElementById('ideas-panel-votes');
      if (!host) return;
      host.innerHTML = [...IDEAS_DATA.winning_ideas].sort((a, b) => a.review.group_rank - b.review.group_rank).map(idea => {
        const r = idea.review;
        const cells = ['critic', 'skeptic', 'judge'].map(role => {
          const b = r.ballots.find(v => v.reviewer === role);
          return '<td>' + escapeHtml(b.vote) + '<br><span class="text-xs">confidence ' + b.confidence + '/5 · rank ' + b.rank + '</span></td>';
        }).join('');
        return '<tr><td>' + r.group_rank + '</td><th scope="row"><button type="button" class="btn-chip" data-action="select-win-idea" data-idea-id="' + idea.id + '">' + escapeHtml(idea.id + ' · ' + pickLangField(idea, 'title')) + '</button></th>' + cells + '<td>' + r.evidence_readiness + '/5</td><td>' + r.build_feasibility + '/5</td></tr>';
      }).join('');
    }

    function renderControlsAndHero(allRanked) {
      const top1 = allRanked[0] || IDEAS_DATA.winning_ideas[0];
      const panelPick = IDEAS_DATA.winning_ideas.find(i => i.id === IDEAS_DATA.review_meta.top_pick);
      const kpiPick = document.getElementById('ideas-kpi-top-pick');
      if (kpiPick) kpiPick.textContent = panelPick.id + ' (' + panelPick.track_id + ')';
      const kpiScore = document.getElementById('ideas-kpi-top-score');
      if (kpiScore) kpiScore.textContent = panelPick.review.votes.support + ' / 3 support';
      const kpiBlue = document.getElementById('ideas-kpi-blue-ocean');
      if (kpiBlue) kpiBlue.textContent = panelPick.review.confidence.median + ' / 5';
      const kpiChk = document.getElementById('ideas-kpi-ready-pct');
      const pct = Math.round((ideasState.checkedIds.length / IDEAS_DATA.submission_checklist.length) * 100);
      if (kpiChk) kpiChk.textContent = pct + '% (' + ideasState.checkedIds.length + '/8)';

      const tel = document.getElementById('ideas-hover-telemetry');
      const selObj = allRanked.find(i => i.id === ideasState.selectedIdeaId) || top1;
      if (tel && selObj) {
        tel.textContent = selObj.id + ' \u2022 Preference index ' + selObj.winScore.toFixed(1) + ' / 100 \u2022 Astra rank ' + selObj.review.group_rank + ' \u2022 Argon rank ' + selObj.review_argon.group_rank + ' \u2022 Fable rank ' + selObj.review_fable.group_rank;
      }

      // Preset chips
      const presetHost = document.getElementById('ideas-preset-chips');
      if (presetHost) {
        presetHost.innerHTML = IDEAS_DATA.strategy_presets.map(p => {
          const act = p.id === ideasState.presetId;
          return '<button type="button" class="ideas-chip' + (act ? ' active' : '') + '" data-action="set-idea-preset" data-preset="' + escapeHtml(p.id) + '" aria-pressed="' + (act ? 'true' : 'false') + '">' +
            '<span>' + escapeHtml(pickLangField(p, 'label')) + '</span></button>';
        }).join('');
      }

      // Skill chips
      const skillHost = document.getElementById('ideas-skill-chips');
      if (skillHost) {
        skillHost.innerHTML = IDEAS_DATA.team_skills.map(sk => {
          const act = ideasState.activeSkills.includes(sk.id);
          return '<button type="button" class="ideas-chip' + (act ? ' skill-active' : '') + '" data-action="toggle-team-skill" data-skill="' + escapeHtml(sk.id) + '" aria-pressed="' + (act ? 'true' : 'false') + '">' +
            '<span>' + (act ? '\u2713 ' : '+ ') + escapeHtml(pickLangField(sk, 'label')) + '</span></button>';
        }).join('');
      }

      // Track filter chips
      const trkHost = document.getElementById('ideas-track-chips');
      if (trkHost) {
        const items = [
          { id: 'ALL', lbl: currentLangMode === 'nl' ? 'Alle 5 Tracks (10)' : 'All 5 Tracks (10)' },
          { id: 'TRK-01', lbl: 'TRK-01 Future system (2)' },
          { id: 'TRK-02', lbl: 'TRK-02 Grid insight (2)' },
          { id: 'TRK-03', lbl: 'TRK-03 Bedrijventerrein (2)' },
          { id: 'TRK-04', lbl: 'TRK-04 Nature (2)' },
          { id: 'TRK-05', lbl: 'TRK-05 Prioritization (2)' }
        ];
        trkHost.innerHTML = items.map(t => {
          const act = ideasState.trackFilter === t.id;
          return '<button type="button" class="ideas-chip' + (act ? ' active' : '') + '" data-action="filter-idea-track" data-track="' + t.id + '" aria-pressed="' + (act ? 'true' : 'false') + '">' + escapeHtml(t.lbl) + '</button>';
        }).join('');
      }
      syncWeightSlidersDom();
    }

    function renderQuadrantSvg(visibleRanked, allRanked) {
      const svg = document.getElementById('ideas-quadrant-svg');
      if (!svg) return;
      const visibleIds = new Set(visibleRanked.map(i => i.id));
      const x0 = 74, plotW = 390, top = 60, rowH = 32;
      const parts = ['<desc>Subjective preference index and median build-feasibility assessment multiplied by 20. Not winning probabilities. ' + escapeHtml(IDEAS_DATA.review_meta.assumptions) + '</desc>'];
      parts.push('<text x="74" y="18" font-size="11" fill="currentColor">Color: preference · Grey: build feasibility (1–5 × 20)</text>');
      [0, 20, 40, 60, 80, 100].forEach(value => {
        const x = x0 + value / 100 * plotW;
        parts.push('<line x1="' + x + '" y1="44" x2="' + x + '" y2="382" stroke="currentColor" opacity="0.12" />');
        parts.push('<text x="' + x + '" y="37" text-anchor="middle" font-size="10" fill="currentColor">' + value + '</text>');
      });
      allRanked.forEach((idea, index) => {
        const y = top + index * rowH;
        const col = TRACK_COLORS[idea.track_id] || '#2563eb';
        const selected = idea.id === ideasState.selectedIdeaId;
        const opacity = visibleIds.has(idea.id) ? 1 : 0.25;
        parts.push('<g class="clickable-node" style="cursor:pointer" opacity="' + opacity + '" data-action="select-win-idea" data-idea-id="' + idea.id + '" data-copy-key="idea:' + idea.id + '">');
        parts.push('<title>' + escapeHtml(idea.id + ': preference ' + idea.winScore + '/100; feasibility ' + idea.review.build_feasibility + '/5. ' + panelVoteText(idea) + ' ' + argonVoteText(idea) + ' ' + fableVoteText(idea)) + '</title>');
        if (selected) parts.push('<rect x="4" y="' + (y - 6) + '" width="526" height="29" rx="5" fill="none" stroke="' + col + '" stroke-width="1.5" />');
        parts.push('<text x="64" y="' + (y + 10) + '" text-anchor="end" font-size="11" font-weight="700" fill="currentColor">' + idea.id + '</text>');
        parts.push('<rect x="' + x0 + '" y="' + y + '" width="' + (idea.winScore / 100 * plotW).toFixed(1) + '" height="9" rx="2" fill="' + col + '" />');
        parts.push('<rect x="' + x0 + '" y="' + (y + 12) + '" width="' + (idea.scores.mvp_30h / 100 * plotW).toFixed(1) + '" height="5" rx="2" fill="currentColor" opacity="0.3" />');
        parts.push('<text x="475" y="' + (y + 10) + '" font-size="11" fill="currentColor">' + idea.winScore.toFixed(1) + '</text></g>');
      });
      parts.push('<text x="74" y="411" font-size="11" fill="currentColor">Preference order changes with your weights; group votes stay fixed.</text>');
      svg.setAttribute('aria-label', 'All ten ideas: subjective preference and build feasibility');
      svg.innerHTML = parts.join('');
    }

    function renderRankedCards(visibleRanked) {
      const host = document.getElementById('ideas-ranked-list');
      if (!host) return;

      host.innerHTML = visibleRanked.map((idea, idx) => {
        const isSel = idea.id === ideasState.selectedIdeaId;
        const col = TRACK_COLORS[idea.track_id] || '#2563eb';
        const prizeBadges = idea.prize_targets.slice(0, 3).map(pt =>
          '<span class="ideas-pill" style="font-size:0.66rem; padding:0.12rem 0.45rem;">' + escapeHtml(PRIZE_LABELS[pt] || pt) + '</span>'
        ).join('');
        const blueTag = idea.is_blue_ocean
          ? '<span class="ideas-pill emerald" style="font-size:0.66rem; padding:0.12rem 0.48rem;">DISTINCTIVENESS</span>'
          : '';

        return '<div class="idea-rank-card' + (isSel ? ' selected' : '') + '" role="button" tabindex="0" ' +
          'data-action="select-win-idea" data-idea-id="' + idea.id + '" data-copy-key="idea:' + idea.id + '" aria-pressed="' + (isSel ? 'true' : 'false') + '">' +
          '<div class="idea-rank-top">' +
            '<div class="flex flex-wrap items-center gap-1">' +
              '<span class="ideas-pill" style="border-color:' + col + '; color:' + col + ';">#' + (idx + 1) + ' &bull; ' + idea.id + ' &bull; ' + idea.track_id + '</span>' +
              blueTag + prizeBadges +
            '</div>' +
            '<span class="idea-score-badge">' + idea.winScore.toFixed(1) + ' / 100 preference</span>' +
          '</div>' +
          '<div class="idea-rank-title">' + escapeHtml(pickLangField(idea, 'title')) + '</div>' +
          '<p class="idea-rank-tagline">' + escapeHtml(pickLangField(idea, 'tagline')) + '</p>' +
          '<div class="idea-metrics-strip">' +
            '<span>' + escapeHtml(idea.metrics.mw_or_hosting_gain) + '</span>' +
            '<span>' + escapeHtml(idea.metrics.lead_time_saved) + '</span>' +
            '<span>' + escapeHtml(panelVoteText(idea)) + '</span>' +
            '<span>' + escapeHtml(argonVoteText(idea)) + '</span>' +
            '<span>' + escapeHtml(fableVoteText(idea)) + '</span>' +
            '<span>Team Fit ' + idea.skillFitPct + '%</span>' +
          '</div>' +
        '</div>';
      }).join('');
    }

    function buildRadarSvg(idea) {
      const cx = 155;
      const cy = 145;
      const maxR = 96;
      const axes = [
        { lbl: 'Problem fit', val: idea.scores.knelpunt },
        { lbl: 'Clarity', val: idea.scores.architecture },
        { lbl: 'Demo value', val: idea.scores.impact },
        { lbl: '30h MVP', val: idea.scores.mvp_30h },
        { lbl: 'Distinctiveness', val: idea.scores.blue_ocean }
      ];

      const pt = (idx, score) => {
        const ang = -Math.PI / 2 + (idx * 2 * Math.PI) / axes.length;
        const norm = M.clamp(0, 1.0, score / 100);
        return [cx + Math.cos(ang) * maxR * norm, cy + Math.sin(ang) * maxR * norm];
      };

      const rings = [20, 40, 60, 80, 100].map(level => {
        const pts = axes.map((_, i) => pt(i, level).map(n => n.toFixed(1)).join(',')).join(' ');
        return '<polygon points="' + pts + '" fill="none" stroke="rgba(148,163,184,0.28)" stroke-width="1" />';
      }).join('');

      const spokes = axes.map((ax, i) => {
        const [ox, oy] = pt(i, 100);
        const ang = -Math.PI / 2 + (i * 2 * Math.PI) / axes.length;
        const lx = cx + Math.cos(ang) * (maxR + 22);
        const ly = cy + Math.sin(ang) * (maxR + 16);
        return '<line x1="' + cx + '" y1="' + cy + '" x2="' + ox.toFixed(1) + '" y2="' + oy.toFixed(1) + '" stroke="rgba(148,163,184,0.3)" stroke-width="1" />' +
          '<text x="' + lx.toFixed(1) + '" y="' + (ly + 3).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="700" fill="currentColor">' + escapeHtml(ax.lbl) + ' (' + ax.val + ')</text>';
      }).join('');

      const ideaPoly = axes.map((ax, i) => pt(i, ax.val).map(n => n.toFixed(1)).join(',')).join(' ');
      const col = TRACK_COLORS[idea.track_id] || '#2563eb';

      return '<svg id="ideas-radar-svg" viewBox="0 0 310 290" role="img" aria-label="5-Axis Reviewer Assessment for ' + idea.id + '">' +
        rings + spokes +
        '<polygon points="' + ideaPoly + '" fill="rgba(37,99,235,0.2)" stroke="' + col + '" stroke-width="2.4" />' +
        axes.map((ax, i) => {
          const [px, py] = pt(i, ax.val);
          return '<circle cx="' + px.toFixed(1) + '" cy="' + py.toFixed(1) + '" r="4" fill="' + col + '" stroke="#fff" stroke-width="1.3" />';
        }).join('') +
      '</svg>';
    }

    function renderBlueprintInspector(allRanked) {
      const host = document.getElementById('ideas-blueprint-inspector');
      if (!host) return;
      const idea = allRanked.find(i => i.id === ideasState.selectedIdeaId) || allRanked[0];
      if (!idea) return;

      const dict = IDEAS_I18N[currentLangMode] || IDEAS_I18N['en-nl'];
      const col = TRACK_COLORS[idea.track_id] || '#2563eb';
      const tabs = [
        { id: 'arch', lbl: dict.tab_arch || 'Architecture & reviewer assessments' },
        { id: 'sprint', lbl: dict.tab_sprint || '30-Hour Build Plan' },
        { id: 'video', lbl: dict.tab_video || 'Optional 2-minute practice pitch' },
        { id: 'qa', lbl: dict.tab_qa || 'Practice questions' }
      ];

      let bodyHtml = '';
      if (ideasState.blueprintTab === 'arch') {
        bodyHtml = '<div class="blueprint-grid-2">' +
          '<div>' +
            '<div class="blueprint-pillar-card">' +
              '<h4>Problem &bull; ' + (currentLangMode === 'nl' ? 'Specifiek Fysiek & Ruimtelijk Knelpunt' : 'Specific Grid & Spatial Bottleneck Addressed') + '</h4>' +
              '<p>' + escapeHtml(pickLangField(idea, 'knelpunt')) + '</p>' +
            '</div>' +
            '<div class="blueprint-pillar-card">' +
              '<h4>Method &bull; ' + (currentLangMode === 'nl' ? 'Demo-architectuur en invoer' : 'Demonstration architecture and inputs') + '</h4>' +
              '<p>' + escapeHtml(pickLangField(idea, 'architecture')) + '</p>' +
            '</div>' +
            '<div class="blueprint-pillar-card">' +
              '<h4>Demo result &bull; ' + (currentLangMode === 'nl' ? 'Wat de demonstratie aantoont' : 'What the demonstration establishes') + '</h4>' +
              '<p>' + escapeHtml(pickLangField(idea, 'impact')) + '</p>' +
            '</div>' +
            '<div class="blueprint-pillar-card" style="border-color:#10b981;">' +
              '<h4 style="color:#059669;">' + (currentLangMode === 'nl' ? 'Voorgestelde onderscheidende punten — redactionele inschatting' : 'Proposed distinguishing features — editorial assessment') + '</h4>' +
              '<p>' + escapeHtml(pickLangField(idea, 'why_it_wins')) + '</p>' +
            '</div>' +
          '</div>' +
          '<div>' +
            '<div class="ideas-svg-frame mb-3">' +
              '<div class="text-xs font-bold mb-1 text-center">Median reviewer assessments (1–5 × 20); subjective, not probability</div>' +
              buildRadarSvg(idea) +
            '</div>' +
            '<div class="ideas-subbox">' +
              '<div class="ideas-subbox-title"><span>Inputs &amp; deployment limits</span><span>Benefit/cost not estimated</span></div>' +
              '<div class="text-xs mb-2"><strong>Context:</strong> ' + escapeHtml(idea.metrics.anchor_stations) + '</div>' +
              '<div class="text-xs mb-2"><strong>Deployment:</strong> ' + escapeHtml(idea.metrics.pilot_horizon) + '</div>' +
              '<div class="text-xs mb-2"><strong>Track Brief:</strong> <a href="powerup_drenthe.html?track=' + idea.track_id + '">Inspect ' + idea.track_id + ' (' + escapeHtml(idea.owner) + ') &rarr;</a></div>' +
              '<div class="flex flex-wrap gap-1 mt-2">' +
                idea.repo_accelerators.map(acc => '<a class="btn-chip" href="' + escapeHtml(acc.href) + '">' + escapeHtml(acc.label) + ' &nearr;</a>').join('') +
              '</div>' +
            '</div>' +
          '</div>' +
        '</div>';
      } else if (ideasState.blueprintTab === 'sprint') {
        bodyHtml = '<div class="sprint-grid mb-3">' +
          idea.sprint_30h.map((st, idx) =>
            '<div class="step-card">' +
              '<div class="step-card-kicker">Phase 0' + (idx + 1) + ' &bull; ' + escapeHtml(st.window) + '</div>' +
              '<h4>' + escapeHtml(st.milestone) + '</h4>' +
              '<p>' + escapeHtml(pickLangField(st, 'deliverable')) + '</p>' +
            '</div>'
          ).join('') +
        '</div>' +
        '<div class="ideas-subbox">' +
          '<div class="ideas-subbox-title"><span>Available Repo Datasets &amp; Demonstration Models</span></div>' +
          '<div class="flex flex-wrap gap-2">' +
            idea.repo_accelerators.map(acc => '<a class="btn-chip active" href="' + escapeHtml(acc.href) + '">' + escapeHtml(acc.label) + ' &nearr;</a>').join('') +
          '</div>' +
        '</div>';
      } else if (ideasState.blueprintTab === 'video') {
        bodyHtml = '<div class="storyboard-grid">' +
          idea.video_storyboard_120s.map(sc =>
            '<div class="step-card">' +
              '<div class="step-card-kicker">Practice segment &bull; ' + escapeHtml(sc.timecode) + '</div>' +
              '<h4>' + escapeHtml(sc.scene) + '</h4>' +
              '<p>' + escapeHtml(pickLangField(sc, 'script')) + '</p>' +
            '</div>'
          ).join('') +
        '</div>';
      } else {
        bodyHtml = '<div class="qa-grid">' +
          idea.jury_qa_defense.map((qa, idx) =>
            '<div class="step-card">' +
              '<div class="step-card-kicker">Practice question #' + (idx + 1) + '</div>' +
              '<h4>&ldquo;' + escapeHtml(pickLangField(qa, 'question')) + '&rdquo;</h4>' +
              '<p><strong>Evidence-bounded answer:</strong> ' + escapeHtml(pickLangField(qa, 'answer')) + '</p>' +
            '</div>'
          ).join('') +
        '</div>';
      }

      host.innerHTML =
        '<div class="blueprint-header">' +
          '<div>' +
            '<div class="ideas-kicker-row">' +
              '<span class="ideas-pill" style="border-color:' + col + '; color:' + col + ';">Rank #' + idea.globalRank + ' &bull; ' + idea.id + ' &bull; ' + idea.track_id + '</span>' +
              '<span class="ideas-pill blue">' + escapeHtml(idea.owner) + '</span>' +
              (idea.is_blue_ocean ? '<span class="ideas-pill emerald">Distinctiveness assessment</span>' : '') +
            '</div>' +
            '<h3 style="font-size:1.28rem; font-weight:800; margin:0 0 0.28rem;">' + escapeHtml(pickLangField(idea, 'title')) + '</h3>' +
            '<p class="text-sm" style="margin:0; opacity:0.84;">' + escapeHtml(pickLangField(idea, 'tagline')) + '</p>' +
          '</div>' +
          '<div class="text-right">' +
            '<div style="font-size:1.55rem; font-weight:900; color:' + col + ';">' + idea.winScore.toFixed(1) + ' <span style="font-size:0.85rem; opacity:0.7;">/ 100</span></div>' +
            '<div class="text-xs opacity:0.75;">' + escapeHtml(idea.metrics.mw_or_hosting_gain) + ' &bull; ' + escapeHtml(idea.metrics.lead_time_saved) + '</div>' +
          '</div>' +
        '</div>' +
        '<div class="ideas-subbox mb-3"><strong>' + escapeHtml(panelVoteText(idea)) + '</strong><p>' + escapeHtml(idea.review.ballots.map(b => b.reviewer + ': ' + b.vote + ' (confidence ' + b.confidence + '/5). ' + b.blocker).join(' ')) + '</p></div>' +
        '<div class="ideas-subbox mb-3"><strong>' + escapeHtml(argonVoteText(idea)) + '</strong><p>' + escapeHtml(idea.review_argon.ballots.map(b => b.reviewer + ': ' + b.vote + ' (confidence ' + b.confidence + '/5, rank ' + b.rank + '; initial ' + b.initial_vote + ', rank ' + b.initial_rank + '). ' + b.blocker).join(' ')) + '</p></div>' +
        '<div class="ideas-subbox mb-3"><strong>' + escapeHtml(fableVoteText(idea)) + '</strong><p>' + escapeHtml(idea.review_fable.ballots.map(b => b.reviewer + ' (initial ' + b.initial_vote + ', rank ' + b.initial_rank + '): ' + b.reason + ' Blocker: ' + b.blocker).join(' ')) + '</p></div>' +
        '<div class="blueprint-tabs" role="tablist">' +
          tabs.map(t => {
            const act = ideasState.blueprintTab === t.id;
            return '<button type="button" role="tab" class="ideas-chip' + (act ? ' active' : '') + '" data-action="set-blueprint-tab" data-tab="' + t.id + '" aria-selected="' + (act ? 'true' : 'false') + '">' + escapeHtml(t.lbl) + '</button>';
          }).join('') +
        '</div>' +
        bodyHtml;
    }

    function renderChecklist() {
      const host = document.getElementById('ideas-checklist-grid');
      const badge = document.getElementById('ideas-checklist-badge');
      const checkedSet = new Set(ideasState.checkedIds);
      const total = IDEAS_DATA.submission_checklist.length;
      const done = checkedSet.size;
      const pct = Math.round((done / total) * 100);
      if (badge) {
        badge.textContent = done + ' / ' + total + ' self-checked (' + pct + '%)';
      }
      if (!host) return;
      host.innerHTML = IDEAS_DATA.submission_checklist.map(item => {
        const isChk = checkedSet.has(item.id);
        return '<button type="button" class="chk-card' + (isChk ? ' checked' : '') + '" data-action="toggle-pitch-check" data-chk-id="' + item.id + '" aria-pressed="' + (isChk ? 'true' : 'false') + '">' +
          '<span class="chk-box">' + (isChk ? '\u2713' : '') + '</span>' +
          '<span>' +
            '<strong style="display:block; font-size:0.84rem; margin-bottom:0.18rem;">[' + item.category + '] ' + escapeHtml(pickLangField(item, 'label')) + '</strong>' +
            '<span style="display:block; font-size:0.76rem; opacity:0.8; line-height:1.4;">' + escapeHtml(pickLangField(item, 'detail')) + '</span>' +
          '</span>' +
        '</button>';
      }).join('');
    }

    function renderAllIdeasViews() {
      const allRanked = computeRankedIdeas(false);
      const visibleRanked = ideasState.trackFilter === 'ALL'
        ? allRanked
        : allRanked.filter(it => it.track_id === ideasState.trackFilter);
      if (visibleRanked.length > 0 && !visibleRanked.some(it => it.id === ideasState.selectedIdeaId)) {
        ideasState.selectedIdeaId = visibleRanked[0].id;
      }
      renderControlsAndHero(allRanked);
      renderQuadrantSvg(visibleRanked, allRanked);
      renderRankedCards(visibleRanked);
      renderBlueprintInspector(allRanked);
      renderChecklist();
      renderPanelReview();
      return visibleRanked;
    }

    function selectWinningIdea(ideaId, scrollBlueprint) {
      const exists = IDEAS_DATA.winning_ideas.find(i => i.id === ideaId);
      if (!exists) return ideasState.selectedIdeaId;
      ideasState.selectedIdeaId = exists.id;
      if (ideasState.trackFilter !== 'ALL' && ideasState.trackFilter !== exists.track_id) {
        ideasState.trackFilter = 'ALL';
      }
      renderAllIdeasViews();
      syncUrlState();
      if (scrollBlueprint) {
        const sec = document.getElementById('ideas-sec-blueprint');
        if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
      return exists.id;
    }

    /* ------------------------------------------------------------------ */
    /*  Power-Copy, Omnibox, Export Studio, Import & Surprise Discovery   */
    /* ------------------------------------------------------------------ */
    function buildIdeasPowerCopy(copyKey, isShift, isAlt) {
      const [kind, key] = String(copyKey || '').split(':');
      if (kind !== 'idea') return null;
      const ranked = computeRankedIdeas(false);
      const rec = ranked.find(r => r.id === key);
      if (!rec) return null;
      const title = rec.id + ' (' + rec.track_id + ', Score ' + rec.winScore.toFixed(1) + ')';
      const summary = pickLangField(rec, 'title') + ' — ' + pickLangField(rec, 'tagline') + ' [' + rec.metrics.mw_or_hosting_gain + '; ' + panelVoteText(rec) + '; ' + argonVoteText(rec) + '; ' + fableVoteText(rec) + ']' ;
      if (isAlt) return { fmt: 'JSON Blueprint', title, text: JSON.stringify(rec, null, 2), swatch: '#38bdf8' };
      if (isShift) return { fmt: 'Markdown Pitch', title, text: '- **' + title + '**: ' + summary, swatch: '#a855f7' };
      return { fmt: 'Summary', title, text: summary, swatch: '#10b981' };
    }

    function searchIdeasOmnibox(q) {
      const ranked = computeRankedIdeas(false);
      const out = [];
      ranked.forEach(idea => {
        const hay = (
          idea.id + ' ' + idea.track_id + ' ' + idea.owner + ' ' +
          idea.title_nl + ' ' + idea.title_en + ' ' +
          idea.tagline_nl + ' ' + idea.tagline_en + ' ' + idea.metrics.anchor_stations
        ).toLowerCase();
        if (hay.includes(q)) {
          out.push({
            kind: 'idea',
            key: idea.id,
            badge: '#' + idea.globalRank + ' ' + idea.id,
            badgeClass: idea.is_blue_ocean ? 'badge-emerald' : 'badge-blue',
            title: pickLangField(idea, 'title'),
            meta: idea.track_id + ' \u2022 Score ' + idea.winScore.toFixed(1) + ' \u2022 ' + panelVoteText(idea) + ' \u2022 ' + argonVoteText(idea) + ' \u2022 ' + fableVoteText(idea)
          });
        }
      });
      return out;
    }

    function handleIdeasOmniboxJump(kind, key) {
      if (kind === 'idea') {
        selectWinningIdea(key, true);
      }
    }

    function generateIdeasExport(fmt, scope) {
      const ranked = computeRankedIdeas(false);
      const items = scope === 'active'
        ? ranked.filter(i => i.id === ideasState.selectedIdeaId)
        : ranked;
      const stem = 'powerup_winning_ideas_' + (scope === 'active' ? ideasState.selectedIdeaId.toLowerCase() : 'top10');

      if (fmt === 'csv') {
        const hdr = 'preference_rank,id,track_id,preference_index,astra_group_rank,astra_support,astra_conditional,astra_oppose,astra_confidence_min,astra_confidence_max,argon_group_rank,argon_support,argon_conditional,argon_oppose,argon_confidence_min,argon_confidence_max,argon_coordinator_vote,argon_critic_vote,argon_skeptic_vote,argon_judge_vote,fable_rank,fable_vote,fable_confidence,title,review_scope,limitations';
        const quote = v => '"' + String(v).replace(/"/g, '""') + '"';
        const argonRoleVote = (a, role) => {
          const found = a.ballots.find(b => b.reviewer === role);
          return found ? (found.vote + ' (' + found.confidence + '/5, rank ' + found.rank + ')') : '';
        };
        const rows = items.map(i => [i.globalRank, i.id, i.track_id, i.winScore, i.review.group_rank, i.review.votes.support, i.review.votes.conditional, i.review.votes.oppose, i.review.confidence.min, i.review.confidence.max, i.review_argon.group_rank, i.review_argon.votes.support, i.review_argon.votes.conditional, i.review_argon.votes.oppose, i.review_argon.confidence.min, i.review_argon.confidence.max, argonRoleVote(i.review_argon, 'coordinator'), argonRoleVote(i.review_argon, 'critic'), argonRoleVote(i.review_argon, 'skeptic'), argonRoleVote(i.review_argon, 'judge'), i.review_fable.group_rank, i.review_fable.ballots[0].vote, i.review_fable.ballots[0].confidence, pickLangField(i, 'title'), IDEAS_DATA.review_meta.assumptions, IDEAS_DATA.review_meta.confidence_scale + ' ' + IDEAS_DATA.review_meta.limitations + ' ' + IDEAS_DATA.review_panels.argon.limitations + ' ' + IDEAS_DATA.review_panels.fable.limitations].map(quote).join(','));
        return { filename: stem + '.csv', mime: 'text/csv;charset=utf-8', content: [hdr, ...rows].join('\n') };
      }
      if (fmt === 'md') {
        const body = items.map(i =>
          '## #' + i.globalRank + ' ' + i.id + ' (' + i.track_id + ' — Score ' + i.winScore.toFixed(1) + '/100)\n' +
          '**' + pickLangField(i, 'title') + '**\n\n' +
          '- **Problem:** ' + pickLangField(i, 'knelpunt') + '\n' +
          '- **Method:** ' + pickLangField(i, 'architecture') + '\n' +
          '- **Demo result:** ' + pickLangField(i, 'impact') + '\n' +
          '- **Group vote:** ' + panelVoteText(i) + '\n' +
          '- **Argon panel:** ' + argonVoteText(i) + '\n' +
          '- **Separate panel:** ' + fableVoteText(i) + '\n' +
          '- **Distinctive value:** ' + pickLangField(i, 'why_it_wins') + '\n' +
          i.review.ballots.map(b => '- **Astra ' + b.reviewer + ':** ' + b.vote + ' (' + b.confidence + '/5). ' + b.reason + ' Blocker: ' + b.blocker + '\n').join('') +
          i.review_argon.ballots.map(b => '- **Argon ' + b.reviewer + ':** ' + b.vote + ' (' + b.confidence + '/5; rank ' + b.rank + '; initial ' + b.initial_vote + ', rank ' + b.initial_rank + '). ' + b.reason + ' Blocker: ' + b.blocker + '\n').join('') +
          i.review_fable.ballots.map(b => '- **Fable ' + b.reviewer + ':** ' + b.vote + ' (' + b.confidence + '/5; initial ' + b.initial_vote + ', rank ' + b.initial_rank + '). ' + b.reason + ' Blocker: ' + b.blocker + '\n').join('')
        ).join('\n');
        return { filename: stem + '.md', mime: 'text/markdown;charset=utf-8', content: '# PowerUp Drenthe 2026 — Bounded Hackathon Proposals\n\n' + IDEAS_DATA.review_meta.assumptions + '\n\n' + IDEAS_DATA.review_meta.confidence_scale + ' ' + IDEAS_DATA.review_meta.limitations + '\n\n' + IDEAS_DATA.review_panels.pooling + ' ' + IDEAS_DATA.review_panels.argon.limitations + ' ' + IDEAS_DATA.review_panels.fable.limitations + '\n\n' + body };
      }
      if (fmt === 'css') {
        return {
          filename: 'winning_ideas_tokens.css',
          mime: 'text/css;charset=utf-8',
          content: ':root {\n  --ideas-theme: "' + currentStudioTheme + '";\n  --ideas-preset: "' + ideasState.presetId + '";\n  --ideas-selected: "' + ideasState.selectedIdeaId + '";\n}\n'
        };
      }
      if (fmt === 'svg') {
        const svgEl = document.getElementById('ideas-quadrant-svg');
        return {
          filename: stem + '_quadrant.svg',
          mime: 'image/svg+xml;charset=utf-8',
          content: svgEl ? svgEl.outerHTML : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 430"></svg>'
        };
      }
      if (fmt === 'html') {
        const top = items[0] || ranked[0];
        return {
          filename: stem + '_pitch_card.html',
          mime: 'text/html;charset=utf-8',
          content: '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>' + escapeHtml(top.id) + ' Pitch Brief</title></head><body><h1>' +
            escapeHtml(pickLangField(top, 'title')) + '</h1><p>' + escapeHtml(pickLangField(top, 'tagline')) + '</p><p>' + escapeHtml(panelVoteText(top)) + '</p><p>' + escapeHtml(argonVoteText(top)) + '</p><p>' + escapeHtml(fableVoteText(top)) + '</p><p>' + escapeHtml(IDEAS_DATA.review_meta.assumptions + ' ' + IDEAS_DATA.review_meta.confidence_scale + ' ' + IDEAS_DATA.review_meta.limitations + ' ' + IDEAS_DATA.review_panels.pooling + ' ' + IDEAS_DATA.review_panels.argon.limitations + ' ' + IDEAS_DATA.review_panels.fable.limitations) + '</p></body></html>'
        };
      }
      return {
        filename: stem + '.json',
        mime: 'application/json;charset=utf-8',
        content: JSON.stringify({
          dataset: IDEAS_DATA.dataset_id,
          review_meta: IDEAS_DATA.review_meta,
          review_panels: IDEAS_DATA.review_panels,
          state: { ...ideasState, theme: currentStudioTheme, lang: currentLangMode },
          ranked_ideas: items
        }, null, 2)
      };
    }

    function applyIdeasImport(filename, rawText) {
      const prev = JSON.parse(JSON.stringify(ideasState));
      if (/\.json$/i.test(filename)) {
        const parsed = JSON.parse(rawText);
        const st = parsed.state || parsed;
        if (st.selectedIdeaId && IDEAS_DATA.winning_ideas.some(i => i.id === st.selectedIdeaId)) {
          ideasState.selectedIdeaId = st.selectedIdeaId;
        }
        if (st.presetId && IDEAS_DATA.strategy_presets.some(p => p.id === st.presetId)) {
          ideasState.presetId = st.presetId;
        }
        if (typeof st.wKnelpunt === 'number') ideasState.wKnelpunt = M.clamp(0, 100, st.wKnelpunt);
        if (typeof st.wArch === 'number') ideasState.wArch = M.clamp(0, 100, st.wArch);
        if (typeof st.wImpact === 'number') ideasState.wImpact = M.clamp(0, 100, st.wImpact);
        if (typeof st.wMvp === 'number') ideasState.wMvp = M.clamp(0, 100, st.wMvp);
        if (typeof st.wBlue === 'number') ideasState.wBlue = M.clamp(0, 100, st.wBlue);
        renderAllIdeasViews();
        return {
          ok: true,
          reason: 'Imported ' + filename,
          detail: 'Restored ' + ideasState.selectedIdeaId + ' & preference weights',
          undoAction: () => {
            Object.assign(ideasState, prev);
            renderAllIdeasViews();
          }
        };
      }
      return { ok: false, error: 'Unsupported scenario file' };
    }

    function triggerIdeasSurprise() {
      const idx = surpriseBag.next();
      const idea = IDEAS_DATA.winning_ideas[idx % IDEAS_DATA.winning_ideas.length];
      selectWinningIdea(idea.id, false);
      showRichToast({
        title: idea.id + ' (' + idea.track_id + '): ' + pickLangField(idea, 'title'),
        detail: idea.metrics.mw_or_hosting_gain + ' \u2022 ' + panelVoteText(idea),
        swatchColor: TRACK_COLORS[idea.track_id] || '#10b981',
        badge: idea.is_blue_ocean ? 'DISTINCTIVENESS' : 'IDEA'
      });
      return idea.id;
    }

    /* ------------------------------------------------------------------ */
    /*  Initialize Delight Controller, Listeners & Console API            */
    /* ------------------------------------------------------------------ */
    delightCtrl = createStandaloneDelightController({
      appName: 'PowerUp Drenthe Hackathon Ideas Lab v1.0',
      themeBtnId: 'theme-toggle-btn',
      diagBtnId: 'ideas-diag-switch',
      getTheme: () => currentStudioTheme,
      setTheme: (id) => applyStudioTheme(id, false),
      cycleTheme: () => cycleStudioTheme(),
      getLang: () => currentLangMode,
      setLang: (m) => applyLanguageMode(m, false),
      cycleLang: () => cycleLanguageMode(),
      getDatasetCounts: () => ({
        winning_ideas: IDEAS_DATA.winning_ideas.length,
        strategy_presets: IDEAS_DATA.strategy_presets.length,
        submission_checks: IDEAS_DATA.submission_checklist.length
      }),
      hasTransientFilters: () => ideasState.trackFilter !== 'ALL' || ideasState.presetId !== 'overall_winner',
      onResetFilters: (silent) => {
        ideasState.trackFilter = 'ALL';
        ideasState.activeSkills = ['SKILL_DATA_GIS', 'SKILL_POWER_MATH', 'SKILL_UI_3D'];
        applyStrategyPreset('overall_winner', true);
        if (!silent) {
          showRichToast({ title: 'Preference Weights & Track Filter Reset', detail: 'Restored all 10 concepts & Overall Winner rubric', swatchColor: '#10b981', badge: 'RESET' });
        }
      },
      generateExportPayload: generateIdeasExport,
      applyImportedScenario: applyIdeasImport,
      buildPowerCopy: buildIdeasPowerCopy,
      searchOmnibox: searchIdeasOmnibox,
      onOmniboxJump: handleIdeasOmniboxJump,
      onSurpriseMe: triggerIdeasSurprise,
      onCustomAction: (action, el) => {
        if (action === 'set-lang-mode') {
          applyLanguageMode(el.getAttribute('data-lang'), false);
        } else if (action === 'scroll-ideas-sec') {
          const sec = document.getElementById(el.getAttribute('data-target'));
          if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: 'smooth', block: 'start' });
        } else if (action === 'select-win-idea') {
          selectWinningIdea(el.getAttribute('data-idea-id'), false);
        } else if (action === 'set-idea-preset') {
          applyStrategyPreset(el.getAttribute('data-preset') || 'overall_winner', false);
        } else if (action === 'filter-idea-track') {
          ideasState.trackFilter = el.getAttribute('data-track') || 'ALL';
          renderAllIdeasViews();
          syncUrlState();
        } else if (action === 'toggle-team-skill') {
          const sk = el.getAttribute('data-skill');
          if (sk) {
            const idx = ideasState.activeSkills.indexOf(sk);
            if (idx >= 0 && ideasState.activeSkills.length > 1) ideasState.activeSkills.splice(idx, 1);
            else if (idx < 0) ideasState.activeSkills.push(sk);
            renderAllIdeasViews();
          }
        } else if (action === 'set-blueprint-tab') {
          ideasState.blueprintTab = el.getAttribute('data-tab') || 'arch';
          renderBlueprintInspector(computeRankedIdeas(false));
        } else if (action === 'toggle-pitch-check') {
          const cid = el.getAttribute('data-chk-id');
          if (cid) {
            const idx = ideasState.checkedIds.indexOf(cid);
            if (idx >= 0) ideasState.checkedIds.splice(idx, 1);
            else ideasState.checkedIds.push(cid);
            renderControlsAndHero(computeRankedIdeas(false));
            renderChecklist();
          }
        }
      },
      onCustomShortcut: (key, ev) => {
        if (key === '0') {
          ev.preventDefault();
          ideasState.trackFilter = 'ALL';
          renderAllIdeasViews();
        } else if (['1', '2', '3', '4', '5'].includes(key)) {
          ev.preventDefault();
          ideasState.trackFilter = 'TRK-0' + key;
          renderAllIdeasViews();
        } else if (key === 'p' || key === 'P') {
          ev.preventDefault();
          const ids = IDEAS_DATA.strategy_presets.map(p => p.id);
          applyStrategyPreset(ids[(ids.indexOf(ideasState.presetId) + 1) % ids.length], false);
        } else if (key === 'b' || key === 'B') {
          ev.preventDefault();
          const tabs = ['arch', 'sprint', 'video', 'qa'];
          ideasState.blueprintTab = tabs[(tabs.indexOf(ideasState.blueprintTab) + 1) % tabs.length];
          renderBlueprintInspector(computeRankedIdeas(false));
        } else if (key === 'j' || key === 'J' || key === 'k' || key === 'K') {
          ev.preventDefault();
          const vis = computeRankedIdeas(true);
          if (vis.length > 0) {
            const cur = Math.max(0, vis.findIndex(i => i.id === ideasState.selectedIdeaId));
            const step = (key === 'j' || key === 'J') ? 1 : -1;
            selectWinningIdea(vis[(cur + step + vis.length) % vis.length].id, false);
          }
        }
      }
    });

    delightCtrl.bindSharedInteractions();

    // Bind live Jury & Sprint weight sliders
    [
      ['ideas-sl-knelpunt', 'wKnelpunt'],
      ['ideas-sl-arch', 'wArch'],
      ['ideas-sl-impact', 'wImpact'],
      ['ideas-sl-mvp', 'wMvp'],
      ['ideas-sl-blue', 'wBlue']
    ].forEach(([slId, prop]) => {
      const sl = document.getElementById(slId);
      if (sl) {
        sl.addEventListener('input', (e) => {
          ideasState[prop] = Number(e.target.value);
          ideasState.presetId = 'custom';
          renderAllIdeasViews();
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

        const qPr = sp.get('preset');
        if (qPr && IDEAS_DATA.strategy_presets.some(p => p.id === qPr)) {
          applyStrategyPreset(qPr, true);
        }
        const qTrk = sp.get('track');
        if (qTrk && ['TRK-01', 'TRK-02', 'TRK-03', 'TRK-04', 'TRK-05'].includes(qTrk)) {
          ideasState.trackFilter = qTrk;
        }
        const qIdea = sp.get('idea');
        if (qIdea && IDEAS_DATA.winning_ideas.some(i => i.id === qIdea)) {
          ideasState.selectedIdeaId = qIdea;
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

    const IdeasDev = Object.freeze({
      help() {
        return 'IdeasDev: stats(), selectIdea("WIN-01".."WIN-10"), filterTrack("ALL"|"TRK-01".."TRK-05"), setPreset(id), toggleSkill(id), setTab("arch"|"sprint"|"video"|"qa"), setWeights({knelpunt,arch,impact,mvp,blue}), toggleCheck("CHK-01".."CHK-08"), random(), export(fmt,scope), theme(id), lang(mode), diag()';
      },
      stats() {
        const ranked = computeRankedIdeas(true);
        const allRanked = computeRankedIdeas(false);
        return {
          theme: currentStudioTheme,
          lang: currentLangMode,
          langMode: currentLangMode,
          selectedIdea: ideasState.selectedIdeaId,
          trackFilter: ideasState.trackFilter,
          preset: ideasState.presetId,
          blueprintTab: ideasState.blueprintTab,
          topIdea: allRanked[0] ? allRanked[0].id : '',
          topScore: allRanked[0] ? allRanked[0].winScore : 0,
          visibleCount: ranked.length,
          ideasCount: IDEAS_DATA.winning_ideas.length,
          presetsCount: IDEAS_DATA.strategy_presets.length,
          checkedCount: ideasState.checkedIds.length,
          checklistTotal: IDEAS_DATA.submission_checklist.length,
          activeSkills: [...ideasState.activeSkills],
          isFramerMotion: M.isFramerMotion,
          motionEngine: M.isFramerMotion ? ('framer-motion@' + M.version) : 'builtin-spring',
          activeTimers: TimerRegistry.activeCount(),
          isDirty: delightCtrl.isDirty()
        };
      },
      selectIdea: (id) => selectWinningIdea(id, false),
      filterTrack: (trk) => { ideasState.trackFilter = trk || 'ALL'; renderAllIdeasViews(); return ideasState.trackFilter; },
      setPreset: (id) => applyStrategyPreset(id, false),
      toggleSkill: (sk) => {
        const idx = ideasState.activeSkills.indexOf(sk);
        if (idx >= 0 && ideasState.activeSkills.length > 1) ideasState.activeSkills.splice(idx, 1);
        else if (idx < 0) ideasState.activeSkills.push(sk);
        renderAllIdeasViews();
        return [...ideasState.activeSkills];
      },
      setTab: (tab) => { ideasState.blueprintTab = tab || 'arch'; renderBlueprintInspector(computeRankedIdeas(false)); return ideasState.blueprintTab; },
      setWeights({ knelpunt, arch, impact, mvp, blue } = {}) {
        if (typeof knelpunt === 'number') ideasState.wKnelpunt = M.clamp(0, 100, knelpunt);
        if (typeof arch === 'number') ideasState.wArch = M.clamp(0, 100, arch);
        if (typeof impact === 'number') ideasState.wImpact = M.clamp(0, 100, impact);
        if (typeof mvp === 'number') ideasState.wMvp = M.clamp(0, 100, mvp);
        if (typeof blue === 'number') ideasState.wBlue = M.clamp(0, 100, blue);
        ideasState.presetId = 'custom';
        renderAllIdeasViews();
        return computeRankedIdeas(false)[0].id;
      },
      toggleCheck: (cid) => {
        const idx = ideasState.checkedIds.indexOf(cid);
        if (idx >= 0) ideasState.checkedIds.splice(idx, 1);
        else ideasState.checkedIds.push(cid);
        renderControlsAndHero(computeRankedIdeas(false));
        renderChecklist();
        return ideasState.checkedIds.length;
      },
      random: () => triggerIdeasSurprise(),
      export: (fmt = 'json', scope = 'active') => generateIdeasExport(fmt, scope),
      theme: (id) => applyStudioTheme(id, false),
      lang: (m) => applyLanguageMode(m, false),
      diag: () => delightCtrl.buildPiiFreeDiagnosticBundle(),
      _internals: Object.freeze({ M, canAnimate, TimerRegistry, AsyncGuard, delightCtrl, ideasState, IDEAS_DATA })
    });

    if (typeof window !== 'undefined') {
      window.IdeasDev = IdeasDev;
      window.AppDev = IdeasDev;
    }
"""


def build_hackathon_ideas_page() -> Path:
    """Compile `data/powerup_winning_ideas.json` and `pages/hackathon_winning_ideas.html`."""
    base_dir = Path(__file__).resolve().parent.parent
    payload = build_winning_ideas_payload()

    json_out = base_dir / "data" / "powerup_winning_ideas.json"
    json_out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    merged_i18n = {}
    for mode in ("en-nl", "nl", "en"):
        merged_i18n[mode] = {
            **I18N_BUNDLE["ui"][mode],
            **IDEAS_UI_STRINGS[mode],
        }

    modals_html = build_standalone_modals_html(
        IDEAS_SHORTCUT_CARDS_HTML,
        scope_active_label="Scope: Selected Winning Idea Blueprint (30h demo plan, practice pitch & questions)",
        scope_all_label="Scope: All 10 Ranked Hackathon Concepts Across Tracks 1–5",
    )

    runtime_js = IDEAS_RUNTIME_JS.replace(
        "__RAW_IDEAS_DATA__", json.dumps(payload, ensure_ascii=False)
    ).replace("__RAW_I18N_BUNDLE__", json.dumps(merged_i18n, ensure_ascii=False))

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Hackathon Ideas Lab &amp; Concept Comparison — PowerUp Drenthe 2026 (v1.0)</title>
  {HEAD_DELIGHT_TAGS_SUBPAGE}
  <style>{INLINE_CSS}\n{STANDALONE_EXTRA_DELIGHT_CSS}\n{IDEAS_CSS}</style>
</head>
<body>
<div id="scrollProgressBar" aria-hidden="true"></div>
<div id="sr-live-announcer" class="sr-only" aria-live="polite" aria-atomic="true"></div>

<div class="topbar-shell">
  <div class="utility-bar" role="region" aria-label="Hackathon Ideas Lab Navigation, Omnibox &amp; Export Controls">
    <div class="flex flex-wrap items-center gap-2">
      <a href="start.html" class="topbar-brand" style="text-decoration:none; color:inherit;" title="Open Project Starting Portal (pages/start.html)">
        <span class="topbar-mark" aria-hidden="true">WI</span>
        <span>Hackathon Ideas Lab</span>
        <span class="topbar-sub">&bull; PowerUp &apos;26</span>
      </a>
      <a href="powerup_drenthe.html" class="btn-chip active">PowerUp 5-Track Hub</a>
      <a href="../index.html" class="btn-chip">&larr; 11-Tab Grid Atlas</a>
      <a href="congestion_scale_dashboard.html" class="btn-chip">Cost &amp; Scale Bento</a>
      <a href="grid_congestion_nl.html" class="btn-chip">Congestion &amp; Top-5</a>
      <a href="energy_market_nl.html" class="btn-chip">NL Energy Market</a>
      <a href="grid_congestion_3d.html" class="btn-chip">3D Twin</a>
    </div>

    <div class="omnibox-wrap">
      <svg class="omnibox-icon" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
        <circle cx="8.5" cy="8.5" r="5.5"></circle>
        <line x1="13" y1="13" x2="17.5" y2="17.5"></line>
      </svg>
      <label for="global-quick-search" class="sr-only">Search across all 10 winning hackathon ideas, stations &amp; tracks</label>
      <input id="global-quick-search" type="text" class="omnibox-input" autocomplete="off"
             placeholder="Search WIN-01..10, planning, profiles, nature, heat..." />
      <span class="omnibox-kbd"><kbd>/</kbd></span>
      <div id="omnibox-popover" class="omnibox-popover hidden" role="listbox" aria-label="Hackathon Ideas Search Results"></div>
    </div>

    <div class="utility-actions">
      <div class="lang-switch-group" role="group" aria-label="Language Mode Switcher (NL, EN, EN+NL)">
        <button type="button" id="lang-btn-nl" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="nl" aria-pressed="false" title="Volledig Nederlands (Shortcut: L)">NL</button>
        <button type="button" id="lang-btn-en" class="lang-btn" tabindex="-1" data-action="set-lang-mode" data-lang="en" aria-pressed="false" title="Full International English (Shortcut: L)">EN</button>
        <button type="button" id="lang-btn-en-nl" class="lang-btn active" tabindex="0" data-action="set-lang-mode" data-lang="en-nl" aria-pressed="true" title="English Prose + Preserved Dutch Terms (Shortcut: L)">EN+NL</button>
      </div>
      <button type="button" id="surprise-me-btn" class="btn-chip" data-action="surprise-me" title="Inspect a random Demo Blueprint (Shortcut: R)">Random</button>
      <button type="button" id="export-studio-btn" class="btn-chip" data-action="open-export-studio" title="Open 6-Format Export &amp; Scenario Import Studio (Shortcut: E)">
        <span id="export-sync-pulse" class="sync-pulse-dot hidden" aria-hidden="true"></span>
        Export
      </button>
      <button type="button" id="ideas-diag-switch" class="btn-chip" role="switch" aria-checked="false" data-action="toggle-diag" title="Toggle contrast / layout grid inspection (Shortcut: D)">Inspect: Off</button>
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

<main class="ideas-shell" id="winning-ideas-root">
  <!-- SECTION JUMP BAR -->
  <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
    <div class="hero-doc-strip" data-roving-group="ideas-jumps" style="margin:0;">
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="0" data-action="scroll-ideas-sec" data-target="ideas-sec-hero">1. Group Review</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-ideas-sec" data-target="ideas-sec-sim">2. Concept Comparison &amp; Top-10</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-ideas-sec" data-target="ideas-sec-blueprint">3. 30h demo plan &amp; practice pitch</button>
      <button type="button" class="hero-doc-pill" data-roving-item tabindex="-1" data-action="scroll-ideas-sec" data-target="ideas-sec-checklist">4. Preparation checklist</button>
    </div>
    <div class="flex flex-wrap items-center gap-2">
      <span id="ideas-hover-telemetry" class="coord-telemetry-pill">WIN-02 &bull; TRK-04 &bull; Bounded proposal</span>
      <a href="../data/powerup_winning_ideas.json" target="_blank" rel="noopener noreferrer" class="btn-chip">Ideas JSON &nearr;</a>
      <a href="powerup_drenthe.html" class="btn-chip active">DON-Regio Map &amp; Tracks &rarr;</a>
    </div>
  </div>

  <!-- =====================================================================
       HERO: MATHEMATICAL HACKATHON WINNING STRATEGY
       ===================================================================== -->
  <header id="ideas-sec-hero" class="ideas-hero" data-spotlight>
    <div class="ideas-hero-grid">
      <div>
        <div class="ideas-kicker-row">
          <span class="ideas-pill emerald" data-i18n="hero_kicker">Hackathon Ideas Lab &amp; Concept Comparison &bull; PowerUp Drenthe (12 &amp; 13 Nov 2026)</span>
          <span class="ideas-pill blue">10 bounded software demonstrations</span>
          <span class="ideas-pill amber">€3,250 advertised prize pool</span>
        </div>
        <h1 data-i18n="hero_title">10 Reviewed Hackathon Ideas &amp; Bounded Demo Plans</h1>
        <p class="ideas-hero-sub" data-i18n="hero_sub">
          Three Astra ultra reviewers and, in a separate panel, one solo Claude Fable 5.1 evaluator assessed ten bounded demonstrations for an expert team using public data. Compare their votes, inspect the evidence limits, then explore your own preferences. Confirm existing-work eligibility and submission rules with the organizer.
        </p>
        <div class="ideas-cta-strip">
          <a href="#ideas-sec-blueprint" class="btn-chip active" data-action="scroll-ideas-sec" data-target="ideas-sec-blueprint">Inspect Selected 30h Blueprint &darr;</a>
          <a href="powerup_drenthe.html#pu-sec-don" class="btn-chip">Open Illustrative DON Planning Map &nearr;</a>
          <a href="../docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf" class="btn-chip">Vol 03 Drenthe Atlas PDF &nearr;</a>
        </div>
      </div>

      <div class="ideas-kpi-grid" aria-label="Group recommendation and preparation">
        <div class="ideas-kpi-card">
          <span class="ideas-kpi-val" id="ideas-kpi-top-pick">WIN-01 (TRK-05)</span>
          <span class="ideas-kpi-lbl">Astra panel (3 reviewers) recommendation · fixed across preference changes</span>
        </div>
        <div class="ideas-kpi-card">
          <span class="ideas-kpi-val" id="ideas-kpi-top-score">Review pending</span>
          <span class="ideas-kpi-lbl">Astra reviewer support for the bounded MVP</span>
        </div>
        <div class="ideas-kpi-card">
          <span class="ideas-kpi-val" id="ideas-kpi-blue-ocean">Review pending</span>
          <span class="ideas-kpi-lbl">Astra median confidence in this recommendation</span>
        </div>
        <div class="ideas-kpi-card">
          <span class="ideas-kpi-val" id="ideas-kpi-ready-pct">0% (0/8)</span>
          <span class="ideas-kpi-lbl">Your preparation checklist</span>
        </div>
      </div>
    </div>
  </header>

  <!-- =====================================================================
       SECTION 01: INTERACTIVE JURY SIMULATOR, QUADRANT & TOP-10 LEADERBOARD
       ===================================================================== -->

  <section id="ideas-sec-panel" class="ideas-section" aria-labelledby="ideas-panel-heading">
    <div class="ideas-sec-head"><div>
      <h2 id="ideas-panel-heading">The group vote</h2>
      <p>Separate panels, never pooled.</p>
      <ul class="ideas-panel-list">
        <li><strong>Astra panel: 3 reviewers</strong> (GPT-6 Astra ultra critic, skeptic and judge) first assessed all ten ideas independently, then challenged each other's reasoning.</li>
        <li><strong>Argon panel: 4 reviewers</strong> (Antigravity Argon High coordinator plus critic, skeptic and judge subagents) froze four independent initial ballots before reading any Astra score or peer recommendation, then cross-reviewed the Astra and Argon ballots against primary sources and issued final ballots.</li>
        <li><strong>Fable panel: 1 reviewer</strong> (Claude Fable 5.1 solo evaluator, no subagents) separately froze an initial ballot and issued a post-cross-review final ballot.</li>
      </ul>
      <p>Final votes in all panels reflect your expert-team clarification: an assumed 3–4 people combining energy/grid and web/data skills, 30 hours, public or synthetic data. Unknown hackathon datasets are a possible bonus; no hardware deployment is assumed.</p>
      <p>Confidence is certainty in a recommendation, including opposition: 1 tentative, 3 moderate, 5 very high. It is not the chance of winning, and confidence never weights a vote. Model instances are not independent human experts, final ballots follow cross-review, and agreement within or across panels establishes no fact.</p>
      <div id="ideas-panel-picks" class="ideas-chip-row mb-3"></div>
    </div></div>
    <h3>Astra panel (3 reviewers)</h3>
    <div class="ideas-vote-table"><table><caption>Fixed Astra group ranking: lowest sum of three ranks; ties use support count, then ID. Evidence and feasibility show median 1–5 assessments.</caption>
      <thead><tr><th scope="col">Group rank</th><th scope="col">Bounded idea</th><th scope="col">Critic</th><th scope="col">Skeptic</th><th scope="col">Judge</th><th scope="col">Evidence</th><th scope="col">30h feasibility</th></tr></thead>
      <tbody id="ideas-panel-votes"></tbody>
    </table></div>
    <h3>Argon panel (4 reviewers)</h3>
    <div class="ideas-vote-table"><table><caption>Argon panel ranking: the same rank-sum rule applied within the four Argon reviewers only (lowest sum of four unique ranks; ties use support count, then ID; no confidence weighting). The Astra group rank column is shown for comparison only and is never pooled.</caption>
      <thead><tr><th scope="col">Argon rank</th><th scope="col">Bounded idea</th><th scope="col">Coordinator</th><th scope="col">Critic</th><th scope="col">Skeptic</th><th scope="col">Judge</th><th scope="col">Evidence</th><th scope="col">30h feasibility</th><th scope="col">Astra group rank</th></tr></thead>
      <tbody id="ideas-panel-votes-argon"></tbody>
    </table></div>
    <h3>Fable panel (1 reviewer, solo)</h3>
    <div class="ideas-vote-table"><table><caption>Fable panel ranking: the same rank-sum rule applied within this panel only; with one reviewer the sum equals that reviewer's rank. The Astra group rank column is for comparison and is not pooled.</caption>
      <thead><tr><th scope="col">Fable rank</th><th scope="col">Bounded idea</th><th scope="col">Evaluator (final · initial)</th><th scope="col">Evidence</th><th scope="col">30h feasibility</th><th scope="col">Astra group rank</th></tr></thead>
      <tbody id="ideas-panel-votes-fable"></tbody>
    </table></div>
    <p><a href="../docs/fact-check/hackathon/FINAL_REPORT.md">Astra evidence, disagreements and recommendation</a> · <a href="../data/hackathon_review_votes.json">Astra ballots and method (JSON)</a> · <a href="../docs/fact-check/hackathon/argon/FINAL_REPORT.md">Argon 4-reviewer report and Astra comparison</a> · <a href="../data/hackathon_review_votes_argon.json">Argon ballots and method (JSON)</a> · <a href="../docs/fact-check/hackathon/fable/PANEL_REPORT.md">Fable panel report and comparison with Astra</a> · <a href="../data/hackathon_review_votes_fable.json">Fable ballot and method (JSON)</a></p>
  </section>

  <section id="ideas-sec-sim" class="ideas-section" data-scroll-reveal aria-label="Interactive Reviewer Preference Simulator">
    <div class="ideas-sec-head">
      <div>
        <h2 data-i18n="sec_sim_title">1. Interactive Reviewer Preference Simulator, Prize Presets &amp; Team Matchmaker</h2>
        <p data-i18n="sec_sim_sub">Tune preference weights, target prize category, and your team&apos;s skill mix to re-rank all 10 concepts in real time.</p>
      </div>
      <span class="ideas-pill violet">Shortcuts: <kbd>P</kbd> Preset &bull; <kbd>1</kbd>&ndash;<kbd>5</kbd> Track &bull; <kbd>J</kbd>/<kbd>K</kbd> Navigate</span>
    </div>

    <p>Optional preference index: median reviewer assessments (1–5 × 20), normalized by your weights. Student/design presets blend 15%/20% of those assessments; skill matching adds at most ±1.1 points. This index does not alter the group ranking above.</p>
    <div class="ideas-controls-grid">
      <div class="ideas-subbox">
        <div class="ideas-subbox-title"><span data-i18n="lbl_presets">Comparison preset</span></div>
        <div id="ideas-preset-chips" class="ideas-chip-row mb-3"></div>

        <div class="ideas-subbox-title"><span data-i18n="lbl_skills">Team skills (small preference adjustment)</span></div>
        <div id="ideas-skill-chips" class="ideas-chip-row mb-3"></div>

        <div class="ideas-subbox-title"><span data-i18n="lbl_tracks">Filter by broad public track</span></div>
        <div id="ideas-track-chips" class="ideas-chip-row"></div>
      </div>

      <div class="ideas-subbox">
        <div class="ideas-subbox-title"><span data-i18n="lbl_weights">Your comparison weights</span></div>
        <div class="ideas-sliders-list">
          <div class="ideas-slider-item">
            <label for="ideas-sl-knelpunt"><span>Problem fit</span><span id="ideas-val-knelpunt" class="mono">26%</span></label>
            <input id="ideas-sl-knelpunt" type="range" min="0" max="100" step="2" value="26" />
          </div>
          <div class="ideas-slider-item">
            <label for="ideas-sl-arch"><span>Technical clarity</span><span id="ideas-val-arch" class="mono">26%</span></label>
            <input id="ideas-sl-arch" type="range" min="0" max="100" step="2" value="26" />
          </div>
          <div class="ideas-slider-item">
            <label for="ideas-sl-impact"><span>Demonstration value</span><span id="ideas-val-impact" class="mono">26%</span></label>
            <input id="ideas-sl-impact" type="range" min="0" max="100" step="2" value="26" />
          </div>
          <div class="ideas-slider-item">
            <label for="ideas-sl-mvp"><span>Sprint: 30h Working MVP</span><span id="ideas-val-mvp" class="mono">14%</span></label>
            <input id="ideas-sl-mvp" type="range" min="0" max="100" step="2" value="14" />
          </div>
          <div class="ideas-slider-item">
            <label for="ideas-sl-blue"><span>Distinctiveness</span><span id="ideas-val-blue" class="mono">8%</span></label>
            <input id="ideas-sl-blue" type="range" min="0" max="100" step="2" value="8" />
          </div>
        </div>
      </div>
    </div>

    <div class="ideas-arena-grid">
      <div class="ideas-svg-frame">
        <div class="flex justify-between items-center mb-1 text-xs">
          <strong>Preference and 30-hour build feasibility</strong>
          <span style="opacity:0.72;">Separate rows · subjective assessment scale</span>
        </div>
        <svg id="ideas-quadrant-svg" viewBox="0 0 540 430" role="img" aria-label="Preference and 30-Hour Feasibility Comparison"></svg>
      </div>

      <div id="ideas-ranked-list" class="ideas-rank-list" aria-label="Live Ranked Hackathon Ideas"></div>
    </div>
  </section>

  <!-- =====================================================================
       SECTION 02: DEEP-DIVE BLUEPRINT INSPECTOR (ARCH / SPRINT / VIDEO / QA)
       ===================================================================== -->
  <section id="ideas-sec-blueprint" class="ideas-section" data-scroll-reveal aria-label="Deep-Dive Demo Blueprint Inspector">
    <div class="ideas-sec-head">
      <div>
        <h2 data-i18n="sec_blueprint_title">2. Deep-Dive Demo Blueprint: Architecture, 30h Sprint, Practice Pitch &amp; Questions</h2>
        <p data-i18n="sec_blueprint_sub">Select any concept in the quadrant plot or leaderboard to inspect its build plan, video script, and Q&amp;A defense.</p>
      </div>
      <span class="ideas-pill blue">Cycle Tab: <kbd>B</kbd></span>
    </div>

    <div id="ideas-blueprint-inspector"></div>
  </section>

  <!-- =====================================================================
       SECTION 03: OPTIONAL PREPARATION CHECKLIST
       ===================================================================== -->
  <section id="ideas-sec-checklist" class="ideas-section" data-scroll-reveal aria-label="Optional preparation checklist">
    <div class="ideas-sec-head">
      <div>
        <h2 data-i18n="sec_check_title">3. Optional preparation checklist</h2>
        <p data-i18n="sec_check_sub">Eight suggested preparation steps. Confirm eligibility, schedule and required submission format with the organizer.</p>
      </div>
      <span id="ideas-checklist-badge" class="ideas-pill emerald">0 / 8 self-checked</span>
    </div>

    <div id="ideas-checklist-grid" class="checklist-grid"></div>
  </section>

  <footer class="card mt-4 text-xs text-muted text-center" style="padding:16px 20px;">
    Part of the <strong>Netherlands &amp; Enexis Grid Congestion Atlas (v2.2)</strong> &bull;
    <a href="start.html">Starting Portal</a> &bull;
    <a href="powerup_drenthe.html">PowerUp Drenthe 5-Track Hub</a> &bull;
    <a href="../index.html">11-Tab Interactive Atlas</a> &bull;
    <a href="congestion_scale_dashboard.html">Cost &amp; Scale Bento</a> &bull;
    <a href="grid_congestion_nl.html">Congestion &amp; Top-5</a> &bull;
    <a href="energy_market_nl.html">NL Energy Market &amp; EDSN</a> &bull;
    <a href="grid_congestion_3d.html">3D Substation Twin</a> &bull;
    <a href="../data/powerup_winning_ideas.json">Download Hackathon Ideas JSON</a>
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

    html_out = base_dir / "pages" / "hackathon_winning_ideas.html"
    html_out.parent.mkdir(parents=True, exist_ok=True)
    html_out.write_text(readable_page(html_content, page_id="prep.ideas"), encoding="utf-8", newline="\n")
    print(f"Successfully generated {html_out} ({html_out.stat().st_size:,} bytes) & {json_out.name}")
    return html_out


if __name__ == "__main__":
    build_hackathon_ideas_page()
