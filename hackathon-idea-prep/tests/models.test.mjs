import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { createAppServer } from '../../scripts/dev_server.mjs';
import '../models.js';

const root = fileURLToPath(new URL('../../', import.meta.url));
const folder = path.join(root, 'hackathon-idea-prep');
const json = name => JSON.parse(fs.readFileSync(path.join(folder, name), 'utf8'));
const { hubExample, planExample } = globalThis.IdeaPrepModels;
const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-8, `${a} != ${b}`);

test('A shift conserves every company’s energy, retains cap violations and reconciles the kW-max charge', () => {
  const rate = 7.5;   // test value only; the guide supplies no tariff
  for (const shift of [0, 5, 50, 100]) {
    for (const allocation of ['energy', 'peak']) {
      const result = hubExample({ shift, cap: 40, allocation, rate });
      result.energy.forEach((energy, index) => near(energy, result.baselineEnergy[index]));
      assert.equal(result.totalCents, Math.round(result.peak * rate * 100));
      assert.equal(result.cents.reduce((a, b) => a + b, 0), result.totalCents);
      assert.ok(result.cents.every(Number.isInteger));
      near(result.shares.reduce((a, b) => a + b, 0), 1);
      assert.ok(result.aggregate.some(power => power > result.cap));
      assert.ok(result.excessKwh > 0);
      near(result.shiftedKwh, 368 * shift / 100);
      assert.ok(result.profiles.flat().every(power => power >= 0));
    }
  }
  assert.notDeepEqual(hubExample({ allocation: 'energy', rate }).cents, hubExample({ allocation: 'peak', rate }).cents);
  for (const missing of [null, '', 'abc', -1]) {
    const result = hubExample({ rate: missing });
    assert.equal(result.rate, null);
    assert.equal(result.totalCents, 0);
    assert.ok(result.cents.every(cents => cents === 0), 'no rate means no invented euros');
  }
});

test('Demand peaks at midday; moving all charging relocates the peak to the night', () => {
  const before = hubExample({ shift: 0 });
  assert.ok(before.peakStep >= 40 && before.peakStep < 56, 'peak inside the 10:00-14:00 charging window');
  const after = hubExample({ shift: 100 });
  assert.ok(after.peak < before.peak);
  assert.ok(after.peakStep < 16, 'the rebound peak falls in the 00:00-04:00 charging window');
  assert.equal(hubExample({ synchronized: true }).peakStep, 48, 'synchronized profiles peak together at 12:00');
});

test('Synchronized demand defeats diversity; original diversity is independent of shifting', () => {
  const same = hubExample({ synchronized: true, shift: 100 });
  near(same.diversity, 0);
  near(same.shiftedKwh, 0);
  assert.deepEqual(same.original, same.aggregate);
  const before = hubExample({ shift: 0 });
  const after = hubExample({ shift: 100 });
  near(before.diversity, after.diversity);
  assert.ok(before.diversity > 0);
  assert.equal(hubExample({ cap: 260 }).exceedanceHours, 0);
});

test('Planning choices reverse transparently; constraints hold over the complete control range', () => {
  assert.deepEqual(planExample({ socialWeight: 25 }).best.ids, ['A', 'C', 'D']);
  assert.deepEqual(planExample({ socialWeight: 65 }).best.ids, ['A', 'B', 'C']);
  assert.deepEqual(planExample({ budget: 0 }).best, { ids: [], hours: 0, score: 0 });
  assert.equal(planExample({ budget: 0 }).runnerUp, null);
  for (let budget = 0; budget <= 120; budget++) {
    for (const allowUnknown of [false, true]) {
      const result = planExample({ budget, allowUnknown });
      assert.equal(result.considered, 32);
      assert.ok(result.best.hours <= budget);
      for (const portfolio of result.candidates) {
        assert.ok(portfolio.score <= result.best.score + 1e-8);
        for (const id of portfolio.ids) {
          const item = result.packages.find(p => p.id === id);
          assert.ok(item.requires.every(required => portfolio.ids.includes(required)));
          assert.ok(allowUnknown || !item.unknown);
        }
      }
    }
  }
  assert.deepEqual(planExample({ budget: 120, allowUnknown: true }).best.ids, ['A', 'B', 'C', 'D', 'E']);
});

test('Evidence snapshots match authoritative sources and preserve panel disagreement', () => {
  for (const source of json('data/provenance.json').sources) {
    const raw = fs.readFileSync(path.join(root, source.source));
    assert.equal(createHash('sha256').update(raw).digest('hex'), source.sha256);
    if (source.source.endsWith('.json')) assert.deepEqual(JSON.parse(raw), json(source.snapshot));
  }
  const snapshot = json('data/review-snapshot.json');
  for (const [key, panel] of Object.entries(snapshot.panels)) {
    const original = json(`data/${key}-votes.json`);
    for (const row of panel.ideas) {
      const source = original.ideas.find(i => i.id === row.id);
      for (const [field, value] of Object.entries(row)) assert.deepEqual(value, source[field]);
    }
  }
  assert.equal(snapshot.panels.fable.ideas.find(i => i.id === 'WIN-04').group_rank, 7);
  // Python's standard CSV parser handles quoted fields without a second custom parser.
  const code = 'import csv,json,sys; rows=list(csv.DictReader(open(sys.argv[1],encoding="utf-8",newline=""))); print(json.dumps([dict(r,id=r["bottleneck_id_afname"].removesuffix("-a")) for r in rows if r["bottleneck_id_afname"] in {"HGV-a","ZLH-a","MSKZ-a"}]))';
  const expected = JSON.parse(execFileSync('python', ['-B', '-c', code, path.join(root, 'data/enexis_hs_ms_stations_ip2026_matrix.csv')], { encoding: 'utf8' }));
  assert.deepEqual(json('data/stations.json'), expected);
});

test('Root page has exactly four tabs; assets stay inside the requested folder', () => {
  const html = fs.readFileSync(path.join(root, 'hackathon-idea-prep.html'), 'utf8');
  assert.equal([...html.matchAll(/role="tab"/g)].length, 4);
  assert.equal([...html.matchAll(/role="tabpanel"/g)].length, 4);
  assert.doesNotMatch(html, /\son\w+\s*=|<script\s*>|{{PANELS}}|{{REFERENCES}}/);
  // Assets (images, stylesheets, scripts) stay inside the guide's folder; page links (the site navigation)
  // may point anywhere in the repository, but must resolve to a file that exists.
  for (const match of html.matchAll(/<(?:img|link|script)[^>]*(?:src|href)="([^"]+)"/g)) {
    const target = match[1];
    if (target.startsWith('#') || target.startsWith('https://')) continue;
    assert.ok(target.startsWith('hackathon-idea-prep/'), target);
    assert.ok(fs.existsSync(path.join(root, target)), target);
  }
  for (const match of html.matchAll(/<a[^>]*href="([^"]+)"/g)) {
    const target = match[1].split('#')[0];
    if (!target || match[1].startsWith('https://')) continue;
    assert.doesNotMatch(target, /^(\/|[a-z]+:)/, target);
    assert.ok(fs.existsSync(path.join(root, target)), target);
  }
  for (const match of html.matchAll(/<script[^>]+src="([^"]+)"/g)) assert.ok(match[1].startsWith('hackathon-idea-prep/'));
});

test('The public server serves the root guide and dependencies while withholding build code', async () => {
  const server = createAppServer();
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  try {
    const base = `http://127.0.0.1:${server.address().port}`;
    for (const route of ['/hackathon-idea-prep.html', '/hackathon-idea-prep/styles.css', '/hackathon-idea-prep/app.js', '/hackathon-idea-prep/data.js', '/hackathon-idea-prep/models.js', '/hackathon-idea-prep/data/stations.json']) {
      assert.equal((await fetch(base + route)).status, 200, route);
    }
    assert.equal((await fetch(base + '/hackathon-idea-prep/build.py')).status, 403);
  } finally { await new Promise(resolve => server.close(resolve)); }
});
