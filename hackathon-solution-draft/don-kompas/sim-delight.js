/* DON-Kompas simulation delight layer: behaviour. Loads after app.js (and after delight.js) and only decorates what they
   render. Nothing here computes a result: the compass, ladder, chips and notes all read window.DonDemo.result (the model's
   own output) and the DOM that app.js wrote. Motion is an overlay or an animation of a copy; the numbers in the DOM are
   never tweened. Each feature is wrapped, so one failing feature can never break the simulation. */
(function () {
  'use strict';
  const D = window.Draft, I = D && D.i18n, demo = window.DonDemo;
  if (!I || !demo || !window.DonModel || !document.getElementById('selected')) return;
  const $ = id => document.getElementById(id);
  const RTL = I.dir === 'rtl';
  const motion = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  const still = () => motion.matches;
  const canAnimate = node => !still() && !!node && typeof node.animate === 'function';
  const debug = (window.DonDelight = { errors: [] });
  const safe = (name, fn) => (...args) => {
    try { return fn(...args); } catch (error) { debug.errors.push(`${name}: ${error && error.message}`); return undefined; }
  };
  const el = (tag, cls) => { const node = document.createElement(tag); if (cls) node.className = cls; return node; };

  // The same formats app.js uses, so a number here always reads like the same number there.
  const num = (v, d = 0) => I.num(v, d);
  const plain = v => new Intl.NumberFormat(I.locale, { maximumFractionDigits: 2, useGrouping: false }).format(Number(v));
  const pct = w => I.pct(w / 100, 0);
  const pct1 = w => I.pct(w / 100, 1);
  const hoursText = h => I.t('dk.model.hours', { h: num(h, 0) });
  const nothing = () => I.t('dk.model.nothing');
  const setLabel = ids => (ids.length ? ids.join(' + ') : nothing());
  const setHtml = ids => `<bdi dir="ltr">${D.esc(setLabel(ids))}</bdi>`;
  const TICK = '<svg class="dk-tick" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="10" pathLength="1"/><path d="M7.2 12.6l3.1 3.1 6.5-6.9" pathLength="1"/></svg>';

  let prev = null;      // the last good result, to compare the next one with
  let intent = '';      // what the visitor just did to the package table (from app.js's don:edit event)
  const store = { sel: new Map(), selBars: new Map(), pkg: new Map(), all: new Map(), ranks: new Map(), checks: [], now: null };

  /* ---------- shared helpers ---------- */
  function snap() {
    const r = demo.result;
    if (!r || (r.errors && r.errors.length) || !r.best) return { bad: true, r };
    return {
      bad: false, r, budget: r.budget, weight: r.weight, open: r.allowOpen, key: r.best.key, ids: r.best.ids, hours: r.best.hours,
      none: r.best.ids.length === 0,
      sig: JSON.stringify(r.packages.map(p => [p.id, p.name, p.hours, p.social, p.ready, p.requires, p.open])),
    };
  }
  // FLIP: the row is already in its new place; play it from where it was.
  function glideY(node, dy, ms) {
    if (!canAnimate(node) || Math.abs(dy) < 1) return;
    node.classList.add('dk-gliding');
    const a = node.animate([{ transform: `translateY(${dy}px)` }, { transform: 'translateY(0)' }], { duration: ms || 460, easing: 'cubic-bezier(.2,.8,.2,1)' });
    const done = () => node.classList.remove('dk-gliding');
    a.addEventListener('finish', done);
    a.addEventListener('cancel', done);
  }
  function playClass(node, cls) {
    if (!node || still()) return;
    node.classList.remove(cls);
    void node.offsetWidth;
    node.classList.add(cls);
    node.addEventListener('animationend', function once(event) {
      if (event.target !== node) return;
      node.classList.remove(cls);
      node.removeEventListener('animationend', once);
    });
  }
  const isOpen = table => { const details = table.closest('details'); return !details || details.open; };
  // Why did a combination change place? Only arithmetic the page already shows: its two totals and its score at this weight.
  function describeMove(key, cur, before) {
    const set = cur.r.all.find(s => s.key === key);
    const now = cur.ranks.get(key), was = before.get(key);
    if (!set || !now) return null;
    const vars = { s: plain(set.S), r: plain(set.R), score: num(set.score, 2), weight: pct(cur.weight) };
    if (was === undefined) return { kind: 'new', text: I.t('dk.sim.move.new'), title: I.t('dk.sim.move.reasonNew', vars) };
    if (was === now) return null;
    const up = was > now, steps = Math.abs(was - now), text = `${up ? '▲' : '▼'}${I.digits(steps)}`;
    const why = { ...vars, n: num(steps, 0) };
    return { kind: up ? 'up' : 'down', text, title: up ? I.t('dk.sim.move.reasonUp', why) : I.t('dk.sim.move.reasonDown', why) };
  }

  /* ---------- 1. The compass in the title: the needle follows the weight and settles ---------- */
  const compasses = [];
  function compassMarkup() {
    // Readiness pole at the low end of the weight slider, societal pole at the high end; right to left mirrors both.
    const s = RTL ? 8 : 40, r = RTL ? 40 : 8;
    return '<svg viewBox="0 0 48 48" focusable="false" aria-hidden="true">' +
      '<circle class="dk-c-ring" cx="24" cy="24" r="21"/>' +
      '<path class="dk-c-tick" d="M24 4.5v4M24 39.5v4"/>' +
      `<circle class="dk-c-pole dk-c-r" cx="${r}" cy="24" r="2.4"/><circle class="dk-c-pole dk-c-s" cx="${s}" cy="24" r="2.4"/>` +
      '<g class="dk-needle"><path class="dk-c-tip" d="M24 7 30 24H18Z"/><path class="dk-c-tail" d="M24 41 30 24H18Z"/><circle class="dk-c-pin" cx="24" cy="24" r="2.7"/></g></svg>';
  }
  function makeCompass(cls) {
    const node = el('span', `dk-compass ${cls || ''}`);
    node.setAttribute('aria-hidden', 'true');
    node.innerHTML = compassMarkup();
    compasses.push(node);
    return node;
  }
  const needleAngle = w => (RTL ? -1 : 1) * ((w - 50) / 50) * 90;
  function setNeedle(weight) {
    const angle = `${needleAngle(weight).toFixed(1)}deg`;
    compasses.forEach(node => node.style.setProperty('--dk-angle', angle));
    if (compasses[0]) compasses[0].title = I.t('dk.sim.compass.title', { weight: pct(weight) });
  }
  const setupCompass = safe('compass', () => {
    const h1 = document.querySelector('h1');
    if (!h1) return;
    const hero = makeCompass('dk-hero');
    setNeedle(Number($('weight').value));
    h1.insertBefore(hero, h1.firstChild);
    if (!still()) { hero.classList.add('dk-spin'); setTimeout(() => hero.classList.remove('dk-spin'), 1700); }
  });

  /* ---------- 2. Sticky decision bar: the answer stays in view once the "Right now" chip scrolls away ---------- */
  let sticky = null;
  const setupSticky = safe('sticky', () => {
    const lens = $('h-lens') && $('h-lens').closest('section');
    if (!lens) return;
    sticky = el('button', 'dk-sticky');
    sticky.type = 'button';
    sticky.innerHTML = '<span class="dk-sticky-in"></span>';
    const inner = sticky.firstChild;
    inner.append(makeCompass('dk-mini'));
    ['dk-sticky-set', 'dk-sticky-hours', 'dk-sticky-weight'].forEach(cls => inner.append(el('span', cls)));
    inner.children[2].innerHTML = '<span class="dk-sticky-meter"><i></i></span><span class="dk-sticky-text"></span>';
    document.body.append(sticky);
    sticky.addEventListener('click', () => {
      lens.scrollIntoView({ behavior: still() ? 'auto' : 'smooth', block: 'start' });
      $('weight').focus({ preventScroll: true });
    });
    // Their "Right now" chip already summarises the answer; this bar appears only once that chip has scrolled off the top.
    const chip = $('live-answer') || lens;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(entries => {
        const e = entries[entries.length - 1];
        sticky.classList.toggle('dk-on', !e.isIntersecting && e.boundingClientRect.bottom <= 0 && e.boundingClientRect.height > 0);
      }, { threshold: 0 }).observe(chip);
    }
  });
  const updateSticky = safe('sticky-update', cur => {
    if (!sticky) return;
    sticky.hidden = cur.bad;
    if (cur.bad) return;
    const parts = sticky.querySelectorAll('.dk-sticky-in > span');
    parts[1].textContent = setLabel(cur.ids);
    parts[2].querySelector('.dk-sticky-text').textContent = I.t('dk.sim.sticky.used', { used: num(cur.hours, 0), budget: hoursText(cur.budget) });
    parts[2].querySelector('i').style.width = `${cur.budget > 0 ? Math.min(100, 100 * cur.hours / cur.budget) : 0}%`;
    parts[3].textContent = I.t('dk.sim.sticky.weight', { weight: pct(cur.weight) });
    sticky.setAttribute('aria-label', I.t('dk.sim.sticky.jump', { set: setLabel(cur.ids) }));
  });

  /* ---------- 3 + 4. Timeline: the weight marker is a needle that glides; the band you are in is lifted ---------- */
  let arriveTimer = 0;
  const decorateTimeline = safe('timeline', cur => {
    const tl = $('timeline');
    if (!tl || cur.bad) return;
    const r = cur.r, segs = [...tl.querySelectorAll('.seg')];
    const active = segs.length > 1 ? r.segments.findIndex(s => s.key === r.best.key && r.weight >= s.from - 1e-9 && r.weight <= s.to + 1e-9) : -1;
    segs.forEach((node, i) => node.classList.toggle('dk-on', i === active));
    tl.classList.toggle('dk-has-on', active >= 0);
    const now = tl.querySelector('.now');
    if (!now) return;
    now.dataset.edge = r.weight < 7 ? 'start' : r.weight > 93 ? 'end' : '';
    const target = now.style.getPropertyValue('inset-inline-start');
    if (store.now !== null && store.now !== r.weight && canAnimate(now)) {
      now.style.setProperty('inset-inline-start', `calc(${store.now}% - 1px)`);
      void now.offsetWidth;
      now.style.transition = 'inset-inline-start .5s cubic-bezier(.25,.9,.3,1.08)';
      now.style.setProperty('inset-inline-start', target);
      clearTimeout(arriveTimer);
      arriveTimer = setTimeout(() => playClass(tl.querySelector('.now'), 'dk-arrive'), 520);
    }
    store.now = r.weight;
  });

  /* ---------- 5. Weight split bar: the same two colours as the score bars below ---------- */
  let split = null;
  const setupSplit = safe('split', () => {
    split = el('div', 'dk-split');
    split.setAttribute('aria-hidden', 'true');
    split.innerHTML = '<div class="dk-split-bar"><i class="dk-split-s"></i></div><div class="dk-split-key"><span class="dk-k-s"></span><span class="dk-k-r"></span></div>';
    split.querySelector('.dk-k-s').textContent = I.t('dk.demo.th.social');
    split.querySelector('.dk-k-r').textContent = I.t('dk.demo.th.ready');
    const slider = $('weight');
    (slider.closest('.range-wrap') || slider).insertAdjacentElement('afterend', split);
  });
  const updateSplit = safe('split-update', () => {
    if (split) split.querySelector('.dk-split-s').style.width = `${Number($('weight').value)}%`;
  });

  /* ---------- 6. Value bubbles that follow the slider thumbs and show who leads at that setting ---------- */
  const bubbles = [];
  function setupBubble(id, outId, kind) {
    const input = $(id), host = input && input.parentElement;
    if (!input || !host) return;
    host.classList.add('dk-host');
    const node = el('div', 'dk-bubble');
    node.setAttribute('aria-hidden', 'true');
    node.innerHTML = '<b></b><span></span>';
    host.append(node);
    const flags = { hover: false, down: false, focus: false, pulse: false };
    let timer = 0;
    const sync = () => node.classList.toggle('dk-show', flags.hover || flags.down || flags.focus || flags.pulse);
    const set = (flag, on) => { flags[flag] = on; if (on) sync(); else { clearTimeout(timer); timer = setTimeout(sync, 620); } };
    input.addEventListener('pointerenter', () => set('hover', true));
    input.addEventListener('pointerleave', () => set('hover', false));
    input.addEventListener('pointerdown', () => set('down', true));
    window.addEventListener('pointerup', () => { if (flags.down) set('down', false); });
    input.addEventListener('focus', () => set('focus', input.matches(':focus-visible')));
    input.addEventListener('blur', () => set('focus', false));
    input.addEventListener('input', () => { flags.pulse = true; sync(); clearTimeout(timer); timer = setTimeout(() => { flags.pulse = false; sync(); }, 900); });
    bubbles.push({ input, outId, kind, node });
  }
  const updateBubbles = safe('bubbles', cur => {
    bubbles.forEach(({ input, outId, kind, node }) => {
      const [value, line] = node.children;
      // The big number is the page's own output text, word for word (it may carry the "· 35% readiness" the page adds).
      value.textContent = $(outId).textContent.split('·')[0].trim();
      let text = '';
      if (!cur.bad) {
        if (cur.none) text = I.t('dk.sim.bubble.none');
        else if (kind === 'weight') text = I.t('dk.sim.bubble.leads', { set: setLabel(cur.ids) });
        else text = I.t('dk.sim.bubble.uses', { hours: hoursText(cur.hours) });
      }
      line.textContent = text;
      line.hidden = !text;
      const min = Number(input.min), max = Number(input.max);
      const ratio = max > min ? (Number(input.value) - min) / (max - min) : 0;
      const x = input.offsetLeft + 8 + (input.offsetWidth - 16) * (RTL ? 1 - ratio : ratio);
      const half = node.offsetWidth / 2, wide = input.parentElement.offsetWidth;
      const clamped = Math.min(Math.max(x, half - 10), Math.max(half - 10, wide - half + 10));
      node.style.left = `${clamped}px`;
      node.style.top = `${input.offsetTop - 2}px`;
      node.style.setProperty('--dk-nudge', `${x - clamped}px`);
    });
  });

  /* ---------- 7 + 8. The ranking glides (FLIP), has live rank numbers, and says why a row moved ---------- */
  const decorateAll = safe('ranking', (cur, ctx) => {
    const table = $('all');
    if (!table) return;
    const rows = [...table.querySelectorAll('tbody tr[data-ids]')];
    const visible = isOpen(table);
    const next = new Map(rows.map(tr => [tr.dataset.ids, { top: visible ? tr.offsetTop : 0, visible, tr }]));
    if (!cur.bad && ctx.prev && !ctx.prev.bad && store.all.size && visible && !still()) {
      let gliding = 0, chipped = 0;
      next.forEach((n, key) => {
        const o = store.all.get(key);
        if (o && o.visible && gliding < 90 && Math.abs(o.top - n.top) > 1) { glideY(n.tr, o.top - n.top, 520); gliding += 1; }
        if (chipped >= 8 || !cur.ranks.get(key) || cur.ranks.get(key) > 12) return;
        const move = describeMove(key, cur, ctx.prevRanks);
        if (!move) return;
        const cell = n.tr.cells[0];
        cell.dataset.dkMove = move.text;
        cell.title = move.title;
        cell.classList.add('dk-moved', `dk-${move.kind}`);
        n.tr.classList.add('dk-flash');
        chipped += 1;
        setTimeout(() => { cell.classList.remove('dk-moved', 'dk-up', 'dk-down', 'dk-new'); cell.removeAttribute('data-dk-move'); cell.removeAttribute('title'); n.tr.classList.remove('dk-flash'); }, 3600);
      });
    }
    store.all = next;
  });
  const recordAll = safe('ranking-record', () => {
    const table = $('all');
    const visible = isOpen(table);
    store.all = new Map([...table.querySelectorAll('tbody tr[data-ids]')].map(tr => [tr.dataset.ids, { top: visible ? tr.offsetTop : 0, visible, tr }]));
  });

  /* ---------- 9. The ladder: the leading combinations, always visible, reordering as you move a slider ---------- */
  const LADDER_ROWS = 6;
  let ladder = null;
  const ladderRows = new Map();
  const setupLadder = safe('ladder', () => {
    const slot = $('runner-up');
    if (!slot) return;
    ladder = el('div', 'dk-ladder');
    ladder.innerHTML = '<h3 class="dk-ladder-title"></h3><ol class="dk-ladder-list"></ol><p class="note dk-ladder-note"></p>';
    ladder.querySelector('.dk-ladder-title').textContent = I.t('dk.sim.ladder.title');
    slot.insertAdjacentElement('afterend', ladder);
  });
  const updateLadder = safe('ladder-update', (cur, ctx) => {
    if (!ladder) return;
    ladder.hidden = cur.bad;
    if (cur.bad) return;
    const list = ladder.querySelector('ol'), r = cur.r;
    const top = r.feasible.slice(0, LADDER_ROWS), lead = top[0].score;
    const oldTop = new Map([...ladderRows].map(([key, li]) => [key, li.offsetTop]));
    const oldWidth = new Map([...ladderRows].map(([key, li]) => [key, parseFloat(li.dataset.w)]));
    const keep = new Set(top.map(s => s.key));
    ladderRows.forEach((li, key) => { if (!keep.has(key)) { li.remove(); ladderRows.delete(key); } });
    top.forEach((s, i) => {
      let li = ladderRows.get(s.key), fresh = false;
      if (!li) {
        fresh = true;
        li = el('li', 'dk-lrow');
        li.innerHTML = '<span class="dk-lr"></span><bdi class="dk-ll" dir="ltr"></bdi><span class="dk-lb"><i></i></span><span class="dk-ls"></span><span class="dk-lx"><span class="dk-lg" dir="ltr"></span></span>';
        ladderRows.set(s.key, li);
      }
      if (list.children[i] !== li) list.insertBefore(li, list.children[i] || null);
      const width = lead > 0 ? Math.max(0, Math.min(100, 100 * s.score / lead)) : 0;
      const gap = lead - s.score;
      li.className = `dk-lrow${i === 0 ? ' dk-lead' : i === 1 ? ' dk-second' : ''}`;
      li.querySelector('.dk-lr').textContent = I.digits(i + 1);
      li.querySelector('.dk-ll').textContent = setLabel(s.ids);
      li.querySelector('.dk-ls').textContent = num(s.score, 2);
      const gapEl = li.querySelector('.dk-lg');
      gapEl.textContent = gap > 1e-9 ? `−${num(gap, 2)}` : '';
      gapEl.title = gap > 1e-9 ? I.t('dk.sim.ladder.gap', { diff: num(gap, 2) }) : '';
      const bar = li.querySelector('.dk-lb i');
      bar.style.width = `${width}%`;
      li.dataset.w = String(width);
      li.querySelectorAll('.dk-lm').forEach(node => node.remove());
      if (ctx.prev && !ctx.prev.bad && !fresh) {
        const move = describeMove(s.key, cur, ctx.prevRanks);
        if (move) {
          const chip = el('em', `dk-lm dk-${move.kind}`);
          chip.textContent = move.text;
          chip.title = move.title;
          li.querySelector('.dk-lx').append(chip);
          setTimeout(() => chip.remove(), 3600);
        }
      }
      if (canAnimate(li) && ctx.prev) {
        const was = oldWidth.get(s.key);
        if (Number.isFinite(was) && Math.abs(was - width) > 0.2) bar.animate([{ width: `${was}%` }, { width: `${width}%` }], { duration: 420, easing: 'cubic-bezier(.2,.8,.2,1)' });
        if (fresh) playClass(li, 'dk-lenter');
      }
    });
    if (!still() && ctx.prev) top.forEach(s => { const li = ladderRows.get(s.key), was = oldTop.get(s.key); if (li && was !== undefined) glideY(li, was - li.offsetTop, 480); });
    ladder.querySelector('.dk-ladder-note').textContent = I.t('dk.sim.ladder.note', { weight: pct(cur.weight) });
  });

  /* ---------- 10. A calm line that says why the leading set changed (the "Right now" chip says only that it did) ---------- */
  let why = null, whyTimer = 0;
  const setupWhy = safe('why', () => {
    const anchor = $('live-answer');
    if (!anchor) return;
    why = el('div', 'dk-why');
    why.hidden = true;
    anchor.insertAdjacentElement('afterend', why);
  });
  const updateWhy = safe('why-update', (cur, ctx) => {
    if (!why) return;
    if (cur.bad) { why.hidden = true; return; }
    const before = ctx.prev;
    if (!before || before.bad || before.key === cur.key) return;
    const set = setHtml(cur.ids), budget = D.esc(hoursText(cur.budget));
    let msg;
    if (cur.none) msg = I.t('dk.sim.why.empty', { budget });
    else if (cur.sig !== before.sig) msg = I.t('dk.sim.why.edit', { set });
    else if (cur.open !== before.open) msg = cur.open ? I.t('dk.sim.why.openOn', { set }) : I.t('dk.sim.why.openOff', { set });
    else if (cur.budget !== before.budget) msg = I.t('dk.sim.why.budget', { budget, set });
    else {
      // The edge of the new band that faces where the weight came from: exactly where this set starts to lead.
      const seg = cur.r.segments.find(s => s.key === cur.key && cur.weight >= s.from - 1e-9 && cur.weight <= s.to + 1e-9);
      const at = seg ? (before.weight < cur.weight ? seg.from : seg.to) : cur.weight;
      msg = I.t('dk.sim.why.weight', { at: `<strong>${D.esc(pct1(at))}</strong>`, set });
    }
    const enters = cur.ids.filter(id => !before.ids.includes(id)), leaves = before.ids.filter(id => !cur.ids.includes(id));
    const chip = (cls, text, ids) => (ids.length ? `<span class="dk-why-chip ${cls}">${text.replace('{list}', `<bdi dir="ltr">${D.esc(ids.join(', '))}</bdi>`)}</span>` : '');
    why.innerHTML = `<span class="dk-why-k">${D.esc(I.t('dk.sim.why.label'))}</span><span class="dk-why-msg">${msg}</span>` +
      chip('dk-in', D.esc(I.t('dk.sim.why.enters', { list: '{list}' })), enters) + chip('dk-out', D.esc(I.t('dk.sim.why.leaves', { list: '{list}' })), leaves);
    why.hidden = false;
    why.classList.remove('dk-fade');
    playClass(why, 'dk-enter');
    clearTimeout(whyTimer);
    whyTimer = setTimeout(() => { why.classList.add('dk-fade'); whyTimer = setTimeout(() => { why.hidden = true; }, still() ? 0 : 520); }, 14000);
  });

  /* ---------- 11 + 12. When the leading set changes its new rows settle in and the rest glide; score bars glide to their new length ---------- */
  const decorateSelected = safe('selected', (cur, ctx) => {
    if (cur.bad) return;
    const rows = [...$('selected').querySelectorAll('tbody tr')].map(tr => ({ tr, id: (tr.cells[0].textContent.trim().match(/^[A-H]/) || [''])[0] }));
    const next = new Map(), bars = new Map();
    const changed = ctx.prev && !ctx.prev.bad && ctx.prev.key !== cur.key;
    rows.forEach(({ tr, id }, i) => {
      next.set(id, tr.offsetTop);
      const s = tr.querySelector('.bar.s'), r = tr.querySelector('.bar.r');
      const widths = { s: s ? parseFloat(s.style.width) : 0, r: r ? parseFloat(r.style.width) : 0 };
      bars.set(id, widths);
      if (changed && !ctx.prev.ids.includes(id)) {
        tr.style.setProperty('--dk-i', i);
        tr.classList.add('dk-enter-row');
        return;
      }
      const old = store.sel.get(id);
      if (old !== undefined && ctx.prev && !ctx.prev.bad) glideY(tr, old - tr.offsetTop, 440);
      const was = store.selBars.get(id);
      if (was && canAnimate(s)) {
        [[s, was.s, widths.s], [r, was.r, widths.r]].forEach(([bar, from, to]) => {
          if (bar && Number.isFinite(from) && Math.abs(from - to) > 0.5) bar.animate([{ width: `${from}px` }, { width: `${to}px` }], { duration: 360, easing: 'cubic-bezier(.2,.8,.2,1)' });
        });
      }
    });
    store.sel = next;
    store.selBars = bars;
    if (changed) document.querySelectorAll('#selected > p > strong, #runner-up > p > strong').forEach(node => playClass(node, 'dk-swap'));
  });

  /* ---------- 13 + 19. The moment a plan fits the crew hours; every toast gets a check that draws itself ---------- */
  let fitToast = null, fitTimer = 0, lastFit = 0;
  const toastHost = () => $('toasts');
  const FAILED = () => [I.t('dk.delight.copyFailed'), I.t('dk.delight.badLink')];
  function addTick(node) {
    if (!node || node.nodeType !== 1 || node.querySelector('.dk-tick') || !node.classList.contains('toast')) return;
    const text = node.textContent.trim();
    if (FAILED().some(message => text.startsWith(message))) return;
    node.insertAdjacentHTML('afterbegin', TICK);
  }
  function showToast(message, keepFor) {
    const host = toastHost();
    if (!host) return null;
    const node = el('div', 'toast');
    // A celebration, not news: the budget bar and its "spare" line already say it, and delight.js announces the change.
    node.setAttribute('aria-hidden', 'true');
    const text = el('span');
    text.textContent = message;
    node.append(text);
    host.append(node);
    while (host.children.length > 3) host.firstElementChild.remove();
    setTimeout(() => node.remove(), keepFor || 4600);
    return node;
  }
  const setupToasts = safe('toasts', () => {
    const host = toastHost();
    if (!host) return;
    host.querySelectorAll('.toast').forEach(addTick);
    new MutationObserver(records => records.forEach(record => record.addedNodes.forEach(addTick))).observe(host, { childList: true });
  });
  const updateFit = safe('fit', (cur, ctx) => {
    const viz = $('selected').querySelector('.budget-viz');
    const full = !cur.bad && !cur.none && cur.budget > 0 && cur.hours >= cur.budget - 1e-9;
    if (viz) viz.classList.toggle('dk-full', full);
    const before = ctx.prev;
    if (cur.bad || !before || before.bad) return;
    const wasFull = !before.none && before.budget > 0 && before.hours >= before.budget - 1e-9;
    let msg = '';
    if (full && !wasFull) msg = I.t('dk.sim.fit.exact', { budget: hoursText(cur.budget) });
    else if (!cur.none && before.none) msg = I.t('dk.sim.fit.now', { used: num(cur.hours, 0), budget: hoursText(cur.budget) });
    const now = Date.now();
    if (!msg || now - lastFit < 1200) return;
    lastFit = now;
    if (viz) playClass(viz, 'dk-pop');
    // One toast at a time for this moment: a quick drag across several exact fits updates it instead of stacking.
    if (fitToast && fitToast.isConnected) fitToast.querySelector('span').textContent = msg;
    else { fitToast = showToast(msg, 4200); }
    clearTimeout(fitTimer);
    fitTimer = setTimeout(() => { if (fitToast) fitToast.remove(); fitToast = null; }, 4200);
  });

  /* ---------- 14 + 15. Package rows mirror the plan; the table glides when a row is added or removed ---------- */
  const decoratePackages = safe('package-rows', cur => {
    const r = cur.r, rows = [...$('packages').querySelectorAll('tbody tr')];
    rows.forEach(tr => {
      const id = tr.dataset.id, p = r.packages.find(q => q.id === id), cell = tr.cells[0];
      const inPlan = !cur.bad && cur.ids.includes(id);
      const held = !cur.bad && !!p && p.open && !cur.open && !inPlan;
      tr.classList.toggle('dk-inplan', inPlan);
      tr.classList.toggle('dk-held', held);
      if (inPlan) { cell.dataset.dkChip = I.t('dk.sim.row.inPlan'); cell.title = I.t('dk.sim.row.inPlanTitle', { set: setLabel(cur.ids) }); }
      else if (held) { cell.dataset.dkChip = I.t('dk.sim.row.held'); cell.title = I.t('dk.sim.row.heldTitle'); }
      else { cell.removeAttribute('data-dk-chip'); cell.removeAttribute('title'); }
    });
  });
  const decoratePackageTable = safe('package-table', (cur, ctx) => {
    const rows = [...$('packages').querySelectorAll('tbody tr')];
    const next = new Map(rows.map(tr => [tr.dataset.id, tr.offsetTop]));
    if (ctx.touched.has('packages') && store.pkg.size) {
      rows.forEach(tr => {
        const old = store.pkg.get(tr.dataset.id);
        if (old === undefined || ctx.intent === 'reset' || ctx.intent === 'undo') playClass(tr, 'dk-new-row');
        else glideY(tr, old - tr.offsetTop, 420);
      });
    }
    store.pkg = next;
  });
  const setupIntent = safe('intent', () => {
    // app.js announces each package-table action right after it renders; the observer below runs just after that.
    document.addEventListener('don:edit', event => { intent = (event.detail && event.detail.kind) || ''; });
  });

  /* ---------- 16. Smooth disclosure for the "every combination" list ---------- */
  const setupDisclosure = safe('disclosure', () => {
    document.querySelectorAll('details.more').forEach(details => {
      details.addEventListener('toggle', () => {
        if (!details.open) return;
        recordAll();
        const body = details.querySelector('.table-scroll');
        if (canAnimate(body)) body.animate([{ opacity: 0, transform: 'translateY(-8px)' }, { opacity: 1, transform: 'none' }], { duration: 320, easing: 'cubic-bezier(.2,.8,.2,1)' });
      });
    });
  });

  /* ---------- 17 + 18. Cards rise in as they scroll into view; checks tick in one after another ---------- */
  const setupReveal = safe('reveal', () => {
    if (still() || !('IntersectionObserver' in window)) return;
    const targets = [...document.querySelectorAll('main.page > section, #results > section, main.page > .actions, main.page > footer')];
    const io = new IntersectionObserver(entries => {
      let n = 0;
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const node = entry.target;
        node.style.setProperty('--dk-delay', `${Math.min(n++, 4) * 70}ms`);
        node.classList.remove('dk-pre');
        node.classList.add('dk-rise');
        io.unobserve(node);
        node.addEventListener('animationend', () => node.classList.remove('dk-rise'), { once: true });
      });
    }, { rootMargin: '0px 0px -5% 0px', threshold: 0.03 });
    targets.forEach(node => { node.classList.add('dk-pre'); io.observe(node); });
    const checks = $('checks');
    if (checks) {
      const tick = new IntersectionObserver(entries => {
        if (!entries.some(e => e.isIntersecting)) return;
        tick.disconnect();
        checks.classList.add('dk-play');
        setTimeout(() => checks.classList.remove('dk-play'), 1800);
      }, { threshold: 0.4 });
      tick.observe(checks);
    }
  });
  const decorateChecks = safe('checks', () => {
    const items = [...$('checks').children], states = items.map(li => li.classList.contains('pass'));
    if (store.checks.length === states.length) items.forEach((li, i) => { if (store.checks[i] !== states[i]) playClass(li, 'dk-flip'); });
    store.checks = states;
  });

  /* ---------- the single hook: run after every render app.js does ---------- */
  function afterRender(touched) {
    const cur = snap();
    if (!cur.bad) cur.ranks = new Map(cur.r.feasible.map((s, i) => [s.key, i + 1]));
    const ctx = { prev, touched, intent, prevRanks: store.ranks };
    setNeedle(Number($('weight').value));
    updateSplit();
    updateBubbles(cur);
    decoratePackages(cur);
    decoratePackageTable(cur, ctx);
    updateSticky(cur);
    if (!cur.bad) {
      decorateSelected(cur, ctx);
      updateFit(cur, ctx);
      decorateTimeline(cur);
      decorateAll(cur, ctx);
      updateLadder(cur, ctx);
      decorateChecks();
    }
    updateWhy(cur, ctx);
    if (!cur.bad) { prev = cur; store.ranks = cur.ranks; }
    intent = '';
  }
  const guarded = safe('after-render', afterRender);

  setupCompass();
  setupSplit();
  setupBubble('budget', 'budget-out', 'budget');
  setupBubble('weight', 'weight-out', 'weight');
  setupLadder();
  setupWhy();
  setupSticky();
  setupToasts();
  setupIntent();
  setupDisclosure();
  setupReveal();
  const observer = new MutationObserver(records => guarded(new Set(records.map(record => record.target.id))));
  ['checks', 'errors', 'packages', 'selected'].forEach(id => { if ($(id)) observer.observe($(id), { childList: true }); });
  guarded(new Set(['init']));
  recordAll();
})();
