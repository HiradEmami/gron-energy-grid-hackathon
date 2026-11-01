import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

// The delight layer: the pure helpers (link codec, chart geometry), the phrase keys built at run time, and the
// safety rules for the files it adds. The page wiring itself is exercised in the browser.
const HERE = path.resolve(fileURLToPath(new URL('..', import.meta.url)));
const DRAFT = path.resolve(HERE, '..');
const read = rel => fs.readFileSync(path.join(HERE, rel), 'utf8');

globalThis.window = globalThis;
await import('../../shared/chart.js');
await import('../delight.js');
const P = globalThis.BuurtDelight.pure;
const D = globalThis.Draft;

test('the link codec round-trips the inputs and leaves uploaded profiles out', () => {
  const values = { scenario: 'synchronized', cap: '165', rate: '4.25', share: '75', company: '3', from: '9.5', to: '13', target: '1', kw: '60', muni: 'Emmen', profile: 'summer_weekday' };
  const allowed = { municipalities: ['Emmen', 'Assen'], profiles: ['summer_weekday', 'winter_weekday'] };
  assert.deepEqual(P.decode(`#${P.encode(values)}`, allowed), values);
  const uploaded = P.encode({ ...values, scenario: 'uploaded' });
  assert.ok(!/scenario=|company=/.test(uploaded), 'an uploaded scenario and its company index are never put in a link');
  assert.equal(P.encode({ cap: '160', rate: '' }), 'cap=160', 'empty values are skipped');
});

test('the link codec validates, clamps and ignores anything it does not know', () => {
  const allowed = { municipalities: ['Emmen'], profiles: ['winter_weekday'] };
  const out = P.decode('#cap=9999&rate=1e3&share=abc&muni=Narnia&profile=x&from=-3&to=24.1&target=0.3&kw=5&scenario=uploaded&company=9&evil=<script>', allowed);
  assert.deepEqual(out, { cap: '300', to: '24', target: '0.25', kw: '5' });
  assert.equal(P.decode('#metrics'), null, 'a plain anchor is not state');
  assert.equal(P.decode(''), null);
  assert.equal(P.decode('#cap=abc'), null);
  assert.equal(P.clean('rate', '4,25'), '4.25', 'a decimal comma is accepted');
  assert.equal(P.clean('rate', '-2'), null);
  assert.equal(P.clean('cap', '163'), '165', 'values snap to the control step');
});

test('chart geometry read back from the SVG matches shared/chart.js', () => {
  const svg = { attrs: {}, html: '', setAttribute(k, v) { this.attrs[k] = v; }, getAttribute(k) { return this.attrs[k] ?? null; } };
  Object.defineProperty(svg, 'innerHTML', { set(v) { this.html = v; }, get() { return this.html; } });
  const yMax = 203.04, steps = 96;
  D.chart(svg, { steps, yMax, unit: 'kW', xTicks: D.hourTicks(), series: [{ values: Array(steps).fill(50), color: 'red' }] });
  svg.querySelectorAll = () => [...svg.html.matchAll(/<line ([^>]*)\/>/g)].map(m => {
    const attrs = Object.fromEntries([...m[1].matchAll(/([\w-]+)="([^"]*)"/g)].map(a => [a[1], a[2]]));
    return { getAttribute: k => attrs[k] ?? null };
  });
  const g = P.geometry(svg, yMax, steps);
  assert.deepEqual([g.W, g.H, g.x0, g.x1, g.yTop, g.yBase], [760, 300, 52, 746, 20, 270]);
  const top = P.niceTop(yMax);
  const chartY = v => 20 + (300 - 20 - 30) * (1 - v / top);
  for (const v of [0, 37.5, 100, top]) assert.ok(Math.abs(P.yAt(g, v) - chartY(v)) < 1e-9, `y(${v})`);
  // The quarter hour under the pointer is the one whose step the chart draws there.
  assert.equal(P.stepAtView(g, P.xAt(g, 40)), 40);
  assert.equal(P.stepAtView(g, 0), 0);
  assert.equal(P.stepAtView(g, 10000), steps - 1);
  assert.ok(Math.abs(P.xAt(g, 0) - (52 + (746 - 52) * 0.5 / steps)) < 1e-9, 'the crosshair sits mid-step, like the markers');
});

test('phrase keys built at run time exist in all four languages', () => {
  const context = vm.createContext({});
  for (const file of ['shared/i18n.js', 'buurtsynergie/strings.js']) vm.runInContext(fs.readFileSync(path.join(DRAFT, file), 'utf8'), context, { filename: file });
  const { phrases, CODES } = context.Draft.i18n;
  const dynamic = ['peak', 'excess', 'diversity', 'moved'].map(k => `bs.dx.why.${k}`);
  for (const code of CODES) for (const key of dynamic) assert.ok(phrases[code][key], `${code} has ${key}`);
  // Every delight phrase is used somewhere (a leftover key is dead weight in four languages).
  const sources = ['app.js', 'delight.js', 'presentation.js', 'index.html', 'presentation.html'].map(read).join('\n');
  const own = Object.keys(phrases.en).filter(k => k.startsWith('bs.dx.'));
  assert.ok(own.length >= 50);
  const unused = own.filter(k => !sources.includes(k) && !dynamic.includes(k));
  assert.deepEqual(unused, [], 'every bs.dx.* phrase is used');
});

test('the added files stay offline, handler-free and LF', () => {
  for (const file of ['delight.js', 'delight.css', 'app.js', 'presentation.js', 'index.html', 'presentation.html', 'strings.js']) {
    const text = read(file);
    assert.ok(!text.includes('\r'), `${file} uses LF`);
    assert.ok(!/\son[a-z]+\s*=\s*["']/i.test(text.replace(/data-i18n[\w-]*="[^"]*"/g, '')), `${file} has no inline on* handlers`);
    assert.ok(!/\beval\s*\(|new Function\s*\(/.test(text), `${file} does not evaluate strings`);
    assert.ok(!/(src|href)\s*=\s*"https?:\/\//.test(text) && !/@import|url\(\s*["']?https?:/.test(text), `${file} loads nothing from the network`);
    assert.ok(!/^\s*(import|export)\s/m.test(text) || file.endsWith('.html'), `${file} is a classic script`);
  }
  const html = read('index.html');
  assert.ok(html.indexOf('delight.js') < html.indexOf('app.js'), 'delight.js loads before app.js');
  assert.match(html, /href="delight\.css"/);
  assert.match(read('presentation.html'), /href="delight\.css"/);
});
