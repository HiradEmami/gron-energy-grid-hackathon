/* The guide is self-contained: no network requests or external libraries. */
(() => {
  'use strict';
  const $ = selector => document.querySelector(selector);
  const $$ = selector => [...document.querySelectorAll(selector)];
  const models = globalThis.IdeaPrepModels;
  const data = window.IDEA_PREP_DATA;
  const number = (value, digits = 1) => Number(value).toLocaleString('en-GB', { maximumFractionDigits: digits });
  const money = cents => new Intl.NumberFormat('en-GB', { style: 'currency', currency: 'EUR' }).format(cents / 100);
  const safe = value => String(value).replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
  const slugs = $$('.tabs [data-tab]').map(tab => tab.dataset.tab);
  let hub, plan;

  function activate(slug, { focus = false } = {}) {
    if (!slugs.includes(slug)) slug = slugs[0];
    for (const tab of $$('.tabs [data-tab]')) {
      const selected = tab.dataset.tab === slug;
      tab.setAttribute('aria-selected', String(selected));
      tab.tabIndex = selected ? 0 : -1;
      $(`#panel-${tab.dataset.tab}`).hidden = !selected;
      if (selected && focus) tab.focus({ preventScroll: true });
    }
    document.title = `${$(`#tab-${slug} > span:last-child`).firstChild.textContent} · Hackathon Idea Prep`;
    if (slug === 'buurtsynergie' && hub) $('#hub-chart').innerHTML = chart(hub);
  }
  function route({ focus = false } = {}) {
    let hash = location.hash.slice(1);
    try { hash = decodeURIComponent(hash); } catch { /* Keep malformed fragments harmless. */ }
    if (hash.startsWith('ref-')) {
      $('#reference-search').value = '';
      filterReferences();
    }
    const slug = hash.startsWith('ref-') ? 'references' : slugs.find(id => hash === id || hash.startsWith(id + '-')) || $('.tabs [aria-selected="true"]').dataset.tab;
    activate(slug, { focus: focus && slugs.includes(hash) });
    if (hash && !slugs.includes(hash)) {
      const target = document.getElementById(hash);
      if (target) {
        if (target.matches('details')) target.open = true;
        target.scrollIntoView({ block: 'start' });
        if (focus) {
          if (!target.hasAttribute('tabindex')) target.setAttribute('tabindex', '-1');
          target.focus({ preventScroll: true });
        }
      }
    }
  }
  function navigate(hash, options = {}) {
    const wasDeep = $('#main-content').getBoundingClientRect().top < $('.tab-shell').getBoundingClientRect().height;
    if (location.hash !== `#${hash}`) history.pushState(null, '', `#${hash}`);
    route(options);
    if (slugs.includes(hash) && wasDeep) $('#main-content').scrollIntoView({ block: 'start' });
  }
  for (const tab of $$('.tabs [data-tab]')) {
    tab.addEventListener('click', () => navigate(tab.dataset.tab));
    tab.addEventListener('keydown', event => {
      let index = slugs.indexOf(tab.dataset.tab);
      if (event.key === 'ArrowRight' || event.key === 'ArrowDown') index = (index + 1) % slugs.length;
      else if (event.key === 'ArrowLeft' || event.key === 'ArrowUp') index = (index + slugs.length - 1) % slugs.length;
      else if (event.key === 'Home') index = 0;
      else if (event.key === 'End') index = slugs.length - 1;
      else return;
      event.preventDefault();
      navigate(slugs[index], { focus: true });
    });
  }
  $$('[data-open-tab]').forEach(control => control.addEventListener('click', event => {
    event.preventDefault();
    navigate(control.dataset.openTab, { focus: true });
    $('.tab-shell').scrollIntoView({ block: 'start' });
  }));
  $$('a[href^="#"]:not([data-open-tab])').forEach(link => link.addEventListener('click', event => {
    event.preventDefault();
    navigate(link.getAttribute('href').slice(1), { focus: true });
  }));
  window.addEventListener('popstate', () => route());
  window.addEventListener('hashchange', () => route());
  $$('[data-print]').forEach(button => button.addEventListener('click', () => window.print()));
  let printOpenState = [];
  window.addEventListener('beforeprint', () => {
    printOpenState = $$('.questions details, .plain-summary').map(detail => [detail, detail.open]);
    printOpenState.forEach(([detail]) => { detail.open = true; });
  });
  window.addEventListener('afterprint', () => printOpenState.forEach(([detail, open]) => { detail.open = open; }));

  function metric(value, label) { return `<div class="metric"><strong>${value}</strong><span>${label}</span></div>`; }
  function chart(result) {
    const width = Math.max(200, $('#hub-chart').clientWidth || 720), height = 265, left = 48, right = 20, top = 24, bottom = 36;
    const max = Math.ceil(Math.max(...result.original, ...result.aggregate, result.cap) / 50) * 50;
    const x = i => left + (width - left - right) * i / 96;
    const y = value => top + (height - top - bottom) * (1 - value / max);
    const path = values => values.map((value, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(value).toFixed(1)} L${x(i + 1).toFixed(1)},${y(value).toFixed(1)}`).join(' ');
    let grid = '';
    for (let i = 0; i <= 4; i++) {
      const v = max * i / 4;
      grid += `<line x1="${left}" y1="${y(v)}" x2="${width - right}" y2="${y(v)}" stroke="#dce5dd"/><text x="${left - 9}" y="${y(v) + 4}" text-anchor="end">${number(v, 0)}</text>`;
    }
    for (const hour of [0, 6, 12, 18, 24]) grid += `<text x="${x(hour * 4)}" y="${height - 12}" text-anchor="middle">${String(hour).padStart(2, '0')}:00</text>`;
    return `<svg class="plot" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="hub-chart-title hub-chart-desc"><title id="hub-chart-title">Shared demand across one synthetic day</title><desc id="hub-chart-desc">After-shift peak ${number(result.peak)} kW. Assumed cap ${result.cap} kW. ${number(result.exceedanceHours)} hours above the cap. The numerical results and allocation table provide the chart summary.</desc>${grid}<text x="${left}" y="14">kW</text><path d="${path(result.original)}" fill="none" stroke="#88938a" stroke-width="2" stroke-dasharray="5 4"/><path d="${path(result.aggregate)}" fill="none" stroke="#165345" stroke-width="3"/><line x1="${left}" x2="${width - right}" y1="${y(result.cap)}" y2="${y(result.cap)}" stroke="#9a5b1e" stroke-width="2" stroke-dasharray="9 5"/></svg>`;
  }
  function updateHub() {
    const synchronized = $('#hub-scenario').value === 'synchronized';
    $('#hub-shift').disabled = synchronized;
    const shift = synchronized ? 0 : Number($('#hub-shift').value);
    $('#hub-shift-value').textContent = `${shift}%${synchronized ? ' · fixed' : ''}`;
    $('#hub-cap-value').textContent = `${$('#hub-cap').value} kW`;
    const rate = $('#hub-rate').value.trim();
    hub = models.hubExample({ synchronized, shift, cap: Number($('#hub-cap').value), allocation: $('#hub-allocation').value, rate: rate === '' ? null : Number(rate) });
    const hour = `${String(Math.floor(hub.peakStep / 4)).padStart(2, '0')}:${String(hub.peakStep % 4 * 15).padStart(2, '0')}`;
    $('#hub-results').innerHTML = metric(`${number(hub.peak)} <small>kW</small>`, `Group peak at ${hour}`) + metric(`${number(hub.exceedanceHours)} <small>h</small>`, 'Time above assumed limit') + metric(`${number(hub.shiftedKwh)} <small>kWh</small>`, 'Charging energy moved') + metric(`${number(hub.diversity)} <small>kW</small>`, 'Original peak diversity¹');
    $('#hub-chart').innerHTML = chart(hub);
    $('#hub-note').textContent = `${hub.maxExcess > 1e-8 ? `Limit exceeded: up to ${number(hub.maxExcess)} kW above the cap; ${number(hub.excessKwh)} kWh falls above it. No demand has been removed.` : 'This synthetic day stays within the assumed limit.'} Total daily energy remains ${number(hub.energy.reduce((a, b) => a + b, 0))} kWh. ¹Original peak diversity = sum of individual original peaks minus the original group peak; it is not new grid capacity.`;
    // Euros appear only once a rate is entered; the guide supplies no tariff.
    const charge = cents => hub.rate === null ? '<span class="muted">Enter a rate</span>' : money(cents);
    $('#hub-allocation-body').innerHTML = hub.names.map((name, index) => `<tr><th scope="row">${safe(name)}</th><td>${number(hub.energy[index])} kWh</td><td>${number(hub.shares[index] * 100)}%</td><td>${charge(hub.cents[index])}</td></tr>`).join('') + `<tr class="total-row"><th scope="row">Total</th><td>${number(hub.energy.reduce((a, b) => a + b, 0))} kWh</td><td>100%</td><td>${charge(hub.totalCents)}</td></tr>`;
  }
  ['#hub-scenario', '#hub-allocation', '#hub-shift', '#hub-cap', '#hub-rate'].forEach(id => $(id).addEventListener('input', updateHub));
  window.addEventListener('resize', () => { if (hub && !$('#panel-buurtsynergie').hidden) $('#hub-chart').innerHTML = chart(hub); });

  function updatePlan() {
    plan = models.planExample({ budget: Number($('#plan-budget').value), socialWeight: Number($('#plan-weight').value), allowUnknown: $('#plan-unknown').checked });
    $('#plan-budget-value').textContent = `${plan.budget} h`;
    $('#plan-weight-value').textContent = `${plan.socialWeight}%`;
    const describe = (entry, label) => `<div><span class="small-label">${label}</span><strong>${entry?.ids.join(' + ') || 'No packages'}</strong><p>${entry ? `${entry.hours} crew hours · ${number(entry.score, 2)} preference points` : 'No other feasible portfolio at this budget.'}</p></div>`;
    $('#plan-results').innerHTML = describe(plan.best, 'SELECTED PORTFOLIO') + describe(plan.runnerUp, 'RUNNER-UP');
    $('#plan-package-body').innerHTML = plan.packages.map(item => {
      const selected = plan.best.ids.includes(item.id);
      const status = selected ? 'Selected' : item.unknown && !plan.allowUnknown ? 'Unresolved gate' : item.requires.some(id => !plan.best.ids.includes(id)) ? 'Predecessor absent' : item.hours > plan.budget ? 'Over total budget' : 'Outside best set';
      return `<tr${selected ? ' class="selected-row"' : ''}><th scope="row">${item.id} · ${safe(item.name)}</th><td>${item.hours}</td><td>${item.social}</td><td>${item.ready}</td><td>${item.unknown ? (plan.allowUnknown ? 'Assumed resolved' : 'Unresolved') : item.requires.join(', ') || 'None'}</td><td><span class="status-pill">${status}</span></td></tr>`;
    }).join('');
    $('#plan-note').textContent = `${plan.candidates.length} of 32 portfolios are feasible under these assumptions. ${plan.budget - plan.best.hours} crew hours remain. ${plan.allowUnknown ? 'Package E is allowed only because you assumed its unresolved prerequisite satisfied. ' : 'Package E remains excluded because its prerequisite is unresolved. '}Try 25% societal emphasis at a 60-hour budget, then 65%, to see the selected set change.`;
  }
  ['#plan-budget', '#plan-weight', '#plan-unknown'].forEach(id => $(id).addEventListener('input', updatePlan));

  function selectedStation() { return data.stations.find(station => station.id === $('#station-select').value); }
  function updateStation() {
    const s = selectedStation();
    const fields = [
      ['Station / voltage', `${s.station_name} · ${s.voltage_kv}`],
      ['Province', s.province],
      [`Demand deficit · first year ${s.first_year_km_afname}`, `${s.deficit_1st_yr_km_afname_mw} MW`],
      ['Demand deficit · 2035', `${s.deficit_2035_km_afname_mw} MW`],
      ['Demand flexibility need · 2026', `${s.flex_need_2026_afname_mwh} MWh / year`],
      ['Generation flexibility need · 2026', `${s.flex_need_2026_opwek_mwh} MWh / year`],
      ['Enexis scarcity · demand / generation', `${s.enexis_scarcity_afname} / ${s.enexis_scarcity_opwek}`],
      ['Investment status', s.investment_status],
      ['Joint commissioning planning year', s.joint_ibn_year === '0' ? '0 · no mapped year in extract' : s.joint_ibn_year],
      ['Investment IDs', s.investment_ids || 'Not recorded']
    ];
    $('#station-facts').innerHTML = fields.map(([label, value]) => `<div><dt>${safe(label)}</dt><dd>${safe(value)}</dd></div>`).join('');
    $('#station-context').innerHTML = `<strong>Recorded measure / context</strong><p>${safe(s.planned_measure)}</p><p class="hint">Source row ${safe(s.bottleneck_id_afname)} / ${safe(s.bottleneck_id_opwek)}. “First year” and 2035 are different planning bases. Hardware flags can coexist with nonzero MW values.</p>`;
  }
  $('#station-select').addEventListener('change', updateStation);

  function makeExport(slug) {
    const common = { guide: 'Hackathon Idea Prep', idea: slug, evidence_date: data.review.review_date, source_provenance: 'hackathon-idea-prep/data/provenance.json', limitation: 'Preparation example; no operational approval, guaranteed savings or winning probability.' };
    if (slug === 'buurtsynergie') return { ...common, scenario: $('#hub-scenario').value, shift_percent: Number($('#hub-shift').disabled ? 0 : $('#hub-shift').value), step_hours: 0.25, rate_eur_per_kw_month: hub.rate, result: hub };
    if (slug === 'don-kompas') return { ...common, result: plan };
    return { ...common, station: selectedStation(), source: 'S03 / IP2026; data/stations.json', requested_evidence: $$('input[name="investigation"]:checked').map(input => ({ key: input.value, request: input.parentElement.textContent.trim(), status: 'requested; not obtained' })), next_step: 'Obtain and validate the requested evidence before recommending a technology.', chronology_counterexample: { synthetic: true, case_a: { events: 250, hours_each: 4, mw: 1, mwh: 1000 }, case_b: { events: 1, hours_each: 1000, mw: 1, mwh: 1000 } } };
  }
  $$('[data-export]').forEach(button => button.addEventListener('click', () => {
    const blob = new Blob([JSON.stringify(makeExport(button.dataset.export), null, 2) + '\n'], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url; link.download = `${button.dataset.export}-example.json`;
    document.body.append(link); link.click(); link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    $('#status-message').textContent = 'Example prepared for download, including assumptions and limitations.';
  }));
  function filterReferences() {
    const query = $('#reference-search').value.trim().toLocaleLowerCase();
    let count = 0;
    $$('.reference-card').forEach(card => {
      const match = card.textContent.toLocaleLowerCase().includes(query);
      card.hidden = !match;
      if (match) count++;
    });
    $('#reference-count').textContent = `${count} reference${count === 1 ? '' : 's'}${query ? ' found' : ''}`;
    $('#reference-empty').hidden = count > 0;
  }
  $('#reference-search').addEventListener('input', filterReferences);
  // Mark the section being read in each deep dive's contents list.
  if ('IntersectionObserver' in window) {
    const contentsLinks = new Map($$('.contents a').map(link => [link.getAttribute('href').slice(1), link]));
    const spy = new IntersectionObserver(entries => entries.forEach(entry => {
      const link = contentsLinks.get(entry.target.id);
      if (!entry.isIntersecting || !link) return;
      link.parentElement.querySelectorAll('a').forEach(a => a.removeAttribute('aria-current'));
      link.setAttribute('aria-current', 'location');
    }), { rootMargin: '-30% 0px -60% 0px' });
    $$('.content-section[id]').forEach(section => spy.observe(section));
  }
  updateHub(); updatePlan(); updateStation();
  document.documentElement.classList.add('js-ready');
  route();
  // A dashboard link names a section; open at that section's tabs rather than the page top.
  if (slugs.includes(location.hash.slice(1))) window.scrollTo({ top: $('.tab-shell').offsetTop, behavior: 'auto' });
  // Stable export seam for local verification; no telemetry or persistence.
  window.IdeaPrep = Object.freeze({ makeExport });
})();
