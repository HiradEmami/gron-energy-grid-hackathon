/* Fills the DON-Kompas slides from the same model and data as the demo. */
(function () {
  'use strict';
  window.Draft.i18n.start();
  const I = window.Draft.i18n;
  const M = window.DonModel, D = window.Draft, DATA = window.DON_DATA;
  const $ = id => document.getElementById(id);
  const num = (v, d = 2) => I.num(v, d);
  // Hours as entered (12, 2.5), in the page's digits and decimal mark.
  const plain = v => new Intl.NumberFormat(I.locale, { maximumFractionDigits: 2, useGrouping: false }).format(Number(v));
  const hours = h => I.t('dk.model.hours', { h });
  const label = ids => ids.join(' + ');
  const COLORS = ['#1f5e4f', '#7c3aed', '#d35f24', '#2563eb'];
  const DEFAULT_NAME = Object.fromEntries(M.EXAMPLE.map(p => [p.id, p.name]));
  const shownName = p => (p.name === DEFAULT_NAME[p.id] ? I.t(`dk.model.package.${p.id}`, null, p.name) : p.name);

  // The Track 5 question is quoted in Dutch, as the organisers published it; other languages get a translation below it.
  const question = $('s2-translation');
  if (I.lang === 'nl') question.remove();
  else question.textContent = I.t('dk.deck.s2.translation');

  $('s2-count').textContent = num(DATA.stations.length, 0);
  $('s2-2026').textContent = num(DATA.stations.filter(s => s.first_year_km_afname === '2026').length, 0);

  const r = M.evaluate({ budget: 60, weight: 65 });
  $('s3-table').innerHTML = `<thead><tr><th>${I.t('dk.demo.th.id')}</th><th class="left">${I.t('dk.demo.th.package')}</th><th>${I.t('dk.demo.th.hours')}</th><th>${I.t('dk.deck.s3.needs')}</th></tr></thead><tbody>` +
    r.packages.map(p => `<tr><td>${p.id}</td><td class="left">${D.esc(shownName(p))}</td><td>${plain(p.hours)}</td><td>${p.requires.join(', ') || (p.open ? I.t('dk.deck.s3.open') : '—')}</td></tr>`).join('') + '</tbody>';
  $('s3-count').textContent = I.t('dk.deck.s3.count', { considered: num(r.considered, 0), feasible: num(r.feasible.length, 0), budget: plain(r.budget) });

  $('s4-title').textContent = I.t('dk.deck.s4.h', { weight: I.pct(r.weight / 100, 0), ids: label(r.best.ids) });
  $('s4-selected').textContent = I.t('dk.deck.s4.selected', { hours: plain(r.best.hours), budget: plain(r.budget), score: num(r.best.score) });
  // Budget bars: each package's crew hours as a share of the budget; the hatched rest is unused.
  // The bars and their 0 h … budget scale are flex rows, so both mirror together in right-to-left pages.
  const PKG = { A: 'var(--c1)', B: 'var(--c3)', C: 'var(--c2)', D: 'var(--c4)', E: 'var(--c5)' };
  const byId = Object.fromEntries(r.packages.map(p => [p.id, p]));
  const budgetBar = set => set.ids.map(id => `<div class="seg" style="width:${100 * byId[id].hours / r.budget}%;background:${PKG[id] || 'var(--c7)'}"><b>${id}</b> ${hours(plain(byId[id].hours))}</div>`).join('');
  $('s4-budget').textContent = I.t('dk.deck.s4.budget', { h: plain(r.budget) });
  $('s4-best').innerHTML = budgetBar(r.best);
  $('s4-best-total').textContent = I.t('dk.deck.s4.total', { hours: plain(r.best.hours), score: num(r.best.score) });
  const ru = r.runnerUp;
  if (ru) {
    $('s4-runner-bar').innerHTML = budgetBar(ru);
    $('s4-runner-total').textContent = I.t('dk.deck.s4.total', { hours: plain(ru.hours), score: num(ru.score) });
    $('s4-runner').textContent = I.t('dk.deck.s4.runner', { ids: label(ru.ids), hours: plain(ru.hours), diff: num(r.best.score - ru.score) });
  } else {
    const bar = $('s4-runner-bar');
    [bar.previousElementSibling, bar, $('s4-runner-total')].forEach(el => { el.style.display = 'none'; });
  }

  $('s5-timeline').innerHTML = r.segments.map((s, i) => `<div style="width:${s.to - s.from}%;background:${COLORS[i % COLORS.length]}">${label(s.ids)}</div>`).join('');
  const wins = r.segments.map(s => I.t('dk.deck.s5.seg', { ids: label(s.ids), from: num(s.from, 0), to: num(s.to, 0) }));
  $('s5-text').textContent = I.t('dk.deck.s5.text', { segments: wins.join(I.t('dk.model.sep.clause')) });

  const checks = [
    [r.feasible.every(s => s.score <= r.best.score + 1e-9), I.t('dk.deck.s7.best', { n: num(r.considered, 0) })],
    [r.best.hours <= r.budget, I.t('dk.deck.s7.budget')],
    [r.packages.filter(p => r.best.ids.includes(p.id)).every(p => p.requires.every(q => r.best.ids.includes(q))), I.t('dk.deck.s7.prereq')],
    [!r.best.ids.includes('E'), I.t('dk.deck.s7.open')],
    [r.all.every(s => s.feasible === (s.reasons.length === 0)), I.t('dk.deck.s7.reasons')],
  ];
  $('s7-checks').innerHTML = checks.map(([ok, text]) => `<li class="${ok ? 'pass' : 'fail'}">${text}</li>`).join('');

  // Source titles stay as published; <bdi> keeps them intact inside right-to-left sentences.
  const src = DATA.source;
  $('s10-sources').innerHTML = [
    I.t('dk.deck.s10.station', { title: `<bdi>${D.esc(src.title)}</bdi>`, primary: `<bdi>${D.esc(src.primary_source)}</bdi>` }),
    I.t('dk.deck.s10.date', { date: `<bdi>${D.esc(src.reference_date)}</bdi>` }),
    I.t('dk.deck.s10.packages'),
    I.t('dk.deck.s10.track'),
    I.t('deck.status'),
  ].map(text => `<li>${text}</li>`).join('');
})();
