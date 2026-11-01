import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

// Every page offers the same phrases in all four languages, and every key a page uses exists.
const DRAFT = path.resolve(fileURLToPath(new URL('..', import.meta.url)));
const PAGES = { landing: '', buurtsynergie: 'buurtsynergie', 'don-kompas': 'don-kompas', maatregelpaspoort: 'maatregelpaspoort' };
const read = rel => fs.readFileSync(path.join(DRAFT, rel), 'utf8');
const placeholders = text => [...text.matchAll(/\{(\w+)\}/g)].map(m => m[1]).sort().join(',');
const tags = text => [...text.matchAll(/<(\/?\w+)([^>]*)>/g)].map(m => m[1] + (m[2].match(/href="[^"]*"/) || [''])[0]).join(' ');

function load(...files) {
  const context = vm.createContext({});
  for (const file of files) vm.runInContext(read(file), context, { filename: file });
  return context.Draft.i18n;
}

function checkTable(i18n, keys) {
  const en = i18n.phrases.en;
  for (const code of i18n.CODES) {
    const table = i18n.phrases[code];
    const missing = keys.filter(k => !(k in table));
    assert.deepEqual(missing, [], `${code} is missing phrases`);
    for (const key of keys) {
      assert.equal(typeof table[key], 'string', `${code} ${key} is a string`);
      assert.ok(table[key].trim(), `${code} ${key} is not empty`);
      assert.equal(placeholders(table[key]), placeholders(en[key]), `${code} ${key} keeps the placeholders of the English phrase`);
      assert.equal(tags(table[key]), tags(en[key]), `${code} ${key} keeps the markup of the English phrase`);
    }
  }
  // Farsi uses another script, so an unchanged English sentence there was never translated.
  // A phrase that is the same in all four languages is a name (BuurtSynergie, PowerUp Drenthe 2026) and stays as it is.
  const isName = k => i18n.CODES.every(code => i18n.phrases[code][k] === en[k]);
  const untranslated = keys.filter(k => i18n.phrases.fa[k] === en[k] && /[a-z]{4,}/.test(en[k]) && !isName(k));
  assert.deepEqual(untranslated, [], 'Farsi phrases are translated');
}

test('shared: the common phrases exist in all four languages', () => {
  const i18n = load('shared/i18n.js');
  assert.deepEqual([...i18n.CODES], ['en', 'nl', 'fa', 'es-MX']);
  checkTable(i18n, Object.keys(i18n.phrases.en));
  assert.equal(i18n.lang, 'en', 'without a browser the layer falls back to English');
});

test('shared: language codes resolve to the four supported languages', () => {
  const { match } = load('shared/i18n.js');
  assert.equal(match('nl-BE'), 'nl');
  assert.equal(match('es'), 'es-MX');
  assert.equal(match('ES-mx'), 'es-MX');
  assert.equal(match('fa-IR'), 'fa');
  assert.equal(match('de'), null);
  assert.equal(match(''), null);
});

for (const [name, folder] of Object.entries(PAGES)) {
  const at = file => (folder ? `${folder}/${file}` : file);

  test(`${name}: every phrase exists in all four languages`, () => {
    const shared = Object.keys(load('shared/i18n.js').phrases.en);
    const i18n = load('shared/i18n.js', at('strings.js'));
    const own = Object.keys(i18n.phrases.en).filter(k => !shared.includes(k));
    assert.ok(own.length > 0, `${at('strings.js')} adds phrases`);
    checkTable(i18n, own);
  });

  test(`${name}: every key the pages use is defined`, () => {
    const i18n = load('shared/i18n.js', at('strings.js'));
    const pages = fs.readdirSync(path.join(DRAFT, folder)).filter(f => /\.html$/.test(f));
    const scripts = fs.readdirSync(path.join(DRAFT, folder)).filter(f => /\.js$/.test(f) && !/^(data|strings)\.js$/.test(f));
    const used = new Set();
    for (const page of pages) {
      const html = read(at(page));
      assert.match(html, /<script src="(\.\.\/)?shared\/i18n\.js"><\/script>/, `${page} loads the language layer`);
      assert.match(html, /<script src="strings\.js"><\/script>/, `${page} loads its phrases`);
      assert.match(html, /data-lang-switch/, `${page} offers the language switcher`);
      for (const m of html.matchAll(/data-i18n(?:-html)?="([^"]+)"/g)) used.add(m[1]);
      for (const m of html.matchAll(/data-i18n-attr="([^"]+)"/g)) m[1].split(';').forEach(pair => used.add(pair.split(':')[1].trim()));
    }
    for (const script of scripts) {
      for (const m of read(at(script)).matchAll(/\bt\(\s*['"]([\w.-]+)['"]/g)) used.add(m[1]);
    }
    const undefinedKeys = [...used].filter(k => !(k in i18n.phrases.en));
    assert.deepEqual(undefinedKeys, [], 'keys used without a phrase');
  });
}
