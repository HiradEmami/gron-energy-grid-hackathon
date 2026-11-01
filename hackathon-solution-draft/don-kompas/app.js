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
  // Band colours, each at least 4.5:1 against the white label.
  const COLORS = ['#1f5e4f', '#7c3aed', '#b8480f', '#2563eb', '#be185d', '#0b7a74', '#8a6508', '#4b5563'];
  const label = ids => (ids.length ? ids.join(' + ') : I.t('dk.model.nothing'));
  // The example names are translated while they still read as the English default; a typed name is shown as typed.
  const DEFAULT_NAME = Object.fromEntries(M.EXAMPLE.map(p => [p.id, p.name]));
  const defaultShown = id => I.t(`dk.model.package.${id}`, null, DEFAULT_NAME[id]);
  const shownName = p => (DEFAULT_NAME[p.id] !== undefined && p.name === DEFAULT_NAME[p.id] ? defaultShown(p.id) : p.name);
  let packages = M.example();
  let result = null;
  const clone = list => list.map(p => ({ ...p, requires: p.requires.slice() }));
  const emit = (name, detail) => document.dispatchEvent(new CustomEvent(name, { detail }));

  // Small shapes tell the reasons apart without colour: a prerequisite arrow, a dashed open-condition ring, an hourglass, a tick.
  const STROKE = 'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"';
  const svgIcon = (name, body) => `<svg class="ico ico-${name}" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false">${body}</svg>`;
  const ICON = {
    missing_prerequisite: svgIcon('needs', `<path ${STROKE} d="M2.5 8h9M8 4.5 11.5 8 8 11.5"/>`),
    open_condition: svgIcon('open', `<circle ${STROKE} cx="8" cy="8" r="5.6" stroke-dasharray="2.4 2.2"/><circle cx="8" cy="8" r="1.3" fill="currentColor"/>`),
    over_budget: svgIcon('budget', `<path ${STROKE} d="M4.5 2.5h7M4.5 13.5h7M5.5 2.5c0 3 5 3.5 5 5.5s-5 2.5-5 5.5"/>`),
    chosen: svgIcon('chosen', `<path ${STROKE} d="M3 8.5 6.5 12 13 4.5"/>`),
  };
  // Package colours match the slide deck; the label sits on a calm background so contrast holds in both themes.
  const PKG_COLOR = { A: 'var(--c1)', B: 'var(--c3)', C: 'var(--c2)', D: 'var(--c4)', E: 'var(--c5)', F: 'var(--c6)', G: 'var(--c8)', H: 'var(--c7)' };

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
    $('packages').innerHTML = `<thead><tr><th>${I.t('dk.demo.th.id')}</th><th class="left">${I.t('dk.demo.th.workPackage')}</th><th>${I.t('dk.demo.th.crewHours')}</th><th>${I.t('dk.demo.th.social')}</th><th>${I.t('dk.demo.th.ready')}</th><th class="left">${ICON.missing_prerequisite} ${I.t('dk.demo.th.requires')}</th><th>${ICON.open_condition} ${I.t('dk.demo.th.open')}</th><th></th></tr></thead><tbody>` +
      packages.map((p, i) => {
        const id = { id: p.id };
        return `<tr data-id="${p.id}"><td>${p.id}</td>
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

  // The chosen set as a share of the budget: one segment per package, the hatched rest is unused.
  function budgetViz(r, byId) {
    if (!r.best.ids.length || !(r.budget > 0)) return '';
    const rest = +(r.budget - r.best.hours).toFixed(2);
    const parts = r.best.ids.map(id => `${id} ${hours(plain(byId[id].hours))}`).join(I.t('dk.model.sep.list'));
    const segs = r.best.ids.map(id => `<span class="bseg" data-bar="${id}" style="width:${100 * byId[id].hours / r.budget}%;--pc:${PKG_COLOR[id] || 'var(--c7)'}" title="${D.esc(`${id} · ${shownName(byId[id])} · ${hours(plain(byId[id].hours))}`)}"><b>${id}</b> ${hours(plain(byId[id].hours))}</span>`).join('');
    return `<div class="budget-viz" role="img" aria-label="${D.esc(I.t('dk.delight.budgetAria', { used: plain(r.best.hours), budget: plain(r.budget), parts }))}">${segs}</div>` +
      `<div class="bscale" aria-hidden="true"><span>${hours(plain(0))}</span><span>${hours(plain(r.budget))}</span></div>` +
      `<p class="note spare">${rest > 0 ? I.t('dk.delight.spare', { rest: plain(rest) }) : I.t('dk.delight.spareNone')}</p>`;
  }

  // Nothing fits: say what the smallest valid set needs, and offer to set the budget there.
  function raiseHint(r) {
    const only = r.all.filter(s => s.ids.length && s.reasonCodes.length && s.reasonCodes.every(c => c.code === 'over_budget'));
    if (!only.length) return '';
    const need = Math.min(...only.map(s => s.hours));
    const top = Math.ceil(need);
    return `<div class="info-box"><p>${I.t('dk.delight.raiseTo', { hours: plain(need) })}</p>` +
      (top <= Number($('budget').max) ? `<button type="button" class="ghost" data-set-budget="${top}">${I.t('dk.delight.raiseBtn', { hours: hours(plain(top)) })}</button>` : '') + '</div>';
  }

  function renderSelected(r) {
    const byId = Object.fromEntries(r.packages.map(p => [p.id, p]));
    const rows = r.contributions.map(c => `<tr><td>${c.id} · <bdi>${D.esc(shownName(c))}</bdi></td><td>${hours(num(c.hours, 0))}</td><td><span class="bar s" style="width:${8 * c.social}px"></span> ${num(c.social)}</td><td><span class="bar r" style="width:${8 * c.ready}px"></span> ${num(c.ready)}</td><td>${num(c.social + c.ready)}</td></tr>`).join('');
    // Each budget segment grows from where it was (or from nothing) to where it is now.
    const before = {};
    $('selected').querySelectorAll('[data-bar]').forEach(el => { before[el.dataset.bar] = el.style.width; });
    $('selected').innerHTML = `<p><strong style="font-size:22px">${label(r.best.ids)}</strong><br><span class="note">${I.t('dk.demo.selectedMeta', { hours: num(r.best.hours, 0), budget: num(r.budget, 0), score: num(r.best.score) })}</span></p>` +
      budgetViz(r, byId) +
      (r.best.ids.length ? `<div class="table-scroll"><table><thead><tr><th>${I.t('dk.demo.th.package')}</th><th>${I.t('dk.demo.th.hours')}</th><th>${I.t('dk.demo.th.fromSocial')}</th><th>${I.t('dk.demo.th.fromReady')}</th><th>${I.t('dk.demo.th.score')}</th></tr></thead><tbody>${rows}</tbody></table></div>` : `<p>${I.t('dk.demo.noneFits')}</p>${raiseHint(r)}`) +
      (r.best.ids.some(id => byId[id].open) ? `<p class="warn-box">${I.t('dk.demo.openIncluded')}</p>` : '');
    $('selected').querySelectorAll('[data-bar]').forEach(el => {
      const to = el.style.width;
      el.style.width = before[el.dataset.bar] || '0%';
      void el.offsetWidth; // flush, so the width change is animated
      el.style.width = to;
    });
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
    // The bands sit in their own clipped row, so the weight marker and its label can reach outside the bar.
    $('timeline').innerHTML = `<div class="bands">${r.segments.map(s => `<div class="seg" data-ids="${s.key}" style="width:${s.to - s.from}%;background:${color(s.key)}" title="${D.esc(I.t('dk.demo.segTitle', span(s)))}">${s.to - s.from > 9 ? label(s.ids) : ''}</div>`).join('')}</div>` +
      `<div class="now" style="inset-inline-start:calc(${r.weight}% - 1px)"><span>${pct(r.weight)}</span></div>`;
    // The bar is a slider (delight.js adds the keys): its value is the weight, its text says which set wins there.
    $('timeline').setAttribute('aria-valuenow', String(r.weight));
    $('timeline').setAttribute('aria-valuetext', I.t('dk.delight.timelineValue', { weight: pct(r.weight), ids: label(r.best.ids) }));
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
      if (s.key === r.best.key) return `${ICON.chosen} ${I.t('dk.demo.status.selected')}`;
      if (s.feasible) return I.t('dk.demo.status.feasible');
      // Each reason carries its own small shape, so a missing prerequisite never looks like an open condition.
      const why = s.reasonCodes.map((c, i) => `<span class="why">${ICON[c.code] || ''} ${D.esc(reasonText(c, s.reasons[i]))}</span>`).join(I.t('dk.model.sep.clause'));
      return `${why} <button type="button" class="why-btn ghost" data-why="${s.key}" aria-expanded="false" aria-label="${D.esc(I.t('dk.delight.whyAria', { ids: label(s.ids) }))}">${I.t('dk.delight.why')}</button>`;
    };
    $('all').innerHTML = `<thead><tr><th class="left">${I.t('dk.demo.th.packages')}</th><th>${I.t('dk.demo.th.crewHours')}</th><th>${I.t('dk.demo.th.score')}</th><th class="left">${I.t('dk.demo.th.status')}</th></tr></thead><tbody>` +
      sorted.map(s => `<tr data-ids="${s.key}" class="${s.key === r.best.key ? 'chosen' : s.feasible ? '' : 'infeasible'}"><td class="left">${label(s.ids)}</td><td>${num(s.hours, 0)}</td><td>${num(s.score)}</td><td class="left">${status(s)}</td></tr>`).join('') + '</tbody>';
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
    // The sum-up is only warm when it is true: it counts the checks above.
    const held = items.filter(([ok]) => ok).length;
    $('checks-summary').textContent = held === items.length ? I.t('dk.delight.checksAll', { n: num(held, 0) }) : I.t('dk.delight.checksSome', { pass: num(held, 0), n: num(items.length, 0) });
    $('checks-summary').classList.toggle('fail', held !== items.length);
  }

  // Station values are quoted exactly as published (Dutch terms, Latin digits); <bdi> keeps them intact in Farsi.
  function renderStations() {
    const prov = $('province').value, q = $('search').value.trim().toLowerCase();
    // The words you searched for are marked in the three searchable columns; the values themselves stay exactly as published.
    const mark = value => {
      const text = String(value), low = text.toLowerCase();
      if (!q || low.length !== text.length) return D.esc(text);
      let out = '', at = 0, i;
      while ((i = low.indexOf(q, at)) !== -1) { out += `${D.esc(text.slice(at, i))}<mark>${D.esc(text.slice(i, i + q.length))}</mark>`; at = i + q.length; }
      return out + D.esc(text.slice(at));
    };
    const cell = (value, marked) => `<bdi>${marked ? mark(value) : D.esc(value)}</bdi>`;
    const rows = DATA.stations.filter(s => (!prov || s.province === prov) && (!q || `${s.station_name} ${s.planned_measure} ${s.bottleneck_id_afname}`.toLowerCase().includes(q)));
    $('stations').innerHTML = `<thead><tr><th class="left">${I.t('dk.demo.th.station')}</th><th class="left">${I.t('dk.demo.province')}</th><th>${I.t('dk.demo.th.firstDeficit')}</th><th>${I.t('dk.demo.th.mwThen')}</th><th>${I.t('dk.demo.th.mw2035')}</th><th class="left">${I.t('dk.demo.th.scarcity')}</th><th class="left">${I.t('dk.demo.th.investment')}</th><th class="left">${I.t('dk.demo.th.measure')}</th></tr></thead><tbody>` +
      (rows.length ? rows.map(s => `<tr><td class="left">${cell(s.station_name, true)} <span class="note">${cell(s.bottleneck_id_afname, true)}</span></td><td class="left">${cell(s.province)}</td><td>${cell(s.first_year_km_afname)}</td><td>${cell(s.deficit_1st_yr_km_afname_mw)}</td><td>${cell(s.deficit_2035_km_afname_mw)}</td><td class="left">${cell(s.enexis_scarcity_afname)} / ${cell(s.tennet_scarcity_afname)}</td><td class="left">${cell(s.investment_status)} · ${cell(s.joint_ibn_year)}</td><td class="left">${cell(s.planned_measure, true)}</td></tr>`).join('')
        : `<tr><td class="left empty" colspan="8"><p>${I.t('dk.delight.noStation')}</p><button type="button" class="ghost" data-clear-filters>${I.t('dk.delight.clearFilters')}</button></td></tr>`) +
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

  // Which input a validation message is about, so the message can take you there.
  const FIELD = { missing_name: 'name', negative_hours: 'hours', social_out_of_range: 'social', ready_out_of_range: 'ready', requires_itself: 'requires', unknown_prerequisite: 'requires', circular_prerequisites: 'requires' };
  function fieldOf(error) {
    const p = error.params || {};
    const id = error.code === 'circular_prerequisites' ? (p.path || [])[0] : p.id;
    return FIELD[error.code] && id ? { id, field: FIELD[error.code] } : null;
  }
  const inputAt = ({ id, field }) => $('packages').querySelector(`tr[data-id="${id}"] [data-k="${field}"]`);

  function render() {
    const budget = Number($('budget').value), weight = Number($('weight').value);
    $('budget-out').textContent = hours(num(budget, 0));
    $('weight-out').textContent = `${pct(weight)} · ${I.t('dk.delight.rest', { rest: pct(100 - weight) })}`;
    result = M.evaluate({ packages, budget, weight, allowOpen: $('open').checked });
    const bad = result.errors.length > 0;
    $('errors').hidden = !bad;
    $('errors').innerHTML = bad ? `<strong>${I.t('dk.demo.fixFirst')}</strong><ul class="plain">${result.errorCodes.map((e, i) => {
      const at = fieldOf(e);
      return `<li>${D.esc(errorText(e, result.errors[i]))}${at ? ` <button type="button" class="link" data-goto="${at.id}:${at.field}">${I.t('dk.delight.goto')}</button>` : ''}</li>`;
    }).join('')}</ul>` : '';
    // The fields a message is about are flagged for screen readers too, not only coloured.
    $('packages').querySelectorAll('[aria-invalid]').forEach(el => el.removeAttribute('aria-invalid'));
    if (bad) result.errorCodes.map(fieldOf).filter(Boolean).forEach(at => { const field = inputAt(at); if (field) field.setAttribute('aria-invalid', 'true'); });
    $('results').hidden = bad;
    ['export-md', 'export-json'].forEach(id => { $(id).disabled = bad; });
    if (bad) { $('checks').innerHTML = ''; $('checks-summary').textContent = ''; emit('don:render', result); return; }
    renderSelected(result);
    renderTimeline(result);
    renderAll(result);
    renderChecks(result);
    emit('don:render', result);
  }

  // Undo for package edits: a snapshot before each add, remove, reset, or burst of typing in one field.
  const undoStack = [];
  let lastEdit = { key: '', at: 0 };
  function remember(key) {
    const now = Date.now();
    if (key && key === lastEdit.key && now - lastEdit.at < 1500) { lastEdit.at = now; return; }
    lastEdit = { key: key || '', at: now };
    undoStack.push(clone(packages));
    if (undoStack.length > 30) undoStack.shift();
    $('undo').disabled = false;
  }
  function undo() {
    if (!undoStack.length) return false;
    packages = undoStack.pop();
    lastEdit = { key: '', at: 0 };
    $('undo').disabled = undoStack.length === 0;
    renderPackageTable();
    render();
    return true;
  }

  $('packages').addEventListener('input', event => {
    const row = event.target.closest('tr');
    remember(row ? `${row.dataset.id}.${event.target.dataset.k || ''}` : '');
    readPackageTable();
    render();
  });
  $('packages').addEventListener('click', event => {
    const button = event.target.closest('[data-remove]');
    if (!button) return;
    readPackageTable();
    remember();
    const index = Number(button.dataset.remove);
    const [removed] = packages.splice(index, 1);
    packages.forEach(p => { p.requires = p.requires.filter(q => q !== removed.id); });
    renderPackageTable();
    render();
    // The clicked row is gone, so focus moves on to its neighbour's Remove button (or to Add).
    const next = $('packages').querySelectorAll('[data-remove]')[Math.min(index, packages.length - 1)];
    (next || $('add')).focus();
    emit('don:edit', { kind: 'remove', id: removed.id });
  });
  $('add').addEventListener('click', () => {
    readPackageTable();
    const id = M.IDS.find(x => !packages.some(p => p.id === x));
    if (!id) return;
    remember();
    packages.push({ id, name: I.t('dk.demo.newPackage'), hours: 10, social: 5, ready: 5, requires: [], open: false });
    renderPackageTable();
    render();
    // The new name is selected, so typing replaces "New package" straight away.
    const name = inputAt({ id, field: 'name' });
    if (name) { name.focus(); name.select(); }
    emit('don:edit', { kind: 'add', id });
  });
  $('reset').addEventListener('click', () => {
    readPackageTable();
    remember();
    packages = M.example();
    renderPackageTable();
    render();
    emit('don:edit', { kind: 'reset' });
  });
  $('undo').addEventListener('click', () => {
    if (!undo()) return;
    if ($('undo').disabled) $('add').focus();
    emit('don:edit', { kind: 'undo' });
  });
  $('errors').addEventListener('click', event => {
    const go = event.target.closest('[data-goto]');
    if (!go) return;
    const [id, field] = go.dataset.goto.split(':');
    const target = inputAt({ id, field });
    if (target) { target.focus(); if (target.scrollIntoView) target.scrollIntoView({ block: 'center' }); }
  });
  $('selected').addEventListener('click', event => {
    const set = event.target.closest('[data-set-budget]');
    if (!set) return;
    $('budget').value = set.dataset.setBudget;
    render();
    $('budget').focus();
  });
  $('stations').addEventListener('click', event => {
    if (!event.target.closest('[data-clear-filters]')) return;
    $('province').value = '';
    $('search').value = '';
    renderStations();
    $('search').focus();
  });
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
  // The inputs as one object, for the share link, the remembered inputs and the undo history (delight.js).
  const getState = () => ({ packages: clone(packages), budget: Number($('budget').value), weight: Number($('weight').value), open: $('open').checked });
  function setState(state) {
    if (state.packages) packages = clone(state.packages);
    if (state.budget !== undefined) $('budget').value = String(state.budget);
    if (state.weight !== undefined) $('weight').value = String(state.weight);
    if (state.open !== undefined) $('open').checked = !!state.open;
    undoStack.length = 0;
    lastEdit = { key: '', at: 0 };
    $('undo').disabled = true;
    renderPackageTable();
    render();
  }
  window.DonDemo = { get result() { return result; }, get packages() { return packages; }, render, getState, setState, undo, brief: () => brief(result), icons: ICON };
})();
