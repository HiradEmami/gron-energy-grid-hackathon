import test from 'node:test';
import assert from 'node:assert/strict';
import '../model.js';

const M = globalThis.DonModel;
const ids = r => r.best.ids.join('+');

test('matches the prep guide: at 60 crew hours, 25% selects A+C+D and 65% selects A+B+C', () => {
  assert.equal(ids(M.evaluate({ weight: 25 })), 'A+C+D');
  assert.equal(ids(M.evaluate({ weight: 65 })), 'A+B+C');
  assert.equal(M.evaluate().considered, 32);
});

test('the reported best set beats or ties every feasible combination', () => {
  for (const budget of [0, 30, 60, 90, 120]) {
    for (const weight of [0, 25, 50, 65, 100]) {
      for (const allowOpen of [false, true]) {
        const r = M.evaluate({ budget, weight, allowOpen });
        for (const s of r.feasible) assert.ok(s.score <= r.best.score + 1e-9);
        assert.ok(r.best.hours <= budget);
        const chosen = r.packages.filter(p => r.best.ids.includes(p.id));
        chosen.forEach(p => p.requires.forEach(req => assert.ok(r.best.ids.includes(req), `${p.id} without ${req}`)));
        if (!allowOpen) assert.ok(chosen.every(p => !p.open), 'open conditions stay out');
      }
    }
  }
  assert.deepEqual(M.evaluate({ budget: 0 }).best.ids, []);
});

test('the choice flips exactly at 50%: A+C+D up to 50, A+B+C above', () => {
  const r = M.evaluate({ weight: 65 });
  assert.equal(r.segments.length, 2);
  assert.equal(r.segments[0].key, 'ACD');
  assert.equal(r.segments[1].key, 'ABC');
  assert.ok(Math.abs(r.segments[0].to - 50) < 1e-9);
  assert.equal(ids(M.evaluate({ weight: 50 })), 'A+C+D', 'the 50% tie goes to fewer hours');
  assert.deepEqual(r.stableRange.map(x => +x.toFixed(6)), [50, 100]);
});

test('ties prefer fewer hours, then package order', () => {
  const packages = [
    { id: 'A', name: 'One', hours: 10, social: 5, ready: 5, requires: [], open: false },
    { id: 'B', name: 'Two', hours: 8, social: 5, ready: 5, requires: [], open: false },
  ];
  assert.equal(ids(M.evaluate({ packages, budget: 10 })), 'B');
  assert.equal(ids(M.evaluate({ packages: packages.map(p => ({ ...p, hours: 8 })), budget: 8 })), 'A');
});

test('open conditions can be included only when explicitly assumed resolved', () => {
  const r = M.evaluate({ budget: 120, allowOpen: true });
  assert.deepEqual(r.best.ids, ['A', 'B', 'C', 'D', 'E']);
  assert.ok(!M.evaluate({ budget: 120 }).best.ids.includes('E'));
});

test('invalid packages are reported, not silently evaluated', () => {
  const base = M.example();
  const cycle = base.map(p => (p.id === 'A' ? { ...p, requires: ['B'] } : p));
  assert.match(M.evaluate({ packages: cycle }).errors.join(' '), /Circular prerequisites/);
  assert.match(M.validate(base.map(p => (p.id === 'C' ? { ...p, requires: ['Z'] } : p))).join(' '), /does not exist/);
  assert.match(M.validate(base.map(p => (p.id === 'C' ? { ...p, social: 11 } : p))).join(' '), /between 0 and 10/);
  assert.match(M.validate([...base, { ...base[0] }]).join(' '), /used twice/);
  assert.match(M.validate(Array.from({ length: 9 }, (_, i) => ({ ...base[0], id: 'ABCDEFGHI'[i] }))).join(' '), /1 to 8/);
});

test('every excluded combination carries a reason', () => {
  const r = M.evaluate();
  for (const s of r.all) assert.equal(s.feasible, s.reasons.length === 0);
  assert.ok(r.reasonCounts['Over the budget'] > 0 && r.reasonCounts['Missing a prerequisite'] > 0 && r.reasonCounts['Includes an open condition'] > 0);
});

test('every validation error also comes as a code with parameters, index for index', () => {
  const base = M.example();
  const codes = packages => M.check(packages).errorCodes.map(e => e.code);
  assert.deepEqual(M.check(base), { errors: [], errorCodes: [] });
  assert.deepEqual(M.evaluate().errorCodes, []);
  const cases = [
    [base.map(p => (p.id === 'A' ? { ...p, requires: ['B'] } : p)), 'circular_prerequisites'],
    [base.map(p => (p.id === 'C' ? { ...p, requires: ['Z'] } : p)), 'unknown_prerequisite'],
    [base.map(p => (p.id === 'C' ? { ...p, requires: ['C'] } : p)), 'requires_itself'],
    [base.map(p => (p.id === 'C' ? { ...p, social: 11 } : p)), 'social_out_of_range'],
    [base.map(p => (p.id === 'C' ? { ...p, ready: -1 } : p)), 'ready_out_of_range'],
    [base.map(p => (p.id === 'C' ? { ...p, hours: NaN } : p)), 'negative_hours'],
    [base.map(p => (p.id === 'C' ? { ...p, name: '  ' } : p)), 'missing_name'],
    [base.map(p => (p.id === 'C' ? { ...p, id: 'Z' } : p)), 'invalid_id'],
    [[...base, { ...base[0] }], 'duplicate_id'],
    [Array.from({ length: 9 }, (_, i) => ({ ...base[0], id: 'ABCDEFGHI'[i] })), 'package_count'],
  ];
  for (const [packages, code] of cases) {
    const { errors, errorCodes } = M.check(packages);
    assert.equal(errorCodes.length, errors.length, `${code}: one code per message`);
    assert.ok(codes(packages).includes(code), `${code} is reported`);
    assert.deepEqual(M.validate(packages), errors, 'validate still returns the English messages');
    assert.deepEqual(M.evaluate({ packages }).errorCodes, errorCodes);
  }
  const at = (packages, code) => M.check(packages).errorCodes.find(e => e.code === code).params;
  assert.deepEqual(at(cases[0][0], 'circular_prerequisites'), { path: ['A', 'B', 'A'] });
  assert.deepEqual(at(cases[1][0], 'unknown_prerequisite'), { id: 'C', requires: 'Z' });
  assert.deepEqual(at(cases[3][0], 'social_out_of_range'), { id: 'C', min: 0, max: 10 });
  assert.deepEqual(at(cases[7][0], 'invalid_id'), { position: 3, id: 'Z' });
  assert.deepEqual(at(cases[9][0], 'package_count'), { min: 1, max: 8 });
});

test('every exclusion reason also comes as a code with parameters, and the counts agree', () => {
  const KIND = { over_budget: 'Over the budget', missing_prerequisite: 'Missing a prerequisite', open_condition: 'Includes an open condition' };
  for (const [budget, allowOpen] of [[60, false], [0, false], [120, true]]) {
    const r = M.evaluate({ budget, allowOpen });
    for (const s of r.all) {
      assert.equal(s.reasonCodes.length, s.reasons.length);
      s.reasonCodes.forEach((c, i) => {
        assert.ok(c.code in KIND, `known code ${c.code}`);
        if (c.code === 'over_budget') assert.equal(s.reasons[i], `${c.params.over} h over budget`);
        if (c.code === 'missing_prerequisite') assert.equal(s.reasons[i], `${c.params.id} needs ${c.params.requires}`);
        if (c.code === 'open_condition') assert.equal(s.reasons[i], `${c.params.id} has an open condition`);
      });
    }
    assert.deepEqual(Object.fromEntries(Object.entries(r.reasonCountsByCode).map(([code, n]) => [KIND[code], n])), r.reasonCounts);
    assert.deepEqual(Object.keys(r.reasonCountsByCode).map(code => KIND[code]), Object.keys(r.reasonCounts), 'same order');
  }
  const abd = M.evaluate().all.find(s => s.key === 'ABDE');
  assert.deepEqual(abd.reasonCodes, [
    { code: 'over_budget', params: { over: 25 } },
    { code: 'missing_prerequisite', params: { id: 'D', requires: 'C' } },
    { code: 'open_condition', params: { id: 'E' } },
  ]);
});
