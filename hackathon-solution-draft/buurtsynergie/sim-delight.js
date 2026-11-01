/* BuurtSynergie simulation delight layer. Presentation and interaction only: it reads the model's results through
   window.BuurtDemo and the DOM that app.js renders, and never changes a number, a check, an assumption or an export.
   Loads after app.js. Everything lives under the bs- prefix; each feature is wrapped so one failure never breaks the demo.
   The story of the page is one shared limit: the limit breathes while the group is over it, settles when the group fits,
   the moved load visibly slides to its new hours, and the cost split reads as two ways of sharing one charge. */
(function () {
  'use strict';
  const W = window, doc = document;
  const errors = [];
  W.BuurtSim = { errors };
  if (!W.Draft || !W.Draft.i18n || !W.BuurtDemo || !W.BuurtModel) return;
  const D = W.Draft, I = D.i18n, M = W.BuurtModel;
  const $ = id => doc.getElementById(id);
  const safe = (name, fn) => { try { return fn(); } catch (error) { errors.push(`${name}: ${error && error.message}`); return undefined; } };
  const mq = W.matchMedia ? W.matchMedia('(prefers-reduced-motion: reduce)') : null;
  const reduced = () => !!(mq && mq.matches);
  const rtl = I.dir === 'rtl';
  const NS = 'http://www.w3.org/2000/svg';
  const svgEl = (tag, attrs, cls) => {
    const el = doc.createElementNS(NS, tag);
    if (attrs) Object.keys(attrs).forEach(k => el.setAttribute(k, attrs[k]));
    if (cls) el.setAttribute('class', cls);
    return el;
  };
  const htmlEl = (tag, cls, html) => {
    const el = doc.createElement(tag);
    if (cls) el.className = cls;
    if (html !== undefined) el.innerHTML = html;
    return el;
  };
  const coColor = i => `var(--c${(i % 8) + 1})`;
  const CHECK = '<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle cx="10" cy="10" r="8.5" pathLength="1"/><path d="M6 10.5l2.8 2.8L14.2 7.4" pathLength="1"/></svg>';
  const state = () => { const demo = W.BuurtDemo; return demo && demo.result ? { r: demo.result, inp: demo.inputs } : null; };
  // app.js replaces whole containers on every render; the first child of a fresh container has no stamp yet.
  const fresh = el => { const c = el && el.firstElementChild; return !!c && !c.hasAttribute('data-bs'); };
  const stamp = el => { const c = el && el.firstElementChild; if (c) c.setAttribute('data-bs', '1'); };

  const S = {
    ready: false, within: null, kindSig: null, peakKey: null, hasRate: null, sigs: null, flexPrev: null, flexText: null, csvText: '',
    polys: [], limitY: null, rippleAt: 0, db: { e: [], p: [] }, ribbonKey: null, sealKey: null, celebrated: new Set(),
  };
  let obs = null;
  const watched = ['day-chart', 'metrics', 'split', 'companies', 'checks', 'context-chart', 'csv-status', 'flex-status', 'legend'];
  const observe = () => watched.forEach(id => { const el = $(id); if (el && obs) obs.observe(el, { childList: true }); });
  const mutate = fn => { if (obs) obs.disconnect(); try { fn(); } finally { observe(); } };

  /* ---------- Chart draw-on: lines draw themselves the first time the chart is seen, and again on a new scenario ---------- */
  const seen = new Map();
  const waiting = new Set();
  let chartIO = null;
  function playDraw(svg) {
    svg.classList.remove('bs-pre', 'bs-draw');
    if (reduced()) return;
    void svg.getBoundingClientRect();
    svg.classList.add('bs-draw');
    clearTimeout(svg._bsT);
    svg._bsT = setTimeout(() => svg.classList.remove('bs-draw'), 2300);
  }
  function requestDraw(svg) {
    if (reduced() || !chartIO) return;
    if (seen.get(svg)) playDraw(svg);
    else { svg.classList.add('bs-pre'); waiting.add(svg); }
  }
  function setupChartIO() {
    if (!W.IntersectionObserver) return;
    chartIO = new IntersectionObserver(entries => entries.forEach(e => {
      seen.set(e.target, e.isIntersecting);
      if (e.isIntersecting && waiting.has(e.target)) { waiting.delete(e.target); playDraw(e.target); }
    }), { threshold: 0.3 });
    ['day-chart', 'context-chart'].forEach(id => { if ($(id)) chartIO.observe($(id)); });
  }

  /* ---------- Hatched overload zone (a non-colour cue) lives in one hidden SVG shared by the page ---------- */
  function addDefs() {
    const holder = htmlEl('div', 'bs-defs', '<svg width="0" height="0" aria-hidden="true" focusable="false"><defs><pattern id="bs-hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" style="fill:var(--warn);fill-opacity:.14"/><line x1="0" y1="0" x2="0" y2="7" style="stroke:var(--warn);stroke-width:2.1;stroke-opacity:.62"/></pattern></defs></svg>');
    doc.body.appendChild(holder);
  }

  /* ---------- Geometry read back from the SVG that shared/chart.js drew ---------- */
  function geom(svg, r) {
    const grid = svg.querySelectorAll(':scope > line[stroke="var(--line)"]');
    const mk = svg.querySelector(':scope > circle');
    if (grid.length < 2 || !mk || !(r.peak > 0)) return null;
    const L = Number(grid[0].getAttribute('x1')), R = Number(grid[0].getAttribute('x2'));
    const y0 = Number(grid[0].getAttribute('y1')), yT = Number(grid[grid.length - 1].getAttribute('y1')), cy = Number(mk.getAttribute('cy'));
    return { L, R, y0, yT, mk, x: i => L + (R - L) * i / M.STEPS, y: v => y0 - (y0 - cy) * (v / r.peak) };
  }

  /* ---------- The day chart ---------- */
  function tagChart(svg, r) {
    const n = r.names.length;
    svg.querySelectorAll(':scope > path[fill="none"]').forEach((p, i) => {
      p.classList.add('bs-line');
      p.style.setProperty('--k', i);
      if (i === n) { p.classList.add('bs-before'); return; }
      p.setAttribute('pathLength', '1');
      if (i < n) { p.classList.add('bs-s'); p.dataset.i = String(i); } else p.classList.add('bs-group');
    });
    svg.querySelectorAll(':scope > polygon').forEach(p => p.classList.add('bs-excess'));
    const limit = svg.querySelector(':scope > line[stroke-dasharray="6 4"]');
    if (limit) limit.classList.add('bs-limit');
    svg.querySelectorAll(':scope > text').forEach(t => {
      const st = t.getAttribute('style') || '';
      if (st.indexOf('--warn') > -1) t.classList.add('bs-limit-label');
      if (st.indexOf('font-weight:700') > -1) t.classList.add('bs-mlabel');
    });
    return limit;
  }

  function buildFlex(r, geo, under, top, kindSame) {
    const f = r.flex;
    if (f.error || !(f.perStepKw > 0)) return null;
    const per = f.perStepKw, x = geo.x, y = geo.y;
    const inV = s => s >= f.from && s < f.to, inL = s => s >= f.target && s < f.target + f.length;
    const co = coColor(f.company);
    const gV = svgEl('g', { style: `--bs-co:${co}` }, 'bs-vac');
    D.areaPaths(r.group.map((v, s) => (inV(s) ? v + per : v)), r.group, x, y).forEach(points => gV.appendChild(svgEl('polygon', { points })));
    const gL = svgEl('g', { style: `--bs-co:${co}` }, 'bs-land');
    D.areaPaths(r.group, r.group.map((v, s) => (inL(s) ? v - per : v)), x, y).forEach(points => gL.appendChild(svgEl('polygon', { points })));
    under.appendChild(gV);
    under.appendChild(gL);
    const midV = x((f.from + f.to) / 2), midL = x(f.target + f.length / 2);
    const topV = y(Math.max(...r.group.slice(f.from, f.to)) + per), topL = y(Math.max(...r.group.slice(f.target, f.target + f.length)));
    const apex = Math.max(geo.yT + 8, Math.min(topV, topL) - 34);
    const g = svgEl('g', { style: `--bs-co:${co}` }, 'bs-arc');
    const arc = svgEl('path', { d: `M${midV.toFixed(1)},${(topV - 5).toFixed(1)}C${midV.toFixed(1)},${apex.toFixed(1)} ${midL.toFixed(1)},${apex.toFixed(1)} ${midL.toFixed(1)},${(topL - 9).toFixed(1)}`, pathLength: '1' }, 'bs-arc-line');
    const head = svgEl('path', { d: `M${(midL - 4.6).toFixed(1)},${(topL - 15.5).toFixed(1)}L${midL.toFixed(1)},${(topL - 9).toFixed(1)}L${(midL + 4.6).toFixed(1)},${(topL - 15.5).toFixed(1)}` }, 'bs-arc-head');
    g.appendChild(arc);
    g.appendChild(head);
    top.appendChild(g);
    const prev = S.flexPrev;
    if (kindSame && prev && prev.company === f.company && !reduced() && gV.animate) {
      const opts = { duration: 540, easing: 'cubic-bezier(.22,.8,.3,1)' };
      const dV = x(prev.from) - x(f.from), dL = x(prev.target) - x(f.target);
      if (Math.abs(dV) > 0.5) gV.animate([{ transform: `translate(${dV}px,0)`, opacity: 0.3 }, { transform: 'translate(0,0)', opacity: 1 }], opts);
      if (Math.abs(dL) > 0.5) {
        gL.animate([{ transform: `translate(${dL}px,0)`, opacity: 0.4 }, { transform: 'translate(0,0)', opacity: 1 }], opts);
        arc.classList.add('bs-arc-draw');
      } else if (Math.abs(prev.per - per) > 1e-9) gL.animate([{ opacity: 0.55 }, { opacity: 1 }], { duration: 240, easing: 'ease-out' });
    } else if (!reduced()) arc.classList.add('bs-arc-draw');
    return { company: f.company, from: f.from, to: f.to, target: f.target, per };
  }

  function sparks(card, mk) {
    if (reduced() || !mk) return;
    const cr = card.getBoundingClientRect(), mr = mk.getBoundingClientRect();
    const ox = mr.left + mr.width / 2 - cr.left, oy = mr.top + mr.height / 2 - cr.top;
    const host = htmlEl('div', 'bs-fx');
    host.setAttribute('aria-hidden', 'true');
    const colors = ['var(--ok)', 'var(--accent)', 'var(--c2)', 'var(--c5)'];
    for (let k = 0; k < 14; k++) {
      const a = -Math.PI / 2 + (k / 13 - 0.5) * Math.PI * 1.5, d = 34 + (k % 4) * 14, size = 4 + (k % 3);
      const dot = htmlEl('i');
      dot.style.cssText = `left:${ox.toFixed(1)}px;top:${oy.toFixed(1)}px;--dx:${(Math.cos(a) * d).toFixed(1)}px;--dy:${(Math.sin(a) * d).toFixed(1)}px;background:${colors[k % 4]};width:${size}px;height:${size}px;animation-delay:${(k % 5) * 30}ms`;
      host.appendChild(dot);
    }
    card.appendChild(host);
    setTimeout(() => host.remove(), 1400);
  }

  function ripple(top, mk, cls, base) {
    [0, 1].forEach(k => {
      const ring = svgEl('circle', { cx: mk.getAttribute('cx'), cy: mk.getAttribute('cy'), r: 4.5 }, `bs-ripple ${cls || ''}`);
      ring.style.animationDelay = `${(base || 0) + k * 190}ms`;
      top.appendChild(ring);
    });
  }

  function syncDay(ctx) {
    const svg = $('day-chart');
    if (!fresh(svg)) return;
    stamp(svg);
    const r = ctx.r, card = svg.closest('.card');
    const limitLine = tagChart(svg, r);
    const geo = geom(svg, r);
    const under = svgEl('g', null, 'bs-ov'), top = svgEl('g', null, 'bs-ov-top');
    under.setAttribute('aria-hidden', 'true');
    top.setAttribute('aria-hidden', 'true');
    let flexNow = null;
    if (geo) {
      flexNow = buildFlex(r, geo, under, top, !ctx.kindChanged);
      if (!ctx.initial && !ctx.kindChanged && ctx.flipped && ctx.within && !reduced() && S.polys.length && S.limitY !== null) {
        const melt = svgEl('g', null, 'bs-melt');
        S.polys.forEach(points => { const p = svgEl('polygon', { points }); p.style.transformOrigin = `0px ${S.limitY}px`; melt.appendChild(p); });
        under.appendChild(melt);
      }
      const key = `${r.kind}|${r.peakStep}`;
      if (!ctx.initial && !ctx.kindChanged && key !== S.peakKey && Date.now() - S.rippleAt > 500 && !reduced()) { ripple(top, geo.mk, '', 0); S.rippleAt = Date.now(); }
      S.peakKey = key;
    }
    const firstPath = svg.querySelector(':scope > path');
    if (firstPath) svg.insertBefore(under, firstPath); else svg.appendChild(under);
    svg.appendChild(top);
    S.flexPrev = flexNow ? { ...flexNow, kind: r.kind } : null;
    card.classList.toggle('is-fit', ctx.within);
    card.classList.toggle('is-over', !ctx.within);
    const chip = $('bs-chip');
    if (chip) chip.classList.toggle('on', ctx.within);
    if (ctx.flipped && ctx.within && !ctx.initial && !ctx.kindChanged && !S.celebrated.has(r.kind) && geo) { S.celebrated.add(r.kind); sparks(card, geo.mk); }
    S.polys = Array.from(svg.querySelectorAll(':scope > polygon.bs-excess')).map(p => p.getAttribute('points'));
    S.limitY = limitLine ? Number(limitLine.getAttribute('y1')) : null;
    if (ctx.initial || ctx.kindChanged) requestDraw(svg);
  }

  function syncContext(ctx) {
    const svg = $('context-chart');
    if (!fresh(svg)) return;
    stamp(svg);
    svg.querySelectorAll(':scope > path[fill="none"]').forEach(p => { p.setAttribute('pathLength', '1'); p.classList.add('bs-line'); });
    svg.querySelectorAll(':scope > text').forEach(t => { if ((t.getAttribute('style') || '').indexOf('font-weight:700') > -1) t.classList.add('bs-mlabel'); });
    const mk = svg.querySelector(':scope > circle');
    requestDraw(svg);
    // The ring follows the marker: after the line has drawn on when it is drawing, not at all while it waits to be seen.
    if (!ctx.initial && mk && !reduced() && !svg.classList.contains('bs-pre')) {
      const top = svgEl('g', null, 'bs-ov-top');
      top.setAttribute('aria-hidden', 'true');
      ripple(top, mk, 'bs-ripple-accent', svg.classList.contains('bs-draw') ? 1450 : 0);
      svg.appendChild(top);
    }
  }

  /* ---------- Metrics: a soft glow on the card where something changed ---------- */
  function syncMetrics(ctx) {
    const m = $('metrics');
    if (!fresh(m)) return;
    stamp(m);
    const r = ctx.r, cards = m.children;
    const sigs = [`${r.peak}|${r.peakStep}`, `${r.excessKwh}|${r.exceedanceHours}|${r.maxExcess}`, `${r.diversityOriginal}`, `${r.movedKwh}|${r.flex.perStepKw}|${r.flex.length}`];
    if (S.sigs && !ctx.initial) sigs.forEach((sig, i) => { if (S.sigs[i] !== sig && cards[i]) cards[i].classList.add('bs-changed'); });
    S.sigs = sigs;
  }

  /* ---------- Cost split: bars inside the share cells, and one ribbon that shows both rules sharing the same charge ---------- */
  const rb = { n: 0, cur: { e: [], p: [] }, raf: 0, root: null };
  function buildRibbon() {
    const anchor = $('cost-note');
    if (!anchor) return;
    const root = htmlEl('div', 'bs-split');
    root.setAttribute('aria-hidden', 'true');
    root.innerHTML = `<div class="bs-split-cap">${D.esc(I.t('bs.demo.th.shareEnergy'))}</div><div class="bs-bar" data-r="e"></div>` +
      '<div class="bs-mid"><svg class="bs-bands" viewBox="0 0 1000 60" preserveAspectRatio="none"></svg><div class="bs-seal"></div></div>' +
      `<div class="bs-bar" data-r="p"></div><div class="bs-split-cap">${D.esc(I.t('bs.demo.th.sharePeak'))}</div>`;
    anchor.insertAdjacentElement('afterend', root);
    rb.root = root;
  }
  function drawRibbon(cur) {
    const root = rb.root;
    if (!root) return;
    const pos = v => (rtl ? 1000 - v * 1000 : v * 1000);
    ['e', 'p'].forEach(key => {
      const segs = root.querySelectorAll(`.bs-bar[data-r="${key}"] i`);
      cur[key].forEach((v, i) => { if (segs[i]) segs[i].style.width = `${(v * 100).toFixed(3)}%`; });
    });
    const paths = root.querySelectorAll('.bs-bands path');
    let a = 0, b = 0;
    cur.e.forEach((ev, i) => {
      const pv = cur.p[i], ax0 = pos(a), ax1 = pos(a + ev), bx0 = pos(b), bx1 = pos(b + pv);
      if (paths[i]) paths[i].setAttribute('d', `M${ax0.toFixed(1)},0C${ax0.toFixed(1)},30 ${bx0.toFixed(1)},30 ${bx0.toFixed(1)},60L${bx1.toFixed(1)},60C${bx1.toFixed(1)},30 ${ax1.toFixed(1)},30 ${ax1.toFixed(1)},0Z`);
      a += ev; b += pv;
    });
  }
  function ribbonTo(e, p, instant) {
    const root = rb.root;
    if (!root) return;
    cancelAnimationFrame(rb.raf);
    if (rb.n !== e.length) {
      rb.n = e.length;
      ['e', 'p'].forEach(key => { root.querySelector(`.bs-bar[data-r="${key}"]`).innerHTML = e.map((_, i) => `<i data-bs-co="${i}" style="background:${coColor(i)}"></i>`).join(''); });
      root.querySelector('.bs-bands').innerHTML = e.map((_, i) => `<path data-bs-co="${i}" style="fill:${coColor(i)}"></path>`).join('');
      rb.cur = { e: e.slice(), p: p.slice() };
      drawRibbon(rb.cur);
      return;
    }
    if (instant || reduced()) { rb.cur = { e: e.slice(), p: p.slice() }; drawRibbon(rb.cur); return; }
    const from = { e: rb.cur.e.slice(), p: rb.cur.p.slice() }, t0 = performance.now();
    const step = now => {
      const t = Math.min(1, (now - t0) / 520), k = 1 - Math.pow(1 - t, 3);
      if (t >= 1) rb.cur = { e: e.slice(), p: p.slice() };
      else rb.cur = { e: e.map((v, i) => from.e[i] + (v - from.e[i]) * k), p: p.map((v, i) => from.p[i] + (v - from.p[i]) * k) };
      drawRibbon(rb.cur);
      if (t < 1) rb.raf = requestAnimationFrame(step);
    };
    rb.raf = requestAnimationFrame(step);
  }
  function syncSeal(ctx) {
    const seal = rb.root && rb.root.querySelector('.bs-seal');
    if (!seal) return;
    const r = ctx.r, A = r.allocation;
    const exact = !doc.querySelector('.reconciled:not(:empty)') && r.rate !== null && ['energy', 'peak'].every(k => A[k].cents.reduce((a, b) => a + b, 0) === r.totalCents);
    const key = exact ? `sealed|${r.totalCents}` : 'same';
    if (key === S.sealKey) return;
    const wasSame = S.sealKey === 'same' || S.sealKey === null;
    S.sealKey = key;
    seal.innerHTML = exact ? `${CHECK}<span>${D.esc(I.t('bs.sim.split.sealed', { total: I.money(r.totalCents) }))}</span>` : `<span>${D.esc(I.t('bs.sim.split.same'))}</span>`;
    seal.classList.toggle('sealed', exact);
    if (!ctx.initial && exact && wasSame) { seal.classList.remove('bs-stamp'); void seal.offsetWidth; seal.classList.add('bs-stamp'); }
  }
  function syncSplit(ctx) {
    const table = $('split');
    if (!fresh(table)) return;
    stamp(table);
    const r = ctx.r, E = r.allocation.energy.shares, P = r.allocation.peak.shares;
    const rows = table.querySelectorAll('tbody tr:not(.total)');
    const finals = [];
    // Bars are scaled to the largest share in each column, like data bars in a spreadsheet; the percentages stay exact text.
    const top = { e: Math.max(...E), p: Math.max(...P) };
    rows.forEach((tr, i) => {
      tr.dataset.bsCo = String(i);
      [[3, E, 'e'], [4, P, 'p']].forEach(([col, arr, key]) => {
        const td = tr.children[col];
        if (!td || td.classList.contains('share')) return;
        const bar = htmlEl('span', 'bs-db');
        bar.setAttribute('aria-hidden', 'true');
        bar.style.background = coColor(i);
        const prev = S.db[key][i];
        const scale = v => (top[key] > 0 ? v / top[key] : 0);
        bar.style.width = `${((prev !== undefined && !ctx.kindChanged ? prev : scale(arr[i])) * 100).toFixed(2)}%`;
        td.insertBefore(bar, td.firstChild);
        finals.push([bar, scale(arr[i])]);
        S.db[key][i] = scale(arr[i]);
      });
    });
    // Two frames: the first paints the old widths, the second sets the new ones, so the CSS transition runs without a forced layout.
    if (finals.length) requestAnimationFrame(() => requestAnimationFrame(() => finals.forEach(([bar, v]) => { bar.style.width = `${(v * 100).toFixed(2)}%`; })));
    S.db.e.length = S.db.p.length = rows.length;
    ribbonTo(E.slice(), P.slice(), ctx.initial || ctx.kindChanged);
    syncSeal(ctx);
    const hasRate = r.rate !== null;
    if (S.hasRate === false && hasRate && !ctx.initial && !reduced()) { table.classList.add('bs-unfold'); clearTimeout(table._bsT); table._bsT = setTimeout(() => table.classList.remove('bs-unfold'), 1100); }
    S.hasRate = hasRate;
  }

  /* ---------- Tables, legend and checks ---------- */
  function syncCompanies(ctx) {
    const table = $('companies');
    if (fresh(table)) {
      stamp(table);
      table.querySelectorAll('tbody tr').forEach((tr, i) => { tr.dataset.bsCo = String(i); tr.style.setProperty('--i', i); });
      if (ctx.kindChanged && !ctx.initial && !reduced()) { table.classList.add('bs-cascade'); clearTimeout(table._bsT); table._bsT = setTimeout(() => table.classList.remove('bs-cascade'), 1300); }
    }
    const legend = $('legend');
    if (fresh(legend)) {
      stamp(legend);
      Array.from(legend.children).slice(0, ctx.r.names.length).forEach((item, i) => { item.dataset.bsCo = String(i); if (!item.title) item.title = I.t('bs.sim.spot.hint'); });
    }
    const checks = $('checks');
    if (fresh(checks)) { stamp(checks); Array.from(checks.children).forEach((li, i) => li.style.setProperty('--i', i)); }
  }

  /* ---------- Linked spotlight: point at a company in the legend, a table or the ribbon and it lights up everywhere ---------- */
  let hovered = null, pinned = null;
  function applySpot() {
    const i = pinned !== null ? pinned : hovered, on = i !== null;
    const day = $('day-chart');
    if (day) {
      day.classList.toggle('bs-spot', on);
      day.querySelectorAll(':scope > path.bs-s').forEach(p => p.classList.toggle('bs-on', on && p.dataset.i === String(i)));
    }
    doc.querySelectorAll('[data-bs-co]').forEach(el => {
      const mine = on && el.dataset.bsCo === String(i);
      el.classList.toggle('bs-hot', mine);
      el.classList.toggle('bs-dim', on && !mine);
      if (el.tagName === 'BUTTON') el.setAttribute('aria-pressed', String(pinned !== null && el.dataset.bsCo === String(pinned)));
    });
  }
  function setupSpot() {
    const company = e => { const t = e.target && e.target.closest ? e.target.closest('[data-bs-co]') : null; return t ? Number(t.dataset.bsCo) : null; };
    doc.addEventListener('pointerover', e => { if (e.pointerType === 'touch') return; const v = company(e); if (v !== hovered) { hovered = v; applySpot(); } });
    doc.documentElement.addEventListener('mouseleave', () => { hovered = null; applySpot(); });
    // Legend buttons are real buttons: focus lights a company up, Enter or Space (a click) pins it.
    doc.addEventListener('focusin', e => { const t = e.target.closest ? e.target.closest('button[data-bs-co]') : null; if (t) { hovered = Number(t.dataset.bsCo); applySpot(); } });
    doc.addEventListener('focusout', e => { if (e.target.closest && e.target.closest('button[data-bs-co]')) { hovered = null; applySpot(); } });
    doc.addEventListener('click', e => {
      const v = company(e);
      if (v === null) { if (pinned !== null) { pinned = null; applySpot(); } return; }
      pinned = pinned === v ? null : v;
      hovered = v;
      applySpot();
    });
  }

  /* ---------- Sliders: a bubble that follows the thumb, and on the limit slider a tick at the group peak ---------- */
  const ranges = [];
  function wrapRange(input, withPeak) {
    if (!input || !input.parentNode) return;
    const wrap = htmlEl('span', 'bs-range');
    input.parentNode.insertBefore(wrap, input);
    wrap.appendChild(input);
    const bubble = htmlEl('span', 'bs-bubble', '<b></b><small></small>');
    bubble.setAttribute('aria-hidden', 'true');
    wrap.appendChild(bubble);
    let tick = null;
    if (withPeak) { wrap.classList.add('bs-has-peak'); tick = htmlEl('span', 'bs-tick'); tick.setAttribute('aria-hidden', 'true'); wrap.appendChild(tick); }
    const entry = { input, wrap, bubble, tick, out: $(`${input.id}-out`), held: false, timer: 0 };
    const show = () => { wrap.classList.add('bs-live'); clearTimeout(entry.timer); if (!entry.held) entry.timer = setTimeout(() => wrap.classList.remove('bs-live'), 1100); };
    const hold = () => { entry.held = true; show(); };
    const release = () => { entry.held = false; show(); };
    input.addEventListener('input', () => { updateRange(entry); show(); });
    input.addEventListener('pointerdown', hold);
    input.addEventListener('pointerup', release);
    input.addEventListener('pointercancel', release);
    input.addEventListener('focus', () => { if (input.matches(':focus-visible')) show(); });
    ranges.push(entry);
    updateRange(entry);
  }
  function updateRange(entry, ctx) {
    const input = entry.input, min = Number(input.min), max = Number(input.max);
    const pos = Math.min(1, Math.max(0, (Number(input.value) - min) / (max - min)));
    entry.wrap.style.setProperty('--bs-pos', pos.toFixed(4));
    entry.bubble.firstChild.textContent = entry.out ? entry.out.textContent : input.value;
    const st = ctx || (state() && { r: state().r });
    if (entry.tick && st) {
      const p = (st.r.peak - min) / (max - min);
      const inside = p >= 0 && p <= 1;
      entry.tick.hidden = !inside;
      if (inside) entry.tick.style.setProperty('--bs-peak', p.toFixed(4));
      entry.wrap.style.setProperty('--bs-peakpos', inside ? p.toFixed(4) : '0');
      const fit = Number(input.value) >= st.r.peak - 1e-9;
      entry.wrap.classList.toggle('bs-fit', fit);
      const tip = I.t('bs.sim.slider.peak', { kw: I.num(st.r.peak) });
      entry.bubble.lastChild.textContent = tip;
    }
  }

  /* ---------- Upload: a calm confirmation, or a friendly hint with a nudge towards the template ---------- */
  function syncCsv() {
    const el = $('csv-status');
    if (!el) return;
    const text = el.textContent;
    if (text === S.csvText) return;
    S.csvText = text;
    const hint = $('bs-csv-hint'), template = $('template'), scenario = $('scenario');
    el.classList.remove('bs-ok', 'bs-bad');
    if (hint) hint.hidden = true;
    if (!text) return;
    const lead = I.t('bs.demo.csv.notLoaded', { reason: '\u0001' }).split('\u0001')[0];
    const bad = text.indexOf(lead) === 0;
    void el.offsetWidth;
    el.classList.add(bad ? 'bs-bad' : 'bs-ok');
    if (bad) {
      if (hint) hint.hidden = false;
      if (template && !reduced()) { template.classList.remove('bs-nudge'); void template.offsetWidth; template.classList.add('bs-nudge'); clearTimeout(template._bsT); template._bsT = setTimeout(() => template.classList.remove('bs-nudge'), 2600); }
    } else if (scenario && !reduced()) {
      scenario.classList.remove('bs-glow'); void scenario.offsetWidth; scenario.classList.add('bs-glow');
      clearTimeout(scenario._bsT); scenario._bsT = setTimeout(() => scenario.classList.remove('bs-glow'), 1600);
    }
  }
  function buildCsvHint() {
    const status = $('csv-status');
    if (!status) return;
    const hint = htmlEl('p', 'bs-hint note');
    hint.id = 'bs-csv-hint';
    hint.hidden = true;
    hint.textContent = I.t('bs.sim.csv.hint');
    status.insertAdjacentElement('afterend', hint);
  }

  /* ---------- Flexible load status: the arrow slides in each time the sentence about the move changes ---------- */
  function syncFlex(ctx) {
    const status = $('flex-status');
    if (!status) return;
    status.classList.toggle('bs-flex-good', !ctx.r.flex.error && !!status.textContent);
    const text = status.textContent;
    if (text !== S.flexText) {
      S.flexText = text;
      if (!ctx.initial && !reduced()) { status.classList.remove('bs-swap'); void status.offsetWidth; status.classList.add('bs-swap'); }
    }
  }

  /* ---------- A small floating fit gauge: keeps the answer in view while you are on the controls far from the chart ---------- */
  let gauge = null, chartVisible = false, scrollTick = false;
  function buildGauge() {
    gauge = htmlEl('div', 'bs-gauge', '<span class="dot"></span><span class="txt"></span><span class="bar"><i class="a"></i><i class="b"></i><i class="lim"></i></span>');
    gauge.setAttribute('aria-hidden', 'true');
    doc.body.appendChild(gauge);
    const card = $('day-chart') && $('day-chart').closest('.card');
    if (card && W.IntersectionObserver) new IntersectionObserver(entries => { chartVisible = entries[0].isIntersecting; gaugeVisibility(); }, { threshold: 0.15 }).observe(card);
    W.addEventListener('scroll', () => { if (scrollTick) return; scrollTick = true; requestAnimationFrame(() => { scrollTick = false; gaugeVisibility(); }); }, { passive: true });
  }
  function gaugeVisibility() { if (gauge) gauge.classList.toggle('on', W.scrollY > 240 && !chartVisible); }
  function updateGauge(ctx) {
    if (!gauge) return;
    const r = ctx.r, scale = Math.max(r.peak, r.cap, 1) * 1.12;
    const within = ctx.within;
    gauge.classList.toggle('fit', within);
    gauge.querySelector('.txt').textContent = within
      ? I.t('bs.sim.bar.fit', { peak: I.num(r.peak), cap: I.num(r.cap, 0) })
      : I.t('bs.sim.bar.over', { peak: I.num(r.peak), cap: I.num(r.cap, 0), over: I.num(r.maxExcess) });
    const bar = gauge.querySelector('.bar');
    bar.style.setProperty('--a', `${(Math.min(r.peak, r.cap) / scale * 100).toFixed(2)}%`);
    bar.style.setProperty('--b', `${(Math.max(0, r.peak - r.cap) / scale * 100).toFixed(2)}%`);
    bar.style.setProperty('--lim', `${(r.cap / scale * 100).toFixed(2)}%`);
  }

  /* ---------- Page details: a heading mark, a time-of-day greeting, rising cards, ticking checks ---------- */
  // The calm "within the limit" chip in the chart card; the page's own note keeps the caveat about the assumed limit.
  function buildChip() {
    const card = $('day-chart') && $('day-chart').closest('.card');
    if (!card) return;
    const chip = htmlEl('div', 'bs-chip', `${CHECK}<span>${D.esc(I.t('bs.sim.fit.chip'))}</span>`);
    chip.id = 'bs-chip';
    card.appendChild(chip);
  }
  function buildMark() {
    const h1 = doc.querySelector('main h1');
    if (!h1) return;
    const bars = [[3, 11, 1], [13, 17, 2], [23, 13, 3], [33, 19, 4]].map(([x, h, c], i) => `<rect class="b" x="${x}" y="${30 - h}" width="7" height="${h}" rx="2" style="fill:var(--c${c});--i:${i}"/>`).join('');
    const mark = htmlEl('span', 'bs-mark', `<svg viewBox="0 0 44 32" aria-hidden="true" focusable="false"><line x1="0" x2="44" y1="7" y2="7" class="lim"/>${bars}</svg>`);
    mark.setAttribute('aria-hidden', 'true');
    h1.insertBefore(mark, h1.firstChild);
    h1.addEventListener('pointerenter', () => { if (reduced()) return; mark.classList.remove('play'); void mark.offsetWidth; mark.classList.add('play'); });
    if (!reduced()) mark.classList.add('play');
  }
  function helloText(h) {
    return h >= 5 && h < 12 ? I.t('bs.sim.hello.morning') : h >= 12 && h < 17 ? I.t('bs.sim.hello.afternoon') : h >= 17 && h < 22 ? I.t('bs.sim.hello.evening') : I.t('bs.sim.hello.night');
  }
  function buildHello() {
    const anchor = doc.querySelector('main .legend');
    if (!anchor) return;
    const h = new Date().getHours();
    const text = helloText(h);
    const night = !(h >= 6 && h < 19);
    const icon = night
      ? '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M10.6 2.3A6 6 0 1 0 13.7 10 5 5 0 0 1 10.6 2.3Z"/></svg>'
      : '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><circle cx="8" cy="8" r="3"/><path d="M8 1.5v2M8 12.5v2M1.5 8h2M12.5 8h2M3.4 3.4l1.4 1.4M11.2 11.2l1.4 1.4M3.4 12.6l1.4-1.4M11.2 4.8l1.4-1.4"/></svg>';
    anchor.insertAdjacentElement('afterend', htmlEl('p', 'bs-hello', `${icon}<span>${D.esc(text)}</span>`));
  }
  function setupRise() {
    if (reduced() || !W.IntersectionObserver) return;
    const targets = Array.from(doc.querySelectorAll('main.page > .card, main.page > .grid, main.page > #metrics, main.page > footer'));
    const io = new IntersectionObserver(entries => entries.forEach(e => {
      if (!e.isIntersecting) return;
      const el = e.target;
      io.unobserve(el);
      el.classList.add('bs-in');
      setTimeout(() => el.classList.remove('bs-rise', 'bs-in'), 900);
    }), { threshold: 0.06 });
    targets.forEach(el => { if (el.getBoundingClientRect().top > W.innerHeight - 30) { el.classList.add('bs-rise'); io.observe(el); } });
  }
  function setupChecksPlay() {
    const list = $('checks');
    if (!list || !W.IntersectionObserver || reduced()) return;
    const io = new IntersectionObserver(entries => {
      if (!entries[0].isIntersecting) return;
      io.disconnect();
      list.classList.add('bs-play');
      setTimeout(() => list.classList.remove('bs-play'), 2200);
    }, { threshold: 0.5 });
    io.observe(list);
  }

  /* ---------- One pass after every render ---------- */
  function sync(initial) {
    const s = state();
    if (!s) return;
    const r = s.r;
    const within = r.maxExcess <= 1e-9;
    const kindSig = `${r.kind}|${r.names.join('|')}`;
    if (!initial) {
      const dirty = ['day-chart', 'context-chart', 'metrics', 'split', 'companies', 'checks', 'legend'].some(id => fresh($(id)))
        || ($('csv-status') && $('csv-status').textContent !== S.csvText) || ($('flex-status') && $('flex-status').textContent !== S.flexText);
      if (!dirty) return;
    }
    const ctx = { s, r, initial: !!initial, within, flipped: S.within !== null && S.within !== within, kindChanged: S.kindSig !== null && S.kindSig !== kindSig };
    mutate(() => {
      safe('day', () => syncDay(ctx));
      safe('context', () => syncContext(ctx));
      safe('metrics', () => syncMetrics(ctx));
      safe('split', () => syncSplit(ctx));
      safe('tables', () => syncCompanies(ctx));
      safe('flex', () => syncFlex(ctx));
      safe('csv', syncCsv);
      safe('ranges', () => ranges.forEach(entry => updateRange(entry, ctx)));
      safe('gauge', () => updateGauge(ctx));
      safe('spot', applySpot);
    });
    S.within = within;
    S.kindSig = kindSig;
  }

  function init() {
    safe('defs', addDefs);
    safe('ribbon', buildRibbon);
    safe('chip', buildChip);
    safe('csv hint', buildCsvHint);
    safe('ranges', () => { wrapRange($('cap'), true); wrapRange($('fraction'), false); });
    safe('gauge', buildGauge);
    safe('mark', buildMark);
    safe('hello', buildHello);
    safe('spot', setupSpot);
    safe('chart io', setupChartIO);
    safe('rise', setupRise);
    safe('checks', setupChecksPlay);
    if (W.MutationObserver) obs = new MutationObserver(() => sync(false));
    sync(true);
    S.ready = true;
    W.BuurtSim.helloText = helloText;
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', () => safe('init', init)); else safe('init', init);
})();
