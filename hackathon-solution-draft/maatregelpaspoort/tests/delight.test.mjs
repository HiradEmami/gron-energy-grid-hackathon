import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';
import '../model.js';
import '../delight.js';

// The small touches: forgiving search, share links, status icons, and the contracts between the pages, scripts, styles and phrases.
globalThis.window = globalThis;
const here = rel => fileURLToPath(new URL(rel, import.meta.url));
const read = rel => fs.readFileSync(here(rel), 'utf8');
new Function(read('../data.js'))();
const DATA = globalThis.PASSPORT_DATA, M = globalThis.PassportModel, DX = globalThis.PassportDelight;
const index = DX.index(DATA.rows, M.stationId);
const ids = DATA.rows.map(M.stationId);
const names = rows => rows.map(r => r.station_name);

test('search forgives case, accents, IDs, partial words and word order', () => {
  assert.equal(M.stationId(DX.search(index, 'hgv')[0]), 'HGV');
  assert.equal(M.stationId(DX.search(index, 'HOOG')[0]), 'HGV');
  assert.equal(M.stationId(DX.search(index, 'Hoogeveen (HGV)')[0]), 'HGV', 'a copied label finds its station');
  assert.deepEqual(names(DX.search(index, 'hessenweg zwolle')), ['Zwolle Hessenweg']);
  assert.deepEqual(names(DX.search(index, 'zwollehessenweg')), ['Zwolle Hessenweg'], 'spaces do not matter');
  assert.equal(DX.search(index, 'ZWÖLLE').length, DX.search(index, 'zwolle').length, 'accents are folded');
  assert.equal(M.stationId(DX.search(index, 'vvl۱۰')[0]), 'VVL10', 'Persian digits match Latin ones');
  assert.ok(DX.search(index, 'drenthe').length > 5, 'a province name finds its stations');
  assert.equal(DX.search(index, '').length, DATA.rows.length, 'no query keeps every station, in table order');
  assert.equal(DX.search(index, 'xyzq').length, 0);
});

test('every station is found by its ID and by its own name, best match first', () => {
  for (const row of DATA.rows) {
    const id = M.stationId(row);
    assert.equal(M.stationId(DX.search(index, id)[0]), id, `ID ${id}`);
    assert.ok(DX.search(index, row.station_name).includes(row), `name ${row.station_name}`);
  }
});

test('a search with no result offers close stations, never invented ones', () => {
  assert.deepEqual(names(DX.suggest(index, 'emen')), ['Emmen Weerdinge']);
  assert.deepEqual(names(DX.suggest(index, 'hogeveen')), ['Hoogeveen']);
  assert.equal(M.stationId(DX.suggest(index, 'hgw')[0]), 'HGV');
  assert.deepEqual(DX.suggest(index, 'xy'), [], 'too short to guess');
  assert.deepEqual(DX.suggest(index, 'qqqqqq'), []);
  for (const q of ['emen', 'zwole', 'hgw', 'tilburg cntrum']) for (const row of DX.suggest(index, q)) assert.ok(ids.includes(M.stationId(row)));
  assert.equal(DX.distance('emmen', 'emen'), 1);
  assert.equal(DX.distance('ab', 'ba'), 1, 'a swapped pair is one slip');
});

test('the share link carries the station and the checklist marks, and survives a round trip', () => {
  const defaultIds = M.DEFAULT_CHECKLIST.map(i => i.id);
  const list = M.DEFAULT_CHECKLIST.map((item, k) => ({ ...item, status: ['in-hand', 'not-needed', 'requested'][k % 3], note: 'private note' })).filter((_, k) => k !== 3);
  list.push({ id: 'custom-1', text: 'Ask about <b>Q4</b> & "more"', owner: 'Gemeente', status: 'in-hand', note: 'secret' });
  const hash = DX.encodeShare({ id: 'HGV', checklist: list, defaultIds });
  assert.ok(!/private|secret/.test(hash), 'notes never travel in a link');
  const back = DX.decodeShare(`#${hash}`, { ids: defaultIds, stations: ids });
  assert.equal(back.station, 'HGV');
  assert.equal(back.bad, false);
  assert.deepEqual(back.checklist.filter(i => !i.custom).map(i => [i.id, i.status]), list.filter(i => defaultIds.includes(i.id)).map(i => [i.id, i.status]));
  assert.deepEqual(back.checklist.filter(i => i.custom), [{ custom: true, text: 'Ask about <b>Q4</b> & "more"', owner: 'Gemeente', status: 'in-hand' }]);
});

test('a link that does not fit the table is ignored and flagged, never trusted', () => {
  const defaultIds = M.DEFAULT_CHECKLIST.map(i => i.id);
  const ctx = { ids: defaultIds, stations: ids };
  assert.equal(DX.decodeShare('#12', ctx), null, 'a slide number is not ours');
  assert.equal(DX.decodeShare('', ctx), null);
  assert.deepEqual(DX.decodeShare('#s=NOPE&k=rhrhrh', ctx), { station: null, checklist: DX.decodeShare('#k=rhrhrh', ctx).checklist, bad: true });
  assert.equal(DX.decodeShare('#s=HGV&k=zzzzzz', ctx).checklist, null);
  assert.equal(DX.decodeShare('#s=HGV&k=rh', ctx).bad, true, 'wrong length');
  const many = `#s=HGV&k=rrrrrr${Array.from({ length: 40 }, (_, i) => `&x=rItem${i}&o=Me`).join('')}`;
  assert.equal(DX.decodeShare(many, ctx).checklist.length, 6 + 12, 'custom items are capped');
  const long = DX.decodeShare(`#s=HGV&k=rrrrrr&x=r${'a'.repeat(500)}`, ctx).checklist.at(-1);
  assert.equal(long.text.length, 200);
  assert.equal(DX.decodeShare('#s=HGV&k=rrrrrr&x=x%20bad', ctx).checklist.length, 6, 'an unknown status code drops the item');
});

test('recent stations keep the newest first, without duplicates, up to six', () => {
  assert.deepEqual(DX.rememberRecent(['A', 'B', 'C'], 'B'), ['B', 'A', 'C']);
  assert.equal(DX.rememberRecent(['1', '2', '3', '4', '5', '6'], '7').length, 6);
});

test('storage failures are tolerated and the visit keeps its own copy', () => {
  assert.equal(DX.store.get('mp-test'), null);
  DX.store.set('mp-test', 'x');
  assert.equal(DX.store.get('mp-test'), 'x', 'no localStorage here, so the in-memory copy answers');
});

test('the four statuses have four different shapes, so colour is never the only cue', () => {
  const shapes = ['value', 'zero', 'none', 'missing'].map(s => DX.icon(s));
  assert.equal(new Set(shapes).size, 4);
  shapes.forEach(svg => assert.match(svg, /aria-hidden="true"/));
  assert.equal(DX.icon('nonsense'), '<svg class="si si-nonsense" viewBox="0 0 12 12" aria-hidden="true" focusable="false"></svg>');
});

// ---- phrases ----
function phrasesFor(lang) {
  const context = vm.createContext({ location: { search: `?lang=${lang}` }, URLSearchParams });
  for (const file of ['../../shared/i18n.js', '../strings.js']) vm.runInContext(read(file), context, { filename: file });
  return context.Draft.i18n;
}

test('every phrase the small touches use exists in all four languages, with the same placeholders', () => {
  const sources = ['../app.js', '../delight.js', '../presentation.js'].map(read).join('\n');
  const used = new Set([...sources.matchAll(/['"`](mp\.(?:dx|chart\.perEvent)[\w.${}]*)['"`]/g)].map(m => m[1]));
  const warnings = new Set();
  DATA.rows.forEach(r => M.warnings(r).forEach(w => warnings.add(w.id)));
  for (const id of warnings) used.add(`mp.dx.warn.title.${id}`);
  used.delete('mp.dx.warn.title.${w.id}');
  assert.ok(used.size > 40, `found ${used.size} keys`);
  const en = phrasesFor('en').phrases.en;
  for (const lang of ['en', 'nl', 'fa', 'es-MX']) {
    const table = phrasesFor(lang).phrases[lang];
    for (const key of used) {
      assert.equal(typeof table[key], 'string', `${lang} has ${key}`);
      assert.equal([...table[key].matchAll(/\{(\w+)\}/g)].map(m => m[1]).sort().join(), [...en[key].matchAll(/\{(\w+)\}/g)].map(m => m[1]).sort().join(), `${lang} ${key} keeps its placeholders`);
    }
  }
});

test('Farsi phrases write Persian digits and keep Latin only for names, units and keys', () => {
  const fa = phrasesFor('fa').phrases.fa;
  for (const [key, text] of Object.entries(fa)) {
    if (!key.startsWith('mp.dx.')) continue;
    assert.ok(!/[0-9]/.test(text.replace(/\{\w+\}/g, '')), `${key} has ASCII digits: ${text}`);
  }
  assert.match(fa['mp.dx.search.count.one'], /۱/);
  assert.match(fa['mp.dx.warn.title.zero'], /۰/);
  assert.ok(fa['mp.dx.search.help'].includes('‌'), 'zero-width non-joiner is used where Persian needs it');
});

// ---- contracts between the page, its scripts and its styles ----
test('every element the demo script asks for exists in index.html, and the presentation likewise', () => {
  for (const [html, script] of [['../index.html', '../app.js'], ['../presentation.html', '../presentation.js']]) {
    const page = read(html);
    const have = new Set([...page.matchAll(/\bid="([\w-]+)"/g)].map(m => m[1]));
    const asked = [...new Set([...read(script).matchAll(/\$\('([\w-]+)'\)/g)].map(m => m[1]))];
    assert.deepEqual(asked.filter(id => !have.has(id)), [], `${script} asks for ids missing from ${html}`);
  }
});

test('the pages load the new files, keep the classic-script, offline and no-inline-handler rules', () => {
  for (const file of ['../index.html', '../presentation.html']) {
    const html = read(file);
    assert.match(html, /<link rel="stylesheet" href="delight\.css">/, `${file} links delight.css`);
    assert.ok(html.indexOf('<script src="delight.js"></script>') > html.indexOf('<script src="model.js"></script>'), `${file} loads delight.js after the model`);
    assert.ok(!/\son[a-z]+\s*=/.test(html), `${file} has no inline handlers`);
    assert.ok(!/(?:src|href)="https?:/.test(html), `${file} stays offline`);
    assert.ok(!/type="module"/.test(html));
  }
  for (const file of ['../delight.js', '../app.js', '../presentation.js']) {
    const code = read(file);
    assert.ok(!/\beval\(|new Function\(|document\.write|XMLHttpRequest|fetch\(/.test(code), `${file}: no eval, no network`);
    assert.ok(!/https?:\/\//.test(code), `${file}: no external URLs`);
  }
  assert.ok(!/https?:\/\//.test(read('../delight.css').replace(/http:\/\/www\.w3\.org\/2000\/svg/g, '')), 'delight.css: no external URLs');
});

test('delight.css uses logical properties and honours reduced motion and print', () => {
  const css = read('../delight.css');
  assert.ok(!/(?:margin|padding|border)-(?:left|right)\b/.test(css), 'no physical margins, paddings or borders');
  assert.ok(!/text-align:\s*(?:left|right)\b/.test(css));
  assert.match(css, /@media \(prefers-reduced-motion: reduce\)[\s\S]*animation: none !important/);
  assert.match(css, /@media print/);
  assert.match(css, /@keyframes dx-fade/);
});

test('the new files use LF line endings only', () => {
  for (const file of ['../delight.js', '../delight.css', '../app.js', '../presentation.js', '../strings.js', '../index.html', '../presentation.html', './delight.test.mjs']) {
    assert.ok(!read(file).includes('\r'), `${file} has CR characters`);
  }
});
