/* BuurtSynergie simulation delight layer, second batch. Presentation and interaction only: it reads the model's results through
   window.BuurtDemo and the DOM that app.js renders, and never changes a number, a check, an assumption or an export.
   Loads after sim-delight.js. Everything lives under the bs2- prefix; each feature is wrapped so one failure never breaks the demo.
   Where sim-delight.js already links a company across the page (data-bs-co), the new pictures simply join in.
   In the deck's frame the page stays calm: no page-level chrome, no title or icon changes, nothing stored. */
(function () {
  'use strict';
  const W = window, doc = document;
  const errors = [];
  W.BuurtSim2 = { errors };
  if (!W.Draft || !W.Draft.i18n || !W.BuurtDemo || !W.BuurtModel) return;
  const D = W.Draft, I = D.i18n, M = W.BuurtModel;
  const $ = id => doc.getElementById(id);
  const safe = (name, fn) => { try { return fn(); } catch (error) { errors.push(`${name}: ${error && error.message}`); return undefined; } };
  const mq = W.matchMedia ? W.matchMedia('(prefers-reduced-motion: reduce)') : null;
  const reduced = () => !!(mq && mq.matches);
  const rtl = I.dir === 'rtl';
  const embedded = (() => { try { return W.self !== W.top; } catch (error) { return true; } })();
  const htmlEl = (tag, cls, html) => {
    const el = doc.createElement(tag);
    if (cls) el.className = cls;
    if (html !== undefined) el.innerHTML = html;
    return el;
  };
  const coColor = i => `var(--c${(i % 8) + 1})`;
  const state = () => { const demo = W.BuurtDemo; return demo && demo.result ? { r: demo.result, inp: demo.inputs } : null; };
  // Times and ranges keep their left-to-right order inside right-to-left sentences.
  const iso = text => (rtl ? `⁦${text}⁩` : text);
  const pctOf = steps => `${(Math.max(0, Math.min(M.STEPS, steps)) / M.STEPS * 100).toFixed(3)}%`;
  const clampStep = s => Math.max(0, Math.min(M.STEPS, Math.round(s)));
  const stepTime = s => I.digits(M.timeLabel(clampStep(s)));
  // Restart a one-shot CSS animation by toggling its class.
  const replay = (el, cls, ms) => {
    el.classList.remove(cls);
    void el.getBoundingClientRect();
    el.classList.add(cls);
    clearTimeout(el._b2);
    el._b2 = setTimeout(() => el.classList.remove(cls), ms);
  };
  const S = { kindSig: null, capFit: null, fromCap: false, iconFit: null, skySig: null, idx: -1 };
  let obs = null;

  /* ---------- 1. A 24-hour strip in step 2: where the flexible load runs now, and where it would move to ---------- */
  const strip = { root: null, target: null };
  function buildStrip() {
    const anchor = $('flex-status');
    if (!anchor) return;
    const axis = [0, 6, 12, 18, 24].map(h => `<span style="--at:${h / 24 * 100}%">${I.digits(String(h).padStart(2, '0'))}</span>`).join('');
    const root = htmlEl('div', 'bs2-strip',
      '<span class="bs2-ovl" hidden></span>' +
      '<div class="bs2-lane"><span class="bs2-cap"></span><span class="bs2-track"><i class="bs2-blk v"></i></span></div>' +
      '<div class="bs2-lane"><span class="bs2-cap"></span><span class="bs2-track"><i class="bs2-blk l"></i></span></div>' +
      `<div class="bs2-axis">${axis}</div>`);
    root.setAttribute('aria-hidden', 'true');
    anchor.insertAdjacentElement('beforebegin', root);
    strip.root = root;
  }
  function syncStrip(ctx) {
    const root = strip.root;
    if (!root) return;
    const f = ctx.r.flex;
    const idle = !f.error && !(f.perStepKw > 0);
    const okLen = f.length > 0 && f.from >= 0 && f.to <= M.STEPS;
    root.style.setProperty('--co', coColor(f.company));
    root.classList.toggle('bs2-bad', !!f.error);
    root.classList.toggle('bs2-idle', idle);
    const wins = [[f.from, f.from + f.length], [f.target, f.target + f.length]];
    root.querySelectorAll('.bs2-lane').forEach((lane, k) => {
      const [a, b] = wins[k], lo = Math.max(0, a), hi = Math.min(M.STEPS, b);
      const blk = lane.querySelector('.bs2-blk');
      blk.hidden = !(okLen && hi > lo);
      blk.style.setProperty('--s', pctOf(lo));
      blk.style.setProperty('--w', pctOf(hi - lo));
      const vars = { range: iso(`${stepTime(a)}–${stepTime(b)}`) };
      // Nothing is moving (or the model refuses the window): the second lane only shows where it would go.
      lane.querySelector('.bs2-cap').textContent = k === 0 ? I.t('bs.d2.strip.now', vars) : idle || f.error ? I.t('bs.d2.strip.would', vars) : I.t('bs.d2.strip.then', vars);
    });
    // Where two windows overlap (the one input the model refuses), a hatched column runs through both lanes.
    const ovl = root.querySelector('.bs2-ovl');
    const o0 = Math.max(f.from, f.target), o1 = Math.min(f.to, f.target + f.length);
    ovl.hidden = !(f.errorCode === 'flexOverlap' && o1 > o0);
    ovl.style.setProperty('--s', pctOf(o0));
    ovl.style.setProperty('--w', pctOf(o1 - o0));
    // The landing block settles with a small bounce when its start time changes.
    if (strip.target !== null && strip.target !== f.target && !ctx.initial && !reduced()) replay(root.querySelector('.bs2-blk.l'), 'bs2-land', 700);
    strip.target = f.target;
    if (!root.classList.contains('bs2-anim')) requestAnimationFrame(() => root.classList.add('bs2-anim'));
  }

  /* ---------- 2. Little clocks beside the hour fields: the hands show the time the model reads, the short way round ---------- */
  const clocks = [];
  function wrapField(input, cls) {
    const wrap = htmlEl('span', `bs2-fld${cls ? ` ${cls}` : ''}`);
    input.parentNode.insertBefore(wrap, input);
    wrap.appendChild(input);
    return wrap;
  }
  function buildClocks() {
    ['flex-from', 'flex-to', 'flex-target'].forEach(id => {
      const input = $(id);
      if (!input || !input.parentNode) return;
      const wrap = wrapField(input, 'bs2-time');
      const chip = htmlEl('span', 'bs2-clk', '<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle class="face" cx="10" cy="10" r="8.6"/><line class="hh" x1="10" y1="10" x2="10" y2="5.8"/><line class="mm" x1="10" y1="10" x2="10" y2="3.8"/></svg><b></b>');
      chip.setAttribute('aria-hidden', 'true');
      wrap.appendChild(chip);
      clocks.push({ input, chip, hour: chip.querySelector('.hh'), min: chip.querySelector('.mm'), label: chip.querySelector('b'), ah: 0, am: 0, step: null });
    });
  }
  function syncClocks() {
    clocks.forEach(c => {
      const v = Number(c.input.value);
      const ok = c.input.value !== '' && Number.isFinite(v) && v >= 0 && v <= 24;
      c.chip.classList.toggle('bs2-off', !ok);
      if (!ok) return;
      const step = Math.round(v * 4);
      if (step === c.step) return;
      c.step = step;
      const hh = Math.floor(step / 4), mm = (step % 4) * 15;
      const way = (cur, to) => cur + ((((to - cur) % 360) + 540) % 360 - 180);
      c.ah = way(c.ah, ((hh % 12) + mm / 60) * 30);
      c.am = way(c.am, mm * 6);
      c.hour.style.transform = `rotate(${c.ah}deg)`;
      c.min.style.transform = `rotate(${c.am}deg)`;
      c.label.textContent = I.digits(M.timeLabel(step));
    });
  }

  /* ---------- 3. A small picture in each figure card: the day with its limit, the hours over, the peaks added up, the move ---------- */
  function thumbPeak(r) {
    const Wd = 240, Ht = 34, x = i => 3 + (Wd - 6) * i / M.STEPS;
    const top = Math.max(r.peak, r.cap, 1) * 1.1, y = v => Ht - 3 - (Ht - 8) * Math.max(0, v) / top;
    const line = r.group.map((v, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(v).toFixed(1)}L${x(i + 1).toFixed(1)},${y(v).toFixed(1)}`).join('');
    const over = D.areaPaths(r.group, r.group.map(() => r.cap), x, y).map(points => `<polygon points="${points}"/>`).join('');
    const mx = (x(r.peakStep) + x(r.peakStep + 1)) / 2;
    return `<svg class="${r.maxExcess <= 1e-9 ? 'fit' : ''}" viewBox="0 0 ${Wd} ${Ht}" focusable="false"><g class="ov">${over}</g><line class="lim" x1="3" x2="${Wd - 3}" y1="${y(r.cap).toFixed(1)}" y2="${y(r.cap).toFixed(1)}"/><path class="ln" d="${line}"/><circle class="pk" cx="${mx.toFixed(1)}" cy="${y(r.peak).toFixed(1)}" r="3"/></svg>`;
  }
  function thumbExcess(r) {
    const runs = [];
    let s = -1;
    r.group.forEach((v, i) => {
      const o = v > r.cap + 1e-9;
      if (o && s < 0) s = i;
      if ((!o || i === M.STEPS - 1) && s >= 0) { runs.push([s, o ? i + 1 : i]); s = -1; }
    });
    const cells = runs.map(([a, b]) => `<i style="--s:${pctOf(a)};--w:${pctOf(b - a)}"></i>`).join('');
    const ticks = [6, 12, 18].map(h => `<u style="--at:${h / 24 * 100}%"></u>`).join('');
    return `<span class="bs2-ex${runs.length ? '' : ' ok'}">${ticks}${cells}</span>`;
  }
  function thumbDiversity(r) {
    const own = r.originalCompanyPeaks, sum = own.reduce((a, b) => a + b, 0) || 1;
    const segs = own.map((v, i) => `<i style="width:${(v / sum * 100).toFixed(2)}%;background:${coColor(i)}"></i>`).join('');
    const g = Math.min(100, r.originalPeak / sum * 100);
    return `<span class="bs2-dv"><span class="bs2-dv-cap">${D.esc(I.t('bs.d2.div.own'))}</span><span class="bs2-dv-bar">${segs}</span>` +
      `<span class="bs2-dv-cap">${D.esc(I.t('bs.d2.div.together'))}</span><span class="bs2-dv-bar"><i class="g" style="width:${g.toFixed(2)}%"></i>${g < 99.95 ? `<i class="gap" style="width:${(100 - g).toFixed(2)}%"></i>` : ''}</span></span>`;
  }
  function thumbMoved(r) {
    const f = r.flex, ok = !f.error && f.length > 0, idle = !ok || !(f.perStepKw > 0);
    const blk = (cls, a, b) => `<i class="bs2-blk ${cls}" style="--s:${pctOf(a)};--w:${pctOf(b - a)}"></i>`;
    return `<span class="bs2-mini${idle ? ' bs2-idle' : ''}" style="--co:${coColor(f.company)}">${ok ? blk('v', f.from, f.to) + blk('l', f.target, f.target + f.length) : ''}</span>`;
  }
  function syncThumbs(ctx) {
    const box = $('metrics');
    if (!box) return;
    const r = ctx.r;
    box.querySelectorAll(':scope > .metric').forEach(card => {
      if (card.querySelector('.bs2-thumb')) return;
      const k = card.querySelector('b[data-k]');
      const key = k && k.dataset.k;
      const html = { peak: thumbPeak, excess: thumbExcess, diversity: thumbDiversity, moved: thumbMoved }[key];
      if (!html) return;
      const thumb = htmlEl('div', `bs2-thumb bs2-th-${key}${ctx.animate ? ' bs2-in' : ''}`, html(r));
      thumb.setAttribute('aria-hidden', 'true');
      const why = card.querySelector('details.why');
      if (why) why.insertAdjacentElement('beforebegin', thumb); else card.appendChild(thumb);
    });
  }

  /* ---------- 4. A pictogram for each company, which moves a little when you point at the row ---------- */
  const ICONS = {
    workshop: '<path d="M2 13.6h12"/><path d="M3.2 13.6V8.4l3 2v-2l3 2v3.2"/><path d="M11 13.6V3.6h2.2v10"/><circle class="puff" cx="12.1" cy="2.2" r="1"/>',
    cold: '<g class="spin"><path d="M8 1.8v12.4M2.6 4.9l10.8 6.2M2.6 11.1l10.8-6.2"/><path d="M6.5 3.2 8 4.6l1.5-1.4M6.5 12.8 8 11.4l1.5 1.4"/></g>',
    office: '<rect x="3.6" y="2.2" width="8.8" height="11.6" rx="1.2"/><path class="win" d="M6.3 5.2h.01M9.7 5.2h.01M6.3 7.9h.01M9.7 7.9h.01M6.3 10.6h.01M9.7 10.6h.01"/><path d="M7.1 13.8v-1.7h1.8v1.7"/>',
    depot: '<rect x="2.2" y="4.6" width="9.8" height="7.2" rx="1.6"/><path d="M14 7v2.4"/><path class="bolt" d="M8.3 5.9 5.8 8.7h1.8l-.6 2.3 2.7-3.1H7.9z"/>',
    home: '<path d="M2.6 13.4V7.8L8 3.4l5.4 4.4v5.6z"/><path d="M6.9 13.4v-3h2.2v3"/>',
  };
  const ICON_BY_INDEX = ['workshop', 'cold', 'office', 'depot'];
  function syncIcons(ctx) {
    const built = ctx.r.kind !== 'uploaded';
    [['companies', 'tbody tr'], ['split', 'tbody tr:not(.total)']].forEach(([id, rows]) => {
      const table = $(id);
      if (!table) return;
      table.querySelectorAll(rows).forEach((tr, i) => {
        const cell = tr.firstElementChild;
        if (!cell || cell.querySelector('.bs2-ico')) return;
        const key = built && ICON_BY_INDEX[i] ? ICON_BY_INDEX[i] : 'home';
        const ico = htmlEl('span', 'bs2-ico', `<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false">${ICONS[key]}</svg>`);
        ico.style.color = coColor(i);
        ico.setAttribute('aria-hidden', 'true');
        cell.insertBefore(ico, cell.firstChild);
      });
    });
  }

  /* ---------- 5. A day-shape under each company name: the same scale for all, a line at the group's peak ---------- */
  function syncSparks(ctx) {
    const table = $('companies');
    if (!table) return;
    const r = ctx.r;
    const top = Math.max(1, ...r.base.map(p => Math.max(...p)));
    const Wd = 108, Ht = 22, x = i => 2 + (Wd - 4) * i / M.STEPS, y = v => Ht - 2 - (Ht - 5) * Math.max(0, v) / top;
    table.querySelectorAll('tbody tr').forEach((tr, i) => {
      const cell = tr.firstElementChild;
      if (!cell || cell.querySelector('.bs2-spark') || !r.base[i]) return;
      const v = r.base[i];
      const line = v.map((a, s) => `${s ? 'L' : 'M'}${x(s).toFixed(1)},${y(a).toFixed(1)}L${x(s + 1).toFixed(1)},${y(a).toFixed(1)}`).join('');
      const px = (x(r.originalPeakStep) + x(r.originalPeakStep + 1)) / 2;
      const spark = htmlEl('span', 'bs2-spark', `<svg viewBox="0 0 ${Wd} ${Ht}" aria-hidden="true" focusable="false"><path class="fl" d="${line}L${x(M.STEPS).toFixed(1)},${Ht - 2}L${x(0).toFixed(1)},${Ht - 2}Z"/><line class="pkl" x1="${px.toFixed(1)}" x2="${px.toFixed(1)}" y1="1" y2="${Ht - 1}"/><path class="ln" d="${line}"/><circle cx="${px.toFixed(1)}" cy="${y(v[r.originalPeakStep]).toFixed(1)}" r="2.2"/></svg>`);
      spark.style.color = coColor(i);
      spark.setAttribute('aria-hidden', 'true');
      cell.appendChild(spark);
    });
  }

  /* ---------- 6. Small illustrations in the section headings; they play once when the section comes into view, and again when you point at them ---------- */
  const HEAD = {
    'h-group': '<path class="lim" d="M1.5 5.2h21"/><path class="b" style="--i:0" d="M2.8 20.2v-7.4h5.2v7.4"/><path class="b" style="--i:1" d="M9.4 20.2V8.6h5.2v11.6"/><path class="b" style="--i:2" d="M16 20.2v-6.6h5.2v6.6"/><path d="M1.5 20.2h21"/>',
    'h-flex': '<rect class="v" x="1.6" y="7.6" width="6.6" height="8.8" rx="1.4"/><rect class="l" x="15.8" y="7.6" width="6.6" height="8.8" rx="1.4"/><path class="arc" pathLength="1" d="M10.2 12h4.4"/><path class="hd" d="M12.8 9.6l2.4 2.4-2.4 2.4"/>',
    'h-day': '<path d="M3 3.5v17h18"/><path class="ln" pathLength="1" d="M5.6 15.6l3.6-4.6 3 2.8 3.4-6.4 3.4 3"/>',
    'h-split': '<path class="hl" d="M11.3 3.8a8.2 8.2 0 0 0 0 16.4z"/><path class="hr" d="M12.7 3.8a8.2 8.2 0 0 1 0 16.4z"/>',
    'h-context': '<path d="M3 21.4h18"/><g class="pin"><path d="M12 19.6s-6-5.2-6-9.8a6 6 0 0 1 12 0c0 4.6-6 9.8-6 9.8z"/><circle cx="12" cy="9.8" r="2.2"/></g>',
  };
  function buildHeadings() {
    const io = !embedded && !reduced() && W.IntersectionObserver ? new IntersectionObserver(entries => entries.forEach(e => {
      if (!e.isIntersecting) return;
      io.unobserve(e.target);
      replay(e.target, 'play', 1800);
    }), { threshold: 0.9 }) : null;
    Object.keys(HEAD).forEach(id => {
      const h = $(id);
      if (!h || h.querySelector('.bs2-hico')) return;
      const ico = htmlEl('span', `bs2-hico${id === 'h-flex' ? ' flip' : ''}`, `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">${HEAD[id]}</svg>`);
      ico.setAttribute('aria-hidden', 'true');
      h.insertBefore(ico, h.firstChild);
      if (io) io.observe(ico);
      h.addEventListener('pointerenter', () => safe('headings', () => { if (!reduced()) replay(ico, 'play', 1800); }));
    });
  }

  /* ---------- 7. Pointing at a table cell lights its whole column ---------- */
  const rulers = [];
  function setupRuler() {
    ['companies', 'split'].forEach(id => {
      const table = $(id);
      if (!table) return;
      const run = { table, col: -1 };
      const clear = () => { table.querySelectorAll('.bs2-col').forEach(c => c.classList.remove('bs2-col')); run.col = -1; };
      run.mark = i => { table.querySelectorAll('tr').forEach(tr => { const c = tr.children[i]; if (c) c.classList.add('bs2-col'); }); run.col = i; };
      table.addEventListener('pointerover', e => safe('ruler', () => {
        if (e.pointerType === 'touch') return;
        const cell = e.target.closest ? e.target.closest('td, th') : null;
        if (!cell || !table.contains(cell) || cell.cellIndex === run.col) return;
        clear();
        run.mark(cell.cellIndex);
      }));
      table.addEventListener('pointerleave', () => safe('ruler', clear));
      rulers.push(run);
    });
  }
  // The tables are redrawn on every change; a column under a resting pointer is lit again.
  function syncRuler() {
    rulers.forEach(run => { if (run.col >= 0 && run.table.matches(':hover')) run.mark(run.col); else run.col = -1; });
  }

  /* ---------- 8. No rate yet: the euro columns have a place waiting for them, and a way to the field ---------- */
  let emptyCard = null;
  function buildEmpty() {
    const table = $('split');
    const scroll = table && table.closest('.table-scroll');
    if (!scroll) return;
    emptyCard = htmlEl('div', 'bs2-empty',
      '<svg viewBox="0 0 72 48" aria-hidden="true" focusable="false"><rect class="g" x="2" y="6" width="26" height="6" rx="3"/><rect class="g" x="2" y="19" width="26" height="6" rx="3"/><rect class="g" x="2" y="32" width="26" height="6" rx="3"/>' +
      '<rect class="g" x="34" y="6" width="14" height="6" rx="3"/><rect class="g" x="34" y="19" width="14" height="6" rx="3"/><rect class="g" x="34" y="32" width="14" height="6" rx="3"/>' +
      '<g class="coin"><circle cx="61" cy="12" r="9"/><path d="M64 8.4a4.6 4.6 0 1 0 0 7.2M56.6 11h6M56.6 13.4h6"/></g></svg>' +
      `<div class="bs2-empty-text"><strong>${D.esc(I.t('bs.d2.rate.title'))}</strong><span>${D.esc(I.t('bs.d2.rate.body'))}</span></div>` +
      `<button type="button" class="ghost">${D.esc(I.t('bs.d2.rate.go'))}</button>`);
    scroll.insertAdjacentElement('afterend', emptyCard);
    emptyCard.querySelector('button').addEventListener('click', () => safe('empty', () => {
      const rate = $('rate');
      if (!rate) return;
      rate.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'center' });
      rate.focus({ preventScroll: true });
      const wrap = rate.closest('.bs2-fld');
      if (wrap && !reduced()) replay(wrap, 'bs2-ping', 1700);
    }));
  }
  function syncEmpty(ctx) {
    if (!emptyCard) return;
    const none = ctx.r.rate === null;
    if (none && emptyCard.hidden && !ctx.initial && !reduced()) replay(emptyCard, 'bs2-pop', 700);
    emptyCard.hidden = !none;
  }

  /* ---------- 9. A calm note when the settings move nothing ---------- */
  let idleNote = null;
  function buildIdle() {
    const status = $('flex-status');
    if (!status) return;
    idleNote = htmlEl('p', 'bs2-idle-note note',
      `<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path class="z1" d="M3 4h4l-4 5h4"/><path class="z2" d="M9.5 9h3.2l-3.2 4h3.2"/><path class="z3" d="M14.5 14h2.4l-2.4 3h2.4"/></svg><span>${D.esc(I.t('bs.d2.idle.note'))}</span>`);
    idleNote.hidden = true;
    status.insertAdjacentElement('afterend', idleNote);
  }
  function syncIdle(ctx) {
    if (!idleNote) return;
    const f = ctx.r.flex;
    const idle = !f.error && !(f.perStepKw > 0);
    if (idle && idleNote.hidden && !ctx.initial && !reduced()) replay(idleNote, 'bs2-slide', 600);
    idleNote.hidden = !idle;
  }

  /* ---------- 10. The rate field: a euro sign, a check that draws itself when the rate is usable, one small shake when it is not ---------- */
  let rateFld = null;
  function buildRate() {
    const input = $('rate');
    if (!input || !input.parentNode) return;
    const wrap = wrapField(input, 'bs2-money');
    wrap.insertAdjacentHTML('afterbegin', '<span class="bs2-eur" aria-hidden="true">€</span>');
    wrap.insertAdjacentHTML('beforeend', '<svg class="bs2-valid-mark" viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle cx="10" cy="10" r="8.5" pathLength="1"/><path d="M6 10.5l2.8 2.8L14.2 7.4" pathLength="1"/></svg>');
    rateFld = { input, wrap, good: false, bad: false };
  }
  function syncRate() {
    const f = rateFld;
    if (!f) return;
    const bad = f.input.getAttribute('aria-invalid') === 'true';
    const good = !bad && f.input.value.trim() !== '' && M.parseRate(f.input.value) !== null;
    if (good !== f.good) { f.wrap.classList.toggle('bs2-valid', good); f.good = good; }
    if (bad && !f.bad && !reduced()) replay(f.wrap, 'bs2-shake', 520);
    f.bad = bad;
  }

  /* ---------- 11. The limit slider clicks into place when it passes the group peak: a ring at the tick, and a short buzz on a touch screen ---------- */
  let ping = null;
  function buildDetent() {
    const cap = $('cap');
    if (!cap) return;
    const host = cap.closest('.bs-range') || cap.parentNode;
    ping = htmlEl('span', 'bs2-detent');
    ping.setAttribute('aria-hidden', 'true');
    host.appendChild(ping);
    // Noted in the capture phase, before app.js redraws, so the redraw can tell the slider moved it.
    doc.addEventListener('input', e => { if (e.target === cap) S.fromCap = true; }, true);
  }
  function syncDetent(ctx) {
    const cap = $('cap');
    if (!ping || !cap) return;
    const fit = Number(ctx.inp.cap) >= ctx.r.peak - 1e-9;
    const min = Number(cap.min), max = Number(cap.max), p = (ctx.r.peak - min) / (max - min);
    if (S.fromCap && S.capFit !== null && fit !== S.capFit && p >= 0 && p <= 1) {
      ping.style.setProperty('--bs2-p', p.toFixed(4));
      if (!reduced()) replay(ping, 'bs2-on', 800);
      if (!embedded && !reduced()) {
        try { if (navigator.vibrate && W.matchMedia('(pointer: coarse)').matches) navigator.vibrate(8); } catch (error) { /* not every browser buzzes */ }
      }
    }
    S.fromCap = false;
    S.capFit = fit;
  }

  /* ---------- 12. The upload area: a sheet that lifts while a file is dragged over, and wears a tick or a question mark afterwards ---------- */
  let sheetHost = null;
  function buildSheet() {
    const zone = $('dropzone');
    if (!zone) return;
    zone.classList.add('bs2-dz');
    zone.insertAdjacentHTML('beforeend', '<span class="bs2-sheet" aria-hidden="true"><svg viewBox="0 0 32 40" focusable="false"><path class="pg" d="M5 3h15l7 7v27H5z"/><path class="pg" d="M20 3v7h7"/><path class="rw" d="M9 17h14M9 22h14M9 27h14M9 32h8"/><g class="ok"><circle cx="24" cy="32" r="7"/><path pathLength="1" d="M20.6 32l2.5 2.5 4.3-4.8"/></g><g class="no"><circle cx="24" cy="32" r="7"/><path d="M24 28.4v4.4M24 35.4h.01"/></g></svg></span>');
    sheetHost = zone;
  }
  function syncSheet() {
    if (!sheetHost) return;
    const status = $('csv-status'), text = status ? status.textContent : '';
    const lead = I.t('bs.demo.csv.notLoaded', { reason: '\u0001' }).split('\u0001')[0];
    const failed = !!text && text.indexOf(lead) === 0;
    const loaded = !failed && $('scenario') && $('scenario').value === 'uploaded';
    sheetHost.classList.toggle('bs2-failed', failed);
    sheetHost.classList.toggle('bs2-loaded', !!loaded);
  }

  /* ---------- 13. Which profiles the chart shows, written next to its title ---------- */
  let pill = null;
  function buildPill() {
    const h = $('h-day');
    if (!h) return;
    const row = htmlEl('div', 'bs2-prov', '<span class="bs2-pill"></span>');
    h.insertAdjacentElement('afterend', row);
    pill = row.firstElementChild;
  }
  function syncPill(ctx) {
    if (!pill) return;
    const sel = $('scenario'), opt = sel && sel.selectedOptions[0];
    const text = opt ? opt.textContent : '';
    const up = ctx.r.kind === 'uploaded';
    const sig = `${up}|${text}`;
    if (pill.dataset.sig === sig) return;
    const first = pill.dataset.sig === undefined;
    pill.dataset.sig = sig;
    pill.textContent = text;
    pill.title = up ? I.t('bs.d2.pill.uploaded') : I.t('bs.d2.pill.authored');
    pill.classList.toggle('up', up);
    if (!first && !reduced()) replay(pill, 'bs2-flip', 600);
  }

  /* ---------- 14. The tab title and icon say how the day looks, so the answer is visible from another tab ---------- */
  const iconUrl = fits => {
    const mark = fits ? '<path d="M21.2 24l2 2 3.6-4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>' : '<path d="M24 20.6v4M24 27.2h.01" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>';
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#1f5e4f"/><path d="M18.5 4 8.5 18h6.5l-2 10 10.5-15h-6.5l1.5-9z" fill="#f6f5f0"/><circle cx="24" cy="24" r="8" fill="#f6f5f0"/><circle cx="24" cy="24" r="6.2" fill="${fits ? '#2e6b39' : '#a8372a'}"/>${mark}</svg>`;
    return `data:image/svg+xml,${encodeURIComponent(svg)}`;
  };
  function syncTitle(ctx) {
    if (embedded) return;
    const r = ctx.r, fits = r.maxExcess <= 1e-9;
    const status = fits ? I.t('bs.d2.tab.fit', { peak: I.num(r.peak) }) : I.t('bs.d2.tab.over', { peak: I.num(r.peak), over: I.num(r.maxExcess) });
    const title = `BuurtSynergie · ${status}`;
    if (doc.title !== title) doc.title = title;
    if (S.iconFit !== fits) {
      S.iconFit = fits;
      const link = doc.querySelector('link[rel~="icon"]');
      if (link) { link.type = 'image/svg+xml'; link.href = iconUrl(fits); }
    }
  }

  /* ---------- 15. Where you are on the page: a hairline of progress everywhere, and on wide screens a rail of the five sections ---------- */
  const rail = { prog: null, nav: null, stops: [], secs: [], tick: false };
  function jump(id) {
    const h = $(id);
    if (!h) return;
    h.tabIndex = -1;
    h.focus({ preventScroll: true });
    h.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'start' });
  }
  function updateRail() {
    rail.tick = false;
    const root = doc.documentElement;
    const p = Math.min(1, Math.max(0, W.scrollY / Math.max(1, root.scrollHeight - W.innerHeight)));
    rail.prog.style.transform = `scaleX(${p.toFixed(4)})`;
    const line = W.innerHeight * 0.35;
    const rects = rail.secs.map(s => s.getBoundingClientRect());
    let idx = -1;
    rects.forEach((rc, i) => { if (rc.top <= line) idx = i; });
    if (idx !== S.idx) {
      S.idx = idx;
      rail.stops.forEach((b, i) => {
        if (i === idx) b.setAttribute('aria-current', 'location'); else b.removeAttribute('aria-current');
        b.classList.toggle('bs2-seen', i < idx);
      });
    }
    let fill = 0;
    if (idx >= 0) {
      const next = idx < rects.length - 1 ? rects[idx + 1].top : rects[idx].bottom;
      const frac = Math.min(1, Math.max(0, (line - rects[idx].top) / Math.max(1, next - rects[idx].top)));
      fill = Math.min(rects.length - 1, idx + frac) * 44;
    }
    rail.nav.style.setProperty('--bs2-fill', `${fill.toFixed(1)}px`);
  }
  function buildRail() {
    if (embedded) return;
    const heads = ['h-group', 'h-flex', 'h-day', 'h-split', 'h-context'].map($).filter(Boolean);
    if (heads.length < 2) return;
    rail.prog = htmlEl('div', 'bs2-prog');
    rail.prog.setAttribute('aria-hidden', 'true');
    rail.nav = htmlEl('nav', 'bs2-rail');
    rail.nav.setAttribute('aria-label', I.t('bs.d2.rail.label'));
    heads.forEach(h => {
      const label = (h.querySelector('[data-i18n]') || h).textContent.trim();
      const b = htmlEl('button', 'bs2-stop', `<span class="bs2-dot" aria-hidden="true"></span><span class="bs2-rl">${D.esc(label)}</span>`);
      b.type = 'button';
      b.addEventListener('click', () => safe('rail', () => jump(h.id)));
      rail.nav.appendChild(b);
      rail.stops.push(b);
      rail.secs.push(h.closest('section') || h);
    });
    doc.body.appendChild(rail.prog);
    doc.body.appendChild(rail.nav);
    const queue = () => { if (!rail.tick) { rail.tick = true; requestAnimationFrame(() => safe('rail', updateRail)); } };
    W.addEventListener('scroll', queue, { passive: true });
    W.addEventListener('resize', queue);
    updateRail();
  }

  /* ---------- 16. The checks add up to a small ring ---------- */
  function syncRing() {
    const list = $('checks'), card = list && list.closest('.card'), h = card && card.querySelector('h2');
    if (!h) return;
    let el = h.querySelector('.bs2-ring');
    if (!el) {
      el = htmlEl('span', 'bs2-ring', '<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle class="trk" cx="10" cy="10" r="7.5"/><circle class="arc" cx="10" cy="10" r="7.5" pathLength="100"/></svg><span class="bs2-ring-t"></span>');
      h.appendChild(el);
    }
    const total = list.children.length, pass = list.querySelectorAll('li.pass').length;
    el.style.setProperty('--p', total ? (pass / total * 100).toFixed(1) : '0');
    el.classList.toggle('good', total > 0 && pass === total);
    const text = I.t('bs.d2.checks.sum', { pass: I.num(pass, 0), total: I.num(total, 0) });
    const label = el.querySelector('.bs2-ring-t');
    if (label.textContent !== text) label.textContent = text;
  }

  /* ---------- 17. A small neighbourhood at the foot of the page: one building per company, linked to the highlight used everywhere else ---------- */
  const BH = [32, 44, 26, 38, 34, 48, 29, 41];
  function syncSky(ctx) {
    const r = ctx.r, n = Math.min(8, r.names.length);
    const names = Array.from(doc.querySelectorAll('#legend button.lg')).map(b => b.textContent.trim());
    const sig = `${r.kind}|${n}|${names.join('|')}`;
    if (sig === S.skySig) return;
    const anchor = doc.querySelector('main .sign-off');
    if (!anchor) return;
    const first = S.skySig === null;
    S.skySig = sig;
    const old = doc.querySelector('.bs2-sky');
    if (old) old.remove();
    const bw = 30, gap = 8, pad = 14, Ht = 64, width = pad * 2 + n * bw + (n - 1) * gap + 36;
    let g = `<line class="gr" x1="0" x2="${width}" y1="${Ht - 4}" y2="${Ht - 4}"/>`;
    for (let i = 0; i < n; i++) {
      const x = pad + i * (bw + gap), h = BH[i % BH.length], y = Ht - 4 - h, rows = Math.max(1, Math.floor((h - 10) / 10));
      let wins = '';
      for (let row = 0; row < rows; row++) for (let col = 0; col < 2; col++) wins += `<rect class="win" style="--w:${row * 2 + col}" x="${x + 6 + col * 12}" y="${y + 7 + row * 10}" width="6" height="5" rx="1"/>`;
      g += `<g class="bld" data-bs-co="${i}" style="--co:${coColor(i)};--i:${i}"><title>${D.esc(names[i] || '')}</title><rect class="body" x="${x}" y="${y}" width="${bw}" height="${h}" rx="2"/>${wins}</g>`;
    }
    const h24 = new Date().getHours(), night = !(h24 >= 6 && h24 < 19), cx = width - 20;
    g += night
      ? `<path class="sk" d="M${cx + 2.5} 11.7A5 5 0 1 0 ${cx + 2.5} 20.3A4.6 4.6 0 0 1 ${cx + 2.5} 11.7Z"/>`
      : `<g class="sk"><circle cx="${cx}" cy="16" r="3.2"/><path d="M${cx} 9.6v2M${cx} 20.4v2M${cx - 6.4} 16h2M${cx + 4.4} 16h2M${cx - 4.5} 11.5l1.4 1.4M${cx + 3.1} 19.1l1.4 1.4M${cx - 4.5} 20.5l1.4-1.4M${cx + 3.1} 12.9l1.4-1.4"/></g>`;
    const sky = htmlEl('div', `bs2-sky${night ? ' bs2-night' : ''}`, `<svg viewBox="0 0 ${width} ${Ht}" aria-hidden="true" focusable="false">${g}</svg><p class="bs2-sky-line note">${D.esc(I.t('bs.d2.sky.line'))}</p>`);
    anchor.insertAdjacentElement('beforebegin', sky);
    if (!embedded && !reduced() && W.IntersectionObserver && !first) replay(sky, 'bs2-go', 1500);
    else if (!embedded && !reduced() && W.IntersectionObserver) {
      const io = new IntersectionObserver(entries => { if (entries[0].isIntersecting) { io.disconnect(); replay(sky, 'bs2-go', 1500); } }, { threshold: 0.6 });
      io.observe(sky);
    }
  }

  /* ---------- 18. A season and a week beside the day-type menu, so the choice is readable at a glance ---------- */
  let season = null;
  function buildSeason() {
    const label = doc.querySelector('label[for="profile"]');
    if (!label) return;
    const sun = '<g class="su"><circle cx="10" cy="10" r="3.2"/><path d="M10 2.8v2M10 15.2v2M2.8 10h2M15.2 10h2M5 5l1.4 1.4M13.6 13.6L15 15M5 15l1.4-1.4M13.6 6.4L15 5"/></g>';
    const snow = '<g class="sn"><path d="M10 2.6v14.8M3.6 6.3l12.8 7.4M3.6 13.7l12.8-7.4"/></g>';
    const week = Array.from({ length: 7 }, (_, i) => `<rect x="${i * 4}" y="1" width="3" height="8" rx="1"/>`).join('');
    season = htmlEl('span', 'bs2-season', `<svg class="se" viewBox="0 0 20 20" focusable="false">${snow}${sun}</svg><svg class="wk" viewBox="0 0 27 10" focusable="false">${week}</svg>`);
    season.setAttribute('aria-hidden', 'true');
    label.appendChild(season);
  }
  function syncSeason() {
    const sel = $('profile');
    if (!season || !sel) return;
    const v = String(sel.value);
    const s = v.indexOf('winter') === 0 ? 'winter' : 'summer', d = v.slice(-7) === 'weekend' ? 'weekend' : 'weekday';
    if (season.dataset.season === s && season.dataset.day === d) return;
    const first = season.dataset.season === undefined;
    season.dataset.season = s;
    season.dataset.day = d;
    if (!first && !reduced()) replay(season, 'bs2-flip', 700);
  }

  /* ---------- One pass after every render ---------- */
  function sync(initial) {
    const s = state();
    if (!s) return;
    const r = s.r, kindSig = `${r.kind}|${r.names.join('|')}`;
    const ctx = { r, inp: s.inp, initial: !!initial, animate: !!initial || (S.kindSig !== null && S.kindSig !== kindSig) };
    safe('strip', () => syncStrip(ctx));
    safe('clocks', syncClocks);
    safe('thumbs', () => syncThumbs(ctx));
    safe('icons', () => syncIcons(ctx));
    safe('sparks', () => syncSparks(ctx));
    safe('ruler', syncRuler);
    safe('empty', () => syncEmpty(ctx));
    safe('idle', () => syncIdle(ctx));
    safe('rate', syncRate);
    safe('detent', () => syncDetent(ctx));
    safe('sheet', syncSheet);
    safe('pill', () => syncPill(ctx));
    safe('title', () => syncTitle(ctx));
    safe('ring', syncRing);
    safe('sky', () => syncSky(ctx));
    safe('season', syncSeason);
    if (rail.nav && !rail.tick) { rail.tick = true; requestAnimationFrame(() => safe('rail', updateRail)); }
    S.kindSig = kindSig;
  }

  function init() {
    safe('strip', buildStrip);
    safe('clocks', buildClocks);
    safe('headings', buildHeadings);
    safe('ruler', setupRuler);
    safe('empty', buildEmpty);
    safe('idle', buildIdle);
    safe('rate', buildRate);
    safe('detent', buildDetent);
    safe('sheet', buildSheet);
    safe('pill', buildPill);
    safe('season', buildSeason);
    safe('rail', buildRail);
    ['scenario'].forEach(id => { const el = $(id); if (el) el.addEventListener('input', () => safe('sheet', syncSheet)); });
    const profile = $('profile');
    if (profile) profile.addEventListener('input', () => safe('season', syncSeason));
    if (W.MutationObserver) {
      obs = new MutationObserver(() => safe('sync', () => sync(false)));
      ['metrics', 'companies', 'split', 'checks', 'flex-status', 'csv-status'].forEach(id => { const el = $(id); if (el) obs.observe(el, { childList: true }); });
    }
    sync(true);
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', () => safe('init', init)); else safe('init', init);
})();
