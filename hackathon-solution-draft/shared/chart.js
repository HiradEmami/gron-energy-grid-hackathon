/* Small SVG chart helper shared by the demos and decks. Classic script: works from file://. */
(function (root) {
  'use strict';
  const esc = value => String(value).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  function niceStep(max) {
    const raw = Math.max(max, 1e-9) / 5;
    const power = 10 ** Math.floor(Math.log10(raw));
    return [1, 2, 2.5, 5, 10].map(m => m * power).find(s => s >= raw);
  }

  // values are averages over equal steps, so they are drawn as steps, not interpolated lines.
  function stepPath(values, x, y) {
    let d = '';
    values.forEach((v, i) => { d += `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(v).toFixed(1)}L${x(i + 1).toFixed(1)},${y(v).toFixed(1)}`; });
    return d;
  }

  // One polygon per contiguous run where upper > lower (for example demand above a cap).
  function areaPaths(upper, lower, x, y) {
    const paths = [];
    let run = [];
    const flush = () => {
      if (!run.length) return;
      const top = run.map(i => `${x(i).toFixed(1)},${y(upper[i]).toFixed(1)} ${x(i + 1).toFixed(1)},${y(upper[i]).toFixed(1)}`).join(' ');
      const bottom = run.slice().reverse().map(i => `${x(i + 1).toFixed(1)},${y(lower[i]).toFixed(1)} ${x(i).toFixed(1)},${y(lower[i]).toFixed(1)}`).join(' ');
      paths.push(`${top} ${bottom}`);
      run = [];
    };
    upper.forEach((v, i) => { if (v > lower[i] + 1e-9) run.push(i); else flush(); });
    flush();
    return paths;
  }

  /**
   * render(svg, { steps, yMax, unit, xTicks: [{at, label}], series: [{values, color, width, dash, label}],
   *               hlines: [{value, color, dash, label}], areas: [{upper, lower, color}], title, desc, height })
   */
  function render(svg, o) {
    const W = o.width || 760, H = o.height || 300, L = 52, R = 14, T = 20, B = 30;
    // With the language layer loaded, digits follow the page language and anchors its writing direction.
    const I = root.Draft.i18n;
    const local = I ? I.digits : String;
    const anchor = I ? I.anchor : side => side;
    const tick = v => { const r = +v.toFixed(2); return I ? I.num(r, (String(r).split('.')[1] || '').length) : String(r); };
    const step = niceStep(o.yMax || 1);
    const top = Math.max(step, Math.ceil((o.yMax || 1) / step) * step);
    const x = i => L + (W - L - R) * i / o.steps;
    const y = v => T + (H - T - B) * (1 - Math.max(0, v) / top);
    let s = '';
    if (o.title) s += `<title>${esc(o.title)}</title>`;
    if (o.desc) s += `<desc>${esc(o.desc)}</desc>`;
    for (let v = 0; v <= top + 1e-9; v += step) {
      s += `<line x1="${L}" x2="${W - R}" y1="${y(v)}" y2="${y(v)}" stroke="var(--line)"/>`;
      s += `<text x="${L - 6}" y="${y(v) + 4}" text-anchor="${anchor('end')}">${tick(v)}</text>`;
    }
    // End ticks anchor inward so "00:00" and "24:00" stay inside narrow charts.
    (o.xTicks || []).forEach(t => {
      const side = t.at <= 0 ? 'start' : t.at >= o.steps ? 'end' : 'middle';
      s += `<text x="${x(t.at)}" y="${H - 9}" text-anchor="${anchor(side)}">${esc(local(t.label))}</text>`;
    });
    (o.areas || []).forEach(a => areaPaths(a.upper, a.lower, x, y).forEach(p => { s += `<polygon points="${p}" fill="${a.color}" opacity="${a.opacity || 0.35}"/>`; }));
    (o.series || []).forEach(se => {
      s += `<path d="${stepPath(se.values, x, y)}" fill="none" stroke="${se.color}" stroke-width="${se.width || 1.6}"${se.dash ? ` stroke-dasharray="${se.dash}"` : ''} stroke-linejoin="round"/>`;
    });
    (o.hlines || []).forEach(h => {
      s += `<line x1="${L}" x2="${W - R}" y1="${y(h.value)}" y2="${y(h.value)}" stroke="${h.color}" stroke-width="1.6" stroke-dasharray="${h.dash || '6 4'}"/>`;
      if (h.label) s += `<text x="${W - R - 4}" y="${y(h.value) - 5}" text-anchor="${anchor('end')}" style="fill:${h.color}">${esc(h.label)}</text>`;
    });
    (o.markers || []).forEach(m => {
      const cx = (x(m.at) + x(m.at + 1)) / 2;
      s += `<circle cx="${cx}" cy="${y(m.value)}" r="4.5" fill="${m.color}"/>`;
      if (!m.label) return;
      // Near either edge, anchor the label inward so it is never cut off.
      const edge = 0.2 * (W - L - R);
      const side = cx < L + edge ? 'start' : cx > W - R - edge ? 'end' : 'middle';
      const tx = side === 'start' ? cx - 6 : side === 'end' ? cx + 6 : cx;
      s += `<text x="${tx}" y="${y(m.value) - 9}" text-anchor="${anchor(side)}" style="fill:${m.color};font-weight:700">${esc(m.label)}</text>`;
    });
    if (o.unit) s += `<text x="${L}" y="${T - 7}" text-anchor="${anchor('start')}">${esc(o.unit)}</text>`;
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    svg.setAttribute('role', 'img');
    svg.innerHTML = s;
  }

  const hourTicks = (steps = 96, every = 3) => Array.from({ length: 24 / every + 1 }, (_, k) => ({ at: k * every * steps / 24, label: `${String(k * every).padStart(2, '0')}:00` }));

  function download(filename, text, type) {
    const blob = new Blob([text], { type });
    const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(blob), download: filename });
    document.body.appendChild(a);
    a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 0);
  }

  root.Draft = Object.assign(root.Draft || {}, { chart: render, esc, niceStep, hourTicks, download, areaPaths });
})(globalThis);
