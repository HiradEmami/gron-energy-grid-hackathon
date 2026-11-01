/* DON-Kompas demo: small touches around app.js. Loads after app.js and share.js.
   Every figure comes from the model's result or from the reader's own inputs; every sentence from strings.js (dk.delight.*).
   Nothing here changes what the model decides. */
(function () {
  'use strict';
  const I = window.Draft.i18n, D = window.Draft, M = window.DonModel, S = window.DonShare, App = window.DonDemo;
  const $ = id => document.getElementById(id);
  const rtl = I.dir === 'rtl';
  const num = (v, d = 2) => I.num(v, d);
  const plain = v => new Intl.NumberFormat(I.locale, { maximumFractionDigits: 2, useGrouping: false }).format(Number(v));
  const hours = h => I.t('dk.model.hours', { h });
  const label = ids => (ids.length ? ids.join(' + ') : I.t('dk.model.nothing'));
  const flipText = v => num(v, Number.isInteger(+v.toFixed(6)) ? 0 : 1);
  const ICON = App.icons;
  // The deck shows this page in a frame: there it always starts from the example, and nothing is remembered.
  const embedded = (() => { try { return window.parent !== window; } catch (error) { return true; } })();

  /* Toasts and announcements ----------------------------------------------------------------------------------- */
  const announce = text => {
    const box = $('dk-announce');
    box.textContent = '';
    setTimeout(() => { box.textContent = text; }, 40);
  };
  function toast(text, action) {
    const host = $('toasts');
    const el = document.createElement('div');
    el.className = 'toast';
    const message = document.createElement('span');
    message.textContent = text;
    el.append(message);
    if (action) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'ghost';
      button.textContent = action.label;
      button.addEventListener('click', () => { el.remove(); action.run(); });
      el.append(button);
    }
    host.append(el);
    while (host.children.length > 3) host.firstElementChild.remove();
    setTimeout(() => el.remove(), action ? 9000 : 5000);
  }

  /* The weight slider: a tick at every flip point, and a gentle catch while dragging ---------------------------- */
  const weight = $('weight');
  let flips = [];
  const whole = f => Number.isInteger(+f.toFixed(6));
  // Dragging catches on a flip point that is a whole number; the arrow keys still reach every value.
  const snap = v => { const hit = flips.find(f => whole(f) && Math.abs(v - f) <= 1 + 1e-6); return hit === undefined ? v : Math.round(hit); };

  function drawTicks(r) {
    flips = r.errors.length ? [] : r.segments.slice(0, -1).map(s => s.to);
    let previous = -99;
    $('weight-ticks').innerHTML = flips.map(at => {
      // Two flip points close together share the first label, so the words never overlap.
      const crowded = at - previous < 16;
      previous = at;
      const edge = at < 12 ? ' at-start' : at > 88 ? ' at-end' : '';
      const on = Math.abs(Number(weight.value) - at) < 1e-6 ? ' on' : '';
      return `<span class="tick${edge}${on}${crowded ? ' no-label' : ''}" style="--p:${+at.toFixed(4)}" title="${D.esc(I.t('dk.delight.tickTitle', { at: flipText(at) }))}"><i></i><em>${D.esc(I.t('dk.delight.flipHere'))}</em></span>`;
    }).join('');
  }

  let dragging = false;
  weight.addEventListener('pointerdown', () => { dragging = true; });
  ['pointerup', 'pointercancel'].forEach(name => window.addEventListener(name, () => { dragging = false; }));
  // Capture phase on the wrapper, so the value is adjusted before app.js recalculates.
  weight.parentElement.addEventListener('input', event => {
    if (dragging && event.target === weight) weight.value = String(snap(Number(weight.value)));
  }, true);

  /* The weight bar is a slider too: keys, click, and jumps between flip points --------------------------------- */
  const bar = $('timeline');
  function setWeight(value) {
    const next = Math.min(100, Math.max(0, Math.round(value)));
    if (next === Number(weight.value)) return;
    weight.value = String(next);
    weight.dispatchEvent(new Event('input', { bubbles: true }));
  }
  // The next flip point beyond `from`: forward lands on or just after it, backward on or just before it.
  function jump(from, direction) {
    const sorted = flips.slice().sort((a, b) => a - b);
    if (direction > 0) { const f = sorted.find(x => x > from + 1e-9); return f === undefined ? null : Math.ceil(f - 1e-9); }
    const f = sorted.reverse().find(x => x < from - 1e-9);
    return f === undefined ? null : Math.floor(f + 1e-9);
  }
  bar.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    const now = Number(weight.value);
    // In right-to-left pages the bar is mirrored, so the left arrow means "more weight".
    const more = rtl ? 'ArrowLeft' : 'ArrowRight', less = rtl ? 'ArrowRight' : 'ArrowLeft';
    const direction = event.key === more || event.key === 'ArrowUp' ? 1 : event.key === less || event.key === 'ArrowDown' ? -1 : 0;
    let target = null;
    if (direction) {
      target = event.shiftKey ? jump(now, direction) : now + direction;
      if (target === null) { event.preventDefault(); announce(I.t('dk.delight.noFlip')); return; }
    } else if (event.key === 'PageUp') target = now + 10;
    else if (event.key === 'PageDown') target = now - 10;
    else if (event.key === 'Home') target = 0;
    else if (event.key === 'End') target = 100;
    if (target === null) return;
    event.preventDefault();
    setWeight(target);
  });
  bar.addEventListener('click', event => {
    const box = bar.getBoundingClientRect();
    if (!box.width) return;
    let share = (event.clientX - box.left) / box.width;
    if (rtl) share = 1 - share;
    bar.focus();
    setWeight(snap(Math.round(100 * Math.min(1, Math.max(0, share)))));
  });

  /* "Right now" chip, and a gentle note when the chosen set changes -------------------------------------------- */
  let lastSet = null, noteTimer = null;
  function flash(card) {
    if (!card) return;
    card.classList.remove('flash');
    void card.offsetWidth;
    card.classList.add('flash');
  }
  function updateLive(r) {
    $('live-answer').hidden = r.errors.length > 0;
    if (r.errors.length) return;
    const ids = label(r.best.ids);
    $('live-set').textContent = ids;
    $('live-meta').textContent = I.t('dk.demo.selectedMeta', { hours: num(r.best.hours, 0), budget: num(r.budget, 0), score: num(r.best.score) });
    if (lastSet && lastSet.key !== r.best.key) {
      const note = $('live-change');
      note.textContent = I.t('dk.delight.changed', { from: lastSet.text });
      note.hidden = false;
      clearTimeout(noteTimer);
      noteTimer = setTimeout(() => { note.hidden = true; }, 8000);
      announce(I.t('dk.delight.announce', { ids, from: lastSet.text }));
      flash($('selected').closest('.card'));
    }
    lastSet = { key: r.best.key, text: ids };
  }

  /* Prerequisite map, and what hovering or focusing a package lights up ---------------------------------------- */
  const NODE = 17, GAP_X = 64, GAP_Y = 50, PAD = 26;
  const sep = I.t('dk.model.sep.list');

  function describe(r, id) {
    const by = Object.fromEntries(r.packages.map(p => [p.id, p]));
    const needs = (by[id].requires || []).filter(q => by[q] && q !== id);
    const neededBy = r.packages.filter(p => (p.requires || []).includes(id)).map(p => p.id);
    const parts = [needs.length ? I.t('dk.delight.map.needs', { list: needs.join(sep) }) : I.t('dk.delight.map.needsNone')];
    if (neededBy.length) parts.push(I.t('dk.delight.map.neededBy', { list: neededBy.join(sep) }));
    if (by[id].open) parts.push(I.t('dk.delight.map.open'));
    const chosen = !r.errors.length && r.best.ids.includes(id);
    if (chosen) parts.push(I.t('dk.delight.map.chosen'));
    const text = parts.join(I.t('dk.model.sep.clause'));
    let note = I.t('dk.delight.map.nodeLabel', { id, text });
    if (!r.errors.length) {
      const holding = r.all.filter(s => s.ids.includes(id));
      note += `. ${I.t('dk.delight.hot.in', { n: num(holding.length, 0), total: num(r.considered, 0), feasible: num(holding.filter(s => s.feasible).length, 0) })}`;
    }
    return { needs, neededBy, chosen, text, note };
  }

  // Rows are prerequisite levels (what comes first sits higher); within a row the packages keep their order.
  function drawMap(r) {
    const list = r.packages;
    const by = Object.fromEntries(list.map(p => [p.id, p]));
    const depth = {};
    const level = (id, trail) => {
      if (id in depth) return depth[id];
      if (trail.includes(id)) return 0; // circular prerequisites are reported by the error box; the map stays finite
      const needs = (by[id].requires || []).filter(q => by[q] && q !== id);
      depth[id] = needs.length ? 1 + Math.max(...needs.map(q => level(q, [...trail, id]))) : 0;
      return depth[id];
    };
    list.forEach(p => level(p.id, []));
    const rows = [];
    list.forEach(p => { (rows[depth[p.id]] = rows[depth[p.id]] || []).push(p.id); });
    const widest = Math.max(...Array.from(rows, row => (row || []).length));
    const W = 2 * PAD + (widest - 1) * GAP_X, H = 2 * PAD + (rows.length - 1) * GAP_Y;
    const at = {};
    rows.forEach((row, y) => (row || []).forEach((id, k) => {
      const x = PAD + (widest - row.length) * GAP_X / 2 + k * GAP_X;
      at[id] = { x: rtl ? W - x : x, y: PAD + y * GAP_Y };
    }));
    const edges = [];
    list.forEach(p => (p.requires || []).filter(q => by[q] && q !== p.id).forEach(q => {
      const a = at[q], b = at[p.id];
      const dx = b.x - a.x, dy = b.y - a.y, len = Math.hypot(dx, dy) || 1;
      const sx = a.x + dx / len * NODE, sy = a.y + dy / len * NODE, ex = b.x - dx / len * (NODE + 3), ey = b.y - dy / len * (NODE + 3);
      // An edge that skips a level bows sideways, clear of the packages in between.
      const bow = Math.abs(depth[p.id] - depth[q]) > 1 ? ` Q${((sx + ex) / 2 + (rtl ? -34 : 34)).toFixed(1)},${((sy + ey) / 2).toFixed(1)} ${ex.toFixed(1)},${ey.toFixed(1)}` : ` L${ex.toFixed(1)},${ey.toFixed(1)}`;
      edges.push(`<path class="dm-edge" data-from="${q}" data-to="${p.id}" d="M${sx.toFixed(1)},${sy.toFixed(1)}${bow}" marker-end="url(#dm-arrow)"/>`);
    }));
    const nodes = list.map(p => {
      const info = describe(r, p.id);
      const badges = (info.chosen ? '<circle class="dm-badge" cx="13" cy="-13" r="7"/><path class="dm-tick" d="M9.8 -13 12.2 -10.6 16.4 -15.4"/>' : '') +
        (p.open ? '<circle class="dm-badge-open" cx="13" cy="13" r="7"/><text class="dm-q" x="13" y="13.5">?</text>' : '');
      return `<g class="dm-node${p.open ? ' is-open' : ''}${info.chosen ? ' is-chosen' : ''}" data-id="${p.id}" tabindex="0" role="img" aria-label="${D.esc(I.t('dk.delight.map.nodeLabel', { id: p.id, text: info.text }))}" transform="translate(${at[p.id].x.toFixed(1)} ${at[p.id].y})"><circle class="dm-ring" r="${NODE + 6}"/><circle r="${NODE}"/><text text-anchor="${I.anchor('middle')}" y="1">${p.id}</text>${badges}</g>`;
    });
    const map = $('depmap');
    map.setAttribute('viewBox', `0 0 ${W} ${H}`);
    map.style.width = `${W}px`;
    map.innerHTML = '<defs><marker id="dm-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path class="dm-head" d="M0 1 9 5 0 9z"/></marker>' +
      '<marker id="dm-arrow-hot" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path class="dm-head is-hot" d="M0 1 9 5 0 9z"/></marker></defs>' + edges.join('') + nodes.join('');
  }

  $('depmap-legend').innerHTML = [
    [ICON.missing_prerequisite, I.t('dk.delight.legend.arrow')],
    [ICON.open_condition, I.t('dk.delight.legend.open')],
    [ICON.chosen, I.t('dk.delight.legend.chosen')],
  ].map(([icon, text]) => `<li>${icon} <span>${D.esc(text)}</span></li>`).join('');

  let hot = null;
  function applyHot() {
    const r = App.result;
    if (hot && !(r && r.packages.some(p => p.id === hot))) hot = null;
    const info = hot ? describe(r, hot) : null;
    const related = new Set(info ? [...info.needs, ...info.neededBy] : []);
    document.querySelectorAll('#depmap .dm-node, #packages tbody tr').forEach(el => {
      el.classList.toggle('is-hot', !!hot && el.dataset.id === hot);
      el.classList.toggle('is-rel', related.has(el.dataset.id));
    });
    document.querySelectorAll('#depmap .dm-edge').forEach(el => {
      const on = !!hot && (el.dataset.from === hot || el.dataset.to === hot);
      el.classList.toggle('is-hot', on);
      el.setAttribute('marker-end', on ? 'url(#dm-arrow-hot)' : 'url(#dm-arrow)');
    });
    // The combinations (and the weight bands) that contain the package.
    document.querySelectorAll('#all tbody tr, #timeline .seg').forEach(el => el.classList.toggle('has-hot', !!hot && (el.dataset.ids || '').includes(hot)));
    $('hot-note').textContent = info ? info.note : I.t('dk.delight.hotHint');
  }
  function setHot(id) {
    if (id === hot) return;
    hot = id;
    applyHot();
  }
  const packageAt = target => { const el = target.closest ? target.closest('[data-id]') : null; return el ? el.dataset.id : null; };
  ['packages', 'depmap'].forEach(id => {
    const box = $(id);
    box.addEventListener('mouseover', event => setHot(packageAt(event.target)));
    box.addEventListener('mouseleave', () => setHot(null));
    box.addEventListener('focusin', event => setHot(packageAt(event.target)));
    box.addEventListener('focusout', () => setHot(null));
  });

  /* "Why not this one?" ---------------------------------------------------------------------------------------- */
  let openWhy = null;
  function peekHtml(r, s) {
    const by = Object.fromEntries(r.packages.map(p => [p.id, p]));
    const fixes = [...new Set(s.reasonCodes.map(c => {
      if (c.code === 'over_budget') return `${ICON.over_budget} ${D.esc(I.t('dk.delight.fix.over', { hours: hours(plain(s.hours)), budget: hours(plain(r.budget)) }))}`;
      if (c.code === 'missing_prerequisite') return `${ICON.missing_prerequisite} ${D.esc(I.t('dk.delight.fix.missing', { requires: c.params.requires, id: c.params.id, hours: hours(plain(by[c.params.requires].hours)) }))}`;
      return `${ICON.open_condition} ${D.esc(I.t('dk.delight.fix.open', { id: c.params.id }))}`;
    }))];
    // The score of a combination does not depend on whether it is allowed, so this comparison is exact.
    const gap = s.score - r.best.score;
    const vars = { diff: num(Math.abs(gap)), score: num(s.score), best: num(r.best.score) };
    const compare = Math.abs(gap) < 1e-9 ? I.t('dk.delight.peek.tie', vars) : gap > 0 ? I.t('dk.delight.peek.higher', vars) : I.t('dk.delight.peek.lower', vars);
    return `<div class="peek-body"><strong>${D.esc(I.t('dk.delight.peek.lead'))}</strong><ul>${fixes.map(f => `<li>${f}</li>`).join('')}</ul><p>${D.esc(compare)}</p></div>`;
  }
  function setWhy(key, on) {
    const table = $('all');
    table.querySelectorAll('.peek-body').forEach(box => box.remove());
    table.querySelectorAll('[data-why]').forEach(b => b.setAttribute('aria-expanded', 'false'));
    openWhy = null;
    const r = App.result;
    const s = on && r && !r.errors.length ? r.all.find(x => x.key === key && !x.feasible) : null;
    const button = s ? table.querySelector(`[data-why="${key}"]`) : null;
    if (!button) return;
    button.closest('td').insertAdjacentHTML('beforeend', peekHtml(r, s));
    button.setAttribute('aria-expanded', 'true');
    openWhy = key;
  }
  $('all').addEventListener('click', event => {
    const button = event.target.closest('[data-why]');
    if (button) setWhy(button.dataset.why, button.getAttribute('aria-expanded') !== 'true');
  });

  /* Toasts for edits, undo ------------------------------------------------------------------------------------- */
  document.addEventListener('don:edit', event => {
    const { kind, id } = event.detail;
    if (kind === 'remove') toast(I.t('dk.delight.removed', { id }), { label: I.t('dk.delight.undoShort'), run: () => App.undo() && toast(I.t('dk.delight.undone')) });
    else if (kind === 'reset') toast(I.t('dk.delight.reset'), { label: I.t('dk.delight.undoShort'), run: () => App.undo() && toast(I.t('dk.delight.undone')) });
    else if (kind === 'undo') toast(I.t('dk.delight.undone'));
  });

  /* Share link, remembered inputs ------------------------------------------------------------------------------ */
  const STORE = 'dk-inputs';
  const DEFAULT_JSON = S.encode(S.defaults());
  let saveTimer = null;
  const tryTo = fn => { try { return fn(); } catch (error) { return undefined; } }; // storage and history can be blocked

  function persist(r) {
    if (embedded || r.errors.length) return;
    clearTimeout(saveTimer);
    saveTimer = setTimeout(() => {
      const state = App.getState(), json = S.encode(state), pristine = json === DEFAULT_JSON;
      const hash = pristine ? '' : S.toHash(state);
      tryTo(() => history.replaceState(null, '', pristine ? location.pathname + location.search : hash));
      tryTo(() => sessionStorage.setItem('dk-hash', hash));
      tryTo(() => (pristine ? localStorage.removeItem(STORE) : localStorage.setItem(STORE, json)));
    }, 300);
  }
  function startOver() {
    App.setState(S.defaults());
    tryTo(() => localStorage.removeItem(STORE));
  }
  function restore(fromHashChange) {
    const link = S.fromHash(location.hash);
    if (link === false) { toast(I.t('dk.delight.badLink')); return; }
    if (link) {
      // Switching language reloads the page with the same hash: no need to announce our own link back to us.
      const ours = tryTo(() => sessionStorage.getItem('dk-hash') === location.hash);
      App.setState(link);
      if (!ours) toast(I.t('dk.delight.fromLink'));
      return;
    }
    if (fromHashChange || embedded) return;
    const saved = tryTo(() => localStorage.getItem(STORE));
    const state = saved ? S.decode(saved) : null;
    if (state && S.encode(state) !== DEFAULT_JSON) {
      App.setState(state);
      toast(I.t('dk.delight.restored'), { label: I.t('dk.delight.startOver'), run: startOver });
    }
  }
  window.addEventListener('hashchange', () => restore(true));

  /* Copy ------------------------------------------------------------------------------------------------------- */
  function copy(text) {
    const legacy = () => tryTo(() => {
      const field = document.createElement('textarea');
      field.value = text;
      field.setAttribute('readonly', '');
      field.style.position = 'fixed';
      field.style.opacity = '0';
      document.body.append(field);
      field.select();
      const ok = document.execCommand('copy');
      field.remove();
      return ok;
    });
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text).then(() => true, () => legacy() === true);
    return Promise.resolve(legacy() === true);
  }
  const copied = (ok, message) => toast(ok ? message : I.t('dk.delight.copyFailed'));
  $('copy-link').addEventListener('click', () => {
    const link = `${location.href.split('#')[0]}${S.toHash(App.getState())}`;
    copy(link).then(ok => copied(ok, I.t('dk.delight.linkCopied')));
  });
  $('copy-brief').addEventListener('click', () => copy(App.brief()).then(ok => copied(ok, I.t('dk.delight.briefCopied'))));

  /* Print: the same brief as the Markdown export, laid out as a page ------------------------------------------- */
  function briefHtml(markdown) {
    const plainText = D.esc;
    const bold = text => plainText(text).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    const out = [];
    let list = false, table = false;
    const close = () => {
      if (list) out.push('</ul>');
      if (table) out.push('</tbody></table>');
      list = table = false;
    };
    markdown.split('\n').forEach(line => {
      if (!line.trim()) { close(); return; }
      if (/^\|[-|\s]+\|$/.test(line)) return;
      if (line.startsWith('|')) {
        const cells = line.slice(1, -1).split('|').map(c => c.trim());
        if (!table) { close(); out.push(`<table><thead><tr>${cells.map(c => `<th>${plainText(c)}</th>`).join('')}</tr></thead><tbody>`); table = true; }
        else out.push(`<tr>${cells.map(c => `<td>${plainText(c)}</td>`).join('')}</tr>`);
        return;
      }
      if (line.startsWith('- ')) { if (!list) { close(); out.push('<ul>'); list = true; } out.push(`<li>${bold(line.slice(2))}</li>`); return; }
      close();
      if (line.startsWith('## ')) out.push(`<h2>${bold(line.slice(3))}</h2>`);
      else if (line.startsWith('# ')) out.push(`<h1>${bold(line.slice(2))}</h1>`);
      else out.push(`<p>${bold(line)}</p>`);
    });
    close();
    return out.join('');
  }
  function buildPrint() {
    const r = App.result;
    if (!r || r.errors.length) return;
    // The printed page keeps the model-exactness and no-claims caveats as strong as the screen does.
    const extra = `\n- ${I.t('dk.demo.assume.2')}\n- ${I.t('dk.demo.assume.5')}\n`;
    $('print-brief').innerHTML = briefHtml(App.brief().trimEnd() + extra);
    document.body.classList.add('print-brief-on');
  }
  window.addEventListener('beforeprint', buildPrint);
  window.addEventListener('afterprint', () => document.body.classList.remove('print-brief-on'));
  $('print-brief-btn').addEventListener('click', () => window.print());

  /* One place that reacts to every recalculation --------------------------------------------------------------- */
  function onRender(r) {
    const bad = r.errors.length > 0;
    ['copy-link', 'copy-brief', 'print-brief-btn'].forEach(id => { $(id).disabled = bad; });
    drawTicks(r);
    drawMap(r);
    applyHot();
    updateLive(r);
    const keep = openWhy;
    setWhy(keep, !bad);
    persist(r);
  }
  document.addEventListener('don:render', event => onRender(event.detail));
  onRender(App.result);
  restore(false);
})();
