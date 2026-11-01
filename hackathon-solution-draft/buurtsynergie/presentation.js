/* Fills the BuurtSynergie slides from the same model and data as the demo, so the numbers cannot drift. */
(function () {
  'use strict';
  window.Draft.i18n.start();
  const I = window.Draft.i18n;
  const M = window.BuurtModel, D = window.Draft, DATA = window.BUURT_DATA;
  const $ = id => document.getElementById(id);
  const COLORS = ['var(--c1)', 'var(--c2)', 'var(--c3)', 'var(--c4)'];
  // The measured data's short credit stays in Dutch in every language.
  const CREDIT = 'Gezamenlijke netbeheerders, 2026';
  const time = step => I.digits(M.timeLabel(step));
  const names = r => r.names.map((n, i) => I.t(`bs.model.company.${i}.name`, null, n));

  // Slide 1: the hand-drawn motif's label sits at the right-hand end of the limit line in every writing direction.
  document.querySelectorAll('.title-art .m-label').forEach(label => label.setAttribute('text-anchor', I.anchor('end')));

  // Slide 2: measured context.
  const emmen = DATA.municipalities.find(m => m.name === 'Emmen');
  const weekday = emmen.profiles_kw.winter_weekday.map(v => v / 1000);
  const weekend = emmen.profiles_kw.winter_weekend.map(v => v / 1000);
  const top = Math.max(...weekday), topAt = weekday.indexOf(top), low = Math.min(...weekday);
  D.chart($('s2-chart'), {
    steps: 96, yMax: top * 1.12, unit: 'MW', xTicks: D.hourTicks(), height: 330,
    series: [{ values: weekend, color: 'var(--muted)', width: 2, dash: '5 4' }, { values: weekday, color: 'var(--accent)', width: 3 }],
    markers: [{ at: topAt, value: top, color: 'var(--accent)', label: I.t('bs.demo.context.marker', { mw: I.num(top), time: time(topAt) }) }],
  });
  $('s2-note').textContent = I.t('bs.deck.s2.note', { credit: CREDIT });
  $('s2-day').textContent = I.t('bs.deck.s2.day', { low: I.num(low, 0), top: I.num(top, 0) });
  $('s2-day-label').textContent = I.t('bs.deck.s2.dayLabel');
  $('s2-peak').textContent = `${I.num(emmen.peak_consumption_kw / 1000)} MW`;
  $('s2-peak-label').textContent = I.t('bs.deck.s2.peakLabel', { date: I.digits(emmen.peak_consumption_at) });

  // Slides 4 and 5: the shared day.
  const draw = (svg, r, height) => D.chart(svg, {
    steps: 96, yMax: 245, unit: 'kW', xTicks: D.hourTicks(96, 6), height,
    areas: [{ upper: r.group, lower: r.group.map(() => r.cap), color: 'var(--warn)' }],
    series: [...r.current.map((p, i) => ({ values: p, color: COLORS[i], width: 1.4 })), { values: r.group, color: 'var(--ink)', width: 3 }],
    hlines: [{ value: r.cap, color: 'var(--warn)', label: I.t('bs.demo.chart.limit', { kw: I.num(r.cap, 0) }) }],
    markers: [{ at: r.peakStep, value: r.peak, color: 'var(--ink)', label: I.t('bs.deck.chart.peakAt', { kw: I.num(r.peak, 0), time: I.digits(r.peakTime) }) }],
  });
  const half = M.analyse({ fraction: 0.5 });
  $('s4-title').textContent = I.t('bs.deck.s4.title', { kw: I.num(half.peak, 0), time: I.digits(half.peakTime), kwh: I.num(half.excessKwh, 0) });
  draw($('s4-chart'), half, 330);
  $('s4-note').textContent = I.t('bs.deck.s4.note', { kw: I.num(half.diversityOriginal, 0) });
  const none = M.analyse({ fraction: 0 }), all = M.analyse({ fraction: 1 });
  draw($('s5-before'), none, 360);
  draw($('s5-after'), all, 360);
  $('s5-before-note').textContent = I.t('bs.deck.s5.before', { kw: I.num(none.peak, 0), time: I.digits(none.peakTime), kwh: I.num(none.excessKwh, 0) });
  $('s5-after-note').textContent = I.t('bs.deck.s5.after', { kw: I.num(all.peak, 0), time: I.digits(all.peakTime) });
  // The size of the drop, from the same two model runs; the sentence after it still says the peak only moves to midnight.
  const drop = none.peak - all.peak;
  if (drop >= 0.5) $('s5-after-note').insertAdjacentHTML('afterbegin', `<span class="dx-chip">${D.esc(I.t('bs.dx.deck.lower', { kw: I.num(drop, 0) }))}</span>`);
  const legend = r => names(r).map((n, i) => `<span><span class="swatch" style="background:${COLORS[i]}"></span>${D.esc(n)}</span>`).join('') +
    `<span><span class="swatch total"></span>${I.t('bs.deck.legend.total')}</span><span><span class="swatch excess"></span>${I.t('bs.deck.legend.excess')}</span>`;
  $('s4-legend').innerHTML = legend(half);
  $('s5-legend').innerHTML = legend(all);

  // Slide 6: both rules, after moving all charging.
  const E = all.allocation.energy, P = all.allocation.peak;
  $('s6-table').innerHTML = `<thead><tr><th>${I.t('bs.demo.th.company')}</th><th>${I.t('bs.demo.th.energy')}</th><th>${I.t('bs.deck.s6.atPeak', { time: I.digits(all.peakTime) })}</th><th>${I.t('bs.demo.th.shareEnergy')}</th><th>${I.t('bs.demo.th.sharePeak')}</th></tr></thead><tbody>` +
    names(all).map((n, i) => `<tr><td>${D.esc(n)}</td><td>${I.num(all.energyAfter[i], 0)} kWh</td><td>${I.num(all.current[i][all.peakStep], 0)} kW</td><td class="share" style="--w:${E.shares[i].toFixed(4)}">${I.pct(E.shares[i])}</td><td class="share" style="--w:${P.shares[i].toFixed(4)}"><strong>${I.pct(P.shares[i])}</strong></td></tr>`).join('') + '</tbody>';
  $('s6-note').textContent = I.t('bs.deck.s6.note', { kw: I.num(all.peak, 0) });

  // Slide 8: live checks.
  const r = M.analyse({ fraction: 0.5, rate: 1 });
  const sync = M.analyse({ scenario: M.scenario('synchronized') });
  const checks = [
    [r.energyBefore.every((e, i) => Math.abs(e - r.energyAfter[i]) < 1e-6), I.t('bs.deck.check.energy')],
    [r.excessKwh > 0 && Math.max(...r.group) === r.peak, I.t('bs.deck.check.noClip')],
    [Math.abs(sync.diversityOriginal) < 1e-9, I.t('bs.deck.check.sync')],
    [['energy', 'peak'].every(k => r.allocation[k].cents.reduce((a, b) => a + b, 0) === r.totalCents), I.t('bs.deck.check.splits')],
    [M.analyse({ rate: '' }).totalCents === 0, I.t('bs.deck.check.noRate')],
  ];
  $('s8-checks').innerHTML = checks.map(([ok, text]) => `<li class="${ok ? 'pass' : 'fail'}">${D.esc(text)}</li>`).join('');

  // Slide 11: source names, the period's dates and the Dutch attribution are shown as published.
  const src = DATA.source;
  const span = /^(.+) to (.+)$/.exec(src.period);
  const period = span ? I.t('bs.demo.src.period', { from: I.digits(span[1]), to: I.digits(span[2]) }) : src.period;
  $('s11-sources').innerHTML = [
    D.esc(I.t('bs.deck.src.measured', { dataset: src.dataset, period, attribution: src.attribution })),
    D.esc(I.t('bs.deck.src.contract')),
    D.esc(I.t('bs.deck.src.authored')),
    D.esc(I.t('deck.status')),
  ].map(text => `<li>${text}</li>`).join('');

  // Delight: a slide overview whose dot width follows each slide's budget in the 5-minute cut, charts that are
  // revealed along the time axis on entry, and checks that tick in one after another. Motion is off for reduced-motion
  // and print (delight.css); nothing here changes a slide's content or the deck's order or budgets.
  const slides = [...document.querySelectorAll('.slide')];
  const nav = document.querySelector('.deck-nav');
  const dots = document.createElement('span');
  dots.className = 'dx-dots';
  dots.setAttribute('role', 'group');
  dots.setAttribute('aria-label', I.t('bs.dx.deck.dots'));
  const longest = Math.max(1, ...slides.map(s => Number(s.dataset.pitch) || 0));
  slides.forEach((slide, i) => {
    const seconds = Number(slide.dataset.pitch) || 0;
    const base = I.t('bs.dx.deck.dot', { n: I.digits(i + 1), title: slide.dataset.title || '' });
    const tip = `${base}. ${seconds ? I.t('deck.budget', { s: I.digits(seconds) }) : I.t('bs.dx.deck.notCut')}`;
    const dot = document.createElement('button');
    dot.type = 'button';
    dot.className = `dx-dot${seconds ? '' : ' out'}`;
    dot.setAttribute('aria-label', tip);
    dot.title = tip;
    dot.innerHTML = '<i></i>';
    dot.firstChild.style.setProperty('--w', `${6 + Math.round(18 * seconds / longest)}px`);
    dot.addEventListener('click', () => { location.hash = `#${i + 1}`; });
    dots.appendChild(dot);
  });
  nav.insertBefore(dots, nav.querySelector('[data-go="notes"]'));
  const restart = (el, name) => { el.classList.remove(name); void el.getBoundingClientRect(); el.classList.add(name); };
  slides.forEach(slide => slide.querySelectorAll('#s8-checks li').forEach((li, k) => li.style.setProperty('--i', String(k))));
  document.addEventListener('slideshown', event => {
    const slide = event.target;
    dots.querySelectorAll('.dx-dot').forEach((dot, i) => { if (slides[i] === slide) dot.setAttribute('aria-current', 'step'); else dot.removeAttribute('aria-current'); });
    slide.querySelectorAll('.chart-box svg').forEach(svg => restart(svg, 'reveal'));
    if (slide.querySelector('#s8-checks')) restart(slide, 'dx-enter');
  });
})();
