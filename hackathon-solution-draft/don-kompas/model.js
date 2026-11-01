/* DON-Kompas model: choose which small set of work packages to investigate first under a crew-hours budget,
   with prerequisites, open conditions and a visible preference weight. Pure functions; shared by the demo,
   the presentation and the tests. */
(function (root) {
  'use strict';
  const MAX_PACKAGES = 8;
  const IDS = 'ABCDEFGH'.split('');
  const sum = xs => xs.reduce((a, b) => a + b, 0);

  // Authored examples, identical to the prep guide's worked example. Hours are planning crew effort, not
  // hackathon time; scores are 0-10 preferences, not euros, MW or legal priority.
  const EXAMPLE = Object.freeze([
    { id: 'A', name: 'Evidence review', hours: 12, social: 3, ready: 9, requires: [], open: false },
    { id: 'B', name: 'Depot flexibility study', hours: 28, social: 9, ready: 5, requires: ['A'], open: false },
    { id: 'C', name: 'Load-profile investigation', hours: 18, social: 4, ready: 8, requires: [], open: false },
    { id: 'D', name: 'Demand-coordination study', hours: 25, social: 8, ready: 6, requires: ['C'], open: false },
    { id: 'E', name: 'Siting feasibility study', hours: 20, social: 7, ready: 4, requires: [], open: true },
  ]);
  const example = () => EXAMPLE.map(p => ({ ...p, requires: p.requires.slice() }));

  // Each problem is reported twice: an English sentence in errors (unchanged) and, at the same index, a code with
  // its parameters in errorCodes, so a page can word it in another language.
  function check(packages) {
    const errors = [], errorCodes = [];
    const fail = (message, code, params) => {
      if (errors.includes(message)) return;
      errors.push(message);
      errorCodes.push({ code, params });
    };
    if (!Array.isArray(packages) || packages.length < 1 || packages.length > MAX_PACKAGES) fail(`Use 1 to ${MAX_PACKAGES} packages.`, 'package_count', { min: 1, max: MAX_PACKAGES });
    const ids = packages.map(p => p.id);
    ids.forEach((id, i) => {
      if (!IDS.includes(id)) fail(`Package ${i + 1} has an invalid ID "${id}".`, 'invalid_id', { position: i + 1, id });
      if (ids.indexOf(id) !== i) fail(`ID ${id} is used twice.`, 'duplicate_id', { id });
    });
    packages.forEach(p => {
      const label = `Package ${p.id}`;
      if (!String(p.name || '').trim()) fail(`${label} needs a name.`, 'missing_name', { id: p.id });
      if (!(Number.isFinite(p.hours) && p.hours >= 0)) fail(`${label}: hours must be 0 or more.`, 'negative_hours', { id: p.id });
      for (const key of ['social', 'ready']) {
        if (!(Number.isFinite(p[key]) && p[key] >= 0 && p[key] <= 10)) {
          fail(`${label}: ${key === 'social' ? 'societal value' : 'readiness'} must be between 0 and 10.`, key === 'social' ? 'social_out_of_range' : 'ready_out_of_range', { id: p.id, min: 0, max: 10 });
        }
      }
      (p.requires || []).forEach(r => {
        if (r === p.id) fail(`${label} cannot require itself.`, 'requires_itself', { id: p.id });
        else if (!ids.includes(r)) fail(`${label} requires ${r}, which does not exist.`, 'unknown_prerequisite', { id: p.id, requires: r });
      });
    });
    // Circular prerequisites make every set containing them infeasible; report them instead.
    const byId = Object.fromEntries(packages.map(p => [p.id, p]));
    const state = {};
    const visit = (id, path) => {
      if (state[id] === 'done' || !byId[id]) return;
      if (state[id] === 'active') { fail(`Circular prerequisites: ${[...path, id].join(' → ')}.`, 'circular_prerequisites', { path: [...path, id] }); return; }
      state[id] = 'active';
      (byId[id].requires || []).forEach(r => visit(r, [...path, id]));
      state[id] = 'done';
    };
    ids.forEach(id => visit(id, []));
    return { errors, errorCodes };
  }

  const validate = packages => check(packages).errors;

  const scoreAt = (set, w) => (w * set.S + (100 - w) * set.R) / 100;
  // Higher score first, then fewer hours, then package ID order. No hidden bonus.
  const better = (a, b, w) => (scoreAt(b, w) - scoreAt(a, w)) || (a.hours - b.hours) || a.key.localeCompare(b.key);

  function enumerate(packages, budget, allowOpen) {
    const n = packages.length, all = [];
    for (let mask = 0; mask < 2 ** n; mask++) {
      const items = packages.filter((_, i) => mask & (1 << i));
      const ids = items.map(p => p.id);
      const hours = sum(items.map(p => p.hours));
      // reasons holds English sentences; reasonCodes holds the same reasons, index for index, as codes with parameters.
      const reasons = [], reasonCodes = [];
      const exclude = (message, code, params) => { reasons.push(message); reasonCodes.push({ code, params }); };
      if (hours > budget) exclude(`${+(hours - budget).toFixed(2)} h over budget`, 'over_budget', { over: +(hours - budget).toFixed(2) });
      items.forEach(p => (p.requires || []).forEach(r => { if (!ids.includes(r)) exclude(`${p.id} needs ${r}`, 'missing_prerequisite', { id: p.id, requires: r }); }));
      if (!allowOpen) items.filter(p => p.open).forEach(p => exclude(`${p.id} has an open condition`, 'open_condition', { id: p.id }));
      all.push({ ids, key: ids.join(''), hours, S: sum(items.map(p => p.social)), R: sum(items.map(p => p.ready)), feasible: reasons.length === 0, reasons, reasonCodes });
    }
    return all;
  }

  // Feasibility does not depend on the weight and every score is linear in it, so the winner changes only at
  // exact crossing points. Scan to find the order, then solve each boundary exactly.
  function breakEven(feasible) {
    if (!feasible.length) return [];
    const winnerAt = w => feasible.reduce((best, s) => (better(s, best, w) < 0 ? s : best));
    const segments = [];
    let prev = winnerAt(0);
    let from = 0;
    for (let k = 1; k <= 2000; k++) {
      const w = k * 0.05;
      const win = winnerAt(w);
      if (win.key !== prev.key) {
        const slope = (win.S - win.R) - (prev.S - prev.R);
        const exact = slope !== 0 ? 100 * (prev.R - win.R) / slope : w;
        const boundary = Math.min(w, Math.max(w - 0.05, exact));
        segments.push({ from, to: boundary, ids: prev.ids, key: prev.key });
        from = boundary;
        prev = win;
      }
    }
    segments.push({ from, to: 100, ids: prev.ids, key: prev.key });
    return segments;
  }

  function evaluate({ packages = example(), budget = 60, weight = 65, allowOpen = false } = {}) {
    const { errors, errorCodes } = check(packages);
    if (errors.length) return { errors, errorCodes, packages };
    const b = Math.max(0, Number(budget) || 0), w = Math.min(100, Math.max(0, Number(weight) || 0));
    const all = enumerate(packages, b, allowOpen);
    const feasible = all.filter(s => s.feasible).sort((x, y) => better(x, y, w));
    feasible.forEach(s => { s.score = scoreAt(s, w); });
    all.forEach(s => { s.score = scoreAt(s, w); });
    const best = feasible[0];
    const byId = Object.fromEntries(packages.map(p => [p.id, p]));
    const contributions = best.ids.map(id => ({ id, name: byId[id].name, hours: byId[id].hours, social: w * byId[id].social / 100, ready: (100 - w) * byId[id].ready / 100 }));
    const segments = breakEven(feasible);
    const here = segments.find(s => w >= s.from - 1e-9 && w <= s.to + 1e-9 && s.key === best.key) || null;
    const reasonCounts = {};
    all.filter(s => !s.feasible).forEach(s => s.reasons.forEach(r => {
      const kind = /over budget/.test(r) ? 'Over the budget' : /needs/.test(r) ? 'Missing a prerequisite' : 'Includes an open condition';
      reasonCounts[kind] = (reasonCounts[kind] || 0) + 1;
    }));
    // The same counts keyed by reason code (over_budget, missing_prerequisite, open_condition), in the same order.
    const reasonCountsByCode = {};
    all.filter(s => !s.feasible).forEach(s => s.reasonCodes.forEach(({ code }) => { reasonCountsByCode[code] = (reasonCountsByCode[code] || 0) + 1; }));
    return { errors: [], errorCodes: [], packages, budget: b, weight: w, allowOpen, considered: all.length, all, feasible, best, runnerUp: feasible[1] || null, contributions, segments, stableRange: here ? [here.from, here.to] : null, reasonCounts, reasonCountsByCode };
  }

  root.DonModel = Object.freeze({ MAX_PACKAGES, IDS, EXAMPLE, example, validate, check, evaluate, breakEven, scoreAt });
})(globalThis);
