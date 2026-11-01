"""3D congestion page asset module: vehicles. Injected as its own <script> before the engine; a failure here only
blanks this asset family (the engine calls it inside try/catch)."""

ASSETS_VEHICLES_JS = r"""
  window.G3DAssets = window.G3DAssets || {};
  // Vehicles: the animated highway car (api.car, local space) and every parked or standing vehicle in the scene.
  // Contract: see the header of html_3d_webgl_engine.py (buildStaticDioramaMeshes). Zone content is written in the
  // zone's original data coordinates after api.at(zoneId); scenery uses absolute coordinates on the spread map.
  // Every vehicle is built in its own frame (x along its length with the front at +x, y up, +z on its right-hand
  // side) and placed with frame(builder, x, y, z, heading, zoneIdx). Heading 0 faces +x, PI/2 faces +z.
  // The depth buffer is 16 bit, so decals and panels stand DK (0.022) off the surface they sit on and stacked decals
  // use whole multiples of it: nothing coplanar, nothing that can flicker at the far zoom levels.
  window.G3DAssets.vehicles = function (api) {
    'use strict';
    const { main, car, Z } = api;
    const ev = Z['ev_plaza'], smeZ = Z['sme_hub'];
    const PI = Math.PI, TAU = Math.PI * 2;
    const DK = 0.022;
    const rnd = api.rng(20261112);
    const pick = a => a[Math.floor(rnd() * a.length) % a.length];
    const shade = (c, f) => [Math.min(1, c[0] * f), Math.min(1, c[1] * f), Math.min(1, c[2] * f)];

    const K = {
      glass: [0.17, 0.27, 0.38], glassLt: [0.30, 0.45, 0.58], tyre: [0.11, 0.12, 0.15], hub: [0.70, 0.73, 0.78],
      trim: [0.17, 0.18, 0.22], arch: [0.09, 0.10, 0.12], steel: [0.56, 0.60, 0.67], chassis: [0.20, 0.22, 0.26],
      lampW: [1.0, 0.93, 0.76], lampR: [1.0, 0.17, 0.14], plateY: [0.98, 0.80, 0.16], plateW: [0.90, 0.91, 0.93],
      amber: [1.0, 0.70, 0.20], white: [0.90, 0.91, 0.93], teal: [0.18, 0.85, 0.96], evTeal: [0.14, 0.62, 0.70]
    };
    const BODY = {
      teal: [0.16, 0.60, 0.62], coral: [0.94, 0.43, 0.35], mustard: [0.96, 0.76, 0.24], sky: [0.38, 0.64, 0.92],
      graphite: [0.30, 0.33, 0.39], pearl: [0.90, 0.91, 0.93], forest: [0.20, 0.50, 0.36], plum: [0.56, 0.34, 0.58],
      orange: [0.97, 0.60, 0.24], navy: [0.21, 0.31, 0.56], red: [0.84, 0.24, 0.26], mint: [0.50, 0.82, 0.70],
      silver: [0.72, 0.75, 0.80], azure: [0.20, 0.52, 0.86], sand: [0.84, 0.76, 0.58]
    };

    // ---- frame and primitive helpers --------------------------------------------------------------------------
    const frame = (b, x, y, z, rot, zi) => {
      const c = Math.cos(rot), s = Math.sin(rot);
      const P = (lx, ly, lz) => [x + lx * c - lz * s, y + ly, z + lx * s + lz * c];
      const t = { b, P, x, y, z, rot, zi };
      t.box = (lx, ly, lz, sx, sy, sz, col, em) => { const p = P(lx, ly, lz); b.addBox(p[0], p[1], p[2], sx, sy, sz, col, em || 0, zi, rot); };
      t.tri = (a, d, e, col, em) => b.pushTri(P(a[0], a[1], a[2]), P(d[0], d[1], d[2]), P(e[0], e[1], e[2]), col, em || 0, zi);
      t.quad = (a, d, e, f, col, em) => b.pushQuad(P(a[0], a[1], a[2]), P(d[0], d[1], d[2]), P(e[0], e[1], e[2]), P(f[0], f[1], f[2]), col, em || 0, zi);
      return t;
    };
    // Flat panels facing +x/-x (faceX) or +z/-z (faceZ); dir is the way the panel faces.
    const faceX = (t, x, y0, y1, z0, z1, dir, col, em) => dir > 0
      ? t.quad([x, y0, z0], [x, y1, z0], [x, y1, z1], [x, y0, z1], col, em)
      : t.quad([x, y0, z0], [x, y0, z1], [x, y1, z1], [x, y1, z0], col, em);
    const faceZ = (t, z, x0, x1, y0, y1, dir, col, em) => dir > 0
      ? t.quad([x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z], col, em)
      : t.quad([x0, y0, z], [x0, y1, z], [x1, y1, z], [x1, y0, z], col, em);
    // Slanted bar between two points (square section): cables, frame tubes, rails.
    const bar = (t, p, q, th, col, em) => {
      const d = [q[0] - p[0], q[1] - p[1], q[2] - p[2]];
      const L = Math.hypot(d[0], d[1], d[2]) || 1;
      const u = [d[0] / L, d[1] / L, d[2] / L];
      let a = [0, 1, 0];
      if (Math.abs(u[1]) > 0.92) a = [1, 0, 0];
      let n1 = [u[1] * a[2] - u[2] * a[1], u[2] * a[0] - u[0] * a[2], u[0] * a[1] - u[1] * a[0]];
      const l1 = Math.hypot(n1[0], n1[1], n1[2]) || 1; n1 = [n1[0] / l1 * th / 2, n1[1] / l1 * th / 2, n1[2] / l1 * th / 2];
      const n2 = [(u[1] * n1[2] - u[2] * n1[1]), (u[2] * n1[0] - u[0] * n1[2]), (u[0] * n1[1] - u[1] * n1[0])];
      const c = (s, e, k) => [(k ? q : p)[0] + n1[0] * s + n2[0] * e, (k ? q : p)[1] + n1[1] * s + n2[1] * e, (k ? q : p)[2] + n1[2] * s + n2[2] * e];
      const sg = [[1, 1], [-1, 1], [-1, -1], [1, -1]];
      for (let i = 0; i < 4; i++) {
        const A = sg[i], B = sg[(i + 1) % 4];
        t.quad(c(A[0], A[1], 0), c(B[0], B[1], 0), c(B[0], B[1], 1), c(A[0], A[1], 1), col, em);
      }
    };
    // Flat disc (fan) facing +z (dir > 0) or -z; a0 turns the polygon.
    const discZ = (t, lx, ly, z, r, segs, col, dir, a0) => {
      a0 = a0 || 0;
      for (let i = 0; i < segs; i++) {
        const a = a0 + (i / segs) * TAU, b = a0 + ((i + 1) / segs) * TAU;
        const p = [lx + Math.cos(a) * r, ly + Math.sin(a) * r, z], q = [lx + Math.cos(b) * r, ly + Math.sin(b) * r, z];
        if (dir > 0) t.tri([lx, ly, z], p, q, col); else t.tri([lx, ly, z], q, p, col);
      }
    };
    // Cylinder along z (bales, tanks): the polygon is turned half a step and widened so its flat sits exactly on y = ly - r
    // (a wheel then rests on a flat, not on a corner); o.lug alternates the radius for a tread, capHi/capLo close the ends.
    const cylZ = (t, lx, ly, lz, r, w, segs, col, o) => {
      o = o || {};
      const z0 = lz - w / 2, z1 = lz + w / 2, R = r / Math.cos(PI / segs), a0 = PI / segs;
      const pt = (i, z) => { const a = a0 + (i / segs) * TAU, rr = (o.lug && (i & 1)) ? R - o.lug : R; return [lx + Math.cos(a) * rr, ly + Math.sin(a) * rr, z]; };
      for (let i = 0; i < segs; i++) t.quad(pt(i, z0), pt(i + 1, z0), pt(i + 1, z1), pt(i, z1), col);
      const cap = (z, dir, c) => {
        for (let i = 0; i < segs; i++) {
          if (dir > 0) t.tri([lx, ly, z], pt(i, z), pt(i + 1, z), c); else t.tri([lx, ly, z], pt(i + 1, z), pt(i, z), c);
        }
      };
      if (o.capHi) cap(z1, 1, o.capHi);
      if (o.capLo) cap(z0, -1, o.capLo);
    };
    // Wheel on the +z (side = 1) or -z (side = -1) flank of a body whose wall sits at |z| = zw. The tread is a short
    // cylinder, the sidewall a dark ring with the hub disc in its hole (ring and disc never overlap, so they share a
    // plane), a small cap sits on the hub, and a dark half-disc DK off the wall fakes the wheel arch behind the tyre.
    const wheel = (t, lx, ly, zw, side, r, w, segs, o) => {
      o = o || {};
      const zOut = side * (zw + (o.out === undefined ? 0.045 : o.out)), zIn = zOut - side * w;
      const za = Math.min(zOut, zIn), zb = Math.max(zOut, zIn);
      const tyre = o.tyre || K.tyre, hubC = shade(o.hub || K.hub, 0.86), sidewall = shade(tyre, 1.8);
      const R = r / Math.cos(PI / segs), a0 = PI / segs, ri = R * 0.55;
      const rad = i => (o.lug && (i & 1)) ? R - o.lug : R;
      const P = (i, rr, z) => { const a = a0 + (i / segs) * TAU; return [lx + Math.cos(a) * rr, ly + Math.sin(a) * rr, z]; };
      for (let i = 0; i < segs; i++) {
        t.quad(P(i, rad(i), za), P(i + 1, rad(i + 1), za), P(i + 1, rad(i + 1), zb), P(i, rad(i), zb), tyre);
        const o0 = P(i, rad(i), zOut), o1 = P(i + 1, rad(i + 1), zOut), n0 = P(i, ri, zOut), n1 = P(i + 1, ri, zOut);
        if (side > 0) t.quad(o0, o1, n1, n0, sidewall); else t.quad(o1, o0, n0, n1, sidewall);
      }
      discZ(t, lx, ly, zOut, ri, segs, hubC, side, a0);
      discZ(t, lx, ly, zOut + side * DK, R * 0.22, Math.max(4, segs >> 1), shade(hubC, 0.5), side, 0);
      if (o.arch !== false) {
        const za2 = side * (zw + DK), ra = R + (o.archR || 0.03), n = Math.max(4, segs >> 1);
        for (let i = 0; i < n; i++) {
          const a = (i / n) * PI, b = ((i + 1) / n) * PI;
          const p = [lx + Math.cos(a) * ra, ly + Math.sin(a) * ra, za2], q = [lx + Math.cos(b) * ra, ly + Math.sin(b) * ra, za2];
          if (side > 0) t.tri([lx, ly, za2], p, q, K.arch); else t.tri([lx, ly, za2], q, p, K.arch);
        }
      }
    };

    // Lofted hull: stations (ascending x) each carry a ring of [z, y] points that runs up the +z side, over the top
    // and down the -z side (the underside stays open). colour(seg, edge) picks every quad's colour; em is a number or (seg, edge) => emissive.
    const sym = half => {
      const m = [];
      for (let i = half.length - 1; i >= 0; i--) if (half[i][0] > 1e-5) m.push([-half[i][0], half[i][1]]);
      return half.concat(m);
    };
    const loft = (t, st, colour, capCol, em) => {
      for (let i = 0; i + 1 < st.length; i++) {
        const A = st[i], B = st[i + 1], n = Math.min(A.ring.length, B.ring.length);
        for (let j = 0; j + 1 < n; j++) {
          t.quad([A.x, A.ring[j][1], A.ring[j][0]], [B.x, B.ring[j][1], B.ring[j][0]],
            [B.x, B.ring[j + 1][1], B.ring[j + 1][0]], [A.x, A.ring[j + 1][1], A.ring[j + 1][0]], colour(i, j), typeof em === 'function' ? em(i, j) : (em || 0));
        }
      }
      const cap = (S, dir) => {
        const r = S.ring; let cy = 0, cz = 0;
        r.forEach(p => { cz += p[0]; cy += p[1]; });
        cz /= r.length; cy /= r.length;
        for (let j = 0; j < r.length; j++) {
          const p = r[j], q = r[(j + 1) % r.length];
          if (dir < 0) t.tri([S.x, cy, cz], [S.x, p[1], p[0]], [S.x, q[1], q[0]], capCol);
          else t.tri([S.x, cy, cz], [S.x, q[1], q[0]], [S.x, p[1], p[0]], capCol);
        }
      };
      cap(st[0], -1); cap(st[st.length - 1], 1);
    };

    // ---- cars ---------------------------------------------------------------------------------------------------
    // body: [x, halfWidth, yBottom, yTop] rear to front; glass: [x, yBase, hwBase, yRoof, hwRoof].
    const CT = {
      hatch: { hw: 0.37, wr: 0.16, wx: [0.47, -0.46], sill: 0.12, pillar: -0.17, seams: [0.30, -0.17, -0.55], handles: [0.0, -0.36], mirror: 0.29, lampY: 0.255, lampZ: 0.205, rearY: 0.30,
        body: [[-0.75, 0.31, 0.16, 0.39], [-0.68, 0.365, 0.12, 0.43], [0.38, 0.37, 0.12, 0.43], [0.66, 0.36, 0.12, 0.38], [0.75, 0.29, 0.17, 0.31]],
        glass: [[-0.66, 0.43, 0.32, 0.45, 0.31], [-0.50, 0.43, 0.32, 0.67, 0.255], [0.12, 0.43, 0.32, 0.67, 0.255], [0.36, 0.43, 0.32, 0.45, 0.31]] },
      compact: { hw: 0.345, wr: 0.15, wx: [0.42, -0.41], sill: 0.12, pillar: -0.12, seams: [0.26, -0.12, -0.50], handles: [0.0, -0.30], mirror: 0.26, lampY: 0.25, lampZ: 0.19, rearY: 0.29,
        body: [[-0.67, 0.29, 0.16, 0.40], [-0.61, 0.34, 0.12, 0.42], [0.34, 0.345, 0.12, 0.42], [0.58, 0.335, 0.12, 0.38], [0.67, 0.27, 0.17, 0.32]],
        glass: [[-0.58, 0.42, 0.295, 0.44, 0.285], [-0.46, 0.42, 0.295, 0.72, 0.24], [0.10, 0.42, 0.295, 0.72, 0.24], [0.32, 0.42, 0.295, 0.44, 0.285]] },
      suv: { hw: 0.40, wr: 0.20, wx: [0.56, -0.55], sill: 0.17, pillar: -0.18, seams: [0.36, -0.18, -0.68], handles: [-0.02, -0.42], mirror: 0.30, lampY: 0.33, lampZ: 0.23, rearY: 0.38, rails: [-0.55, 0.10, 0.865],
        body: [[-0.87, 0.34, 0.21, 0.50], [-0.80, 0.395, 0.17, 0.54], [0.44, 0.40, 0.17, 0.54], [0.74, 0.39, 0.17, 0.50], [0.87, 0.33, 0.21, 0.40]],
        glass: [[-0.80, 0.54, 0.35, 0.57, 0.34], [-0.66, 0.54, 0.35, 0.84, 0.285], [0.16, 0.54, 0.35, 0.84, 0.285], [0.44, 0.54, 0.35, 0.57, 0.34]] },
      // Symmetric compact EV for the animated highway car: it drives both ways with one mesh, so both ends match.
      ev: { hw: 0.385, wr: 0.165, wx: [0.50, -0.50], sill: 0.12, pillar: 0, seams: [0.30, 0.0, -0.30], handles: [0.12, -0.12], lampY: 0.285, lampZ: 0.225, rearY: 0.285,
        body: [[-0.775, 0.30, 0.16, 0.36], [-0.70, 0.37, 0.12, 0.40], [-0.42, 0.385, 0.12, 0.44], [0.42, 0.385, 0.12, 0.44], [0.70, 0.37, 0.12, 0.40], [0.775, 0.30, 0.16, 0.36]],
        glass: [[-0.36, 0.44, 0.335, 0.455, 0.32], [-0.17, 0.44, 0.335, 0.70, 0.265], [0.17, 0.44, 0.335, 0.70, 0.265], [0.36, 0.44, 0.335, 0.455, 0.32]] }
    };
    // o: { col, roof, sillCol, lamps (emissive lamp bars at both ends), mirrors, wsegs }
    const buildCar = (t, ty, o) => {
      const col = o.col, roof = o.roof || col, sill = ty.sill, sillCol = o.sillCol || K.trim;
      const bodySt = ty.body.map(([x, hw, yb, yt]) => ({
        x, ring: sym([[hw - 0.04, yb], [hw, yb + 0.05], [hw, yb + sill], [hw, Math.max(yb + sill + 0.02, yt - 0.05)], [hw - 0.05, yt], [0, yt]])
      }));
      const bodyCol = (i, j) => (j === 0 || j === 9) ? K.trim : ((j === 1 || j === 8) ? sillCol : col);
      loft(t, bodySt, bodyCol, col);
      const gl = ty.glass.map(([x, yB, hwB, yR, hwR]) => ({ x, ring: [[hwB, yB], [hwR, yR], [-hwR, yR], [-hwB, yB]] }));
      const last = gl.length - 2;
      const glassCol = (i, j) => {
        const end = (i === 0 || i === last);
        if (j === 1) return end ? K.glass : roof;
        return end ? col : K.glass;
      };
      loft(t, gl, glassCol, K.glass);
      // B-pillar strips on both flanks.
      if (ty.pillar !== 0) {
        const g1 = ty.glass[1];
        const x0 = ty.pillar - 0.022, x1 = ty.pillar + 0.022, yB = g1[1], yR = g1[3] - 0.005, zB = g1[2] + 0.026, zR = g1[4] + 0.026;
        t.quad([x0, yB, zB], [x1, yB, zB], [x1, yR, zR], [x0, yR, zR], col);
        t.quad([x1, yB, -zB], [x0, yB, -zB], [x0, yR, -zR], [x1, yR, -zR], col);
      }
      // Door seams and handles on both flanks (seams DK off the wall, above the wheel arches; handles one DK higher, they may overlap an arch).
      {
        const yb0 = ty.body[2][2] + ty.sill + 0.03, yb1 = ty.body[2][3] - 0.075, hz = ty.hw + DK, seamCol = shade(col, 0.58);
        const ra = ty.wr / Math.cos(PI / 8) + 0.03;
        ty.seams.forEach(x => {
          let lo = yb0;
          ty.wx.forEach(wx => { const dx = x - wx; if (Math.abs(dx) < ra + 0.01) lo = Math.max(lo, ty.wr + Math.sqrt(Math.max(0, ra * ra - dx * dx)) + 0.02); });
          if (lo < yb1 - 0.03) [1, -1].forEach(s => faceZ(t, s * hz, x - 0.006, x + 0.006, lo, yb1, s, seamCol));
        });
        ty.handles.forEach(x => [1, -1].forEach(s => faceZ(t, s * (hz + DK), x - 0.04, x + 0.04, yb1 - 0.045, yb1 - 0.025, s, K.hub)));
      }
      const nw = o.wsegs || 8, hw = ty.hw, w = ty.wr * 0.92;
      [1, -1].forEach(s => ty.wx.forEach(wx => wheel(t, wx, ty.wr, hw, s, ty.wr, w, nw, {})));
      // Nose and tail: lamps, plate, dark intake strip.
      const nf = ty.body[ty.body.length - 1], nr = ty.body[0];
      const xf = nf[0], xr = nr[0];
      if (o.lamps) {
        // the animated car drives either way with one mesh, so both ends carry the same light bar: white over a red blade
        [[xf, 1], [xr, -1]].forEach(([x, e]) => {
          t.box(x + e * 0.006, ty.lampY, 0, 0.034, 0.045, 0.40, K.lampW, 1.0);
          t.box(x + e * 0.006, ty.rearY - 0.075, 0, 0.03, 0.028, 0.26, K.lampR, 0.9);
        });
      } else {
        [1, -1].forEach(s => {
          t.box(xf, ty.lampY, s * ty.lampZ, 0.04, 0.055, 0.12, [0.92, 0.90, 0.80], 0);
          t.box(xr, ty.rearY, s * ty.lampZ, 0.04, 0.06, 0.12, K.lampR, 0.12);
        });
        faceX(t, xf + DK, nf[2] + 0.02, nf[2] + 0.075, -0.12, 0.12, 1, K.trim);
        faceX(t, xr - DK, nr[2] + 0.015, nr[2] + 0.06, -0.12, 0.12, -1, K.trim);
        faceX(t, xf + DK, nf[2] + 0.085, nf[2] + 0.14, -0.10, 0.10, 1, K.plateW);
        faceX(t, xr - DK, nr[2] + 0.07, nr[2] + 0.125, -0.10, 0.10, -1, K.plateY);
      }
      if (o.mirrors !== false && ty.mirror) {
        const gy = ty.glass[1][1], gw = ty.glass[1][2];
        [1, -1].forEach(s => t.box(ty.mirror, gy + 0.03, s * (gw + 0.055), 0.07, 0.05, 0.07, o.mirrorCol || col));
      }
      if (ty.rails) [1, -1].forEach(s => t.box((ty.rails[0] + ty.rails[1]) / 2, ty.rails[2] + 0.015, s * 0.25, ty.rails[1] - ty.rails[0], 0.03, 0.035, K.trim));
    };

    const child = (t, lx, ly, lz, dr) => { const p = t.P(lx, ly, lz); return frame(t.b, p[0], p[1], p[2], t.rot + (dr || 0), t.zi); };
    const cylY = (t, lx, y0, lz, r, h, segs, col, em) => {
      for (let i = 0; i < segs; i++) {
        const a = (i / segs) * TAU, b = ((i + 1) / segs) * TAU;
        const c0 = Math.cos(a) * r, s0 = Math.sin(a) * r, c1 = Math.cos(b) * r, s1 = Math.sin(b) * r;
        t.quad([lx + c1, y0, lz + s1], [lx + c0, y0, lz + s0], [lx + c0, y0 + h, lz + s0], [lx + c1, y0 + h, lz + s1], col, em);
        t.tri([lx, y0 + h, lz], [lx + c1, y0 + h, lz + s1], [lx + c0, y0 + h, lz + s0], col, em);
      }
    };
    // Rectangle on both flanks of a vehicle: pts are four [x, y] corners (counter-clockwise seen from +z), z = +/-zf.
    const sidePanel = (t, zf, pts, col, em, only) => {
      const f = (z, flip) => {
        const a = flip ? pts.slice().reverse() : pts;
        t.quad([a[0][0], a[0][1], z], [a[1][0], a[1][1], z], [a[2][0], a[2][1], z], [a[3][0], a[3][1], z], col, em);
      };
      if (only !== -1) f(zf, false);
      if (only !== 1) f(-zf, true);
    };
    const rect = (x0, x1, y0, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];

    // ---- delivery van ----------------------------------------------------------------------------------------
    // o: { col, accent, rack, lamps }. Decals: layer 1 sits DK off the wall, the logo on the white panel one DK higher.
    const buildVan = (t, o) => {
      const col = o.col, acc = o.accent, zf = 0.41, L1 = zf + DK, L2 = zf + 2 * DK;
      const st = [[-0.95, 0.395, 0.16, 0.92], [-0.88, 0.41, 0.13, 0.96], [0.20, 0.41, 0.13, 0.96], [0.58, 0.41, 0.13, 0.56], [0.86, 0.39, 0.13, 0.48], [0.96, 0.33, 0.18, 0.38]]
        .map(([x, hw, yb, yt]) => ({ x, ring: sym([[hw - 0.04, yb], [hw, yb + 0.05], [hw, yb + 0.12], [hw, yt - 0.05], [hw - 0.05, yt], [0, yt]]) }));
      loft(t, st, (i, j) => {
        if (j === 0 || j === 1 || j === 8 || j === 9) return K.trim;
        if (i === 2 && (j === 4 || j === 5)) return K.glass;
        return col;
      }, col);
      sidePanel(t, L1, [[-0.04, 0.62], [0.42, 0.62], [0.20, 0.87], [-0.04, 0.87]], K.glass);
      sidePanel(t, L1, rect(-0.86, -0.08, 0.42, 0.56), acc);
      sidePanel(t, L1, rect(-0.62, -0.30, 0.64, 0.86), K.white);
      sidePanel(t, L2, rect(-0.56, -0.36, 0.69, 0.81), acc);
      sidePanel(t, L1, rect(-0.066, -0.054, 0.17, 0.90), shade(col, 0.55));
      sidePanel(t, L1, rect(0.454, 0.466, 0.40, 0.90), shade(col, 0.55));
      // tail doors: seam, two windows, plate above the bumper
      const xr = -0.95 - DK;
      faceX(t, xr, 0.33, 0.90, -0.007, 0.007, -1, shade(col, 0.55));
      faceX(t, xr, 0.58, 0.84, 0.05, 0.34, -1, K.glass);
      faceX(t, xr, 0.58, 0.84, -0.34, -0.05, -1, K.glass);
      faceX(t, xr, 0.25, 0.31, -0.10, 0.10, -1, K.plateY);
      // grille and plate
      faceX(t, 0.96 + DK, 0.24, 0.34, -0.20, 0.20, 1, K.trim);
      faceX(t, 0.96 + 2 * DK, 0.255, 0.315, -0.09, 0.09, 1, K.plateW);
      t.box(0.98, 0.20, 0, 0.05, 0.08, 0.76, K.trim);
      t.box(-0.98, 0.20, 0, 0.05, 0.08, 0.78, K.trim);
      [1, -1].forEach(s => {
        t.box(0.96, 0.34, s * 0.27, 0.04, 0.06, 0.11, o.lamps ? K.lampW : [0.92, 0.90, 0.80], o.lamps ? 1 : 0);
        t.box(-0.95, 0.40, s * 0.37, 0.04, 0.2, 0.05, K.lampR, o.lamps ? 0.9 : 0.12);
        t.box(0.40, 0.80, s * 0.50, 0.06, 0.11, 0.06, K.trim);
        [0.58, -0.50].forEach(wx => wheel(t, wx, 0.18, 0.41, s, 0.18, 0.17, 8, {}));
      });
      if (o.rack) {
        [-0.5, -0.05].forEach(x => t.box(x, 1.0, 0, 0.035, 0.035, 0.78, K.trim));
        [-0.7, 0.1].forEach(x => t.box(x, 1.0, 0, 0.035, 0.035, 0.78, K.trim));
        [1, -1].forEach(s => t.box(-0.3, 1.0, s * 0.39, 1.0, 0.035, 0.035, K.trim));
      } else {
        [-0.7, -0.2].forEach(x => t.box(x, 0.975, 0, 0.09, 0.025, 0.7, shade(col, 0.88)));
      }
    };

    // ---- city bus -----------------------------------------------------------------------------------------------
    // o: { col, accent, lamps }. Doors on the right-hand (+z) flank; mullions and door frames sit DK off the wall, the
    // door panes one DK higher.
    const buildBus = (t, o) => {
      const col = o.col, acc = o.accent, hw0 = 0.45, zf = hw0 + DK, zf2 = hw0 + 2 * DK;
      const ringBus = (k, yb) => sym([[hw0 * k - 0.04, yb], [hw0 * k, yb + 0.05], [hw0 * k, 0.40], [hw0 * k, 0.50], [hw0 * k, 0.96], [hw0 * k - 0.04, 1.06], [0, 1.06]]);
      const st = [[-1.85, 0.93, 0.14], [-1.78, 1.0, 0.12], [1.78, 1.0, 0.12], [1.85, 0.93, 0.14]].map(([x, k, yb]) => ({ x, ring: ringBus(k, yb) }));
      const roofCol = [0.86, 0.88, 0.90];
      const cols = [K.trim, col, acc, K.glass, col, roofCol, roofCol, col, K.glass, acc, col, K.trim];
      loft(t, st, (i, j) => cols[j], col, (i, j) => (j === 3 || j === 8) ? 0.3 : 0);
      const doors = [[1.42, 1.78], [-0.34, 0.12]];
      for (let x = -1.62; x < 1.7; x += 0.46) {
        const m = rect(x - 0.018, x + 0.018, 0.50, 0.965);
        sidePanel(t, zf, m, col, 0, -1);
        if (!doors.some(d => x > d[0] - 0.05 && x < d[1] + 0.05)) sidePanel(t, zf, m, col, 0, 1);
      }
      doors.forEach(d => {
        const xm = (d[0] + d[1]) / 2;
        faceZ(t, zf, d[0], d[1], 0.19, 0.975, 1, K.trim);
        [[d[0] + 0.025, xm - 0.012], [xm + 0.012, d[1] - 0.025]].forEach(([a, b]) => {
          faceZ(t, zf2, a, b, 0.52, 0.95, 1, K.glassLt);
          faceZ(t, zf2, a, b, 0.40, 0.50, 1, acc);
          faceZ(t, zf2, a, b, 0.22, 0.38, 1, shade(col, 0.88));
        });
      });
      faceX(t, 1.85 + DK, 0.46, 0.96, -0.38, 0.38, 1, K.glass);
      faceX(t, 1.85 + DK, 0.985, 1.035, -0.26, 0.26, 1, K.amber, 0.85);
      faceX(t, -1.85 - DK, 0.56, 0.95, -0.30, 0.30, -1, K.glass);
      faceX(t, -1.85 - DK, 0.20, 0.30, -0.40, 0.40, -1, K.trim);
      t.box(1.87, 0.19, 0, 0.05, 0.10, 0.82, K.trim);
      t.box(-1.87, 0.19, 0, 0.05, 0.10, 0.82, K.trim);
      [1, -1].forEach(s => {
        t.box(1.86, 0.31, s * 0.34, 0.04, 0.07, 0.12, o.lamps ? K.lampW : [0.92, 0.90, 0.80], o.lamps ? 1 : 0);
        t.box(-1.86, 0.42, s * 0.36, 0.04, 0.14, 0.07, K.lampR, o.lamps ? 0.9 : 0.12);
        t.box(1.74, 0.80, s * 0.52, 0.05, 0.20, 0.05, K.trim);
        t.box(1.74, 0.84, s * 0.57, 0.09, 0.16, 0.04, K.trim);
        [1.12, -1.12].forEach(wx => wheel(t, wx, 0.2, hw0, s, 0.2, 0.17, 10, { archR: 0.04 }));
      });
      t.box(-0.55, 1.11, 0, 0.9, 0.09, 0.5, roofCol);
      t.box(0.75, 1.095, 0, 0.55, 0.06, 0.44, shade(roofCol, 0.9));
      t.box(-1.45, 1.095, 0, 0.3, 0.06, 0.4, shade(roofCol, 0.95));
    };

    // ---- lorries ------------------------------------------------------------------------------------------------
    // Cab-over tractor unit; o: { col, axles (x of the axles), lamps }.
    const buildCab = (t, o) => {
      const col = o.col, hw = 0.43, zf = hw + DK;
      const st = [[-0.52, hw, 0.30, 1.14], [0.50, hw, 0.30, 1.14]].map(([x, h, yb, yt]) => ({
        x, ring: sym([[h - 0.04, yb], [h, yb + 0.05], [h, yb + 0.32], [h, yt - 0.05], [h - 0.05, yt], [0, yt]])
      }));
      const dark = shade(col, 0.7);
      loft(t, st, (i, j) => (j === 0 || j === 9) ? K.trim : ((j === 1 || j === 8) ? dark : col), col);
      sidePanel(t, zf, rect(-0.02, 0.44, 0.68, 1.06), K.glass);
      sidePanel(t, zf, rect(-0.30, -0.10, 0.66, 0.76), shade(col, 0.6));
      sidePanel(t, zf, rect(-0.046, -0.034, 0.40, 1.08), shade(col, 0.55));
      sidePanel(t, zf, rect(0.454, 0.466, 0.40, 1.08), shade(col, 0.55));
      faceX(t, 0.50 + DK, 0.62, 1.08, -0.38, 0.38, 1, K.glass);
      faceX(t, 0.50 + DK, 0.36, 0.56, -0.30, 0.30, 1, K.trim);
      faceX(t, 0.50 + 2 * DK, 0.40, 0.46, -0.26, 0.26, 1, K.steel);
      t.box(0.55, 0.30, 0, 0.08, 0.10, 0.90, K.trim);
      t.box(-0.45, 1.24, 0, 0.5, 0.16, 0.72, shade(col, 1.12));
      t.box(-0.38, 0.27, 0, 1.64, 0.10, 0.5, K.chassis);
      t.box(-0.99, 0.36, 0, 0.55, 0.05, 0.55, K.trim);
      [1, -1].forEach(s => {
        t.box(0.53, 0.47, s * 0.34, 0.03, 0.07, 0.10, o.lamps ? K.lampW : [0.92, 0.90, 0.80], o.lamps ? 1 : 0);
        t.box(0.42, 0.86, s * 0.53, 0.05, 0.34, 0.05, K.trim);
        t.box(0.42, 1.05, s * 0.55, 0.09, 0.12, 0.04, K.trim);
        t.box(-0.10, 0.28, s * 0.32, 0.5, 0.2, 0.2, K.steel);
        o.axles.forEach(wx => wheel(t, wx, 0.2, hw, s, 0.2, 0.15, 8, { out: 0.05 }));
      });
      cylY(t, -0.58, 0.40, 0.36, 0.03, 1.0, 6, K.steel);
    };
    // Box trailer or box body, front at +x; o: { col, accent, len, axles (x from the centre), legs, logo }.
    const buildBox = (t, o) => {
      const col = o.col, acc = o.accent, hw = 0.44, h = o.len / 2, zf = hw + DK, zf2 = hw + 2 * DK;
      const st = [-h, h].map(x => ({ x, ring: sym([[hw - 0.03, 0.34], [hw, 0.37], [hw, 1.22], [hw - 0.05, 1.28], [0, 1.28]]) }));
      const roofCol = [0.80, 0.82, 0.85];
      const cols = [K.trim, col, col, roofCol, roofCol, col, col, K.trim];
      loft(t, st, (i, j) => cols[j], col);
      sidePanel(t, zf, rect(-h + 0.05, h - 0.05, 0.50, 0.62), acc);
      if (o.logo) {
        sidePanel(t, zf, rect(-0.35 * o.len, -0.05 * o.len, 0.74, 1.12), K.white);
        sidePanel(t, zf2, rect(-0.31 * o.len, -0.09 * o.len, 0.82, 1.04), acc);
      }
      const xr = -h - DK;
      faceX(t, xr, 0.40, 1.20, -0.007, 0.007, -1, shade(col, 0.5));
      [0.15, -0.15].forEach(z => faceX(t, xr, 0.55, 1.05, z - 0.008, z + 0.008, -1, K.steel));
      t.box(-h - 0.04, 0.29, 0, 0.08, 0.08, 0.86, K.trim);
      [1, -1].forEach(s => {
        t.box(-h - 0.01, 0.46, s * 0.38, 0.04, 0.10, 0.06, K.lampR, 0.12);
        o.axles.forEach(wx => wheel(t, wx, 0.19, hw, s, 0.19, 0.16, 8, { out: 0.05 }));
        if (o.legs) t.box(h - 0.55, 0.17, s * 0.26, 0.06, 0.34, 0.06, K.steel);
      });
      if (o.legs) t.box(h - 0.55, 0.12, 0, 0.05, 0.05, 0.52, K.steel);
    };
    // o: { cab, trailer, accent, rigid, withCab, len }; origin at the tractor unit's cab centre.
    const buildLorry = (t, o) => {
      if (o.withCab !== false) buildCab(t, { col: o.cab, axles: o.rigid ? [0.28] : [0.28, -0.55, -0.97], lamps: o.lamps });
      const len = o.len || (o.rigid ? 2.4 : 3.6);
      const bx = o.withCab === false ? 0 : (o.rigid ? -0.60 - len / 2 : -0.68 - len / 2);
      const bt = child(t, bx, 0, 0, o.bend || 0);
      buildBox(bt, { col: o.trailer, accent: o.accent, len, logo: o.logo, legs: o.withCab === false,
        axles: o.rigid ? [-len / 2 + 0.55] : [-len / 2 + 0.98, -len / 2 + 0.56, -len / 2 + 0.14] });
      if (o.rigid) bt.box(0, 0.27, 0, len - 0.2, 0.10, 0.5, K.chassis);
    };

    // ---- farm tractor with a bale trailer ---------------------------------------------------------------------------
    const buildTractor = (t, o) => {
      const col = o.col, hubC = o.hub, dark = shade(col, 0.62);
      [1, -1].forEach(s => {
        wheel(t, -0.38, 0.34, 0.40, s, 0.34, 0.20, 12, { out: 0.11, lug: 0.035, hub: hubC, arch: false });
        wheel(t, 0.62, 0.21, 0.30, s, 0.21, 0.13, 10, { out: 0.07, lug: 0.02, hub: hubC, arch: false });
        t.box(-0.38, 0.72, s * 0.50, 0.78, 0.04, 0.26, dark);
        t.box(-0.38, 0.62, s * 0.60, 0.7, 0.18, 0.03, dark);
        t.box(0.30, 0.34, s * 0.185, 0.9, 0.06, 0.05, K.trim);
      });
      const st = [[0.12, 0.19, 0.30, 0.68], [0.86, 0.175, 0.32, 0.62], [0.94, 0.15, 0.37, 0.54]]
        .map(([x, hw, yb, yt]) => ({ x, ring: sym([[hw - 0.02, yb], [hw, yb + 0.03], [hw, yt - 0.04], [hw - 0.04, yt], [0, yt]]) }));
      loft(t, st, (i, j) => (j === 0 || j === 7) ? dark : col, col);
      faceX(t, 0.94 + DK, 0.40, 0.52, -0.11, 0.11, 1, K.trim);
      t.box(0.96, 0.46, 0, 0.03, 0.03, 0.34, K.steel);
      [1, -1].forEach(s => t.box(0.97, 0.52, s * 0.12, 0.03, 0.05, 0.06, [0.95, 0.92, 0.80], 0));
      t.box(-0.38, 0.34, 0, 0.13, 0.13, 0.82, K.steel);
      t.box(0.62, 0.21, 0, 0.10, 0.10, 0.62, K.steel);
      t.box(-0.20, 0.50, 0, 0.72, 0.12, 0.56, dark);
      t.box(-0.24, 0.94, 0, 0.64, 0.74, 0.54, K.glass);
      [[-0.55, 0.26], [0.07, 0.26], [-0.55, -0.26], [0.07, -0.26]].forEach(([x, z]) => t.box(x, 0.94, z, 0.05, 0.78, 0.05, col));
      t.box(-0.24, 1.35, 0, 0.78, 0.06, 0.66, col);
      t.box(-0.40, 0.76, 0, 0.22, 0.26, 0.24, K.trim);
      t.box(-0.24, 1.40, 0.14, 0.06, 0.05, 0.06, K.amber, 0.8);
      cylY(t, 0.42, 0.62, -0.13, 0.025, 0.5, 6, K.steel);
      cylY(t, 0.42, 1.12, -0.13, 0.034, 0.03, 6, K.trim);
      t.box(-0.74, 0.32, 0, 0.14, 0.08, 0.14, K.steel);
      [1, -1].forEach(s => t.box(-0.62, 0.62, s * 0.5, 0.05, 0.08, 0.06, K.lampR, 0.15));
      if (o.trailer) {
        const tt = child(t, -2.43, 0, 0, o.bend || 0);
        const wood = [0.70, 0.54, 0.34], post = [0.50, 0.37, 0.24];
        tt.box(0, 0.31, 0, 2.2, 0.06, 0.92, wood);
        tt.box(0, 0.25, 0, 2.0, 0.07, 0.5, K.chassis);
        [1, -1].forEach(s => {
          tt.box(0, 0.43, s * 0.45, 2.2, 0.20, 0.04, wood);
          tt.box(s * 1.09, 0.43, 0, 0.04, 0.20, 0.92, wood);
          [-1.0, 0, 1.0].forEach(x => tt.box(x, 0.45, s * 0.48, 0.06, 0.24, 0.05, post));
          [-0.45, 0.45].forEach(ax => wheel(tt, ax, 0.22, 0.46, s, 0.22, 0.13, 10, { out: 0.06, lug: 0.025, hub: hubC, arch: false }));
        });
        bar(tt, [1.1, 0.31, 0.0], [1.66, 0.34, 0.0], 0.06, K.chassis);
        const bale = [0.88, 0.76, 0.40], baleCap = [0.78, 0.64, 0.30];
        [[-0.50, 0.215], [-0.50, -0.215], [0.14, 0.215], [0.14, -0.215]].forEach(([x, z]) => {
          cylZ(tt, x, 0.595, z, 0.24, 0.40, 8, bale, { capHi: baleCap, capLo: baleCap });
        });
        cylZ(tt, -0.18, 1.07, 0, 0.24, 0.40, 8, bale, { capHi: baleCap, capLo: baleCap });
      }
    };

    // ---- boats ----------------------------------------------------------------------------------------------------
    // Hull cross-sections run from the stern (-x) to the bow (+x). Draft sits below y ~ 0.09 where the canal surface hides it.
    const hullRing = (hw, yb, yd) => sym([[hw * 0.66, yb], [hw, yb + 0.16], [hw, yd - 0.04], [hw - 0.03, yd], [0, yd]]);
    const buildBarge = (t, o) => {
      const hull = o.hull, deck = [0.50, 0.53, 0.58];
      const st = [[-2.25, 0.36, 0.06, 0.40], [-1.95, 0.46, 0.03, 0.40], [1.15, 0.47, 0.03, 0.40], [1.85, 0.32, 0.05, 0.42], [2.30, 0.07, 0.14, 0.45]]
        .map(([x, hw, yb, yd]) => ({ x, ring: hullRing(hw, yb, yd) }));
      loft(t, st, (i, j) => (j === 0 || j === 7) ? o.red : (j <= 2 || j >= 5) ? hull : deck, hull);
      // cargo hold: coaming with a heap of sand or gravel
      const cm = [0.70, 0.72, 0.76];
      [1, -1].forEach(s => t.box(0.0, 0.50, s * 0.36, 2.5, 0.12, 0.05, cm));
      [1.25, -1.25].forEach(x => t.box(x, 0.50, 0, 0.05, 0.12, 0.72, cm));
      const hs = [[-0.95, 0.30, 0.62], [-0.2, 0.34, 0.66], [0.6, 0.30, 0.60]]
        .map(([x, hw, y]) => ({ x, ring: sym([[hw, 0.52], [hw * 0.55, y], [0, y + 0.02]]) }));
      loft(t, hs, () => o.cargo, o.cargo);
      // wheelhouse, funnel and mast at the stern
      t.box(-1.55, 0.62, 0, 0.78, 0.44, 0.66, [0.93, 0.93, 0.92]);
      [1, -1].forEach(s => sidePanel(t, 0.33 + DK, rect(-1.82, -1.28, 0.58, 0.78), K.glass, 0.25, s));
      faceX(t, -1.16 + DK, 0.58, 0.78, -0.28, 0.28, 1, K.glass, 0.25);
      t.box(-1.55, 0.87, 0, 0.9, 0.05, 0.76, o.red);
      cylY(t, -1.85, 0.40, 0.0, 0.05, 0.62, 6, K.trim);
      t.box(-1.45, 1.05, 0, 0.03, 0.3, 0.03, K.steel);
      t.box(-1.45, 1.20, 0, 0.03, 0.03, 0.22, K.steel);
      t.box(-1.15, 0.89, 0.2, 0.04, 0.05, 0.04, [0.2, 0.9, 0.4], 0.9);
      t.box(-1.15, 0.89, -0.2, 0.04, 0.05, 0.04, [1.0, 0.25, 0.2], 0.9);
      [1.7, -2.05].forEach(x => [1, -1].forEach(s => cylY(t, x, 0.42, s * 0.25, 0.04, 0.07, 6, K.trim)));
      t.box(1.95, 0.50, 0, 0.30, 0.10, 0.34, [0.85, 0.85, 0.82]);
    };
    const buildCruiser = (t, o) => {
      const hull = o.hull;
      const st = [[-1.15, 0.26, 0.05, 0.38], [-0.9, 0.31, 0.03, 0.38], [0.5, 0.31, 0.03, 0.39], [1.0, 0.20, 0.06, 0.42], [1.3, 0.04, 0.14, 0.45]]
        .map(([x, hw, yb, yd]) => ({ x, ring: hullRing(hw, yb, yd) }));
      loft(t, st, (i, j) => (j === 0 || j === 7) ? o.red : (j <= 2 || j >= 5) ? hull : o.deck, hull);
      t.box(-0.15, 0.55, 0, 1.05, 0.30, 0.50, K.white);
      [1, -1].forEach(s => sidePanel(t, 0.25 + DK, rect(-0.60, 0.28, 0.50, 0.64), K.glass, 0.2, s));
      t.box(-0.15, 0.73, 0, 1.15, 0.05, 0.6, o.red);
      faceX(t, 0.375 + DK, 0.48, 0.66, -0.20, 0.20, 1, K.glass, 0.2);
      t.box(0.55, 0.50, 0, 0.04, 0.16, 0.4, K.glassLt);
      t.box(-0.15, 0.95, 0, 0.03, 0.35, 0.03, K.steel);
      t.box(-1.18, 0.55, 0, 0.05, 0.28, 0.05, K.steel);
      t.box(-1.18, 0.70, 0.0, 0.01, 0.12, 0.2, o.flag, 0);
      t.box(-0.85, 0.48, 0, 0.4, 0.06, 0.5, K.white);
    };

    // Open rowing dinghy with an outboard, about 1.1 long; y = 0 is the keel. o: { hull, bottom, rim }.
    const buildDinghy = (t, o) => {
      const wood = [0.74, 0.62, 0.44], U = (hw, yb, yt) => [[hw, yt], [hw, yb + 0.09], [hw * 0.6, yb], [-hw * 0.6, yb], [-hw, yb + 0.09], [-hw, yt]].reverse();
      const spec = [[-0.55, 0.21, 0.03, 0.20], [-0.40, 0.25, 0.0, 0.19], [0.20, 0.25, 0.0, 0.19], [0.46, 0.17, 0.02, 0.22], [0.58, 0.03, 0.10, 0.27]];
      loft(t, spec.map(([x, hw, yb, yt]) => ({ x, ring: U(hw, yb, yt) })), (i, j) => (j === 0 || j === 4) ? o.hull : o.bottom, o.hull);
      // inner liner (faces inward and up): the same sections, 0.05 smaller and wound the other way (rings run -z top, bottom, +z top)
      loft(t, spec.map(([x, hw, yb, yt]) => ({ x: x + (x < 0 ? 0.05 : -0.04), ring: U(Math.max(0.02, hw - 0.05), yb + 0.04, yt).reverse() })), () => wood, wood);
      [1, -1].forEach(s => {
        t.box(0.03, 0.205, s * 0.25, 1.0, 0.04, 0.05, o.rim);
        t.box(0.43, 0.23, s * 0.14, 0.14, 0.04, 0.05, o.rim);
      });
      [-0.12, 0.22].forEach(x => t.box(x, 0.12, 0, 0.12, 0.03, 0.42, [0.62, 0.48, 0.30]));
      t.box(-0.64, 0.24, 0, 0.12, 0.18, 0.12, K.trim);
      t.box(-0.66, 0.36, 0, 0.14, 0.04, 0.12, K.steel);
      bar(t, [-0.64, 0.30, 0], [-0.42, 0.34, 0.1], 0.025, K.trim);
    };

    // ---- bicycles ------------------------------------------------------------------------------------------------
    // Dutch city bike seen from the side, front at +x, about 0.56 long. The wheels are open rings with two spokes so the
    // frame reads from every side (flat rings, one face each: the engine does not cull). o: { col }.
    const buildBike = (t, col) => {
      const k = 0.9, r = 0.135 * k, th = 0.032, tyreC = [0.13, 0.14, 0.18];
      const ring = (cx) => {
        const cy = r, ro = r, ri = r * 0.80, n = 8;
        for (let i = 0; i < n; i++) {
          const a = (i / n) * TAU, b = ((i + 1) / n) * TAU;
          const o0 = [cx + Math.cos(a) * ro, cy + Math.sin(a) * ro, 0], o1 = [cx + Math.cos(b) * ro, cy + Math.sin(b) * ro, 0];
          const i0 = [cx + Math.cos(a) * ri, cy + Math.sin(a) * ri, 0], i1 = [cx + Math.cos(b) * ri, cy + Math.sin(b) * ri, 0];
          t.quad(o0, o1, i1, i0, tyreC);
        }
        const sp = 0.005;
        t.quad([cx - ri, cy - sp, 0], [cx + ri, cy - sp, 0], [cx + ri, cy + sp, 0], [cx - ri, cy + sp, 0], K.hub);
        t.quad([cx - sp, cy - ri, 0], [cx + sp, cy - ri, 0], [cx + sp, cy - sp, 0], [cx - sp, cy - sp, 0], K.hub);
        t.quad([cx - sp, cy + sp, 0], [cx + sp, cy + sp, 0], [cx + sp, cy + ri, 0], [cx - sp, cy + ri, 0], K.hub);
      };
      ring(0.25 * k); ring(-0.25 * k);
      const bb = [0, r + 0.01, 0], seat = [-0.07 * k, 0.30 * k + 0.02, 0], head = [0.19 * k, 0.31 * k + 0.02, 0], rear = [-0.25 * k, r, 0], front = [0.25 * k, r, 0];
      bar(t, bb, seat, th, col); bar(t, seat, head, th, col); bar(t, bb, head, th, col);
      bar(t, bb, rear, th, col); bar(t, seat, rear, th, col); bar(t, head, front, th, K.trim);
      t.box(-0.09 * k, seat[1] + 0.025, 0, 0.10 * k, 0.02, 0.055, K.trim);
      t.box(0.20 * k, head[1] + 0.045, 0, 0.02, 0.02, 0.19, K.trim);
      t.box(0.31 * k, 0.28 * k + 0.02, 0, 0.08, 0.055, 0.12, [0.66, 0.50, 0.32]);
      t.box(-0.27 * k, 0.255 * k, 0, 0.12 * k, 0.012, 0.08, K.trim);
    };
    // A rack: a low rail with the bikes standing across it, head to tail; covered racks get a roof on posts.
    const buildRack = (t, n, cols, roof) => {
      const len = n * 0.3;
      t.box(0, 0.025, 0, len, 0.05, 0.05, K.steel);
      for (let i = 0; i < n; i++) {
        const x = -len / 2 + 0.15 + i * 0.3;
        buildBike(child(t, x, 0.0, 0.0, PI / 2 * (i % 2 ? 1 : -1)), cols[i % cols.length]);
      }
      if (roof) {
        [-1, 1].forEach(sx => [-1, 1].forEach(sz => t.box(sx * (len / 2 + 0.03), 0.33, sz * 0.46, 0.04, 0.66, 0.04, K.steel)));
        t.box(0, 0.68, 0, len + 0.14, 0.05, 1.04, [0.30, 0.52, 0.62]);
      }
    };

    // ---- the animated highway car (api.car) ----------------------------------------------------------------------
    // Drawn at the origin: the renderer lifts it 0.06 and drives it east or west, so the tyres sit on y = 0 here. It has
    // no zone (-1): the engine rim-lights a zone's meshes on hover, and the highway traffic must not light up with the plaza.
    buildCar(frame(car, 0, 0, 0, 0, -1), CT.ev, { col: BODY.azure, roof: BODY.pearl, sillCol: K.evTeal, lamps: true, mirrors: false });

    // ---- placements -----------------------------------------------------------------------------------------------
    // Surface heights set by the other families (ground top = 0): the EV plaza pad, asphalt (0.06, red bike lane 0.045),
    // pavements (0.10), the logistics tarmac (0.03), the canal water level (-0.30) and the soil of a polder parcel (0.075).
    const PAD = 0.10, ASPH = 0.06, WALK = 0.10, WATER = -0.30, SOIL = 0.075;
    const CAR_COLS = ['teal', 'coral', 'mustard', 'sky', 'graphite', 'pearl', 'forest', 'plum', 'orange', 'navy', 'red', 'mint', 'silver', 'azure', 'sand'];
    const ROOFS = [null, null, 'graphite', 'pearl', 'graphite'];
    const VAN_ACC = [[0.16, 0.62, 0.45], [0.86, 0.30, 0.28], [0.22, 0.46, 0.80], [0.96, 0.74, 0.22]];
    const carKind = () => pick(['hatch', 'hatch', 'compact', 'suv', 'hatch', 'compact', 'suv']);
    const randomCar = (kind, rot, x, y, z, zi, b) => {
      const colName = pick(CAR_COLS), rn = pick(ROOFS);
      buildCar(frame(b, x, y, z, rot, zi), CT[kind], { col: BODY[colName], roof: rn && rn !== colName ? BODY[rn] : BODY[colName] });
    };

    // EV plaza: four vehicles nose-in at the chargers, each with a cable plugged into its nose.
    api.at('ev_plaza');
    const bays = [
      { x: -16.2, kind: 'hatch', col: BODY.sky, roof: BODY.graphite },
      { x: -14.35, kind: 'suv', col: BODY.pearl, roof: BODY.graphite },
      { x: -12.5, kind: 'van', col: BODY.pearl, accent: [0.16, 0.62, 0.45] },
      { x: -10.65, kind: 'compact', col: BODY.coral, roof: BODY.pearl }
    ];
    bays.forEach(v => {
      const t = frame(main, v.x, PAD, 16.4, -PI / 2, ev);
      let xf, py;
      if (v.kind === 'van') { buildVan(t, { col: v.col, accent: v.accent }); xf = 0.96; py = 0.30; }
      else { const ty = CT[v.kind]; buildCar(t, ty, { col: v.col, roof: v.roof }); xf = ty.body[ty.body.length - 1][0]; py = ty.lampY - 0.055; }
      const w = frame(main, 0, 0, 0, 0, ev);
      const pz = 16.4 - xf - 0.03, cab = [0.14, 0.15, 0.19];
      const pts = [[v.x + 0.30, 0.70, 14.97], [v.x + 0.45, 0.55, 15.03], [v.x + 0.50, 0.36, 15.17], [v.x + 0.34, 0.20, 15.40], [v.x + 0.12, PAD + py + 0.10, pz - 0.16], [v.x, PAD + py, pz]];
      for (let i = 0; i + 1 < pts.length; i++) bar(w, pts[i], pts[i + 1], 0.042, cab);
      w.box(v.x, PAD + py, pz, 0.05, 0.06, 0.08, [0.20, 0.23, 0.28]);
    });
    api.reset();

    // SME hub car park: three compact cars nose-in at the office, in the bays the buildings module painted (y = 0.12).
    api.at('sme_hub');
    [[16.225, BODY.coral, BODY.pearl], [17.275, BODY.pearl, BODY.graphite], [18.325, BODY.teal, BODY.teal]].forEach(([x, col, roof]) => {
      buildCar(frame(main, x, 0.12, -1.05, -PI / 2, smeZ), CT.compact, { col, roof });
    });
    api.reset();

    // ---- scenery (absolute coordinates) --------------------------------------------------------------------------
    // Roads and canals count as occupied for api.clear, so kerbside and canal placements keep their own bookkeeping
    // and only claim their discs afterwards so that trees and hedges stay clear of them.
    const taken = [];
    const free = (x, z, r) => !taken.some(p => Math.hypot(p[0] - x, p[1] - z) < p[2] + r);
    const reserve = (x, z, r) => { taken.push([x, z, r]); api.claim(x, z, r); };

    // Town street (z = 40): a 1.0 wide asphalt lane (top 0.06) between red bike lanes (0.045) and kerbs at +/-1.10. Parked
    // vehicles stand on the asphalt, tight against the bike lane edge, never on the bike lane. Traffic keeps right, so
    // cars on the south half face east and on the north half west; on the side streets (x = -24 and x = 16, 1.6 wide)
    // the west kerb faces south and the east kerb north.
    const SZ = 40.0, busX = -28.9;
    const kerbSlots = [];
    for (let c = -55; c < 55; c += 8.0) {
      const x = c + 4.0 + (rnd() - 0.5) * 3.2, side = rnd() < 0.5 ? 1 : -1, keep = rnd() < 0.62;
      if (!keep || Math.abs(x + 24) < 3.2 || Math.abs(x - 16) < 3.2 || (x > busX - 4.0 && x < busX + 7.0)) continue;
      kerbSlots.push([x, side]);
    }
    let vanLeft = 3;
    kerbSlots.forEach(([x, side], i) => {
      const isVan = vanLeft > 0 && i % 4 === 1;
      const kind = isVan ? 'van' : carKind();
      const hwOut = (isVan ? 0.41 : CT[kind].hw) + 0.045;
      const z = SZ + side * (0.495 - hwOut), rot = side > 0 ? 0 : PI;
      if (!free(x, z, 0.5)) return;
      if (isVan) {
        vanLeft--;
        buildVan(frame(main, x, ASPH, z, rot, -1), { col: pick([BODY.pearl, BODY.pearl, BODY.sand]), accent: pick(VAN_ACC), rack: rnd() < 0.4 });
        reserve(x, z, 1.1);
      } else {
        randomCar(kind, rot, x, ASPH, z, -1, main);
        reserve(x, z, 0.95);
      }
    });
    [[-24, 33.4, -1], [16, 36.6, 1]].forEach(([sx, z, side]) => {
      const kind = carKind();
      const x = sx + side * (0.795 - (CT[kind].hw + 0.045));
      randomCar(kind, side < 0 ? PI / 2 : -PI / 2, x, ASPH, z, -1, main);
      reserve(x, z, 0.95);
    });

    // City bus at its stop in the town street lane (its right-hand doors face the south pavement), with a glass shelter and
    // a stop sign on the pavement just ahead of it. The bus is 0.9 wide, the lane 1.0.
    buildBus(frame(main, busX, ASPH, SZ, 0, -1), { col: [0.13, 0.55, 0.52], accent: [0.97, 0.78, 0.22] });
    reserve(busX, SZ, 2.3);
    {
      const sx = busX + 3.1, sz = 41.56;
      [-0.76, 0.76].forEach(dx => [-0.19, 0.19].forEach(dz => main.addBox(sx + dx, WALK + 0.36, sz + dz, 0.04, 0.72, 0.04, K.steel, 0, -1)));
      main.addBox(sx, WALK + 0.74, sz, 1.7, 0.05, 0.54, [0.30, 0.52, 0.62], 0, -1);
      main.addBox(sx, WALK + 0.40, sz + 0.26, 1.40, 0.56, 0.025, K.glass, 0.15, -1);
      [-1, 1].forEach(s => main.addBox(sx + s * 0.70, WALK + 0.40, sz, 0.025, 0.56, 0.44, K.glass, 0.15, -1));
      main.addBox(sx, WALK + 0.20, sz + 0.1, 1.0, 0.05, 0.16, [0.45, 0.32, 0.22], 0, -1);
      main.addBox(sx - 1.3, WALK + 0.5325, sz - 0.2, 0.03, 1.065, 0.03, K.steel, 0, -1);
      main.addBox(sx - 1.3, WALK + 1.15, sz - 0.2, 0.17, 0.17, 0.025, [0.98, 0.84, 0.20], 0.3, -1);
      reserve(sx, sz, 1.2);
    }

    // Long vehicles are tested with a chain of discs along their axis against api.clear, then claimed disc by disc.
    const discsFor = (cx, cz, rot, a, b, r) => {
      const out = [], n = Math.max(1, Math.ceil((b - a) / (r * 1.5)));
      for (let i = 0; i <= n; i++) { const d = a + (b - a) * i / n; out.push([cx + Math.cos(rot) * d, cz + Math.sin(rot) * d]); }
      return out;
    };
    const fitsAt = (cx, cz, rot, a, b, r) => discsFor(cx, cz, rot, a, b, r).every(p => api.clear(p[0], p[1], r));
    const claimAt = (cx, cz, rot, a, b, r) => discsFor(cx, cz, rot, a, b, r).forEach(p => reserve(p[0], p[1], r));
    const shuffle = arr => { for (let i = arr.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); const v = arr[i]; arr[i] = arr[j]; arr[j] = v; } return arr; };
    const rectFits = (x0, x1, z0, z1, r) => {
      for (let x = x0; x <= x1 + 0.01; x += 1.5) for (let z = z0; z <= z1 + 0.01; z += 1.5) if (!api.clear(x, z, r)) return false;
      return true;
    };
    const claimRect = (x0, x1, z0, z1) => {
      for (let x = x0 + 1.0; x < x1; x += 2.0) for (let z = z0 + 1.0; z < z1; z += 2.0) reserve(x, z, 1.5);
    };

    // Logistics park in the west: the buildings module claims the whole yard (warehouses, dock platforms, tarmac and
    // painted bays), so api.clear cannot say where a truck fits. Instead the yard is read back from the geometry that is
    // already in api.main: a height map (top surface and its colour per cell) shows flat tarmac (top <= 0.07, not grass),
    // dock platforms (0.34) and warehouse walls. Each lorry backs up to a dock: a free tarmac strip whose tail end meets a
    // platform with a wall behind it. If the yard offers too few docks the rules relax step by step (any wall, then any
    // free tarmac) and with no tarmac at all no lorry is placed; nothing can end up inside a building or on the grass.
    const heightMap = (x0, x1, z0, z1, cs) => {
      const nx = Math.ceil((x1 - x0) / cs), nz = Math.ceil((z1 - z0) / cs);
      const h = new Float32Array(nx * nz).fill(-1), green = new Uint8Array(nx * nz), v = main.verts;
      for (let i = 0; i + 32 < v.length; i += 33) {
        const ax = Math.min(v[i], v[i + 11], v[i + 22]), bx = Math.max(v[i], v[i + 11], v[i + 22]);
        const az = Math.min(v[i + 2], v[i + 13], v[i + 24]), bz = Math.max(v[i + 2], v[i + 13], v[i + 24]);
        if (bx < x0 || ax > x1 || bz < z0 || az > z1) continue;
        const top = Math.max(v[i + 1], v[i + 12], v[i + 23]);
        const gr = v[i + 7] > v[i + 6] + 0.05 && v[i + 7] > v[i + 8] + 0.03 ? 1 : 0;
        const ia = Math.max(0, Math.floor((ax - x0) / cs)), ib = Math.min(nx - 1, Math.floor((bx - x0) / cs));
        const ja = Math.max(0, Math.floor((az - z0) / cs)), jb = Math.min(nz - 1, Math.floor((bz - z0) / cs));
        for (let j = ja; j <= jb; j++) for (let k = ia; k <= ib; k++) if (top > h[j * nx + k]) { h[j * nx + k] = top; green[j * nx + k] = gr; }
      }
      const cell = (x, z) => {
        const k = Math.floor((x - x0) / cs), j = Math.floor((z - z0) / cs);
        return (k < 0 || j < 0 || k >= nx || j >= nz) ? -1 : j * nx + k;
      };
      return { top: (x, z) => { const c = cell(x, z); return c < 0 ? -1 : h[c]; }, green: (x, z) => { const c = cell(x, z); return c < 0 || green[c] === 1; } };
    };
    const CABS = [[0.80, 0.22, 0.22], [0.20, 0.38, 0.74], [0.95, 0.60, 0.20], [0.86, 0.87, 0.89], [0.18, 0.55, 0.40]];
    const TRAILERS = [[BODY.pearl, [0.20, 0.38, 0.74]], [[0.86, 0.88, 0.90], [0.84, 0.26, 0.24]], [[0.78, 0.84, 0.90], [0.16, 0.58, 0.42]], [BODY.pearl, [0.95, 0.66, 0.20]]];
    {
      const hm = heightMap(-62, -34, -9, 28, 0.25), hAt = hm.top;
      const flat = (x, z) => { const y = hAt(x, z); return y >= 0 && y <= 0.07 && !hm.green(x, z); };
      // a dock bay: the platform (0.34) or, because the height map keeps the highest surface per cell, its canopy (1.82..1.9)
      const dockAt = y => (y >= 0.25 && y <= 0.5) || (y >= 1.7 && y <= 2.0);
      const SPEC = { semi: { a: -4.45, b: 0.62 }, bare: { a: -2.0, b: 2.0 }, rigid: { a: -3.25, b: 0.62 } };
      const LORRIES = ['semi', 'bare', 'rigid', 'semi', 'bare'];
      const cache = {};
      // Every pose (origin, heading) whose body lies on flat tarmac; mode 0 needs a dock platform and a wall behind the tail,
      // mode 1 any wall, mode 2 nothing.
      const poses = (kind, mode) => {
        const key = kind + mode;
        if (cache[key]) return cache[key];
        const { a, b } = SPEC[kind], out = [];
        for (let x = -61; x <= -35; x += 0.25) for (let z = -8; z <= 27; z += 0.25) {
          if (!flat(x, z)) continue;
          for (const rot of [PI / 2, -PI / 2, 0, PI]) {
            const c = Math.cos(rot), sn = Math.sin(rot);
            const at = (d, w) => hAt(x + c * d - sn * w, z + sn * d + c * w);
            const rear = a - 0.1;
            if (mode === 0 && !(dockAt(at(rear - 0.35, 0)) && at(rear - 0.05, 0) < 0.25 && at(rear - 1.9, 0) >= 1.2)) continue;
            if (mode === 1 && !(at(rear - 0.35, 0) >= 0.25 && at(rear - 1.9, 0) >= 1.2)) continue;
            let ok = true, ground = 9;
            for (let d = a; d <= b + 0.01 && ok; d += 0.4) for (let w = -0.72; w <= 0.73; w += 0.36) {
              const p = [x + c * d - sn * w, z + sn * d + c * w];
              if (!flat(p[0], p[1])) { ok = false; break; }
              ground = Math.min(ground, hAt(p[0], p[1]));
            }
            if (ok) out.push([x, z, rot, ground]);
          }
        }
        return (cache[key] = shuffle(out));
      };
      const placedL = [];
      // true when the new lorry stands within 5.4 of one already placed (docks are spread out, not queued in a row) or touches it
      const clashes = (kind, sp) => {
        const { a, b } = SPEC[kind], c = Math.cos(sp[2]), sn = Math.sin(sp[2]);
        for (const q of placedL) {
          const qs = SPEC[q.kind], qc = Math.cos(q.rot), qsn = Math.sin(q.rot);
          if (Math.hypot(q.x - sp[0], q.z - sp[1]) < 5.4) return true;
          if (Math.hypot(q.x - sp[0], q.z - sp[1]) > 12) continue;
          for (let d = a; d <= b + 0.01; d += 0.4) for (let w = -0.6; w <= 0.61; w += 0.6) {
            const px = sp[0] + c * d - sn * w, pz = sp[1] + sn * d + c * w, dx = px - q.x, dz = pz - q.z;
            const ld = dx * qc + dz * qsn, lw = -dx * qsn + dz * qc;
            if (ld > qs.a - 0.3 && ld < qs.b + 0.3 && Math.abs(lw) < 0.75) return true;
          }
        }
        return false;
      };
      LORRIES.forEach((kind, k) => {
        for (const mode of [0, 1, 2]) {
          const sp = poses(kind, mode).find(p => !clashes(kind, p));
          if (!sp) continue;
          const v = SPEC[kind], trl = TRAILERS[k % TRAILERS.length];
          buildLorry(frame(main, sp[0], sp[3] + 0.004, sp[1], sp[2], -1), { cab: CABS[k % CABS.length], trailer: trl[0], accent: trl[1], logo: k % 2 === 0, rigid: kind === 'rigid', withCab: kind !== 'bare' });
          claimAt(sp[0], sp[1], sp[2], v.a, v.b, 0.6);
          placedL.push({ kind, x: sp[0], z: sp[1], rot: sp[2] });
          return;
        }
      });
    }

    // Farm tractor with a bale trailer on a stubble parcel of its own in the north polder belt (the parcel is drawn here
    // in the same style as the nature module's fields and claimed, so the fields around it leave it alone).
    {
      const PW = 11.0, PD = 7.4;
      // candidate centres nearest the preferred spot first; the first one where the whole parcel is free wins
      const cand = [];
      for (let x = -52; x <= 20; x += 2) for (let z = -51; z <= -37; z += 2) cand.push([Math.hypot(x + 20, z + 44), x, z]);
      cand.sort((p, q) => p[0] - q[0]);
      const hit = cand.find(c => rectFits(c[1] - PW / 2 - 0.7, c[1] + PW / 2 + 0.7, c[2] - PD / 2 - 0.7, c[2] + PD / 2 + 0.7, 0.4));
      if (hit) {
        const cx = hit[1], cz = hit[2];
        const x0 = cx - PW / 2, x1 = cx + PW / 2, z0 = cz - PD / 2, z1 = cz + PD / 2;
        const slab = (a0, a1, b0, b1, y1, col, e) => main.addBox((a0 + a1) / 2, y1 / 2, (b0 + b1) / 2, a1 - a0, y1, b1 - b0, col, e || 0, -1);
        slab(x0 - 0.62, x1 + 0.62, z0 - 0.62, z1 + 0.62, 0.03, [0.55, 0.50, 0.36]);
        slab(x0 - 0.46, x1 + 0.46, z0 - 0.46, z1 + 0.46, 0.05, [0.40, 0.66, 0.78], 0.08);
        slab(x0, x1, z0, z1, SOIL, [0.78, 0.69, 0.38]);
        const n = Math.floor((PD - 0.28) / 0.55), step = (PD - 0.28) / n, hw = step * 0.48;
        for (let i = 0; i < n; i++) {
          const c = z0 + 0.14 + (i + 0.5) * step, col = i % 2 ? [0.84, 0.75, 0.42] : [0.72, 0.64, 0.34];
          const xa = x0 + 0.14, xb = x1 - 0.14, y0 = SOIL, h = 0.05;
          const a0 = [xa, y0, c - hw], a1 = [xb, y0, c - hw], k0 = [xa, y0 + h, c], k1 = [xb, y0 + h, c], b0 = [xa, y0, c + hw], b1 = [xb, y0, c + hw];
          main.pushQuad(a1, a0, k0, k1, col, 0, -1); main.pushQuad(b0, b1, k1, k0, col, 0, -1);
          main.pushTri(a0, b0, k0, col, 0, -1); main.pushTri(a1, k1, b1, col, 0, -1);
        }
        buildTractor(frame(main, cx + 2.4, SOIL, cz, 0, -1), { col: [0.82, 0.24, 0.22], hub: [0.96, 0.78, 0.26], trailer: true, bend: 0.06 });
        claimRect(x0 - 0.8, x1 + 0.8, z0 - 0.8, z1 + 0.8);
      }
    }

    // Canal (water level -0.30, 2.96 wide at the surface): a laden barge and a small cruiser, well apart. Both stand where the
    // isometric view (from the south-west) sees the water: nothing tall stands south-west of them (the SME office would hide
    // x = 20..30). Clear of the bridges (x = -2.6, 6.5, 22.5), the second canal (x = 31) and the jetties (x = -43, -13.5, 13.2, 47).
    const CZ = -8.8, BY = WATER - 0.12;
    buildBarge(frame(main, -21.0, BY, CZ, 0, -1), { hull: [0.18, 0.28, 0.45], red: [0.74, 0.24, 0.22], cargo: [0.80, 0.70, 0.50] });
    reserve(-21.0, CZ, 2.6);
    buildCruiser(frame(main, 39.5, BY, CZ - 0.05, PI, -1), { hull: [0.92, 0.92, 0.90], red: [0.20, 0.38, 0.62], deck: [0.78, 0.62, 0.42], flag: [0.95, 0.45, 0.20] });
    reserve(39.5, CZ, 1.5);
    // a dinghy moored alongside the nature module's jetty at x = -13.5 (north bank, planks x -13.89..-13.11, piles to -13.03)
    buildDinghy(frame(main, -12.62, WATER - 0.07, CZ - 0.72, PI / 2 + 0.07, -1), { hull: [0.92, 0.91, 0.86], bottom: [0.74, 0.24, 0.22], rim: [0.52, 0.38, 0.24] });
    reserve(-12.62, CZ - 0.72, 0.8);

    // Bike racks along the square: two open racks on the south pavement of the town street (bikes end on end across
    // the 0.6 wide pavement, clear of the benches and lamps at x = -30, -28.2 and -13.8) and, if the buildings left room,
    // a covered rack beside the square.
    {
      const BIKE_COLS = [[0.15, 0.16, 0.20], [0.80, 0.22, 0.22], [0.22, 0.40, 0.72], [0.28, 0.30, 0.35], [0.96, 0.74, 0.22], [0.16, 0.52, 0.45]];
      [[-21.8, 5], [-18.0, 5]].forEach(([x, n]) => {
        buildRack(frame(main, x, WALK, 41.55, 0, -1), n, BIKE_COLS, false);
        reserve(x, 41.55, 1.2);
      });
      const cand = [];
      for (let x = -42; x <= -8; x += 0.5) for (let z = 42; z <= 55; z += 0.5) cand.push([Math.hypot(x + 25.2, z - 47.5), x, z]);
      cand.sort((p, q) => p[0] - q[0]);
      const spot = cand.find(c => fitsAt(c[1], c[2], 0, -1.5, 1.5, 0.72));
      if (spot) {
        buildRack(frame(main, spot[1], 0.0, spot[2], 0, -1), 7, BIKE_COLS, true);
        claimAt(spot[1], spot[2], 0, -1.5, 1.5, 0.72);
      }
    }
  };
"""
