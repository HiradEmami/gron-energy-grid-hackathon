/* BuurtSynergie delight layer: small conveniences around the demo (chart crosshair, sun and moon hints, easing numbers,
   shareable link, remembered settings, drag-and-drop, shortcuts, toasts). Classic script; app.js works without it.
   The pure helpers (state codec, chart geometry) are exported under .pure for the tests; the page is touched only in init(). */
(function (root) {
  'use strict';
  const STORE = 'buurtsynergie-last';
  const KEYS = ['scenario', 'cap', 'rate', 'share', 'company', 'from', 'to', 'target', 'kw', 'muni', 'profile'];
  const $ = id => document.getElementById(id);
  const I = () => root.Draft.i18n;
  const t = (key, vars) => I().t(key, vars);
  const esc = value => root.Draft.esc(value);
  const reduced = () => { try { return !!(root.matchMedia && root.matchMedia('(prefers-reduced-motion: reduce)').matches); } catch (error) { return true; } };

  /* ---- State codec: the inputs as a readable "#cap=160&rate=4.25" string; every value is validated on the way in. ---- */
  const stepped = (text, min, max, step) => {
    if (!/^\d+(\.\d+)?$/.test(text)) return null;
    const value = Math.min(max, Math.max(min, Number(text)));
    return String(+(Math.round(value / step) * step).toFixed(2));
  };
  function clean(key, text, allowed) {
    const s = String(text === undefined || text === null ? '' : text).trim();
    switch (key) {
      case 'scenario': return ['complementary', 'synchronized'].includes(s) ? s : null;
      case 'cap': return stepped(s, 40, 300, 5);
      case 'rate': return /^\d{1,4}([.,]\d{1,4})?$/.test(s) ? s.replace(',', '.') : null;
      case 'share': return stepped(s, 0, 100, 5);
      case 'company': return /^[0-7]$/.test(s) ? s : null;
      case 'from': return stepped(s, 0, 23.75, 0.25);
      case 'to': return stepped(s, 0.25, 24, 0.25);
      case 'target': return stepped(s, 0, 23.75, 0.25);
      case 'kw': return stepped(s, 0, 100000, 1);
      case 'muni': return ((allowed && allowed.municipalities) || []).includes(s) ? s : null;
      case 'profile': return ((allowed && allowed.profiles) || []).includes(s) ? s : null;
      default: return null;
    }
  }
  // Uploaded profiles are too large and too private for a link, so an uploaded scenario is left out.
  function encode(values) {
    const uploaded = values.scenario === 'uploaded';
    return KEYS.filter(k => !(uploaded && (k === 'scenario' || k === 'company')) && values[k] !== undefined && values[k] !== null && String(values[k]).trim() !== '')
      .map(k => `${k}=${encodeURIComponent(String(values[k]).trim())}`).join('&');
  }
  function decode(text, allowed) {
    const body = String(text || '').replace(/^#/, '');
    if (!body.includes('=')) return null;
    let params;
    try { params = new URLSearchParams(body); } catch (error) { return null; }
    const out = {};
    KEYS.forEach(k => {
      if (!params.has(k)) return;
      const value = clean(k, params.get(k), allowed);
      if (value !== null) out[k] = value;
    });
    return Object.keys(out).length ? out : null;
  }

  /* ---- Chart geometry, read back from the SVG that shared/chart.js drew (grid lines carry the plot box). ---- */
  function niceTop(yMax) {
    const step = root.Draft.niceStep(yMax || 1);
    return Math.max(step, Math.ceil((yMax || 1) / step) * step);
  }
  function geometry(svg, yMax, steps) {
    const view = (svg.getAttribute('viewBox') || '0 0 760 300').split(/\s+/).map(Number);
    const grid = [...svg.querySelectorAll('line')].filter(l => l.getAttribute('stroke') === 'var(--line)');
    if (!grid.length) return null;
    const ys = grid.map(l => Number(l.getAttribute('y1')));
    return { W: view[2] || 760, H: view[3] || 300, x0: Number(grid[0].getAttribute('x1')), x1: Number(grid[0].getAttribute('x2')), yTop: Math.min(...ys), yBase: Math.max(...ys), top: niceTop(yMax), steps };
  }
  const xAt = (g, i) => g.x0 + (g.x1 - g.x0) * (i + 0.5) / g.steps;
  const yAt = (g, v) => g.yBase - (g.yBase - g.yTop) * Math.max(0, v) / g.top;
  const stepAtView = (g, u) => Math.max(0, Math.min(g.steps - 1, Math.floor((u - g.x0) / (g.x1 - g.x0) * g.steps)));

  /* ---- Numbers that ease to their new value (skipped for reduced motion, a hidden tab or a first draw). ---- */
  const runs = new Map();
  function ease(el, from, to, fmt, ms) {
    const key = (el.dataset && el.dataset.k) || el;
    const prev = runs.get(key);
    if (prev) { root.cancelAnimationFrame(prev.raf); runs.delete(key); }
    if (!Number.isFinite(from) || from === to || reduced() || !root.requestAnimationFrame || document.hidden) { el.textContent = fmt(to); return; }
    const total = ms || 380;
    const run = { raf: 0 };
    let t0 = null;
    runs.set(key, run);
    el.textContent = fmt(from);
    const finish = () => { if (runs.get(key) === run) runs.delete(key); el.textContent = fmt(to); };
    const tick = now => {
      if (runs.get(key) !== run) return;
      if (t0 === null) t0 = now;
      const p = Math.min(1, (now - t0) / total);
      if (p >= 1) { finish(); return; }
      el.textContent = fmt(from + (to - from) * (1 - Math.pow(1 - p, 3)));
      run.raf = root.requestAnimationFrame(tick);
    };
    run.raf = root.requestAnimationFrame(tick);
    // A throttled tab may never run the frames: the timer guarantees the final number.
    setTimeout(() => { if (runs.get(key) === run) { root.cancelAnimationFrame(run.raf); finish(); } }, total + 80);
  }

  /* ---- Screen-reader summary: one polite sentence after the inputs settle, instead of a live region that chatters. ---- */
  let announceTimer = null, lastAnnounced = '';
  function announce(text) {
    clearTimeout(announceTimer);
    announceTimer = setTimeout(() => {
      const el = $('sr-summary');
      if (el && text !== lastAnnounced) { el.textContent = text; lastAnnounced = text; }
    }, 700);
  }

  /* ---- Toasts: short, polite, dismissible, paused while hovered or focused. ---- */
  function toast(text, options) {
    const opts = options || {};
    let host = $('toasts');
    if (!host) {
      host = Object.assign(document.createElement('div'), { id: 'toasts' });
      host.setAttribute('role', 'status');
      host.setAttribute('aria-live', 'polite');
      document.body.appendChild(host);
    }
    const el = document.createElement('div');
    el.className = 'toast';
    el.appendChild(Object.assign(document.createElement('span'), { textContent: text }));
    let timer = null;
    const dismiss = () => { clearTimeout(timer); el.remove(); };
    const arm = () => { clearTimeout(timer); timer = setTimeout(dismiss, opts.action ? 8000 : 5200); };
    if (opts.action) {
      const go = Object.assign(document.createElement('button'), { type: 'button', textContent: opts.action.label });
      go.addEventListener('click', () => { opts.action.run(); dismiss(); });
      el.appendChild(go);
    }
    const close = Object.assign(document.createElement('button'), { type: 'button', className: 'toast-close', textContent: '×' });
    close.setAttribute('aria-label', t('bs.dx.toast.close'));
    close.addEventListener('click', dismiss);
    el.appendChild(close);
    ['mouseenter', 'focusin'].forEach(name => el.addEventListener(name, () => clearTimeout(timer)));
    ['mouseleave', 'focusout'].forEach(name => el.addEventListener(name, arm));
    while (host.children.length >= 3) host.children[0].remove();
    host.appendChild(el);
    arm();
    return dismiss;
  }

  /* ---- Overlay layer: a quiet sun and moon above the time axis, and the crosshair. It is a second SVG laid over the chart
     (never inside it), so the chart's own markup stays exactly as shared/chart.js drew it. The bands are clock hours, for orientation only. ---- */
  function skyHtml(g) {
    const at = h => (g.x0 + (g.x1 - g.x0) * h / 24).toFixed(1);
    const y = Math.max(8, g.yTop - 11).toFixed(1);
    const moon = h => `<path class="moon" transform="translate(${at(h)} ${y})" d="M2.5-4.33A5 5 0 1 0 2.5 4.33A4.6 4.6 0 0 1 2.5-4.33Z"/>`;
    const rays = Array.from({ length: 8 }, (_, k) => {
      const a = k * Math.PI / 4;
      return `M${(4.3 * Math.cos(a)).toFixed(2)} ${(4.3 * Math.sin(a)).toFixed(2)}L${(5.9 * Math.cos(a)).toFixed(2)} ${(5.9 * Math.sin(a)).toFixed(2)}`;
    }).join('');
    return `<g class="sky">${moon(3)}<g transform="translate(${at(12)} ${y})"><circle class="sun-core" r="2.6"/><path class="sun-ray" d="${rays}"/></g>${moon(21)}</g>`;
  }

  /* ---- Crosshair: hover, tap or arrow keys read any quarter hour. The slider sits over the chart, so the chart keeps its own description. ---- */
  const scrubs = new Map();
  const clampStep = (s, i) => Math.max(0, Math.min(s.spec.steps - 1, i));
  function setAria(s) {
    const row = s.spec.row(s.step);
    s.hit.setAttribute('aria-valuenow', String(s.step));
    s.hit.setAttribute('aria-valuetext', row.sentence);
  }
  // Repaint the overlay: sky always (when asked for), crosshair only while reading.
  function paint(s) {
    const { spec, geo } = s;
    if (!geo) { s.layer.innerHTML = ''; return; }
    s.layer.setAttribute('viewBox', `0 0 ${geo.W} ${geo.H}`);
    let html = spec.sky ? skyHtml(geo) : '';
    if (s.visible) {
      const x = xAt(geo, s.step).toFixed(1);
      const dots = (spec.dots || []).map(d => `<circle cx="${x}" cy="${yAt(geo, d.values[s.step]).toFixed(1)}" r="${d.r || 3.2}" fill="${d.color}"/>`).join('');
      html += `<g class="xh"><line x1="${x}" x2="${x}" y1="${geo.yTop}" y2="${geo.yBase}"/>${dots}</g>`;
    }
    s.layer.innerHTML = html;
  }
  function draw(s) {
    const { spec, geo } = s;
    if (!geo) return;
    paint(s);
    const row = spec.row(s.step);
    const item = it => `<li><span><i class="swatch" style="background:${it.color}"></i>${esc(it.name)}</span><b>${esc(it.value)}</b></li>`;
    s.read.innerHTML = `<div class="xh-time">${esc(row.time)}</div>` +
      `<div class="xh-row"><span><i class="swatch" style="background:${row.head.color}"></i>${esc(row.head.label)}</span><b>${esc(row.head.value)}</b></div>` +
      (row.state ? `<div class="xh-state${row.state.over ? ' over' : ''}">${esc(row.state.text)}</div>` : '') +
      (row.note ? `<div class="xh-note">${esc(row.note)}</div>` : '') +
      ((row.items || []).length ? `<ul>${row.items.map(item).join('')}</ul>` : '');
    s.read.hidden = false;
    // Physical pixels measured from the left edge are right in both writing directions: the time axis never mirrors.
    const rect = spec.svg.getBoundingClientRect(), box = s.wrap.getBoundingClientRect();
    const px = (rect.left - box.left) + xAt(geo, s.step) * (rect.width && geo.W ? rect.width / geo.W : 1);
    const width = s.read.offsetWidth || 190, room = box.width || rect.width || 0;
    let left = px + 14;
    if (left + width > room) left = px - 14 - width;
    s.read.style.left = `${Math.round(Math.max(0, left))}px`;
  }
  function hide(s) {
    s.visible = false;
    s.read.hidden = true;
    paint(s);
  }
  function bindScrub(s) {
    const move = e => {
      const rect = s.spec.svg.getBoundingClientRect();
      if (!rect.width || !s.geo) return;
      s.step = stepAtView(s.geo, (e.clientX - rect.left) / rect.width * s.geo.W);
      s.visible = true;
      setAria(s);
      draw(s);
    };
    s.hit.addEventListener('pointermove', move);
    s.hit.addEventListener('pointerdown', move);
    s.hit.addEventListener('pointerleave', () => { if (!s.focused) hide(s); });
    s.hit.addEventListener('focus', () => { s.focused = true; s.visible = true; draw(s); });
    s.hit.addEventListener('blur', () => { s.focused = false; hide(s); });
    s.hit.addEventListener('keydown', e => {
      // The time axis runs left to right in every language, so the arrow keys keep their physical meaning.
      const delta = { ArrowRight: 1, ArrowLeft: -1, PageUp: 4, PageDown: -4 }[e.key];
      let i = s.step;
      if (delta !== undefined) i += delta;
      else if (e.key === 'Home') i = 0;
      else if (e.key === 'End') i = s.spec.steps - 1;
      else if (e.key === 'Escape') { s.hit.blur(); return; }
      else return;
      e.preventDefault();
      s.step = clampStep(s, i);
      s.visible = true;
      setAria(s);
      draw(s);
    });
  }
  // spec: { svg, steps, yMax, start, sky, label, row(step) -> { time, head:{color,label,value}, state, note, items, sentence }, dots:[{color, values, r}] }
  function scrub(wrap, spec) {
    let s = scrubs.get(wrap);
    if (!s) {
      wrap.insertAdjacentHTML('beforeend', '<svg class="xh-layer" aria-hidden="true" focusable="false"></svg><div class="xh-hit" tabindex="0" role="slider" aria-orientation="horizontal" aria-valuemin="0"></div><div class="xh-read" hidden aria-hidden="true"></div>');
      s = { wrap, layer: wrap.querySelector('.xh-layer'), hit: wrap.querySelector('.xh-hit'), read: wrap.querySelector('.xh-read'), step: null, visible: false, focused: false, spec, geo: null };
      scrubs.set(wrap, s);
      bindScrub(s);
    }
    s.spec = spec;
    s.geo = geometry(spec.svg, spec.yMax, spec.steps);
    s.hit.setAttribute('aria-label', spec.label);
    s.hit.setAttribute('aria-valuemax', String(spec.steps - 1));
    s.step = clampStep(s, s.step === null ? spec.start : s.step);
    setAria(s);
    if (s.visible) draw(s); else paint(s);
  }

  /* ---- Page wiring: restore, link, reset, print, help, shortcuts, drag-and-drop. ---- */
  function legacyCopy(text) {
    try {
      const area = Object.assign(document.createElement('textarea'), { value: text });
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      const ok = document.execCommand('copy');
      area.remove();
      return !!ok;
    } catch (error) { return false; }
  }

  function init(api) {
    // In the deck's live-demo frame the presenter's earlier experiments must not leak into the next run.
    const embedded = (() => { try { return root.self !== root.top; } catch (error) { return true; } })();
    const defaultsEnc = encode(api.defaults);
    let timer = null;

    function persist() {
      const enc = encode(api.read());
      const isDefault = enc === defaultsEnc;
      try {
        const current = location.hash.slice(1);
        if (isDefault) { if (current.includes('=')) history.replaceState(null, '', location.pathname + location.search); }
        else if (current !== enc) history.replaceState(null, '', `#${enc}`);
      } catch (error) { /* the address bar is a nicety */ }
      if (embedded) return;
      try { if (isDefault) localStorage.removeItem(STORE); else localStorage.setItem(STORE, enc); } catch (error) { /* storage unavailable */ }
    }
    const changed = () => { clearTimeout(timer); timer = setTimeout(persist, 250); };

    const startOver = () => { api.apply(api.defaults); toast(t('bs.dx.reset.done')); };
    const offer = text => toast(text, { action: { label: t('bs.dx.reset'), run: startOver } });

    let restored = null, how = null;
    const fromLink = decode(location.hash, api.allowed);
    if (fromLink) { restored = fromLink; how = 'link'; }
    else if (!embedded) {
      try {
        const saved = decode(localStorage.getItem(STORE), api.allowed);
        if (saved && encode({ ...api.defaults, ...saved }) !== defaultsEnc) { restored = saved; how = 'last'; }
      } catch (error) { /* storage unavailable: start from the example */ }
    }
    if (restored) api.apply({ ...api.defaults, ...restored });

    async function copyLink() {
      const values = api.read();
      const url = `${location.href.split('#')[0]}#${encode(values)}`;
      try { history.replaceState(null, '', `#${encode(values)}`); } catch (error) { /* the copy below still works */ }
      let ok = false;
      try { if (navigator.clipboard && navigator.clipboard.writeText) { await navigator.clipboard.writeText(url); ok = true; } } catch (error) { ok = false; }
      if (!ok) ok = legacyCopy(url);
      toast(ok ? t('bs.dx.share.copied') + (values.scenario === 'uploaded' ? ` ${t('bs.dx.share.uploaded')}` : '') : t('bs.dx.share.manual'));
    }

    function fillPrintHead() {
      const head = $('print-head');
      if (!head) return;
      const v = api.read();
      const rate = v.rate === '' || v.rate === undefined ? null : Number(String(v.rate).replace(',', '.'));
      const date = new Intl.DateTimeFormat(`${I().locale}-u-ca-gregory`, { dateStyle: 'long' }).format(new Date());
      head.textContent = t('bs.dx.print.head', {
        date, scenario: $('scenario').selectedOptions[0] ? $('scenario').selectedOptions[0].textContent : '',
        cap: `${I().num(Number(v.cap), 0)} kW`, share: I().pct(Number(v.share) / 100, 0),
        rate: Number.isFinite(rate) && rate >= 0 ? t('bs.dx.print.rate', { rate: I().num(rate, 2) }) : t('bs.dx.print.noRate'),
      });
    }
    const print = () => { fillPrintHead(); root.print(); };

    const help = $('help');
    const openHelp = () => { if (help && !help.open) { if (help.showModal) help.showModal(); else help.setAttribute('open', ''); } };
    const closeHelp = () => { if (help && help.open) { if (help.close) help.close(); else help.removeAttribute('open'); } };
    if (help) help.addEventListener('click', e => { if (e.target === help) closeHelp(); });

    const click = (id, fn) => { const el = $(id); if (el) el.addEventListener('click', fn); };
    click('share', copyLink);
    click('reset', startOver);
    click('print', print);
    click('help-open', openHelp);
    click('help-close', closeHelp);
    root.addEventListener('beforeprint', fillPrintHead);
    root.addEventListener('hashchange', () => {
      const next = decode(location.hash, api.allowed);
      if (next && encode({ ...api.defaults, ...next }) !== encode(api.read())) { api.apply({ ...api.defaults, ...next }); toast(t('bs.dx.restore.link')); }
    });

    const jump = n => {
      const heading = $({ 1: 'h-group', 2: 'h-flex', 3: 'h-split', 4: 'h-context' }[n]);
      if (!heading) return;
      heading.tabIndex = -1;
      heading.focus({ preventScroll: true });
      heading.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'start' });
    };
    document.addEventListener('keydown', e => {
      if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey) return;
      const target = e.target;
      if (target && target.closest && target.closest('input, select, textarea, [contenteditable="true"]')) return;
      const code = e.code || '';
      const question = e.key === '?' || (code === 'Slash' && e.shiftKey);
      if (e.key === 'Escape') {
        const host = $('toasts');
        if (host && host.lastChild) host.lastChild.remove();
        return;
      }
      if (question) { e.preventDefault(); if (help && help.open) closeHelp(); else openHelp(); return; }
      if (e.shiftKey || (help && help.open)) return;
      // Keys match by position, so they also work on a Persian keyboard layout.
      if (code === 'KeyL') { e.preventDefault(); copyLink(); }
      else if (code === 'KeyR') { e.preventDefault(); startOver(); }
      else if (code === 'KeyP') { e.preventDefault(); print(); }
      else if (code === 'KeyS') { e.preventDefault(); api.apply({ scenario: api.read().scenario === 'synchronized' ? 'complementary' : 'synchronized' }); }
      else if (/^Digit[1-4]$/.test(code)) { e.preventDefault(); jump(Number(code.slice(5))); }
    });

    // A CSV dropped anywhere on the page loads, so a missed target never turns into a download of the file.
    let depth = 0;
    const dragging = on => document.body.classList.toggle('dx-dragging', on);
    const hasFiles = e => !!(e.dataTransfer && [...(e.dataTransfer.types || [])].includes('Files'));
    root.addEventListener('dragenter', e => { if (hasFiles(e)) { e.preventDefault(); depth += 1; dragging(true); } });
    root.addEventListener('dragover', e => { if (hasFiles(e)) { e.preventDefault(); e.dataTransfer.dropEffect = 'copy'; } });
    root.addEventListener('dragleave', e => { if (hasFiles(e)) { depth = Math.max(0, depth - 1); if (!depth) dragging(false); } });
    root.addEventListener('drop', e => {
      if (!hasFiles(e)) return;
      e.preventDefault();
      depth = 0;
      dragging(false);
      const file = e.dataTransfer.files && e.dataTransfer.files[0];
      if (file) api.loadFile(file);
    });

    if (restored) setTimeout(() => (how === 'link' ? offer(t('bs.dx.restore.link')) : offer(t('bs.dx.restore.last'))), 0);
    return { changed };
  }

  root.BuurtDelight = Object.freeze({ init, scrub, ease, announce, toast, pure: Object.freeze({ clean, encode, decode, geometry, niceTop, xAt, yAt, stepAtView, KEYS }) });
})(globalThis);
