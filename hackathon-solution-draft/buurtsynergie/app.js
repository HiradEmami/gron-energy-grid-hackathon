(function () {
  'use strict';
  window.Draft.i18n.start();
  const I = window.Draft.i18n;
  const M = window.BuurtModel, D = window.Draft, DATA = window.BUURT_DATA;
  const $ = id => document.getElementById(id);
  const X = window.BuurtDelight || {};   // optional extras (delight.js): the demo works without them
  const COLORS = ['var(--c1)', 'var(--c2)', 'var(--c3)', 'var(--c4)', 'var(--c5)', 'var(--c6)', 'var(--c7)', 'var(--c8)'];
  const time = step => I.digits(M.timeLabel(step));
  // A signed amount stays one left-to-right unit inside right-to-left text.
  const ltr = text => (I.dir === 'rtl' ? `⁦${text}⁩` : text);
  let uploaded = null;
  let result = null;
  let inputs = null;
  let hooks = {};
  // False while the first draw and any restored settings are applied: no easing and no announcements.
  let settled = false;
  let reconciledText = '';
  const lastMetric = {}, whyOpen = new Set();
  const range = step => `${time(step)}–${time(step + 1)}`;
  const limitSentence = r => (r.maxExcess > 1e-9
    ? I.t('bs.demo.limitOver', { kw: I.num(r.maxExcess), hours: I.num(r.exceedanceHours, 2), kwh: I.num(r.excessKwh) })
    : I.t('bs.demo.limitWithin'));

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
    const fits = r.maxExcess <= 1e-9;
    const kw = v => `${I.num(v)} kW`;
    // Each metric keeps its raw number, so the figure can ease from the previous value; "?" opens a plain explanation.
    const items = [
      { k: 'peak', value: r.peak, fmt: kw, label: I.t('bs.demo.metric.peak'), sub: peakSub },
      { k: 'excess', value: r.excessKwh, fmt: v => `${I.num(v)} kWh`, label: I.t('bs.demo.metric.excess'), tone: fits ? 'ok' : 'warn',
        sub: fits ? I.t('bs.dx.metric.excessNone') : I.t('bs.demo.metric.excessSub', { hours: I.num(r.exceedanceHours, 2), kw: I.num(r.maxExcess) }) },
      { k: 'diversity', value: r.diversityOriginal, fmt: kw, label: I.t('bs.demo.metric.diversity'), sub: I.t('bs.demo.metric.diversitySub') },
      { k: 'moved', value: r.movedKwh, fmt: v => `${I.num(v, 0)} kWh`, label: I.t('bs.demo.metric.moved'), sub: I.t('bs.demo.metric.movedSub', { kw: I.num(r.flex.perStepKw), hours: I.num(r.flex.length / 4, 2) }) },
    ];
    $('metrics').innerHTML = items.map(m => {
      const why = D.esc(I.t('bs.dx.why.label', { metric: m.label }));
      return `<div class="metric${m.tone ? ` ${m.tone}` : ''}">${D.esc(m.label)}<b data-k="${m.k}">${m.fmt(m.value)}</b>${D.esc(m.sub)}` +
        `<details class="why" data-why="${m.k}"${whyOpen.has(m.k) ? ' open' : ''}><summary aria-label="${why}" title="${why}"><span aria-hidden="true">?</span></summary><p>${D.esc(I.t(`bs.dx.why.${m.k}`))}</p></details></div>`;
    }).join('');
    $('metrics').querySelectorAll('b[data-k]').forEach(el => {
      const m = items.find(x => x.k === el.dataset.k);
      if (X.ease) X.ease(el, settled ? lastMetric[m.k] : undefined, m.value, m.fmt);
      lastMetric[m.k] = m.value;
    });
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
    // The crosshair, the sun and the moon live in a separate layer over the chart: the chart's own SVG is left as drawn.
    if (X.scrub) {
      X.scrub($('day-wrap'), {
        svg: $('day-chart'), steps: M.STEPS, yMax, start: r.peakStep, sky: true, label: I.t('bs.dx.cross.label'), row: dayRow(r),
        dots: [...r.current.map((p, i) => ({ color: COLORS[i], values: p, r: 3 })), { color: 'var(--ink)', values: r.group, r: 3.8 }],
      });
    }
    // Company entries are real buttons, so the linked highlight can be reached and toggled from the keyboard and by touch.
    $('legend').innerHTML = names(r).map((n, i) => `<button type="button" class="lg"><span class="swatch" style="background:${COLORS[i]}"></span>${D.esc(n)}</button>`).join('') +
      `<span><span class="swatch" style="background:var(--ink);height:4px"></span>${I.t('bs.demo.legend.after')}</span>` +
      `<span style="color:var(--muted)"><span class="swatch dashed"></span>${I.t('bs.demo.legend.before')}</span>` +
      `<span style="color:var(--warn)"><span class="swatch dashed"></span>${I.t('bs.demo.legend.limit')}</span>`;
    // When everything fits, say so calmly in words (the simulation layer's chip is the visual cue): headroom plus the reminder that the limit is only assumed.
    const note = $('limit-note');
    if (r.maxExcess <= 1e-9) {
      note.className = 'note fit';
      note.innerHTML = `<span><strong>${D.esc(I.t('bs.demo.limitWithin'))}</strong> ${D.esc(I.t('bs.dx.fit.body', { kw: I.num(r.peak), time: I.digits(r.peakTime), room: I.num(r.cap - r.peak) }))}</span>`;
    } else {
      note.className = 'note';
      note.textContent = limitSentence(r);
    }
  }

  // What the crosshair reads out for one quarter hour: the group, its position against the limit, and each company.
  function dayRow(r) {
    return step => {
      const g = r.group[step], over = g - r.cap, label = names(r);
      const state = over > 1e-9 ? I.t('bs.dx.cross.over', { kw: I.num(over) }) : I.t('bs.dx.cross.under', { kw: I.num(-over) });
      const list = label.map((n, i) => I.t('bs.dx.cross.item', { name: n, kw: I.num(r.current[i][step]) })).join(I.t('bs.dx.sep'));
      return {
        time: range(step),
        head: { color: 'var(--ink)', label: I.t('bs.dx.cross.group'), value: `${I.num(g)} kW` },
        state: { text: state, over: over > 1e-9 },
        note: Math.abs(r.original[step] - g) > 1e-9 ? I.t('bs.dx.cross.before', { kw: I.num(r.original[step]) }) : null,
        items: label.map((n, i) => ({ color: COLORS[i], name: n, value: `${I.num(r.current[i][step])} kW` })),
        sentence: I.t('bs.dx.cross.say', { time: range(step), kw: I.num(g), state, list }),
      };
    };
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
    // Checkable, so it may be said aloud: both columns really do add up to the group charge, cent for cent.
    const sums = ['energy', 'peak'].map(k => r.allocation[k].cents.reduce((a, b) => a + b, 0));
    reconciledText = hasRate && r.totalCents > 0 && sums.every(s => s === r.totalCents) ? I.t('bs.dx.reconciled', { total: I.money(r.totalCents) }) : '';
    $('separate-note').textContent = hasRate
      ? I.t('bs.demo.separate.rate', { sumKw: I.num(r.sumCompanyPeaks), separate: I.money(r.separateCents), lowerKw: I.num(r.sumCompanyPeaks - r.peak), difference: I.money(r.separateCents - r.totalCents) })
      : I.t('bs.demo.separate.noRate', { sumKw: I.num(r.sumCompanyPeaks), kw: I.num(r.peak) });
  }

  function renderFlexStatus(r) {
    const f = r.flex;
    let text;
    if (f.error) {
      text = I.t('bs.demo.flex.notMoved', { reason: errorText(f.errorCode, null, f.error) });
    } else {
      const vars = { name: names(r)[f.company], kw: I.num(f.perStepKw), from: time(f.from), to: time(f.to), start: time(f.target), end: time(f.target + f.length), available: I.num(f.availableKw) };
      text = f.limited ? I.t('bs.demo.flex.movedLimited', vars) : I.t('bs.demo.flex.moved', vars);
    }
    $('flex-status').textContent = text;
    return text;
  }

  // Invalid input is named next to the field (not by colour alone) and the offending fields say so to assistive tech.
  function renderStates(r) {
    const rate = $('rate');
    const bad = !!(rate.validity && rate.validity.badInput) || (rate.value.trim() !== '' && M.parseRate(rate.value) === null);
    $('rate-help').textContent = bad ? I.t('bs.dx.rate.bad') : '';
    rate.setAttribute('aria-invalid', String(bad));
    const flexBad = !!r.flex.error;
    ['flex-from', 'flex-to', 'flex-target'].forEach(id => $(id).setAttribute('aria-invalid', String(flexBad)));
    $('flex-status').classList.toggle('is-error', flexBad);
    $('flex-fix').hidden = !flexBad;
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
    const yMax = Math.max(...mw) * 1.1;
    D.chart($('context-chart'), {
      steps: 96, yMax, unit: 'MW', xTicks: D.hourTicks(), height: 240,
      series: [{ values: mw, color: 'var(--accent)', width: 2.4 }],
      markers: [{ at, value: peak, color: 'var(--accent)', label: I.t('bs.demo.context.marker', { mw: I.num(peak), time: time(at) }) }],
      title: I.t('bs.demo.context.title', { place: m.name }),
    });
    $('context-note').textContent = I.t('bs.demo.context.note', {
      place: m.name, profile: $('profile').selectedOptions[0].textContent, mw: I.num(m.peak_consumption_kw / 1000), date: I.digits(m.peak_consumption_at),
    });
    if (X.scrub) {
      X.scrub($('ctx-wrap'), {
        svg: $('context-chart'), steps: 96, yMax, start: at, label: I.t('bs.dx.cross.label'),
        row: step => ({
          time: range(step), head: { color: 'var(--accent)', label: m.name, value: `${I.num(mw[step])} MW` }, state: null, note: null, items: [],
          sentence: I.t('bs.dx.cross.ctx', { time: range(step), mw: I.num(mw[step]), place: m.name }),
        }),
        dots: [{ color: 'var(--accent)', values: mw, r: 3.6 }],
      });
    }
    if (settled && hooks.changed) hooks.changed();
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
    const flexText = renderFlexStatus(result);
    renderStates(result);
    renderChecks(result);
    if (settled) {
      // One calm sentence once the inputs stop changing, instead of a live region that chatters on every slider tick.
      if (X.announce) X.announce(`${I.t('bs.dx.sr.peak', { kw: I.num(result.peak), time: I.digits(result.peakTime) })} ${limitSentence(result)}${result.flex.error ? ` ${flexText}` : ''}${reconciledText ? ` ${reconciledText}` : ''}`);
      if (hooks.changed) hooks.changed();
    }
  }

  // One loader for the file button and for a file dropped on the page. Nothing leaves the browser.
  async function loadFile(file) {
    if (!file) return;
    let short;
    try {
      if (file.size > 1048576) throw Object.assign(new Error('file too large'), { tooBig: true });
      uploaded = M.parseCsv(await file.text());
      const option = $('scenario').querySelector('option[value=uploaded]');
      option.disabled = false;
      $('scenario').value = 'uploaded';
      $('flex-company').value = '0';
      short = I.t('bs.demo.csv.loaded', { count: I.digits(uploaded.names.length), file: file.name });
    } catch (err) {
      short = I.t('bs.demo.csv.notLoaded', { reason: err.tooBig ? I.t('bs.dx.csv.tooBig') : errorText(err.code, err.params, err.message) });
    }
    $('csv-status').textContent = short;
    if (X.toast) X.toast(short);
    render();
  }
  $('csv').addEventListener('change', event => loadFile(event.target.files[0]));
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

  // The example window is the one the model ships with; this is the way back from an invalid time window.
  $('flex-fix').addEventListener('click', () => {
    const d = M.DEFAULT_FLEX;
    $('flex-from').value = String(d.from);
    $('flex-to').value = String(d.to);
    $('flex-target').value = String(d.target);
    render();
  });
  // "Why?" boxes stay open across recalculations.
  $('metrics').addEventListener('toggle', event => {
    const box = event.target;
    if (box && box.dataset && box.dataset.why) { if (box.open) whyOpen.add(box.dataset.why); else whyOpen.delete(box.dataset.why); }
  }, true);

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

  // The inputs as text, for the shareable link, the remembered settings and "start over". Company comes last:
  // its list depends on the chosen profiles.
  const FIELD = { scenario: 'scenario', cap: 'cap', rate: 'rate', share: 'fraction', company: 'flex-company', from: 'flex-from', to: 'flex-to', target: 'flex-target', kw: 'flex-kw', muni: 'muni', profile: 'profile' };
  const DEFAULTS = Object.freeze({
    scenario: 'complementary', cap: '160', rate: '', share: '50', company: String(M.DEFAULT_FLEX.company), from: String(M.DEFAULT_FLEX.from),
    to: String(M.DEFAULT_FLEX.to), target: String(M.DEFAULT_FLEX.target), kw: String(M.DEFAULT_FLEX.kw), muni: 'Emmen', profile: 'winter_weekday',
  });
  const read = () => Object.fromEntries(Object.entries(FIELD).map(([key, id]) => [key, String($(id).value).trim()]));
  function apply(values) {
    Object.entries(values).forEach(([key, value]) => { if (FIELD[key] && key !== 'company') $(FIELD[key]).value = value; });
    render();
    if (values.company !== undefined && Number(values.company) < scenario().names.length) $('flex-company').value = values.company;
    render();
    renderContext();
  }
  const api = {
    read, apply, loadFile, defaults: DEFAULTS,
    allowed: { municipalities: DATA.municipalities.map(m => m.name), profiles: [...$('profile').options].map(o => o.value) },
  };
  hooks = (X.init && X.init(api)) || {};
  render();
  renderContext();
  settled = true;
  if (hooks.changed) hooks.changed();
  window.BuurtDemo = { get result() { return result; }, get inputs() { return inputs; }, render, read, apply };
})();
