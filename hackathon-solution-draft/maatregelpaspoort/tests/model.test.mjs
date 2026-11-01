import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';
import '../model.js';

const root = fileURLToPath(new URL('../../../', import.meta.url));
globalThis.window = globalThis;
const dataText = fs.readFileSync(fileURLToPath(new URL('../data.js', import.meta.url)), 'utf8');
new Function(dataText)();
const DATA = globalThis.PASSPORT_DATA;
const M = globalThis.PassportModel;

test('data.js holds all 119 rows exactly as in the reconciled CSV, and is not stale', () => {
  const csvPath = path.join(root, DATA.source.file);
  assert.equal(createHash('sha256').update(fs.readFileSync(csvPath)).digest('hex'), DATA.source.sha256, 'rerun build_data.py');
  const code = 'import csv,json,sys; print(json.dumps(list(csv.DictReader(open(sys.argv[1],encoding="utf-8",newline="")))))';
  const expected = JSON.parse(execFileSync('python', ['-B', '-c', code, csvPath], { encoding: 'utf8' }));
  assert.equal(DATA.rows.length, 119);
  assert.deepEqual(DATA.rows, expected);
});

test('every card value is the published string, with unit and source locator', () => {
  for (const row of DATA.rows) {
    for (const group of M.card(row, DATA.columns)) {
      for (const f of group.fields) {
        assert.equal(f.value, row[f.name]);
        assert.ok(f.unit && f.lineage, `${f.name} has unit and lineage`);
      }
    }
  }
});

test('missing, n.v.t. and published zeros stay distinct', () => {
  assert.equal(M.classify(''), 'missing');
  assert.equal(M.classify('n.v.t.'), 'none');
  assert.equal(M.classify('0'), 'zero');
  assert.equal(M.classify('0.0'), 'zero');
  assert.equal(M.classify('17.5'), 'value');
  assert.equal(M.classify('Fase 0'), 'value');
});

test('Zwolle Hessenweg shows its real planning fields, not a zero-MW example', () => {
  const zlh = M.byId(DATA.rows, 'ZLH');
  assert.equal(zlh.deficit_1st_yr_km_afname_mw, '17.5');
  assert.equal(zlh.deficit_2035_km_afname_mw, '31.3');
  const fields = Object.fromEntries(M.card(zlh, DATA.columns).flatMap(g => g.fields).map(f => [f.name, f.status]));
  assert.equal(fields.deficit_1st_yr_km_afname_mw, 'value');
  assert.equal(fields.first_year_km_opwek, 'none');
  assert.equal(fields.flex_need_2035_afname_mwh, 'zero');
  const ratio = M.warnings(zlh).find(w => w.id === 'ratio');
  assert.ok(Math.abs(ratio.hours - 2099 / 17.5) < 1e-9);
  assert.match(ratio.text, /not a measured duration/);
});

test('the chronology counterexample keeps energy and power equal but not storage', () => {
  const c = M.counterexample({ annualMwh: 1000, peakMw: 1, shortHours: 4 });
  assert.equal(c.short.events, 250);
  assert.equal(c.short.totalMwh, 1000);
  assert.equal(c.long.hours, 1000);
  assert.equal(c.long.totalMwh, 1000);
  assert.equal(c.short.perEventMwh, 4);
  assert.equal(c.long.perEventMwh, 1000);
  assert.ok(M.counterexample({ annualMwh: 10000, peakMw: 1 }).error, 'more than a year is rejected');
  assert.ok(M.counterexample({ annualMwh: 0 }).error);
});

test('the brief separates requested evidence from evidence in hand and cites the source', () => {
  const row = M.byId(DATA.rows, 'HGV');
  const checklist = M.DEFAULT_CHECKLIST.map((item, i) => ({ ...item, status: i === 0 ? 'in-hand' : i === 1 ? 'not-needed' : 'requested' }));
  const { json, markdown } = M.brief({ row, columns: DATA.columns, checklist, source: DATA.source });
  assert.equal(json.station_id, 'HGV');
  assert.equal(json.evidence_in_hand.length, 1);
  assert.equal(json.evidence_requested.length, 4);
  assert.equal(json.source.sha256, DATA.source.sha256);
  assert.match(markdown, /## Evidence requested \(not yet obtained\)/);
  assert.match(markdown, /## Evidence already in hand\n- Chronological 15-minute load series/);
  assert.match(markdown, new RegExp(DATA.source.sha256));
  for (const [name, f] of Object.entries(json.published_fields)) assert.equal(f.value, row[name]);
});

// The language layer as a page in another language would load it (shared/i18n.js, then this folder's strings.js).
function i18nFor(lang) {
  const context = vm.createContext({ location: { search: `?lang=${lang}` }, URLSearchParams });
  for (const file of ['../../shared/i18n.js', '../strings.js']) {
    vm.runInContext(fs.readFileSync(fileURLToPath(new URL(file, import.meta.url)), 'utf8'), context, { filename: file });
  }
  return context.Draft.i18n;
}
const textFor = lang => { const i18n = i18nFor(lang); return M.localText(i18n.t, i18n.num, i18n.digits); };

test('counterexample errors carry a code and parameters next to the English message', () => {
  const positive = M.counterexample({ annualMwh: 0 });
  assert.equal(positive.code, 'positive');
  assert.equal(positive.error, 'Use positive values for energy, power and event length.');
  const over = M.counterexample({ annualMwh: 10000, peakMw: 1 });
  assert.equal(over.code, 'overYear');
  assert.deepEqual(over.params, { mw: 1, mwh: 10000, hours: 10000 });
  assert.equal(over.error, 'At 1 MW, 10000 MWh would take 10000 hours, more than a year.');
  const tooLong = M.counterexample({ annualMwh: 10, peakMw: 1, shortHours: 20 });
  assert.equal(tooLong.code, 'shortTooLong');
  assert.equal(tooLong.error, 'The short event cannot be longer than the single long event.');
  assert.equal(textFor('fa').error(over), 'با توان ۱ MW، تحویل ۱۰٬۰۰۰ MWh به ۱۰٬۰۰۰ ساعت زمان نیاز دارد که بیش از یک سال است.');
  assert.equal(textFor('en').error(positive), positive.error);
});

test('the English phrases are the model text and the published column metadata, so translations cannot drift', () => {
  const en = i18nFor('en').phrases.en;
  for (const c of DATA.columns) {
    assert.equal(en[`mp.field.${c.name}`], M.LABELS[c.name], `label of ${c.name}`);
    assert.equal(en[`mp.field.${c.name}.description`], c.description, `description of ${c.name}`);
    const unit = en[`mp.field.${c.name}.unit`];
    if (unit !== undefined) assert.equal(unit, c.unit, `unit of ${c.name}`);
  }
  for (const g of M.GROUPS) assert.equal(en[`mp.model.group.${g.key}`], g.title);
  for (const [code, text] of Object.entries(M.STATUS_TEXT)) assert.equal(en[`mp.model.status.${code}`], text);
  for (const [code, text] of Object.entries(M.STATUSES)) assert.equal(en[`mp.model.state.${code}`], text);
  for (const [key, text] of Object.entries(M.BRIEF_TEXT)) assert.equal(en[`mp.model.brief.${key}`], text);
  for (const item of M.DEFAULT_CHECKLIST) {
    assert.equal(en[`mp.model.item.${item.id}.text`], item.text);
    const owner = en[`mp.model.item.${item.id}.owner`];
    if (owner !== undefined) assert.equal(owner, item.owner);
  }
  // Every warning any station can raise has a phrase; the English phrase, filled in, is the model's own text.
  const ids = new Set();
  for (const row of DATA.rows) {
    for (const w of M.warnings(row)) {
      ids.add(w.id);
      const phrase = en[`mp.model.warning.${w.id}`];
      assert.equal(typeof phrase, 'string', `warning ${w.id} has a phrase`);
      assert.equal(phrase.replace('{hours}', w.hours === undefined ? '' : w.hours.toFixed(1)), w.text);
    }
  }
  assert.deepEqual([...ids].sort(), ['annual', 'bases', 'date', 'location', 'ratio', 'upstream', 'zero']);
});

test('a translated brief keeps the station ID, the published values, the locators and the source hash', () => {
  const row = M.byId(DATA.rows, 'ZLH');
  const checklist = M.DEFAULT_CHECKLIST.map((item, i) => ({ ...item, status: i === 0 ? 'in-hand' : 'requested' }));
  const english = M.brief({ row, columns: DATA.columns, checklist, notes: 'Vraag naar 2025', source: DATA.source });
  assert.equal(M.brief({ row, columns: DATA.columns, checklist, notes: 'Vraag naar 2025', source: DATA.source, text: textFor('en') }).markdown, english.markdown,
    'the English phrase tables reproduce the default brief');
  for (const lang of ['nl', 'fa', 'es-MX']) {
    const i18n = i18nFor(lang);
    assert.equal(i18n.lang, lang);
    const { json, markdown } = M.brief({ row, columns: DATA.columns, checklist, notes: 'Vraag naar 2025', source: DATA.source, text: textFor(lang) });
    assert.deepEqual(json, english.json, `${lang}: the JSON export never changes with the language`);
    assert.ok(markdown.startsWith(`# ${i18n.phrases[lang]['mp.model.brief.title'].replace('{name}', 'Zwolle Hessenweg').replace('{id}', 'ZLH')}\n`), `${lang}: translated title`);
    assert.notEqual(markdown, english.markdown, `${lang}: the Markdown is translated`);
    assert.ok(markdown.includes(DATA.source.sha256) && markdown.includes(DATA.source.file) && markdown.includes(DATA.source.reference_date), `${lang}: source cited as published`);
    for (const group of M.card(row, DATA.columns)) {
      for (const f of group.fields) {
        assert.ok(markdown.includes(`| ${String(f.value || '—').replace(/\|/g, '/')} |`), `${lang}: ${f.name} value as published`);
        assert.ok(markdown.includes(`| ${f.lineage} |`), `${lang}: ${f.name} locator as published`);
      }
    }
    assert.ok(markdown.includes('Vraag naar 2025'), `${lang}: notes kept as typed`);
  }
  const fa = M.brief({ row, columns: DATA.columns, checklist, source: DATA.source, text: textFor('fa') }).markdown;
  assert.match(fa, /«ساعت معادل»/, 'Farsi warnings are translated');
  assert.match(fa, /= ۱۱۹٫۹ «ساعت معادل»/, 'computed hours follow the language');
  assert.match(fa, /\| 17\.5 \| MW \|/, 'published 17.5 keeps its digits');
});
