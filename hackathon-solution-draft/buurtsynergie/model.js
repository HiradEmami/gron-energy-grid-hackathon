/* BuurtSynergie model: a group of companies under one assumed limit, one movable load, and the split of the
   group's kW-max charge. Pure functions; shared by the demo, the presentation and the tests. */
(function (root) {
  'use strict';
  const STEPS = 96;
  const DT = 0.25;
  const sum = xs => xs.reduce((a, b) => a + b, 0);
  const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
  const gaussian = (t, center, width) => Math.exp(-0.5 * ((t - center) / width) ** 2);
  // 1 between start and end hours, 0 outside, with 45-minute linear ramps.
  const plateau = (t, start, end, ramp = 0.75) => Math.max(0, Math.min(1, (t - start + ramp) / ramp, (end + ramp - t) / ramp));
  const timeLabel = step => `${String(Math.floor(step / 4)).padStart(2, '0')}:${String((step % 4) * 15).padStart(2, '0')}`;

  // Authored winter-weekday examples shaped like measured large-consumer demand in Drenthe, which peaks at
  // weekday midday. They are not measurements of any company.
  const COMPANIES = Object.freeze([
    { name: 'Workshop', note: 'Day shift 07:00–15:30' },
    { name: 'Cold store', note: 'Constant cooling; door traffic 10:00–16:00' },
    { name: 'Office', note: 'Offices and heat pumps 08:00–17:30, morning warm-up' },
    { name: 'Charging depot', note: 'Delivery vans topped up 10:00–14:00' },
  ]);
  // Hours. The depot's 92 kW top-up can move to the night.
  const DEFAULT_FLEX = Object.freeze({ company: 3, from: 10, to: 14, target: 0, kw: 92 });
  // Input errors keep their English message and also carry a stable code (and parameters), so pages can translate them.
  const FLEX_ERRORS = Object.freeze({
    flexOrder: 'The flexible load needs a start before its end, within one day.',
    flexDay: 'The new time window must fit within the same day.',
    flexOverlap: 'The new time window overlaps the original one.',
  });
  const fail = (code, params, message) => Object.assign(new Error(message), { code, params });

  function scenario(kind = 'complementary') {
    const profiles = COMPANIES.map((_, c) => Array.from({ length: STEPS }, (_, s) => {
      const t = s / 4;
      if (kind === 'synchronized') return (c + 2) * (4 + 10 * gaussian(t, 12, 1.8));
      if (c === 0) return 12 + 44 * plateau(t, 7, 15.5);
      if (c === 1) return 34 + 8 * plateau(t, 10, 16);
      if (c === 2) return 6 + 30 * plateau(t, 8, 17.5) + 8 * plateau(t, 6.5, 8);
      return 8 + (s >= 40 && s < 56 ? 92 : 0);
    }));
    return { kind, names: COMPANIES.map(c => c.name), notes: COMPANIES.map(c => c.note), profiles };
  }

  // CSV with a header of company names (optionally a first time column) and 96 rows of kW values.
  function parseCsv(text) {
    const lines = String(text).replace(/^﻿/, '').split(/\r?\n/).map(l => l.trim()).filter(Boolean);
    if (lines.length < 2) throw fail('csvShort', {}, 'The file needs a header row and 96 rows of quarter-hour kW values.');
    const sep = lines[0].includes(';') ? ';' : ',';
    let header = lines[0].split(sep).map(h => h.trim());
    const rows = lines.slice(1).map(l => l.split(sep).map(v => v.trim()));
    if (/^(time|tijd|kwartier|quarter|t)$/i.test(header[0]) || rows.every(r => /^\d{1,2}:\d{2}$/.test(r[0]))) {
      header = header.slice(1);
      rows.forEach(r => r.shift());
    }
    if (header.length < 2 || header.length > 8) throw fail('csvColumns', { found: header.length }, `Use 2 to 8 company columns; found ${header.length}.`);
    if (rows.length !== STEPS) throw fail('csvRows', { found: rows.length }, `Each company needs 96 quarter-hour values; found ${rows.length} data rows.`);
    const profiles = header.map(() => []);
    rows.forEach((r, i) => {
      if (r.length !== header.length) throw fail('csvRowLength', { row: i + 2, found: r.length, expected: header.length }, `Row ${i + 2} has ${r.length} values; expected ${header.length}.`);
      r.forEach((raw, c) => {
        const value = Number(sep === ';' ? raw.replace(',', '.') : raw);
        if (raw === '' || !Number.isFinite(value) || value < 0) throw fail('csvValue', { row: i + 2, column: header[c], value: raw }, `Row ${i + 2}, column "${header[c]}": "${raw}" is not a non-negative kW value.`);
        profiles[c].push(value);
      });
    });
    const names = header.map((h, i) => h || `Company ${i + 1}`);
    return { kind: 'uploaded', names, notes: names.map(() => 'Uploaded profile'), profiles };
  }

  function toCsv(sc) {
    const head = ['time', ...sc.names.map(n => (/[",]/.test(n) ? `"${n.replace(/"/g, '""')}"` : n))].join(',');
    return [head, ...Array.from({ length: STEPS }, (_, s) => [timeLabel(s), ...sc.profiles.map(p => +p[s].toFixed(3))].join(','))].join('\n') + '\n';
  }

  // Floor each share to whole cents, then give the leftover cents to the largest remainders (ties: list order).
  function splitCents(totalCents, weights) {
    const total = sum(weights);
    if (!(totalCents > 0) || !(total > 0)) return weights.map(() => 0);
    const exact = weights.map(w => totalCents * w / total);
    const cents = exact.map(Math.floor);
    const order = exact.map((x, i) => [x - cents[i], i]).sort((a, b) => b[0] - a[0] || a[1] - b[1]);
    for (let k = 0, left = totalCents - sum(cents); left > 0; k++, left--) cents[order[k % order.length][1]]++;
    return cents;
  }

  function parseRate(rate) {
    if (rate === null || rate === undefined || String(rate).trim() === '') return null;
    const value = Number(String(rate).replace(',', '.'));
    return Number.isFinite(value) && value >= 0 ? value : null;
  }

  function analyse({ scenario: sc = scenario(), flex = DEFAULT_FLEX, fraction = 0.5, cap = 160, rate = null } = {}) {
    const n = sc.profiles.length;
    const base = sc.profiles.map(p => p.slice());
    const current = base.map(p => p.slice());
    const f = clamp(Number(fraction) || 0, 0, 1);
    const company = clamp(Math.round(Number(flex.company) || 0), 0, n - 1);
    const from = Math.round(Number(flex.from) * 4), to = Math.round(Number(flex.to) * 4), target = Math.round(Number(flex.target) * 4);
    const length = to - from;
    let flexErrorCode = null;
    if (!(from >= 0 && to <= STEPS && length > 0)) flexErrorCode = 'flexOrder';
    else if (!(target >= 0 && target + length <= STEPS)) flexErrorCode = 'flexDay';
    else if (target < to && from < target + length) flexErrorCode = 'flexOverlap';
    const flexError = flexErrorCode ? FLEX_ERRORS[flexErrorCode] : null;
    let perStep = 0, available = 0;
    if (!flexError) {
      available = Math.min(...base[company].slice(from, to));
      perStep = Math.min(Math.max(0, Number(flex.kw) || 0), available) * f;
      for (let s = from; s < to; s++) current[company][s] -= perStep;
      for (let k = 0; k < length; k++) current[company][target + k] += perStep;
    }
    const total = ps => Array.from({ length: STEPS }, (_, s) => sum(ps.map(p => p[s])));
    const group = total(current), original = total(base);
    const peak = Math.max(...group), peakStep = group.indexOf(peak);
    const originalPeak = Math.max(...original), originalPeakStep = original.indexOf(originalPeak);
    const companyPeaks = current.map(p => Math.max(...p));
    const originalCompanyPeaks = base.map(p => Math.max(...p));
    const limit = Math.max(0, Number(cap) || 0);
    const over = group.map(v => Math.max(0, v - limit));
    const rateValue = parseRate(rate);
    const totalCents = rateValue === null ? 0 : Math.round(peak * rateValue * 100);
    const energy = current.map(p => sum(p) * DT);
    const weights = { energy, peak: current.map(p => p[peakStep]) };
    const allocation = {};
    for (const rule of ['energy', 'peak']) {
      const w = weights[rule];
      allocation[rule] = { shares: w.map(x => x / sum(w)), cents: splitCents(totalCents, w) };
    }
    return {
      names: sc.names, notes: sc.notes, kind: sc.kind, base, current, group, original,
      peak, peakStep, peakTime: timeLabel(peakStep), originalPeak, originalPeakStep, originalPeakTime: timeLabel(originalPeakStep),
      companyPeaks, sumCompanyPeaks: sum(companyPeaks),
      originalCompanyPeaks, diversityOriginal: sum(originalCompanyPeaks) - originalPeak,
      energyBefore: base.map(p => sum(p) * DT), energyAfter: energy,
      cap: limit, excessKwh: sum(over) * DT, exceedanceHours: over.filter(v => v > 1e-9).length * DT, maxExcess: Math.max(0, peak - limit),
      flex: { company, from, to, target, length, requestedKw: Math.max(0, Number(flex.kw) || 0), availableKw: available, perStepKw: perStep, fraction: f, limited: !flexError && Number(flex.kw) > available + 1e-9, error: flexError, errorCode: flexErrorCode },
      movedKwh: perStep * length * DT,
      rate: rateValue, totalCents,
      separateCents: rateValue === null ? 0 : Math.round(sum(companyPeaks) * rateValue * 100),
      allocation,
    };
  }

  root.BuurtModel = Object.freeze({ STEPS, DT, COMPANIES, DEFAULT_FLEX, scenario, parseCsv, toCsv, splitCents, parseRate, analyse, timeLabel });
})(globalThis);
