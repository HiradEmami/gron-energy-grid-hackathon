import test from 'node:test';
import assert from 'node:assert/strict';
import '../model.js';
import '../share.js';

const M = globalThis.DonModel;
const S = globalThis.DonShare;

test('the share link round-trips the page defaults and any edit', () => {
  const start = S.defaults();
  assert.deepEqual(S.decode(S.encode(start)), start, 'the example survives encode and decode');
  const edited = { ...start, budget: 85, weight: 30, open: true };
  edited.packages = start.packages.map(p => (p.id === 'B' ? { ...p, name: 'Eigen naam | “quoted” <b>', hours: 31.5, requires: ['A', 'C'] } : p));
  assert.deepEqual(S.decode(S.encode(edited)), edited);
  assert.equal(S.fromHash(S.toHash(edited)).packages[1].name, 'Eigen naam | “quoted” <b>');
  assert.deepEqual(S.fromHash(S.toHash(start)), start);
});

test('an untouched example name is not stored, so the link stays short and language-neutral', () => {
  const json = S.encode(S.defaults());
  assert.ok(!json.includes('Evidence review'));
  assert.ok(S.toHash(S.defaults()).length < 260, `short hash, got ${S.toHash(S.defaults()).length}`);
});

test('a hash that is not a share link is ignored; a broken share link reads as unreadable', () => {
  assert.equal(S.fromHash(''), null);
  assert.equal(S.fromHash('#3'), null);
  assert.equal(S.fromHash('#s=%E0%A4%A'), false, 'invalid percent-encoding');
  assert.equal(S.fromHash('#s=not json'), false);
  assert.equal(S.fromHash(`#s=${'x'.repeat(5000)}`), false, 'too long');
});

test('anything the page did not write is rejected, never half-applied', () => {
  const good = JSON.parse(S.encode(S.defaults()));
  const mutate = fn => { const copy = JSON.parse(JSON.stringify(good)); fn(copy); return JSON.stringify(copy); };
  const rejects = [
    '{}', '[]', '[2,60,65,0,[]]', 'null', '"text"',
    mutate(d => { d[0] = 2; }),
    mutate(d => { d.pop(); }),
    mutate(d => { d[1] = '60'; }),
    mutate(d => { d[2] = null; }),
    mutate(d => { d[4] = []; }),
    mutate(d => { d[4] = Array.from({ length: 9 }, (_, i) => ['ABCDEFGHI'[i], 0, 1, 1, 1, '', 0]); }),
    mutate(d => { d[4][0][0] = 'Z'; }),
    mutate(d => { d[4][1][0] = 'A'; }),
    mutate(d => { d[4][0] = 'A'; }),
    mutate(d => { d[4][0].pop(); }),
    mutate(d => { d[4][0][5] = ['B']; }),
  ];
  for (const text of rejects) assert.equal(S.decode(text), null, text);
  assert.equal(S.decode(undefined), null);
  assert.equal(S.decode(12), null);
});

test('numbers are clamped to the controls; scores and hours are left for the model to explain', () => {
  const state = S.decode(JSON.stringify([1, 9999, -5, 1, [['A', 'x', 12, 11, -1, 'ZZ', 0]]]));
  assert.equal(state.budget, S.BUDGET_MAX);
  assert.equal(state.weight, 0);
  assert.equal(state.open, true);
  assert.deepEqual(state.packages[0].requires, [], 'unknown IDs are dropped');
  assert.equal(state.packages[0].social, 11, 'out-of-range scores are kept, so the model reports them');
  assert.ok(M.evaluate({ packages: state.packages }).errors.length > 0);
  const hostile = S.decode(JSON.stringify([1, 60, 65, 0, [['A', 'n'.repeat(500), null, 'x', Infinity, 'A', 0]]]));
  assert.equal(hostile.packages[0].name.length, 80);
  assert.ok([hostile.packages[0].hours, hostile.packages[0].social, hostile.packages[0].ready].every(Number.isNaN), 'non-numbers become NaN');
});

test('a decoded link evaluates exactly like the inputs it came from', () => {
  const edited = { ...S.defaults(), budget: 90, weight: 40, open: true };
  const back = S.fromHash(S.toHash(edited));
  const a = M.evaluate({ packages: edited.packages, budget: edited.budget, weight: edited.weight, allowOpen: edited.open });
  const b = M.evaluate({ packages: back.packages, budget: back.budget, weight: back.weight, allowOpen: back.open });
  assert.deepEqual(b.best.ids, a.best.ids);
  assert.equal(b.best.score, a.best.score);
});
