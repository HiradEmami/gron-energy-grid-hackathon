/* Fills the MaatregelPaspoort slides from the same model and data as the demo. */
(function () {
  'use strict';
  window.Draft.i18n.start();
  const M = window.PassportModel, D = window.Draft, DATA = window.PASSPORT_DATA, DX = window.PassportDelight;
  const I = D.i18n;
  const L = M.localText(I.t, I.num, I.digits);
  const $ = id => document.getElementById(id);

  $('s2-records').textContent = I.digits(DATA.rows.length);
  $('s2-2026').textContent = I.digits(DATA.rows.filter(r => r.first_year_km_afname === '2026').length);

  // Values in the table are shown exactly as published, in every language.
  const zlh = M.byId(DATA.rows, 'ZLH');
  const fields = Object.fromEntries(M.card(zlh, DATA.columns).flatMap(g => g.fields).map(f => [f.name, f]));
  const show = ['first_year_km_afname', 'deficit_1st_yr_km_afname_mw', 'deficit_2035_km_afname_mw', 'first_year_km_opwek', 'enexis_scarcity_afname', 'tennet_scarcity_afname', 'flex_need_2026_afname_mwh', 'flex_need_2035_afname_mwh', 'joint_ibn_year'];
  $('s4-table').innerHTML = `<thead><tr><th>${D.esc(L.phrase('colField'))}</th><th class="left">${D.esc(I.t('mp.deck.s4.colValue'))}</th><th class="left">${D.esc(L.phrase('colUnit'))}</th><th class="left">${D.esc(L.phrase('colStatus'))}</th></tr></thead><tbody>` +
    show.map(n => fields[n]).map(f => `<tr><td>${D.esc(L.label(f))}</td><td class="left"><strong dir="ltr">${D.esc(f.value)}</strong></td><td class="left"><bdi>${D.esc(L.unit(f))}</bdi></td><td class="left"><span class="status ${f.status}">${DX.icon(f.status)}${D.esc(L.status(f.status))}</span></td></tr>`).join('') + '</tbody>';

  // The division itself is a computation, so its numbers follow the page language.
  const hours = M.equivalentHours(zlh);
  const mw = zlh.deficit_1st_yr_km_afname_mw;
  // The equation builds up one step at a time each time the slide is shown (delight.css). Splitting at ÷ and = keeps each language's own wording.
  const equation = I.t('mp.deck.s5.ratioTitle', { mwh: I.num(Number(zlh.flex_need_2026_afname_mwh), 0), mw: I.num(Number(mw), (mw.split('.')[1] || '').length), hours: I.num(hours) });
  $('s5-title').replaceChildren(...equation.split(/(?=\s[÷=]\s)/).map((part, k) => {
    const step = Object.assign(document.createElement('span'), { className: 'eq-step', textContent: part });
    step.style.setProperty('--k', k);
    return step;
  }));
  $('s5-text').textContent = I.t('mp.deck.s5.ratioText', { hours: I.num(hours, 0) });

  const c = M.counterexample({ annualMwh: 1000, peakMw: 1, shortHours: 4 });
  const W = 1000, H = 214, Lm = 170, R = 16, x = h => Lm + (W - Lm - R) * h / 8760;
  let s = '';
  for (let i = 0; i < 12; i++) s += `<line x1="${x(i * 730)}" x2="${x(i * 730)}" y1="10" y2="${H - 26}" stroke="var(--line)"/><text x="${x(i * 730) + 5}" y="${H - 6}" text-anchor="${I.anchor('start')}">${D.esc(I.t(`mp.chart.month.${i + 1}`))}</text>`;
  const gap = 8760 / c.short.events;
  // The short events are grouped by month so the year can sweep in from January (delight.css); the picture itself is unchanged.
  const months = Array.from({ length: 12 }, () => '');
  for (let i = 0; i < c.short.events; i++) months[Math.min(11, Math.floor(i * gap / 730))] += `<rect x="${x(i * gap)}" y="22" width="${Math.max(1, x(i * gap + c.short.hours) - x(i * gap))}" height="50" fill="var(--c1)"/>`;
  s += months.map(rects => `<g class="mo">${rects}</g>`).join('');
  s += `<rect class="long" x="${x(0)}" y="108" width="${x(c.long.hours) - x(0)}" height="50" fill="var(--c4)"/>`;
  s += `<text x="${Lm - 10}" y="52" text-anchor="${I.anchor('end')}">${D.esc(I.t('mp.chart.events', { events: I.num(c.short.events, 0), hours: I.num(c.short.hours, 0) }))}</text>`;
  s += `<text x="${Lm - 10}" y="138" text-anchor="${I.anchor('end')}">${D.esc(I.t('mp.chart.events', { events: I.num(1, 0), hours: I.num(c.long.hours, 0) }))}</text>`;
  // The numbers the slide is about, printed on the chart: energy per event in each pattern.
  s += `<text class="dx-label" x="${x(0)}" y="97" text-anchor="${I.anchor('start')}">${D.esc(I.t('mp.chart.perEvent', { mwh: I.num(c.short.perEventMwh, 0) }))}</text>`;
  s += `<text class="dx-label" x="${x(c.long.hours) + 14}" y="138" text-anchor="${I.anchor('start')}">${D.esc(I.t('mp.chart.perEvent', { mwh: I.num(c.long.perEventMwh, 0) }))}</text>`;
  $('s6-chart').setAttribute('viewBox', `0 0 ${W} ${H}`);
  $('s6-chart').innerHTML = s;
  $('s6-chart').querySelectorAll('.mo').forEach((g, m) => g.style.setProperty('--m', m));
  $('s6-text').textContent = I.t('mp.deck.s6.text', { mwh: I.num(c.annualMwh, 0), mw: I.num(c.peakMw, 0), short: I.num(c.short.perEventMwh, 0), long: I.num(c.long.perEventMwh, 0) });

  $('s8-items').innerHTML = M.DEFAULT_CHECKLIST.map(L.item).map(i => `<li>${D.esc(i.text)} <span class="note">(${D.esc(i.owner)})</span></li>`).join('');

  const allExact = DATA.rows.every(row => M.card(row, DATA.columns).every(g => g.fields.every(f => f.value === row[f.name])));
  const b = M.brief({ row: zlh, columns: DATA.columns, checklist: M.DEFAULT_CHECKLIST.map((i, k) => ({ ...i, status: k ? 'requested' : 'in-hand' })), source: DATA.source }).json;
  const checks = [
    [allExact, I.t('mp.deck.s9.c1', { n: I.digits(DATA.rows.length) })],
    [['', 'n.v.t.', '0', '17.5'].map(M.classify).join() === 'missing,none,zero,value', I.t('mp.deck.s9.c2')],
    [b.evidence_in_hand.length === 1 && b.evidence_requested.length === M.DEFAULT_CHECKLIST.length - 1, I.t('mp.deck.s9.c3')],
    [c.short.totalMwh === c.long.totalMwh, I.t('mp.deck.s9.c4')],
    [b.source.sha256 === DATA.source.sha256, I.t('mp.deck.s9.c5')],
  ];
  $('s9-checks').innerHTML = checks.map(([ok, text]) => `<li class="${ok ? 'pass' : 'fail'}">${D.esc(text)}</li>`).join('');

  // Source names and dates stay as published; only the sentences around them are translated.
  const src = DATA.source;
  $('s12-sources').innerHTML = [
    I.t('mp.deck.s12.src1', { title: src.title }),
    I.t('mp.deck.s12.src2', { source: src.primary_source, date: src.reference_date }),
    I.t('mp.deck.s12.src3'),
    I.t('mp.deck.s12.src4'),
    I.t('deck.status'),
  ].map(text => `<li>${D.esc(text)}</li>`).join('');
})();
