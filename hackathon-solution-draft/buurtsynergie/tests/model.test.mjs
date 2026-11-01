import test from 'node:test';
import assert from 'node:assert/strict';
import '../model.js';

const M = globalThis.BuurtModel;
const near = (a, b, tol = 1e-8) => assert.ok(Math.abs(a - b) < tol, `${a} != ${b}`);
const RATE = 7.5;   // test value only; the demo supplies no tariff

test('the default day matches the prep guide: 188 kW at 10:00, 112 kWh over a 160 kW limit', () => {
  const r = M.analyse();
  near(r.peak, 188);
  assert.equal(r.peakTime, '10:00');
  near(r.excessKwh, 112);
  assert.equal(r.exceedanceHours, 4);
});

test('moving load keeps every company’s daily energy', () => {
  for (const fraction of [0, 0.3, 0.5, 1]) {
    for (const kind of ['complementary', 'synchronized']) {
      const r = M.analyse({ scenario: M.scenario(kind), fraction });
      r.energyBefore.forEach((e, i) => near(e, r.energyAfter[i], 1e-7));
      assert.ok(r.current.flat().every(v => v >= -1e-9), 'no negative demand');
    }
  }
});

test('moving all charging relocates the peak to the night instead of removing it', () => {
  const r = M.analyse({ fraction: 1 });
  near(r.peak, 152);
  assert.ok(r.peakStep < 16);
  assert.ok(r.peak < M.analyse({ fraction: 0 }).peak);
});

test('synchronized peaks give no diversity benefit', () => {
  near(M.analyse({ scenario: M.scenario('synchronized') }).diversityOriginal, 0, 1e-9);
  assert.ok(M.analyse().diversityOriginal > 0);
});

test('demand above the limit is reported, never clipped', () => {
  const r = M.analyse({ cap: 40 });
  assert.equal(Math.max(...r.group), r.peak);
  assert.ok(r.maxExcess > 0 && r.excessKwh > 0 && r.exceedanceHours > 0);
});

test('both allocation rules add up to the kW-max charge; no rate means no euros', () => {
  for (const fraction of [0, 0.5, 1]) {
    const r = M.analyse({ fraction, rate: RATE });
    assert.equal(r.totalCents, Math.round(r.peak * RATE * 100));
    for (const rule of ['energy', 'peak']) {
      assert.equal(r.allocation[rule].cents.reduce((a, b) => a + b, 0), r.totalCents);
      near(r.allocation[rule].shares.reduce((a, b) => a + b, 0), 1);
    }
  }
  for (const rate of [null, '', 'abc', -2]) {
    const r = M.analyse({ rate });
    assert.equal(r.rate, null);
    assert.ok(r.allocation.peak.cents.every(c => c === 0) && r.allocation.energy.cents.every(c => c === 0));
  }
  assert.equal(M.parseRate('4,25'), 4.25);
});

test('the rule changes who pays: after moving all charging, the depot pays most by peak share', () => {
  const r = M.analyse({ fraction: 1, rate: RATE });
  near(r.allocation.peak.shares[3], 100 / 152, 1e-12);
  assert.ok(r.allocation.peak.shares[3] > 3 * r.allocation.energy.shares[3]);
});

test('a shared peak never costs more than separate peaks', () => {
  for (const fraction of [0, 0.5, 1]) {
    const r = M.analyse({ fraction, rate: RATE });
    assert.ok(r.separateCents >= r.totalCents);
  }
});

test('flexible-load windows are validated and limited to the available load', () => {
  const overlap = M.analyse({ flex: { company: 3, from: 10, to: 14, target: 12, kw: 92 } });
  assert.match(overlap.flex.error, /overlaps/);
  assert.equal(overlap.movedKwh, 0);
  assert.match(M.analyse({ flex: { company: 3, from: 10, to: 14, target: 22, kw: 92 } }).flex.error, /within the same day/);
  const sync = M.analyse({ scenario: M.scenario('synchronized'), fraction: 1 });
  assert.ok(sync.flex.limited, 'the synchronized depot has less than 92 kW to move');
  assert.ok(sync.current.flat().every(v => v >= -1e-9));
});

test('CSV import accepts the exported format and rejects bad files', () => {
  const sc = M.parseCsv(M.toCsv(M.scenario()));
  assert.deepEqual(sc.names, ['Workshop', 'Cold store', 'Office', 'Charging depot']);
  sc.profiles.forEach((p, i) => p.forEach((v, s) => near(v, M.scenario().profiles[i][s], 1e-3)));
  const semicolon = 'tijd;A;B\n' + Array.from({ length: 96 }, (_, s) => `${M.timeLabel(s)};1,5;2`).join('\n');
  assert.equal(M.parseCsv(semicolon).profiles[0][0], 1.5);
  const rows = n => 'A,B\n' + Array.from({ length: n }, () => '1,2').join('\n');
  assert.throws(() => M.parseCsv(rows(95)), /96/);
  assert.throws(() => M.parseCsv('A\n' + Array.from({ length: 96 }, () => '1').join('\n')), /2 to 8/);
  assert.throws(() => M.parseCsv('A,B\n' + Array.from({ length: 96 }, (_, i) => (i === 5 ? '-1,2' : '1,2')).join('\n')), /non-negative/);
});

test('input errors carry a stable code and parameters next to the unchanged English message', () => {
  const caught = fn => {
    try { fn(); } catch (err) { return err; }
    return assert.fail('expected an error');
  };
  const rows = (n, bad = -1, line = '1') => 'A,B\n' + Array.from({ length: n }, (_, i) => (i === bad ? line : '1,2')).join('\n');
  const cases = [
    [() => M.parseCsv('A,B'), 'csvShort', {}, 'The file needs a header row and 96 rows of quarter-hour kW values.'],
    [() => M.parseCsv('A\n' + Array.from({ length: 96 }, () => '1').join('\n')), 'csvColumns', { found: 1 }, 'Use 2 to 8 company columns; found 1.'],
    [() => M.parseCsv(rows(95)), 'csvRows', { found: 95 }, 'Each company needs 96 quarter-hour values; found 95 data rows.'],
    [() => M.parseCsv(rows(96, 3)), 'csvRowLength', { row: 5, found: 1, expected: 2 }, 'Row 5 has 1 values; expected 2.'],
    [() => M.parseCsv(rows(96, 5, '-1,2')), 'csvValue', { row: 7, column: 'A', value: '-1' }, 'Row 7, column "A": "-1" is not a non-negative kW value.'],
  ];
  for (const [fn, code, params, message] of cases) {
    const err = caught(fn);
    assert.equal(err.code, code);
    assert.deepEqual(err.params, params);
    assert.equal(err.message, message);
  }
  const flex = f => M.analyse({ flex: { company: 3, from: 10, to: 14, target: 0, kw: 92, ...f } }).flex;
  assert.equal(flex({}).errorCode, null);
  assert.equal(flex({}).error, null);
  assert.deepEqual([flex({ from: 14, to: 10 }).errorCode, flex({ from: 14, to: 10 }).error], ['flexOrder', 'The flexible load needs a start before its end, within one day.']);
  assert.deepEqual([flex({ target: 22 }).errorCode, flex({ target: 22 }).error], ['flexDay', 'The new time window must fit within the same day.']);
  assert.deepEqual([flex({ target: 12 }).errorCode, flex({ target: 12 }).error], ['flexOverlap', 'The new time window overlaps the original one.']);
});
