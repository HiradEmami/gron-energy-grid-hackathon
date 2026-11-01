"""
Shared Interactive JavaScript Engine (`SHARED_CONGESTION_SIM_JS`) for:
  1. Rendering localized Congestion Sectors, Regional Cards, Actors, International Benchmarks,
     12-Item NL Scorecard, 5 Innovations, and 28-Item Evidence Ledger.
  2. Simulator A — Live Multi-Criteria Decision Analysis (MCDA) Top-5 Portfolio Re-Ranker + SVG.
  3. Simulator B — Coincident GW & Avoided Macro-Economic Damage Waterfall Simulator + SVG.
"""

from __future__ import annotations

from link_policy import SOURCE_LINK_JS

SHARED_CONGESTION_SIM_JS = SOURCE_LINK_JS + r"""
  const cngSimState = {
    regionFilter: 'ALL',
    intlFit: 'ALL',
    nlVerdict: 'ALL',
    ledgerCat: 'ALL',
    ledgerQuery: '',
    mcdaPreset: 'balanced',
    weights: { cap: 30, spd: 25, cst: 20, fit: 15, eq: 10 },
    levers: { 'TOP-01': true, 'TOP-02': true, 'TOP-03': true, 'TOP-04': true, 'TOP-05': true },
    intensityPct: 80,
    horizon: '2028',
    simRegion: 'ALL'
  };

  const MCDA_PRESETS = Object.freeze({
    balanced:   { cap: 30, spd: 25, cst: 20, fit: 15, eq: 10, label: 'Balanced National Consensus' },
    housing:    { cap: 18, spd: 28, cst: 14, fit: 15, eq: 25, label: 'Housing & Social Equity Emergency' },
    speed:      { cap: 22, spd: 38, cst: 24, fit: 10, eq: 6,  label: 'Fastest Zero-CAPEX Relief' },
    industrial: { cap: 48, spd: 4,  cst: 4,  fit: 24, eq: 20, label: '2035 Heavy Industrial Baseload' }
  });

  // Illustrative regional scenario inputs: 14 GW baseline and €25 bn midpoint are authored assumptions, not a verified backlog or forecast.
  const REGION_SCALES = Object.freeze({
    'ALL':          { gwBase: 14.0, eurMid: 25.0, homesK: 180, enexisMw: 1252.6, label: 'All Netherlands (7 Operators)' },
    'REG-FGU':      { gwBase: 2.85, eurMid: 5.2,  homesK: 42,  enexisMw: 0,      label: 'FGU Crisis Pocket (FL/GD/UT)' },
    'REG-SOUTH':    { gwBase: 3.60, eurMid: 6.8,  homesK: 54,  enexisMw: 947.7,  label: 'South (Noord-Brabant & Limburg)' },
    'REG-RANDSTAD': { gwBase: 4.10, eurMid: 7.6,  homesK: 52,  enexisMw: 0,      label: 'Randstad (NH & ZH)' },
    'REG-NORTH':    { gwBase: 1.45, eurMid: 2.3,  homesK: 14,  enexisMw: 162.5,  label: 'North (GR, DR & FR)' },
    'REG-EAST':     { gwBase: 1.15, eurMid: 1.8,  homesK: 12,  enexisMw: 142.4,  label: 'East (Overijssel)' },
    'REG-DELTA':    { gwBase: 0.85, eurMid: 1.3,  homesK: 6,   enexisMw: 0,      label: 'Southwest (Zeeland)' }
  });

  // Illustrative horizon maturity multipliers per editorial Top-5 lever (e.g. TOP-05 copper buildout matures in 2030-2035)
  const LEVER_PHYSICS = Object.freeze({
    'TOP-01': { gwMax: 4.2, homesShare: 0.16, gvShare: 0.34, enexisShare: 0.24, mat: { '2026': 0.55, '2028': 0.92, '2030': 1.00, '2035': 1.00 }, col: '#2563eb' },
    'TOP-02': { gwMax: 2.4, homesShare: 0.54, gvShare: 0.08, enexisShare: 0.14, mat: { '2026': 0.50, '2028': 0.90, '2030': 1.00, '2035': 1.00 }, col: '#059669' },
    'TOP-03': { gwMax: 3.1, homesShare: 0.08, gvShare: 0.28, enexisShare: 0.26, mat: { '2026': 0.40, '2028': 0.82, '2030': 0.96, '2035': 1.00 }, col: '#d97706' },
    'TOP-04': { gwMax: 2.1, homesShare: 0.10, gvShare: 0.16, enexisShare: 0.18, mat: { '2026': 0.45, '2028': 0.88, '2030': 1.00, '2035': 1.00 }, col: '#7c3aed' },
    'TOP-05': { gwMax: 5.8, homesShare: 0.26, gvShare: 0.32, enexisShare: 0.48, mat: { '2026': 0.15, '2028': 0.38, '2030': 0.72, '2035': 1.00 }, col: '#dc2626' }
  });

  function pickCngLang(obj, baseKey, langMode) {
    if (langMode === 'nl' && obj[baseKey + '_nl']) return obj[baseKey + '_nl'];
    if (langMode === 'en' && obj[baseKey + '_en']) return obj[baseKey + '_en'];
    return obj[baseKey + '_ennl'] || obj[baseKey] || '';
  }

  function animateCongestionGridCascade(containerId, itemSelector = ':scope > .subcard, :scope > tr') {
    if (typeof canAnimate !== 'function' || !canAnimate() || typeof M === 'undefined') return;
    const root = document.getElementById(containerId);
    if (!root) return;
    const items = Array.from(root.querySelectorAll(itemSelector)).slice(0, 16);
    if (!items.length) return;
    M.animate(
      items,
      { opacity: [0.55, 1], y: [10, 0], scale: [0.985, 1] },
      { ...SPRING_DEFAULT, delay: M.stagger(0.028), scope: 'cng-cascade-' + containerId }
    );
  }

  function evalCongestionMcda(langMode, shouldAnimate = false) {
    const data = CONGESTION_DATA;
    if (!data || !Array.isArray(data.top_5_ranked_solutions)) return [];
    const w = cngSimState.weights;
    const wSum = Math.max(1, w.cap + w.spd + w.cst + w.fit + w.eq);
    const nCap = (w.cap / wSum) * 100;
    const nSpd = (w.spd / wSum) * 100;
    const nCst = (w.cst / wSum) * 100;
    const nFit = (w.fit / wSum) * 100;
    const nEq  = (w.eq  / wSum) * 100;

    ['cap', 'spd', 'cst', 'fit', 'eq'].forEach(k => {
      const lbl = document.getElementById('lbl-w-' + k);
      const inp = document.getElementById('mcda-w-' + k);
      if (lbl) lbl.textContent = Math.round((w[k] / wSum) * 100) + '%';
      if (inp && Number(inp.value) !== w[k]) inp.value = String(w[k]);
    });

    const ranked = data.top_5_ranked_solutions.map(item => {
      const s = item.scores;
      const pCap = (s.capacity_30 / 30.0) * nCap;
      const pSpd = (s.speed_25 / 25.0) * nSpd;
      const pCst = (s.cost_20 / 20.0) * nCst;
      const pFit = (s.nl_fit_15 / 15.0) * nFit;
      const pEq  = (s.equity_10 / 10.0) * nEq;
      const liveScore = pCap + pSpd + pCst + pFit + pEq;
      return {
        item,
        baseRank: item.rank,
        liveScore: Number(liveScore.toFixed(1)),
        parts: { pCap, pSpd, pCst, pFit, pEq }
      };
    }).sort((a, b) => (b.liveScore - a.liveScore) || (a.baseRank - b.baseRank));

    ranked.forEach((r, idx) => {
      r.liveRank = idx + 1;
      r.rankDelta = r.baseRank - r.liveRank;
    });

    const stEl = document.getElementById('cng-mcda-status');
    if (stEl) {
      const pInfo = MCDA_PRESETS[cngSimState.mcdaPreset];
      const pTitle = pInfo ? pInfo.label : 'Custom Weights';
      stEl.textContent = 'Editorial rubric: ' + pTitle + ' — #1 Leader: ' + ranked[0].item.id + ' (' + ranked[0].liveScore.toFixed(1) + '/100)';
    }

    ['balanced', 'housing', 'speed', 'industrial'].forEach(pk => {
      const b = document.getElementById('mcda-pre-' + pk);
      if (b) b.classList.toggle('active', cngSimState.mcdaPreset === pk);
    });

    const svg = document.getElementById('nl-top5-mcda-svg');
    if (svg) {
      const x0 = 198, barMax = 408;
      const rowsSvg = ranked.map((r, i) => {
        const y = 34 + i * 35;
        const sc = barMax / 100.0;
        const w1 = r.parts.pCap * sc;
        const w2 = r.parts.pSpd * sc;
        const w3 = r.parts.pCst * sc;
        const w4 = r.parts.pFit * sc;
        const w5 = r.parts.pEq * sc;
        const shortT = pickCngLang(r.item, 'title', langMode).slice(0, 27);
        const dTxt = r.rankDelta > 0 ? ('▲+' + r.rankDelta) : (r.rankDelta < 0 ? ('▼' + r.rankDelta) : '=');
        return (
          '<text x="8" y="' + (y + 14) + '" fill="var(--fg)" font-size="10.2" font-weight="700">#' + r.liveRank + ' ' + escapeHtml(r.item.id) + '</text>' +
          '<text x="68" y="' + (y + 14) + '" fill="var(--muted)" font-size="9.2">' + escapeHtml(shortT) + '…</text>' +
          '<rect x="' + x0 + '" y="' + y + '" width="' + barMax + '" height="19" rx="4" fill="var(--track)" />' +
          '<g class="mcda-bar-row" style="transform-origin:' + x0 + 'px ' + (y + 9.5) + 'px;">' +
            '<rect x="' + x0.toFixed(1) + '" y="' + y + '" width="' + w1.toFixed(1) + '" height="19" fill="#2563eb" />' +
            '<rect x="' + (x0 + w1).toFixed(1) + '" y="' + y + '" width="' + w2.toFixed(1) + '" height="19" fill="#059669" />' +
            '<rect x="' + (x0 + w1 + w2).toFixed(1) + '" y="' + y + '" width="' + w3.toFixed(1) + '" height="19" fill="#d97706" />' +
            '<rect x="' + (x0 + w1 + w2 + w3).toFixed(1) + '" y="' + y + '" width="' + w4.toFixed(1) + '" height="19" fill="#7c3aed" />' +
            '<rect x="' + (x0 + w1 + w2 + w3 + w4).toFixed(1) + '" y="' + y + '" width="' + w5.toFixed(1) + '" height="19" fill="#dc2626" />' +
          '</g>' +
          '<text x="' + (x0 + w1 + w2 + w3 + w4 + w5 + 6).toFixed(1) + '" y="' + (y + 13.5) + '" fill="var(--fg)" font-size="10" font-weight="700">' + r.liveScore.toFixed(1) + ' (' + dTxt + ')</text>'
        );
      }).join('');
      svg.innerHTML =
        '<text x="8" y="18" fill="var(--muted)" font-size="9.2" font-weight="700">EDITORIAL WEIGHTED SCORE (/100): BLUE=CAPACITY • GREEN=SPEED • AMBER=COST • PURPLE=NL FIT • RED=EQUITY</text>' +
        rowsSvg;
      if (shouldAnimate && typeof canAnimate === 'function' && canAnimate() && typeof M !== 'undefined') {
        const barRows = Array.from(svg.querySelectorAll('.mcda-bar-row'));
        if (barRows.length) {
          M.animate(barRows, { opacity: [0.6, 1], scaleX: [0.72, 1] }, { ...SPRING_SNAPPY, delay: M.stagger(0.03), scope: 'mcda-bars' });
        }
      }
    }

    const cardsEl = document.getElementById('cng-top5-cards-grid');
    if (cardsEl) {
      cardsEl.innerHTML = ranked.map(r => {
        const it = r.item;
        const deltaBadge = r.rankDelta > 0
          ? '<span class="badge badge-emerald">▲ +' + r.rankDelta + ' vs Baseline #' + r.baseRank + '</span>'
          : (r.rankDelta < 0
            ? '<span class="badge badge-amber">▼ ' + r.rankDelta + ' vs Baseline #' + r.baseRank + '</span>'
            : '<span class="badge">Baseline #' + r.baseRank + '</span>');
        const accentCol = r.liveRank === 1 ? 'var(--emerald)' : 'var(--blue)';
        return (
          '<div class="subcard card-interactive" style="background:var(--card); border-left:3px solid ' + accentCol + ';" data-spotlight>' +
            '<div class="flex flex-wrap items-center justify-between gap-1 mb-1">' +
              '<span class="badge badge-blue">Rank #' + r.liveRank + ' &bull; ' + r.liveScore.toFixed(1) + ' / 100</span>' +
              deltaBadge +
            '</div>' +
            '<div class="score-meter-track" aria-hidden="true"><div class="score-meter-fill" style="width:' + Math.min(100, Math.max(8, r.liveScore)).toFixed(1) + '%;"></div></div>' +
            '<div class="font-bold text-sm mb-1">' + escapeHtml(pickCngLang(it, 'title', langMode)) + '</div>' +
            '<div class="text-xs text-muted mb-1"><strong>Pool:</strong> ' + escapeHtml(it.origin_pool) + '</div>' +
            '<p class="text-xs mb-1">' + escapeHtml(pickCngLang(it, 'why_ranked', langMode)) + '</p>' +
            '<div class="text-xs text-muted"><strong>NL Rollout:</strong> ' + escapeHtml(pickCngLang(it, 'nl_rollout_path', langMode)) + '</div>' +
          '</div>'
        );
      }).join('');
      if (shouldAnimate) animateCongestionGridCascade('cng-top5-cards-grid');
    }
    return ranked;
  }

  function evalCongestionReliefSim(animate = false) {
    const reg = REGION_SCALES[cngSimState.simRegion] || REGION_SCALES.ALL;
    const hz = cngSimState.horizon || '2028';
    const inten = Math.max(0.25, Math.min(1.0, (Number(cngSimState.intensityPct) || 80) / 100.0));
    const scaleFactor = reg.gwBase / REGION_SCALES.ALL.gwBase;

    const lblInt = document.getElementById('lbl-cng-intensity');
    if (lblInt) lblInt.textContent = Math.round(inten * 100) + '%';

    let rawGwSum = 0;
    let homesFrac = 0;
    let gvFrac = 0;
    let enexisFrac = 0;
    let activeCount = 0;
    const contribs = [];

    Object.keys(LEVER_PHYSICS).forEach(id => {
      const on = Boolean(cngSimState.levers[id]);
      const btn = document.getElementById('clev-' + id);
      if (btn) {
        btn.classList.toggle('active', on);
        btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      }
      if (!on) return;
      activeCount++;
      const p = LEVER_PHYSICS[id];
      const m = p.mat[hz] || 0.8;
      const g = p.gwMax * scaleFactor * m * inten;
      rawGwSum += g;
      homesFrac += p.homesShare * m * inten;
      gvFrac += p.gvShare * m * inten;
      enexisFrac += p.enexisShare * m * inten;
      contribs.push({ id, gw: g, col: p.col });
    });

    // Apply an illustrative 0.78 overlap discount; no empirical calibration is claimed.
    const overlapDiscount = activeCount > 1 ? 0.78 : 1.0;
    const netGw = Math.min(reg.gwBase * 0.96, rawGwSum * overlapDiscount);
    const reliefRatio = reg.gwBase > 0 ? Math.min(0.96, netGw / reg.gwBase) : 0;
    const avoidedEurMid = reg.eurMid * reliefRatio * 0.86;
    const homesClearedK = Math.round(reg.homesK * Math.min(0.96, homesFrac * 0.85));
    const gvClearedPct = Math.round(Math.min(95, gvFrac * 82));
    // Illustrative scenario caps 0.52/0.95; equivalent-hour analysis does not establish a physical ceiling.
    const copperCap = cngSimState.levers['TOP-05'] ? 0.95 : 0.52;
    const enexisClosedPct = Math.round(Math.min(copperCap, enexisFrac * 0.78) * 100);
    const enexisBaseMw = reg.enexisMw > 0 ? reg.enexisMw : 1252.6;
    const enexisSavedMw = enexisBaseMw * (enexisClosedPct / 100.0);

    const elGw = document.getElementById('cng-kpi-gw');
    const elGwSub = document.getElementById('cng-kpi-gw-sub');
    const elEur = document.getElementById('cng-kpi-eur');
    const elEurSub = document.getElementById('cng-kpi-eur-sub');
    const elHm = document.getElementById('cng-kpi-homes');
    const elHmSub = document.getElementById('cng-kpi-homes-sub');
    const elEnx = document.getElementById('cng-kpi-enexis');
    const elEnxSub = document.getElementById('cng-kpi-enexis-sub');

    const fmtGw = v => '+' + v.toFixed(2) + ' GW';
    const fmtEur = v => '\u20ac' + v.toFixed(1) + 'B / yr';
    if (elGw) {
      if (animate && typeof animateCounter === 'function' && canAnimate()) animateCounter(elGw, netGw, fmtGw);
      else elGw.textContent = fmtGw(netGw);
    }
    if (elGwSub) elGwSub.textContent = 'Scenario residual: ' + Math.max(0, reg.gwBase - netGw).toFixed(2) + ' GW (of ' + reg.gwBase.toFixed(2) + ' GW)';
    if (elEur) {
      if (animate && typeof animateCounter === 'function' && canAnimate()) animateCounter(elEur, avoidedEurMid, fmtEur);
      else elEur.textContent = fmtEur(avoidedEurMid);
    }
    if (elEurSub) elEurSub.textContent = 'Range: \u20ac' + (avoidedEurMid * 0.45).toFixed(1) + 'B \u2013 \u20ac' + (avoidedEurMid * 1.55).toFixed(1) + 'B / yr (' + hz + ')';
    if (elHm) {
      const fmtHm = v => Math.round(v) + 'k homes';
      if (animate && typeof animateCounter === 'function' && canAnimate()) animateCounter(elHm, homesClearedK, fmtHm);
      else elHm.textContent = fmtHm(homesClearedK);
    }
    if (elHmSub) elHmSub.textContent = Math.round((homesClearedK / Math.max(1, reg.homesK)) * 100) + '% scenario homes + ' + gvClearedPct + '% scenario GV share';
    if (elEnx) {
      const fmtEnx = v => Math.round(v) + '% closed';
      if (animate && typeof animateCounter === 'function' && canAnimate()) animateCounter(elEnx, enexisClosedPct, fmtEnx);
      else elEnx.textContent = fmtEnx(enexisClosedPct);
    }
    if (elEnxSub) {
      elEnxSub.textContent = reg.enexisMw > 0
        ? (enexisSavedMw.toFixed(0) + ' MW of ' + reg.enexisMw.toFixed(1) + ' MW scenario relief')
        : (cngSimState.levers['TOP-05'] ? 'Illustrative buildout scenario' : 'Scenario assumption: 52% cap without #5; not a physical limit');
    }

    const wfSvg = document.getElementById('cng-relief-waterfall-svg');
    if (wfSvg) {
      const xStart = 44, maxW = 510;
      const pxPerGw = maxW / Math.max(0.5, reg.gwBase);
      const baseW = reg.gwBase * pxPerGw;
      const unlockW = netGw * pxPerGw;
      const residW = Math.max(0, baseW - unlockW);
      let curX = xStart + baseW;
      const segs = contribs.map(c => {
        const wSeg = c.gw * overlapDiscount * pxPerGw;
        curX -= wSeg;
        return '<rect x="' + Math.max(xStart, curX).toFixed(1) + '" y="74" width="' + wSeg.toFixed(1) + '" height="28" rx="3" fill="' + c.col + '"><title>' + c.id + ': -' + (c.gw * overlapDiscount).toFixed(2) + ' GW</title></rect>';
      }).join('');

      wfSvg.innerHTML =
        '<text x="12" y="20" fill="var(--fg)" font-size="10.2" font-weight="700">ILLUSTRATIVE SCENARIO WATERFALL — ' + escapeHtml(reg.label.toUpperCase()) + ' (' + hz + ')</text>' +
        '<text x="12" y="53" fill="var(--muted)" font-size="9.5" font-weight="600">Unmitigated</text>' +
        '<rect x="' + xStart + '" y="38" width="' + baseW.toFixed(1) + '" height="24" rx="4" fill="#dc2626" opacity="0.86" />' +
        '<text x="' + (xStart + baseW + 8).toFixed(1) + '" y="54" fill="var(--red-text)" font-size="10" font-weight="700">' + reg.gwBase.toFixed(2) + ' GW (\u20ac' + reg.eurMid.toFixed(1) + 'B/yr mid)</text>' +
        '<text x="12" y="92" fill="var(--muted)" font-size="9.5" font-weight="600">Top-5 Relief</text>' +
        segs +
        '<text x="' + (xStart + baseW + 8).toFixed(1) + '" y="92" fill="var(--emerald-text)" font-size="10" font-weight="700">-' + netGw.toFixed(2) + ' GW unlocked</text>' +
        '<text x="12" y="132" fill="var(--muted)" font-size="9.5" font-weight="600">Residual Gap</text>' +
        '<rect x="' + xStart + '" y="116" width="' + Math.max(3, residW).toFixed(1) + '" height="24" rx="4" fill="#d97706" />' +
        '<text x="' + (xStart + residW + 8).toFixed(1) + '" y="132" fill="var(--fg)" font-size="10" font-weight="700">' + Math.max(0, reg.gwBase - netGw).toFixed(2) + ' GW remaining (' + Math.round((1 - reliefRatio) * 100) + '%)</text>' +
        '<text x="12" y="168" fill="var(--muted)" font-size="9">Legend: #1 Blue (Queue/ATR85) • #2 Green (§14a/DOE) • #3 Amber (GTO/Boosters) • #4 Purple (DistFlow/DTR) • #5 Red (ToU/20kV/Hybrid)</text>';
      if (animate && typeof canAnimate === 'function' && canAnimate() && typeof M !== 'undefined') {
        const wfRects = Array.from(wfSvg.querySelectorAll('rect'));
        if (wfRects.length) {
          M.animate(wfRects, { opacity: [0.55, 1] }, { duration: 0.24, type: 'tween', delay: M.stagger(0.025), scope: 'wf-svg' });
        }
      }
    }

    return {
      evidenceStatus: 'illustrative_uncalibrated_scenario',
      assumptions: '14 GW baseline, regional shares, relief factors, overlap discount and 52% cap are authored inputs, not measured physical bounds.',
      horizon: hz,
      region: cngSimState.simRegion,
      netUnlockedGw: Number(netGw.toFixed(2)),
      residualGw: Number(Math.max(0, reg.gwBase - netGw).toFixed(2)),
      avoidedMacroDamageEurBn: Number(avoidedEurMid.toFixed(2)),
      homesUnlockedK: homesClearedK,
      enexisDeficitClosedPct: enexisClosedPct
    };
  }

  function renderCongestionCardsAndLedger(langMode) {
    const data = CONGESTION_DATA;
    if (!data) return;
    const isNl = langMode === 'nl';

    // 1. Sectors
    const secGrid = document.getElementById('cng-sectors-grid');
    if (secGrid) {
      secGrid.innerHTML = data.affected_sectors.map(s => {
        const bCls = s.severity === 'CRITICAL' ? 'badge-red' : (s.severity === 'HIGH' ? 'badge-amber' : 'badge-blue');
        return (
          '<div class="subcard" data-spotlight>' +
            '<div class="flex items-center justify-between gap-1 mb-1">' +
              '<span class="badge ' + bCls + '">' + escapeHtml(s.severity) + '</span>' +
              '<span class="mono text-xs text-muted">' + escapeHtml(s.kpi) + '</span>' +
            '</div>' +
            '<div class="font-bold text-sm mb-1">' + escapeHtml(pickCngLang(s, 'title', langMode)) + '</div>' +
            '<p class="text-xs text-muted">' + escapeHtml(pickCngLang(s, 'body', langMode)) + '</p>' +
          '</div>'
        );
      }).join('');
    }

    // 2. Regions
    ['ALL', 'REG-FGU', 'REG-SOUTH', 'REG-RANDSTAD', 'REG-NORTH', 'REG-EAST', 'REG-DELTA'].forEach(rk => {
      const btn = document.getElementById('creg-' + rk);
      if (btn) btn.classList.toggle('active', cngSimState.regionFilter === rk);
    });
    document.querySelectorAll('#nl-regional-congestion-svg .cng-prov-path').forEach(p => {
      const rid = p.getAttribute('data-region-id');
      p.style.strokeWidth = (cngSimState.regionFilter !== 'ALL' && rid === cngSimState.regionFilter) ? '2.4' : '1.2';
      p.style.fillOpacity = (cngSimState.regionFilter === 'ALL' || rid === cngSimState.regionFilter) ? '0.42' : '0.14';
    });
    const regGrid = document.getElementById('cng-regions-grid');
    if (regGrid) {
      const regs = data.regional_damage_profiles.filter(r => cngSimState.regionFilter === 'ALL' || r.id === cngSimState.regionFilter);
      regGrid.innerHTML = regs.map(r => (
        '<div class="subcard" data-spotlight>' +
          '<div class="flex items-center justify-between gap-1 mb-1">' +
            '<span class="badge badge-blue mono">' + escapeHtml(r.id) + '</span>' +
            '<span class="text-xs font-semibold text-red">' + escapeHtml(r.pc6_lock_summary) + '</span>' +
          '</div>' +
          '<div class="font-bold text-sm">' + escapeHtml(r.region) + '</div>' +
          '<div class="text-xs font-semibold mt-1 mb-1" style="color:var(--blue-text);">' + escapeHtml(r.headline_metric) + ' &bull; ' + escapeHtml(r.operators) + '</div>' +
          '<p class="text-xs text-muted">' + escapeHtml(pickCngLang(r, 'damage_drivers', langMode)) + '</p>' +
        '</div>'
      )).join('');
    }

    // 3. Actors
    const actGrid = document.getElementById('cng-actors-grid');
    if (actGrid) {
      actGrid.innerHTML = data.actor_levers.map(a => (
        '<div class="subcard" data-spotlight>' +
          '<div class="flex items-center justify-between gap-1 mb-1">' +
            '<strong class="text-sm">' + escapeHtml(pickCngLang(a, 'actor', langMode)) + '</strong>' +
            '<span class="badge mono">' + escapeHtml(a.horizon) + '</span>' +
          '</div>' +
          '<div class="text-xs mb-1"><strong>Levers:</strong> ' + escapeHtml(pickCngLang(a, 'primary_levers', langMode)) + '</div>' +
          '<div class="text-xs text-muted"><strong>Limit:</strong> ' + escapeHtml(pickCngLang(a, 'structural_limit', langMode)) + '</div>' +
        '</div>'
      )).join('');
    }

    // 4. International Benchmarks (Pro vs Con for NL)
    ['ALL', 'HIGH', 'OTHER'].forEach(fk => {
      const b = document.getElementById('cfit-' + fk);
      if (b) b.classList.toggle('active', cngSimState.intlFit === fk);
    });
    const intlGrid = document.getElementById('cng-intl-grid');
    if (intlGrid) {
      const items = data.international_benchmarks.filter(b => {
        if (cngSimState.intlFit === 'HIGH') return b.fit_tier === 'HIGH FIT';
        if (cngSimState.intlFit === 'OTHER') return b.fit_tier !== 'HIGH FIT';
        return true;
      });
      intlGrid.innerHTML = items.map(b => {
        const fCls = b.fit_tier === 'HIGH FIT' ? 'badge-emerald' : 'badge-amber';
        return (
          '<div class="subcard card-interactive" data-spotlight>' +
            '<div class="flex items-center justify-between gap-1 mb-1">' +
              '<strong>' + escapeHtml(b.country) + '</strong>' +
              '<span class="badge ' + fCls + '">' + 'Editorial: ' + escapeHtml(b.fit_tier) + '</span>' +
            '</div>' +
            '<div class="text-xs font-bold mb-2" style="color:var(--blue-text);">' + escapeHtml(pickCngLang(b, 'model', langMode)) + '</div>' +
            '<div class="pro-con-grid">' +
              '<div class="pro-con-box is-pro"><div class="font-bold mb-1" style="color:var(--emerald-text); display:flex; align-items:center; gap:4px;"><svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.8" stroke-linecap="round" stroke-linejoin="round"/></svg><span>' + (isNl ? 'Waarom Het Werkt in NL' : 'Why It Works in NL') + '</span></div>' + escapeHtml(pickCngLang(b, 'pro_nl', langMode)) + '</div>' +
              '<div class="pro-con-box is-con"><div class="font-bold mb-1" style="color:var(--red-text); display:flex; align-items:center; gap:4px;"><svg width="12" height="12" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="8" cy="8" r="6"/><path d="M8 5v3.5M8 11h.01" stroke-linecap="round"/></svg><span>' + (isNl ? 'Waarom Het Kan Botsen' : 'Why It Might Struggle') + '</span></div>' + escapeHtml(pickCngLang(b, 'con_nl', langMode)) + '</div>' +
            '</div>' +
            '<div class="flex items-center justify-between gap-1 pt-1 mt-1" style="border-top:1px solid var(--border); font-size:11.5px;">' +
              '<span><strong>Verdict:</strong> ' + escapeHtml(pickCngLang(b, 'verdict', langMode)) + '</span>' +
              sourceLink(b.url, 'Source') +
            '</div>' +
          '</div>'
        );
      }).join('');
    }

    // 5. NL 12-Item Scorecard
    ['ALL', 'PROMISING', 'CONDITIONAL', 'CONCERNS'].forEach(vk => {
      const b = document.getElementById('cverd-' + vk);
      if (b) b.classList.toggle('active', cngSimState.nlVerdict === vk);
    });
    const nlGrid = document.getElementById('cng-nltried-grid');
    if (nlGrid) {
      const list = data.nl_tried_scorecard.filter(n => cngSimState.nlVerdict === 'ALL' || n.verdict === cngSimState.nlVerdict);
      nlGrid.innerHTML = list.map(n => {
        const vCls = n.verdict === 'PROMISING' ? 'badge-emerald' : (n.verdict === 'CONDITIONAL' ? 'badge-amber' : 'badge-red');
        return (
          '<div class="subcard" data-spotlight>' +
            '<div class="flex items-center justify-between gap-1 mb-1">' +
              '<span class="badge ' + vCls + '">' + 'Editorial: ' + escapeHtml(n.verdict) + '</span>' +
              '<span class="mono text-xs text-muted">' + escapeHtml(n.scale_kpi) + '</span>' +
            '</div>' +
            '<div class="font-bold text-sm mb-1">' + escapeHtml(pickCngLang(n, 'title', langMode)) + '</div>' +
            '<p class="text-xs mb-1">' + escapeHtml(pickCngLang(n, 'what_happened', langMode)) + '</p>' +
            '<div class="text-xs text-muted mb-1"><strong>Lesson:</strong> ' + escapeHtml(pickCngLang(n, 'lesson', langMode)) + '</div>' +
            sourceLink(n.url, 'Verify primary source', 'class="text-xs"') +
          '</div>'
        );
      }).join('');
    }

    // 6. 5 Frontier Innovations
    const innGrid = document.getElementById('cng-innov-grid');
    if (innGrid) {
      innGrid.innerHTML = data.innovative_solutions.map(inn => (
        '<div class="subcard" data-spotlight>' +
          '<div class="flex items-center justify-between gap-1 mb-1">' +
            '<span class="badge badge-blue mono">' + escapeHtml(inn.id + ' • ' + inn.badge) + '</span>' +
            '<span class="badge badge-emerald">' + escapeHtml(inn.impact_kpi) + '</span>' +
          '</div>' +
          '<div class="font-bold text-sm mb-1">' + escapeHtml(pickCngLang(inn, 'title', langMode)) + '</div>' +
          '<p class="text-xs mb-1"><strong>Mechanism:</strong> ' + escapeHtml(pickCngLang(inn, 'mechanism', langMode)) + '</p>' +
          '<p class="text-xs text-muted"><strong>Adversarial Safeguard:</strong> ' + escapeHtml(pickCngLang(inn, 'risk_mitigation', langMode)) + '</p>' +
        '</div>'
      )).join('');
    }

    // 7. Simulators A & B
    evalCongestionMcda(langMode);
    evalCongestionReliefSim(false);

    // 8. 28-Entry Evidence Ledger
    document.querySelectorAll('[data-action="set-cng-ledger-cat"]').forEach(btn => {
      btn.classList.toggle('active', btn.getAttribute('data-cat') === cngSimState.ledgerCat);
    });
    const rawQ = (cngSimState.ledgerQuery || '').trim();
    const q = rawQ.toLowerCase();
    const filteredLedger = data.evidence_ledger.map((e, idx) => ({ e, idx })).filter(({ e }) => {
      if (cngSimState.ledgerCat !== 'ALL' && e.category !== cngSimState.ledgerCat) return false;
      if (!q) return true;
      return (e.id + ' ' + e.category + ' ' + e.metric + ' ' + e.claim + ' ' + e.claim_nl + ' ' + e.source_title).toLowerCase().includes(q);
    });

    const cntEl = document.getElementById('cng-ledger-count');
    if (cntEl) {
      cntEl.textContent = isNl
        ? ('Toont ' + filteredLedger.length + ' van ' + data.evidence_ledger.length + ' beoordeelde claims met beperkingen')
        : ('Showing ' + filteredLedger.length + ' of ' + data.evidence_ledger.length + ' evidence-qualified records');
    }
    const tpCng = document.getElementById('tabpill-congestion');
    if (tpCng) tpCng.textContent = String(filteredLedger.length);

    if (typeof renderEmptyStateCard === 'function') {
      renderEmptyStateCard('cng-ledger-empty', filteredLedger.length, rawQ || cngSimState.ledgerCat, 'evidence records');
    }

    const tbody = document.getElementById('cng-ledger-tbody');
    if (tbody) {
      tbody.innerHTML = filteredLedger.map(({ e, idx }, pos) => (
        '<tr id="cng-ev-row-' + idx + '" data-ev-idx="' + idx + '" data-roving-item class="clickable-row" tabindex="' + (pos === 0 ? '0' : '-1') + '">' +
          '<td>' +
            '<div class="flex items-center justify-between gap-1">' +
              '<strong class="mono">' + escapeHtml(e.id) + '</strong>' +
              '<button type="button" class="copy-chip" data-copy-kind="congestion" data-copy-key="' + idx + '" title="Click: Citation • Shift+Click: Markdown • Alt+Click: JSON">Copy</button>' +
            '</div>' +
            '<div class="mt-1"><span class="badge">' + escapeHtml(e.category) + '</span> <span class="text-xs text-muted">' + escapeHtml(e.date) + '</span></div>' +
          '</td>' +
          '<td class="font-semibold">' + escapeHtml(e.metric) + '</td>' +
          '<td>' + escapeHtml(isNl ? e.claim_nl : e.claim) + '<div class="text-xs text-muted mt-1"><strong>' + escapeHtml(e.evidence_status || 'unreviewed') + '</strong>: ' + escapeHtml(e.evidence_note || '') + '</div></td>' +
          '<td>' + sourceLink(e.url, escapeHtml(e.source_title), '', escapeHtml(e.source_title)) + '</td>' +
        '</tr>'
      )).join('');
    }
  }
"""
