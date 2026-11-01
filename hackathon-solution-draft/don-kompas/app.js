(function () {
  'use strict';
  window.Draft.i18n.start();
  const I = window.Draft.i18n;
  const M = window.DonModel, D = window.Draft, DATA = window.DON_DATA;
  const $ = id => document.getElementById(id);
  const num = (v, d = 2) => I.num(v, d);
  // Hours and 0-10 scores as entered (12, 2.5), in the page's digits and decimal mark.
  const plain = v => new Intl.NumberFormat(I.locale, { maximumFractionDigits: 2, useGrouping: false }).format(Number(v));
  const pct = weight => I.pct(weight / 100, 0); // weights are stored as 0..100
  const hours = h => I.t('dk.model.hours', { h });
  const COLORS = ['#1f5e4f', '#7c3aed', '#d35f24', '#2563eb', '#be185d', '#0f8b84', '#b8860b', '#4b5563'];
  const label = ids => (ids.length ? ids.join(' + ') : I.t('dk.model.nothing'));
  // The example names are translated while they still read as the English default; a typed name is shown as typed.
  const DEFAULT_NAME = Object.fromEntries(M.EXAMPLE.map(p => [p.id, p.name]));
  const defaultShown = id => I.t(`dk.model.package.${id}`, null, DEFAULT_NAME[id]);
  const shownName = p => (DEFAULT_NAME[p.id] !== undefined && p.name === DEFAULT_NAME[p.id] ? defaultShown(p.id) : p.name);
  let packages = M.example();
  let result = null;

  // Validation errors and exclusion reasons come from the model as codes; the English sentence is the fallback.
  function errorText(error, english) {
    const p = error.params || {};
    const vars = { ...p };
    if (Array.isArray(p.path)) vars.path = p.path.join(' → ');
    ['position', 'min', 'max'].forEach(k => { if (k in p) vars[k] = num(p[k], 0); });
    return I.t(`dk.model.error.${error.code}`, vars, english);
  }
  function reasonText(reason, english) {
    const vars = { ...reason.params };
    if ('over' in vars) vars.over = plain(vars.over);
    return I.t(`dk.model.reason.${reason.code}`, vars, english);
  }

  function renderPackageTable() {
    $('packages').innerHTML = `<thead><tr><th>${I.t('dk.demo.th.id')}</th><th class="left">${I.t('dk.demo.th.workPackage')}</th><th>${I.t('dk.demo.th.crewHours')}</th><th>${I.t('dk.demo.th.social')}</th><th>${I.t('dk.demo.th.ready')}</th><th class="left">${I.t('dk.demo.th.requires')}</th><th>${I.t('dk.demo.th.open')}</th><th></th></tr></thead><tbody>` +
      packages.map((p, i) => {
        const id = { id: p.id };
        return `<tr><td>${p.id}</td>
        <td class="left"><input type="text" data-k="name" value="${D.esc(shownName(p))}" aria-label="${D.esc(I.t('dk.demo.aria.name', id))}"></td>
        <td><input type="number" data-k="hours" min="0" step="1" value="${p.hours}" aria-label="${D.esc(I.t('dk.demo.aria.hours', id))}"></td>
        <td><input type="number" data-k="social" min="0" max="10" step="0.5" value="${p.social}" aria-label="${D.esc(I.t('dk.demo.aria.social', id))}"></td>
        <td><input type="number" data-k="ready" min="0" max="10" step="0.5" value="${p.ready}" aria-label="${D.esc(I.t('dk.demo.aria.ready', id))}"></td>
        <td class="left"><input type="text" data-k="requires" value="${D.esc(p.requires.join(', '))}" aria-label="${D.esc(I.t('dk.demo.aria.requires', id))}" placeholder="${D.esc(I.t('dk.demo.requiresPlaceholder'))}"></td>
        <td><input type="checkbox" data-k="open" ${p.open ? 'checked' : ''} aria-label="${D.esc(I.t('dk.demo.aria.open', id))}"></td>
        <td><button class="ghost" type="button" data-remove="${i}" aria-label="${D.esc(I.t('dk.demo.aria.remove', id))}">${I.t('dk.demo.remove')}</button></td></tr>`;
      }).join('') + '</tbody>';
    $('add').disabled = packages.length >= M.MAX_PACKAGES;
  }

  function readPackageTable() {
    packages = [...$('packages').querySelectorAll('tbody tr')].map((tr, i) => {
      const field = k => tr.querySelector(`[data-k="${k}"]`);
      const number = k => (field(k).value.trim() === '' ? NaN : Number(field(k).value));
      const id = packages[i].id;
      const typed = field('name').value;
      // An untouched example name is kept in English internally, so the JSON export stays language-neutral.
      const name = DEFAULT_NAME[id] !== undefined && typed === defaultShown(id) ? DEFAULT_NAME[id] : typed;
      return { id, name, hours: number('hours'), social: number('social'), ready: number('ready'),
        requires: field('requires').value.toUpperCase().split(/[\s,;+،؛]+/).filter(Boolean), open: field('open').checked };
    });
  }

  function renderSelected(r) {
    const byId = Object.fromEntries(r.packages.map(p => [p.id, p]));
    const rows = r.contributions.map(c => `<tr><td>${c.id} · <bdi>${D.esc(shownName(c))}</bdi></td><td>${hours(num(c.hours, 0))}</td><td><span class="bar s" style="width:${8 * c.social}px"></span> ${num(c.social)}</td><td><span class="bar r" style="width:${8 * c.ready}px"></span> ${num(c.ready)}</td><td>${num(c.social + c.ready)}</td></tr>`).join('');
    $('selected').innerHTML = `<p><strong style="font-size:22px">${label(r.best.ids)}</strong><br><span class="note">${I.t('dk.demo.selectedMeta', { hours: num(r.best.hours, 0), budget: num(r.budget, 0), score: num(r.best.score) })}</span></p>` +
      (r.best.ids.length ? `<div class="table-scroll"><table><thead><tr><th>${I.t('dk.demo.th.package')}</th><th>${I.t('dk.demo.th.hours')}</th><th>${I.t('dk.demo.th.fromSocial')}</th><th>${I.t('dk.demo.th.fromReady')}</th><th>${I.t('dk.demo.th.score')}</th></tr></thead><tbody>${rows}</tbody></table></div>` : `<p>${I.t('dk.demo.noneFits')}</p>`) +
      (r.best.ids.some(id => byId[id].open) ? `<p class="warn-box">${I.t('dk.demo.openIncluded')}</p>` : '');
    const ru = r.runnerUp;
    if (!ru) {
      $('runner-up').innerHTML = `<p>${I.t('dk.demo.noRunnerUp')}</p>`;
      return;
    }
    const gap = r.best.score - ru.score;
    const meta = { hours: num(ru.hours, 0), score: num(ru.score), diff: num(gap) };
    // Signed IDs (−B, +D) read left to right in every language.
    const diff = [...r.best.ids.filter(id => !ru.ids.includes(id)).map(id => `−${id}`), ...ru.ids.filter(id => !r.best.ids.includes(id)).map(id => `+${id}`)];
    $('runner-up').innerHTML = `<p><strong style="font-size:22px">${label(ru.ids)}</strong><br><span class="note">${Math.abs(gap) < 1e-9 ? I.t('dk.demo.runnerMetaTie', meta) : I.t('dk.demo.runnerMeta', meta)}</span></p>
         <p class="note">${I.t('dk.demo.differsBy', { list: diff.length ? `<bdi dir="ltr">${diff.join(', ')}</bdi>` : I.t('dk.model.nothing') })}</p>`;
  }

  function renderTimeline(r) {
    const keys = [...new Set(r.segments.map(s => s.key))];
    const color = key => COLORS[keys.indexOf(key) % COLORS.length];
    const span = s => ({ ids: label(s.ids), from: num(s.from, 1), to: num(s.to, 1) });
    // The bands are a flex row, so they mirror in right-to-left pages; the marker uses the same logical edge.
    $('timeline').innerHTML = r.segments.map(s => `<div class="seg" style="width:${s.to - s.from}%;background:${color(s.key)}" title="${D.esc(I.t('dk.demo.segTitle', span(s)))}">${s.to - s.from > 9 ? label(s.ids) : ''}</div>`).join('') +
      `<div class="now" style="inset-inline-start:calc(${r.weight}% - 1px)"><span>${pct(r.weight)}</span></div>`;
    $('timeline').setAttribute('aria-label', r.segments.map(s => I.t('dk.demo.segAria', span(s))).join(I.t('dk.model.sep.clause')));
    const parts = r.segments.map(s => I.t('dk.demo.segPart', span(s)));
    $('segments').innerHTML = [
      r.segments.length === 1 ? I.t('dk.demo.segSingle', { part: parts[0] }) : `${parts.join(I.t('dk.model.sep.clause'))}.`,
      r.stableRange ? I.t('dk.demo.stable', { from: num(r.stableRange[0], 1), to: num(r.stableRange[1], 1) }) : '',
      I.t('dk.demo.tieRule'),
    ].filter(Boolean).join(' ');
  }

  function renderAll(r) {
    const counts = Object.entries(r.reasonCountsByCode).map(([code, n]) => `${I.t(`dk.model.kind.${code}`).toLocaleLowerCase(I.locale)}: ${num(n, 0)}`).join(I.t('dk.model.sep.list'));
    $('all-summary').textContent = I.t('dk.demo.allSummary', { considered: num(r.considered, 0), feasible: num(r.feasible.length, 0), counts: counts || I.t('dk.model.none') });
    const sorted = [...r.feasible, ...r.all.filter(s => !s.feasible).sort((a, b) => b.score - a.score)];
    const status = s => {
      if (s.key === r.best.key) return I.t('dk.demo.status.selected');
      if (s.feasible) return I.t('dk.demo.status.feasible');
      return D.esc(s.reasonCodes.map((c, i) => reasonText(c, s.reasons[i])).join(I.t('dk.model.sep.clause')));
    };
    $('all').innerHTML = `<thead><tr><th class="left">${I.t('dk.demo.th.packages')}</th><th>${I.t('dk.demo.th.crewHours')}</th><th>${I.t('dk.demo.th.score')}</th><th class="left">${I.t('dk.demo.th.status')}</th></tr></thead><tbody>` +
      sorted.map(s => `<tr class="${s.key === r.best.key ? 'chosen' : s.feasible ? '' : 'infeasible'}"><td class="left">${label(s.ids)}</td><td>${num(s.hours, 0)}</td><td>${num(s.score)}</td><td class="left">${status(s)}</td></tr>`).join('') + '</tbody>';
  }

  function renderChecks(r) {
    const chosen = r.packages.filter(p => r.best.ids.includes(p.id));
    const items = [
      [r.feasible.every(s => s.score <= r.best.score + 1e-9), I.t('dk.demo.check.best', { n: num(r.feasible.length, 0) })],
      [r.best.hours <= r.budget, I.t('dk.demo.check.budget')],
      [chosen.every(p => p.requires.every(q => r.best.ids.includes(q))), I.t('dk.demo.check.prereq')],
      [r.allowOpen || chosen.every(p => !p.open), r.allowOpen ? I.t('dk.demo.check.openAssumed') : I.t('dk.demo.check.openOut')],
      [r.all.every(s => s.feasible === (s.reasons.length === 0)), I.t('dk.demo.check.reasons')],
    ];
    $('checks').innerHTML = items.map(([ok, text]) => `<li class="${ok ? 'pass' : 'fail'}">${text}</li>`).join('');
  }

  // Station values are quoted exactly as published (Dutch terms, Latin digits); <bdi> keeps them intact in Farsi.
  function renderStations() {
    const prov = $('province').value, q = $('search').value.trim().toLowerCase();
    const cell = value => `<bdi>${D.esc(value)}</bdi>`;
    const rows = DATA.stations.filter(s => (!prov || s.province === prov) && (!q || `${s.station_name} ${s.planned_measure} ${s.bottleneck_id_afname}`.toLowerCase().includes(q)));
    $('stations').innerHTML = `<thead><tr><th class="left">${I.t('dk.demo.th.station')}</th><th class="left">${I.t('dk.demo.province')}</th><th>${I.t('dk.demo.th.firstDeficit')}</th><th>${I.t('dk.demo.th.mwThen')}</th><th>${I.t('dk.demo.th.mw2035')}</th><th class="left">${I.t('dk.demo.th.scarcity')}</th><th class="left">${I.t('dk.demo.th.investment')}</th><th class="left">${I.t('dk.demo.th.measure')}</th></tr></thead><tbody>` +
      rows.map(s => `<tr><td class="left">${cell(s.station_name)} <span class="note">${cell(s.bottleneck_id_afname)}</span></td><td class="left">${cell(s.province)}</td><td>${cell(s.first_year_km_afname)}</td><td>${cell(s.deficit_1st_yr_km_afname_mw)}</td><td>${cell(s.deficit_2035_km_afname_mw)}</td><td class="left">${cell(s.enexis_scarcity_afname)} / ${cell(s.tennet_scarcity_afname)}</td><td class="left">${cell(s.investment_status)} · ${cell(s.joint_ibn_year)}</td><td class="left">${cell(s.planned_measure)}</td></tr>`).join('') +
      `</tbody><tfoot><tr><td class="left note" colspan="8">${I.t('dk.demo.stationsFoot', { shown: num(rows.length, 0), total: num(DATA.stations.length, 0) })}</td></tr></tfoot>`;
  }

  // The Markdown brief follows the page language; the JSON export below stays in English and machine formats.
  function brief(r) {
    const counts = Object.entries(r.reasonCountsByCode).map(([code, n]) => `${I.t(`dk.model.kind.${code}`)}: ${num(n, 0)}`).join(I.t('dk.model.sep.clause'));
    const head = [I.t('dk.demo.th.id'), I.t('dk.demo.th.package'), I.t('dk.demo.th.crewHours'), I.t('dk.demo.th.social'), I.t('dk.demo.th.ready'), I.t('dk.demo.th.requires'), I.t('dk.demo.th.open')];
    const lines = [
      `# ${I.t('dk.demo.brief.title')}`, '',
      I.t('dk.demo.brief.exported', { date: I.digits(new Date().toISOString().slice(0, 10)) }), '',
      `## ${I.t('dk.demo.brief.lens')}`,
      `- ${I.t('dk.demo.brief.budget', { h: plain(r.budget) })}`, `- ${I.t('dk.demo.brief.weight', { weight: pct(r.weight), rest: pct(100 - r.weight) })}`,
      `- ${r.allowOpen ? I.t('dk.demo.brief.openAssumed') : I.t('dk.demo.brief.openKept')}`, '',
      `## ${I.t('dk.demo.brief.packages')}`, '', `| ${head.join(' | ')} |`, `|${head.map(() => '---').join('|')}|`,
      ...r.packages.map(p => `| ${p.id} | ${shownName(p).replace(/\|/g, '/')} | ${plain(p.hours)} | ${plain(p.social)} | ${plain(p.ready)} | ${p.requires.join(', ') || '—'} | ${p.open ? I.t('dk.demo.brief.yes') : I.t('dk.demo.brief.no')} |`), '',
      `## ${I.t('dk.demo.brief.selected', { ids: label(r.best.ids) })}`, I.t('dk.demo.brief.selectedMeta', { hours: plain(r.best.hours), budget: plain(r.budget), score: num(r.best.score) }), '',
      r.runnerUp ? I.t('dk.demo.brief.runnerUp', { ids: label(r.runnerUp.ids), hours: plain(r.runnerUp.hours), score: num(r.runnerUp.score) }) : I.t('dk.demo.noRunnerUp'), '',
      `## ${I.t('dk.demo.brief.change')}`,
      ...r.segments.map(s => `- ${I.t('dk.demo.brief.segment', { ids: label(s.ids), from: num(s.from, 1), to: num(s.to, 1) })}`), '',
      `## ${I.t('dk.demo.brief.checked')}`, I.t('dk.demo.brief.checkedLine', { considered: num(r.considered, 0), feasible: num(r.feasible.length, 0), counts: counts || I.t('dk.model.none') }), '',
      `## ${I.t('dk.demo.brief.assumptions')}`,
      `- ${I.t('dk.demo.brief.assume.1')}`,
      `- ${I.t('dk.demo.brief.assume.2')}`,
      `- ${I.t('dk.demo.brief.assume.3')}`,
    ];
    return lines.join('\n') + '\n';
  }

  function render() {
    $('budget-out').textContent = hours(num(Number($('budget').value), 0));
    $('weight-out').textContent = pct(Number($('weight').value));
    result = M.evaluate({ packages, budget: Number($('budget').value), weight: Number($('weight').value), allowOpen: $('open').checked });
    const bad = result.errors.length > 0;
    $('errors').hidden = !bad;
    $('errors').innerHTML = bad ? `<strong>${I.t('dk.demo.fixFirst')}</strong><ul class="plain">${result.errorCodes.map((e, i) => `<li>${D.esc(errorText(e, result.errors[i]))}</li>`).join('')}</ul>` : '';
    $('results').hidden = bad;
    ['export-md', 'export-json'].forEach(id => { $(id).disabled = bad; });
    if (bad) { $('checks').innerHTML = ''; return; }
    renderSelected(result);
    renderTimeline(result);
    renderAll(result);
    renderChecks(result);
  }

  $('packages').addEventListener('input', () => { readPackageTable(); render(); });
  $('packages').addEventListener('click', event => {
    const button = event.target.closest('[data-remove]');
    if (!button) return;
    readPackageTable();
    const [removed] = packages.splice(Number(button.dataset.remove), 1);
    packages.forEach(p => { p.requires = p.requires.filter(q => q !== removed.id); });
    renderPackageTable();
    render();
  });
  $('add').addEventListener('click', () => {
    readPackageTable();
    const id = M.IDS.find(x => !packages.some(p => p.id === x));
    if (!id) return;
    packages.push({ id, name: I.t('dk.demo.newPackage'), hours: 10, social: 5, ready: 5, requires: [], open: false });
    renderPackageTable();
    render();
  });
  $('reset').addEventListener('click', () => { packages = M.example(); renderPackageTable(); render(); });
  ['budget', 'weight', 'open'].forEach(id => $(id).addEventListener('input', render));
  ['province', 'search'].forEach(id => $(id).addEventListener('input', renderStations));
  $('export-md').addEventListener('click', () => D.download('don-kompas-brief.md', brief(result), 'text/markdown'));
  $('export-json').addEventListener('click', () => D.download('don-kompas-result.json', JSON.stringify({
    draft: 'DON-Kompas solution draft', exported: new Date().toISOString(),
    inputs: { packages: result.packages, budget: result.budget, weight: result.weight, open_conditions_assumed_resolved: result.allowOpen },
    results: { selected: result.best, runner_up: result.runnerUp, contributions: result.contributions, segments: result.segments, considered: result.considered, feasible: result.feasible.length, reason_counts: result.reasonCounts },
  }, null, 2), 'application/json'));
  const src = DATA.source;
  $('sources').innerHTML = [
    I.t('dk.demo.src.context', { title: `<bdi>${D.esc(src.title)}</bdi>`, primary: `<bdi>${D.esc(src.primary_source)}</bdi>`, date: `<bdi>${D.esc(src.reference_date)}</bdi>`, file: D.esc(src.file), sha: D.esc(src.sha256.slice(0, 16)) }),
    I.t('dk.demo.src.packages'),
    I.t('dk.demo.src.status'),
  ].map(text => `<p>${text}</p>`).join('\n    ');
  renderPackageTable();
  render();
  renderStations();
  window.DonDemo = { get result() { return result; }, get packages() { return packages; }, render };
})();
