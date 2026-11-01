(function () {
  'use strict';
  window.Draft.i18n.start();
  const M = window.PassportModel, D = window.Draft, DATA = window.PASSPORT_DATA, DX = window.PassportDelight;
  const I = D.i18n;
  // Model text (labels, statuses, warnings, checklist, errors, brief) in the page language; published values stay as published.
  const L = M.localText(I.t, I.num, I.digits);
  const $ = id => document.getElementById(id);
  // A published value or locator keeps its own left-to-right order inside right-to-left text.
  const ltr = text => `<bdi dir="ltr">${D.esc(text)}</bdi>`;
  // Plain text (a toast, an aria-label) keeps a Latin value in order inside Farsi text with left-to-right isolate marks.
  const iso = text => (I.dir === 'rtl' ? `⁦${text}⁩` : String(text));
  const rows = DATA.rows;
  const DEFAULT_ID = 'ZLH';
  const DEFAULT_IDS = M.DEFAULT_CHECKLIST.map(i => i.id);
  const EXAMPLE = Object.freeze({ mwh: 1000, mw: 1, short: 4 });
  const MAX_SHOWN = 8;
  const index = DX.index(rows, M.stationId);
  const toast = DX.toaster($('toast'));
  const label = r => `${r.station_name} (${M.stationId(r)})`;
  let row = M.byId(rows, DEFAULT_ID);
  let checklist = M.DEFAULT_CHECKLIST.map(i => ({ ...i, status: 'requested', note: '' }));
  let matches = [];              // stations matching the province and the search text, best first
  let active = -1;               // highlighted option in the results list
  let numbersFrom = 'example';   // 'example', 'custom', or the ID of the station whose published numbers were carried over
  let lastRemoved = null;        // { item, at } for Undo
  let opened = new Set();        // warnings opened for the current station
  let muted = false;             // true while printing: opening every warning for paper is not reading them
  let recent = [];
  const tips = [];               // definition and locator behind each field's tooltip button

  function fillStations() {
    const prov = $('province').value, query = $('search').value.trim();
    // Case, accents, ID, province and partial words are all forgiven; the best match comes first.
    const list = DX.search(prov ? index.filter(e => e.row.province === prov) : index, query);
    matches = list;
    // In right-to-left text a trailing left-to-right mark keeps the closing parenthesis after the ID.
    const mark = I.dir === 'rtl' ? '‎' : '';
    $('station').innerHTML = list.map(r => `<option value="${D.esc(M.stationId(r))}">${D.esc(r.station_name)} (${D.esc(M.stationId(r))})${mark}</option>`).join('') || `<option value="">${D.esc(I.t('mp.demo.noMatch'))}</option>`;
    if (list.some(r => r === row)) $('station').value = M.stationId(row);
    renderResults(query, prov);
  }

  function renderResults(query, prov) {
    $('results').innerHTML = matches.slice(0, MAX_SHOWN).map((r, i) => `<li role="option" id="opt-${i}" data-id="${D.esc(M.stationId(r))}" aria-selected="false"><span class="o-name">${D.esc(r.station_name)}</span><span class="o-id">${ltr(M.stationId(r))}</span><span class="o-prov">${D.esc(r.province)}</span></li>`).join('');
    setActive(-1);
    const none = Boolean(query) && matches.length === 0;
    let text = '';
    if (query) {
      if (none) text = I.t('mp.dx.nomatch.title', { q: query });
      else text = matches.length === 1 ? I.t('mp.dx.search.count.one') : I.t('mp.dx.search.count.many', { n: I.digits(matches.length) });
      if (matches.length > MAX_SHOWN) text += ` ${I.t('mp.dx.search.more', { shown: I.digits(MAX_SHOWN) })}`;
    }
    // With no match the panel below says it all; the live region still announces it, just not twice on screen.
    $('search-count').textContent = text;
    $('search-count').classList.toggle('visually-hidden', none);
    $('nomatch').hidden = !none;
    if (!none) return;
    const maybe = DX.suggest(index, query);
    $('nomatch').innerHTML = `<p><strong>${D.esc(I.t('mp.dx.nomatch.title', { q: query }))}</strong></p><p>${D.esc(I.t('mp.dx.nomatch.tip'))}${prov ? ` ${D.esc(I.t('mp.dx.nomatch.province'))}` : ''}</p>` +
      (maybe.length ? `<p>${D.esc(I.t('mp.dx.nomatch.did'))} ${maybe.map(r => `<button type="button" class="ghost chip" data-suggest="${D.esc(M.stationId(r))}">${D.esc(label(r))}, ${D.esc(r.province)}</button>`).join('')}</p>` : '') +
      `<p><button type="button" class="ghost small" data-clear-search>${D.esc(I.t('mp.dx.nomatch.clear'))}</button></p>`;
  }

  function setActive(i) {
    const items = [...$('results').children];
    active = items.length ? i : -1;
    items.forEach((el, k) => el.setAttribute('aria-selected', String(k === active)));
    if (active >= 0) {
      $('search').setAttribute('aria-activedescendant', items[active].id);
      if (items[active].scrollIntoView) items[active].scrollIntoView({ block: 'nearest' });
    } else {
      $('search').removeAttribute('aria-activedescendant');
    }
  }

  function setOpen(open) {
    const ok = open && $('results').children.length > 0;
    $('results').hidden = !ok;
    $('search').setAttribute('aria-expanded', String(ok));
    if (!ok) setActive(-1);
  }

  // The field name with a small button whose tooltip carries the definition and the source locator.
  function fieldCell(f) {
    const name = L.label(f);
    const k = tips.push({ definition: L.description(f), lineage: f.lineage }) - 1;
    return `<span class="f-label">${D.esc(name)}</span><button type="button" class="tip-btn" data-tip="${k}" aria-expanded="false" aria-label="${D.esc(I.t('mp.dx.tip.label', { field: name }))}"></button>`;
  }

  // The published value is the button's whole text, so what is shown, read out and copied is exactly the published string.
  function valueCell(f) {
    if (f.status === 'missing') return ltr('—');
    return `<bdi dir="ltr"><button type="button" class="vcopy" data-copy="${D.esc(f.value)}" title="${D.esc(I.t('mp.dx.copy.valueTip'))}" aria-label="${D.esc(I.t('mp.dx.copy.value', { value: iso(f.value), field: L.label(f) }))}">${D.esc(f.value)}</button></bdi>`;
  }

  function renderCard() {
    $('card-title').textContent = `${row.station_name} (${M.stationId(row)}), ${row.province}`;
    tips.length = 0;
    const head = `<thead><tr><th>${D.esc(L.phrase('colField'))}</th><th class="left">${D.esc(L.phrase('colValue'))}</th><th class="left">${D.esc(L.phrase('colUnit'))}</th><th class="left">${D.esc(L.phrase('colStatus'))}</th><th class="left">${D.esc(L.phrase('colLocator'))}</th></tr></thead>`;
    $('card').innerHTML = M.card(row, DATA.columns).map(g => `<h3 style="margin-top:14px">${D.esc(L.group(g))}</h3><div class="table-scroll"><table>${head}<tbody>` +
      g.fields.map(f => `<tr data-field="${f.name}"><td>${fieldCell(f)}<div class="field-desc">${D.esc(L.description(f))}</div></td><td class="value">${valueCell(f)}</td><td class="left"><bdi>${D.esc(L.unit(f))}</bdi></td><td class="left"><span class="status ${f.status}">${DX.icon(f.status)}${D.esc(L.status(f.status))}</span></td><td class="left note">${ltr(f.lineage)}</td></tr>`).join('') + '</tbody></table></div>').join('');
  }

  // Each warning is a short, strong headline you open for the full text. The first is open and says "read me first".
  function renderWarnings() {
    const list = M.warnings(row);
    opened = new Set(list.length ? [list[0].id] : []);
    $('warn-intro').textContent = I.t('mp.dx.warn.intro', { total: I.digits(list.length) });
    $('warnings').innerHTML = list.map((w, i) => `<li><details data-w="${w.id}"${i ? '' : ' open'}><summary><span>${D.esc(I.t(`mp.dx.warn.title.${w.id}`))}</span>${i ? '' : `<span class="cue">${D.esc(I.t('mp.dx.warn.cue'))}</span>`}</summary><p>${D.esc(L.warning(w))}</p></details></li>`).join('');
    updateWarnProgress();
  }

  // The acknowledgement only appears when it is true: every warning for this station has been opened.
  function updateWarnProgress() {
    const total = $('warnings').children.length;
    const done = total > 1 && opened.size >= total;
    $('warn-progress').textContent = done ? I.t('mp.dx.warn.done') : I.t('mp.dx.warn.progress', { n: I.digits(opened.size), total: I.digits(total) });
    $('warn-progress').classList.toggle('done', done);
  }

  function stationNumbers() {
    const mwh = Number(row.flex_need_2026_afname_mwh), mw = Number(row.deficit_1st_yr_km_afname_mw);
    return mwh > 0 && mw > 0 && mwh / mw <= 8760 ? { mwh, mw } : null;
  }

  // Says where the numbers in the three inputs came from, so illustrative numbers are never mistaken for a station's.
  function renderSource() {
    const from = numbersFrom === 'example' || numbersFrom === 'custom' ? null : M.byId(rows, numbersFrom);
    if (from) $('counter-src-text').innerHTML = I.t('mp.dx.src.station', { station: ltr(label(from)), mwh: ltr(from.flex_need_2026_afname_mwh), mw: ltr(from.deficit_1st_yr_km_afname_mw) });
    else if (numbersFrom === 'custom') $('counter-src-text').textContent = I.t('mp.dx.src.custom');
    else $('counter-src-text').textContent = I.t('mp.dx.src.example');
    $('counter-reset').hidden = ['mwh', 'mw', 'short'].every(id => Number($(id).value) === EXAMPLE[id]);
  }

  function renderCounter() {
    const c = M.counterexample({ annualMwh: $('mwh').value, peakMw: $('mw').value, shortHours: $('short').value });
    const usable = stationNumbers();
    $('use-station').disabled = !usable;
    $('use-station-why').hidden = Boolean(usable);
    renderSource();
    $('counter-note').classList.toggle('is-error', Boolean(c.error));
    if (c.error) {
      $('counter-note').innerHTML = `<strong>${D.esc(I.t('mp.dx.counter.errorLead'))}</strong> ${D.esc(L.error(c))}`;
      $('counter-table').innerHTML = '';
      $('counter-chart').innerHTML = '';
      return null;
    }
    const W = 760, H = 150, Lm = 130, R = 14;
    const x = h => Lm + (W - Lm - R) * h / 8760;
    let s = `<title>${D.esc(I.t('mp.demo.chartTitle'))}</title>`;
    for (let i = 0; i < 12; i++) s += `<text x="${x(i * 730) + 4}" y="${H - 6}" text-anchor="${I.anchor('start')}">${D.esc(I.t(`mp.chart.month.${i + 1}`))}</text><line x1="${x(i * 730)}" x2="${x(i * 730)}" y1="10" y2="${H - 20}" stroke="var(--line)"/>`;
    const n = Math.max(1, Math.round(c.short.events));
    const gap = 8760 / n;
    for (let i = 0; i < n; i++) s += `<rect x="${x(i * gap)}" y="22" width="${Math.max(0.8, x(i * gap + c.short.hours) - x(i * gap))}" height="34" fill="var(--c1)"/>`;
    s += `<rect x="${x(0)}" y="78" width="${x(c.long.hours) - x(0)}" height="34" fill="var(--c4)"/>`;
    s += `<text x="${Lm - 8}" y="44" text-anchor="${I.anchor('end')}">${D.esc(I.t('mp.chart.events', { events: I.num(c.short.events, 0), hours: I.num(c.short.hours, 2) }))}</text>`;
    s += `<text x="${Lm - 8}" y="100" text-anchor="${I.anchor('end')}">${D.esc(I.t('mp.chart.events', { events: I.num(1, 0), hours: I.num(c.long.hours, 0) }))}</text>`;
    $('counter-chart').setAttribute('viewBox', `0 0 ${W} ${H}`);
    $('counter-chart').innerHTML = s;
    const cells = values => values.map(v => `<td>${D.esc(v)}</td>`).join('');
    $('counter-table').innerHTML = `<thead><tr>${['pattern', 'events', 'hoursEach', 'power', 'energy', 'storage'].map(k => `<th>${D.esc(I.t(`mp.demo.ct.${k}`))}</th>`).join('')}</tr></thead><tbody>
      <tr><td><span class="swatch" style="background:var(--c1)"></span>${D.esc(I.t('mp.demo.ct.manyShort'))}</td>${cells([I.num(c.short.events, 1), I.num(c.short.hours, 2), `${I.num(c.peakMw, 2)} MW`, `${I.num(c.short.totalMwh, 0)} MWh`, `${I.num(c.short.perEventMwh, 1)} MWh`])}</tr>
      <tr><td><span class="swatch" style="background:var(--c4)"></span>${D.esc(I.t('mp.demo.ct.oneLong'))}</td>${cells([I.num(1, 0), I.num(c.long.hours, 1), `${I.num(c.peakMw, 2)} MW`, `${I.num(c.long.totalMwh, 0)} MWh`, `${I.num(c.long.perEventMwh, 0)} MWh`])}</tr></tbody>`;
    $('counter-note').textContent = I.t('mp.demo.counterResult', { mwh: I.num(c.annualMwh, 0), mw: I.num(c.peakMw, 2), short: I.num(c.short.perEventMwh, 1), long: I.num(c.long.perEventMwh, 0) });
    return c;
  }

  function renderChecklist() {
    $('checklist').innerHTML = `<thead><tr><th class="left">${D.esc(I.t('mp.demo.cl.info'))}</th><th class="left">${D.esc(I.t('mp.demo.owner'))}</th><th class="left">${D.esc(L.phrase('colStatus'))}</th><th class="left">${D.esc(I.t('mp.demo.cl.note'))}</th><th></th></tr></thead><tbody>` +
      (checklist.length ? checklist : [null]).map((raw, i) => {
        if (!raw) return `<tr><td class="left empty" colspan="5">${D.esc(I.t('mp.dx.cl.empty'))}</td></tr>`;
        const item = L.item(raw);
        return `<tr><td class="left">${D.esc(item.text)}</td><td class="left">${D.esc(item.owner)}</td>
        <td class="left"><select data-i="${i}" data-k="status" aria-label="${D.esc(I.t('mp.demo.cl.statusOf', { item: item.text }))}">${Object.keys(M.STATUSES).map(k => `<option value="${k}"${raw.status === k ? ' selected' : ''}>${D.esc(L.state(k))}</option>`).join('')}</select><span class="print-only"></span></td>
        <td class="left"><input type="text" data-i="${i}" data-k="note" value="${D.esc(raw.note || '')}" aria-label="${D.esc(I.t('mp.demo.cl.noteFor', { item: item.text }))}"><span class="print-only"></span></td>
        <td><button class="ghost" type="button" data-remove="${i}" aria-label="${D.esc(I.t('mp.demo.cl.removeItem', { item: item.text }))}">${D.esc(I.t('mp.demo.cl.remove'))}</button></td></tr>`;
      }).join('') + '</tbody>';
  }

  // A segmented bar (solid = in hand, hatched = requested, dotted = not needed) and plain counts. It counts the marks you made,
  // never data: the calm line appears only when no item is still marked as requested.
  function renderProgress() {
    const n = { requested: 0, 'in-hand': 0, 'not-needed': 0 };
    checklist.forEach(i => { n[M.STATUSES[i.status] ? i.status : 'requested'] += 1; });
    const total = checklist.length;
    const share = k => (total ? `${(100 * n[k]) / total}%` : '0%');
    $('pb-hand').style.width = share('in-hand');
    $('pb-req').style.width = share('requested');
    $('pb-none').style.width = share('not-needed');
    $('k-hand').textContent = I.t('mp.dx.progress.hand', { n: I.digits(n['in-hand']), total: I.digits(total) });
    $('k-req').textContent = I.t('mp.dx.progress.requested', { n: I.digits(n.requested) });
    $('k-none').textContent = I.t('mp.dx.progress.notNeeded', { n: I.digits(n['not-needed']) });
    $('cl-keys').hidden = total === 0;
    $('cl-done').textContent = total > 0 && n.requested === 0 ? I.t('mp.dx.progress.done') : '';
  }

  // Recently viewed stations and the last station live in this browser only (storage failures are tolerated by DX.store).
  function loadRecent() {
    try {
      const list = JSON.parse(DX.store.get('mp-recent') || '[]');
      return Array.isArray(list) ? list.filter(id => typeof id === 'string' && M.byId(rows, id)).slice(0, 6) : [];
    } catch (error) {
      return [];
    }
  }

  function remember(id) {
    recent = DX.rememberRecent(recent, id);
    DX.store.set('mp-recent', JSON.stringify(recent));
    DX.store.set('mp-last', id);
  }

  function renderRecent() {
    const shown = recent.filter(id => id !== M.stationId(row)).slice(0, 5);
    $('recent').hidden = shown.length === 0;
    $('recent-list').innerHTML = shown.map(id => `<button type="button" class="ghost chip" data-recent="${D.esc(id)}">${D.esc(label(M.byId(rows, id)))}</button>`).join('');
  }

  // The address always carries the station and the checklist marks (never the notes), so the page can be bookmarked or shared as it is.
  function writeHash() {
    try {
      history.replaceState(null, '', `#${DX.encodeShare({ id: M.stationId(row), checklist, defaultIds: DEFAULT_IDS })}`);
    } catch (error) { /* some embeds forbid changing the address: the page still works */ }
  }

  // Restores the station and the marks from a shared link; anything that does not fit the table is ignored and said so.
  function applyHash() {
    const got = DX.decodeShare(location.hash, { ids: DEFAULT_IDS, stations: rows.map(M.stationId) });
    if (!got) return false;
    if (got.checklist) {
      let n = 0;
      checklist = got.checklist.map(i => (i.custom
        ? { id: `custom-shared-${n++}`, text: i.text, owner: i.owner || I.t('mp.demo.ownerTbc'), status: i.status, note: '' }
        : { ...M.DEFAULT_CHECKLIST.find(d => d.id === i.id), status: i.status, note: '' }));
    }
    if (got.station) row = M.byId(rows, got.station);
    $('view-note').textContent = got.bad ? I.t('mp.dx.sharedBad') : I.t('mp.dx.sharedOpen', { station: iso(label(row)) });
    return Boolean(got.station);
  }

  function syncView() {
    $('sticky-title').textContent = `${row.station_name} (${M.stationId(row)}), ${row.province}`;
    $('print-line').textContent = I.t('mp.dx.print.line', { date: I.digits(new Date().toISOString().slice(0, 10)) });
    renderRecent();
    writeHash();
  }

  // JSON keeps English keys, codes and the published values; the Markdown follows the page language.
  function currentBrief() {
    return M.brief({ row, columns: DATA.columns, checklist, notes: $('notes').value, source: DATA.source, text: L });
  }

  function renderChecks(counter) {
    const shown = [...document.querySelectorAll('#card tr[data-field]')];
    const exact = shown.every(tr => {
      const v = row[tr.dataset.field];
      return tr.querySelector('td.value').textContent === (M.classify(v) === 'missing' ? '—' : v);
    });
    const statuses = shown.map(tr => tr.querySelector('.status').className.split(' ')[1]);
    const count = s => I.digits(statuses.filter(x => x === s).length);
    const b = currentBrief().json;
    const items = [
      [exact && shown.length === M.GROUPS.reduce((a, g) => a + g.fields.length, 0), I.t('mp.demo.check.exact', { n: I.digits(shown.length) })],
      [statuses.every(s => ['value', 'zero', 'none', 'missing'].includes(s)), I.t('mp.demo.check.kinds', { zeros: count('zero'), none: count('none'), missing: count('missing') })],
      [b.evidence_requested.length + b.evidence_in_hand.length + b.not_needed.length === checklist.length, I.t('mp.demo.check.apart', { requested: I.digits(b.evidence_requested.length), inHand: I.digits(b.evidence_in_hand.length) })],
      [!counter || Math.abs(counter.short.totalMwh - counter.long.totalMwh) < 1e-6, I.t('mp.demo.check.equal')],
      [b.source.sha256 === DATA.source.sha256 && b.station_id === M.stationId(row), I.t('mp.demo.check.hash')],
    ];
    $('checks').innerHTML = items.map(([ok, text]) => `<li class="${ok ? 'pass' : 'fail'}">${D.esc(text)}</li>`).join('');
  }

  function render() {
    renderCard();
    renderWarnings();
    const counter = renderCounter();
    renderChecklist();
    renderProgress();
    renderChecks(counter);
    syncView();
  }

  // how = 'user' for a choice the reader made (remembered, listed as recent) or 'auto' for the best match shown while typing.
  function select(id, how = 'user') {
    const found = M.byId(rows, id);
    if (!found) return;
    row = found;
    if (how === 'user') {
      remember(id);
      $('view-note').textContent = '';
    }
    render();
  }

  // Quick picks, recent stations and suggestions clear the filters so the chosen station is always in the list.
  function pick(id) {
    $('province').value = '';
    $('search').value = '';
    fillStations();
    setOpen(false);
    $('station').value = id;
    select(id);
  }

  // A choice from the results list keeps the province filter and empties the search.
  function choose(id) {
    $('search').value = '';
    fillStations();
    setOpen(false);
    $('station').value = id;
    select(id);
    $('search-count').textContent = I.t('mp.dx.search.opened', { station: iso(label(M.byId(rows, id))) });
  }

  $('province').innerHTML += [...new Set(rows.map(r => r.province))].map(p => `<option>${D.esc(p)}</option>`).join('');
  // The card follows the best match while you type, as before; the results list is for choosing another one.
  const follow = () => { if (matches.length && !matches.includes(row)) select(M.stationId(matches[0]), 'auto'); };
  $('province').addEventListener('input', () => { fillStations(); follow(); });
  $('search').addEventListener('input', () => {
    fillStations();
    setOpen(Boolean($('search').value.trim()));
    follow();
  });
  $('search').addEventListener('keydown', e => {
    const isOpen = !$('results').hidden;
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      if (!isOpen) setOpen(true);
      const n = $('results').children.length;
      if (n) setActive(e.key === 'ArrowDown' ? (active + 1) % n : (active <= 0 ? n - 1 : active - 1));
    } else if (e.key === 'Enter' && isOpen && $('results').children.length) {
      e.preventDefault();
      choose($('results').children[Math.max(active, 0)].dataset.id);
    } else if (e.key === 'Escape') {
      if (isOpen) {
        e.preventDefault();
        setOpen(false);
      } else if ($('search').value) {
        $('search').value = '';
        fillStations();
      }
    }
  });
  $('search').addEventListener('focus', () => { if ($('search').value.trim()) setOpen(true); });
  $('search').addEventListener('blur', () => setTimeout(() => setOpen(false), 120));
  $('results').addEventListener('mousedown', e => e.preventDefault());
  $('results').addEventListener('click', e => {
    const option = e.target.closest('[role=option]');
    if (option) choose(option.dataset.id);
  });
  $('nomatch').addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.suggest) {
      pick(b.dataset.suggest);
      $('station').focus({ preventScroll: true });
    } else {
      $('search').value = '';
      fillStations();
      $('search').focus();
    }
  });
  $('recent').addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.recent) {
      pick(b.dataset.recent);
      $('station').focus({ preventScroll: true });
    } else {
      recent = [];
      DX.store.set('mp-recent', '[]');
      renderRecent();
      $('search').focus();
    }
  });
  $('station').addEventListener('input', () => select($('station').value));
  // "/" jumps to the search from anywhere outside a field.
  document.addEventListener('keydown', e => {
    if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.target.closest && e.target.closest('input, select, textarea, [contenteditable]')) return;
    e.preventDefault();
    $('search').focus();
    $('search').select();
  });
  document.querySelectorAll('[data-pick]').forEach(b => b.addEventListener('click', () => pick(b.dataset.pick)));
  $('show-desc').addEventListener('input', () => $('card').classList.toggle('show-desc', $('show-desc').checked));
  ['mwh', 'mw', 'short'].forEach(id => $(id).addEventListener('input', () => {
    if (id !== 'short') numbersFrom = Number($('mwh').value) === EXAMPLE.mwh && Number($('mw').value) === EXAMPLE.mw ? 'example' : 'custom';
    renderChecks(renderCounter());
  }));
  $('use-station').addEventListener('click', () => {
    const s = stationNumbers();
    if (!s) return;
    $('mwh').value = s.mwh;
    $('mw').value = s.mw;
    numbersFrom = M.stationId(row);
    renderChecks(renderCounter());
  });
  $('counter-reset').addEventListener('click', () => {
    $('mwh').value = EXAMPLE.mwh;
    $('mw').value = EXAMPLE.mw;
    $('short').value = EXAMPLE.short;
    ['mwh', 'mw', 'short'].forEach(id => $(id).dispatchEvent(new Event('input', { bubbles: true })));
    $('mwh').focus();
  });
  $('checklist').addEventListener('input', e => {
    const el = e.target.closest('[data-i]');
    if (!el) return;
    checklist[Number(el.dataset.i)][el.dataset.k] = el.value;
    renderProgress();
    renderChecks(renderCounter());
    writeHash();
  });
  const refreshChecklist = () => {
    renderChecklist();
    renderProgress();
    renderChecks(renderCounter());
    writeHash();
  };
  const say = html => { $('cl-status').innerHTML = html; };
  // Removing is forgiving: the status line offers Undo until the next change, and keyboard focus moves to the next row.
  $('checklist').addEventListener('click', e => {
    const b = e.target.closest('[data-remove]');
    if (!b) return;
    const at = Number(b.dataset.remove);
    const [item] = checklist.splice(at, 1);
    lastRemoved = { item, at };
    refreshChecklist();
    say(`${D.esc(I.t('mp.dx.cl.removed', { item: L.item(item).text }))}<button type="button" class="ghost small" data-undo>${D.esc(I.t('mp.dx.cl.undo'))}</button>`);
    const next = $('checklist').querySelector(`[data-remove="${Math.min(at, checklist.length - 1)}"]`);
    (next || $('new-item')).focus();
  });
  $('cl-status').addEventListener('click', e => {
    if (!e.target.closest('[data-undo]') || !lastRemoved) return;
    const { item, at } = lastRemoved;
    lastRemoved = null;
    checklist.splice(Math.min(at, checklist.length), 0, item);
    refreshChecklist();
    say(D.esc(I.t('mp.dx.cl.restored', { item: L.item(item).text })));
    const back = $('checklist').querySelector(`select[data-i="${Math.min(at, checklist.length - 1)}"]`);
    if (back) back.focus();
  });
  function addItem() {
    const text = $('new-item').value.trim();
    if (!text) {
      say(D.esc(I.t('mp.dx.cl.needText')));
      $('new-item').focus();
      return;
    }
    checklist.push({ id: `custom-${Date.now()}`, text, owner: $('new-owner').value.trim() || I.t('mp.demo.ownerTbc'), status: 'requested', note: '' });
    $('new-item').value = '';
    $('new-owner').value = '';
    lastRemoved = null;
    refreshChecklist();
    say(D.esc(I.t('mp.dx.cl.added', { item: text })));
    $('new-item').focus();
  }
  $('add-item').addEventListener('click', addItem);
  ['new-item', 'new-owner'].forEach(id => $(id).addEventListener('keydown', e => {
    if (e.key !== 'Enter') return;
    e.preventDefault();
    addItem();
  }));
  $('export-md').addEventListener('click', () => D.download(`passport-${M.stationId(row)}.md`, currentBrief().markdown, 'text/markdown'));
  $('export-json').addEventListener('click', () => D.download(`passport-${M.stationId(row)}.json`, JSON.stringify(currentBrief().json, null, 2), 'application/json'));
  // Copy a published value exactly as published, the whole brief, or a link to this view; each says so briefly.
  $('card').addEventListener('click', async e => {
    const button = e.target.closest('.vcopy');
    if (!button) return;
    const ok = await DX.copyText(button.dataset.copy);
    toast(ok ? I.t('mp.dx.copied.value', { value: iso(button.dataset.copy) }) : I.t('mp.dx.copy.failed'));
    if (!ok) return;
    button.classList.add('copied');
    setTimeout(() => button.classList.remove('copied'), 1400);
  });
  $('copy-brief').addEventListener('click', async () => toast(await DX.copyText(currentBrief().markdown) ? I.t('mp.dx.copied.brief') : I.t('mp.dx.copy.failed')));
  $('copy-link').addEventListener('click', async () => {
    writeHash();
    toast(await DX.copyText(location.href) ? I.t('mp.dx.copied.link') : I.t('mp.dx.copy.failed'));
  });
  $('print').addEventListener('click', () => window.print());

  // Field tooltips: definition and source locator, on hover, focus or tap.
  DX.tooltips($('card'), $('tip'), (button, tip) => {
    const t = tips[Number(button.dataset.tip)];
    tip.innerHTML = `<p>${D.esc(t.definition)}</p><p><strong>${D.esc(I.t('mp.dx.tip.source'))}</strong> ${ltr(t.lineage)}</p>`;
  });

  // Only warnings the reader opens count; opening them all for paper (see below) does not.
  $('warnings').addEventListener('toggle', e => {
    const details = e.target;
    if (muted || !details.open || !details.dataset.w) return;
    opened.add(details.dataset.w);
    updateWarnProgress();
  }, true);

  // On paper everything is open and written out: warnings unfolded, selections and notes as plain text.
  window.addEventListener('beforeprint', () => {
    muted = true;
    document.querySelectorAll('#warnings details').forEach(d => { d.dataset.was = d.open ? '1' : ''; d.open = true; });
    document.querySelectorAll('#checklist select').forEach(s => { s.nextElementSibling.textContent = s.selectedOptions[0] ? s.selectedOptions[0].textContent : ''; });
    document.querySelectorAll('#checklist input[type=text]').forEach(inp => { inp.nextElementSibling.textContent = inp.value; });
    const notes = $('notes').value.trim();
    $('notes-print').textContent = notes;
    $('notes-block').classList.toggle('no-print', !notes);
  });
  window.addEventListener('afterprint', () => {
    document.querySelectorAll('#warnings details').forEach(d => { d.open = d.dataset.was === '1'; });
    setTimeout(() => { muted = false; }, 300);
  });

  // A slim bar with the station name appears once the picker has scrolled away; it doubles as a way back to the top.
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => $('sticky').classList.toggle('on', !entry.isIntersecting && entry.boundingClientRect.bottom <= 0)).observe($('h-pick').parentElement);
  }
  $('sticky-change').addEventListener('click', () => {
    const calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    $('h-pick').scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'start' });
    $('search').focus({ preventScroll: true });
  });

  // A pasted or edited share link in this same tab restores its station and marks.
  window.addEventListener('hashchange', () => {
    if (!applyHash()) return;
    $('province').value = '';
    $('search').value = '';
    remember(M.stationId(row));
    fillStations();
    render();
  });

  // Source names, dates, file names and the hash are shown as published; only the sentences around them are translated.
  const src = DATA.source;
  $('sources').innerHTML = `<p>${I.t('mp.demo.src.data', { title: D.esc(src.title), source: D.esc(src.primary_source), date: D.esc(src.reference_date), file: D.esc(src.file), hash: D.esc(src.sha256.slice(0, 16)), definitions: D.esc(src.definitions_file) })}</p>
    <p>${I.t('mp.demo.src.authored')}</p>
    <p>${I.t('mp.demo.src.status')}</p>`;
  // Start from a shared link, else from the station you left off at last time (said out loud), else from the example.
  recent = loadRecent();
  const last = DX.store.get('mp-last');
  if (!applyHash() && last && last !== DEFAULT_ID && M.byId(rows, last)) {
    row = M.byId(rows, last);
    if (!$('view-note').textContent) $('view-note').textContent = I.t('mp.dx.welcomeBack', { station: iso(label(row)) });
  }
  remember(M.stationId(row));
  fillStations();
  render();
  window.PassportDemo ={ get row() { return row; }, get checklist() { return checklist; }, currentBrief, pick };
})();
