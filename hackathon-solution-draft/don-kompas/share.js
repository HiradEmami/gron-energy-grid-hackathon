/* DON-Kompas share link: the inputs as one short, versioned text that fits in a URL hash, and a strict reader for it.
   Pure functions with no page access, so the tests can load them. A link from outside is never trusted: anything
   that is not exactly what encode() writes is rejected, and numbers are only clamped to what the controls allow.
   Out-of-range scores or hours are kept as they are, so the model's own validation still explains them. */
(function (root) {
  'use strict';
  const M = root.DonModel;
  const BUDGET_MAX = 200; // the budget slider's maximum in index.html
  const MAX_NAME = 80;
  const MAX_TEXT = 4000;
  const DEFAULT_NAME = Object.fromEntries(M.EXAMPLE.map(p => [p.id, p.name]));
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, Math.round(v)));

  // The page's starting point: the example packages, 60 crew hours, 65% weight, open conditions kept out.
  const defaults = () => ({ packages: M.example(), budget: 60, weight: 65, open: false });

  // [1, budget, weight, open, [[id, name (0 = the example's own name), hours, social, ready, requires, open], ...]]
  function encode(state) {
    return JSON.stringify([1, state.budget, state.weight, state.open ? 1 : 0,
      state.packages.map(p => [p.id, p.name === DEFAULT_NAME[p.id] ? 0 : p.name, p.hours, p.social, p.ready, p.requires.join(''), p.open ? 1 : 0])]);
  }

  // Returns the inputs, or null when the text is not a link this page wrote.
  function decode(text) {
    if (typeof text !== 'string' || text.length > MAX_TEXT) return null;
    let data;
    try { data = JSON.parse(text); } catch (error) { return null; }
    if (!Array.isArray(data) || data.length !== 5 || data[0] !== 1) return null;
    const [, budget, weight, open, rows] = data;
    if (!Number.isFinite(budget) || !Number.isFinite(weight) || typeof budget !== 'number' || typeof weight !== 'number') return null;
    if (!Array.isArray(rows) || rows.length < 1 || rows.length > M.MAX_PACKAGES) return null;
    const seen = new Set();
    const packages = [];
    for (const row of rows) {
      if (!Array.isArray(row) || row.length !== 7) return null;
      const [id, name, hours, social, ready, requires, packageOpen] = row;
      if (!M.IDS.includes(id) || seen.has(id) || typeof requires !== 'string') return null;
      seen.add(id);
      const number = v => (typeof v === 'number' && Number.isFinite(v) ? v : NaN);
      packages.push({
        id,
        name: name === 0 ? DEFAULT_NAME[id] || '' : typeof name === 'string' ? name.slice(0, MAX_NAME) : '',
        hours: number(hours), social: number(social), ready: number(ready),
        requires: [...new Set([...requires].filter(c => M.IDS.includes(c)))],
        open: packageOpen === 1,
      });
    }
    return { packages, budget: clamp(budget, 0, BUDGET_MAX), weight: clamp(weight, 0, 100), open: open === 1 };
  }

  // "#s=…": commas and brackets stay readable; everything else is percent-encoded.
  const toHash = state => `#s=${encodeURIComponent(encode(state)).replace(/%2C/g, ',').replace(/%5B/g, '[').replace(/%5D/g, ']')}`;

  // null: not a share link at all. false: a share link that cannot be read. Otherwise the inputs.
  function fromHash(hash) {
    const match = /^#s=([\s\S]*)$/.exec(String(hash || ''));
    if (!match) return null;
    try { return decode(decodeURIComponent(match[1])) || false; } catch (error) { return false; }
  }

  root.DonShare = Object.freeze({ BUDGET_MAX, defaults, encode, decode, toHash, fromHash });
})(globalThis);
