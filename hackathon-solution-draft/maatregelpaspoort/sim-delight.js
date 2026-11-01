/* MaatregelPaspoort simulation delight layer. Loads after app.js and reacts to what app.js renders.
   Presentation only: it never replaces app.js output, never edits a published value, a check, a model result or an export.
   Every feature sets itself up inside its own try/catch, so one failing feature cannot break the simulation. */
(function () {
  'use strict';
  const D = window.Draft, I = D && D.i18n, M = window.PassportModel, DATA = window.PASSPORT_DATA;
  if (!D || !I || !M || !DATA) return;
  const doc = document;
  const $ = id => doc.getElementById(id);
  const esc = D.esc;
  const reduce = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  const motion = () => !reduce.matches;
  const feature = (name, setup) => { try { setup(); } catch (error) { /* a failed delight must never break the simulation */ } };

  doc.documentElement.classList.add('sim-on');

  // Plays a CSS animation again by toggling its class; does nothing when the visitor prefers reduced motion.
  function restart(el, cls, ms) {
    if (!el || !motion()) return;
    const timers = el._simT || (el._simT = {});
    clearTimeout(timers[cls]);
    el.classList.remove(cls);
    void el.offsetWidth;
    el.classList.add(cls);
    timers[cls] = setTimeout(() => el.classList.remove(cls), ms);
  }

  // Runs fn once the element is on screen (at once when it already is).
  function whenVisible(el, fn) {
    if (!el) return;
    if (el._simIO) { el._simIO.disconnect(); el._simIO = null; }
    const r = el.getBoundingClientRect();
    if ((r.top < window.innerHeight * 0.85 && r.bottom > 0) || !('IntersectionObserver' in window)) { fn(); return; }
    const io = new IntersectionObserver(entries => {
      if (entries.some(e => e.isIntersecting)) { io.disconnect(); el._simIO = null; fn(); }
    }, { threshold: 0.2 });
    el._simIO = io;
    io.observe(el);
  }

  function watch(el, fn, options) {
    if (!el || !window.MutationObserver) return;
    new MutationObserver(() => { try { fn(); } catch (error) { /* keep going */ } }).observe(el, options || { childList: true });
  }

  const stationId = () => {
    try { return M.stationId(window.PassportDemo.row); } catch (error) { return ($('station') || {}).value || ''; }
  };
  const card = $('card');

  // Counts every time app.js draws a new evidence card (a new station). Created first, so it runs first.
  let epoch = 0;
  watch(card, () => { epoch += 1; });

  // 1. A greeting that knows the time of day, in the page language.
  feature('greeting', () => {
    const lead = doc.querySelector('.lead');
    if (!lead) return;
    const v = { n: I.num(DATA.rows.length, 0) };
    const words = {
      morning: I.t('mp.sim.greet.morning', v),
      afternoon: I.t('mp.sim.greet.afternoon', v),
      evening: I.t('mp.sim.greet.evening', v),
      night: I.t('mp.sim.greet.night', v),
    };
    const hour = new Date().getHours();
    const part = hour < 5 ? 'night' : hour < 12 ? 'morning' : hour < 18 ? 'afternoon' : hour < 23 ? 'evening' : 'night';
    const sun = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4.2" fill="currentColor" stroke="none"/><g class="rays"><path d="M12 2.5v2.6M12 18.9v2.6M2.5 12h2.6M18.9 12h2.6M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/></g></svg>';
    const dusk = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M6 16a6 6 0 0 1 12 0" fill="currentColor" stroke="none"/><path d="M2.5 16h19M6.5 20h11M12 4.5v2.4M4.6 8.6l1.7 1.7M19.4 8.6l-1.7 1.7"/></svg>';
    const moon = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M20.4 14.6A8.6 8.6 0 1 1 9.4 3.6a7 7 0 0 0 11 11z"/></svg>';
    const p = doc.createElement('p');
    p.className = 'sim-greeting';
    p.innerHTML = `<span class="sim-greet-icon" data-part="${part}" aria-hidden="true">${part === 'evening' ? dusk : part === 'night' ? moon : sun}</span><span>${esc(words[part])}</span>`;
    lead.after(p);
  });

  // 2. Passport header: a holographic seal that follows the pointer, the passport number and a scalloped security edge.
  feature('passhead', () => {
    const h2 = $('h-card');
    if (!h2) return;
    const head = doc.createElement('div');
    head.className = 'sim-passhead';
    head.innerHTML = `<span class="sim-seal" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.2 2 5 13.4h5.4L9.6 22 19 9.8h-5.6z"/></svg></span><span class="sim-passno"><span>${esc(I.t('mp.sim.passport.no'))}</span><bdi dir="ltr" class="sim-passno-v"></bdi></span><span class="sim-scallop" aria-hidden="true"></span>`;
    h2.after(head);
    const seal = head.querySelector('.sim-seal'), number = head.querySelector('.sim-passno-v');
    number.textContent = stationId();
    watch(card, () => {
      number.textContent = stationId();
      restart(seal, 'sim-shine', 1100);
      restart(number, 'sim-flip', 700);
      restart($('card-title'), 'sim-swap', 700);
    });
    const area = h2.closest('section');
    if (area && window.PointerEvent) {
      const flip = I.dir === 'rtl' ? -1 : 1;
      let frame = 0;
      area.addEventListener('pointermove', e => {
        if (!motion() || e.pointerType === 'touch') return;
        cancelAnimationFrame(frame);
        frame = requestAnimationFrame(() => {
          const r = area.getBoundingClientRect();
          seal.style.setProperty('--sim-tilt', String(Math.round(((e.clientX - r.left) / Math.max(1, r.width)) * 300 * flip)));
        });
      });
      area.addEventListener('pointerleave', () => { cancelAnimationFrame(frame); seal.style.setProperty('--sim-tilt', '0'); });
    }
  });

  // 3. The evidence card unfolds, group by group, whenever a station is opened.
  feature('unfold', () => {
    const section = card && card.closest('section');
    if (!card) return;
    const prepare = () => {
      let g = 0, started = false;
      [...card.children].forEach(k => {
        if (k.tagName === 'H3') { if (started) g += 1; started = true; }
        k.style.setProperty('--sim-g', String(g));
        k.querySelectorAll('tbody tr').forEach((tr, i) => tr.style.setProperty('--sim-r', String(i)));
      });
    };
    let opened = false;
    const play = () => { opened = true; restart(card, 'sim-unfold', 1900); };
    prepare();
    whenVisible(section, play);
    watch(card, () => {
      prepare();
      if (opened) play(); else whenVisible(section, play);
    });
  });

  // 5. Status spotlight: pick a status and the matching fields light up while the others step back.
  feature('legend', () => {
    if (!card) return;
    const kinds = [
      ['value', I.t('mp.model.status.value')],
      ['zero', I.t('mp.model.status.zero')],
      ['none', I.t('mp.model.status.none')],
      ['missing', I.t('mp.model.status.missing')],
    ];
    // The same four shapes the page draws in its status pills, so the chip and the pill read as one thing.
    const shape = k => (window.PassportDelight && window.PassportDelight.icon ? window.PassportDelight.icon(k) : '');
    const legend = doc.createElement('div');
    legend.className = 'sim-legend';
    legend.setAttribute('role', 'group');
    legend.setAttribute('aria-label', I.t('mp.sim.legend.label'));
    legend.innerHTML = `<span class="sim-legend-l" aria-hidden="true">${esc(I.t('mp.sim.legend.label'))}</span>` +
      kinds.map(([k, label]) => `<button type="button" class="sim-chip" data-kind="${k}" aria-pressed="false"><span class="sim-chip-i" aria-hidden="true">${shape(k)}</span><span>${esc(label)}</span><b>0</b></button>`).join('') +
      '<span class="sim-legend-msg note" aria-live="polite"></span>';
    card.before(legend);
    const chips = [...legend.querySelectorAll('.sim-chip')];
    const msg = legend.querySelector('.sim-legend-msg');
    let spot = null, counts = {};
    const paint = () => {
      const rows = [...card.querySelectorAll('tr[data-field]')];
      if (spot) card.dataset.simSpot = spot; else delete card.dataset.simSpot;
      rows.forEach(tr => { if (spot) tr.dataset.simMatch = tr.dataset.simKind === spot ? 'yes' : 'no'; else delete tr.dataset.simMatch; });
      chips.forEach(c => c.setAttribute('aria-pressed', String(c.dataset.kind === spot)));
      msg.textContent = spot ? I.t('mp.sim.legend.showing', { count: I.digits(String(counts[spot] || 0)), total: I.digits(String(rows.length)) }) : '';
    };
    const mark = () => {
      counts = { value: 0, zero: 0, none: 0, missing: 0 };
      card.querySelectorAll('tr[data-field]').forEach(tr => {
        const pill = tr.querySelector('.status');
        const kind = pill && pill.className.split(/\s+/)[1];
        if (kind in counts) { counts[kind] += 1; tr.dataset.simKind = kind; }
      });
      chips.forEach(c => { const n = counts[c.dataset.kind]; c.querySelector('b').textContent = I.digits(String(n)); c.disabled = n === 0; });
      if (spot && !counts[spot]) spot = null;
      paint();
    };
    legend.addEventListener('click', e => {
      const chip = e.target.closest('.sim-chip');
      if (!chip || chip.disabled) return;
      spot = spot === chip.dataset.kind ? null : chip.dataset.kind;
      paint();
    });
    mark();
    watch(card, mark);
  });

  // 6. The example chip for the station on screen shows a check.
  feature('examples', () => {
    const chips = [...doc.querySelectorAll('[data-pick]')];
    if (!chips.length) return;
    const sync = animate => {
      const id = stationId();
      chips.forEach(b => {
        const on = b.dataset.pick === id;
        b.classList.toggle('sim-current', on);
        if (on) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
        if (on && animate) restart(b, 'sim-pop', 600);
      });
    };
    sync(false);
    watch(card, () => sync(true));
  });

  // 8-12. Counterexample: the chart draws on, the long bar morphs, the table tells its story, friendly validation.
  feature('counter', () => {
    const svg = $('counter-chart'), table = $('counter-table'), note = $('counter-note'), useBtn = $('use-station');
    const fields = ['mwh', 'mw', 'short'].map($).filter(Boolean);
    if (!svg || !table || !note) return;
    const story = () => setTimeout(() => restart(table, 'sim-story', 3200), 800);
    const drawOn = () => { restart(svg, 'sim-draw', 1200); story(); };
    whenVisible(svg, drawOn);

    // The long bar glides from its old width to the new one (visual only; the DOM already holds the exact result).
    let previous = null;
    const longBar = () => svg.querySelector('rect[fill="var(--c4)"]');
    const morph = () => {
      const bar = longBar();
      const width = bar ? parseFloat(bar.getAttribute('width')) : null;
      if (bar && previous && width > 0 && motion() && !svg.classList.contains('sim-draw') && bar.animate && Math.abs(previous - width) > 0.5) {
        bar.style.transformOrigin = '0 50%';
        bar.animate([{ transform: `scaleX(${Math.min(40, Math.max(0.025, previous / width))})` }, { transform: 'scaleX(1)' }], { duration: 480, easing: 'cubic-bezier(.22,.8,.26,1)' });
      }
      previous = width;
    };
    longBar() && (previous = parseFloat(longBar().getAttribute('width')));
    watch(svg, morph);

    // Forgiving validation: the field that needs attention is named, shakes once, and the note says why.
    let lastKey = '';
    const validate = () => {
      const unusable = !table.querySelector('tbody');
      let marked = [], key = '';
      if (unusable) {
        const c = M.counterexample({ annualMwh: $('mwh').value, peakMw: $('mw').value, shortHours: $('short').value });
        const code = c && c.code;
        marked = code === 'positive' ? fields.filter(f => !(Number(f.value) > 0)) : code === 'overYear' ? [$('mwh'), $('mw')] : code === 'shortTooLong' ? [$('short')] : [];
        key = code + marked.map(f => f.id).join();
      }
      fields.forEach(f => { if (marked.includes(f)) f.setAttribute('aria-invalid', 'true'); else f.removeAttribute('aria-invalid'); });
      if (unusable && key !== lastKey) marked.forEach(f => restart(f, 'sim-shake', 600));
      if (!unusable && lastKey) restart(note, 'sim-fixed', 1100);
      lastKey = key;
    };
    watch(note, validate);

    // "Use this station's numbers": the filled inputs glow and the picture draws itself again.
    if (useBtn) {
      useBtn.addEventListener('click', () => {
        if (useBtn.disabled) return;
        ['mwh', 'mw'].forEach(id => restart($(id), 'sim-filled', 1200));
        if (svg.getAnimations) svg.getAnimations({ subtree: true }).forEach(a => a.cancel());
        drawOn();
      });
    }

    // The table and the chart talk to each other: point at a row and its lane in the picture stays bright.
    table.addEventListener('pointerover', e => {
      const tr = e.target.closest && e.target.closest('tbody tr');
      if (!tr) return;
      svg.dataset.simLane = tr.parentElement.firstElementChild === tr ? 'short' : 'long';
    });
    table.addEventListener('pointerleave', () => { delete svg.dataset.simLane; });
  });

  // 13-14. Checklist rows take a state with an ink stamp; a new row slides in with a soft flash.
  feature('checklist', () => {
    const tbl = $('checklist');
    if (!tbl) return;
    const stamps = { 'in-hand': I.t('mp.sim.row.inHand'), 'not-needed': I.t('mp.sim.row.notNeeded') };
    const apply = (tr, value) => {
      const first = tr.firstElementChild;
      if (value && value !== 'requested') tr.dataset.simState = value; else delete tr.dataset.simState;
      if (!first) return;
      if (stamps[value]) first.dataset.simStamp = stamps[value]; else delete first.dataset.simStamp;
    };
    const items = () => [...tbl.querySelectorAll('tbody tr')].filter(tr => tr.querySelector('select[data-k="status"]'));
    const sync = () => items().forEach(tr => apply(tr, tr.querySelector('select[data-k="status"]').value));
    let count = null;
    const onRows = () => {
      sync();
      const rows = items();
      if (count !== null && rows.length > count) restart(rows[rows.length - 1], 'sim-row-new', 1500);
      count = rows.length;
    };
    onRows();
    watch(tbl, onRows);
    tbl.addEventListener('change', e => {
      const select = e.target.closest && e.target.closest('select[data-k="status"]');
      if (!select) return;
      const tr = select.closest('tr');
      apply(tr, select.value);
      if (select.value !== 'requested') restart(tr, 'sim-stamped', 900);
    });
  });

  // 15-16. The checks tick in one by one, and a passport stamp lands when every check passes.
  feature('stamp', () => {
    const list = $('checks');
    const host = list && list.closest('.card');
    if (!host) return;
    host.classList.add('sim-checkcard');
    const stamp = doc.createElement('div');
    stamp.className = 'sim-stamp sim-await';
    stamp.setAttribute('aria-hidden', 'true');
    stamp.dataset.state = 'pass';
    stamp.innerHTML = '<svg class="sim-stamp-svg" viewBox="0 0 120 120"><defs><filter id="sim-ink-rough" x="-8%" y="-8%" width="116%" height="116%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.6"/></filter></defs><g filter="url(#sim-ink-rough)"><circle class="ring-o" cx="60" cy="60" r="55"/><circle class="ring-i" cx="60" cy="60" r="48"/><path class="tick" pathLength="1" d="M42 41l12 12 25-26"/></g></svg><span class="sim-stamp-t"></span><span class="sim-stamp-s"><bdi dir="ltr"></bdi></span>';
    host.append(stamp);
    const title = stamp.querySelector('.sim-stamp-t'), sub = stamp.querySelector('.sim-stamp-s bdi');
    let landed = false, wasFull = null, lastEpoch = epoch;
    const paint = (pass, total, full) => {
      stamp.dataset.state = full ? 'pass' : 'partial';
      title.textContent = full ? I.t('mp.sim.stamp.passed') : I.t('mp.sim.stamp.partial', { pass: I.digits(String(pass)), total: I.digits(String(total)) });
      sub.textContent = full ? `${stationId()} · ${I.digits(`${pass}/${total}`)}` : stationId();
    };
    const enter = full => () => { landed = true; stamp.classList.remove('sim-await'); restart(stamp, full ? 'sim-landing' : 'sim-appear', 1600); if (full) restart(host, 'sim-thud', 700); };
    const sync = () => {
      const items = [...list.children];
      items.forEach((li, i) => li.style.setProperty('--sim-i', String(i)));
      const pass = items.filter(li => li.classList.contains('pass')).length;
      const full = items.length > 0 && pass === items.length;
      const newStation = epoch !== lastEpoch;
      lastEpoch = epoch;
      paint(pass, items.length, full);
      if (!landed) whenVisible(stamp, enter(full));
      else if (full && wasFull === false) whenVisible(stamp, enter(true));
      else if (newStation) whenVisible(stamp, () => restart(stamp, 'sim-repress', 700));
      if (newStation) whenVisible(list, () => restart(list, 'sim-tick', 1500));
      wasFull = full;
    };
    sync();
    whenVisible(list, () => restart(list, 'sim-tick', 1500));
    watch(list, sync);
  });

  // 17. Export: a check mark draws itself on the button and a quiet toast confirms, with the honest reminder.
  feature('export', () => {
    const buttons = [['export-md', 'Markdown'], ['export-json', 'JSON']].map(([id, format]) => [$(id), format]).filter(([b]) => b);
    if (!buttons.length) return;
    const wrap = doc.createElement('div');
    wrap.className = 'sim-toast-wrap';
    wrap.setAttribute('role', 'status');
    wrap.setAttribute('aria-live', 'polite');
    wrap.setAttribute('aria-atomic', 'true');
    doc.body.append(wrap);
    let hide = 0, clear = 0;
    const toast = format => {
      wrap.innerHTML = `<div class="sim-toast"><svg class="sim-toast-tick" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5"/><path pathLength="1" d="M7 12.5l3.4 3.4L17 9"/></svg><div><b>${esc(I.t('mp.sim.toast.exported', { format }))}</b><span>${esc(I.t('mp.sim.toast.reminder'))}</span></div></div>`;
      const el = wrap.firstElementChild;
      requestAnimationFrame(() => requestAnimationFrame(() => el.classList.add('sim-show')));
      clearTimeout(hide); clearTimeout(clear);
      hide = setTimeout(() => el.classList.remove('sim-show'), 5200);
      clear = setTimeout(() => wrap.replaceChildren(), 6000);
    };
    buttons.forEach(([button, format]) => {
      button.insertAdjacentHTML('afterbegin', '<svg class="sim-btn-tick" viewBox="0 0 16 16" aria-hidden="true"><path pathLength="1" d="M3 8.5l3.2 3.2L13 4.8"/></svg>');
      button.addEventListener('click', () => { restart(button, 'sim-done', 2000); toast(format); });
    });
  });

  // 19. Sections below the fold rise gently into view as they are reached.
  feature('rise', () => {
    if (!motion() || !('IntersectionObserver' in window)) return;
    const own = card && card.closest('section');
    const targets = [...doc.querySelectorAll('main.page > section, main.page > footer')].filter(s => s !== own);
    const io = new IntersectionObserver(entries => entries.forEach(e => {
      if (!e.isIntersecting) return;
      io.unobserve(e.target);
      e.target.classList.remove('sim-hold');
      restart(e.target, 'sim-rise', 900);
    }), { threshold: 0.05 });
    targets.forEach(s => {
      if (s.getBoundingClientRect().top > window.innerHeight * 0.92) { s.classList.add('sim-hold'); io.observe(s); }
    });
  });
})();
