/* Small, explicitly synthetic examples. Shared by the page and regression tests. */
(function (root) {
  'use strict';
  const sum = xs => xs.reduce((a, b) => a + b, 0);
  const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, Number.isFinite(Number(x)) ? Number(x) : lo));
  const gaussian = (t, center, width) => Math.exp(-0.5 * ((t - center) / width) ** 2);
  // 1 between start and end hours, 0 outside, with 45-minute linear ramps.
  const plateau = (t, start, end, ramp = 0.75) => Math.max(0, Math.min(1, (t - start + ramp) / ramp, (end + ramp - t) / ramp));
  // Authored winter-weekday shapes that peak at midday, like measured large-consumer demand in Drenthe
  // (see kit/). The depot's 92 kW midday top-up (10:00-14:00) can move to 00:00-04:00.
  function hubExample({ synchronized = false, shift = 50, cap = 160, allocation = 'energy', rate = null } = {}) {
    shift = synchronized ? 0 : clamp(shift, 0, 100) / 100;
    cap = clamp(cap, 40, 260);
    rate = rate === null || rate === '' || !Number.isFinite(Number(rate)) || Number(rate) < 0 ? null : Number(rate);
    const names = ['Workshop', 'Cold store', 'Office', 'Charging depot'];
    const base = names.map((_, company) => Array.from({ length: 96 }, (_, step) => {
      const t = step / 4;
      if (synchronized) return (company + 2) * (4 + 10 * gaussian(t, 12, 1.8));
      if (company === 0) return 12 + 44 * plateau(t, 7, 15.5);
      if (company === 1) return 34 + 8 * plateau(t, 10, 16);
      if (company === 2) return 6 + 30 * plateau(t, 8, 17.5) + 8 * plateau(t, 6.5, 8);
      return 8 + (step >= 40 && step < 56 ? 92 : 0);
    }));
    const profiles = base.map(xs => xs.slice());
    if (!synchronized) {
      for (let step = 40; step < 56; step++) profiles[3][step] -= 92 * shift;
      for (let step = 0; step < 16; step++) profiles[3][step] += 92 * shift;
    }
    const aggregate = Array.from({ length: 96 }, (_, step) => sum(profiles.map(xs => xs[step])));
    const original = Array.from({ length: 96 }, (_, step) => sum(base.map(xs => xs[step])));
    const peak = Math.max(...aggregate), peakStep = aggregate.indexOf(peak);
    const energy = profiles.map(xs => sum(xs) * 0.25);
    const baselineEnergy = base.map(xs => sum(xs) * 0.25);
    const standalonePeakSum = sum(base.map(xs => Math.max(...xs)));
    const weights = allocation === 'peak' ? profiles.map(xs => xs[peakStep]) : energy;
    const shares = weights.map(w => w / sum(weights));
    // The group's kW-max charge, assuming this day sets the month's peak. No rate is assumed.
    const totalCents = rate === null ? 0 : Math.round(peak * rate * 100);
    const cents = shares.map(s => Math.floor(totalCents * s));
    let remaining = totalCents - sum(cents);
    for (let i = 0; remaining > 0; i++, remaining--) cents[i % cents.length]++;
    return { names, profiles, base, aggregate, original, peak, peakStep, energy, baselineEnergy,
      standalonePeakSum, diversity: standalonePeakSum - Math.max(...original), cap, allocation,
      shiftedKwh: synchronized ? 0 : 92 * 4 * shift,
      excessKwh: sum(aggregate.map(v => Math.max(0, v - cap))) * 0.25,
      exceedanceHours: aggregate.filter(v => v > cap + 1e-8).length * 0.25,
      maxExcess: Math.max(0, peak - cap), rate, totalCents, shares, cents,
      assumption: 'Four authored quarter-hour demand profiles shaped like measured midday large-consumer peaks. No real customer data, connection rights or tariff; the rate is entered by the user and this day is assumed to set the month\'s peak.' };
  }
  const PACKAGES = Object.freeze([
    { id: 'A', name: 'Evidence review', hours: 12, social: 3, ready: 9, requires: [], unknown: false },
    { id: 'B', name: 'Depot flexibility study', hours: 28, social: 9, ready: 5, requires: ['A'], unknown: false },
    { id: 'C', name: 'Load-profile investigation', hours: 18, social: 4, ready: 8, requires: [], unknown: false },
    { id: 'D', name: 'Demand-coordination study', hours: 25, social: 8, ready: 6, requires: ['C'], unknown: false },
    { id: 'E', name: 'Siting feasibility study', hours: 20, social: 7, ready: 4, requires: [], unknown: true }
  ]);
  function planExample({ budget = 60, socialWeight = 65, allowUnknown = false } = {}) {
    budget = clamp(budget, 0, 120); socialWeight = clamp(socialWeight, 0, 100);
    const candidates = [];
    for (let mask = 0; mask < 32; mask++) {
      const items = PACKAGES.filter((_, i) => mask & (1 << i));
      const ids = items.map(i => i.id), hours = sum(items.map(i => i.hours));
      if (hours > budget || items.some(i => i.requires.some(id => !ids.includes(id))) || (!allowUnknown && items.some(i => i.unknown))) continue;
      const score = sum(items.map(i => (socialWeight * i.social + (100 - socialWeight) * i.ready) / 100));
      candidates.push({ ids, hours, score });
    }
    candidates.sort((a, b) => b.score - a.score || a.hours - b.hours || a.ids.join('').localeCompare(b.ids.join('')));
    return { best: candidates[0], runnerUp: candidates[1] || null, candidates, considered: 32, budget, socialWeight, allowUnknown,
      packages: PACKAGES,
      assumption: 'Five authored planning packages. Scores are additive preferences, not real benefits, legal priorities or physical MW.' };
  }
  root.IdeaPrepModels = Object.freeze({ hubExample, planExample, PACKAGES });
})(globalThis);
