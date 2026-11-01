/* DON-Kompas simulation delight layer, batch two: twenty small details. Loads after sim-delight.js and only decorates what
   app.js, delight.js and sim-delight.js already render. Nothing here computes a result: every figure shown (counts, hours,
   scores, bands, ties) is read from window.DonDemo.result, the model's own output, or is the plain difference between two
   values the reader typed. The nodes added here are created once and updated after each recalculation (the don:render event),
   so they never fight app.js's re-rendering. Each feature is wrapped, so one failing feature can never break the simulation.
   In the deck's frame the page stays calm: no greeting, no tab changes, no entrance animation, nothing stored.
   No keyboard shortcuts are bound; every new control is a plain button. */
(function () {
  'use strict';
  const D = window.Draft, I = D && D.i18n, demo = window.DonDemo;
  if (!I || !demo || !window.DonModel || !document.getElementById('selected')) return;
  const debug = (window.DonDelight2 = { errors: [] });
  const $ = id => document.getElementById(id);
  const RTL = I.dir === 'rtl';
  const motion = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  const still = () => motion.matches;
  const canAnimate = node => !still() && !!node && typeof node.animate === 'function';
  // The deck shows this page in a frame; there, load-time touches stay off (reader-triggered ones still work).
  const embedded = (() => { try { return window.parent !== window; } catch (error) { return true; } })();
  const lively = () => !embedded && !still();
  const safe = (name, fn) => (...args) => {
    try { return fn(...args); } catch (error) { debug.errors.push(`${name}: ${error && error.message}`); return undefined; }
  };
  const el = (tag, cls, html) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (html !== undefined) node.innerHTML = html;
    return node;
  };

  // The same formats app.js uses, so a number here always reads like the same number there.
  const num = (v, d = 2) => I.num(v, d);
  const plain = v => new Intl.NumberFormat(I.locale, { maximumFractionDigits: 2, useGrouping: false }).format(Number(v));
  const pct = w => I.pct(w / 100, 0);
  const hoursOf = h => I.t('dk.model.hours', { h: plain(h) });
  const nothing = () => I.t('dk.model.nothing');
  const setLabel = ids => (ids.length ? ids.join(' + ') : nothing());
  const setHtml = ids => `<bdi dir="ltr">${D.esc(setLabel(ids))}</bdi>`;
  // The current good result, or null while the inputs need a second look.
  const good = () => { const r = demo.result; return r && !(r.errors && r.errors.length) && r.best ? r : null; };
  const svg = (view, body, cls) => `<svg class="${cls}" viewBox="${view}" focusable="false" aria-hidden="true">${body}</svg>`;
  const cssVar = name => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  const needleAngle = w => (RTL ? -1 : 1) * ((w - 50) / 50) * 90;
  // The same small compass as the title: readiness pole at the low end of the weight, societal pole at the high end.
  const compass = (cls, angle) => svg('0 0 48 48',
    '<circle class="dk2-ring" cx="24" cy="24" r="21"/><path class="dk2-tk" d="M24 4.5v4M24 39.5v4M4.5 24h4M39.5 24h4"/>' +
    `<g class="dk2-nd" style="transform:rotate(${angle}deg)"><path class="dk2-tip" d="M24 7 30 24H18Z"/><path class="dk2-tail" d="M24 41 30 24H18Z"/></g><circle class="dk2-pin" cx="24" cy="24" r="2.7"/>`, `dk2-art ${cls}`);

  // Restart a CSS animation class, and take it off again when it ends.
  function play(node, cls) {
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
  // Run something once a node scrolls into view (or right away without IntersectionObserver).
  function whenSeen(node, fn, threshold) {
    if (!('IntersectionObserver' in window)) { fn(); return null; }
    const io = new IntersectionObserver(entries => { if (entries.some(e => e.isIntersecting)) { io.disconnect(); fn(); } }, { threshold: threshold || 0.5 });
    io.observe(node);
    return io;
  }
  // A ring that grows out of a control and fades: "this is the one".
  function ring(node) {
    if (!canAnimate(node)) return;
    node.animate([{ boxShadow: `0 0 0 0 ${cssVar('--dk2-ring-strong')}` }, { boxShadow: `0 0 0 12px ${cssVar('--dk2-ring-none')}` }], { duration: 760, easing: 'ease-out' });
  }
  function say(text) {
    const host = $('toasts');
    if (!host) return;
    const node = el('div', 'toast');
    node.append(el('span'));
    node.firstChild.textContent = text;
    host.append(node);
    while (host.children.length > 3) host.firstElementChild.remove();
    setTimeout(() => node.remove(), 4200);
  }

  /* ---------- 1 + 2. Every combination as a dot; the dot, the ladder, the table and the weight band light each other up ---------- */
  const pitchFor = count => (count > 64 ? 22 : 28); // fewer dots are drawn larger
  const dots = new Map();   // set key -> its circle
  let field = null, dotSig = '', halo = null, litKey = null, dotsBuilt = false;
  const lit = new Set();
  const kind = code => ({ over_budget: I.t('dk.model.kind.over_budget'), missing_prerequisite: I.t('dk.model.kind.missing_prerequisite'), open_condition: I.t('dk.model.kind.open_condition') })[code] || '';
  const ladderKey = li => { const text = (li.querySelector('.dk-ll') || {}).textContent || ''; return text === nothing() ? '' : text.split(' + ').join(''); };
  const dotXY = (i, cols, width, pitch) => {
    const col = i % cols, row = Math.floor(i / cols), x = (col + 0.5) * pitch;
    return { x: RTL ? width - x : x, y: (row + 0.5) * pitch };
  };
  const setupDots = safe('dots', () => {
    const anchor = $('all-summary');
    if (!anchor) return;
    field = el('div', 'dk2-dots', '<svg class="dk2-dots-svg" role="img" focusable="false"></svg><p class="dk2-dots-key" aria-hidden="true"></p><p class="note dk2-dots-read" aria-hidden="true"></p>');
    anchor.insertAdjacentElement('afterend', field);
    field.addEventListener('pointerleave', () => clearLit());
  });
  function buildDots(r) {
    const box = field.querySelector('svg');
    const count = r.all.length, cols = Math.min(count, count > 128 ? 32 : 16), rows = Math.ceil(count / cols), pitch = pitchFor(count), width = cols * pitch;
    box.setAttribute('viewBox', `0 0 ${width} ${rows * pitch}`);
    box.style.maxWidth = `${width}px`; // never drawn larger than its natural size
    const at = dotXY(Math.max(0, r.all.findIndex(s => s.key === r.best.key)), cols, width, pitch);
    let html = `<circle class="dk2-halo" r="${+(pitch * 0.6).toFixed(1)}" style="transform:translate(${at.x}px,${at.y}px)"/>`;
    r.all.forEach((s, i) => { const p = dotXY(i, cols, width, pitch); html += `<circle class="dk2-pt" data-key="${s.key}" data-x="${p.x}" data-y="${p.y}" cx="${p.x}" cy="${p.y}" r="${+(pitch * 0.27).toFixed(1)}" style="--i:${i}"/>`; });
    box.innerHTML = html;
    dots.clear();
    box.querySelectorAll('.dk2-pt').forEach(c => dots.set(c.dataset.key, c));
    halo = box.querySelector('.dk2-halo');
    // The dots settle in when the list first scrolls into view, and again when the number of combinations changes.
    if (dotsBuilt) { if (lively()) { box.classList.remove('dk2-in'); void box.offsetWidth; box.classList.add('dk2-in'); setTimeout(() => box.classList.remove('dk2-in'), 1900); } }
    else whenSeen(box, () => { if (lively()) { box.classList.add('dk2-in'); setTimeout(() => box.classList.remove('dk2-in'), 1900); } }, 0.25);
    dotsBuilt = true;
  }
  const updateDots = safe('dots-update', r => {
    if (!field) return;
    field.hidden = !r;
    if (!r) return;
    const sig = r.all.map(s => s.key).join('|');
    if (sig !== dotSig) { dotSig = sig; buildDots(r); }
    const run = r.runnerUp ? r.runnerUp.key : null;
    r.all.forEach(s => {
      const c = dots.get(s.key);
      if (!c) return;
      c.classList.toggle('dk2-out', !s.feasible);
      c.classList.toggle('dk2-pick', s.key === r.best.key);
      c.classList.toggle('dk2-run', s.key === run);
    });
    const pick = dots.get(r.best.key);
    if (pick && halo) halo.style.transform = `translate(${pick.dataset.x}px,${pick.dataset.y}px)`;
    const out = r.considered - r.feasible.length;
    field.querySelector('svg').setAttribute('aria-label', I.t('dk.d2.dots.aria', { considered: num(r.considered, 0), fit: num(r.feasible.length, 0), out: num(out, 0), set: setLabel(r.best.ids) }));
    const item = (cls, text) => `<span><i class="dk2-sw ${cls}"></i>${D.esc(text)}</span>`;
    field.querySelector('.dk2-dots-key').innerHTML = item('dk2-sw-pick', I.t('dk.demo.status.selected')) + (run !== null ? item('dk2-sw-run', I.t('dk.demo.h.runnerUp')) : '') +
      item('dk2-sw-fit', I.t('dk.d2.count', { label: I.t('dk.demo.status.feasible'), n: num(r.feasible.length, 0) })) +
      item('dk2-sw-out', I.t('dk.d2.count', { label: I.t('dk.d2.dots.out'), n: num(out, 0) }));
  });
  function readout(r, key) {
    const s = r && key !== null ? r.all.find(x => x.key === key) : null;
    const node = field && field.querySelector('.dk2-dots-read');
    if (!node) return;
    if (!s) { node.textContent = I.t('dk.d2.dots.hint'); return; }
    const status = s.key === r.best.key ? I.t('dk.demo.status.selected') : s.feasible ? I.t('dk.demo.status.feasible') : [...new Set(s.reasonCodes.map(c => kind(c.code)))].join(I.t('dk.model.sep.list'));
    node.innerHTML = D.esc(I.t('dk.d2.dots.read', { set: '\u0001', hours: hoursOf(s.hours), score: num(s.score, 2), status })).replace('\u0001', setHtml(s.ids));
  }
  function clearLit() {
    lit.forEach(n => n.classList.remove('dk2-lit'));
    lit.clear();
    litKey = null;
    readout(good(), null);
  }
  function light(key) {
    if (key === litKey) return;
    clearLit();
    const r = good();
    if (!r || key === null) return;
    litKey = key;
    const add = n => { n.classList.add('dk2-lit'); lit.add(n); };
    const dot = dots.get(key);
    if (dot) add(dot);
    document.querySelectorAll('.dk-lrow').forEach(li => { if (ladderKey(li) === key) add(li); });
    document.querySelectorAll(`#all tbody tr[data-ids="${key}"], #timeline .seg[data-ids="${key}"]`).forEach(add);
    readout(r, key);
  }
  const setupLight = safe('light', () => {
    document.addEventListener('pointerover', safe('light-over', event => {
      const t = event.target;
      if (!t || !t.closest) return;
      const hit = t.closest('.dk2-pt, .dk-lrow, #all tbody tr[data-ids], #timeline .seg[data-ids]');
      if (!hit) { if (litKey !== null) clearLit(); return; }
      light(hit.matches('.dk2-pt') ? hit.dataset.key : hit.matches('.dk-lrow') ? ladderKey(hit) : hit.dataset.ids);
    }));
    document.documentElement.addEventListener('mouseleave', () => clearLit());
  });

  /* ---------- 3. A preview of the click: point at the weight bar and see which set would lead there ---------- */
  let ghost = null;
  const setupGhost = safe('ghost', () => {
    const tl = $('timeline');
    if (!tl) return;
    ghost = el('div', 'dk2-ghost', '<span></span>');
    ghost.setAttribute('aria-hidden', 'true');
    ghost.hidden = true;
    tl.addEventListener('pointermove', safe('ghost-move', event => {
      const r = good();
      if (!r || event.pointerType === 'touch') return;
      const box = tl.getBoundingClientRect();
      if (!box.width) return;
      let share = (event.clientX - box.left) / box.width;
      if (RTL) share = 1 - share;
      let w = Math.round(100 * Math.min(1, Math.max(0, share)));
      // A click catches on a flip point that is a whole number (delight.js); the preview says what the click will do.
      const flips = r.segments.slice(0, -1).map(s => s.to);
      const hit = flips.find(f => Number.isInteger(+f.toFixed(6)) && Math.abs(w - f) <= 1 + 1e-6);
      if (hit !== undefined) w = Math.round(hit);
      const seg = r.segments.find(s => w > s.from + 1e-6 && w < s.to - 1e-6);
      const flip = flips.some(f => Math.abs(f - w) < 1e-6);
      if (w === Number($('weight').value) || (!seg && !flip)) { ghost.hidden = true; return; }
      if (ghost.parentNode !== tl) tl.append(ghost);
      const label = ghost.firstChild;
      label.innerHTML = flip ? D.esc(I.t('dk.d2.ghost.flip', { weight: pct(w) })) : D.esc(I.t('dk.d2.ghost.leads', { weight: pct(w), set: '\u0001' })).replace('\u0001', setHtml(seg.ids));
      ghost.hidden = false;
      const x = (RTL ? 1 - w / 100 : w / 100) * box.width, half = label.offsetWidth / 2;
      const center = Math.min(Math.max(x, half), Math.max(half, box.width - half));
      ghost.style.left = `${x}px`;
      label.style.transform = `translateX(${center - x - half}px)`;
    }));
    ['pointerleave', 'pointerdown'].forEach(name => tl.addEventListener(name, () => { ghost.hidden = true; }));
  });

  /* ---------- 4. The budget slider shows how many hours the selected plan needs: below that mark the choice has to change ---------- */
  let need = null;
  const setupNeed = safe('need', () => {
    const input = $('budget');
    if (!input) return;
    need = el('div', 'dk2-need', '<span class="dk2-need-track"><i></i></span><span class="dk2-need-mark"><em></em></span>');
    need.setAttribute('aria-hidden', 'true');
    input.insertAdjacentElement('afterend', need);
  });
  const updateNeed = safe('need-update', r => {
    if (!need) return;
    const hours = r ? r.best.hours : 0, max = Number($('budget').max) || 200;
    need.hidden = !(hours > 0);
    if (need.hidden) return;
    const ratio = Math.min(1, hours / max);
    need.style.setProperty('--p', String(+(ratio * 100).toFixed(3)));
    need.dataset.edge = ratio < 0.25 ? 'start' : ratio > 0.75 ? 'end' : '';
    need.querySelector('em').textContent = I.t('dk.d2.need.label', { hours: hoursOf(hours) });
    need.title = I.t('dk.d2.need.title');
  });

  /* ---------- 5. Each package carries the colour of its segment in the budget bar ---------- */
  const SWATCH = { A: '--c1', B: '--c3', C: '--c2', D: '--c4', E: '--c5', F: '--c6', G: '--c8', H: '--c7' }; // as app.js's PKG_COLOR
  const decorateSwatches = safe('swatches', () => {
    $('packages').querySelectorAll('tbody tr').forEach(tr => {
      const cell = tr.cells[0];
      if (!cell || cell.querySelector('.dk2-swatch')) return;
      const dot = el('i', 'dk2-swatch');
      dot.setAttribute('aria-hidden', 'true');
      dot.style.setProperty('--pc', `var(${SWATCH[tr.dataset.id] || '--c7'})`);
      cell.insertBefore(dot, cell.firstChild);
    });
  });

  /* ---------- 6. A number you change floats its own difference: +2 h, −0.5 ---------- */
  const setupNudge = safe('nudge', () => {
    const table = $('packages');
    const isNumber = t => t && t.matches && t.matches('input[type=number]');
    table.addEventListener('focusin', event => { if (isNumber(event.target)) event.target.dataset.dk2Was = event.target.value; });
    table.addEventListener('change', safe('nudge-change', event => {
      const input = event.target;
      if (!isNumber(input) || !canAnimate(input)) return;
      const was = input.dataset.dk2Was;
      input.dataset.dk2Was = input.value;
      if (was === undefined || was.trim() === '' || input.value.trim() === '') return;
      const diff = +(Number(input.value) - Number(was)).toFixed(2);
      if (!Number.isFinite(diff) || diff === 0) return;
      const sign = diff > 0 ? '+' : '−', amount = plain(Math.abs(diff));
      const box = input.getBoundingClientRect();
      const pill = el('div', 'dk2-nudge');
      pill.setAttribute('aria-hidden', 'true');
      pill.textContent = sign + (input.dataset.k === 'hours' ? hoursOf(Math.abs(diff)) : amount);
      pill.style.top = `${box.top}px`;
      document.body.append(pill);
      // The field can sit half outside a scrolled table; the pill always stays on screen.
      const half = pill.offsetWidth / 2 + 8, wide = document.documentElement.clientWidth;
      pill.style.left = `${Math.min(Math.max(box.left + box.width / 2, half), Math.max(half, wide - half))}px`;
      const a = pill.animate([{ opacity: 0, transform: 'translate(-50%, -60%) scale(.7)' }, { opacity: 1, transform: 'translate(-50%, -110%) scale(1)', offset: 0.25 }, { opacity: 0, transform: 'translate(-50%, -190%) scale(1)' }], { duration: 1000, easing: 'ease-out' });
      a.addEventListener('finish', () => pill.remove());
      a.addEventListener('cancel', () => pill.remove());
    }));
  });

  /* ---------- 7. When nothing fits, a small drawing and a kind sentence: an empty plan is an answer, not an error ---------- */
  let empty = null, emptyWas = false;
  const setupEmpty = safe('empty', () => {
    const slot = $('selected');
    if (!slot) return;
    empty = el('div', 'dk2-empty', svg('0 0 120 60', '<rect class="dk2-frame" x="2" y="38" width="116" height="20" rx="8"/><path class="dk2-tk" d="M26 38v6M50 38v6M74 38v6M98 38v6"/>', 'dk2-art dk2-empty-bar') + '<p></p>');
    empty.querySelector('svg').insertAdjacentHTML('beforeend', `<g transform="translate(41 -2) scale(.75)">${compass('', -75).replace(/^<svg[^>]*>|<\/svg>$/g, '')}</g>`);
    empty.hidden = true;
    slot.insertAdjacentElement('afterend', empty);
  });
  const updateEmpty = safe('empty-update', r => {
    if (!empty) return;
    const none = !!r && r.best.ids.length === 0;
    empty.hidden = !none;
    if (none) {
      empty.querySelector('p').textContent = I.t('dk.d2.empty.fit');
      const needle = empty.querySelector('.dk2-nd');
      if (!emptyWas && canAnimate(needle)) needle.animate([{ transform: 'rotate(-130deg)' }, { transform: 'rotate(-48deg)' }, { transform: 'rotate(-86deg)' }, { transform: 'rotate(-75deg)' }], { duration: 1100, easing: 'ease-out' });
    }
    emptyWas = none;
  });

  /* ---------- 8. A search with no match gets a magnifying glass that tilts, above the existing words ---------- */
  const LENS = svg('0 0 64 64', '<circle cx="26" cy="26" r="16"/><path d="M38.5 38.5 53 53" stroke-width="5"/><path d="M19.5 22.5c0-3.5 2.8-5.5 6.5-5.5s6 2 6 5c0 4-6 4.5-6 8.5" stroke-width="2.4"/><circle cx="26" cy="36.5" r="1.3" class="dk2-solid"/>', 'dk2-art dk2-lens');
  const decorateEmptyStations = safe('stations-empty', () => {
    const cell = document.querySelector('#stations td.empty');
    if (!cell || cell.querySelector('.dk2-lens')) return;
    cell.insertAdjacentHTML('afterbegin', LENS);
    const lens = cell.querySelector('.dk2-lens');
    if (canAnimate(lens)) lens.animate([{ transform: 'rotate(-14deg) scale(.8)', opacity: 0 }, { transform: 'rotate(6deg) scale(1.04)', opacity: 1, offset: 0.6 }, { transform: 'none' }], { duration: 700, easing: 'ease-out' });
  });

  /* ---------- 9. When an input needs a second look, a calm note where the results will return ---------- */
  let calm = null, calmWas = false;
  const setupCalm = safe('calm', () => {
    const results = $('results');
    if (!results) return;
    calm = el('div', 'dk2-calm', `${compass('dk2-calm-art', RTL ? -34 : 34)}<p></p>`);
    calm.hidden = true;
    results.insertAdjacentElement('beforebegin', calm);
  });
  const updateCalm = safe('calm-update', r => {
    if (!calm) return;
    calm.hidden = !!r;
    if (r) { calmWas = false; return; }
    calm.querySelector('p').textContent = I.t('dk.d2.calm');
    const needle = calm.querySelector('.dk2-nd');
    if (!calmWas && canAnimate(needle)) needle.animate([{ transform: 'rotate(0deg)' }, { transform: `rotate(${RTL ? -52 : 52}deg)` }, { transform: `rotate(${RTL ? -34 : 34}deg)` }], { duration: 900, easing: 'ease-out' });
    calmWas = true;
  });

  /* ---------- 10. The checks card gets a stamp once every check holds ---------- */
  let stamp = null, stampN = null, stampIO = null;
  const setupStamp = safe('stamp', () => {
    const list = $('checks');
    if (!list) return;
    stamp = el('div', 'dk2-stamp', `${svg('0 0 24 24', '<circle cx="12" cy="12" r="10" pathLength="1"/><path d="M7.2 12.6l3.1 3.1 6.5-6.9" pathLength="1"/>', 'dk2-art dk2-stamp-tick')}<span></span>`);
    stamp.setAttribute('aria-hidden', 'true');
    stamp.hidden = true;
    list.insertAdjacentElement('afterend', stamp);
  });
  const updateStamp = safe('stamp-update', r => {
    if (!stamp) return;
    const items = [...$('checks').children];
    const show = !!r && items.length > 0 && items.every(li => li.classList.contains('pass'));
    const was = !stamp.hidden;
    stamp.hidden = !show;
    if (!show) { stampN = null; return; }
    stamp.querySelector('span').textContent = I.t('dk.d2.stamp', { n: num(r.considered, 0) });
    if (!was || stampN !== r.considered) {
      stampN = r.considered;
      if (stampIO) stampIO.disconnect();
      stamp.classList.remove('dk2-stamped');
      if (lively()) stampIO = whenSeen(stamp, () => { void stamp.offsetWidth; stamp.classList.add('dk2-stamped'); }, 0.6);
    }
  });

  /* ---------- 11. Dead heat: a finish flag when the two leading sets score the same, and the flip tick clicks into place ---------- */
  let dead = null, deadWas = false, tickWas = null;
  const FLAG = svg('0 0 28 28', '<path d="M5 3v22"/><g class="dk2-flag"><path d="M5 4h18v12H5z"/><path class="dk2-solid" d="M5 4h6v6H5zM17 4h6v6h-6zM11 10h6v6h-6z"/></g>', 'dk2-art dk2-flag-art');
  const setupDead = safe('dead', () => {
    const slot = $('runner-up');
    if (!slot) return;
    dead = el('div', 'dk2-dead', `${FLAG}<p></p>`);
    dead.hidden = true;
    slot.insertAdjacentElement('afterend', dead);
  });
  const updateDead = safe('dead-update', r => {
    if (dead) {
      const tie = !!r && !!r.runnerUp && Math.abs(r.best.score - r.runnerUp.score) < 1e-9;
      dead.hidden = !tie;
      if (tie) {
        dead.querySelector('p').textContent = I.t('dk.d2.dead');
        if (!deadWas) play(dead, 'dk2-unfurl');
      }
      deadWas = tie;
    }
    // Landing exactly on a flip point (the slider catches there) makes its tick pulse once.
    const on = document.querySelector('#weight-ticks .tick.on');
    if (on && tickWas === false) ring(on.querySelector('i'));
    tickWas = !!on;
  });

  /* ---------- 12. Easter egg: click the compass in the title ---------- */
  const setupEgg = safe('egg', () => {
    const hero = document.querySelector('h1 .dk-hero');
    if (!hero) return;
    hero.classList.add('dk2-egg');
    const quips = [I.t('dk.d2.egg.1'), I.t('dk.d2.egg.2'), I.t('dk.d2.egg.3')];
    const quip = el('span', 'dk2-quip');
    quip.hidden = true;
    hero.append(quip);
    let n = 0, timer = 0;
    hero.addEventListener('click', safe('egg-click', () => {
      const face = hero.querySelector('svg');
      if (canAnimate(face)) face.animate([{ transform: 'rotate(0deg)' }, { transform: `rotate(${RTL ? -720 : 720}deg)` }], { duration: 1100, easing: 'cubic-bezier(.2,.9,.25,1)' });
      quip.textContent = quips[n % quips.length];
      n += 1;
      quip.hidden = false;
      clearTimeout(timer);
      timer = setTimeout(() => { quip.hidden = true; }, 3800);
    }));
  });

  /* ---------- 13. Exporting says so: the download starts quietly, so the page confirms it ---------- */
  const FILES = { 'export-md': 'don-kompas-brief.md', 'export-json': 'don-kompas-result.json' };
  const setupExport = safe('export', () => {
    Object.keys(FILES).forEach(id => {
      const button = $(id);
      if (button) button.addEventListener('click', safe('export-click', () => { say(I.t('dk.d2.export.started', { file: FILES[id] })); ring(button); }));
    });
  });

  /* ---------- 14. Weight bands you have visited get a tick, with a count underneath ---------- */
  let explore = null, seenSig = '', seen = new Set(), exploreDone = false;
  const setupExplore = safe('explore', () => {
    const hint = $('timeline-hint');
    if (!hint) return;
    explore = el('p', 'note dk2-explore');
    hint.insertAdjacentElement('afterend', explore);
  });
  const updateExplore = safe('explore-update', r => {
    if (!explore) return;
    if (!r) { explore.hidden = true; return; }
    // The bands depend on the packages and the budget, not on the weight: a new set of bands starts a fresh count.
    const sig = r.segments.map(s => `${s.key}:${s.from.toFixed(3)}`).join('|');
    if (sig !== seenSig) { seenSig = sig; seen = new Set(); exploreDone = false; }
    seen.add(r.best.key);
    const total = r.segments.length, done = seen.size >= total;
    explore.hidden = total < 2;
    [...$('timeline').querySelectorAll('.seg')].forEach((node, i) => {
      const s = r.segments[i];
      node.classList.toggle('dk2-seen', !!s && seen.has(s.key) && s.to - s.from >= 4);
    });
    if (explore.hidden) return;
    explore.textContent = done ? I.t('dk.d2.explore.all') : I.t('dk.d2.explore.count', { seen: num(seen.size, 0), total: num(total, 0) });
    explore.classList.toggle('dk2-done', done);
    if (done && !exploreDone) play(explore, 'dk2-pop');
    exploreDone = done;
  });

  /* ---------- 15. A prerequisite you add to the map draws its arrow; a new package pops in ---------- */
  let edgeSeen = null, nodeSeen = null;
  const drawArrows = safe('arrows', () => {
    const edges = [...document.querySelectorAll('#depmap .dm-edge')], nodes = [...document.querySelectorAll('#depmap .dm-node')];
    const edgeKeys = new Set(edges.map(e => `${e.dataset.from}>${e.dataset.to}`)), nodeKeys = new Set(nodes.map(n => n.dataset.id));
    if (edgeSeen && canAnimate(edges[0] || nodes[0])) {
      edges.forEach(e => {
        if (edgeSeen.has(`${e.dataset.from}>${e.dataset.to}`) || typeof e.getTotalLength !== 'function') return;
        const len = e.getTotalLength();
        e.animate([{ strokeDasharray: len, strokeDashoffset: len, opacity: 0.25 }, { strokeDasharray: len, strokeDashoffset: 0, opacity: 1 }], { duration: 560, easing: 'cubic-bezier(.3,.7,.2,1)' });
      });
      nodes.forEach(n => {
        if (nodeSeen.has(n.dataset.id)) return;
        n.querySelectorAll('circle:not(.dm-ring), text').forEach(part => {
          part.style.transformBox = 'fill-box';
          part.style.transformOrigin = 'center';
          part.animate([{ transform: 'scale(.3)', opacity: 0 }, { transform: 'scale(1.12)', opacity: 1, offset: 0.7 }, { transform: 'scale(1)' }], { duration: 480, easing: 'ease-out' });
        });
      });
    }
    edgeSeen = edgeKeys;
    nodeSeen = nodeKeys;
  });

  /* ---------- 16. When a button sends you to a field, the field pulses so you can find it ---------- */
  const setupLocator = safe('locator', () => {
    document.addEventListener('click', safe('locator-click', event => {
      const t = event.target;
      if (!t || !t.closest || !t.closest('[data-goto], [data-set-budget], [data-clear-filters], #add')) return;
      const now = document.activeElement;
      if (now && now !== document.body) ring(now);
    }));
  });

  /* ---------- 17. The package buttons get small icons that move when you press them ---------- */
  const ICONS = {
    add: '<path d="M8 3.2v9.6M3.2 8h9.6"/>',
    reset: '<g class="dk2-flip"><path d="M13 8a5 5 0 1 1-1.5-3.6"/><path d="M13.2 2.6v2.8h-2.8"/></g>',
    undo: '<g class="dk2-flip"><path d="M6 3.5 3 6.5l3 3"/><path d="M3.5 6.5h5.5a3.5 3.5 0 0 1 0 7H6"/></g>',
  };
  const setupButtons = safe('buttons', () => {
    Object.keys(ICONS).forEach(id => {
      const button = $(id);
      if (!button) return;
      button.classList.add('dk2-withico');
      button.insertAdjacentHTML('afterbegin', svg('0 0 16 16', ICONS[id], `dk2-art dk2-bi dk2-bi-${id}`));
    });
    const go = safe('button-motion', (id, frames, ms) => { const button = $(id), icon = button && button.querySelector('.dk2-bi'); if (canAnimate(icon)) icon.animate(frames, { duration: ms, easing: 'cubic-bezier(.2,.8,.2,1)' }); });
    if ($('reset')) $('reset').addEventListener('click', () => go('reset', [{ transform: 'rotate(0deg)' }, { transform: `rotate(${RTL ? 360 : -360}deg)` }], 620));
    if ($('add')) $('add').addEventListener('click', () => go('add', [{ transform: 'rotate(0deg) scale(1)' }, { transform: 'rotate(90deg) scale(1.4)', offset: 0.5 }, { transform: 'rotate(180deg) scale(1)' }], 460));
    if ($('undo')) $('undo').addEventListener('click', () => go('undo', [{ transform: 'translateX(0)' }, { transform: `translateX(${RTL ? 5 : -5}px)`, offset: 0.4 }, { transform: 'translateX(0)' }], 420));
  });

  /* ---------- 18. The browser tab carries the compass: its icon follows the weight, and while you are away the title says who leads ---------- */
  let iconTimer = 0, baseTitle = '';
  const tabIcon = w => 'data:image/svg+xml,' + encodeURIComponent(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><circle cx="24" cy="24" r="21" fill="#fff" stroke="#1f5e4f" stroke-width="4"/>' +
    `<g transform="rotate(${needleAngle(w).toFixed(1)} 24 24)"><path d="M24 7 30 24H18Z" fill="#1f5e4f"/><path d="M24 41 30 24H18Z" fill="#8a948f"/></g><circle cx="24" cy="24" r="3" fill="#fff" stroke="#1c2421" stroke-width="1.5"/></svg>`);
  const setupTab = safe('tab', () => {
    if (embedded) return;
    baseTitle = document.title;
    document.addEventListener('visibilitychange', safe('tab-title', () => {
      const r = good();
      document.title = document.hidden && r ? I.t('dk.d2.tab.away', { set: setLabel(r.best.ids) }) : baseTitle;
    }));
  });
  const updateTab = safe('tab-update', () => {
    if (embedded) return;
    clearTimeout(iconTimer);
    iconTimer = setTimeout(() => {
      const link = document.querySelector('link[rel~="icon"]');
      if (link && !document.hidden) link.href = tabIcon(Number($('weight').value));
    }, 220);
  });

  /* ---------- 19. A quiet greeting that fits the hour: no toast, nothing stored, never in the deck's frame ---------- */
  const HELLO_ICON = {
    sun: '<circle cx="8" cy="8" r="3"/><path d="M8 1.5v1.8M8 12.7v1.8M1.5 8h1.8M12.7 8h1.8M3.4 3.4l1.3 1.3M11.3 11.3l1.3 1.3M12.6 3.4l-1.3 1.3M4.7 11.3l-1.3 1.3"/>',
    dusk: '<path d="M3.2 11.5a4.8 4.8 0 0 1 9.6 0"/><path d="M1.5 11.5h13M4.5 14h7M8 3v1.8M2.9 6l1.3 1.1M13.1 6l-1.3 1.1"/>',
    moon: '<path d="M12.6 9.7A5.3 5.3 0 0 1 6.3 3.4a5.3 5.3 0 1 0 6.3 6.3z"/>',
  };
  const setupHello = safe('hello', () => {
    if (embedded) return;
    const anchor = document.querySelector('p.legend');
    if (!anchor) return;
    const now = new Date(), h = now.getHours();
    let icon = 'sun', text;
    if (h >= 23 || h < 5) { icon = 'moon'; text = I.t('dk.d2.hello.night'); }
    else if (h < 12) text = I.t('dk.d2.hello.morning');
    else if (h < 18) text = now.getDay() === 5 ? I.t('dk.d2.hello.friday') : I.t('dk.d2.hello.afternoon');
    else { icon = 'dusk'; text = I.t('dk.d2.hello.evening'); }
    const line = el('p', 'dk2-hello', `${svg('0 0 16 16', HELLO_ICON[icon], 'dk2-art dk2-hello-ico')}<span></span>`);
    line.lastChild.textContent = text;
    anchor.insertAdjacentElement('afterend', line);
  });

  /* ---------- 20. A sign-off at the end of the page, with the compass coming to rest and a way back up ---------- */
  const setupEnd = safe('end', () => {
    const page = document.querySelector('main.page');
    if (!page) return;
    const end = el('div', 'dk2-end', `${compass('dk2-end-art', 0)}<p></p><button type="button" class="ghost dk2-top">${svg('0 0 16 16', '<path d="M8 13V3.2M3.6 7.4 8 3l4.4 4.4"/>', 'dk2-art dk2-up')}<span></span></button>`);
    end.querySelector('p').textContent = I.t('dk.d2.end');
    end.querySelector('.dk2-top span').textContent = I.t('dk.d2.end.top');
    page.append(end);
    whenSeen(end, () => { if (lively()) { end.classList.add('dk2-in'); setTimeout(() => end.classList.remove('dk2-in'), 2000); } }, 0.7);
    end.querySelector('.dk2-top').addEventListener('click', safe('back-to-top', () => {
      window.scrollTo({ top: 0, behavior: still() ? 'auto' : 'smooth' });
      // A button that scrolls should also move focus, or the next Tab would drop a keyboard reader back at the bottom.
      const title = document.querySelector('h1');
      if (title) { title.setAttribute('tabindex', '-1'); title.focus({ preventScroll: true }); }
    }));
  });

  /* ---------- the single hook: run after every render app.js does ---------- */
  const afterRender = safe('after-render', () => {
    const r = good();
    clearLit();
    updateDots(r);
    updateNeed(r);
    decorateSwatches();
    updateEmpty(r);
    updateCalm(r);
    updateStamp(r);
    updateDead(r);
    updateExplore(r);
    drawArrows();
    updateTab();
  });

  setupDots();
  setupLight();
  setupGhost();
  setupNeed();
  setupNudge();
  setupEmpty();
  setupCalm();
  setupStamp();
  setupDead();
  setupEgg();
  setupExport();
  setupExplore();
  setupLocator();
  setupButtons();
  setupTab();
  setupHello();
  setupEnd();
  document.addEventListener('don:render', () => afterRender());
  // Stations are re-rendered by app.js on every filter change; the empty state is decorated whenever the table is replaced.
  if ($('stations')) new MutationObserver(() => decorateEmptyStations()).observe($('stations'), { childList: true });
  afterRender();
  decorateEmptyStations();
})();
