(function () {
  'use strict';
  window.Draft.i18n.start();
  const I = window.Draft.i18n;
  const M = window.BuurtModel, D = window.Draft, DATA = window.BUURT_DATA;
  const $ = id => document.getElementById(id);
  const COLORS = ['var(--c1)', 'var(--c2)', 'var(--c3)', 'var(--c4)', 'var(--c5)', 'var(--c6)', 'var(--c7)', 'var(--c8)'];
  const time = step => I.digits(M.timeLabel(step));
  // A signed amount stays one left-to-right unit inside right-to-left text.
  const ltr = text => (I.dir === 'rtl' ? `⁦${text}⁩` : text);
  let uploaded = null;
  let result = null;
  let inputs = null;

  // Built-in example companies are translated; uploaded names stay exactly as typed.
  const names = sc => sc.names.map((n, i) => (sc.kind === 'uploaded' ? n : I.t(`bs.model.company.${i}.name`, null, n)));
  const notes = sc => sc.notes.map((n, i) => (sc.kind === 'uploaded' ? I.t('bs.model.uploadedNote', null, n) : I.t(`bs.model.company.${i}.note`, null, n)));
  // Model errors carry a code and parameters; numbers become local digits, user text stays as typed.
  const errorText = (code, params, message) => {
    if (!code) return message;
    const local = Object.fromEntries(Object.entries(params || {}).map(([k, v]) => [k, typeof v === 'number' ? I.digits(v) : v]));
    return I.t(`bs.model.error.${code}`, local, message);
  };

  function scenario() {
    const kind = $('scenario').value;
    return kind === 'uploaded' && uploaded ? uploaded : M.scenario(kind === 'uploaded' ? 'complementary' : kind);
  }

  function syncCompanyOptions(sc) {
    const select = $('flex-company');
    const keep = select.value;
    select.innerHTML = names(sc).map((n, i) => `<option value="${i}">${D.esc(n)}</option>`).join('');
    select.value = keep !== '' && Number(keep) < sc.names.length ? keep : String(sc.kind === 'uploaded' ? 0 : M.DEFAULT_FLEX.company);
  }

  function readInputs(sc) {
    return {
      scenario: sc.kind,
      cap: Number($('cap').value),
      rate: $('rate').value,
      fraction: Number($('fraction').value) / 100,
      flex: { company: Number($('flex-company').value), from: Number($('flex-from').value), to: Number($('flex-to').value), target: Number($('flex-target').value), kw: Number($('flex-kw').value) },
    };
  }

  function renderCompanies(r) {
    const label = names(r), note = notes(r);
    $('companies').innerHTML = `<thead><tr><th>${I.t('bs.demo.th.company')}</th><th class="left">${I.t('bs.demo.th.pattern')}</th><th>${I.t('bs.demo.th.energy')}</th><th>${I.t('bs.demo.th.ownPeak')}</th></tr></thead><tbody>` +
      label.map((n, i) => `<tr><td><span class="swatch" style="background:${COLORS[i]}"></span>${D.esc(n)}</td><td class="left">${D.esc(note[i])}</td><td>${I.num(r.energyBefore[i], 0)} kWh</td><td>${I.num(r.originalCompanyPeaks[i])} kW</td></tr>`).join('') + '</tbody>';
  }

  function renderMetrics(r) {
    const peakSub = r.peakStep !== r.originalPeakStep
      ? I.t('bs.demo.metric.peakAtWas', { time: I.digits(r.peakTime), kw: I.num(r.originalPeak), was: I.digits(r.originalPeakTime) })
      : I.t('bs.demo.metric.peakAt', { time: I.digits(r.peakTime) });
    const items = [
      [I.t('bs.demo.metric.peak'), `${I.num(r.peak)} kW`, peakSub],
      [I.t('bs.demo.metric.excess'), `${I.num(r.excessKwh)} kWh`, I.t('bs.demo.metric.excessSub', { hours: I.num(r.exceedanceHours, 2), kw: I.num(r.maxExcess) }), r.maxExcess > 0],
      [I.t('bs.demo.metric.diversity'), `${I.num(r.diversityOriginal)} kW`, I.t('bs.demo.metric.diversitySub')],
      [I.t('bs.demo.metric.moved'), `${I.num(r.movedKwh, 0)} kWh`, I.t('bs.demo.metric.movedSub', { kw: I.num(r.flex.perStepKw), hours: I.num(r.flex.length / 4, 2) })],
    ];
    $('metrics').innerHTML = items.map(([k, v, sub, warn]) => `<div class="metric${warn ? ' warn' : ''}">${D.esc(k)}<b>${v}</b>${D.esc(sub)}</div>`).join('');
  }

  function renderChart(r) {
    const yMax = Math.max(r.peak, r.originalPeak, r.cap) * 1.08;
    const series = r.current.map((p, i) => ({ values: p, color: COLORS[i], width: 1.4 }));
    series.push({ values: r.original, color: 'var(--muted)', width: 1.6, dash: '5 4' });
    series.push({ values: r.group, color: 'var(--ink)', width: 2.8 });
    D.chart($('day-chart'), {
      steps: M.STEPS, yMax, unit: 'kW', xTicks: D.hourTicks(),
      areas: [{ upper: r.group, lower: r.group.map(() => r.cap), color: 'var(--warn)' }],
      series, hlines: [{ value: r.cap, color: 'var(--warn)', label: I.t('bs.demo.chart.limit', { kw: I.num(r.cap, 0) }) }],
      markers: [{ at: r.peakStep, value: r.peak, color: 'var(--ink)', label: `${I.num(r.peak, 0)} kW` }],
      title: I.t('bs.demo.chart.title'),
      desc: I.t('bs.demo.chart.desc', { kw: I.num(r.peak), time: I.digits(r.peakTime), kwh: I.num(r.excessKwh), cap: I.num(r.cap, 0) }),
    });
    $('legend').innerHTML = names(r).map((n, i) => `<span><span class="swatch" style="background:${COLORS[i]}"></span>${D.esc(n)}</span>`).join('') +
      `<span><span class="swatch" style="background:var(--ink);height:4px"></span>${I.t('bs.demo.legend.after')}</span>` +
      `<span style="color:var(--muted)"><span class="swatch dashed"></span>${I.t('bs.demo.legend.before')}</span>` +
      `<span style="color:var(--warn)"><span class="swatch dashed"></span>${I.t('bs.demo.legend.limit')}</span>`;
    $('limit-note').textContent = r.maxExcess > 1e-9
      ? I.t('bs.demo.limitOver', { kw: I.num(r.maxExcess), hours: I.num(r.exceedanceHours, 2), kwh: I.num(r.excessKwh) })
      : I.t('bs.demo.limitWithin');
  }

  function renderSplit(r) {
    const E = r.allocation.energy, P = r.allocation.peak;
    const hasRate = r.rate !== null;
    const label = names(r);
    $('cost-note').textContent = hasRate
      ? I.t('bs.demo.cost.rate', { kw: I.num(r.peak), rate: I.money(r.rate * 100), total: I.money(r.totalCents) })
      : I.t('bs.demo.cost.noRate');
    const head = `<thead><tr><th>${I.t('bs.demo.th.company')}</th><th>${I.t('bs.demo.th.energy')}</th><th>${I.t('bs.demo.th.atPeak', { time: I.digits(r.peakTime) })}</th><th>${I.t('bs.demo.th.shareEnergy')}</th><th>${I.t('bs.demo.th.sharePeak')}</th>` +
      (hasRate ? `<th>${I.t('bs.demo.th.paysEnergy')}</th><th>${I.t('bs.demo.th.paysPeak')}</th><th>${I.t('bs.demo.th.difference')}</th>` : '') + '</tr></thead>';
    const rows = label.map((n, i) => `<tr><td>${D.esc(n)}</td><td>${I.num(r.energyAfter[i], 0)} kWh</td><td>${I.num(r.current[i][r.peakStep])} kW</td><td>${I.pct(E.shares[i])}</td><td>${I.pct(P.shares[i])}</td>` +
      (hasRate ? `<td>${I.money(E.cents[i])}</td><td>${I.money(P.cents[i])}</td><td>${ltr(`${P.cents[i] >= E.cents[i] ? '+' : '−'}${I.money(Math.abs(P.cents[i] - E.cents[i]))}`)}</td>` : '') + '</tr>').join('');
    const total = `<tr class="total"><td>${I.t('bs.demo.total')}</td><td>${I.num(r.energyAfter.reduce((a, b) => a + b, 0), 0)} kWh</td><td>${I.num(r.peak)} kW</td><td>${I.pct(1, 0)}</td><td>${I.pct(1, 0)}</td>${hasRate ? `<td>${I.money(r.totalCents)}</td><td>${I.money(r.totalCents)}</td><td></td>` : ''}</tr>`;
    $('split').innerHTML = `${head}<tbody>${rows}${total}</tbody>`;
    $('separate-note').textContent = hasRate
      ? I.t('bs.demo.separate.rate', { sumKw: I.num(r.sumCompanyPeaks), separate: I.money(r.separateCents), lowerKw: I.num(r.sumCompanyPeaks - r.peak), difference: I.money(r.separateCents - r.totalCents) })
      : I.t('bs.demo.separate.noRate', { sumKw: I.num(r.sumCompanyPeaks), kw: I.num(r.peak) });
  }

  function renderFlexStatus(r) {
    const f = r.flex;
    if (f.error) {
      $('flex-status').textContent = I.t('bs.demo.flex.notMoved', { reason: errorText(f.errorCode, null, f.error) });
      return;
    }
    const vars = { name: names(r)[f.company], kw: I.num(f.perStepKw), from: time(f.from), to: time(f.to), start: time(f.target), end: time(f.target + f.length), available: I.num(f.availableKw) };
    $('flex-status').textContent = f.limited ? I.t('bs.demo.flex.movedLimited', vars) : I.t('bs.demo.flex.moved', vars);
  }

  function renderChecks(r) {
    const sync = M.analyse({ ...inputs, scenario: M.scenario('synchronized') });
    const items = [
      [r.energyBefore.every((e, i) => Math.abs(e - r.energyAfter[i]) < 1e-6), I.t('bs.demo.check.energy')],
      [r.current.flat().every(v => v >= -1e-9), I.t('bs.demo.check.nonNegative')],
      [Math.max(...r.group) === r.peak && (r.peak <= r.cap || r.excessKwh > 0), I.t('bs.demo.check.noClip')],
      [r.rate === null ? r.allocation.energy.cents.every(c => c === 0) : ['energy', 'peak'].every(k => r.allocation[k].cents.reduce((a, b) => a + b, 0) === r.totalCents),
        r.rate === null ? I.t('bs.demo.check.noRate') : I.t('bs.demo.check.splits')],
      [Math.abs(sync.diversityOriginal) < 1e-9, I.t('bs.demo.check.sync')],
    ];
    $('checks').innerHTML = items.map(([ok, text]) => `<li class="${ok ? 'pass' : 'fail'}">${D.esc(text)}</li>`).join('');
  }

  function renderContext() {
    const m = DATA.municipalities.find(x => x.name === $('muni').value);
    const key = $('profile').value;
    const mw = m.profiles_kw[key].map(v => v / 1000);
    const peak = Math.max(...mw), at = mw.indexOf(peak);
    D.chart($('context-chart'), {
      steps: 96, yMax: Math.max(...mw) * 1.1, unit: 'MW', xTicks: D.hourTicks(), height: 240,
      series: [{ values: mw, color: 'var(--accent)', width: 2.4 }],
      markers: [{ at, value: peak, color: 'var(--accent)', label: I.t('bs.demo.context.marker', { mw: I.num(peak), time: time(at) }) }],
      title: I.t('bs.demo.context.title', { place: m.name }),
    });
    $('context-note').textContent = I.t('bs.demo.context.note', {
      place: m.name, profile: $('profile').selectedOptions[0].textContent, mw: I.num(m.peak_consumption_kw / 1000), date: I.digits(m.peak_consumption_at),
    });
  }

  function render() {
    const sc = scenario();
    syncCompanyOptions(sc);
    inputs = readInputs(sc);
    $('cap-out').textContent = `${I.num(inputs.cap, 0)} kW`;
    $('fraction-out').textContent = I.pct(inputs.fraction, 0);
    result = M.analyse({ ...inputs, scenario: sc });
    renderCompanies(result);
    renderMetrics(result);
    renderChart(result);
    renderSplit(result);
    renderFlexStatus(result);
    renderChecks(result);
  }

  $('csv').addEventListener('change', async event => {
    const file = event.target.files[0];
    if (!file) return;
    try {
      uploaded = M.parseCsv(await file.text());
      const option = $('scenario').querySelector('option[value=uploaded]');
      option.disabled = false;
      $('scenario').value = 'uploaded';
      $('flex-company').value = '0';
      $('csv-status').textContent = I.t('bs.demo.csv.loaded', { count: I.digits(uploaded.names.length), file: file.name });
    } catch (err) {
      $('csv-status').textContent = I.t('bs.demo.csv.notLoaded', { reason: errorText(err.code, err.params, err.message) });
    }
    render();
  });
  // Exports stay in English with Latin digits so other tools can read them.
  $('template').addEventListener('click', () => D.download('buurtsynergie-profiles.csv', M.toCsv(scenario()), 'text/csv'));
  $('export-json').addEventListener('click', () => {
    const r = result;
    D.download('buurtsynergie-result.json', JSON.stringify({
      draft: 'BuurtSynergie solution draft', exported: new Date().toISOString(), inputs,
      assumptions: ['Authored or uploaded profiles; not validated measurements.', 'Assumed limit; no capacity or contract.', 'This day is assumed to set the month\'s kW max.', 'No tariff supplied; rate entered by the user.', 'Allocation rules are conventions.'],
      results: { names: r.names, peak_kw: r.peak, peak_time: r.peakTime, original_peak_kw: r.originalPeak, excess_kwh: r.excessKwh, exceedance_hours: r.exceedanceHours, diversity_before_kw: r.diversityOriginal, moved_kwh: r.movedKwh, flex: r.flex, rate_eur_per_kw_month: r.rate, total_cents: r.totalCents, separate_cents: r.separateCents, allocation: r.allocation, energy_kwh: r.energyAfter },
      profiles_kw: { before: r.base, after: r.current },
    }, null, 2), 'application/json');
  });
  $('export-csv').addEventListener('click', () => {
    const r = result;
    const head = ['time', ...r.names.flatMap(n => [`${n} before kW`, `${n} after kW`]), 'group before kW', 'group after kW'];
    const lines = Array.from({ length: M.STEPS }, (_, s) => [M.timeLabel(s), ...r.names.flatMap((_, i) => [r.base[i][s], r.current[i][s]].map(v => +v.toFixed(3))), +r.original[s].toFixed(3), +r.group[s].toFixed(3)].join(','));
    D.download('buurtsynergie-day.csv', [head.map(h => `"${h.replace(/"/g, '""')}"`).join(','), ...lines].join('\n') + '\n', 'text/csv');
  });

  $('muni').innerHTML = DATA.municipalities.map(m => `<option>${D.esc(m.name)}</option>`).join('');
  $('muni').value = 'Emmen';
  $('muni').addEventListener('input', renderContext);
  $('profile').addEventListener('input', renderContext);
  document.querySelectorAll('#scenario, #cap, #rate, #flex-company, #flex-from, #flex-to, #flex-target, #flex-kw, #fraction').forEach(el => el.addEventListener('input', render));

  // Source names, the period's dates and the Dutch attribution are shown as published.
  const src = DATA.source;
  const span = /^(.+) to (.+)$/.exec(src.period);
  const period = span ? I.t('bs.demo.src.period', { from: I.digits(span[1]), to: I.digits(span[2]) }) : src.period;
  const limits = I.lang === 'en' ? src.publisher_limits : I.t('bs.demo.src.publisherLimits', null, src.publisher_limits);
  $('sources').innerHTML = [
    I.t('bs.demo.src.measured', { dataset: D.esc(src.dataset), period: D.esc(period), attribution: D.esc(src.attribution), limits: D.esc(limits), file: D.esc(src.summary_file), hash: D.esc(src.summary_sha256.slice(0, 16)) }),
    I.t('bs.demo.src.contract'),
    I.t('bs.demo.src.status'),
  ].map(text => `<p>${text}</p>`).join('\n    ');
  render();
  renderContext();
  window.BuurtDemo = { get result() { return result; }, get inputs() { return inputs; }, render };
})();
