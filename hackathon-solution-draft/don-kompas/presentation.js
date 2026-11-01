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
  // --i staggers the pop-in: the chosen set's segments one by one, the runner-up's after them (delight.css).
  const budgetBar = (set, from = 0) => set.ids.map((id, n) => `<div class="seg" style="--i:${from + n};width:${100 * byId[id].hours / r.budget}%;background:${PKG[id] || 'var(--c7)'}"><b>${id}</b> ${hours(plain(byId[id].hours))}</div>`).join('');
  $('s4-budget').textContent = I.t('dk.deck.s4.budget', { h: plain(r.budget) });
  // What is left of the budget, from the model's own hours.
  const rest = +(r.budget - r.best.hours).toFixed(2);
  $('s4-spare').textContent = rest > 0 ? I.t('dk.delight.spare', { rest: plain(rest) }) : I.t('dk.delight.spareNone');
  $('s4-best').innerHTML = budgetBar(r.best);
  $('s4-best-total').textContent = I.t('dk.deck.s4.total', { hours: plain(r.best.hours), score: num(r.best.score) });
  const ru = r.runnerUp;
  if (ru) {
    $('s4-runner-bar').innerHTML = budgetBar(ru, r.best.ids.length + 1);
    $('s4-runner-total').textContent = I.t('dk.deck.s4.total', { hours: plain(ru.hours), score: num(ru.score) });
    $('s4-runner').textContent = I.t('dk.deck.s4.runner', { ids: label(ru.ids), hours: plain(ru.hours), diff: num(r.best.score - ru.score) });
    // Exactly what differs between the two sets, as signed IDs (the sign carries the meaning, not the colour).
    const gone = r.best.ids.filter(id => !ru.ids.includes(id)).map(id => `<span class="chip del">−${id}</span>`);
    const added = ru.ids.filter(id => !r.best.ids.includes(id)).map(id => `<span class="chip add">+${id}</span>`);
    $('s4-diff').innerHTML = I.t('dk.demo.differsBy', { list: gone.length + added.length ? `<bdi dir="ltr">${[...gone, ...added].join('')}</bdi>` : I.t('dk.model.nothing') });
  } else {
    const bar = $('s4-runner-bar');
    [bar.previousElementSibling, bar, $('s4-runner-total'), $('s4-diff')].forEach(el => { el.style.display = 'none'; });
  }

  $('s5-timeline').innerHTML = r.segments.map((s, i) => `<div style="width:${s.to - s.from}%;background:${COLORS[i % COLORS.length]}">${label(s.ids)}</div>`).join('');
  // The flip points sit on the bar itself, and the weight the previous slide used is marked below it.
  const flipText = v => num(v, Number.isInteger(+v.toFixed(6)) ? 0 : 1);
  $('s5-marks').innerHTML = r.segments.slice(0, -1).map(s => `<div class="mark flip" style="inset-inline-start:${+s.to.toFixed(4)}%"><span>${D.esc(I.t('dk.delight.flipAt', { at: flipText(s.to) }))}</span></div>`).join('') +
    `<div class="mark used" style="inset-inline-start:${r.weight}%"><span>${D.esc(I.t('dk.delight.weightUsed', { weight: I.pct(r.weight / 100, 0) }))}</span></div>`;
  const wins = r.segments.map(s => I.t('dk.deck.s5.seg', { ids: label(s.ids), from: num(s.from, 0), to: num(s.to, 0) }));
  $('s5-text').textContent = I.t('dk.deck.s5.text', { segments: wins.join(I.t('dk.model.sep.clause')) });

  const checks = [
    [r.feasible.every(s => s.score <= r.best.score + 1e-9), I.t('dk.deck.s7.best', { n: num(r.considered, 0) })],
    [r.best.hours <= r.budget, I.t('dk.deck.s7.budget')],
    [r.packages.filter(p => r.best.ids.includes(p.id)).every(p => p.requires.every(q => r.best.ids.includes(q))), I.t('dk.deck.s7.prereq')],
    [!r.best.ids.includes('E'), I.t('dk.deck.s7.open')],
    [r.all.every(s => s.feasible === (s.reasons.length === 0)), I.t('dk.deck.s7.reasons')],
  ];
  $('s7-checks').innerHTML = checks.map(([ok, text], n) => `<li class="${ok ? 'pass' : 'fail'}" style="--i:${n}">${text}</li>`).join('');
  // The sum-up counts the checks above, so it is only upbeat when every one of them holds.
  const held = checks.filter(([ok]) => ok).length;
  $('s7-summary').textContent = held === checks.length ? I.t('dk.delight.checksAll', { n: num(held, 0) }) : I.t('dk.delight.checksSome', { pass: num(held, 0), n: num(checks.length, 0) });
  $('s7-summary').classList.toggle('fail', held !== checks.length);
  $('s7-summary').style.setProperty('--i', String(checks.length));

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
