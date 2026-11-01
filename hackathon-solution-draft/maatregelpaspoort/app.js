(function () {
  'use strict';
  window.Draft.i18n.start();
  const M = window.PassportModel, D = window.Draft, DATA = window.PASSPORT_DATA;
  const I = D.i18n;
  // Model text (labels, statuses, warnings, checklist, errors, brief) in the page language; published values stay as published.
  const L = M.localText(I.t, I.num, I.digits);
  const $ = id => document.getElementById(id);
  // A published value or locator keeps its own left-to-right order inside right-to-left text.
  const ltr = text => `<bdi dir="ltr">${D.esc(text)}</bdi>`;
  const rows = DATA.rows;
  let row = M.byId(rows, 'ZLH');
  let checklist = M.DEFAULT_CHECKLIST.map(i => ({ ...i, status: 'requested', note: '' }));

  function fillStations() {
    const prov = $('province').value, q = $('search').value.trim().toLowerCase();
    const list = rows.filter(r => (!prov || r.province === prov) && (!q || `${r.station_name} ${M.stationId(r)}`.toLowerCase().includes(q)));
    // In right-to-left text a trailing left-to-right mark keeps the closing parenthesis after the ID.
    const mark = I.dir === 'rtl' ? '‎' : '';
    $('station').innerHTML = list.map(r => `<option value="${D.esc(M.stationId(r))}">${D.esc(r.station_name)} (${D.esc(M.stationId(r))})${mark}</option>`).join('') || `<option value="">${D.esc(I.t('mp.demo.noMatch'))}</option>`;
    if (list.some(r => r === row)) $('station').value = M.stationId(row);
  }

  function renderCard() {
    $('card-title').textContent = `${row.station_name} (${M.stationId(row)}), ${row.province}`;
    const head = `<thead><tr><th>${D.esc(L.phrase('colField'))}</th><th class="left">${D.esc(L.phrase('colValue'))}</th><th class="left">${D.esc(L.phrase('colUnit'))}</th><th class="left">${D.esc(L.phrase('colStatus'))}</th><th class="left">${D.esc(L.phrase('colLocator'))}</th></tr></thead>`;
    $('card').innerHTML = M.card(row, DATA.columns).map(g => `<h3 style="margin-top:14px">${D.esc(L.group(g))}</h3><div class="table-scroll"><table>${head}<tbody>` +
      g.fields.map(f => `<tr data-field="${f.name}"><td>${D.esc(L.label(f))}<div class="field-desc">${D.esc(L.description(f))}</div></td><td class="value">${ltr(f.status === 'missing' ? '—' : f.value)}</td><td class="left"><bdi>${D.esc(L.unit(f))}</bdi></td><td class="left"><span class="status ${f.status}">${D.esc(L.status(f.status))}</span></td><td class="left note">${ltr(f.lineage)}</td></tr>`).join('') + '</tbody></table></div>').join('');
  }

  function renderWarnings() {
    $('warnings').innerHTML = M.warnings(row).map(w => `<li>${D.esc(L.warning(w))}</li>`).join('');
  }

  function stationNumbers() {
    const mwh = Number(row.flex_need_2026_afname_mwh), mw = Number(row.deficit_1st_yr_km_afname_mw);
    return mwh > 0 && mw > 0 && mwh / mw <= 8760 ? { mwh, mw } : null;
  }

  function renderCounter() {
    const c = M.counterexample({ annualMwh: $('mwh').value, peakMw: $('mw').value, shortHours: $('short').value });
    $('use-station').disabled = !stationNumbers();
    if (c.error) {
      $('counter-note').textContent = L.error(c);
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
      checklist.map((raw, i) => {
        const item = L.item(raw);
        return `<tr><td class="left">${D.esc(item.text)}</td><td class="left">${D.esc(item.owner)}</td>
        <td class="left"><select data-i="${i}" data-k="status" aria-label="${D.esc(I.t('mp.demo.cl.statusOf', { item: item.text }))}">${Object.keys(M.STATUSES).map(k => `<option value="${k}"${raw.status === k ? ' selected' : ''}>${D.esc(L.state(k))}</option>`).join('')}</select></td>
        <td class="left"><input type="text" data-i="${i}" data-k="note" value="${D.esc(raw.note || '')}" aria-label="${D.esc(I.t('mp.demo.cl.noteFor', { item: item.text }))}"></td>
        <td><button class="ghost" type="button" data-remove="${i}" aria-label="${D.esc(I.t('mp.demo.cl.removeItem', { item: item.text }))}">${D.esc(I.t('mp.demo.cl.remove'))}</button></td></tr>`;
      }).join('') + '</tbody>';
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
    renderChecks(counter);
  }

  function select(id) {
    const found = M.byId(rows, id);
    if (!found) return;
    row = found;
    render();
  }

  // Quick picks clear the filters so the chosen station is always in the list.
  function pick(id) {
    $('province').value = '';
    $('search').value = '';
    fillStations();
    $('station').value = id;
    select(id);
  }

  $('province').innerHTML += [...new Set(rows.map(r => r.province))].map(p => `<option>${D.esc(p)}</option>`).join('');
  ['province', 'search'].forEach(id => $(id).addEventListener('input', () => {
    fillStations();
    const ids = [...$('station').options].map(o => o.value).filter(Boolean);
    if (ids.length && !ids.includes(M.stationId(row))) select(ids[0]);
  }));
  $('station').addEventListener('input', () => select($('station').value));
  document.querySelectorAll('[data-pick]').forEach(b => b.addEventListener('click', () => pick(b.dataset.pick)));
  $('show-desc').addEventListener('input', () => $('card').classList.toggle('show-desc', $('show-desc').checked));
  ['mwh', 'mw', 'short'].forEach(id => $(id).addEventListener('input', () => renderChecks(renderCounter())));
  $('use-station').addEventListener('click', () => {
    const s = stationNumbers();
    if (!s) return;
    $('mwh').value = s.mwh;
    $('mw').value = s.mw;
    renderChecks(renderCounter());
  });
  $('checklist').addEventListener('input', e => {
    const el = e.target.closest('[data-i]');
    if (!el) return;
    checklist[Number(el.dataset.i)][el.dataset.k] = el.value;
    renderChecks(renderCounter());
  });
  $('checklist').addEventListener('click', e => {
    const b = e.target.closest('[data-remove]');
    if (!b) return;
    checklist.splice(Number(b.dataset.remove), 1);
    renderChecklist();
    renderChecks(renderCounter());
  });
  $('add-item').addEventListener('click', () => {
    const text = $('new-item').value.trim();
    if (!text) return;
    checklist.push({ id: `custom-${Date.now()}`, text, owner: $('new-owner').value.trim() || I.t('mp.demo.ownerTbc'), status: 'requested', note: '' });
    $('new-item').value = '';
    $('new-owner').value = '';
    renderChecklist();
    renderChecks(renderCounter());
  });
  $('export-md').addEventListener('click', () => D.download(`passport-${M.stationId(row)}.md`, currentBrief().markdown, 'text/markdown'));
  $('export-json').addEventListener('click', () => D.download(`passport-${M.stationId(row)}.json`, JSON.stringify(currentBrief().json, null, 2), 'application/json'));
  // Source names, dates, file names and the hash are shown as published; only the sentences around them are translated.
  const src = DATA.source;
  $('sources').innerHTML = `<p>${I.t('mp.demo.src.data', { title: D.esc(src.title), source: D.esc(src.primary_source), date: D.esc(src.reference_date), file: D.esc(src.file), hash: D.esc(src.sha256.slice(0, 16)), definitions: D.esc(src.definitions_file) })}</p>
    <p>${I.t('mp.demo.src.authored')}</p>
    <p>${I.t('mp.demo.src.status')}</p>`;
  fillStations();
  render();
  window.PassportDemo = { get row() { return row; }, get checklist() { return checklist; }, currentBrief, pick };
})();
