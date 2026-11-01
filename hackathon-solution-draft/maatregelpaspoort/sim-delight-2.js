/* MaatregelPaspoort simulation delight layer, second batch. Loads after sim-delight.js and reacts to what app.js renders.
   Presentation only: it never replaces app.js output, never edits a published value, a check, a model result or an export.
   It stores nothing and binds no keyboard shortcut. Every feature sets itself up inside its own try/catch,
   so one failing feature cannot break the simulation; failures are listed in window.PassportSim2.errors. */
(function () {
  'use strict';
  const S2 = window.PassportSim2 = { errors: [], features: [] };
  const D = window.Draft, I = D && D.i18n, M = window.PassportModel, DATA = window.PASSPORT_DATA, DX = window.PassportDelight;
  if (!D || !I || !M || !DATA || !DX) return;
  const doc = document;
  const $ = id => doc.getElementById(id);
  const esc = D.esc;
  const reduce = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  const motion = () => !reduce.matches;
  // Inside the slide deck's frame the page stays calm: no extra screen furniture, nothing announced on its own.
  const framed = (() => { try { return window.self !== window.top; } catch (error) { return true; } })();
  // Plain text (a toast, a tab title) keeps a Latin value in order inside Farsi text with left-to-right isolate marks.
  const iso = text => (I.dir === 'rtl' ? `\u2066${text}\u2069` : String(text));
  const fail = (name, error) => { S2.errors.push(`${name}: ${error && error.message ? error.message : error}`); };
  // A setup that returns false has chosen to stay out (the deck's frame, a narrow page): it is not listed as running.
  const feature = (name, setup) => { try { if (setup() !== false) S2.features.push(name); } catch (error) { fail(name, error); } };
  const safe = (name, fn) => (...args) => { try { return fn(...args); } catch (error) { fail(name, error); return undefined; } };

  doc.documentElement.classList.add('mp2-on');

  // Plays a CSS animation again by toggling its class; does nothing when the visitor prefers reduced motion.
  function restart(el, cls, ms) {
    if (!el || !motion()) return;
    const timers = el._mp2T || (el._mp2T = {});
    clearTimeout(timers[cls]);
    el.classList.remove(cls);
    void el.offsetWidth;
    el.classList.add(cls);
    timers[cls] = setTimeout(() => el.classList.remove(cls), ms);
  }

  // Runs fn the first time the element is on screen.
  function once(el, fn) {
    if (!el) return;
    if (!('IntersectionObserver' in window)) { fn(); return; }
    const io = new IntersectionObserver(safe('once', entries => {
      if (entries.some(e => e.isIntersecting)) { io.disconnect(); fn(); }
    }), { threshold: 0.35 });
    io.observe(el);
  }

  function watch(name, el, fn, options) {
    if (!el || !window.MutationObserver) return;
    new MutationObserver(safe(name, fn)).observe(el, options || { childList: true });
  }

  const demo = () => window.PassportDemo;
  const stationId = () => { try { return M.stationId(demo().row); } catch (error) { return ($('station') || {}).value || ''; } };
  const stationLabel = row => `${row.station_name} (${M.stationId(row)})`;
  const card = $('card');

  // 1. The tab and the print file are named after the station on screen (not inside the slide deck's frame).
  feature('title', () => {
    if (framed) return false;
    const base = doc.title;
    const set = () => { doc.title = `${iso(stationLabel(demo().row))} · ${base}`; };
    set();
    watch('title', card, set);
  });

  // 2. The letters you typed light up in the search results, so you can see why each station matched.
  feature('hits', () => {
    const list = $('results'), input = $('search');
    if (!list || !input) return;
    // Folds one character at a time, so every folded letter still knows which original character it came from.
    const folded = text => {
      let s = '';
      const at = [];
      for (let i = 0; i < text.length; i++) {
        for (const ch of DX.fold(text[i]) || ' ') { s += ch; at.push(i); }
      }
      return { s, at };
    };
    const mark = (el, tokens) => {
      const text = el.textContent;
      const { s, at } = folded(text);
      const ranges = [];
      tokens.forEach(token => {
        for (let from = s.indexOf(token); from >= 0; from = s.indexOf(token, from + token.length)) ranges.push([at[from], at[from + token.length - 1] + 1]);
      });
      if (!ranges.length) return;
      ranges.sort((a, b) => a[0] - b[0]);
      const merged = [];
      ranges.forEach(r => {
        const last = merged[merged.length - 1];
        if (last && r[0] <= last[1]) last[1] = Math.max(last[1], r[1]); else merged.push([r[0], r[1]]);
      });
      const frag = doc.createDocumentFragment();
      let pos = 0;
      merged.forEach(([a, b]) => {
        if (a > pos) frag.append(text.slice(pos, a));
        const hit = doc.createElement('mark');
        hit.className = 'mp2-hit';
        hit.textContent = text.slice(a, b);
        frag.append(hit);
        pos = b;
      });
      if (pos < text.length) frag.append(text.slice(pos));
      el.replaceChildren(frag);
    };
    const paint = () => {
      const tokens = DX.fold(input.value).split(' ').filter(Boolean);
      if (!tokens.length) return;
      list.querySelectorAll('.o-name, .o-id bdi, .o-prov').forEach(el => mark(el, tokens));
    };
    watch('hits', list, paint);
  });

  // 3. "No station matches": a small illustration of an open passport and a magnifier, and a kind line about what the table covers.
  feature('nomatch', () => {
    const panel = $('nomatch');
    if (!panel) return;
    const art = '<svg class="mp2-nm-art" viewBox="0 0 72 52" aria-hidden="true" focusable="false"><path class="pg" d="M4 10c9-3 18-3 32 1v34C22 41 13 41 4 44zM36 11c14-4 23-4 32-1v34c-9-3-18-3-32 1z"/><circle class="ln" cx="19" cy="22" r="6.5"/><path class="ln" d="M10 34h18M10 39h12M44 21h16M44 27h16M44 33h10"/><g class="scan"><circle class="lens" cx="52" cy="30" r="9"/><path class="handle" d="M58.6 36.6L66 44"/><path class="q" d="M49.4 27.4a2.7 2.7 0 1 1 3.9 2.4c-.9.5-1.4 1.1-1.4 2.1"/><circle cx="52" cy="35.6" r="1.15" fill="var(--accent)"/></g></svg>';
    const dress = () => {
      if (panel.hidden || panel.querySelector('.mp2-nm-art')) return;
      panel.insertAdjacentHTML('afterbegin', art);
      const line = `<p class="mp2-nm-line">${esc(I.t('mp.d2.nm.line'))}</p>`;
      const paras = panel.querySelectorAll('p');
      if (paras[1]) paras[1].insertAdjacentHTML('afterend', line); else panel.insertAdjacentHTML('beforeend', line);
    };
    dress();
    watch('nomatch', panel, dress);
  });

  // 4. An empty brief shows a tray waiting for its first sheet.
  feature('tray', () => {
    const table = $('checklist');
    if (!table) return;
    const art = '<svg class="mp2-tray" viewBox="0 0 64 44" aria-hidden="true" focusable="false"><g class="sheet-g"><rect class="sheet" x="21" y="3" width="22" height="17" rx="2.5"/><path class="sl" d="M26 9h12M26 14h8"/></g><path class="tr" d="M5 27l8-15h38l8 15v9a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z"/><path class="tr" d="M5 27h17a3 3 0 0 0 3 3h14a3 3 0 0 0 3-3h17"/></svg>';
    const dress = () => {
      const cell = table.querySelector('td.empty');
      if (cell && !cell.querySelector('.mp2-tray')) cell.insertAdjacentHTML('afterbegin', art);
    };
    dress();
    watch('tray', table, dress);
  });

  // 5. While you type a new item, a key cap says Enter adds it (and screen readers are told the same through the field's description).
  feature('enter', () => {
    const fields = ['new-item', 'new-owner'].map($).filter(Boolean);
    if (!fields.length) return;
    const help = doc.createElement('span');
    help.id = 'mp2-enter-help';
    help.className = 'visually-hidden';
    help.textContent = I.t('mp.d2.enter.help');
    fields[0].parentElement.append(help);
    fields.forEach(field => {
      field.parentElement.classList.add('mp2-field');
      field.classList.add('mp2-has-enter');
      field.setAttribute('aria-describedby', [field.getAttribute('aria-describedby'), help.id].filter(Boolean).join(' '));
      field.insertAdjacentHTML('afterend', `<span class="mp2-enter" aria-hidden="true"><kbd class="key">\u21b5</kbd><span>${esc(I.t('mp.d2.enter.hint'))}</span></span>`);
      field.style.setProperty('--mp2-pe', `${Math.ceil(field.nextElementSibling.offsetWidth) + 22}px`);
    });
  });

  // 6. The notes box grows with what you write, and says where the notes go.
  feature('notes', () => {
    const area = $('notes');
    if (!area) return;
    if (!(window.CSS && CSS.supports && CSS.supports('field-sizing', 'content'))) {
      const fit = () => { area.style.height = 'auto'; area.style.height = `${Math.min(area.scrollHeight + 2, 340)}px`; };
      area.addEventListener('input', safe('notes', fit));
    }
    area.insertAdjacentHTML('afterend', `<p id="mp2-notes-hint" class="mp2-notes-hint note no-print"><svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><rect x="1.5" y="3" width="13" height="10" rx="2"/><path d="M1.5 6.5h13"/></svg><span>${esc(I.t('mp.d2.notes.hint'))}</span></p>`);
    area.setAttribute('aria-describedby', [area.getAttribute('aria-describedby'), 'mp2-notes-hint'].filter(Boolean).join(' '));
  });

  // 7. The three counterexample inputs wear their unit; it nudges when the number changes. (Labels also light up on focus, in CSS.)
  feature('units', () => {
    const units = [['mwh', 'MWh'], ['mw', 'MW'], ['short', I.t('mp.d2.unit.hours')]];
    units.forEach(([id, unit]) => {
      const input = $(id);
      if (!input) return;
      input.parentElement.classList.add('mp2-field');
      input.classList.add('mp2-has-unit');
      input.insertAdjacentHTML('afterend', `<span class="mp2-unit" aria-hidden="true">${esc(unit)}</span>`);
      const chip = input.nextElementSibling;
      input.style.setProperty('--mp2-pe', `${Math.ceil(chip.offsetWidth) + 22}px`);
      input.addEventListener('input', safe('units', () => restart(chip, 'mp2-bump', 420)));
    });
  });

  // 8. Point at the year chart and the month under the pointer lights up, so a thin event can be placed in time.
  feature('months', () => {
    const svg = $('counter-chart');
    if (!svg || !window.PointerEvent) return;
    const band = doc.createElement('div');
    band.className = 'mp2-band';
    band.setAttribute('aria-hidden', 'true');
    band.hidden = true;
    band.innerHTML = '<span class="mp2-band-l"></span>';
    doc.body.append(band);
    const label = band.firstChild;
    const hide = () => { band.hidden = true; };
    svg.addEventListener('pointermove', safe('months', e => {
      if (e.pointerType === 'touch') return;
      const lines = svg.querySelectorAll('line'), texts = svg.querySelectorAll('text'), box = svg.viewBox && svg.viewBox.baseVal;
      const r = svg.getBoundingClientRect();
      if (lines.length < 12 || texts.length < 12 || !box || !box.width || !r.width) { hide(); return; }
      const scale = r.width / box.width;
      const x0 = Number(lines[0].getAttribute('x1')), step = Number(lines[1].getAttribute('x1')) - x0;
      const y0 = Number(lines[0].getAttribute('y1')), y1 = Number(lines[0].getAttribute('y2'));
      const m = Math.floor(((e.clientX - r.left) / scale - x0) / step);
      if (!(step > 0) || m < 0 || m > 11) { hide(); return; }
      band.style.left = `${r.left + window.scrollX + (x0 + m * step) * scale}px`;
      band.style.top = `${r.top + window.scrollY + y0 * scale}px`;
      band.style.width = `${step * scale}px`;
      band.style.height = `${(y1 - y0) * scale}px`;
      // The chip sits exactly over the axis label of that month, so the label itself lights up (and stays legible on a small screen).
      label.textContent = texts[m].textContent;
      band.hidden = false;
      const tb = texts[m].getBoundingClientRect(), bandLeft = r.left + (x0 + m * step) * scale, bandTop = r.top + y0 * scale;
      label.style.left = `${tb.left + tb.width / 2 - bandLeft}px`;
      label.style.top = `${tb.top + tb.height / 2 - bandTop}px`;
      label.style.fontSize = `${Math.max(12, 11 * scale)}px`;
    }));
    svg.addEventListener('pointerleave', hide);
    window.addEventListener('resize', hide);
    doc.addEventListener('visibilitychange', hide);
  });

  // 9. A balance under the table: both pans hold the same annual energy; only the shape through the year differs.
  //    It settles level after every change. It only appears when the table's own two energy cells agree.
  feature('scales', () => {
    const table = $('counter-table'), host = table && table.parentElement;
    if (!table || !host) return;
    const shorts = [5, 10.5, 16, 21.5, 27].map(x => `<rect class="mp2-short" x="${x}" y="45.5" width="4" height="4.5" rx=".8"/>`).join('');
    const box = doc.createElement('div');
    box.className = 'mp2-scales';
    box.hidden = true;
    box.innerHTML = `<svg class="mp2-scales-svg" viewBox="0 0 120 76" aria-hidden="true" focusable="false"><path class="mp2-frame" d="M44 71h32M60 71V25"/><g class="mp2-beam"><path class="mp2-frame" d="M16 22h88"/><g class="mp2-pan mp2-pan-l"><path class="mp2-rope" d="M16 22L4 50M16 22l12 28"/><path class="mp2-dish" d="M2 50h28l-4 6H6z"/>${shorts}</g><g class="mp2-pan mp2-pan-r"><path class="mp2-rope" d="M104 22L90 50M104 22l14 28"/><path class="mp2-dish" d="M88 50h30l-4 6H92z"/><rect class="mp2-long" x="90" y="44.5" width="26" height="5.5" rx="1"/></g></g><circle class="mp2-pivot" cx="60" cy="22" r="3.6"/></svg><p class="mp2-scales-cap">${esc(I.t('mp.d2.scales.caption'))}</p>`;
    host.after(box);
    let intro = false;
    const sync = () => {
      const rows = [...table.querySelectorAll('tbody tr')];
      const energy = rows.map(tr => (tr.children[4] ? tr.children[4].textContent : ''));
      const level = rows.length === 2 && energy[0] !== '' && energy[0] === energy[1];
      box.hidden = !level;
      if (!level) return;
      if (!intro) { intro = true; once(box, () => restart(box, 'mp2-rock', 1400)); } else if (!box.classList.contains('mp2-rock')) restart(box, 'mp2-rock', 1400);
    };
    sync();
    watch('scales', table, sync);
  });

  // 10. One pip per warning: hollow and dashed until you open it, then filled with a tick. Mirrors the page's own count (print does not count).
  feature('pips', () => {
    const list = $('warnings'), progress = $('warn-progress');
    if (!list || !progress) return;
    const row = doc.createElement('div');
    row.className = 'mp2-pips';
    row.setAttribute('aria-hidden', 'true');
    progress.before(row);
    let muted = false;
    const pips = () => [...row.children];
    const settle = () => { row.dataset.all = pips().length > 1 && pips().every(p => p.classList.contains('on')) ? '1' : ''; };
    const draw = () => {
      const items = [...list.querySelectorAll('details[data-w]')];
      row.hidden = items.length < 2;
      row.innerHTML = items.map((d, i) => {
        const head = d.querySelector('summary span');
        return `<i class="mp2-pip${d.open ? ' on' : ''}" data-w="${esc(d.dataset.w)}" style="--mp2-i:${i}" title="${esc(head ? head.textContent : '')}"></i>`;
      }).join('');
      settle();
    };
    list.addEventListener('toggle', safe('pips', e => {
      const d = e.target;
      if (muted || !d.open || !d.dataset || !d.dataset.w) return;
      const pip = pips().find(p => p.dataset.w === d.dataset.w);
      if (!pip || pip.classList.contains('on')) return;
      pip.classList.add('on');
      restart(pip, 'mp2-pop', 500);
      const wasAll = row.dataset.all === '1';
      settle();
      if (!wasAll && row.dataset.all === '1') restart(row, 'mp2-wave', 1500);
    }), true);
    window.addEventListener('beforeprint', () => { muted = true; });
    window.addEventListener('afterprint', () => { setTimeout(() => { muted = false; }, 300); });
    draw();
    watch('pips', list, draw);
  });

  // 11. Each status chip explains itself: point at it, focus it or press it and one plain sentence says what that status means.
  feature('gloss', () => {
    const legend = doc.querySelector('.sim-legend');
    if (!legend) return;
    const words = {
      value: I.t('mp.d2.gloss.value'),
      zero: I.t('mp.d2.gloss.zero'),
      none: I.t('mp.d2.gloss.none'),
      missing: I.t('mp.d2.gloss.missing'),
    };
    const hint = I.t('mp.d2.gloss.hint');
    const box = doc.createElement('p');
    box.id = 'mp2-gloss';
    box.className = 'mp2-gloss note';
    legend.after(box);
    const chips = [...legend.querySelectorAll('.sim-chip')];
    let peek = null, shown = '\u0000';
    const show = () => {
      const pressed = legend.querySelector('.sim-chip[aria-pressed="true"]');
      const kind = peek || (pressed ? pressed.dataset.kind : null);
      chips.forEach(c => {
        if (c.dataset.kind === kind) c.setAttribute('aria-describedby', box.id);
        else if (c.getAttribute('aria-describedby') === box.id) c.removeAttribute('aria-describedby');
      });
      if (kind === shown) return;
      shown = kind;
      if (kind) {
        box.dataset.kind = kind;
        box.innerHTML = `<span class="mp2-gloss-i" aria-hidden="true">${DX.icon(kind)}</span><span>${esc(words[kind])}</span>`;
      } else {
        delete box.dataset.kind;
        box.textContent = hint;
      }
      restart(box, 'mp2-swap', 400);
    };
    const target = e => { const c = e.target.closest && e.target.closest('.sim-chip'); return c ? c.dataset.kind : null; };
    legend.addEventListener('pointerover', safe('gloss', e => { if (e.pointerType !== 'touch' && target(e)) { peek = target(e); show(); } }));
    legend.addEventListener('pointerout', safe('gloss', e => { if (target(e)) { peek = null; show(); } }));
    legend.addEventListener('focusin', safe('gloss', e => { if (target(e)) { peek = target(e); show(); } }));
    legend.addEventListener('focusout', safe('gloss', e => { if (target(e)) { peek = null; show(); } }));
    watch('gloss', legend, show, { attributes: true, subtree: true, attributeFilter: ['aria-pressed'] });
    show();
  });

  // 12. A slim rail of dots shows where you are in the passport and jumps to a section (wide screens, not inside the deck's frame).
  feature('rail', () => {
    if (framed) return false;
    const heads = ['h-pick', 'h-card', 'h-warn', 'h-counter', 'h-brief'].map($).filter(Boolean);
    if (heads.length < 3) return;
    const nameOf = h => (h.querySelector('[data-i18n]') || h).textContent.replace(/\s*[:\uff1a]\s*$/, '').trim();
    const nav = doc.createElement('nav');
    nav.className = 'mp2-rail';
    nav.setAttribute('aria-label', I.t('mp.d2.rail.label'));
    nav.innerHTML = `<ol>${heads.map((h, i) => `<li><button type="button" data-i="${i}" aria-label="${esc(nameOf(h))}"><span class="mp2-rail-dot"></span><span class="mp2-rail-t" aria-hidden="true">${esc(nameOf(h))}</span></button></li>`).join('')}</ol>`;
    doc.body.append(nav);
    const buttons = [...nav.querySelectorAll('button')];
    const sections = heads.map(h => h.closest('section') || h);
    let active = -2, frame = 0;
    // The current section is the last one whose top has passed a line 40% down the screen (so a jump straight to the end is right too).
    const paint = () => {
      frame = 0;
      if (getComputedStyle(nav).display === 'none') return;
      let now = -1;
      sections.forEach((s, i) => { if (s.getBoundingClientRect().top <= window.innerHeight * 0.4) now = i; });
      if (now === active) return;
      active = now;
      nav.style.setProperty('--mp2-p', String(active < 0 ? 0 : active / (buttons.length - 1)));
      buttons.forEach((b, i) => {
        b.classList.toggle('past', i < active);
        if (i === active) b.setAttribute('aria-current', 'location'); else b.removeAttribute('aria-current');
      });
      if (active >= 0) restart(buttons[active].firstElementChild, 'mp2-pop', 450);
    };
    const queue = () => { if (!frame) frame = requestAnimationFrame(safe('rail', paint)); };
    window.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', queue);
    paint();
    nav.addEventListener('click', safe('rail', e => {
      const b = e.target.closest('button');
      if (!b) return;
      heads[Number(b.dataset.i)].scrollIntoView({ behavior: motion() ? 'smooth' : 'auto', block: 'start' });
    }));
  });

  // 13. An easter egg for the curious: the holographic seal spins when clicked and says what it does (and does not) mean.
  feature('seal', () => {
    const seal = doc.querySelector('.sim-seal'), head = seal && seal.closest('.sim-passhead');
    if (!seal || !head) return;
    head.classList.add('mp2-head');
    const bubble = doc.createElement('div');
    bubble.className = 'mp2-bubble';
    bubble.setAttribute('aria-hidden', 'true');
    bubble.hidden = true;
    bubble.textContent = I.t('mp.d2.seal.says');
    head.append(bubble);
    let timer = 0;
    const close = () => { clearTimeout(timer); bubble.hidden = true; };
    seal.addEventListener('click', safe('seal', () => {
      restart(seal, 'mp2-spin', 900);
      bubble.hidden = false;
      restart(bubble, 'mp2-pop', 500);
      clearTimeout(timer);
      timer = setTimeout(close, 5500);
    }));
    doc.addEventListener('click', safe('seal', e => { if (!seal.contains(e.target)) close(); }));
  });

  // 14. The last page: a small passport closes itself and says where the work goes next.
  feature('signoff', () => {
    const main = doc.querySelector('main.page');
    if (!main) return;
    const end = doc.createElement('div');
    end.className = 'mp2-signoff';
    end.innerHTML = `<svg viewBox="0 0 64 82" aria-hidden="true" focusable="false"><ellipse class="sh" cx="33" cy="76" rx="20" ry="3.2"/><rect class="pg" x="15" y="9" width="38" height="57" rx="3.5"/><path class="pl" d="M23 22h22M23 29h22M23 36h14"/><path class="rb" d="M42 64v14l4.5-3.4L51 78V64z"/><g class="cover"><rect class="cv" x="12" y="6" width="42" height="60" rx="4.5"/><path class="sp" d="M17 6v60"/><circle class="em" cx="35" cy="30" r="10"/><path class="bolt" d="M36.4 22.5L28.6 32h5l-.9 7.5L41 29.6h-5z"/><path class="em" d="M25 52h20"/></g></svg><p><strong>${esc(I.t('mp.d2.signoff.title'))}</strong> ${esc(I.t('mp.d2.signoff.text'))}</p>`;
    main.append(end);
    once(end, () => { end.classList.add('mp2-play'); });
  });

  // 15. If the connection drops, one calm line says the page does not need it (never on load, never inside the deck's frame).
  feature('offline', () => {
    const el = $('toast');
    if (framed || !el || !DX.toaster) return false;
    const say = DX.toaster(el, 5200);
    window.addEventListener('offline', safe('offline', () => say(I.t('mp.d2.offline'))));
  });

  // 16. "Surprise me": the die rolls and a random station opens. It is a dice roll, and says so.
  feature('surprise', () => {
    const picks = doc.querySelector('.picks');
    if (!picks || !demo() || typeof demo().pick !== 'function') return;
    const ids = DATA.rows.map(M.stationId);
    const say = DX.toaster($('toast'), 4200);
    const spots = { 1: [[10, 10]], 2: [[6, 6], [14, 14]], 3: [[6, 6], [10, 10], [14, 14]], 4: [[6, 6], [14, 6], [6, 14], [14, 14]], 5: [[6, 6], [14, 6], [10, 10], [6, 14], [14, 14]], 6: [[6, 5.5], [6, 10], [6, 14.5], [14, 5.5], [14, 10], [14, 14.5]] };
    const die = n => `<svg viewBox="0 0 20 20" focusable="false"><rect x="2" y="2" width="16" height="16" rx="4.2" fill="none" stroke="currentColor" stroke-width="1.7"/>${spots[n].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="1.45" fill="currentColor"/>`).join('')}</svg>`;
    const button = doc.createElement('button');
    button.type = 'button';
    button.className = 'ghost mp2-dice';
    button.title = I.t('mp.d2.surprise.title');
    button.innerHTML = `<span class="mp2-die" aria-hidden="true">${die(5)}</span><span>${esc(I.t('mp.d2.surprise.label'))}</span>`;
    picks.append(button);
    button.addEventListener('click', safe('surprise', () => {
      const here = stationId();
      let id = here;
      for (let tries = 0; tries < 12 && id === here; tries++) id = ids[Math.floor(Math.random() * ids.length)];
      button.querySelector('.mp2-die').innerHTML = die(1 + Math.floor(Math.random() * 6));
      restart(button, 'mp2-roll', 800);
      demo().pick(id);
      say(I.t('mp.d2.surprise.said', { station: iso(stationLabel(M.byId(DATA.rows, id))) }));
    }));
  });

  // 18. A tiny picture drawn from the source hash: the same hash always gives the same picture.
  feature('fingerprint', () => {
    const foot = $('sources'), hash = DATA.source && DATA.source.sha256;
    if (!foot || !/^[0-9a-f]{32,}$/i.test(String(hash))) return;
    const nib = i => parseInt(hash[i], 16);
    let on = [];
    for (let r = 0; r < 5; r++) for (let c = 0; c < 3; c++) on.push(((nib(r * 3 + c) ^ nib(15 + r * 3 + c)) & 1) === 1);
    if (on.filter(Boolean).length < 6) on = on.map(v => !v);
    const cells = [];
    for (let r = 0; r < 5; r++) {
      for (let c = 0; c < 5; c++) {
        if (on[r * 3 + (c < 3 ? c : 4 - c)]) cells.push(`<rect x="${4 + c * 7.2}" y="${4 + r * 7.2}" width="6" height="6" rx="1.3" style="--mp2-i:${r * 5 + c}"/>`);
      }
    }
    const fp = doc.createElement('div');
    fp.className = 'mp2-fp';
    fp.dataset.c = String(1 + (nib(30) % 8));
    fp.innerHTML = `<svg viewBox="0 0 44 44" role="img" aria-label="${esc(I.t('mp.d2.fp.label'))}"><rect class="bd" x=".75" y=".75" width="42.5" height="42.5" rx="7"/>${cells.join('')}</svg><p class="note">${esc(I.t('mp.d2.fp.text'))}</p>`;
    const first = foot.querySelector('p');
    if (first) first.after(fp); else foot.append(fp);
    once(fp, () => { fp.classList.add('mp2-play'); });
  });

  // 19. The first Tab offers two ways past the long evidence card (the link never changes the address, so a shared view survives).
  feature('skip', () => {
    const targets = [['h-card', I.t('mp.d2.skip.card')], ['h-warn', I.t('mp.d2.skip.warn')]].filter(([id]) => $(id));
    if (!targets.length) return;
    const bar = doc.createElement('div');
    bar.className = 'mp2-skip';
    bar.innerHTML = targets.map(([id, text]) => `<a href="#${id}" data-to="${id}">${esc(text)}</a>`).join('');
    doc.body.prepend(bar);
    bar.addEventListener('click', safe('skip', e => {
      const a = e.target.closest('a');
      const head = a && $(a.dataset.to);
      if (!head) return;
      e.preventDefault();
      if (!head.hasAttribute('tabindex')) head.setAttribute('tabindex', '-1');
      head.scrollIntoView({ block: 'start', behavior: 'auto' });
      head.focus({ preventScroll: true });
    }));
  });

  // 20. A removed checklist row slips away instead of vanishing; Undo stays where it was.
  feature('leave', () => {
    const table = $('checklist');
    if (!table || !table.animate) return;
    table.addEventListener('click', safe('leave', e => {
      const button = motion() && e.target.closest && e.target.closest('[data-remove]');
      const tr = button && button.closest('tr'), first = tr && tr.firstElementChild;
      if (!first) return;
      const r = tr.getBoundingClientRect();
      const ghost = doc.createElement('div');
      ghost.className = 'mp2-ghost';
      ghost.setAttribute('aria-hidden', 'true');
      ghost.textContent = first.textContent;
      Object.assign(ghost.style, { left: `${r.left}px`, top: `${r.top}px`, width: `${r.width}px`, height: `${r.height}px` });
      doc.body.append(ghost);
      const way = I.dir === 'rtl' ? -1 : 1;
      const run = ghost.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: `translateX(${way * 56}px) rotate(${way * 1.6}deg)` }], { duration: 380, easing: 'cubic-bezier(.5, 0, .75, 0)', fill: 'forwards' });
      run.onfinish = () => ghost.remove();
      setTimeout(() => ghost.remove(), 700);
    }), true);
  });
})();
