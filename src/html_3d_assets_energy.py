"""3D congestion page asset module: energy. Injected as its own <script> before the engine; a failure here only
blanks this asset family (the engine calls it inside try/catch)."""

ASSETS_ENERGY_JS = r"""
  window.G3DAssets = window.G3DAssets || {};
  // Energy assets: EHV pylons and conductors, wind turbines (towers here, rotor in api.blade), the HS/MS substation,
  // solar park, battery hub, MS ring kiosk, EV chargers, the neighbourhood E-ruimte and a few MV kiosks and poles.
  // Contract: see the header of html_3d_webgl_engine.py (buildStaticDioramaMeshes). Zone content is written in the
  // zone's original data coordinates after api.at(zoneId); scenery uses absolute coordinates on the spread map.
  window.G3DAssets.energy = function (api) {
    'use strict';
    const { main, blade, Z } = api;
    const SP = api.SPREAD;
    const PI = Math.PI;
    const dlt = id => { const p = api.zonePos(id); return [p[0] * (SP - 1) / SP, p[2] * (SP - 1) / SP]; };

    // ------------------------------------------------------------------ small vector helpers
    const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
    const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
    const mul = (a, k) => [a[0] * k, a[1] * k, a[2] * k];
    const mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2];
    const lerp3 = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
    const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
    const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
    const nrm = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
    const shade = (c, k) => [Math.min(1, c[0] * k), Math.min(1, c[1] * k), Math.min(1, c[2] * k)];
    const mixc = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];

    // ------------------------------------------------------------------ palette: cool steel, white, blue, teal accents
    const K = {
      steel: [0.62, 0.68, 0.77], steelL: [0.75, 0.80, 0.87], steelD: [0.40, 0.46, 0.55], steelDD: [0.27, 0.32, 0.40],
      conc: [0.68, 0.68, 0.66], concD: [0.47, 0.49, 0.52], gravel: [0.55, 0.54, 0.52], asphalt: [0.30, 0.32, 0.37],
      white: [0.93, 0.95, 0.97], cream: [0.86, 0.85, 0.80], tank: [0.45, 0.58, 0.72], tankL: [0.62, 0.71, 0.80],
      rad: [0.80, 0.86, 0.91], porc: [0.72, 0.48, 0.35], porcL: [0.82, 0.60, 0.45], ceram: [0.80, 0.76, 0.64],
      glassIns: [0.66, 0.86, 0.80], teal: [0.15, 0.64, 0.66], tealD: [0.10, 0.44, 0.50], blue: [0.22, 0.52, 0.86],
      navy: [0.11, 0.18, 0.34], yellow: [0.96, 0.78, 0.20], red: [0.95, 0.22, 0.20], green: [0.12, 0.86, 0.60],
      wire: [0.22, 0.25, 0.31], door: [0.20, 0.40, 0.56], dark: [0.16, 0.19, 0.25], win: api.C.win
    };

    // ------------------------------------------------------------------ geometry kit (bound to a MeshBuilder)
    // Everything is built from MeshBuilder quads/triangles; faces are wound against a reference point so normals
    // always point away from the solid.
    function kit(B) {
      const qo = (p1, p2, p3, p4, c, e, zi, ref) => {
        const n = cross(sub(p3, p1), sub(p4, p2));
        const f = [(p1[0] + p2[0] + p3[0] + p4[0]) / 4 - ref[0], (p1[1] + p2[1] + p3[1] + p4[1]) / 4 - ref[1], (p1[2] + p2[2] + p3[2] + p4[2]) / 4 - ref[2]];
        if (dot(n, f) >= 0) B.pushQuad(p1, p2, p3, p4, c, e, zi); else B.pushQuad(p4, p3, p2, p1, c, e, zi);
      };
      const to = (p1, p2, p3, c, e, zi, ref) => {
        const n = cross(sub(p2, p1), sub(p3, p1));
        const f = [(p1[0] + p2[0] + p3[0]) / 3 - ref[0], (p1[1] + p2[1] + p3[1]) / 3 - ref[1], (p1[2] + p2[2] + p3[2]) / 3 - ref[2]];
        if (dot(n, f) >= 0) B.pushTri(p1, p2, p3, c, e, zi); else B.pushTri(p1, p3, p2, c, e, zi);
      };
      const frame = d => {
        const n = nrm(d);
        const r = Math.abs(n[1]) > 0.97 ? [1, 0, 0] : [0, 1, 0];
        const u = nrm(cross(n, r));
        return [u, cross(n, u)];
      };
      // Axis-aligned box from min/max corners.
      const bx = (x0, y0, z0, x1, y1, z1, c, e, zi) => B.addBox((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, x1 - x0, y1 - y0, z1 - z0, c, e || 0, zi);
      // Box rotated about y (centre based).
      const bxr = (cx, cy, cz, sx, sy, sz, rot, c, e, zi) => B.addBox(cx, cy, cz, sx, sy, sz, c, e || 0, zi, rot);
      // Oriented box from an origin corner and three edge vectors.
      const obox = (o, ex, ey, ez, c, e, zi) => {
        const p = (i, j, k) => [o[0] + ex[0] * i + ey[0] * j + ez[0] * k, o[1] + ex[1] * i + ey[1] * j + ez[1] * k, o[2] + ex[2] * i + ey[2] * j + ez[2] * k];
        const m = p(0.5, 0.5, 0.5);
        qo(p(0, 0, 0), p(1, 0, 0), p(1, 1, 0), p(0, 1, 0), c, e, zi, m);
        qo(p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1), c, e, zi, m);
        qo(p(0, 0, 0), p(0, 0, 1), p(0, 1, 1), p(0, 1, 0), c, e, zi, m);
        qo(p(1, 0, 0), p(1, 0, 1), p(1, 1, 1), p(1, 1, 0), c, e, zi, m);
        qo(p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1), c, e, zi, m);
        qo(p(0, 1, 0), p(1, 1, 0), p(1, 1, 1), p(0, 1, 1), c, e, zi, m);
      };
      // Square-section bar between two points.
      const bar = (a, b, t, c, e, zi, caps) => {
        const [u, v] = frame(sub(b, a));
        const h = t / 2;
        const co = (p, i, j) => [p[0] + (u[0] * i + v[0] * j) * h, p[1] + (u[1] * i + v[1] * j) * h, p[2] + (u[2] * i + v[2] * j) * h];
        const A = [co(a, -1, -1), co(a, 1, -1), co(a, 1, 1), co(a, -1, 1)];
        const Bq = [co(b, -1, -1), co(b, 1, -1), co(b, 1, 1), co(b, -1, 1)];
        const m = mid(a, b);
        for (let k = 0; k < 4; k++) qo(A[k], A[(k + 1) % 4], Bq[(k + 1) % 4], Bq[k], c, e, zi, m);
        if (caps) { qo(A[0], A[1], A[2], A[3], c, e, zi, b); qo(Bq[0], Bq[1], Bq[2], Bq[3], c, e, zi, a); }
      };
      // Frustum / cylinder between two points, any axis; ph rotates the polygon.
      const tube = (a, b, r0, r1, segs, c, e, zi, capA, capB, ph) => {
        const d = sub(b, a);
        const n = nrm(d);
        let u, v;
        if (Math.abs(n[1]) > 0.999) { u = [1, 0, 0]; v = [0, 0, n[1] > 0 ? 1 : -1]; } else { [u, v] = frame(d); }
        const m = mid(a, b);
        const ring = (p, r) => {
          const o = [];
          for (let k = 0; k < segs; k++) {
            const ang = (ph || 0) + k / segs * PI * 2, cs = Math.cos(ang) * r, sn = Math.sin(ang) * r;
            o.push([p[0] + u[0] * cs + v[0] * sn, p[1] + u[1] * cs + v[1] * sn, p[2] + u[2] * cs + v[2] * sn]);
          }
          return o;
        };
        const ra = ring(a, r0), rb = ring(b, r1);
        for (let k = 0; k < segs; k++) {
          const k1 = (k + 1) % segs;
          if (r1 < 1e-4) to(ra[k], ra[k1], rb[k], c, e, zi, m);
          else if (r0 < 1e-4) to(ra[k], rb[k1], rb[k], c, e, zi, m);
          else qo(ra[k], ra[k1], rb[k1], rb[k], c, e, zi, m);
        }
        if (capA && r0 > 1e-4) for (let k = 0; k < segs; k++) to(a, ra[k], ra[(k + 1) % segs], c, e, zi, b);
        if (capB && r1 > 1e-4) for (let k = 0; k < segs; k++) to(b, rb[k], rb[(k + 1) % segs], c, e, zi, a);
      };
      const cyl = (cx, y0, cz, rb, rt, h, segs, c, e, zi, capTop, ph) => tube([cx, y0, cz], [cx, y0 + h, cz], rb, rt, segs, c, e, zi, false, capTop !== false, ph);
      // Surface of revolution about a vertical axis; prof = [[radius, y], ...].
      const lathe = (cx, cz, prof, segs, c, e, zi, ph) => {
        const rings = prof.map(([r, y]) => {
          const o = [];
          for (let k = 0; k < segs; k++) { const a = (ph || 0) + k / segs * PI * 2; o.push([cx + Math.cos(a) * r, y, cz + Math.sin(a) * r]); }
          return o;
        });
        let flip = null;
        for (let i = 0; i < prof.length - 1; i++) {
          const A = rings[i][0], Bq = rings[i][1], C = rings[i + 1][1], D = rings[i + 1][0];
          const n = cross(sub(Bq, A), sub(C, A));
          const am = (((ph || 0) + 0.5 / segs * PI * 2));
          const rad = [Math.cos(am), 0, Math.sin(am)];
          const l = Math.hypot(n[0], n[1], n[2]);
          if (flip === null && l > 1e-9 && Math.abs(dot(n, rad)) > 0.25 * l) flip = dot(n, rad) < 0;
          const fl = flip === true;
          for (let k = 0; k < segs; k++) {
            const k1 = (k + 1) % segs;
            const a = rings[i][k], b = rings[i][k1], cc = rings[i + 1][k1], d = rings[i + 1][k];
            if (fl) B.pushQuad(d, cc, b, a, c, e, zi); else B.pushQuad(a, b, cc, d, c, e, zi);
          }
        }
        const last = prof.length - 1;
        if (prof[last][0] > 1e-4) for (let k = 0; k < segs; k++) B.pushTri([cx, prof[last][1], cz], rings[last][(k + 1) % segs], rings[last][k], c, e, zi);
        if (prof[0][0] > 1e-4) for (let k = 0; k < segs; k++) B.pushTri([cx, prof[0][1], cz], rings[0][k], rings[0][(k + 1) % segs], c, e, zi);
      };
      // Loft through rings of equal point counts (closed rings), with optional fan caps.
      const loft = (rings, c, e, zi, capA, capB) => {
        const cen = r => { const s = [0, 0, 0]; r.forEach(p => { s[0] += p[0]; s[1] += p[1]; s[2] += p[2]; }); return mul(s, 1 / r.length); };
        for (let i = 0; i < rings.length - 1; i++) {
          const r0 = rings[i], r1 = rings[i + 1], m = mid(cen(r0), cen(r1)), n = r0.length;
          const colr = typeof c === 'function' ? c(i) : c;
          for (let k = 0; k < n; k++) qo(r0[k], r0[(k + 1) % n], r1[(k + 1) % n], r1[k], colr, e, zi, m);
        }
        const capR = (r, other) => { const cc = cen(r); for (let k = 0; k < r.length; k++) to(cc, r[k], r[(k + 1) % r.length], typeof c === 'function' ? c(0) : c, e, zi, other); };
        if (capA) capR(rings[0], cen(rings[rings.length - 1]));
        if (capB) capR(rings[rings.length - 1], cen(rings[0]));
      };
      // Catenary-ish conductor between two points, built from short bars.
      const wire = (a, b, sag, t, c, e, zi, n) => {
        const len = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
        const segs = n || Math.max(4, Math.min(16, Math.round(len / 0.8)));
        let prev = a;
        for (let i = 1; i <= segs; i++) {
          const s = i / segs, p = lerp3(a, b, s);
          p[1] -= 4 * sag * s * (1 - s);
          bar(prev, p, t, c, e, typeof zi === 'function' ? zi(s) : zi);
          prev = p;
        }
      };
      // Shallow pitched roof with eaves, ridge along x.
      const gable = (cx, yb, cz, sx, sz, rh, over, c, e, zi, trim) => {
        const hx = sx / 2 + over, hz = sz / 2 + over;
        const A = [cx - hx, yb, cz - hz], Bq = [cx + hx, yb, cz - hz], C = [cx + hx, yb, cz + hz], D = [cx - hx, yb, cz + hz];
        const R0 = [cx - hx, yb + rh, cz], R1 = [cx + hx, yb + rh, cz];
        const m = [cx, yb + rh * 0.3, cz];
        qo(D, C, R1, R0, c, e, zi, m);
        qo(Bq, A, R0, R1, shade(c, 0.94), e, zi, m);
        to(A, D, R0, shade(c, 0.86), e, zi, m);
        to(C, Bq, R1, shade(c, 0.86), e, zi, m);
        if (trim) {
          bar([A[0], yb - 0.02, A[2]], [Bq[0], yb - 0.02, Bq[2]], 0.07, trim, 0, zi);
          bar([D[0], yb - 0.02, D[2]], [C[0], yb - 0.02, C[2]], 0.07, trim, 0, zi);
        }
      };
      return { qo, to, bx, bxr, obox, bar, tube, cyl, lathe, loft, wire, gable, B };
    }
    const m = kit(main);
    const mb = kit(blade);

    // Porcelain-style column (bushing, breaker pole, arrester): a core with n flared sheds, lathe in one go.
    const shedProfile = (r, h, n, rs, y0) => {
      const p = [[r * 1.5, y0], [r * 1.5, y0 + 0.05], [r, y0 + 0.07]];
      const step = (h - 0.12) / n;
      for (let i = 0; i < n; i++) {
        const y = y0 + 0.07 + i * step;
        p.push([r, y], [rs, y + step * 0.30], [rs * 0.99, y + step * 0.42], [r * 1.08, y + step * 0.72]);
      }
      p.push([r, y0 + h - 0.05], [r * 0.7, y0 + h]);
      return p;
    };
    const column = (x, z, y0, h, r, n, rs, c, zi, e) => m.lathe(x, z, shedProfile(r, h, n, rs, y0), 8, c, e || 0, zi);
    // Hanging insulator string (glass discs), top at yTop.
    const insul = (x, yTop, z, len, zi) => {
      const n = Math.max(2, Math.round(len / 0.1));
      const p = [[0.03, yTop], [0.03, yTop - 0.02]];
      const st = (len - 0.04) / n;
      for (let i = 0; i < n; i++) {
        const y = yTop - 0.02 - i * st;
        p.push([0.10, y - st * 0.25], [0.105, y - st * 0.5], [0.035, y - st * 0.85]);
      }
      p.push([0.035, yTop - len]);
      m.lathe(x, z, p, 6, K.glassIns, 0, zi);
    };

    // ------------------------------------------------------------------ link helpers (for keeping hardware off cables)
    const linkSamples = [];
    api.links.forEach(l => {
      for (let t = 0; t <= 1.0001; t += 0.025) {
        const o = 1 - t;
        linkSamples.push([o * o * l.p0[0] + 2 * o * t * l.ctrl[0] + t * t * l.p1[0], o * o * l.p0[2] + 2 * o * t * l.ctrl[2] + t * t * l.p1[2]]);
      }
    });
    // True when data-space (x, z) of the zone with offset d lies within margin of an overhead/underground link.
    const nearLink = (d, x, z, margin) => linkSamples.some(([lx, lz]) => Math.hypot(lx - d[0] - x, lz - d[1] - z) < margin);
    // A link sampled in a zone's data space.
    const linkPath = (idx, d, from, to2, steps) => {
      const l = api.links[idx], out = [];
      for (let i = 0; i <= steps; i++) {
        const t = from + (to2 - from) * i / steps, o = 1 - t;
        out.push([o * o * l.p0[0] + 2 * o * t * l.ctrl[0] + t * t * l.p1[0] - d[0], o * o * l.p0[1] + 2 * o * t * l.ctrl[1] + t * t * l.p1[1], o * o * l.p0[2] + 2 * o * t * l.ctrl[2] + t * t * l.p1[2] - d[1]]);
      }
      return out;
    };
    const distPoly = (x, z, poly) => {
      let best = 1e9;
      for (let i = 0; i < poly.length - 1; i++) {
        const a = poly[i], b = poly[i + 1], abx = b[0] - a[0], abz = b[2] - a[2];
        const t = Math.max(0, Math.min(1, ((x - a[0]) * abx + (z - a[2]) * abz) / (abx * abx + abz * abz || 1)));
        best = Math.min(best, Math.hypot(x - a[0] - abx * t, z - a[2] - abz * t));
      }
      return best;
    };
    // Perimeter fence along an axis-aligned side; gate = [from, to] along the side (no posts or rails inside it).
    const fence = (axis, fixed, a, b, gate, d, zi, hgt) => {
      const H = hgt || 1.05;
      const P = s => axis === 'x' ? [s, fixed] : [fixed, s];
      const n = Math.max(1, Math.round(Math.abs(b - a) / 1.15));
      for (let i = 0; i <= n; i++) {
        const s = a + (b - a) * i / n, p = P(s);
        if (gate && s > gate[0] - 0.05 && s < gate[1] + 0.05) continue;
        if (d && nearLink(d, p[0], p[1], 0.32)) continue;
        m.bx(p[0] - 0.05, 0.05, p[1] - 0.05, p[0] + 0.05, H, p[1] + 0.05, K.steelD, 0, zi);
        m.bx(p[0] - 0.07, H, p[1] - 0.07, p[0] + 0.07, H + 0.05, p[1] + 0.07, K.steelDD, 0, zi);
      }
      const segs = gate ? [[a, gate[0]], [gate[1], b]] : [[a, b]];
      segs.forEach(([s0, s1]) => {
        if (Math.abs(s1 - s0) < 0.05) return;
        const p0 = P(s0), p1 = P(s1);
        [H * 0.62, H * 0.9].forEach((y, i) => m.bar([p0[0], y, p0[1]], [p1[0], y, p1[1]], i ? 0.045 : 0.04, K.steel, 0, zi));
        // wire-mesh band: a thin, slightly darker strip between the rails reads as chain-link
        m.bar([p0[0], H * 0.76, p0[1]], [p1[0], H * 0.76, p1[1]], 0.02, K.steelD, 0, zi);
      });
    };

    // ================================================================== 1. EHV pylons and conductors
    const dTen = dlt('tennet_ehv'), dSub = dlt('hs_ms_substation');
    api.at('tennet_ehv');
    const zEhv = Z['tennet_ehv'], zSub = Z['hs_ms_substation'];
    const PYL = [{ x: -14.0, z: -10.5, h: 10.2, tubeY: 8.8, yU: 9.45, yL: 7.2 }, { x: -7.5, z: -5.8, h: 9.4, tubeY: 7.56, yU: 8.55, yL: 6.4 }];
    const lineAng = Math.atan2(PYL[1].z - PYL[0].z, PYL[1].x - PYL[0].x);
    const L_UP = 1.95, L_LO = 2.75;

    function pylon(p, zi) {
      const { x: cx, z: cz, h } = p;
      const dx = Math.cos(lineAng), dz = Math.sin(lineAng);
      const P = (u, y, v) => [cx - dz * u + dx * v, y, cz + dx * u + dz * v];
      const sc = h / 10;
      const nodes = [];
      [[0, 1.32, 0.17], [0.15, 1.08, 0.16], [0.29, 0.88, 0.15], [0.42, 0.70, 0.14], [0.53, 0.56, 0.13], [0.62, 0.45, 0.12]].forEach(([f, w, t]) => nodes.push([f * h, w * sc, t]));
      const yTop = p.yU + 0.34, y62 = 0.62 * h, nHead = Math.max(2, Math.round((yTop - y62) / 1.05));
      for (let i = 1; i < nHead; i++) nodes.push([y62 + (yTop - y62) * i / nHead, (0.44 - 0.07 * i / nHead) * sc, 0.11]);
      nodes.push([yTop, 0.37 * sc, 0.1]);
      nodes.push([h - 0.15, 0.13, 0.09]);
      const steel = K.steel, steelB = K.steelL;
      const skipV = (y0, y1) => p.tubeY > y0 - 0.28 && p.tubeY < y1 + 0.28;
      for (let i = 0; i < nodes.length - 1; i++) {
        const [y0, w0, t0] = nodes[i], [y1, w1, t1] = nodes[i + 1];
        for (const su of [-1, 1]) for (const sv of [-1, 1]) m.bar(P(su * w0, y0, sv * w0), P(su * w1, y1, sv * w1), (t0 + t1) / 2, steel, 0, zi);
        if (i === 0) continue;
        // rings and X bracing on the four faces (the faces the cable passes through stay open at its height)
        for (const sv of [-1, 1]) {
          if (Math.abs(y0 - p.tubeY) > 0.3) m.bar(P(-w0, y0, sv * w0), P(w0, y0, sv * w0), 0.07, steelB, 0, zi);
          if (!skipV(y0, y1)) {
            m.bar(P(-w0, y0, sv * w0), P(w1, y1, sv * w1), 0.065, steelB, 0, zi);
            m.bar(P(w0, y0, sv * w0), P(-w1, y1, sv * w1), 0.065, steelB, 0, zi);
          }
        }
        for (const su of [-1, 1]) {
          m.bar(P(su * w0, y0, -w0), P(su * w0, y0, w0), 0.07, steelB, 0, zi);
          m.bar(P(su * w0, y0, -w0), P(su * w1, y1, w1), 0.065, steelB, 0, zi);
          m.bar(P(su * w0, y0, w0), P(su * w1, y1, -w1), 0.065, steelB, 0, zi);
        }
      }
      // first section: bracing from the ground, no ring at y = 0
      {
        const [y0, w0] = nodes[0], [y1, w1] = nodes[1];
        for (const sv of [-1, 1]) { m.bar(P(-w0, y0, sv * w0), P(w1, y1, sv * w1), 0.07, steelB, 0, zi); m.bar(P(w0, y0, sv * w0), P(-w1, y1, sv * w1), 0.07, steelB, 0, zi); }
        for (const su of [-1, 1]) { m.bar(P(su * w0, y0, -w0), P(su * w1, y1, w1), 0.07, steelB, 0, zi); m.bar(P(su * w0, y0, w0), P(su * w1, y1, -w1), 0.07, steelB, 0, zi); }
        // concrete footings
        for (const su of [-1, 1]) for (const sv of [-1, 1]) { const q = P(su * w0, 0, sv * w0); m.bxr(q[0], 0.1, q[2], 0.34, 0.2, 0.34, lineAng, K.conc, 0, zi); }
      }
      const wHead = y => { for (let i = 0; i < nodes.length - 1; i++) if (y <= nodes[i + 1][0]) { const t = (y - nodes[i][0]) / (nodes[i + 1][0] - nodes[i][0]); return nodes[i][1] + (nodes[i + 1][1] - nodes[i][1]) * t; } return 0.3; };
      const ends = {};
      const arm = (yA, L, tag) => {
        const w = wHead(yA);
        for (const su of [-1, 1]) {
          for (const sv of [-1, 1]) {
            const top = k => P(su * (w + (L - w) * k / 4), yA + 0.34 - 0.29 * k / 4, sv * w);
            const bot = k => P(su * (w + (L - w) * k / 4), yA - 0.34 + 0.29 * k / 4, sv * w);
            m.bar(top(0), top(4), 0.075, steelB, 0, zi);
            m.bar(bot(0), bot(4), 0.075, steelB, 0, zi);
            for (let k = 0; k < 4; k++) { if (k % 2 === 0) m.bar(bot(k), top(k + 1), 0.06, steel, 0, zi); else m.bar(top(k), bot(k + 1), 0.06, steel, 0, zi); }
          }
          m.bar(P(su * L, yA + 0.03, -w), P(su * L, yA + 0.03, w), 0.07, steelB, 0, zi);
          m.bar(P(su * (w + (L - w) * 0.5), yA + 0.1, -w), P(su * (w + (L - w) * 0.5), yA + 0.1, w), 0.06, steel, 0, zi);
          const tip = P(su * L, yA - 0.08, 0);
          m.bx(tip[0] - 0.09, tip[1] - 0.04, tip[2] - 0.09, tip[0] + 0.09, tip[1] + 0.03, tip[2] + 0.09, K.steelD, 0, zi);
          insul(tip[0], tip[1] - 0.04, tip[2], 0.8, zi);
          ends[tag + (su < 0 ? 'L' : 'R')] = [tip[0], tip[1] - 0.86, tip[2]];
        }
      };
      arm(p.yU, L_UP, 'U');
      arm(p.yL, L_LO, 'L');
      // earth-wire peak: short horns and the red aviation light on top
      const yP = h - 0.45;
      for (const su of [-1, 1]) {
        m.bar(P(su * 0.12, yP + 0.2, 0), P(su * 0.85, yP - 0.02, 0), 0.07, steelB, 0, zi);
        m.bar(P(su * 0.14, yP - 0.08, 0), P(su * 0.85, yP - 0.02, 0), 0.06, steel, 0, zi);
        const e = P(su * 0.85, yP - 0.06, 0);
        m.bx(e[0] - 0.05, e[1] - 0.05, e[2] - 0.05, e[0] + 0.05, e[1] + 0.03, e[2] + 0.05, K.steelD, 0, zi);
        ends['E' + (su < 0 ? 'L' : 'R')] = [e[0], e[1] - 0.04, e[2]];
      }
      m.bar(P(0, h - 0.15, 0), P(0, h + 0.18, 0), 0.06, steel, 0, zi);
      main.addSphere(cx, h + 0.27, cz, 0.1, 4, 6, K.red, 0.95, zi);
      return ends;
    }
    const pe1 = pylon(PYL[0], zEhv), pe2 = pylon(PYL[1], zEhv);
    // conductors and earth wires between the two pylons
    ['UL', 'UR', 'LL', 'LR'].forEach(k => m.wire(pe1[k], pe2[k], 0.42, 0.06, K.wire, 0, zEhv));
    ['EL', 'ER'].forEach(k => m.wire(pe1[k], pe2[k], 0.25, 0.05, K.wire, 0, zEhv));
    // the line continues to the substation gantry: attach points in substation data space, converted to this zone
    const toTen = (x, y, z) => [x + dSub[0] - dTen[0], y, z + dSub[1] - dTen[1]];
    const GX = -2.6, GY = 4.62;
    const attach = { UL: [GX, GY - 0.45, -3.95], LL: [GX, GY - 0.45, -3.7], UR: [GX, GY - 0.45, -1.0], LR: [GX, GY - 0.45, -0.75] };
    Object.keys(attach).forEach(k => { const a = attach[k]; m.wire(pe2[k], toTen(a[0], a[1], a[2]), 0.5, 0.06, K.wire, 0, s => s > 0.7 ? zSub : zEhv, 12); });
    api.claim(PYL[0].x + dTen[0], PYL[0].z + dTen[1], 2.4);
    api.claim(PYL[1].x + dTen[0], PYL[1].z + dTen[1], 2.4);

    // ================================================================== 2. Wind turbines
    api.reset();
    const turbineTower = (wt, zi) => {
      const x = wt.x, z = wt.z, h = wt.h;
      const rb = 0.52, rt = 0.27, y0 = 0.1;
      const rAt = y => rb + (rt - rb) * (y - y0) / (h - y0);
      m.cyl(x, 0, z, 1.0, 0.92, y0, 14, K.conc, 0, zi, true, 0.1);
      const white = [0.91, 0.93, 0.96], band = [0.60, 0.72, 0.58];
      const seg = (ya, yb, c) => m.tube([x, ya, z], [x, yb, z], rAt(ya), rAt(yb), 12, c, 0.03, zi, false, false, PI / 12);
      seg(y0, 1.15, band);
      seg(1.15, h * 0.34, white);
      seg(h * 0.34, h * 0.67, shade(white, 0.985));
      seg(h * 0.67, h, white);
      // base flange, section flanges
      m.tube([x, y0, z], [x, y0 + 0.16, z], rb + 0.07, rb + 0.07, 12, K.steelL, 0.0, zi, false, true, PI / 12);
      [h * 0.34, h * 0.67].forEach(yy => m.tube([x, yy - 0.04, z], [x, yy + 0.05, z], rAt(yy) + 0.035, rAt(yy) + 0.035, 12, [0.78, 0.82, 0.87], 0.0, zi, false, true, PI / 12));
      // door on the south face
      const aAt = y => rAt(y) * Math.cos(PI / 12) + 0.03;
      m.qo([x - 0.15, 0.16, z + aAt(0.16)], [x + 0.15, 0.16, z + aAt(0.16)], [x + 0.15, 0.78, z + aAt(0.78)], [x - 0.15, 0.78, z + aAt(0.78)], K.door, 0, zi, [x, 0.5, z]);
      m.qo([x - 0.19, 0.12, z + aAt(0.12) - 0.022], [x + 0.19, 0.12, z + aAt(0.12) - 0.022], [x + 0.19, 0.84, z + aAt(0.84) - 0.022], [x - 0.19, 0.84, z + aAt(0.84) - 0.022], K.steelL, 0, zi, [x, 0.5, z]);
      // nacelle: lofted housing, hub axis at (x, h + 0.22, z + 0.78)
      const ny = h + 0.22;
      const ringAt = (dz, hw, hh, ch) => {
        const c = z + dz;
        return [[x - hw + ch, ny - hh, c], [x + hw - ch, ny - hh, c], [x + hw, ny - hh + ch, c], [x + hw, ny + hh - ch, c], [x + hw - ch, ny + hh, c], [x - hw + ch, ny + hh, c], [x - hw, ny + hh - ch, c], [x - hw, ny - hh + ch, c]];
      };
      const nac = [ringAt(-0.80, 0.16, 0.17, 0.06), ringAt(-0.50, 0.27, 0.27, 0.08), ringAt(-0.05, 0.31, 0.30, 0.09), ringAt(0.45, 0.31, 0.29, 0.09), ringAt(0.68, 0.23, 0.22, 0.07)];
      m.loft(nac, i => i === 0 ? [0.86, 0.89, 0.93] : [0.94, 0.96, 0.98], 0.04, zi, true, true);
      // nacelle details: cooler on top at the rear, red beacon, anemometer and vane
      m.bx(x - 0.16, ny + 0.29, z - 0.50, x + 0.16, ny + 0.37, z - 0.12, [0.80, 0.84, 0.89], 0, zi);
      m.bar([x, ny + 0.37, z - 0.62], [x, ny + 0.67, z - 0.62], 0.025, K.steelD, 0, zi);
      m.bar([x - 0.14, ny + 0.67, z - 0.62], [x + 0.14, ny + 0.67, z - 0.62], 0.025, K.steelD, 0, zi);
      main.addSphere(x, ny + 0.74, z - 0.62, 0.065, 4, 6, K.red, 0.95, zi);
      main.addSphere(x - 0.15, ny + 0.67, z - 0.62, 0.035, 3, 5, K.steelD, 0, zi);
      main.addSphere(x + 0.15, ny + 0.67, z - 0.62, 0.035, 3, 5, K.steelD, 0, zi);
      // yaw collar under the nacelle
      m.tube([x, h - 0.2, z], [x, h - 0.06, z], rt + 0.05, rt + 0.04, 12, [0.78, 0.82, 0.87], 0, zi, false, true, PI / 12);
    };
    api.turbines.forEach((wt, i) => {
      const zi = i < 3 ? zEhv : -1;
      m.cyl(wt.x, 0, wt.z, 1.55, 1.5, 0.06, 16, [0.66, 0.65, 0.60], 0, zi, true, 0.2);   // gravel crane pad
      turbineTower(wt, zi);
      // pad-mount transformer beside the tower, cable to the base
      const kx = wt.x - 1.15, kz = wt.z + 0.75;
      m.bx(kx - 0.36, 0.06, kz - 0.3, kx + 0.36, 0.12, kz + 0.3, K.concD, 0, zi);
      m.bx(kx - 0.28, 0.12, kz - 0.22, kx + 0.28, 0.58, kz + 0.22, [0.50, 0.66, 0.60], 0, zi);
      m.bx(kx - 0.31, 0.58, kz - 0.25, kx + 0.31, 0.64, kz + 0.25, [0.40, 0.52, 0.50], 0, zi);
      m.bx(kx - 0.12, 0.16, kz + 0.22, kx + 0.12, 0.46, kz + 0.235, [0.30, 0.40, 0.42], 0, zi);
      m.bar([kx + 0.28, 0.1, kz - 0.02], [wt.x - 0.45, 0.1, wt.z + 0.25], 0.07, K.dark, 0, zi);
      api.claim(wt.x, wt.z, 1.9);
    });
    // Rotor (local space; hub at the origin, spins about z; renderFrame sets the pose at the nacelle front).
    {
      const wh = [0.94, 0.96, 0.98];
      mb.tube([0, 0, -0.1], [0, 0, 0.2], 0.27, 0.27, 12, [0.92, 0.94, 0.97], 0.04, zEhv, true, false);
      [[0.27, 0.2], [0.235, 0.36], [0.16, 0.5], [0.07, 0.6], [0.0, 0.66]].reduce((prev, cur) => {
        mb.tube([0, 0, prev[1]], [0, 0, cur[1]], prev[0], cur[0], 12, wh, 0.05, zEhv, false, false);
        return cur;
      });
      const stations = [[0.50, 0.36, 24], [0.90, 0.48, 17], [1.5, 0.45, 12], [2.4, 0.37, 8.5], [3.4, 0.28, 5.5], [4.3, 0.18, 3], [4.8, 0.06, 1.5]];
      for (let b = 0; b < 3; b++) {
        const a = b / 3 * PI * 2, R = [Math.cos(a), Math.sin(a), 0], T = [-Math.sin(a), Math.cos(a), 0], Zv = [0, 0, 1];
        // pitch bearing ring and root cuff
        mb.tube(mul(R, 0.2), mul(R, 0.62), 0.17, 0.14, 8, [0.84, 0.87, 0.91], 0.04, zEhv, false, false);
        const rings = stations.map(([r, c, tw]) => {
          const ph = tw * PI / 180;
          const chordDir = add(mul(T, Math.cos(ph)), mul(Zv, -Math.sin(ph)));
          const thick = add(mul(T, Math.sin(ph)), mul(Zv, Math.cos(ph)));
          const th = c * (r < 1.0 ? 0.36 : 0.22);
          const P0 = add(mul(R, r), [0, 0, 0.18]);
          return [add(P0, mul(chordDir, -0.28 * c)), add(add(P0, mul(chordDir, 0.04 * c)), mul(thick, -th)), add(P0, mul(chordDir, 0.72 * c)), add(add(P0, mul(chordDir, 0.04 * c)), mul(thick, th * 0.3))];
        });
        mb.loft(rings, i => i === stations.length - 2 ? [0.93, 0.36, 0.22] : (i === 0 ? [0.82, 0.85, 0.89] : [0.95, 0.96, 0.98]), 0.05, zEhv, false, true);
      }
    }

    // ================================================================== 3. HS/MS substation (data space around (-2, -1.5))
    api.at('hs_ms_substation');
    {
      // The engine's substation light is strong red when overloaded (it multiplies the red channel of every surface within
      // ~4 units), so the yard uses a cool, low-red palette: it still reads as steel and concrete in daylight, but under the
      // alarm light it turns violet-blue instead of washing out to white and pink.
      const KS = Object.assign({}, K, {
        steel: [0.44, 0.58, 0.76], steelL: [0.54, 0.69, 0.86], steelD: [0.34, 0.43, 0.58], steelDD: [0.24, 0.31, 0.43],
        tank: [0.36, 0.55, 0.74], tankL: [0.46, 0.63, 0.80], rad: [0.58, 0.73, 0.88], porc: [0.62, 0.42, 0.30], ceram: [0.66, 0.66, 0.58],
        teal: [0.10, 0.62, 0.68], tealD: [0.08, 0.42, 0.52]
      });
      const Y = { apron: [0.46, 0.52, 0.58], gravel: [0.34, 0.39, 0.44], pad: [0.28, 0.34, 0.42] };
      const X0 = -7.1, X1 = 3.9, Z0 = -5.6, Z1 = 2.6;
      // Yard: concrete apron with an inset gravel bed (the rim reads as the kerb)
      m.bx(X0, 0, Z0, X1, 0.14, Z1, Y.apron, 0, zSub);
      m.bx(X0 + 0.28, 0.14, Z0 + 0.28, X1 - 0.28, 0.185, Z1 - 0.28, Y.gravel, 0, zSub);
      const pad = (x0, z0, x1, z1, c) => m.bx(x0, 0.185, z0, x1, 0.235, z1, c || Y.pad, 0, zSub);

      // ---- control building (north-west), door on the west face next to the gate
      {
        const bx0 = -6.2, bx1 = -3.5, bz0 = -5.15, bz1 = -3.4, yb = 0.185, wall = [0.60, 0.70, 0.79];
        pad(bx0 - 0.35, bz0 - 0.1, bx1 + 0.3, bz1 + 0.35, Y.apron);
        m.bx(bx0, yb + 0.05, bz0, bx1, 0.47, bz1, [0.50, 0.53, 0.58], 0, zSub);
        m.bx(bx0 + 0.02, 0.47, bz0 + 0.02, bx1 - 0.02, 1.78, bz1 - 0.02, wall, 0, zSub);
        m.bx(bx0 - 0.03, 1.5, bz0 - 0.03, bx1 + 0.03, 1.66, bz1 + 0.03, KS.teal, 0, zSub);   // teal band
        m.gable((bx0 + bx1) / 2, 1.8, (bz0 + bz1) / 2, bx1 - bx0, bz1 - bz0, 0.52, 0.2, [0.36, 0.43, 0.54], 0, zSub, KS.steelL);
        // windows on the south and west faces (warm glow at night)
        const winS = (cx, y0, y1, w) => {
          m.bx(cx - w / 2 - 0.05, y0 - 0.05, bz1, cx + w / 2 + 0.05, y1 + 0.05, bz1 + 0.05, KS.steelL, 0, zSub);
          m.bx(cx - w / 2, y0, bz1 + 0.05, cx + w / 2, y1, bz1 + 0.075, KS.win, 0.62, zSub);
          m.bx(cx - w / 2 - 0.09, y0 - 0.1, bz1, cx + w / 2 + 0.09, y0 - 0.05, bz1 + 0.12, Y.apron, 0, zSub);
        };
        [-5.5, -4.9].forEach(cx => winS(cx, 0.88, 1.32, 0.42));
        const winW = (cz, y0, y1, w) => {
          m.bx(bx0 - 0.05, y0 - 0.05, cz - w / 2 - 0.05, bx0, y1 + 0.05, cz + w / 2 + 0.05, KS.steelL, 0, zSub);
          m.bx(bx0 - 0.075, y0, cz - w / 2, bx0 - 0.05, y1, cz + w / 2, KS.win, 0.62, zSub);
        };
        winW(-4.95, 0.88, 1.32, 0.34); winW(-3.75, 0.88, 1.32, 0.34);
        // west door with a small canopy and a lamp
        m.bx(bx0 - 0.07, 0.47, -4.58, bx0, 1.36, -4.08, [0.18, 0.34, 0.48], 0, zSub);
        m.bx(bx0 - 0.1, 0.9, -4.42, bx0 - 0.07, 1.0, -4.38, KS.steelL, 0, zSub);
        m.bx(bx0 - 0.4, 1.42, -4.72, bx0 - 0.02, 1.48, -3.94, [0.36, 0.43, 0.54], 0, zSub);
        m.bx(bx0 - 0.1, 1.28, -4.35, bx0 - 0.02, 1.34, -4.3, [1.0, 0.93, 0.78], 0.9, zSub);
        // south door and meter cabinet, AC unit, antenna
        m.bx(-4.45, 0.47, bz1, -4.0, 1.25, bz1 + 0.04, [0.18, 0.34, 0.48], 0, zSub);
        m.bx(-3.9, 0.5, bz1, -3.6, 1.0, bz1 + 0.12, KS.steel, 0, zSub);
        m.bx(-3.86, 0.56, bz1 + 0.12, -3.64, 0.9, bz1 + 0.135, KS.tealD, 0, zSub);
        m.bx(-3.78, 0.84, bz1 + 0.135, -3.72, 0.88, bz1 + 0.15, KS.green, 0.9, zSub);
        m.bx(-5.9, 0.19, bz1 + 0.02, -5.5, 0.55, bz1 + 0.22, KS.steelL, 0, zSub);
        m.cyl(-5.7, 0.552, bz1 + 0.12, 0.13, 0.13, 0.015, 8, KS.dark, 0, zSub);
        m.bar([-5.9, 2.25, -4.3], [-5.9, 3.05, -4.3], 0.04, KS.steelD, 0, zSub);
        m.bar([-5.9, 2.9, -4.3], [-5.62, 3.0, -4.3], 0.03, KS.steelD, 0, zSub);
        main.addSphere(-5.9, 3.1, -4.3, 0.045, 3, 5, KS.red, 0.95, zSub);
      }
      // path from the gate to the door
      pad(-6.95, -4.65, -6.2, -4.0, Y.apron);

      // ---- pillar pedestal: the thermal pillar (engine) floats from y = 2.6, give it a steel stand
      {
        const px = -0.6, pz = -1.4;
        m.bx(px - 0.8, 0.185, pz - 0.8, px + 0.8, 0.3, pz + 0.8, Y.pad, 0, zSub);
        const lg = [[-0.55, -0.55], [0.55, -0.55], [0.55, 0.55], [-0.55, 0.55]];
        lg.forEach(([a, b]) => m.tube([px + a, 0.3, pz + b], [px + a * 0.82, 2.46, pz + b * 0.82], 0.07, 0.06, 6, KS.steelD, 0, zSub, false, false));
        [0.9, 1.7].forEach(y => {
          const w = 0.55 - (y - 0.3) / 2.16 * 0.1, s = 1 - 0.18 * (y - 0.3) / 2.16;
          for (let i = 0; i < 4; i++) {
            const a = lg[i], b = lg[(i + 1) % 4];
            m.bar([px + a[0] * s, y, pz + a[1] * s], [px + b[0] * s, y, pz + b[1] * s], 0.05, KS.steel, 0, zSub);
          }
          m.bar([px - w, y - 0.7, pz - w], [px + w, y, pz - w], 0.04, KS.steel, 0, zSub);
          m.bar([px + w, y - 0.7, pz + w], [px - w, y, pz + w], 0.04, KS.steel, 0, zSub);
        });
        m.tube([px, 2.44, pz], [px, 2.56, pz], 0.84, 0.84, 12, KS.steelDD, 0, zSub, false, true);
        // gauge cabinet on the platform rim
        m.bx(px + 0.55, 2.56, pz + 0.55, px + 0.8, 2.78, pz + 0.74, KS.steelL, 0, zSub);
      }

      // ---- power transformers
      const xfmr = (cx, cz, side) => {
        const yb = 0.34, L = 1.7, Wd = 1.3, H = 1.1;
        const x0 = cx - L / 2, x1 = cx + L / 2, z0 = cz - Wd / 2, z1 = cz + Wd / 2, top = yb + H + 0.08;
        // pad with oil-pit rim, skid rails
        pad(x0 - 0.3, z0 - 0.3, x1 + 0.3, z1 + 0.3, Y.pad);
        m.bx(x0 - 0.12, 0.235, z0 - 0.05, x0 + 0.1, yb, z1 + 0.05, KS.steelDD, 0, zSub);
        m.bx(x1 - 0.1, 0.235, z0 - 0.05, x1 + 0.12, yb, z1 + 0.05, KS.steelDD, 0, zSub);
        m.bx(x0, yb, z0, x1, yb + H, z1, KS.tank, 0, zSub);
        m.bx(x0 - 0.05, yb + H, z0 - 0.05, x1 + 0.05, top, z1 + 0.05, KS.tankL, 0, zSub);
        const rib = shade(KS.tank, 0.8);
        for (let i = 0; i < 7; i++) {
          const x = x0 + 0.25 + i * 0.2;
          m.bx(x - 0.03, yb + 0.08, z1, x + 0.03, yb + H - 0.04, z1 + 0.035, rib, 0, zSub);
          m.bx(x - 0.03, yb + 0.08, z0 - 0.035, x + 0.03, yb + H - 0.04, z0, rib, 0, zSub);
        }
        for (let i = 0; i < 4; i++) {
          const z = z0 + 0.2 + i * 0.3;
          m.bx(x0 - 0.035, yb + 0.08, z - 0.03, x0, yb + H - 0.04, z + 0.03, rib, 0, zSub);
          m.bx(x1, yb + 0.08, z - 0.03, x1 + 0.035, yb + H - 0.04, z + 0.03, rib, 0, zSub);
        }
        // radiator bank on one long side: header pipes and fins
        const zf = side > 0 ? z1 : z0;
        const za = zf + side * 0.1, zb = zf + side * 0.34;
        const zlo = Math.min(za, zb), zhi = Math.max(za, zb);
        for (let i = 0; i < 9; i++) {
          const x = x0 + 0.2 + i * 0.16;
          m.bx(x - 0.035, yb + 0.12, zlo, x + 0.035, yb + H - 0.08, zhi, i % 2 ? KS.rad : shade(KS.rad, 0.94), 0, zSub);
        }
        m.tube([x0 + 0.1, yb + H - 0.12, zf + side * 0.07], [x1 - 0.1, yb + H - 0.12, zf + side * 0.07], 0.055, 0.055, 6, KS.tankL, 0, zSub, true, true);
        m.tube([x0 + 0.1, yb + 0.14, zf + side * 0.07], [x1 - 0.1, yb + 0.14, zf + side * 0.07], 0.055, 0.055, 6, KS.tankL, 0, zSub, true, true);
        // conservator tank on saddles
        const cy = top + 0.34;
        m.bx(cx - 0.12, top, cz - 0.2, cx - 0.04, cy - 0.12, cz + 0.2, KS.steelD, 0, zSub);
        m.bx(cx + 0.38, top, cz - 0.2, cx + 0.46, cy - 0.12, cz + 0.2, KS.steelD, 0, zSub);
        m.tube([cx - 0.28, cy, cz], [cx + 0.58, cy, cz], 0.25, 0.25, 10, KS.tankL, 0, zSub, true, true);
        m.tube([cx + 0.58, cy, cz], [cx + 0.64, cy, cz], 0.2, 0.2, 10, KS.steelD, 0, zSub, false, true);
        // HV bushings (west end) and LV bushings (east end)
        [-0.38, 0, 0.38].forEach(dz => {
          column(cx - 0.62, cz + dz, top, 0.9, 0.065, 4, 0.135, KS.porc, zSub);
          m.bx(cx - 0.62 - 0.05, top + 0.9, cz + dz - 0.05, cx - 0.62 + 0.05, top + 0.96, cz + dz + 0.05, KS.steelL, 0, zSub);
          column(cx + 0.74, cz + dz * 1.15, top, 0.55, 0.05, 3, 0.1, KS.ceram, zSub);
        });
        // tap-changer / cooler control cabinet on the west face with a tiny status lamp
        m.bx(x0 - 0.27, yb + 0.12, cz - 0.28, x0 - 0.035, yb + 0.82, cz + 0.28, KS.tealD, 0, zSub);
        m.bx(x0 - 0.3, yb + 0.7, cz - 0.3, x0 - 0.035, yb + 0.76, cz + 0.3, KS.steelL, 0, zSub);
        m.bx(x0 - 0.285, yb + 0.5, cz + 0.17, x0 - 0.27, yb + 0.56, cz + 0.23, KS.green, 0.95, zSub);
      };
      xfmr(-1.6, -3.0, -1);
      xfmr(-1.6, 0.2, 1);

      // ---- HV gantry (x = GX): lattice masts, truss beam, hanging strain insulators
      const lmast = (x, z, h, w0, w1, t) => {
        const n = Math.max(2, Math.round(h / 0.7));
        const WW = i => w0 + (w1 - w0) * i / n, YY = i => 0.185 + (h - 0.185) * i / n;
        m.bx(x - w0 - 0.12, 0.185, z - w0 - 0.12, x + w0 + 0.12, 0.3, z + w0 + 0.12, Y.pad, 0, zSub);
        for (let i = 0; i < n; i++) {
          const wa = WW(i), wb = WW(i + 1), ya = YY(i), yb2 = YY(i + 1);
          for (const a of [-1, 1]) for (const b of [-1, 1]) m.bar([x + a * wa, ya, z + b * wa], [x + a * wb, yb2, z + b * wb], t, KS.steel, 0, zSub);
          if (i > 0) {
            m.bar([x - wa, ya, z - wa], [x + wa, ya, z - wa], t * 0.7, KS.steelL, 0, zSub); m.bar([x - wa, ya, z + wa], [x + wa, ya, z + wa], t * 0.7, KS.steelL, 0, zSub);
            m.bar([x - wa, ya, z - wa], [x - wa, ya, z + wa], t * 0.7, KS.steelL, 0, zSub); m.bar([x + wa, ya, z - wa], [x + wa, ya, z + wa], t * 0.7, KS.steelL, 0, zSub);
          }
          m.bar([x - wa, ya, z + wa], [x + wb, yb2, z + wb], t * 0.6, KS.steelL, 0, zSub);
          m.bar([x - wa, ya, z - wa], [x - wb, yb2, z + wb], t * 0.6, KS.steelL, 0, zSub);
          m.bar([x - wa, ya, z - wa], [x + wb, yb2, z - wb], t * 0.6, KS.steelL, 0, zSub);
          m.bar([x + wa, ya, z - wa], [x + wb, yb2, z + wb], t * 0.6, KS.steelL, 0, zSub);
        }
      };
      {
        const gz0 = -4.72, gz1 = 1.92;
        lmast(GX, gz0, GY + 0.02, 0.3, 0.14, 0.08);
        lmast(GX, gz1, GY + 0.02, 0.3, 0.14, 0.08);
        // truss beam
        m.bar([GX, 4.9, gz0 - 0.1], [GX, 4.9, gz1 + 0.1], 0.1, KS.steelL, 0, zSub);
        m.bar([GX, GY - 0.02, gz0 - 0.1], [GX, GY - 0.02, gz1 + 0.1], 0.09, KS.steel, 0, zSub);
        const nt = 16;
        for (let i = 0; i < nt; i++) {
          const za = gz0 - 0.1 + (gz1 - gz0 + 0.2) * i / nt, zb = gz0 - 0.1 + (gz1 - gz0 + 0.2) * (i + 1) / nt;
          if (i % 2 === 0) m.bar([GX, GY - 0.02, za], [GX, 4.9, zb], 0.06, KS.steel, 0, zSub); else m.bar([GX, 4.9, za], [GX, GY - 0.02, zb], 0.06, KS.steel, 0, zSub);
        }
        // hangers: incoming line (4), T1 (3), bay bus (3), T2 (3)
        const hz = [-3.95, -3.7, -3.45, -3.0, -2.55, -2.15, -1.75, -1.35, -1.0, -0.75, -0.3, 0.2, 0.7];
        hz.forEach(z => { insul(GX, GY - 0.03, z, 0.42, zSub); });
        // feed wires from the strain points to the HV bushing tops (T1 z = -3, T2 z = 0.2)
        [[-3.0, [-3.45, -3.0, -2.55]], [0.2, [-0.3, 0.2, 0.7]]].forEach(([tz, hs]) => {
          hs.forEach((hzz, i) => m.wire([GX, GY - 0.45, hzz], [-1.6 - 0.62, 1.52 + 0.96 + 0.02, tz + (i - 1) * 0.38], 0.08, 0.04, KS.wire, 0, zSub, 5));
        });
      }

      // ---- HV bays: three bays of three breaker poles under a bus on two T-masts
      {
        const bayX = [-6.0, -5.1, -4.2], phZ = [-2.15, -1.75, -1.35];
        const bxW = -6.85, bxE = -3.75, yBus = 3.05;
        const tmast = x => {
          lmast(x, -1.75, 3.55, 0.22, 0.11, 0.07);
          m.bar([x, 3.55, phZ[0] - 0.3], [x, 3.55, phZ[2] + 0.3], 0.09, KS.steelL, 0, zSub);
          phZ.forEach(z => insul(x, 3.52, z, 0.4, zSub));
        };
        tmast(bxW); tmast(bxE);
        phZ.forEach(pz => m.wire([bxW, yBus + 0.07, pz], [bxE, yBus + 0.07, pz], 0.12, 0.04, KS.wire, 0, zSub, 6));
        bayX.forEach((x, bi) => {
          m.bx(x - 0.32, 0.185, phZ[0] - 0.32, x + 0.32, 0.26, phZ[2] + 0.32, Y.pad, 0, zSub);
          phZ.forEach(pz => {
            m.bx(x - 0.07, 0.26, pz - 0.07, x + 0.07, 0.76, pz + 0.07, KS.steelD, 0, zSub);
            column(x, pz, 0.76, 0.85, 0.06, 3, 0.115, KS.porc, zSub);
            m.bx(x - 0.1, 1.61, pz - 0.1, x + 0.1, 1.69, pz + 0.1, KS.steelL, 0, zSub);
            const s = (x - bxW) / (bxE - bxW), yw = yBus + 0.07 - 4 * 0.12 * s * (1 - s);
            m.bar([x, 1.69, pz], [x, yw, pz], 0.035, KS.wire, 0, zSub);
          });
          // operating mechanism cabinet in front of the bay
          m.bx(x - 0.26, 0.26, phZ[2] + 0.4, x + 0.26, 0.82, phZ[2] + 0.72, KS.tealD, 0, zSub);
          m.bx(x - 0.28, 0.82, phZ[2] + 0.38, x + 0.28, 0.88, phZ[2] + 0.74, KS.steelL, 0, zSub);
          m.bx(x + 0.1, 0.5, phZ[2] + 0.72, x + 0.16, 0.56, phZ[2] + 0.75, bi === 1 ? KS.yellow : KS.green, 0.95, zSub);
        });
        // bus continues to the main gantry
        phZ.forEach(pz => m.wire([bxE, yBus + 0.07, pz], [GX, GY - 0.45, pz], 0.08, 0.04, KS.wire, 0, zSub, 4));
      }

      // ---- MS switchgear halls on the east side with elevated bus ducts from the transformers
      {
        const hall = (z0, z1) => {
          const x0 = 2.5, x1 = 3.45, yb = 0.185;
          pad(x0 - 0.2, z0 - 0.2, x1 + 0.1, z1 + 0.2, Y.apron);
          m.bx(x0, yb + 0.05, z0, x1, 0.45, z1, [0.50, 0.53, 0.58], 0, zSub);
          m.bx(x0 + 0.02, 0.45, z0 + 0.02, x1 - 0.02, 1.52, z1 - 0.02, [0.58, 0.69, 0.80], 0, zSub);
          m.bx(x0 - 0.12, 1.52, z0 - 0.12, x1 + 0.12, 1.62, z1 + 0.12, [0.36, 0.43, 0.54], 0, zSub);
          m.bx(x0 - 0.04, 1.3, z0 - 0.04, x1 + 0.04, 1.4, z1 + 0.04, KS.teal, 0, zSub);
          // double doors and louvres on the west face
          const zc = (z0 + z1) / 2;
          m.bx(x0 - 0.045, 0.45, zc - 0.34, x0, 1.2, zc - 0.01, [0.18, 0.34, 0.48], 0, zSub);
          m.bx(x0 - 0.045, 0.45, zc + 0.01, x0, 1.2, zc + 0.34, [0.18, 0.34, 0.48], 0, zSub);
          m.bx(x0 - 0.075, 0.78, zc - 0.07, x0 - 0.045, 0.9, zc - 0.03, KS.steelL, 0, zSub);
          m.bx(x0 - 0.075, 0.78, zc + 0.03, x0 - 0.045, 0.9, zc + 0.07, KS.steelL, 0, zSub);
          m.bx(x0 - 0.04, 0.5, z1 - 0.2, x0 - 0.02, 0.7, z1 - 0.1, KS.yellow, 0, zSub);
          m.bx(x0 + 0.2, 1.62, zc - 0.15, x0 + 0.5, 1.8, zc + 0.15, KS.steelL, 0, zSub);
        };
        hall(-4.15, -2.45); hall(-1.1, 0.5);
        // bus ducts on legs, above the cage's lower rail and the feeder cables
        [-3.0, 0.2].forEach((z, i) => {
          const x0 = -0.75, x1 = 2.5;
          m.bx(x0, 1.12, z - 0.15, x1, 1.38, z + 0.15, KS.steelL, 0, zSub);
          m.bx(x0 + 0.1, 1.07, z - 0.1, x1, 1.12, z + 0.1, KS.steelD, 0, zSub);
          (i === 0 ? [0.95, 1.8] : [-0.15, 1.7]).forEach(x => { m.bx(x - 0.05, 0.235, z - 0.1, x + 0.05, 1.07, z + 0.1, KS.steelD, 0, zSub); m.bx(x - 0.12, 0.185, z - 0.15, x + 0.12, 0.26, z + 0.15, Y.pad, 0, zSub); });
        });
      }

      // ---- perimeter fence, gate on the west side, floodlight masts
      {
        const fx0 = -6.8, fx1 = 3.7, fz0 = -5.35, fz1 = 2.4;
        fence('x', fz0, fx0, fx1, null, dSub, zSub);
        fence('x', fz1, fx0, fx1, null, dSub, zSub);
        fence('z', fx0, fz0, fz1, [-5.0, -3.6], dSub, zSub);
        fence('z', fx1, fz0, fz1, null, dSub, zSub);
        // gate: heavy posts, two leaves
        [-5.0, -3.6].forEach(z => { m.bx(fx0 - 0.09, 0.05, z - 0.09, fx0 + 0.09, 1.28, z + 0.09, KS.steelDD, 0, zSub); m.bx(fx0 - 0.12, 1.28, z - 0.12, fx0 + 0.12, 1.34, z + 0.12, KS.steelD, 0, zSub); });
        [[-5.0, -4.3], [-4.3, -3.6]].forEach(([za, zb]) => {
          [0.3, 1.05].forEach(y => m.bar([fx0, y, za + 0.05], [fx0, y, zb - 0.05], 0.06, KS.steelL, 0, zSub));
          m.bar([fx0, 0.3, za + 0.05], [fx0, 1.05, zb - 0.05], 0.045, KS.steel, 0, zSub);
          m.bar([fx0, 0.3, zb - 0.05], [fx0, 1.05, za + 0.05], 0.045, KS.steel, 0, zSub);
          m.bar([fx0, 0.3, za + 0.05], [fx0, 1.05, za + 0.05], 0.05, KS.steelL, 0, zSub);
          m.bar([fx0, 0.3, zb - 0.05], [fx0, 1.05, zb - 0.05], 0.05, KS.steelL, 0, zSub);
        });
        m.bx(fx0 - 0.1, 0.62, -3.58, fx0 - 0.07, 0.86, -3.4, KS.yellow, 0, zSub);
        [[fx0, -5.3], [fx1, -4.9], [fx1, 2.3], [fx0, 2.3]].forEach(([x, z]) => {
          m.tube([x, 0.185, z], [x, 3.3, z], 0.07, 0.045, 6, KS.steelD, 0, zSub, false, true);
          const dx = x < 0 ? 0.28 : -0.28, dz2 = z < -2 ? 0.28 : -0.28;
          m.bar([x, 3.25, z], [x + dx, 3.32, z + dz2], 0.045, KS.steelD, 0, zSub);
          m.bx(x + dx - 0.12, 3.25, z + dz2 - 0.08, x + dx + 0.12, 3.31, z + dz2 + 0.08, KS.dark, 0, zSub);
          m.bx(x + dx - 0.09, 3.215, z + dz2 - 0.05, x + dx + 0.09, 3.25, z + dz2 + 0.05, [1.0, 0.95, 0.82], 0.95, zSub);
        });
      }
    }
    api.claim(-2.0 + dSub[0], -1.5 + dSub[1], 6.8);

    // ------------------------------------------------------------------ shared small structures
    // Compact utility cabin: plinth, walls, teal band, roof (flat or pitched), doors/louvres on the south and west faces.
    const cabin = (x0, z0, x1, z1, yb, h, o, zi) => {
      const body = o.body || [0.78, 0.79, 0.81], roof = o.roof || [0.36, 0.43, 0.54], doorC = o.door || [0.18, 0.34, 0.48];
      const pl = 0.14, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
      m.bx(x0 - 0.04, yb, z0 - 0.04, x1 + 0.04, yb + pl, z1 + 0.04, o.plinth || K.concD, 0, zi);
      m.bx(x0, yb + pl, z0, x1, yb + h, z1, body, 0, zi);
      if (o.band !== null) m.bx(x0 - 0.025, yb + h - 0.3, z0 - 0.025, x1 + 0.025, yb + h - 0.18, z1 + 0.025, o.band || K.teal, 0, zi);
      if (o.pitched) m.gable(cx, yb + h + 0.02, cz, x1 - x0, z1 - z0, o.pitched, 0.14, roof, 0, zi, shade(roof, 1.25));
      else {
        m.bx(x0 - 0.13, yb + h, z0 - 0.13, x1 + 0.13, yb + h + 0.09, z1 + 0.13, roof, 0, zi);
        m.bx(x0 - 0.05, yb + h + 0.09, z0 - 0.05, x1 + 0.05, yb + h + 0.14, z1 + 0.05, shade(roof, 1.18), 0, zi);
      }
      const dH = Math.min(0.85, h - pl - 0.38), dY1 = yb + pl + dH;
      const leaf = (a, b, ya, yb2, face, sgn) => {
        if (face === 'S') { m.bx(a, ya, z1, b, yb2, z1 + 0.04, doorC, 0, zi); m.bx(a, ya + 0.02, z1 + 0.04, b, ya + 0.04, z1 + 0.045, K.steelL, 0, zi); }
        else { m.bx(x0 - 0.04, ya, a, x0, yb2, b, doorC, 0, zi); }
      };
      const handleS = x => m.bx(x - 0.025, yb + pl + dH * 0.4, z1 + 0.04, x + 0.025, yb + pl + dH * 0.4 + 0.08, z1 + 0.075, K.steelL, 0, zi);
      const handleW = z => m.bx(x0 - 0.075, yb + pl + dH * 0.4, z - 0.025, x0 - 0.04, yb + pl + dH * 0.4 + 0.08, z + 0.025, K.steelL, 0, zi);
      const louvre = (face, c, w, y0) => {
        for (let i = 0; i < 5; i++) {
          const y = y0 + i * 0.065;
          if (face === 'S') m.bx(c - w / 2, y, z1, c + w / 2, y + 0.03, z1 + 0.05, K.steelD, 0, zi);
          else m.bx(x0 - 0.05, y, c - w / 2, x0, y + 0.03, c + w / 2, K.steelD, 0, zi);
        }
      };
      const sign = (face, c, y) => {  // yellow warning plate
        if (face === 'S') m.bx(c - 0.07, y, z1, c + 0.07, y + 0.12, z1 + 0.04, K.yellow, 0, zi); else m.bx(x0 - 0.04, y, c - 0.07, x0, y + 0.12, c + 0.07, K.yellow, 0, zi);
      };
      if (o.doorS) {
        const w = o.doorS;
        if (o.doorsDouble) { leaf(cx - w / 2, cx - 0.01, yb + pl, dY1, 'S'); leaf(cx + 0.01, cx + w / 2, yb + pl, dY1, 'S'); handleS(cx - 0.07); handleS(cx + 0.07); }
        else { leaf(cx - w / 2, cx + w / 2, yb + pl, dY1, 'S'); handleS(cx + w / 2 - 0.1); }
      }
      if (o.doorW) {
        const w = o.doorW;
        leaf(cz - w / 2, cz + w / 2, yb + pl, dY1, 'W'); handleW(cz + w / 2 - 0.1);
      }
      if (o.louvS) louvre('S', o.louvS[0], o.louvS[1], o.louvS[2] === undefined ? yb + h - 0.62 : o.louvS[2]);
      if (o.louvW) louvre('W', o.louvW[0], o.louvW[1], o.louvW[2] === undefined ? yb + h - 0.62 : o.louvW[2]);
      if (o.signS !== undefined) sign('S', o.signS, yb + pl + 0.58);
      if (o.signW !== undefined) sign('W', o.signW, yb + pl + 0.58);
      if (o.light) { const rx = x1 - 0.2, ly = o.pitched ? yb + h + 0.02 + o.pitched : yb + h + 0.14; m.bx(rx - 0.035, ly, cz - 0.035, rx + 0.035, ly + 0.07, cz + 0.035, o.light, 0.95, zi); }
    };
    // Thin flat panel (one quad) lying on a plane given by an up-offset; used for lines and markings.
    const strip = (x0, z0, x1, z1, y, c, e, zi) => m.qo([x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0], c, e || 0, zi, [(x0 + x1) / 2, y - 1, (z0 + z1) / 2]);
    const bollard = (x, z, y0, zi, c) => { m.bx(x - 0.05, y0, z - 0.05, x + 0.05, y0 + 0.32, z + 0.05, c || K.white, 0, zi); m.bx(x - 0.062, y0 + 0.2, z - 0.062, x + 0.062, y0 + 0.26, z + 0.062, K.red, 0, zi); };
    // Photovoltaic panel on an inclined plane: frame slab, glass, cell lines. o = lower-left corner, ex across, ev up the slope.
    const pvPanel = (o, ex, ev, nUp, cols, rows, zi, jit, thick) => {
      const th = thick || 0.05, W = Math.hypot(ex[0], ex[1], ex[2]), Ln = Math.hypot(ev[0], ev[1], ev[2]);
      const ux = mul(ex, 1 / W), uv = mul(ev, 1 / Ln);
      m.obox(sub(o, mul(nUp, th)), ex, mul(nUp, th), ev, K.steelL, 0, zi);
      const ins = 0.045, glass = shade([0.10, 0.17, 0.35], 1 + jit), line = [0.40, 0.50, 0.70];
      const pt = (u, v, off) => add(add(add(o, mul(ux, u)), mul(uv, v)), mul(nUp, off));
      const ref = sub(add(o, mul(add(ex, ev), 0.5)), mul(nUp, 0.3));
      m.qo(pt(ins, ins, 0.02), pt(W - ins, ins, 0.02), pt(W - ins, Ln - ins, 0.02), pt(ins, Ln - ins, 0.02), glass, 0.02, zi, ref);
      const lw = 0.014;
      for (let k = 1; k < cols; k++) {
        const u = ins + (W - 2 * ins) * k / cols, w = k === cols / 2 ? 0.032 : lw;
        m.qo(pt(u - w, ins, 0.045), pt(u + w, ins, 0.045), pt(u + w, Ln - ins, 0.045), pt(u - w, Ln - ins, 0.045), k === cols / 2 ? [0.62, 0.68, 0.78] : line, 0.02, zi, ref);
      }
      for (let k = 1; k < rows; k++) {
        const v = ins + (Ln - 2 * ins) * k / rows;
        m.qo(pt(ins, v - lw, 0.045), pt(W - ins, v - lw, 0.045), pt(W - ins, v + lw, 0.045), pt(ins, v + lw, 0.045), line, 0.02, zi, ref);
      }
    };

    // ================================================================== 4. Solar park (data space around (15, -15.5))
    const dSol = dlt('solar_park');
    api.at('solar_park');
    const zSol = Z['solar_park'];
    {
      const FX0 = 8.5, FX1 = 22.0, FZ0 = -20.9, FZ1 = -10.9;
      const poly = linkPath(2, dSol, 0.55, 1.0, 20);
      // field and access track along the cable route
      m.bx(FX0 - 0.25, 0, FZ0 - 0.25, FX1 + 0.25, 0.045, FZ1 + 0.25, [0.36, 0.52, 0.33], 0, zSol);
      const trackC = [0.74, 0.70, 0.60];
      for (let i = 0; i < poly.length - 1; i++) {
        const a = poly[i], b = poly[i + 1];
        if (a[0] < FX0 - 0.3 && b[0] < FX0 - 0.3) continue;
        const dx = b[0] - a[0], dz = b[2] - a[2], l = Math.hypot(dx, dz), nx = -dz / l * 0.5, nz = dx / l * 0.5;
        m.qo([a[0] + nx, 0.075, a[2] + nz], [b[0] + nx, 0.075, b[2] + nz], [b[0] - nx, 0.075, b[2] - nz], [a[0] - nx, 0.075, a[2] - nz], trackC, 0, zSol, [a[0], -1, a[2]]);
      }
      // gate where the cable route crosses the south fence
      let gx = 9.5;
      for (let i = 0; i < poly.length - 1; i++) if (poly[i][2] <= FZ1 && poly[i + 1][2] <= FZ1 && (poly[i][2] - FZ1) * (poly[i + 1][2] - FZ1) <= 0.0001) { gx = poly[i][0]; }
      for (let i = 0; i < poly.length - 1; i++) { const a = poly[i], b = poly[i + 1]; if ((a[2] - FZ1) * (b[2] - FZ1) <= 0 && a[2] !== b[2]) gx = a[0] + (b[0] - a[0]) * (FZ1 - a[2]) / (b[2] - a[2]); }
      gx = Math.max(FX0 + 0.9, gx);
      const gate = [gx - 0.75, gx + 0.75];
      fence('x', FZ1, FX0, FX1, gate, dSol, zSol);
      fence('x', FZ0, FX0, FX1, null, dSol, zSol);
      fence('z', FX0, FZ0, FZ1, null, dSol, zSol);
      fence('z', FX1, FZ0, FZ1, null, dSol, zSol);
      [gate[0], gate[1]].forEach(x => { m.bx(x - 0.09, 0.05, FZ1 - 0.09, x + 0.09, 1.25, FZ1 + 0.09, K.steelDD, 0, zSol); m.bx(x - 0.12, 1.25, FZ1 - 0.12, x + 0.12, 1.3, FZ1 + 0.12, K.steelD, 0, zSol); });
      // sliding gate leaf, parked open along the fence
      [0.3, 1.0].forEach(y => m.bar([gate[1] + 0.05, y, FZ1 - 0.12], [gate[1] + 1.55, y, FZ1 - 0.12], 0.06, K.steelL, 0, zSol));
      m.bar([gate[1] + 0.05, 0.3, FZ1 - 0.12], [gate[1] + 1.55, 1.0, FZ1 - 0.12], 0.045, K.steel, 0, zSol);
      m.bar([gate[1] + 0.05, 1.0, FZ1 - 0.12], [gate[1] + 1.55, 0.3, FZ1 - 0.12], 0.045, K.steel, 0, zSol);
      m.bx(gate[0] - 0.4, 0.62, FZ1 - 0.12, gate[0] - 0.12, 0.9, FZ1 - 0.1, K.yellow, 0, zSol);
      // central MV station: cabin, transformer, cable duct
      const stX0 = 14.0, stX1 = 16.6, stZ0 = -16.35, stZ1 = -15.05;
      m.bx(stX0 - 0.35, 0.045, stZ0 - 0.35, stX1 + 1.5, 0.085, stZ1 + 0.35, [0.58, 0.58, 0.56], 0, zSol);
      cabin(stX0, stZ0, stX1, stZ1, 0.085, 1.05, { body: [0.80, 0.82, 0.84], doorS: 0.9, doorsDouble: true, louvW: [(stZ0 + stZ1) / 2, 0.7, 0.55], louvS: [stX0 + 0.38, 0.5, 0.62], signS: stX1 - 0.3, light: K.green, door: [0.20, 0.40, 0.56] }, zSol);
      m.bx(stX0 + 1.1, 1.15, stZ0 + 0.3, stX0 + 1.9, 1.35, stZ1 - 0.3, K.steelL, 0, zSol);
      {   // transformer east of the cabin
        const tx0 = 17.05, tx1 = 17.95, tz0 = -16.2, tz1 = -15.2;
        m.bx(tx0 - 0.1, 0.085, tz0 - 0.1, tx1 + 0.1, 0.16, tz1 + 0.1, K.concD, 0, zSol);
        m.bx(tx0, 0.16, tz0, tx1, 0.88, tz1, K.tank, 0, zSol);
        m.bx(tx0 - 0.04, 0.88, tz0 - 0.04, tx1 + 0.04, 0.95, tz1 + 0.04, K.tankL, 0, zSol);
        for (let i = 0; i < 5; i++) m.bx(tx1, 0.24, tz0 + 0.12 + i * 0.2, tx1 + 0.2, 0.8, tz0 + 0.17 + i * 0.2, K.rad, 0, zSol);
        [-0.28, 0, 0.28].forEach(d => column(tx0 + 0.3, (tz0 + tz1) / 2 + d, 0.95, 0.45, 0.04, 3, 0.085, K.porc, zSol));
        m.tube([tx0 + 0.2, 1.12, (tz0 + tz1) / 2], [tx1 - 0.2, 1.12, (tz0 + tz1) / 2], 0.14, 0.14, 8, K.tankL, 0, zSol, true, true);
        m.bar([stX1, 0.12, (stZ0 + stZ1) / 2], [tx0, 0.12, (stZ0 + stZ1) / 2], 0.1, K.dark, 0, zSol);
      }
      // second, smaller inverter cabin at the east end of the field
      m.bx(19.55, 0.045, -18.5, 21.8, 0.085, -16.75, [0.58, 0.58, 0.56], 0, zSol);
      cabin(19.9, -18.1, 21.4, -17.15, 0.085, 0.95, { body: [0.88, 0.89, 0.90], doorS: 0.7, doorsDouble: true, louvW: [-17.62, 0.5, 0.5], signS: 21.0, light: K.green, door: [0.20, 0.40, 0.56] }, zSol);
      m.bx(21.55, 0.085, -17.85, 21.75, 0.5, -17.45, K.steelL, 0, zSol);
      // weather mast with a small sensor head near the gate
      m.tube([gx + 2.1, 0.06, FZ1 - 0.8], [gx + 2.1, 1.7, FZ1 - 0.8], 0.04, 0.03, 6, K.steelD, 0, zSol, false, true);
      m.bx(gx + 2.1 - 0.12, 1.2, FZ1 - 0.8 - 0.07, gx + 2.1 + 0.12, 1.34, FZ1 - 0.8 + 0.07, K.white, 0, zSol);
      m.bar([gx + 2.1 - 0.25, 1.7, FZ1 - 0.8], [gx + 2.1 + 0.25, 1.7, FZ1 - 0.8], 0.025, K.steelD, 0, zSol);
      // panel tables
      const TW = 1.8, TL = 1.2, RISE = 0.56, TD = Math.sqrt(TL * TL - RISE * RISE), YL = 0.36;
      const eDir = [0, RISE, -TD], nUp = nrm([0, TD, RISE]);
      const rnd = api.rng(4242);
      const colsX = [9.95, 11.95, 13.95, 16.65, 18.65, 20.65], rowsZ = [-19.5, -17.6, -15.7, -13.8, -11.9];
      const block = [[stX0 - 0.45, stZ0 - 0.55, 18.5, stZ1 + 0.55], [19.4, -18.65, 21.9, -16.6]];
      let tables = 0;
      rowsZ.forEach(rz => colsX.forEach(cx => {
        if (distPoly(cx, rz, poly) < 1.35) return;
        if (block.some(([a, b, c, d]) => cx + TW / 2 > a && cx - TW / 2 < c && rz + 0.6 > b && rz - 0.6 < d)) return;
        const zl = rz + TD / 2, zh = rz - TD / 2, x0 = cx - TW / 2;
        pvPanel([x0, YL, zl], [TW, 0, 0], eDir, nUp, 6, 3, zSol, (rnd() - 0.5) * 0.12);
        // legs and torque tube
        [0.32, TW - 0.32].forEach(u => {
          m.bar([x0 + u, 0.045, zl - 0.06], [x0 + u, YL - 0.05, zl - 0.06], 0.06, K.steel, 0, zSol);
          m.bar([x0 + u, 0.045, zh + 0.1], [x0 + u, YL + RISE * 0.92 - 0.06, zh + 0.1], 0.07, K.steel, 0, zSol);
        });
        m.bar([x0 + 0.1, YL + RISE * 0.5 - 0.085, rz], [x0 + TW - 0.1, YL + RISE * 0.5 - 0.085, rz], 0.05, K.steelD, 0, zSol);
        tables++;
      }));
    }
    api.claim(15.0 + dSol[0], -15.5 + dSol[1], 8.2);

    // ================================================================== 5. Battery hub (data space around (12.2, 0.8-2.5))
    const dSme = dlt('sme_hub');
    api.at('sme_hub');
    const zSme = Z['sme_hub'];
    {
      // compound pad
      m.bx(11.2, 0, 0.45, 19.3, 0.1, 4.2, [0.60, 0.61, 0.62], 0, zSme);
      m.bx(11.2, 0.1, 0.45, 19.3, 0.13, 0.55, K.conc, 0, zSme);
      const bess = (cx, cz) => {
        const L = 2.6, W = 1.15, x0 = cx - L / 2, x1 = cx + L / 2, z0 = cz - W / 2, z1 = cz + W / 2, yb = 0.13, top = yb + 0.12 + 1.1;
        m.bx(x0 + 0.1, yb, z0 + 0.1, x1 - 0.1, yb + 0.12, z1 - 0.1, K.steelDD, 0, zSme);
        m.bx(x0, yb + 0.12, z0, x1, top, z1, [0.90, 0.93, 0.96], 0, zSme);
        // corrugation ribs on both long faces
        for (let i = 0; i < 12; i++) {
          const x = x0 + 0.2 + i * (L - 0.4) / 11;
          m.bx(x - 0.025, yb + 0.2, z1, x + 0.025, top - 0.12, z1 + 0.03, [0.80, 0.85, 0.90], 0, zSme);
          m.bx(x - 0.025, yb + 0.2, z0 - 0.03, x + 0.025, top - 0.12, z0, [0.80, 0.85, 0.90], 0, zSme);
        }
        // teal band, corner castings, roof with HVAC units
        m.bx(x0 - 0.02, top - 0.22, z0 - 0.02, x1 + 0.02, top - 0.12, z1 + 0.02, K.teal, 0, zSme);
        [[x0, z0], [x1, z0], [x0, z1], [x1, z1]].forEach(([x, z]) => m.bx(x - 0.07, yb + 0.12, z - 0.07, x + 0.07, top + 0.04, z + 0.07, K.steelD, 0, zSme));
        m.bx(x0 - 0.04, top, z0 - 0.04, x1 + 0.04, top + 0.06, z1 + 0.04, K.steelL, 0, zSme);
        [-0.7, 0.45].forEach(dx => {
          m.bx(cx + dx - 0.3, top + 0.06, cz - 0.22, cx + dx + 0.3, top + 0.28, cz + 0.22, K.white, 0, zSme);
          m.cyl(cx + dx, top + 0.28, cz, 0.17, 0.17, 0.012, 10, K.dark, 0, zSme);
          m.bx(cx + dx - 0.025, top + 0.292, cz - 0.17, cx + dx + 0.025, top + 0.302, cz + 0.17, K.steelD, 0, zSme);
        });
        m.bx(cx + 1.0, top + 0.06, cz - 0.1, cx + 1.2, top + 0.18, cz + 0.1, K.steelD, 0, zSme);
        // end doors (west and east), handles, status lights
        [[x0, -1], [x1, 1]].forEach(([x, s]) => {
          const xa = s < 0 ? x - 0.04 : x, xb = s < 0 ? x : x + 0.04;
          m.bx(xa, yb + 0.2, cz - 0.46, xb, top - 0.28, cz - 0.01, [0.78, 0.84, 0.90], 0, zSme);
          m.bx(xa, yb + 0.2, cz + 0.01, xb, top - 0.28, cz + 0.46, [0.78, 0.84, 0.90], 0, zSme);
          const hx = s < 0 ? x - 0.075 : x + 0.04, hx2 = s < 0 ? x - 0.04 : x + 0.075;
          m.bx(hx, yb + 0.5, cz - 0.07, hx2, yb + 0.72, cz - 0.04, K.steelD, 0, zSme);
          m.bx(hx, yb + 0.5, cz + 0.04, hx2, yb + 0.72, cz + 0.07, K.steelD, 0, zSme);
          const lx = s < 0 ? x - 0.06 : x + 0.04, lx2 = s < 0 ? x - 0.04 : x + 0.06;
          m.bx(lx, top - 0.26, cz + 0.28, lx2, top - 0.2, cz + 0.34, K.green, 0.95, zSme);
          m.bx(lx, top - 0.26, cz + 0.36, lx2, top - 0.2, cz + 0.42, K.yellow, 0.9, zSme);
        });
        // louvre vent on the south face
        for (let i = 0; i < 4; i++) m.bx(cx - 0.45, yb + 0.55 + i * 0.07, z1 + 0.03, cx + 0.45, yb + 0.58 + i * 0.07, z1 + 0.06, K.steelD, 0, zSme);
      };
      bess(12.6, 1.3); bess(15.6, 1.3); bess(12.6, 3.0); bess(15.6, 3.0);
      // MV transformer skid and ring main unit on the east side
      m.bx(17.55, 0.13, 0.75, 18.95, 0.19, 1.95, K.concD, 0, zSme);
      m.bx(17.75, 0.19, 0.95, 18.75, 0.85, 1.75, K.tank, 0, zSme);
      m.bx(17.71, 0.85, 0.91, 18.79, 0.92, 1.79, K.tankL, 0, zSme);
      for (let i = 0; i < 5; i++) m.bx(17.75 + 0.1 + i * 0.19, 0.25, 1.75, 17.75 + 0.15 + i * 0.19, 0.8, 1.95, K.rad, 0, zSme);
      [-0.3, 0, 0.3].forEach(d => column(18.25, 1.35 + d, 0.92, 0.5, 0.04, 3, 0.085, K.porc, zSme));
      cabin(17.65, 2.55, 18.85, 3.45, 0.13, 0.95, { body: [0.80, 0.82, 0.84], doorW: 0.55, louvS: [18.25, 0.6, 0.5], light: K.green }, zSme);
      m.bar([16.95, 0.2, 1.3], [17.55, 0.2, 1.3], 0.09, K.dark, 0, zSme);
      m.bar([16.95, 0.2, 3.0], [17.65, 0.2, 3.0], 0.09, K.dark, 0, zSme);
      [[11.45, 4.0], [19.1, 4.0], [19.1, 0.7]].forEach(([x, z]) => bollard(x, z, 0.13, zSme, K.yellow));
      // fire-safety sign board on posts
      m.bx(11.35, 0.13, 4.0, 11.4, 0.95, 4.05, K.steelD, 0, zSme); m.bx(12.05, 0.13, 4.0, 12.1, 0.95, 4.05, K.steelD, 0, zSme);
      m.bx(11.3, 0.62, 3.97, 12.15, 0.98, 4.0, K.teal, 0, zSme);
      m.bx(11.45, 0.7, 3.955, 11.95, 0.9, 3.97, K.white, 0, zSme);
      m.bx(11.52, 0.74, 3.95, 11.75, 0.86, 3.955, K.green, 0.85, zSme);
    }
    api.claim(14.8 + dSme[0], 2.2 + dSme[1], 5.2);

    // ================================================================== 6. MS ring switch kiosk (data space around (4.5, 2.5))
    const dRing = dlt('ms_ring_switch');
    api.at('ms_ring_switch');
    const zRing = Z['ms_ring_switch'];
    {
      m.bx(2.4, 0, 0.1, 6.6, 0.07, 4.9, [0.34, 0.36, 0.42], 0, zRing);
      m.bx(2.4, 0.07, 0.1, 6.6, 0.1, 0.2, K.conc, 0, zRing);
      m.bx(2.4, 0.07, 4.8, 6.6, 0.1, 4.9, K.conc, 0, zRing);
      m.bx(2.4, 0.07, 0.2, 2.5, 0.1, 4.8, K.conc, 0, zRing);
      m.bx(6.5, 0.07, 0.2, 6.6, 0.1, 4.8, K.conc, 0, zRing);
      m.bx(3.45, 0.07, 1.5, 5.55, 0.105, 3.5, [0.62, 0.62, 0.60], 0, zRing);
      cabin(3.55, 1.65, 5.45, 3.35, 0.105, 1.55, { body: [0.80, 0.82, 0.84], roof: [0.32, 0.38, 0.48], pitched: 0.4, doorS: 0.9, doorsDouble: true, doorW: 0.7, louvS: [3.85, 0.36, 1.0], louvW: [3.05, 0.4, 1.0], signS: 5.12, signW: 2.95, light: K.teal }, zRing);
      // low fence on the north side and corner posts; the cable corridors stay open
      fence('x', 0.45, 2.6, 6.4, null, dRing, zRing, 0.8);
      [[2.7, 0.85], [6.3, 0.85], [2.6, 4.55], [6.4, 4.55]].forEach(([x, z]) => bollard(x, z, 0.1, zRing));
      // cable route markers
      [[3.0, 1.4], [3.55, 4.1], [4.5, 4.35], [5.9, 2.4], [3.15, 2.2]].forEach(([x, z]) => { m.bx(x - 0.04, 0.1, z - 0.04, x + 0.04, 0.4, z + 0.04, K.red, 0, zRing); m.bx(x - 0.05, 0.4, z - 0.05, x + 0.05, 0.45, z + 0.05, K.white, 0, zRing); });
      // small LV box beside the kiosk
      m.bx(5.65, 0.1, 3.0, 5.95, 0.7, 3.3, K.steelL, 0, zRing);
      m.bx(5.62, 0.7, 2.97, 5.98, 0.76, 3.33, K.steelD, 0, zRing);
    }
    api.claim(4.5 + dRing[0], 2.5 + dRing[1], 3.0);

    // ================================================================== 7. EV plaza (data space around (-13.5, 16.5))
    const dEv = dlt('ev_plaza');
    api.at('ev_plaza');
    const zEv = Z['ev_plaza'];
    {
      const X0 = -18.7, X1 = -8.3, Z0 = 13.8, Z1 = 19.0, yTop = 0.1;
      m.bx(X0, 0, Z0, X1, 0.1, Z1, [0.27, 0.30, 0.37], 0, zEv);
      [[X0, Z0, X1, Z0 + 0.16], [X0, Z1 - 0.16, X1, Z1], [X0, Z0 + 0.16, X0 + 0.16, Z1 - 0.16], [X1 - 0.16, Z0 + 0.16, X1, Z1 - 0.16]].forEach(([a, b, c, d]) => m.bx(a, 0.1, b, c, 0.14, d, K.conc, 0, zEv));
      // bay lines (cars are drawn by the vehicles module in these bays)
      for (let k = 0; k < 5; k++) { const x = -17.125 + k * 1.85; strip(x - 0.03, 15.3, x + 0.03, 17.55, 0.122, [0.90, 0.90, 0.86], 0, zEv); }
      strip(-17.125, 17.5, -9.275, 17.56, 0.122, [0.90, 0.90, 0.86], 0, zEv);
      // charging canopy: three columns on the north edge, a cantilevered PV roof and a glowing front edge
      const cxs = [-17.55, -13.5, -9.45], cz0 = 14.25;
      const yBack = 2.5, yFront = 2.2, zb = 13.85, zf = 17.85, xa = -18.2, xb = -8.8;
      const roofY = z => yBack + (yFront - yBack) * (z - zb) / (zf - zb);
      cxs.forEach(x => {
        m.bx(x - 0.3, 0.1, cz0 - 0.3, x + 0.3, 0.2, cz0 + 0.3, K.concD, 0, zEv);
        m.tube([x, 0.2, cz0], [x, roofY(cz0) - 0.12, cz0], 0.17, 0.13, 8, K.steelL, 0, zEv, false, false);
        m.tube([x, 0.5, cz0], [x, 0.58, cz0], 0.185, 0.185, 8, K.teal, 0, zEv, false, true);
        m.bar([x, roofY(cz0) - 0.1, cz0], [x, roofY(zf - 0.4) - 0.12, zf - 0.4], 0.09, K.steelL, 0, zEv);
      });
      const nUp = nrm([0, zf - zb, -(yFront - yBack)]);
      const rt = (x, z, off) => [x, roofY(z) + off, z];
      // roof slab as an inclined box
      m.obox([xa, roofY(zb) - 0.14, zb], [xb - xa, 0, 0], [0, 0.14, 0], [0, yFront - yBack, zf - zb], K.steelL, 0, zEv);
      // white fascia and light strip along the front
      m.bx(xa, yFront - 0.2, zf, xb, yFront + 0.02, zf + 0.06, K.white, 0, zEv);
      m.bx(xa + 0.05, yFront - 0.17, zf + 0.06, xb - 0.05, yFront - 0.09, zf + 0.1, K.teal, 0.95, zEv);
      // PV on the roof: six modules in a row
      const modW = (xb - xa - 0.5) / 6;
      for (let i = 0; i < 6; i++) {
        const x0 = xa + 0.25 + i * modW;
        const o = [x0 + 0.03, roofY(zb + 0.25) + 0.04, zb + 0.25];
        pvPanel(o, [modW - 0.06, 0, 0], [0, yFront - yBack + 0, zf - zb - 0.55].map((v, k) => k === 1 ? roofY(zf - 0.3) - roofY(zb + 0.25) : v), [0, 1, 0], 4, 4, zEv, (i % 2) * 0.05 - 0.02, 0.04);
      }
      // ceiling lights, one per bay
      for (let i = 0; i < 4; i++) { const x = -16.2 + i * 1.85; m.bx(x - 0.22, roofY(16.1) - 0.2, 16.0, x + 0.22, roofY(16.1) - 0.17, 16.2, [1.0, 0.96, 0.84], 0.85, zEv); }
      // chargers: pedestal, dark screen, status strip, holster and hanging cable
      for (let i = 0; i < 4; i++) {
        const ex = -16.2 + i * 1.85, z0 = 14.78, z1 = 15.12;
        m.bx(ex - 0.26, 0.1, z0 - 0.06, ex + 0.26, 0.16, z1 + 0.06, K.concD, 0, zEv);
        m.bx(ex - 0.2, 0.16, z0, ex + 0.2, 1.1, z1, K.white, 0, zEv);
        m.bx(ex - 0.2, 1.1, z0 - 0.02, ex + 0.2, 1.16, z1 + 0.02, K.teal, 0, zEv);
        m.bx(ex - 0.145, 0.62, z1, ex + 0.145, 0.95, z1 + 0.03, K.dark, 0, zEv);
        m.bx(ex - 0.115, 0.67, z1 + 0.03, ex + 0.115, 0.9, z1 + 0.045, [0.30, 0.78, 0.95], 0.7, zEv);
        m.bx(ex - 0.12, 1.0, z1, ex + 0.12, 1.04, z1 + 0.03, K.green, 0.9, zEv);
        m.bx(ex + 0.2, 0.52, z0 + 0.06, ex + 0.3, 0.82, z1 - 0.06, K.dark, 0, zEv);
        const cab = [[ex + 0.3, 0.7, 14.95], [ex + 0.42, 0.55, 15.0], [ex + 0.46, 0.32, 15.1], [ex + 0.4, 0.14, 15.22]];
        for (let k = 0; k < cab.length - 1; k++) m.bar(cab[k], cab[k + 1], 0.035, K.dark, 0, zEv);
      }
      // signage totem at the highway corner, lightning bolt on both visible faces
      {
        const tx = -8.85, tz = 18.35;
        m.bx(tx - 0.3, 0.1, tz - 0.3, tx + 0.3, 0.2, tz + 0.3, K.concD, 0, zEv);
        m.bx(tx - 0.11, 0.2, tz - 0.11, tx + 0.11, 2.1, tz + 0.11, K.steelL, 0, zEv);
        m.bx(tx - 0.45, 2.1, tz - 0.17, tx + 0.45, 3.0, tz + 0.17, K.tealD, 0, zEv);
        m.bx(tx - 0.5, 3.0, tz - 0.2, tx + 0.5, 3.06, tz + 0.2, K.steelL, 0, zEv);
        m.bx(tx - 0.37, 2.2, tz + 0.17, tx + 0.37, 2.9, tz + 0.185, K.white, 0, zEv);
        const Y = [1.0, 0.82, 0.18];
        // south face: bolt as three bars
        const zS = tz + 0.2;
        m.bar([tx + 0.12, 2.85, zS], [tx - 0.1, 2.55, zS], 0.07, Y, 0.85, zEv);
        m.bar([tx - 0.1, 2.55, zS], [tx + 0.1, 2.5, zS], 0.07, Y, 0.85, zEv);
        m.bar([tx + 0.1, 2.5, zS], [tx - 0.08, 2.22, zS], 0.07, Y, 0.85, zEv);
        // west face: the same bolt
        m.bx(tx - 0.45 - 0.015, 2.2, tz - 0.12 - 0.28, tx - 0.45, 2.9, tz + 0.28 + 0.12, K.white, 0, zEv);
        const xW = tx - 0.48;
        m.bar([xW, 2.85, tz - 0.12], [xW, 2.55, tz + 0.1], 0.07, Y, 0.85, zEv);
        m.bar([xW, 2.55, tz + 0.1], [xW, 2.5, tz - 0.1], 0.07, Y, 0.85, zEv);
        m.bar([xW, 2.5, tz - 0.1], [xW, 2.22, tz + 0.08], 0.07, Y, 0.85, zEv);
      }
      [[-18.4, 18.7], [-8.6, 14.2], [-18.4, 14.2]].forEach(([x, z]) => bollard(x, z, 0.1, zEv, K.yellow));
    }
    api.claim(-13.5 + dEv[0], 16.4 + dEv[1], 6.0);

    // ================================================================== 8. Neighbourhood E-ruimte (data space around (4.5, 12.6))
    // The north road runs through x = 4.5 and the terraces start at z = 11.6, so the kiosk stands beside the street head.
    // Light sage walls and a blue-grey roof keep it readable against the grass and the red terrace roofs.
    const dHome = dlt('neighborhood');
    api.at('neighborhood');
    const zHome = Z['neighborhood'];
    {
      const kx = 7.5, kz = 10.0;
      const padC = [0.64, 0.64, 0.62];
      m.bx(kx - 1.2, 0, kz - 0.95, kx + 1.2, 0.06, kz + 1.0, padC, 0, zHome);
      [[kx - 1.2, kz - 0.95, kx + 1.2, kz - 0.87], [kx - 1.2, kz + 0.92, kx + 1.2, kz + 1.0], [kx - 1.2, kz - 0.87, kx - 1.12, kz + 0.92], [kx + 1.12, kz - 0.87, kx + 1.2, kz + 0.92]]
        .forEach(([a, b, c, d]) => m.bx(a, 0.06, b, c, 0.085, d, K.conc, 0, zHome));
      const sage = [0.74, 0.82, 0.74], slate = [0.30, 0.42, 0.52];
      cabin(kx - 0.85, kz - 0.62, kx + 0.85, kz + 0.62, 0.085, 1.4, { body: sage, roof: slate, pitched: 0.46, band: K.tealD, doorW: 0.6, doorS: 0.8, doorsDouble: true, louvS: [kx + 0.55, 0.24, 0.78], louvW: [kz + 0.44, 0.26, 0.9], signS: kx + 0.77, signW: kz - 0.46, light: K.teal, door: [0.20, 0.36, 0.44], plinth: K.concD }, zHome);
      // roof lantern on the ridge
      const ry = 0.085 + 1.4 + 0.02 + 0.46;
      m.bx(kx - 0.26, ry - 0.02, kz - 0.09, kx + 0.26, ry + 0.12, kz + 0.09, [0.62, 0.70, 0.76], 0, zHome);
      m.bx(kx - 0.3, ry + 0.12, kz - 0.12, kx + 0.3, ry + 0.17, kz + 0.12, K.steelL, 0, zHome);
      // LV distribution cabinets in front of the south wall where the feeders surface
      [[kx - 1.1, kx - 0.82], [kx - 0.78, kx - 0.5]].forEach(([xa, xb]) => {
        m.bx(xa, 0.085, kz + 0.72, xb, 0.74, kz + 0.9, K.steelL, 0, zHome);
        m.bx(xa - 0.02, 0.74, kz + 0.7, xb + 0.02, 0.8, kz + 0.92, K.steelD, 0, zHome);
        m.bx(xa + 0.04, 0.16, kz + 0.9, xb - 0.04, 0.64, kz + 0.915, K.tealD, 0, zHome);
      });
      m.bx(kx - 1.0, 0.5, kz + 0.915, kx - 0.92, 0.56, kz + 0.93, K.yellow, 0, zHome);
      bollard(kx + 1.0, kz + 0.82, 0.085, zHome);
      // short cable run towards the street
      m.bar([kx - 0.85, 0.12, kz + 0.15], [kx - 1.45, 0.12, kz + 0.15], 0.08, K.dark, 0, zHome);
    }
    api.claim(7.5 + dHome[0], 10.0 + dHome[1], 1.9);
    api.reset();

    // ================================================================== 9. Small MS/LS kiosks beside the polder and farm lanes (absolute coordinates)
    {
      // Candidate spots in open ground; each is used only if it clears roads, canals, links and earlier claims.
      const spots = [[38.5, -10.2], [37.5, 26.0], [-38.0, -4.5], [-37.0, 26.0], [-46.0, 26.0], [34.0, -40.0], [-3.0, -38.0], [56.0, 26.0], [44.0, 14.0], [-56.0, 12.0]];
      let placed = 0;
      spots.forEach(([x, z], i) => {
        if (placed >= 5 || !api.clear(x, z, 1.1)) return;
        const green = i % 2 === 0;
        cabin(x - 0.45, z - 0.35, x + 0.45, z + 0.35, 0, 0.85, { body: green ? [0.46, 0.62, 0.50] : [0.80, 0.82, 0.84], roof: [0.32, 0.38, 0.42], pitched: green ? 0.22 : 0, band: K.teal, doorS: 0.42, louvW: [z, 0.3, 0.5], plinth: [0.55, 0.56, 0.56] }, -1);
        api.claim(x, z, 1.1);
        placed++;
      });
    }
  };
"""
