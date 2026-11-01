/* MaatregelPaspoort small delights, shared by the demo and the presentation.
   Pure helpers (forgiving station search, "maybe one of these" suggestions, share-link codec, recent list) and a few tiny
   DOM helpers (status icons, copy, toast, tooltip). Classic script, no libraries: works from file://. */
(function (root) {
  'use strict';

  // ---- Forgiving search ---------------------------------------------------------------------------------------------
  // Folds case, accents, punctuation and Persian or Arabic-Indic digits, so "zwölle", "HESSENWEG" and "vvl۱۰" find their station.
  const SPECIAL = { 'ø': 'o', 'ß': 'ss', 'æ': 'ae', 'œ': 'oe', 'đ': 'd', 'ł': 'l' };
  const fold = text => String(text ?? '').toLowerCase()
    .replace(/[۰-۹]/g, d => d.charCodeAt(0) - 0x6f0)
    .replace(/[٠-٩]/g, d => d.charCodeAt(0) - 0x660)
    .normalize('NFD').replace(/[̀-ͯ]/g, '')
    .replace(/[øßæœđł]/g, c => SPECIAL[c])
    .replace(/[^a-z0-9]+/g, ' ').trim();

  function index(rows, idOf) {
    return rows.map((row, order) => {
      const name = fold(row.station_name);
      return { row, order, id: fold(idOf(row)), name, words: name.split(' ').filter(Boolean), squashed: name.replace(/ /g, ''), province: fold(row.province) };
    });
  }

  // Lower is better; -1 means this token does not match the station at all.
  function tokenScore(e, token) {
    if (e.id === token) return 0;
    if (e.id.startsWith(token)) return 1;
    if (e.words.includes(token)) return 2;
    if (e.words.some(w => w.startsWith(token))) return 3;
    if (e.name.includes(token) || e.squashed.includes(token)) return 4;
    if (e.id.includes(token)) return 5;
    if (e.province.startsWith(token)) return 6;
    return -1;
  }

  // Every word of the query must match somewhere (name, ID or province), in any order. Best matches first; no query keeps the table order.
  function search(entries, query) {
    const tokens = fold(query).split(' ').filter(Boolean);
    if (!tokens.length) return entries.map(e => e.row);
    const hits = [];
    for (const e of entries) {
      let total = 0;
      for (const token of tokens) {
        const score = tokenScore(e, token);
        if (score < 0) { total = -1; break; }
        total += score;
      }
      if (total >= 0) hits.push([total, e.order, e.row]);
    }
    return hits.sort((a, b) => a[0] - b[0] || a[1] - b[1]).map(h => h[2]);
  }

  // Edit distance that counts a swapped pair of letters as one slip.
  function distance(a, b) {
    const m = a.length, n = b.length;
    if (!m || !n) return m + n;
    let older = null, prev = Array.from({ length: n + 1 }, (_, j) => j);
    for (let i = 1; i <= m; i++) {
      const cur = [i];
      for (let j = 1; j <= n; j++) {
        let v = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (older && i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) v = Math.min(v, older[j - 2] + 1);
        cur[j] = v;
      }
      older = prev;
      prev = cur;
    }
    return prev[n];
  }

  // For a search that found nothing: stations whose name or ID is one or two slips away ("Emen" finds Emmen). Never invents a station.
  function suggest(entries, query, max = 3) {
    const tokens = fold(query).split(' ').filter(Boolean);
    if (!tokens.length || tokens.some(t => t.length < 3)) return [];
    const out = [];
    for (const e of entries) {
      let total = 0;
      for (const token of tokens) {
        const limit = token.length >= 6 ? 2 : 1;
        let best = distance(token, e.id);
        for (const w of e.words) best = Math.min(best, distance(token, w), distance(token, w.slice(0, token.length)));
        if (best > limit) { total = -1; break; }
        total += best;
      }
      if (total >= 0) out.push([total, e.order, e.row]);
    }
    return out.sort((a, b) => a[0] - b[0] || a[1] - b[1]).slice(0, max).map(h => h[2]);
  }

  // ---- Share link: the station and the checklist marks, never the notes ----------------------------------------------
  const CODE = { requested: 'r', 'in-hand': 'h', 'not-needed': 'n' };
  const STATUS = { r: 'requested', h: 'in-hand', n: 'not-needed' };
  const MAX_CUSTOM = 12;

  function encodeShare({ id, checklist, defaultIds }) {
    const p = new URLSearchParams();
    p.set('s', id);
    const present = new Map(checklist.filter(i => defaultIds.includes(i.id)).map(i => [i.id, i]));
    p.set('k', defaultIds.map(d => (present.has(d) ? CODE[present.get(d).status] || 'r' : '-')).join(''));
    checklist.filter(i => !defaultIds.includes(i.id)).slice(0, MAX_CUSTOM).forEach(i => {
      p.append('x', (CODE[i.status] || 'r') + String(i.text));
      p.append('o', String(i.owner || ''));
    });
    return p.toString();
  }

  // Returns null when the hash is not one of ours; otherwise { station, checklist, bad }. Anything that does not fit is dropped and flagged.
  function decodeShare(hash, { ids, stations }) {
    const p = new URLSearchParams(String(hash || '').replace(/^#/, ''));
    if (!p.has('s') && !p.has('k')) return null;
    const out = { station: null, checklist: null, bad: false };
    const s = p.get('s');
    if (s !== null) {
      if (stations.includes(s)) out.station = s;
      else out.bad = true;
    }
    const k = p.get('k');
    if (k !== null) {
      if (k.length === ids.length && /^[rhn-]+$/.test(k)) {
        const list = [];
        [...k].forEach((c, i) => { if (c !== '-') list.push({ id: ids[i], status: STATUS[c] }); });
        const owners = p.getAll('o');
        p.getAll('x').slice(0, MAX_CUSTOM).forEach((v, i) => {
          const text = v.slice(1).trim().slice(0, 200);
          if (text && STATUS[v[0]]) list.push({ custom: true, text, owner: (owners[i] || '').trim().slice(0, 120), status: STATUS[v[0]] });
        });
        out.checklist = list;
      } else {
        out.bad = true;
      }
    }
    return out;
  }

  // ---- Recently viewed and remembered station ------------------------------------------------------------------------
  const rememberRecent = (list, id, max = 6) => [id, ...list.filter(x => x !== id)].slice(0, max);

  // localStorage can be missing, full or blocked: every access is guarded, and a plain object keeps the value for this visit.
  const kept = {};
  const store = {
    get(key) {
      try { const v = root.localStorage.getItem(key); if (v !== null) return v; } catch (error) { /* blocked: use this visit's copy */ }
      return key in kept ? kept[key] : null;
    },
    set(key, value) {
      kept[key] = String(value);
      try { root.localStorage.setItem(key, String(value)); } catch (error) { /* blocked or full: the copy above still works */ }
    },
  };

  // ---- Small DOM helpers (browser only) ------------------------------------------------------------------------------
  async function copyText(text) {
    try {
      if (root.navigator && root.navigator.clipboard && root.navigator.clipboard.writeText) { await root.navigator.clipboard.writeText(text); return true; }
    } catch (error) { /* fall back below */ }
    const before = root.document.activeElement;
    try {
      const area = Object.assign(root.document.createElement('textarea'), { value: text, className: 'visually-hidden' });
      area.setAttribute('readonly', '');
      root.document.body.appendChild(area);
      area.select();
      const ok = root.document.execCommand('copy');
      area.remove();
      return ok;
    } catch (error) {
      return false;
    } finally {
      if (before && before.focus) before.focus({ preventScroll: true });
    }
  }

  // A polite live region that shows one short message at a time. The text is cleared first so the same message is announced again.
  function toaster(el, ms = 3200) {
    let timer;
    return message => {
      clearTimeout(timer);
      el.classList.remove('on');
      el.textContent = '';
      timer = setTimeout(() => {
        el.textContent = message;
        el.classList.add('on');
        timer = setTimeout(() => el.classList.remove('on'), ms);
      }, 40);
    };
  }

  // Four shapes so the four statuses differ without colour: filled with a tick, ring (a zero), slashed ring (not applicable), dashed ring (missing).
  const SHAPES = {
    value: '<circle cx="6" cy="6" r="5.2" fill="currentColor"/><path class="si-tick" d="M3.4 6.2l1.8 1.8 3.4-3.7"/>',
    zero: '<circle cx="6" cy="6" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    none: '<circle cx="6" cy="6" r="4.2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M3 9L9 3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>',
    missing: '<circle cx="6" cy="6" r="4.2" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="1.9 1.7"/>',
  };
  const icon = status => `<svg class="si si-${status}" viewBox="0 0 12 12" aria-hidden="true" focusable="false">${SHAPES[status] || ''}</svg>`;

  // One shared tooltip for every [data-tip] button inside host. It opens on hover, focus and tap, stays open while the pointer
  // is over it, and closes on Escape or a click elsewhere. fill(button, tipElement) writes its content.
  function tooltips(host, tip, fill) {
    const doc = root.document;
    let active = null, timer;
    function place() {
      const r = active.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight, page = doc.documentElement;
      let left = page.dir === 'rtl' ? r.right - w : r.left;
      left = Math.max(8, Math.min(left, page.clientWidth - w - 8));
      let top = r.bottom + 6;
      if (top + h > root.innerHeight - 8 && r.top - h - 6 >= 8) top = r.top - h - 6;
      tip.style.left = `${left}px`;
      tip.style.top = `${Math.max(8, top)}px`;
    }
    function hide() {
      clearTimeout(timer);
      if (active) { active.removeAttribute('aria-describedby'); active.setAttribute('aria-expanded', 'false'); }
      active = null;
      tip.hidden = true;
    }
    function show(button) {
      clearTimeout(timer);
      if (active && active !== button) { active.removeAttribute('aria-describedby'); active.setAttribute('aria-expanded', 'false'); }
      active = button;
      fill(button, tip);
      tip.hidden = false;
      button.setAttribute('aria-describedby', tip.id);
      button.setAttribute('aria-expanded', 'true');
      place();
    }
    const later = () => { clearTimeout(timer); timer = setTimeout(hide, 180); };
    const from = event => (event.target.closest ? event.target.closest('[data-tip]') : null);
    host.addEventListener('mouseover', e => { const b = from(e); if (b) show(b); });
    host.addEventListener('mouseout', e => { if (from(e)) later(); });
    host.addEventListener('focusin', e => { const b = from(e); if (b) show(b); });
    host.addEventListener('focusout', e => { if (from(e)) later(); });
    host.addEventListener('click', e => { const b = from(e); if (b) show(b); });
    tip.addEventListener('mouseenter', () => clearTimeout(timer));
    tip.addEventListener('mouseleave', later);
    doc.addEventListener('keydown', e => { if (e.key === 'Escape' && !tip.hidden) hide(); });
    doc.addEventListener('click', e => { if (!tip.hidden && !tip.contains(e.target) && !(e.target.closest && e.target.closest('[data-tip]'))) hide(); });
    root.addEventListener('scroll', () => {
      if (!active) return;
      const r = active.getBoundingClientRect();
      if (r.bottom < 0 || r.top > root.innerHeight) hide(); else place();
    }, { passive: true });
    root.addEventListener('resize', hide);
    return { hide };
  }

  root.PassportDelight = Object.freeze({ fold, index, search, suggest, distance, encodeShare, decodeShare, rememberRecent, store, copyText, toaster, icon, tooltips });
})(globalThis);
