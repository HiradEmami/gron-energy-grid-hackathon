/* MaatregelPaspoort model: a source-linked evidence card per station, the warnings to read before
   interpreting it, a chronology counterexample, and an investigation brief that separates evidence
   requested from evidence in hand. Pure functions; shared by the demo, the presentation and the tests. */
(function (root) {
  'use strict';

  const GROUPS = Object.freeze([
    { key: 'identity', title: 'Station and record', fields: ['station_name', 'province', 'voltage_kv', 'bottleneck_id_afname', 'bottleneck_id_opwek'] },
    { key: 'planning', title: 'Planning deficits (central scenario)', fields: ['first_year_km_afname', 'deficit_1st_yr_km_afname_mw', 'deficit_2035_km_afname_mw', 'first_year_km_opwek', 'deficit_1st_yr_km_opwek_mw', 'deficit_2035_km_opwek_mw'] },
    { key: 'scarcity', title: 'Scarcity classification', fields: ['enexis_scarcity_afname', 'enexis_scarcity_opwek', 'tennet_scarcity_afname', 'tennet_scarcity_opwek'] },
    { key: 'flex', title: 'Theoretical annual flexibility volume', fields: ['flex_need_2026_afname_mwh', 'flex_need_2026_opwek_mwh', 'flex_need_2030_afname_mwh', 'flex_need_2030_opwek_mwh', 'flex_need_2035_afname_mwh', 'flex_need_2035_opwek_mwh'] },
    { key: 'investment', title: 'Investment and timing', fields: ['investment_ids', 'investment_status', 'joint_ibn_year', 'planned_measure'] },
    { key: 'location', title: 'Mapped location', fields: ['lat_wgs84', 'lon_wgs84', 'rd_x_m', 'rd_y_m', 'coord_provenance'] },
  ]);

  const LABELS = Object.freeze({
    station_name: 'Station', province: 'Province', voltage_kv: 'Medium-voltage level',
    bottleneck_id_afname: 'Demand bottleneck ID', bottleneck_id_opwek: 'Feed-in bottleneck ID',
    first_year_km_afname: 'First year with a demand deficit', deficit_1st_yr_km_afname_mw: 'Demand deficit in that first year',
    deficit_2035_km_afname_mw: 'Demand deficit in 2035', first_year_km_opwek: 'First year with a feed-in deficit',
    deficit_1st_yr_km_opwek_mw: 'Feed-in deficit in that first year', deficit_2035_km_opwek_mw: 'Feed-in deficit in 2035',
    enexis_scarcity_afname: 'Enexis status, demand', enexis_scarcity_opwek: 'Enexis status, feed-in',
    tennet_scarcity_afname: 'TenneT upstream status, demand', tennet_scarcity_opwek: 'TenneT upstream status, feed-in',
    flex_need_2026_afname_mwh: 'Demand flexibility, 2026', flex_need_2026_opwek_mwh: 'Feed-in flexibility, 2026',
    flex_need_2030_afname_mwh: 'Demand flexibility, 2030', flex_need_2030_opwek_mwh: 'Feed-in flexibility, 2030',
    flex_need_2035_afname_mwh: 'Demand flexibility, 2035', flex_need_2035_opwek_mwh: 'Feed-in flexibility, 2035',
    investment_ids: 'Investment IDs', investment_status: 'Investment status', joint_ibn_year: 'Planned commissioning year(s)',
    planned_measure: 'Planned measure', lat_wgs84: 'Latitude', lon_wgs84: 'Longitude', rd_x_m: 'RD x', rd_y_m: 'RD y', coord_provenance: 'Coordinate provenance',
  });

  const DEFAULT_CHECKLIST = Object.freeze([
    { id: 'chronology', text: 'Chronological 15-minute load series for this station, at least one year', owner: 'Network operator' },
    { id: 'topology', text: 'Network topology and switching options around the station', owner: 'Network operator' },
    { id: 'queue', text: 'Connection requests waiting at this station, by direction and size', owner: 'Network operator' },
    { id: 'limits', text: 'Operating limits and contingency (N-1) constraints', owner: 'Network operator' },
    { id: 'upstream', text: 'TenneT upstream status and expected timeline', owner: 'TenneT' },
    { id: 'site', text: 'Space and permit constraints for any candidate measure', owner: 'Municipality or developer' },
  ]);
  const STATUSES = Object.freeze({ requested: 'Requested', 'in-hand': 'Already in hand', 'not-needed': 'Not needed' });

  const numeric = v => v !== '' && v !== null && v !== undefined && /^-?\d+(\.\d+)?$/.test(String(v).trim());
  function classify(value) {
    if (value === undefined || value === null || String(value).trim() === '') return 'missing';
    if (String(value).trim().toLowerCase() === 'n.v.t.') return 'none';
    if (numeric(value) && Number(value) === 0) return 'zero';
    return 'value';
  }
  const STATUS_TEXT = { missing: 'Not in the source', none: 'n.v.t.: no deficit through 2040', zero: 'Published as 0', value: 'Published value' };

  const stationId = row => row.bottleneck_id_afname.replace(/-a$/, '');
  const byId = (rows, id) => rows.find(r => stationId(r) === id);

  function card(row, columns) {
    const meta = Object.fromEntries(columns.map(c => [c.name, c]));
    return GROUPS.map(g => ({
      key: g.key, title: g.title,
      fields: g.fields.map(name => ({ name, label: LABELS[name] || name, value: row[name], unit: meta[name].unit, lineage: meta[name].lineage, description: meta[name].description, status: classify(row[name]) })),
    }));
  }

  function equivalentHours(row) {
    const mwh = Number(row.flex_need_2026_afname_mwh), mw = Number(row.deficit_1st_yr_km_afname_mw);
    return numeric(row.flex_need_2026_afname_mwh) && numeric(row.deficit_1st_yr_km_afname_mw) && mwh > 0 && mw > 0 ? mwh / mw : null;
  }

  function warnings(row) {
    const out = [];
    const has = k => classify(row[k]) === 'value';
    if (has('deficit_1st_yr_km_afname_mw') && has('deficit_2035_km_afname_mw')) {
      out.push({ id: 'bases', text: 'The first-year and 2035 demand deficits use different planning bases: the first is a pre-expansion deficit in the first year it occurs; the second is the whole-station unmitigated deficit in 2035. Do not read them as a growth series.' });
    }
    if (Object.keys(row).some(k => k.startsWith('flex_need_') && has(k))) {
      out.push({ id: 'annual', text: 'Flexibility volumes are theoretical annual totals after planned investment. They do not show when events happen, how long they last or whether there is time to recharge.' });
    }
    const hours = equivalentHours(row);
    if (hours !== null) {
      out.push({ id: 'ratio', hours, text: `Tempting inference: 2026 demand flexibility ÷ first-year deficit = ${hours.toFixed(1)} “equivalent hours”. This is not a measured duration: the two fields use different planning assumptions, and the counterexample below shows why an annual total cannot choose a battery.` });
    }
    if (classify(row.joint_ibn_year) !== 'missing') out.push({ id: 'date', text: 'A planned commissioning year is a planning entry with a status. It is not a connection offer or proof of available capacity.' });
    if (/fase 2/i.test(row.tennet_scarcity_afname || '')) out.push({ id: 'upstream', text: 'TenneT assesses its upstream grid separately from Enexis’s local status. A local measure does not change the upstream status.' });
    if (Object.values(row).some(v => classify(v) === 'zero')) out.push({ id: 'zero', text: 'A 0 in the source is a published value. It is kept as 0 and not treated as missing.' });
    out.push({ id: 'location', text: 'Coordinates are mapped from the stated switchyard provenance, not surveyed.' });
    return out;
  }

  // Same annual energy and the same power, very different chronology.
  function counterexample({ annualMwh = 1000, peakMw = 1, shortHours = 4 } = {}) {
    const e = Number(annualMwh), p = Number(peakMw), h = Number(shortHours);
    // error is the English message; code and params let a page say the same in another language.
    if (!(e > 0 && p > 0 && h > 0)) return { error: 'Use positive values for energy, power and event length.', code: 'positive' };
    const longHours = e / p;
    if (longHours > 8760) return { error: `At ${p} MW, ${e} MWh would take ${longHours.toFixed(0)} hours, more than a year.`, code: 'overYear', params: { mw: p, mwh: e, hours: longHours } };
    if (h > longHours) return { error: 'The short event cannot be longer than the single long event.', code: 'shortTooLong' };
    const shortEvents = e / (p * h);
    return {
      annualMwh: e, peakMw: p,
      short: { events: shortEvents, hours: h, totalMwh: shortEvents * p * h, perEventMwh: p * h },
      long: { events: 1, hours: longHours, totalMwh: p * longHours, perEventMwh: e },
    };
  }

  // The Markdown brief's own wording. Its JSON keeps English keys, codes and the published values.
  const BRIEF_TEXT = Object.freeze({
    title: 'Investigation brief: {name} ({id})',
    exported: 'Province: {province}. Exported {date} from the MaatregelPaspoort solution draft.',
    source: 'Source: {source}. Reference date: {date}. Local table `{file}`, SHA-256 {sha256}.',
    fields: 'Published fields',
    colField: 'Field', colValue: 'Value as published', colUnit: 'Unit', colStatus: 'Status', colLocator: 'Source locator',
    warnings: 'Read before interpreting',
    requested: 'Evidence requested (not yet obtained)',
    inHand: 'Evidence already in hand',
    none: 'none',
    notes: 'Notes',
    notClaimed: 'Not claimed',
    notClaimedText: 'No measure, technology choice, legal approval, grant eligibility or guaranteed capacity is inferred from this card.',
  });
  const fill = (text, vars) => (vars ? text.replace(/\{(\w+)\}/g, (whole, name) => (name in vars ? String(vars[name]) : whole)) : text);
  const ENGLISH = Object.freeze({
    phrase: (key, vars) => fill(BRIEF_TEXT[key], vars),
    label: f => f.label,
    unit: f => f.unit,
    status: code => STATUS_TEXT[code],
    warning: w => w.text,
    item: i => i,
    date: iso => iso,
  });

  // The same text in another language, looked up by stable id with the English text as fallback.
  // t(key, vars, fallback) is a translator such as Draft.i18n.t; num(value, decimals) and digits(text) follow its language.
  // Published values, IDs and source locators are never passed through it.
  function localText(t, num, digits) {
    const plain = v => num(v, Math.min(3, (String(v).split('.')[1] || '').length));
    return Object.freeze({
      phrase: (key, vars) => t(`mp.model.brief.${key}`, vars, BRIEF_TEXT[key]),
      group: g => t(`mp.model.group.${g.key}`, null, g.title),
      label: f => t(`mp.field.${f.name}`, null, f.label),
      unit: f => t(`mp.field.${f.name}.unit`, null, f.unit),
      description: f => t(`mp.field.${f.name}.description`, null, f.description),
      status: code => t(`mp.model.status.${code}`, null, STATUS_TEXT[code]),
      state: code => t(`mp.model.state.${code}`, null, STATUSES[code]),
      warning: w => t(`mp.model.warning.${w.id}`, w.hours === undefined ? null : { hours: num(w.hours, 1) }, w.text),
      item: i => ({ ...i, text: t(`mp.model.item.${i.id}.text`, null, i.text), owner: t(`mp.model.item.${i.id}.owner`, null, i.owner) }),
      error: c => t(`mp.model.error.${c.code}`, c.params ? { mw: plain(c.params.mw), mwh: plain(c.params.mwh), hours: num(c.params.hours, 0) } : null, c.error),
      date: digits,
    });
  }

  // text: optional wording for the Markdown (for example localText(...)); without it the brief is in English.
  function brief({ row, columns, checklist, notes = '', source, text = {} }) {
    const T = { ...ENGLISH, ...text };
    const items = checklist.map(i => ({ ...i, status: STATUSES[i.status] ? i.status : 'requested' }));
    const groups = card(row, columns);
    const warn = warnings(row);
    const requested = items.filter(i => i.status === 'requested');
    const inHand = items.filter(i => i.status === 'in-hand');
    const json = {
      station_id: stationId(row), station_name: row.station_name, province: row.province,
      source: { file: source.file, sha256: source.sha256, primary_source: source.primary_source, reference_date: source.reference_date },
      published_fields: Object.fromEntries(groups.flatMap(g => g.fields.map(f => [f.name, { value: f.value, unit: f.unit, status: STATUS_TEXT[f.status], lineage: f.lineage }]))),
      read_before_interpreting: warn.map(w => w.text),
      evidence_requested: requested, evidence_in_hand: inHand,
      not_needed: items.filter(i => i.status === 'not-needed'), notes,
    };
    const say = T.phrase;
    const line = f => `| ${T.label(f)} | ${String(f.value || '—').replace(/\|/g, '/')} | ${T.unit(f)} | ${T.status(f.status)} | ${f.lineage} |`;
    const list = xs => (xs.length ? xs.map(i => { const shown = T.item(i); return `- ${shown.text} (${shown.owner})${i.note ? ` — ${i.note}` : ''}`; }) : [`- ${say('none')}`]);
    const header = ['colField', 'colValue', 'colUnit', 'colStatus', 'colLocator'].map(k => say(k)).join(' | ');
    const markdown = [
      `# ${say('title', { name: row.station_name, id: stationId(row) })}`, '',
      say('exported', { province: row.province, date: T.date(new Date().toISOString().slice(0, 10)) }), '',
      say('source', { source: source.primary_source, date: source.reference_date, file: source.file, sha256: source.sha256 }), '',
      `## ${say('fields')}`, '', `| ${header} |`, '|---|---|---|---|---|',
      ...groups.flatMap(g => g.fields.map(line)), '',
      `## ${say('warnings')}`, ...warn.map(w => `- ${T.warning(w)}`), '',
      `## ${say('requested')}`, ...list(requested), '',
      `## ${say('inHand')}`, ...list(inHand), '',
      ...(notes.trim() ? [`## ${say('notes')}`, notes.trim(), ''] : []),
      `## ${say('notClaimed')}`, `- ${say('notClaimedText')}`,
    ].join('\n') + '\n';
    return { json, markdown };
  }

  root.PassportModel = Object.freeze({ GROUPS, LABELS, DEFAULT_CHECKLIST, STATUSES, STATUS_TEXT, BRIEF_TEXT, classify, card, warnings, equivalentHours, counterexample, brief, localText, stationId, byId });
})(globalThis);
