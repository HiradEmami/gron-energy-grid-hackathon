"""3D congestion page asset module: nature. Injected as its own <script> before the engine; a failure here only
blanks this asset family (the engine calls it inside try/catch)."""

ASSETS_NATURE_JS = r"""
  window.G3DAssets = window.G3DAssets || {};
  // Nature and environment: the cut-away plinth, meadow patches, canals with sloped banks and bridges, roads with kerbs
  // and red bike paths, street furniture, polder and bulb fields, livestock, and varied vegetation. Placement keeps open
  // meadow between things on purpose: parks, fields and woods are sited on calm ground and groves stay well apart.
  // Contract: see the header of html_3d_webgl_engine.py (buildStaticDioramaMeshes). This module runs last, so it fills
  // around everything the other families claimed (api.clear / api.claim). Everything uses absolute coordinates.
  window.G3DAssets.nature = function (api) {
    'use strict';
    const { main } = api;
    const C = api.C, L = api.LAYOUT, S = api.SPREAD;
    const W = api.MAP.w, D = api.MAP.d, W2 = W / 2, D2 = D / 2;
    const HW = L.highwayZ, TZ = L.townStreetZ, CZ = L.canalZ, C2X = L.canal2X, NX = L.northRoadX;
    const BRIDGE_X = [-1.8 * S, NX, 18.0];     // the timber footbridge sits clear of the SME office and its power links
    const SIDE_X = [-24.0, 16.0];
    const PI = Math.PI, TAU = Math.PI * 2;
    const WL = -0.30, BED = -0.50;          // canal water level and bed (ground top is y = 0)

    // ------------------------------------------------------------------ maths and colour helpers
    const hash = (a, b) => {
      let h = (Math.imul(a | 0, 374761393) + Math.imul(b | 0, 668265263)) | 0;
      h = Math.imul(h ^ (h >>> 13), 1274126177);
      return ((h ^ (h >>> 16)) >>> 0) / 4294967296;
    };
    const vnoise = (x, z) => {
      const ix = Math.floor(x), iz = Math.floor(z), fx = x - ix, fz = z - iz;
      const sx = fx * fx * (3 - 2 * fx), sz = fz * fz * (3 - 2 * fz);
      const a = hash(ix, iz), b = hash(ix + 1, iz), c = hash(ix, iz + 1), d = hash(ix + 1, iz + 1);
      return a + (b - a) * sx + (c - a) * sz + (a - b - c + d) * sx * sz;
    };
    const clamp01 = v => Math.max(0, Math.min(1, v));
    const mixc = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
    const shade = (c, k) => [clamp01(c[0] * k), clamp01(c[1] * k), clamp01(c[2] * k)];
    const sub3 = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
    const cross3 = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
    const dot3 = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
    const norm3 = a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };

    // Quads and triangles whose winding is fixed up against a hint direction, so normals always point where intended.
    // nrm (optional) is a custom shading normal: the plinth walls use it to bend their lighting upwards, because a vertical
    // face turned away from the sun only ever receives a trickle of ambient light and would otherwise read as black.
    const Q = (a, b, c, d, col, e, hint, nrm) => {
      const flip = hint && dot3(cross3(sub3(b, a), sub3(c, a)), hint) < 0, p = flip ? [a, d, c, b] : [a, b, c, d];
      if (nrm) { main.pushTri(p[0], p[1], p[2], col, e || 0, -1, nrm); main.pushTri(p[0], p[2], p[3], col, e || 0, -1, nrm); }
      else main.pushQuad(p[0], p[1], p[2], p[3], col, e || 0, -1);
    };
    const T = (a, b, c, col, e, hint, nrm) => {
      if (hint && dot3(cross3(sub3(b, a), sub3(c, a)), hint) < 0) main.pushTri(a, c, b, col, e || 0, -1, nrm);
      else main.pushTri(a, b, c, col, e || 0, -1, nrm);
    };
    const UP = [0, 1, 0];
    const flat = (x0, x1, z0, z1, y, col, e) => Q([x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0], col, e, UP);
    const box = (cx, cy, cz, sx, sy, sz, col, e, rot) => main.addBox(cx, cy, cz, sx, sy, sz, col, e || 0, -1, rot || 0);
    const slab = (x0, x1, z0, z1, y0, y1, col, e) => box((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, x1 - x0, y1 - y0, z1 - z0, col, e);
    // Oriented box from three unit axes and half extents.
    const obox = (c, ax, ay, az, hx, hy, hz, col, e) => {
      const ax3 = [ax, ay, az], hh = [hx, hy, hz];
      const P = (sx, sy, sz) => [
        c[0] + ax[0] * hx * sx + ay[0] * hy * sy + az[0] * hz * sz,
        c[1] + ax[1] * hx * sx + ay[1] * hy * sy + az[1] * hz * sz,
        c[2] + ax[2] * hx * sx + ay[2] * hy * sy + az[2] * hz * sz];
      for (let i = 0; i < 3; i++) {
        for (const s of [-1, 1]) {
          const j = (i + 1) % 3, k = (i + 2) % 3;
          const mk = (a, b) => { const v = [0, 0, 0]; v[i] = s; v[j] = a; v[k] = b; return P(v[0], v[1], v[2]); };
          Q(mk(-1, -1), mk(1, -1), mk(1, 1), mk(-1, 1), col, e, [ax3[i][0] * s, ax3[i][1] * s, ax3[i][2] * s]);
        }
      }
      return hh;
    };
    // A beam between two points (width across, height up), like a rail or a deck segment.
    const beam = (p0, p1, w, h, col, e, overlap) => {
      const d = sub3(p1, p0), len = Math.hypot(d[0], d[1], d[2]) || 1e-6;
      const ax = [d[0] / len, d[1] / len, d[2] / len];
      let side = cross3([0, 1, 0], ax);
      if (Math.hypot(side[0], side[1], side[2]) < 1e-4) side = [1, 0, 0];
      side = norm3(side);
      const up = norm3(cross3(ax, side));
      obox([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2], ax, up, side, len / 2 + (overlap || 0), h / 2, w / 2, col, e);
    };
    // Faceted organic blob with per-vertex jitter and a light-to-dark vertical tone, used for crowns, bushes and wool.
    const lump = (cx, cy, cz, rx, ry, rz, rings, segs, col, jit, seed) => {
      const pt = (i, j) => {
        const v = (i / rings) * PI, u = (j % segs) / segs * TAU;
        const k = (i === 0 || i === rings) ? 1 : 1 + jit * (hash(seed + i * 13, j % segs + 5) - 0.5) * 2;
        return [cx + Math.sin(v) * Math.cos(u) * rx * k, cy + Math.cos(v) * ry * (i === 0 || i === rings ? 1 : k), cz + Math.sin(v) * Math.sin(u) * rz * k];
      };
      for (let i = 0; i < rings; i++) {
        for (let j = 0; j < segs; j++) {
          const a = pt(i, j), b = pt(i + 1, j), c = pt(i + 1, j + 1), d = pt(i, j + 1);
          const tone = (f, y) => shade(col, 0.80 + 0.26 * clamp01((y - (cy - ry)) / (2 * ry)) + (hash(seed + i * 31 + j * 7, f) - 0.5) * 0.08);
          const hint = (p, q, r) => [(p[0] + q[0] + r[0]) / 3 - cx, (p[1] + q[1] + r[1]) / 3 - cy, (p[2] + q[2] + r[2]) / 3 - cz];
          if (i > 0) T(a, d, c, tone(1, (a[1] + d[1] + c[1]) / 3), 0, hint(a, d, c));
          if (i < rings - 1) T(a, c, b, tone(2, (a[1] + c[1] + b[1]) / 3), 0, hint(a, c, b));
        }
      }
    };
    // Disc polygon in an arbitrary plane: centre, two plane axes (unit), radius, with a facing hint.
    const disc = (c, u, v, r, segs, col, e, hint) => {
      for (let i = 0; i < segs; i++) {
        const a0 = i / segs * TAU, a1 = (i + 1) / segs * TAU;
        const p = [c[0] + (u[0] * Math.cos(a0) + v[0] * Math.sin(a0)) * r, c[1] + (u[1] * Math.cos(a0) + v[1] * Math.sin(a0)) * r, c[2] + (u[2] * Math.cos(a0) + v[2] * Math.sin(a0)) * r];
        const q = [c[0] + (u[0] * Math.cos(a1) + v[0] * Math.sin(a1)) * r, c[1] + (u[1] * Math.cos(a1) + v[1] * Math.sin(a1)) * r, c[2] + (u[2] * Math.cos(a1) + v[2] * Math.sin(a1)) * r];
        T(c, p, q, col, e, hint);
      }
    };
    // Flat irregular blob lying on the ground (a triangle fan), for meadow patches, lawns and pond water.
    const blob = (cx, cz, rx, rz, y, col, seed, wob, segs, rot, e) => {
      const n = segs || 14, pts = [];
      for (let i = 0; i < n; i++) {
        const a = i / n * TAU, k = 1 + (wob === undefined ? 0.22 : wob) * (vnoise(Math.cos(a) * 1.7 + seed, Math.sin(a) * 1.7 + seed * 0.37) - 0.5) * 2;
        const lx = Math.cos(a) * rx * k, lz = Math.sin(a) * rz * k, c = Math.cos(rot || 0), s = Math.sin(rot || 0);
        pts.push([cx + lx * c - lz * s, y, cz + lx * s + lz * c]);
      }
      for (let i = 0; i < n; i++) T([cx, y, cz], pts[i], pts[(i + 1) % n], col, e || 0, UP);
      return pts;
    };
    // Axis-aligned run helper: split [a, b] around cut intervals.
    const runs = (a, b, cuts) => {
      let out = [[a, b]];
      for (const [c0, c1] of cuts || []) {
        const nxt = [];
        for (const [r0, r1] of out) {
          if (c1 <= r0 || c0 >= r1) { nxt.push([r0, r1]); continue; }
          if (c0 > r0) nxt.push([r0, c0]);
          if (c1 < r1) nxt.push([c1, r1]);
        }
        out = nxt;
      }
      return out;
    };
    const bridgeCuts = (pad) => BRIDGE_X.map((bx, i) => [bx - BRIDGE_W[i] / 2 - (pad || 0), bx + BRIDGE_W[i] / 2 + (pad || 0)]);
    const BRIDGE_W = [2.3, 3.5, 2.1];
    const nearBridgeX = (x, pad) => BRIDGE_X.some((bx, i) => Math.abs(x - bx) < BRIDGE_W[i] / 2 + pad);

    // Placement bookkeeping. api.clear() scans every claim, so one occupancy grid is built from it up front and then kept up
    // to date with this module's own claims (claimMine). Cells are 0.75 units; a query tests the cells its disc touches.
    const GC = 0.75, GNX = Math.ceil(W / GC), GNZ = Math.ceil(D / GC);
    const gridFree = new Uint8Array(GNX * GNZ);
    // Hierarchical fill: a disc around a whole 6 x 6 (then 3 x 3) block of cells that api.clear() accepts means every cell in it is
    // free; only blocks that straddle a road, canal, zone or claim are split further, down to single cells.
    const fillBlock = (i0, i1, j0, j1) => {
      const ni = i1 - i0, nj = j1 - j0;
      if (ni === 1 && nj === 1) { gridFree[i0 * GNZ + j0] = api.clear(-W2 + (i0 + 0.5) * GC, -D2 + (j0 + 0.5) * GC, 0.38) ? 1 : 0; return; }
      const R = Math.hypot(ni - 1, nj - 1) / 2 * GC + 0.38;
      if (api.clear(-W2 + (i0 + i1) / 2 * GC, -D2 + (j0 + j1) / 2 * GC, R)) {
        for (let i = i0; i < i1; i++) for (let j = j0; j < j1; j++) gridFree[i * GNZ + j] = 1;
        return;
      }
      const step = ni > 3 || nj > 3 ? 3 : 1;
      for (let i = i0; i < i1; i += step) for (let j = j0; j < j1; j += step) fillBlock(i, Math.min(i + step, i1), j, Math.min(j + step, j1));
    };
    for (let bi = 0; bi < GNX; bi += 6) for (let bj = 0; bj < GNZ; bj += 6) fillBlock(bi, Math.min(bi + 6, GNX), bj, Math.min(bj + 6, GNZ));
    const fastClear = (x, z, r) => {
      const i0 = Math.floor((x - r + W2) / GC), i1 = Math.floor((x + r + W2) / GC), j0 = Math.floor((z - r + D2) / GC), j1 = Math.floor((z + r + D2) / GC);
      for (let i = i0; i <= i1; i++) {
        for (let j = j0; j <= j1; j++) {
          if (i < 0 || j < 0 || i >= GNX || j >= GNZ || !gridFree[i * GNZ + j]) return false;
        }
      }
      return true;
    };
    const claimMine = (x, z, r) => {
      api.claim(x, z, r);
      const i0 = Math.max(0, Math.floor((x - r + W2) / GC)), i1 = Math.min(GNX - 1, Math.floor((x + r + W2) / GC)), j0 = Math.max(0, Math.floor((z - r + D2) / GC)), j1 = Math.min(GNZ - 1, Math.floor((z + r + D2) / GC));
      for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) {
        if (Math.hypot(-W2 + (i + 0.5) * GC - x, -D2 + (j + 0.5) * GC - z) < r + 0.2) gridFree[i * GNZ + j] = 0;
      }
    };
    const claimRect = (x0, x1, z0, z1, pad) => {
      const p = pad || 0, step = 1.8, r = step * 0.78;
      for (let x = x0 - p + step / 2; x < x1 + p; x += step) {
        for (let z = z0 - p + step / 2; z < z1 + p; z += step) claimMine(x, z, r);
      }
    };
    const rectFree = (x0, x1, z0, z1, rr) => {
      const step = 1.6;
      const nxs = Math.max(1, Math.ceil((x1 - x0) / step)), nzs = Math.max(1, Math.ceil((z1 - z0) / step));
      for (let a = 0; a <= nxs; a++) for (let b = 0; b <= nzs; b++) if (!fastClear(x0 + (x1 - x0) * a / nxs, z0 + (z1 - z0) * b / nzs, rr)) return false;
      return true;
    };

    // ------------------------------------------------------------------ palette
    const GRASS = C.grass;
    const COL = {
      lip: [0.40, 0.62, 0.29], lipTop: [0.47, 0.68, 0.33],
      bankGrass: [0.40, 0.60, 0.30], mud: [0.45, 0.37, 0.26],
      asphalt: C.road, kerb: [0.82, 0.81, 0.77], kerb2: [0.75, 0.74, 0.71], walk: [0.80, 0.78, 0.72], walk2: [0.74, 0.72, 0.67],
      bike: [0.80, 0.35, 0.30], bike2: [0.76, 0.31, 0.27], mark: C.mark, shoulder: [0.66, 0.62, 0.52],
      waterDeep: [0.17, 0.43, 0.63], water: [0.23, 0.53, 0.73], waterLight: [0.37, 0.67, 0.81], foam: [0.80, 0.92, 0.96],
      brick: [0.66, 0.36, 0.28], brick2: [0.58, 0.31, 0.25], stone: [0.66, 0.64, 0.60], stoneLight: [0.80, 0.78, 0.74],
      wood: [0.62, 0.44, 0.28], wood2: [0.55, 0.38, 0.24], woodDark: [0.40, 0.28, 0.19],
      white: [0.93, 0.92, 0.88], steel: [0.36, 0.40, 0.46], steelLight: [0.55, 0.60, 0.66],
      lampGlow: [1.0, 0.86, 0.58]
    };
    const STRATA = [
      [0.0, -0.30, [0.40, 0.62, 0.29]],
      [-0.30, -0.85, [0.38, 0.27, 0.19]],
      [-0.85, -1.60, [0.60, 0.43, 0.28]],
      [-1.60, -2.30, [0.83, 0.71, 0.49]],
      [-2.30, -3.00, [0.33, 0.28, 0.25]],
      [-3.00, -3.70, [0.48, 0.48, 0.53]]
    ];

    // ------------------------------------------------------------------ 1. terrain: ground, trenches, plinth walls
    const CANAL = { top: 1.9, bed: 1.2 }, DITCH = { top: 1.7, bed: 1.0 };
    const wm = (h, run) => h - run * (-WL) / (-BED);               // bank half width at the water level
    const MAIN_W = wm(CANAL.top, CANAL.top - CANAL.bed), SEC_W = wm(DITCH.top, DITCH.top - DITCH.bed);  // 1.48 and 1.28
    const mAt = (h, run, y) => h - run * (-y) / (-BED);
    const cN = CZ - CANAL.top, cS = CZ + CANAL.top;                 // ground edges of the main canal
    const dW = C2X - DITCH.top, dE = C2X + DITCH.top;               // ground edges of the second canal
    const waterTopN = CZ - MAIN_W;                                   // where the second canal's water meets the main one
    // Ground in three pieces, so the trenches stay open.
    flat(-W2, dW, -D2, cN, 0, GRASS);
    flat(dE, W2, -D2, cN, 0, GRASS);
    flat(-W2, W2, cS, D2, 0, GRASS);

    // Banks: two strips per side (grass slope, then wet mud just above the water).
    const bankStrip = (axis, c, run, topH, a, b, sgn) => {
      const y1 = -0.18, y2 = WL;
      const m0 = topH, m1 = mAt(topH, run, y1), m2 = mAt(topH, run, y2);
      const P = (s, m, y) => axis === 'x' ? [s, y, c + sgn * m] : [c + sgn * m, y, s];
      Q(P(a, m0, 0), P(b, m0, 0), P(b, m1, y1), P(a, m1, y1), COL.bankGrass, 0, [0, 1, 0]);
      Q(P(a, m1, y1), P(b, m1, y1), P(b, m2, y2), P(a, m2, y2), COL.mud, 0, [0, 1, 0]);
    };
    const xCuts = bridgeCuts(0.0).concat([[dW, dE]]);
    for (const [a, b] of runs(-W2, W2, xCuts)) { bankStrip('x', CZ, CANAL.top - CANAL.bed, CANAL.top, a, b, -1); }
    for (const [a, b] of runs(-W2, W2, bridgeCuts(0.0))) { bankStrip('x', CZ, CANAL.top - CANAL.bed, CANAL.top, a, b, 1); }
    for (const sg of [-1, 1]) bankStrip('z', C2X, DITCH.top - DITCH.bed, DITCH.top, -D2, waterTopN, sg);
    // Corner wedges where the second canal enters the main one.
    for (const sg of [-1, 1]) {
      const xe = C2X + sg * DITCH.top, xw = C2X + sg * SEC_W;
      T([xe, 0, cN], [xe, 0, waterTopN], [xe, WL, waterTopN], COL.bankGrass, 0, [sg, 0, 0], norm3([sg * 0.25, 0.5, 0.82]));    // shaded as a sunlit slope
      T([xe, 0, waterTopN], [xe, WL, waterTopN], [xw, WL, waterTopN], COL.mud, 0, [0, 0, 1]);
    }
    // Water: a deeper centre strip, lighter shallows at both banks, and a few flow streaks.
    const waterBand = (axis, c, half, a, b, y, col, e) => {
      if (axis === 'x') flat(a, b, c - half, c + half, y, col, e); else flat(c - half, c + half, a, b, y, col, e);
    };
    waterBand('x', CZ, MAIN_W, -W2, W2, WL, COL.waterLight, 0.10);
    waterBand('x', CZ, MAIN_W * 0.78, -W2, W2, WL + 0.02, COL.water, 0.10);
    waterBand('x', CZ, MAIN_W * 0.44, -W2, W2, WL + 0.04, COL.waterDeep, 0.10);
    waterBand('z', C2X, SEC_W, -D2, waterTopN, WL, COL.waterLight, 0.10);
    waterBand('z', C2X, SEC_W * 0.74, -D2, waterTopN, WL + 0.02, COL.water, 0.10);
    waterBand('z', C2X, SEC_W * 0.38, -D2, waterTopN, WL + 0.04, COL.waterDeep, 0.10);
    // Ripples: short, pale-blue streaks (never white, so they cannot read as road markings), mostly in staggered pairs.
    const RIPPLE = [0.50, 0.76, 0.87];
    for (let i = 0; i < 40; i++) {
      const x = -W2 + 3 + (i / 40) * (W - 6) + (hash(i, 3) - 0.5) * 2.4, len = 0.45 + hash(i, 5) * 1.0, off = (hash(i, 9) - 0.5) * 1.5;
      if (nearBridgeX(x, 1.8) || (x > dW - 2 && x < dE + 2)) continue;
      slab(x - len / 2, x + len / 2, CZ + off - 0.022, CZ + off + 0.022, WL + 0.06, WL + 0.072, RIPPLE, 0.06);
      if (hash(i, 11) > 0.4) slab(x + len * 0.35, x + len * 0.35 + len * 0.6, CZ + off + 0.26 - 0.018, CZ + off + 0.26 + 0.018, WL + 0.06, WL + 0.072, RIPPLE, 0.06);
    }
    for (let i = 0; i < 12; i++) {
      const z = -D2 + 4 + (i / 12) * (D2 + CZ - 8) + (hash(i, 13) - 0.5) * 2, len = 0.45 + hash(i, 15) * 0.9, off = (hash(i, 19) - 0.5) * 1.0;
      slab(C2X + off - 0.022, C2X + off + 0.022, z - len / 2, z + len / 2, WL + 0.06, WL + 0.072, RIPPLE, 0.06);
    }

    // Plinth walls: layered strata with per-segment jitter, a hanging grass lip, and the canal cross-sections where the
    // trenches leave the map. Wall points are written in (s along the edge, d outward, y) and mapped per side. Corners are
    // mitred (every wall uses the same fixed offsets in its two corner segments) and the ends that meet a canal are capped.
    const SIDES = {
      W: { f: (s, d, y) => [-W2 - d, y, s], n: [-1, 0, 0], al: [0, 0, 1], len: D2, k: 1.0 },
      E: { f: (s, d, y) => [W2 + d, y, s], n: [1, 0, 0], al: [0, 0, 1], len: D2, k: 0.92 },
      N: { f: (s, d, y) => [s, y, -D2 - d], n: [0, 0, -1], al: [1, 0, 0], len: W2, k: 0.96 },
      S: { f: (s, d, y) => [s, y, D2 + d], n: [0, 0, 1], al: [1, 0, 0], len: W2, k: 1.0 }
    };
    // Bent shading normals: tilted up for more sky light, and turned away from the midday sun (which stands south) so that the
    // sun term stays at zero and these faces never pick up the shadow map's self-shadowing of the ground above them.
    for (const key of ['W', 'E', 'N']) { const n = SIDES[key].n; SIDES[key].bent = norm3([n[0] * 0.7, 0.30, -0.64 + n[2] * 0.36]); }
    // The sky-lit faces away from the sun stay dim whatever their colour, so the W, E and N faces are lifted: the colour is
    // scaled so its brightest channel rises towards 1 (hue kept, layer contrast kept), the S face keeps its natural tone.
    const wallTone = (key, c, jit) => {
      if (key === 'S') return shade(c, jit);
      const m = Math.max(c[0], c[1], c[2]) || 1, t = Math.min(1, 0.62 + 0.9 * m) * SIDES[key].k;
      return shade([c[0] / m * t, c[1] / m * t, c[2] / m * t], jit);
    };
    const CORNER_OFF = STRATA.map((_, j) => j === 0 ? 0.15 : 0.03 + 0.012 * (j % 3));
    const wallRun = (key, a, b, corner0, corner1) => {
      const sd = SIDES[key], f = sd.f, seed = key.charCodeAt(0) * 17;
      const n = Math.max(1, Math.round((b - a) / 5.0));
      let prevOff = null;
      for (let i = 0; i < n; i++) {
        const first = i === 0, last = i === n - 1, c0 = first && corner0, c1 = last && corner1;
        const s0 = a + (b - a) * i / n, s1 = a + (b - a) * (i + 1) / n;
        const yb = [0];
        for (let j = 1; j < STRATA.length; j++) yb.push(STRATA[j][0] + (hash(seed + i, j * 7) - 0.5) * 0.22);
        yb.push(STRATA[STRATA.length - 1][1]);
        yb[1] = -0.26 - hash(seed + i, 90) * 0.10;
        const offs = STRATA.map((_, j) => (c0 || c1) ? CORNER_OFF[j] : (j === 0 ? 0.10 + 0.07 * hash(seed + i, 71) : 0.035 * hash(seed + i, 40 + j)));
        for (let j = 0; j < STRATA.length; j++) {
          const o = offs[j], yT = yb[j], yB = yb[j + 1], above = j === 0 ? 0 : offs[j - 1];
          const e0 = c0 ? o : 0, e1 = c1 ? o : 0;                    // mitre extension at a map corner
          const tone = wallTone(key, STRATA[j][2], 0.94 + 0.12 * hash(seed + i, 20 + j));
          Q(f(s0 - e0, o, yB), f(s1 + e1, o, yB), f(s1 + e1, o, yT), f(s0 - e0, o, yT), tone, 0, sd.n, sd.bent);
          // step faces against the neighbouring segment (only the overhang past the map edge d > 0)
          if (prevOff) {
            const po = prevOff[j];
            if (Math.abs(po - o) > 0.004) {
              const lo = Math.min(po, o), hi = Math.max(po, o);
              Q(f(s0, lo, yB), f(s0, hi, yB), f(s0, hi, yT), f(s0, lo, yT), shade(tone, 0.8), 0, po > o ? sd.al : [-sd.al[0], -sd.al[1], -sd.al[2]]);
            }
          }
          // end caps where the run meets a canal cross-section (the overhang would otherwise be open)
          if (first && !corner0 && o > 0.004) Q(f(s0, 0, yB), f(s0, o, yB), f(s0, o, yT), f(s0, 0, yT), shade(tone, 0.8), 0, [-sd.al[0], -sd.al[1], -sd.al[2]]);
          if (last && !corner1 && o > 0.004) Q(f(s1, 0, yB), f(s1, o, yB), f(s1, o, yT), f(s1, 0, yT), shade(tone, 0.8), 0, sd.al);
          // ledge on top of the layer where it sticks out beyond the one above (mitred trapezoid at corners)
          if (j === 0 || o > above + 0.004) {
            const col = j === 0 ? COL.lipTop : shade(tone, 0.62);
            Q(f(s0 - (c0 ? above : 0), above, yT), f(s1 + (c1 ? above : 0), above, yT), f(s1 + e1, o, yT), f(s0 - e0, o, yT), col, 0, UP);
          }
          // stones and roots in the strata
          if (j >= 2 && !c0 && !c1 && hash(seed + i, 200 + j) > 0.45) {
            const m = (s0 + s1) / 2 + (hash(seed + i, 300 + j) - 0.5) * 3.0, yy = yB + (yT - yB) * (0.25 + 0.5 * hash(seed + i, 400 + j));
            const sz = 0.16 + 0.22 * hash(seed + i, 500 + j), c = f(m, o + 0.02, yy);
            const stone = wallTone(key, j % 2 ? [0.62, 0.60, 0.57] : [0.50, 0.38, 0.28], 0.9 + 0.2 * hash(seed + i, 600 + j));
            obox(c, sd.al, UP, sd.n, sz * 0.9, sz * 0.45, 0.06, stone, 0);
          }
        }
        prevOff = offs;
      }
    };
    const section = (key, c, hTop, hBed) => {          // canal cross-section at the map edge
      const f = SIDES[key].f, n = SIDES[key].n, run = hTop - hBed, wl = mAt(hTop, run, WL), d = 0.0;
      const tone = wallTone(key, STRATA[1][2], 1.0), yS = STRATA[1][1];
      const quad = (s0, y0, s1, y1, s2, y2, s3, y3, col, e) => Q(f(s0, d, y0), f(s1, d, y1), f(s2, d, y2), f(s3, d, y3), col, e, n, SIDES[key].bent);
      quad(c - hTop, yS, c - wl, yS, c - wl, WL, c - hTop, WL, tone);                    // left soil block under the lip
      quad(c - wl, yS, c - hBed, yS, c - hBed, BED, c - wl, WL, tone);                   // left slope soil
      quad(c - hBed, yS, c + hBed, yS, c + hBed, BED, c - hBed, BED, tone);              // under the bed
      quad(c + hBed, yS, c + wl, yS, c + wl, WL, c + hBed, BED, tone);
      quad(c + wl, yS, c + hTop, yS, c + hTop, WL, c + wl, WL, tone);
      T(f(c - hTop, d, 0), f(c - hTop, d, WL), f(c - wl, d, WL), COL.bankGrass, 0, n, SIDES[key].bent);   // grass wedge of the bank
      T(f(c + hTop, d, 0), f(c + wl, d, WL), f(c + hTop, d, WL), COL.bankGrass, 0, n, SIDES[key].bent);
      quad(c - wl, WL, c + wl, WL, c + hBed, BED, c - hBed, BED, COL.water, 0.10);       // water section
    };
    // west and east faces: split around the main canal; north face: around the second canal; south face is whole.
    wallRun('W', -D2, cN, true, false); wallRun('W', cS, D2, false, true);
    wallRun('E', -D2, cN, true, false); wallRun('E', cS, D2, false, true);
    wallRun('N', -W2, dW, true, false); wallRun('N', dE, W2, false, true);
    wallRun('S', -W2, W2, true, true);
    section('W', CZ, CANAL.top, CANAL.bed); section('E', CZ, CANAL.top, CANAL.bed); section('N', C2X, DITCH.top, DITCH.bed);
    // the canal section needs the deep strata below the trench too: lower layers run across it
    for (const key of ['W', 'E']) {
      for (let j = 2; j < STRATA.length; j++) {
        const f = SIDES[key].f;
        Q(f(cN, 0, STRATA[j][1]), f(cS, 0, STRATA[j][1]), f(cS, 0, STRATA[j][0]), f(cN, 0, STRATA[j][0]), wallTone(key, STRATA[j][2], 1.0), 0, SIDES[key].n, SIDES[key].bent);
      }
    }
    for (let j = 2; j < STRATA.length; j++) {
      const f = SIDES.N.f;
      Q(f(dW, 0, STRATA[j][1]), f(dE, 0, STRATA[j][1]), f(dE, 0, STRATA[j][0]), f(dW, 0, STRATA[j][0]), wallTone('N', STRATA[j][2], 1.0), 0, SIDES.N.n, SIDES.N.bent);
    }
    // underside (never seen, but keeps the solid closed)
    Q([-W2, -3.7, D2], [W2, -3.7, D2], [W2, -3.7, -D2], [-W2, -3.7, -D2], [0.3, 0.3, 0.32], 0, [0, -1, 0]);

    // ------------------------------------------------------------------ 2. bridges over the main canal
    // Arched decks built from chord beams: pedestrian arch with white railings, a brick-parapet road bridge, a timber bridge.
    const archBridge = (bx, w, style) => {
      const N = 8, Lh = 2.5;
      const yEnd = style === 'road' ? 0.06 : 0.09, yPk = style === 'road' ? 0.34 : (style === 'wood' ? 0.40 : 0.52);
      const prof = t => yEnd + (yPk - yEnd) * (1 - t * t);
      const pt = (i, x, dy) => { const t = -1 + 2 * i / N; return [x, prof(t) + (dy || 0), CZ + t * Lh]; };
      // brick abutments with stone coping on both banks
      for (const [z0, z1] of [[cN, CZ - CANAL.bed], [CZ + CANAL.bed, cS]]) {
        slab(bx - w / 2 - 0.03, bx + w / 2 + 0.03, z0, z1, BED, -0.02, COL.brick);
        slab(bx - w / 2 - 0.03, bx + w / 2 + 0.03, z0, z1, -0.02, 0.0, COL.stoneLight);
      }
      const deckCol = style === 'wood' ? COL.woodDark : COL.stone;
      const th = style === 'wood' ? 0.18 : 0.22;
      for (let i = 0; i < N; i++) {
        const a = pt(i, bx, -0.04 - th / 2), b = pt(i + 1, bx, -0.04 - th / 2);
        beam(a, b, w, th, deckCol, 0, 0.03);
        const top = (x0, x1, col) => { const xc = bx + (x0 + x1) / 2; beam(pt(i, xc, -0.025), pt(i + 1, xc, -0.025), x1 - x0, 0.05, col, 0, 0.025); };
        if (style === 'road') {
          top(-w / 2 + 0.16, -w / 2 + 0.16 + 0.66, COL.bike); top(-w / 2 + 0.82, w / 2 - 0.82, COL.asphalt); top(w / 2 - 0.82, w / 2 - 0.16, COL.bike);
          if (i % 2 === 0) { const xc = bx; beam(pt(i, xc, -0.0), pt(i + 1, xc, -0.0), 0.05, 0.02, COL.mark, 0.1, 0.0); }
        } else if (style === 'wood') {
          top(-w / 2 + 0.1, w / 2 - 0.1, i % 2 ? COL.wood : COL.wood2);
        } else {
          top(-w / 2 + 0.12, w / 2 - 0.12, i % 2 ? COL.stoneLight : COL.walk);
        }
      }
      const side = (sg) => {
        const xs = bx + sg * (w / 2 - (style === 'road' ? 0.08 : 0.07));
        if (style === 'road') {
          for (let i = 0; i < N; i++) {
            beam(pt(i, xs, 0.17), pt(i + 1, xs, 0.17), 0.16, 0.34, COL.brick, 0, 0.03);
            beam(pt(i, xs, 0.36), pt(i + 1, xs, 0.36), 0.22, 0.05, COL.stoneLight, 0, 0.03);
          }
          for (const i of [0, N]) { const p = pt(i, xs, 0.24); box(p[0], p[1], p[2], 0.26, 0.5, 0.26, COL.stone); box(p[0], p[1] + 0.29, p[2], 0.30, 0.06, 0.30, COL.stoneLight); box(p[0], p[1] + 0.36, p[2], 0.10, 0.10, 0.10, COL.lampGlow, 0.9); }
        } else {
          const pc = style === 'wood' ? COL.woodDark : COL.white, rc = style === 'wood' ? COL.wood : COL.white;
          for (let i = 0; i <= N; i += 1) { const p = pt(i, xs, 0.20); box(p[0], p[1], p[2], 0.08, 0.40, 0.08, pc); }
          for (let i = 0; i < N; i++) {
            beam(pt(i, xs, 0.42), pt(i + 1, xs, 0.42), 0.09, 0.05, rc, 0, 0.03);
            beam(pt(i, xs, 0.20), pt(i + 1, xs, 0.20), 0.05, 0.03, rc, 0, 0.03);
          }
          for (const i of [0, N]) { const p = pt(i, xs, 0.48); box(p[0], p[1], p[2], 0.12, 0.12, 0.12, COL.lampGlow, 0.85); }
        }
      };
      side(-1); side(1);
    };
    // each bridge: x, deck width, style
    archBridge(BRIDGE_X[0], BRIDGE_W[0], 'arch');
    archBridge(BRIDGE_X[1], BRIDGE_W[1], 'road');
    archBridge(BRIDGE_X[2], BRIDGE_W[2], 'wood');

    // ------------------------------------------------------------------ 3. roads: kerbs, sidewalks, red bike paths, markings
    const Y_ROAD = 0.06, Y_MARK = 0.08, Y_KERB = 0.15, Y_WALK = 0.10, Y_BIKE = 0.045;
    const HZ0 = HW - 1.3, HZ1 = HW + 1.3, TZ0 = TZ - 0.5, TZ1 = TZ + 0.5, NHW = 0.9;
    const tileX = (x0, x1, z0, z1, y, cols, len) => {
      const n = Math.max(1, Math.round((x1 - x0) / len));
      for (let i = 0; i < n; i++) {
        const a = x0 + (x1 - x0) * i / n, b = x0 + (x1 - x0) * (i + 1) / n, col = cols[i % cols.length];
        flat(a, b, z0, z1, y, col);
        Q([a, 0, z1], [b, 0, z1], [b, y, z1], [a, y, z1], shade(col, 0.9), 0, [0, 0, 1]);
        Q([b, 0, z0], [a, 0, z0], [a, y, z0], [b, y, z0], shade(col, 0.9), 0, [0, 0, -1]);
        if (i === 0) Q([a, 0, z0], [a, 0, z1], [a, y, z1], [a, y, z0], shade(col, 0.86), 0, [-1, 0, 0]);
        if (i === n - 1) Q([b, 0, z1], [b, 0, z0], [b, y, z0], [b, y, z1], shade(col, 0.86), 0, [1, 0, 0]);
      }
    };
    const tileZ = (x0, x1, z0, z1, y, cols, len) => {
      const n = Math.max(1, Math.round((z1 - z0) / len));
      for (let i = 0; i < n; i++) {
        const a = z0 + (z1 - z0) * i / n, b = z0 + (z1 - z0) * (i + 1) / n, col = cols[i % cols.length];
        flat(x0, x1, a, b, y, col);
        Q([x1, 0, a], [x1, 0, b], [x1, y, b], [x1, y, a], shade(col, 0.9), 0, [1, 0, 0]);
        Q([x0, 0, b], [x0, 0, a], [x0, y, a], [x0, y, b], shade(col, 0.9), 0, [-1, 0, 0]);
        if (i === 0) Q([x1, 0, a], [x0, 0, a], [x0, y, a], [x1, y, a], shade(col, 0.86), 0, [0, 0, -1]);
        if (i === n - 1) Q([x0, 0, b], [x1, 0, b], [x1, y, b], [x0, y, b], shade(col, 0.86), 0, [0, 0, 1]);
      }
    };
    // Marks lie on the roadway: top at Y_MARK, 0.02 above the asphalt.
    const markX = (x0, x1, z0, z1, col, e) => slab(x0, x1, z0, z1, Y_ROAD, Y_MARK, col, e === undefined ? 0.12 : e);
    const dashX = (z, x0, x1, len, pitch, w, cuts) => {
      for (const [a, b] of runs(x0, x1, cuts)) for (let x = a + 0.3; x + len <= b - 0.1; x += pitch) markX(x, x + len, z - w / 2, z + w / 2, COL.mark);
    };
    const dashZ = (x, z0, z1, len, pitch, w, cuts) => {
      for (const [a, b] of runs(z0, z1, cuts)) for (let z = a + 0.3; z + len <= b - 0.1; z += pitch) markX(x - w / 2, x + w / 2, z, z + len, COL.mark);
    };
    // zebra bars: long along the traffic direction, stacked across the crossing
    const zebraAcrossZ = (xc, z0, z1) => {                        // crossing over a road running along z (bars long in z)
      const n = 5, pitch = 0.34, w = 0.19;
      for (let i = 0; i < n; i++) markX(xc - ((n - 1) / 2 - i) * pitch - w / 2, xc - ((n - 1) / 2 - i) * pitch + w / 2, z0, z1, COL.mark);
    };
    const zebraAcrossX = (zc, x0, x1, n) => {                     // crossing over a road running along x (bars long in x)
      const pitch = 0.34, w = 0.19;
      for (let i = 0; i < n; i++) markX(x0, x1, zc - ((n - 1) / 2 - i) * pitch - w / 2, zc - ((n - 1) / 2 - i) * pitch + w / 2, COL.mark);
    };

    // Highway: asphalt, kerbs, red bike paths both sides, sidewalks, edge and centre lines, junction mouths.
    const hwN = [[NX - 1.75, NX + 1.75]], hwNk = [[NX - NHW, NX + NHW]], hwS = SIDE_X.map(sx => [sx - 0.8, sx + 0.8]);
    slab(-W2, W2, HZ0, HZ1, 0, Y_ROAD, COL.asphalt);
    for (const [a, b] of runs(-W2, W2, hwNk)) {
      tileX(a, b, HZ0 - 0.16, HZ0, Y_KERB, [COL.kerb, COL.kerb2], 2.0);
      tileX(a, b, HZ0 - 0.70, HZ0 - 0.16, Y_BIKE, [COL.bike, COL.bike2], 3.0);
    }
    for (const [a, b] of runs(-W2, W2, hwN)) tileX(a, b, HZ0 - 1.10, HZ0 - 0.70, Y_WALK, [COL.walk, COL.walk2], 1.6);
    for (const [a, b] of runs(-W2, W2, hwS)) {
      tileX(a, b, HZ1, HZ1 + 0.16, Y_KERB, [COL.kerb, COL.kerb2], 2.0);
      tileX(a, b, HZ1 + 0.16, HZ1 + 0.76, Y_BIKE, [COL.bike, COL.bike2], 3.0);
      tileX(a, b, HZ1 + 0.76, HZ1 + 1.10, Y_WALK, [COL.walk, COL.walk2], 1.6);
    }
    dashX(HW, -W2, W2, 1.3, 3.0, 0.07);
    for (const [a, b] of runs(-W2 + 0.2, W2 - 0.2, hwNk)) markX(a, b, HZ0 + 0.10, HZ0 + 0.16, COL.mark);
    for (const [a, b] of runs(-W2 + 0.2, W2 - 0.2, hwS)) markX(a, b, HZ1 - 0.16, HZ1 - 0.10, COL.mark);
    // zebra across the highway just east of the north road
    zebraAcrossX(HW, NX + 3.0, NX + 3.8, 7);
    // Town street: sidewalks, kerbs, red bike lanes on both sides, a narrow asphalt lane.
    const tsN = SIDE_X.map(sx => [sx - 0.8, sx + 0.8]);
    slab(-W2, W2, TZ0, TZ1, 0, Y_ROAD, COL.asphalt);
    for (const [a, b] of runs(-W2, W2, tsN)) {
      tileX(a, b, TZ - 1.85, TZ - 1.25, Y_WALK, [COL.walk, COL.walk2], 1.6);
      tileX(a, b, TZ - 1.25, TZ - 1.10, Y_KERB, [COL.kerb, COL.kerb2], 2.0);
      tileX(a, b, TZ - 1.10, TZ0, Y_BIKE, [COL.bike, COL.bike2], 3.0);
    }
    tileX(-W2, W2, TZ1, TZ + 1.10, Y_BIKE, [COL.bike, COL.bike2], 3.0);
    tileX(-W2, W2, TZ + 1.10, TZ + 1.25, Y_KERB, [COL.kerb, COL.kerb2], 2.0);
    tileX(-W2, W2, TZ + 1.25, TZ + 1.85, Y_WALK, [COL.walk, COL.walk2], 1.6);
    dashX(TZ, -W2, W2, 0.9, 2.2, 0.06);
    // Side streets between the highway and the town street.
    for (const sx of SIDE_X) {
      slab(sx - 0.8, sx + 0.8, HZ1, TZ0, 0, Y_ROAD, COL.asphalt);
      for (const sg of [-1, 1]) {
        const k0 = sg < 0 ? sx - 0.92 : sx + 0.80, k1 = sg < 0 ? sx - 0.80 : sx + 0.92, w0 = sg < 0 ? sx - 1.5 : sx + 0.92, w1 = sg < 0 ? sx - 0.92 : sx + 1.5;
        tileZ(k0, k1, HZ1 + 1.10, TZ - 1.85, Y_KERB, [COL.kerb, COL.kerb2], 2.0);
        tileZ(w0, w1, HZ1 + 1.10, TZ - 1.85, Y_WALK, [COL.walk, COL.walk2], 1.6);
      }
      dashZ(sx, HZ1 + 1.4, TZ - 1.9, 0.8, 1.6, 0.06);
      // bike-path crossings (red) and zebra on the sidewalk line at both junctions
      markX(sx - 0.8, sx + 0.8, HZ1 + 0.16, HZ1 + 0.76, COL.bike, 0.0);
      zebraAcrossZ(sx, HZ1 + 0.76, HZ1 + 1.10);
      markX(sx - 0.8, sx + 0.8, TZ - 1.10, TZ0, COL.bike, 0.0);
      zebraAcrossZ(sx, TZ - 1.85, TZ - 1.25);
    }
    // North road: asphalt with edge lines and a dashed centre, gravel shoulders and a red bike path on each side.
    const nRoad = (z0, z1, bikeEnd) => {
      slab(NX - NHW, NX + NHW, z0, z1, 0, Y_ROAD, COL.asphalt);
      for (const sg of [-1, 1]) {
        slab(NX + sg * NHW - (sg < 0 ? 0.25 : 0), NX + sg * NHW + (sg < 0 ? 0 : 0.25), z0, z1, 0, 0.035, COL.shoulder);
        const a = NX + sg * 1.15, b = NX + sg * 1.75;
        tileZ(Math.min(a, b), Math.max(a, b), z0, bikeEnd === undefined ? z1 : bikeEnd, Y_BIKE, [COL.bike, COL.bike2], 3.0);   // ends where it joins the highway bike path
        markX(NX + sg * 0.80 - 0.03, NX + sg * 0.80 + 0.03, z0, z1, COL.mark);
      }
      dashZ(NX, z0, z1, 0.8, 1.8, 0.07);
    };
    nRoad(-D2, CZ - 2.5);
    nRoad(CZ + 2.5, L.ringGap[0]);
    nRoad(L.ringGap[1], HZ0, HZ0 - 0.70);
    zebraAcrossZ(NX, HZ0 - 1.10, HZ0 - 0.70);
    markX(NX - NHW, NX + NHW, HZ0 - 0.70, HZ0 - 0.16, COL.bike, 0.0);
    // end-of-road bollards at the MS ring kiosk gap
    for (const [zz, sg] of [[L.ringGap[0], -1], [L.ringGap[1], 1]]) {
      for (const dx of [-0.7, -0.23, 0.23, 0.7]) {
        main.addCylinder(NX + dx, 0, zz + sg * 0.14, 0.05, 0.05, 0.28, 6, [0.92, 0.92, 0.9], 0);
        main.addCylinder(NX + dx, 0.18, zz + sg * 0.14, 0.052, 0.052, 0.06, 6, [0.86, 0.22, 0.2], 0);
      }
    }

    // ------------------------------------------------------------------ 4. street furniture: lamps, signs, benches, bins (bikes, boats and bus stops belong to the vehicles module)
    const sideAxes = a => ({ n: [Math.sin(a), 0, Math.cos(a)], u: [Math.cos(a), 0, -Math.sin(a)] });
    // Cobra-head highway lamp: pole on the south sidewalk with an arm over the kerb; the engine adds a warm light at x*1.45.
    const cobraLamp = (x, z, dirZ) => {
      const h = 2.30, y0 = Y_WALK;
      box(x, y0 + 0.05, z, 0.22, 0.10, 0.22, COL.steel);
      main.addCylinder(x, y0, z, 0.07, 0.045, h, 6, COL.steelLight);
      beam([x, y0 + h - 0.05, z], [x, y0 + h + 0.12, z + dirZ * 0.30], 0.05, 0.05, COL.steelLight, 0, 0.02);
      beam([x, y0 + h + 0.12, z + dirZ * 0.30], [x, y0 + h + 0.20, z + dirZ * 0.95], 0.05, 0.05, COL.steelLight, 0, 0.02);
      const hz = z + dirZ * 0.98;
      box(x, y0 + h + 0.20, hz, 0.19, 0.10, 0.40, COL.lampGlow, 0.95);
      box(x, y0 + h + 0.27, hz, 0.23, 0.04, 0.44, COL.steel);
      box(x, y0 + h + 0.20, hz - dirZ * 0.19, 0.12, 0.08, 0.05, COL.steel);
    };
    for (let x = 4.35 - 8.7 * 7; x <= W2 - 2; x += 8.7) cobraLamp(x, HZ1 + 0.93, -1);
    // Post lamps along the town street (alternating sides), with a warm lantern.
    const postLamp = (x, z, h) => {
      box(x, Y_WALK + 0.04, z, 0.16, 0.08, 0.16, COL.steel);
      main.addCylinder(x, Y_WALK, z, 0.045, 0.035, h, 6, COL.steel);
      box(x, Y_WALK + h + 0.03, z, 0.20, 0.05, 0.20, COL.steel);
      box(x, Y_WALK + h + 0.14, z, 0.14, 0.18, 0.14, COL.lampGlow, 0.9);
      box(x, Y_WALK + h + 0.26, z, 0.20, 0.05, 0.20, COL.steel);
    };
    // The vehicles module keeps the south pavement between x = -33 and -17 for its bus stop, shelter and bike racks.
    const busStopSpan = x => x > -33.5 && x < -16.5;
    for (let x = -W2 + 5, k = 0; x < W2 - 3; x += 7.2, k++) {
      if (SIDE_X.some(sx => Math.abs(x - sx) < 1.9)) continue;
      if (k % 2 === 0 && busStopSpan(x)) continue;
      postLamp(x, k % 2 ? TZ - 1.55 : TZ + 1.55, 1.45);
    }
    for (const sx of SIDE_X) for (const z of [32.6, 36.3]) postLamp(sx + (z > 34 ? 1.2 : -1.2), z, 1.35);
    // Traffic signs: pole + plate (round limit, give-way triangle, blue pedestrian-crossing square).
    const sign = (x, z, ang, kind, ph, yb) => {
      const { n, u } = sideAxes(ang), h = ph || 0.85, y0 = yb === undefined ? Y_WALK : yb;
      main.addCylinder(x, y0, z, 0.022, 0.022, h, 5, COL.steelLight);
      const c = [x, y0 + h + 0.12, z];
      const at = off => [c[0] + n[0] * off, c[1], c[2] + n[2] * off];
      const v = UP;
      if (kind === 'limit') {
        disc(at(0.012), u, v, 0.15, 12, [0.84, 0.15, 0.15], 0, n);
        disc(at(0.026), u, v, 0.108, 12, [0.97, 0.96, 0.92], 0, n);
        box(c[0] + n[0] * 0.036, c[1] + 0.01, c[2] + n[2] * 0.036, 0.05, 0.07, 0.05, [0.14, 0.14, 0.16], 0, ang);
      } else if (kind === 'yield') {
        const tri = (r, off, col) => { const p = [0, 1, 2].map(i => { const a = PI / 2 + i * TAU / 3; return [c[0] + n[0] * off + u[0] * Math.cos(a) * r, c[1] + Math.sin(a) * r * 1.0 - 0.02, c[2] + n[2] * off + u[2] * Math.cos(a) * r]; }); T(p[0], p[2], p[1], col, 0, n); };
        tri(0.24, 0.012, [0.84, 0.15, 0.15]); tri(0.16, 0.026, [0.97, 0.96, 0.92]);
      } else {
        Q([c[0] - u[0] * 0.14, c[1] - 0.14, c[2] - u[2] * 0.14], [c[0] + u[0] * 0.14, c[1] - 0.14, c[2] + u[2] * 0.14], [c[0] + u[0] * 0.14, c[1] + 0.14, c[2] + u[2] * 0.14], [c[0] - u[0] * 0.14, c[1] + 0.14, c[2] - u[2] * 0.14], [0.14, 0.38, 0.78], 0, n);
        const o = 0.014, tp = (a, b) => [c[0] + n[0] * o + u[0] * a, c[1] + b, c[2] + n[2] * o + u[2] * a];
        T(tp(-0.085, -0.075), tp(0.085, -0.075), tp(0, 0.085), [0.97, 0.96, 0.92], 0, n);
      }
      // back plate
      disc([c[0] - n[0] * 0.012, c[1], c[2] - n[2] * 0.012], u, v, kind === 'limit' ? 0.15 : 0.15, 8, COL.steel, 0, [-n[0], 0, -n[2]]);
    };
    sign(SIDE_X[0] + 1.25, HZ1 + 2.0, 0, 'yield', 0.8);
    sign(SIDE_X[1] - 1.25, HZ1 + 2.0, 0, 'yield', 0.8);
    sign(NX + 3.2, HZ0 - 0.9, PI, 'zebra', 0.8);
    sign(NX + 3.6, HZ1 + 0.93, 0, 'zebra', 0.8);
    sign(-46, HZ1 + 0.93, 0, 'limit', 0.85);
    sign(44, HZ0 - 0.9, PI, 'limit', 0.85);
    sign(-9, TZ - 1.55, 0, 'limit', 0.7);
    sign(36, TZ + 1.55, PI, 'limit', 0.7);
    // Benches (seat, back, legs) and bins.
    const bench = (x, z, ang, y0) => {
      const { n, u } = sideAxes(ang), y = y0 || 0;
      const P = (a, b, h) => [x + u[0] * a + n[0] * b, y + h, z + u[2] * a + n[2] * b];
      obox(P(0, 0, 0.19), u, UP, n, 0.32, 0.018, 0.115, COL.wood);
      obox(P(0, -0.12, 0.34), u, UP, n, 0.32, 0.085, 0.014, COL.wood2);
      for (const sg of [-1, 1]) obox(P(sg * 0.27, -0.01, 0.095), u, UP, n, 0.022, 0.095, 0.10, COL.steel);
    };
    const bin = (x, z) => { main.addCylinder(x, Y_WALK, z, 0.09, 0.11, 0.30, 7, [0.20, 0.42, 0.34]); main.addCylinder(x, Y_WALK + 0.30, z, 0.115, 0.115, 0.04, 7, COL.steel); };
    for (const x of [-16, -4, 28, 44]) bench(x, HZ0 - 0.90, 0, Y_WALK);
    for (const x of [-34, -9.5, 24, 49]) bench(x, TZ - 1.55, 0, Y_WALK);
    for (const x of [-3, 33, 47]) bench(x, TZ + 1.55, PI, Y_WALK);
    for (const x of [-18, 8, 40]) bin(x, TZ - 1.5);

    // Bike pictograms on the red paths.
    const bikeIcon = (x, z, dir) => {
      const y = Y_BIKE + 0.025, w = COL.white;
      main.addRing(x - 0.13 * dir, y, z, 0.05, 0.085, 8, w, 0, -1); main.addRing(x + 0.13 * dir, y, z, 0.05, 0.085, 8, w, 0, -1);
      slab(x - 0.13 * dir - 0.01, x + 0.02 * dir, z - 0.012, z + 0.012, y - 0.005, y + 0.005, w);
      slab(x + 0.02 * dir, x + 0.13 * dir, z - 0.012, z + 0.012, y - 0.005, y + 0.005, w);
      slab(x + 0.10 * dir - 0.012, x + 0.10 * dir + 0.012, z - 0.06, z + 0.06, y - 0.005, y + 0.005, w);
    };
    for (const x of [-52, -37, -13, 22, 36, 52]) { bikeIcon(x, HZ0 - 0.43, 1); }
    for (const x of [-46, -33, -10, 1, 28, 46, 55]) { bikeIcon(x, HZ1 + 0.46, -1); }
    // ------------------------------------------------------------------ 5. meadow tone patches on the ground
    const gp = api.rng(7701);
    const MEADOW = [[0.52, 0.70, 0.34], [0.41, 0.61, 0.31], [0.58, 0.71, 0.37], [0.46, 0.65, 0.30], [0.63, 0.69, 0.40], [0.37, 0.57, 0.30]];
    for (let i = 0; i < 90; i++) {
      const x = (gp() * 2 - 1) * (W2 - 6), z = (gp() * 2 - 1) * (D2 - 6), r = 2.8 + gp() * 5.4, k = 0.55 + gp() * 0.55;
      if (!api.clear(x, z, r * 1.3, { zones: false, links: false })) continue;
      const tone = MEADOW[Math.floor(gp() * MEADOW.length)];
      blob(x, z, r, r * k, 0.02, tone, i * 1.7 + 3, 0.32, 14, gp() * PI);
      if (gp() > 0.55) blob(x + (gp() - 0.5) * r * 0.5, z + (gp() - 0.5) * r * 0.4, r * 0.5, r * k * 0.5, 0.04, shade(tone, 1.07), i * 2.9 + 1, 0.3, 11, gp() * PI);
    }

    // ------------------------------------------------------------------ 8. vegetation library
    const LEAF = [[0.46, 0.67, 0.29], [0.35, 0.60, 0.27], [0.26, 0.50, 0.26], [0.51, 0.69, 0.31], [0.31, 0.56, 0.33], [0.41, 0.63, 0.26], [0.37, 0.53, 0.25], [0.29, 0.54, 0.30]];
    const SPRUCE = [[0.15, 0.39, 0.27], [0.19, 0.45, 0.30], [0.13, 0.34, 0.25], [0.17, 0.42, 0.30]];
    const AUTUMN = [[0.80, 0.58, 0.22], [0.74, 0.40, 0.21], [0.86, 0.70, 0.27]];
    const TRUNK = [0.47, 0.34, 0.23];
    // A little per-tree variation on top of the palette, so a row of the same species still reads as individuals.
    const varyLeaf = (c, seed) => { const k = 0.93 + 0.14 * hash(seed, 17), w = (hash(seed, 18) - 0.5) * 0.06; return [clamp01(c[0] * k + w), clamp01(c[1] * k), clamp01(c[2] * k - w)]; };
    const pickLeaf = seed => varyLeaf(LEAF[Math.floor(hash(seed, 11) * LEAF.length)], seed);
    const cone = (x, y0, z, r, h, segs, col, seed, ax, az) => {
      for (let i = 0; i < segs; i++) {
        const a0 = i / segs * TAU, a1 = (i + 1) / segs * TAU, am = (a0 + a1) / 2;
        const p0 = [x + Math.cos(a0) * r, y0, z + Math.sin(a0) * r], p1 = [x + Math.cos(a1) * r, y0, z + Math.sin(a1) * r];
        T(p0, p1, [x + (ax || 0), y0 + h, z + (az || 0)], shade(col, 0.92 + 0.14 * hash(seed + i, 7)), 0, [Math.cos(am), r / h, Math.sin(am)]);
      }
    };
    // Trunk with a root flare and optional branch stubs reaching into the crown (offsets from the trunk at 72% of its height).
    const trunk = (x, z, r, h, col, stubs) => {
      const c = col || TRUNK;
      main.addCylinder(x, 0, z, r * 1.55, r * 1.05, h * 0.22, 6, shade(c, 0.9), 0, -1);
      main.addCylinder(x, h * 0.22, z, r * 1.05, r * 0.72, h * 0.78, 6, c, 0, -1);
      for (const [dx, dy, dz] of stubs || []) beam([x, h * 0.72, z], [x + dx, h * 0.72 + dy, z + dz], r * 0.72, r * 0.72, shade(c, 1.05), 0, 0.0);
    };
    // Crown made of faceted lumps. Each part: [dx, dy, dz, rx, ry, rz, rings, segs, tone]; the whole crown leans a little.
    const crown = (x, z, y0, s, leaf, seed, parts, lean) => {
      const lx = (hash(seed, 31) - 0.5) * (lean || 0.2), lz = (hash(seed, 32) - 0.5) * (lean || 0.2);
      parts.forEach(([dx, dy, dz, rx, ry, rz, rings, segs, k], i) => {
        const hk = i ? 1 + 0.14 * (hash(seed, 40 + i) - 0.5) : 1;
        lump(x + (dx + lx * dy) * s, y0 + dy * s, z + (dz + lz * dy) * s, rx * s * hk, ry * s, rz * s * hk, rings, segs, shade(leaf, k), 0.14, seed + i * 7);
      });
    };
    const SPECIES = {
      round: { r: 0.95, draw: (x, z, s, seed) => {
        const leaf = pickLeaf(seed), h = 0.85 * s;
        trunk(x, z, 0.12 * s, h, null, [[0.28 * s, 0.34 * s, 0.1 * s], [-0.22 * s, 0.3 * s, -0.16 * s]]);
        crown(x, z, h, s, leaf, seed, [[0, 0.74, 0, 0.98, 0.84, 0.98, 4, 9, 1.0], [0.52, 0.44, 0.2, 0.54, 0.46, 0.54, 3, 7, 0.9], [-0.46, 0.52, -0.26, 0.5, 0.44, 0.5, 3, 7, 1.06], [0.06, 1.40, 0, 0.5, 0.4, 0.5, 3, 7, 1.12], [-0.12, 0.22, 0.34, 0.5, 0.3, 0.5, 3, 7, 0.72]]);
      } },
      tall: { r: 0.74, draw: (x, z, s, seed) => {
        const leaf = pickLeaf(seed + 5), h = 1.05 * s;
        trunk(x, z, 0.10 * s, h, null, [[0.12 * s, 0.4 * s, 0.05 * s]]);
        crown(x, z, h, s, leaf, seed, [[0, 0.95, 0, 0.72, 1.2, 0.72, 4, 8, 1.0], [0.08, 1.9, 0, 0.44, 0.5, 0.44, 3, 7, 1.1], [0.1, 0.35, -0.12, 0.6, 0.4, 0.6, 3, 7, 0.76]], 0.3);
      } },
      oak: { r: 1.18, draw: (x, z, s, seed) => {
        const leaf = varyLeaf(LEAF[1 + Math.floor(hash(seed, 12) * 3)], seed), h = 0.72 * s;
        trunk(x, z, 0.17 * s, h, [0.43, 0.32, 0.22], [[-0.5 * s, 0.34 * s, 0.1 * s], [0.5 * s, 0.38 * s, -0.12 * s], [0.04 * s, 0.5 * s, 0.4 * s]]);
        crown(x, z, h, s, leaf, seed, [[0, 0.92, 0, 1.05, 0.72, 1.0, 4, 9, 1.0], [-0.8, 0.64, 0.2, 0.7, 0.54, 0.7, 3, 7, 0.9], [0.76, 0.7, -0.26, 0.74, 0.56, 0.72, 3, 7, 1.04], [0.1, 1.46, 0.1, 0.64, 0.48, 0.62, 3, 7, 1.12], [0.1, 0.5, 0.7, 0.55, 0.4, 0.5, 3, 7, 0.82], [-0.2, 0.46, -0.72, 0.5, 0.38, 0.5, 3, 7, 0.78]], 0.26);
      } },
      lime: { r: 0.86, draw: (x, z, s, seed) => {            // a broad cone of stacked lobes, like a lime or a hornbeam
        const leaf = pickLeaf(seed + 3), h = 0.6 * s;
        trunk(x, z, 0.10 * s, h);
        crown(x, z, h, s, leaf, seed, [[0, 0.5, 0, 0.9, 0.5, 0.9, 3, 8, 0.86], [0.04, 1.0, 0.02, 0.72, 0.46, 0.72, 3, 8, 0.96], [-0.03, 1.5, 0, 0.54, 0.42, 0.54, 3, 7, 1.06], [0.02, 1.95, 0, 0.34, 0.38, 0.34, 3, 6, 1.16]], 0.2);
      } },
      pine: { r: 0.8, draw: (x, z, s, seed) => {            // Scots pine: long bare trunk, flat clouds of needles
        const bark = [0.52, 0.36, 0.25], leaf = shade(SPRUCE[seed % 4], 1.12 + 0.1 * hash(seed, 3));
        main.addCylinder(x, 0, z, 0.13 * s, 0.07 * s, 1.75 * s, 6, shade(bark, 0.85), 0, -1);
        main.addCylinder(x, 1.2 * s, z, 0.07 * s, 0.05 * s, 0.9 * s, 6, [0.72, 0.46, 0.28], 0, -1);
        crown(x, z, 0, s, leaf, seed, [[0.06, 2.1, 0, 0.78, 0.26, 0.74, 3, 8, 1.0], [-0.42, 1.74, 0.2, 0.54, 0.2, 0.5, 3, 7, 0.88], [0.4, 1.5, -0.24, 0.5, 0.2, 0.5, 3, 7, 0.82], [-0.05, 2.42, 0.05, 0.42, 0.2, 0.4, 3, 7, 1.1]], 0.3);
      } },
      poplar: { r: 0.44, draw: (x, z, s, seed) => {
        const leaf = varyLeaf([[0.36, 0.60, 0.27], [0.30, 0.55, 0.28], [0.44, 0.65, 0.28]][Math.floor(hash(seed, 13) * 3)], seed);
        trunk(x, z, 0.09 * s, 0.55 * s);
        crown(x, z, 0.5 * s, s, leaf, seed, [[0, 1.75, 0, 0.42, 1.78, 0.42, 5, 7, 1.0], [0.04, 0.5, 0.06, 0.36, 0.5, 0.36, 3, 6, 0.76], [-0.02, 3.1, 0, 0.26, 0.5, 0.26, 3, 6, 1.12]], 0.14);
      } },
      spruce: { r: 0.88, draw: (x, z, s, seed) => {
        trunk(x, z, 0.09 * s, 0.5 * s, [0.36, 0.26, 0.18]);
        const c0 = SPRUCE[seed % 4];
        [[0.30, 0.98, 1.15], [0.92, 0.80, 1.02], [1.50, 0.62, 0.90], [2.05, 0.44, 0.80], [2.52, 0.26, 0.55]].forEach(([y, r, h], i) => cone(x, y * s, z, r * s, h * s, 8, i % 2 ? shade(c0, 1.12) : c0, seed + i * 3));
      } },
      birch: { r: 0.64, draw: (x, z, s, seed) => {
        const leaf = varyLeaf([[0.47, 0.70, 0.31], [0.40, 0.64, 0.30], [0.55, 0.73, 0.32]][Math.floor(hash(seed, 14) * 3)], seed);
        main.addCylinder(x, 0, z, 0.085 * s, 0.05 * s, 1.7 * s, 6, [0.94, 0.93, 0.88], 0, -1);
        for (const [yy, a] of [[0.45, 0.2], [0.85, 1.7], [1.25, 3.0]]) box(x + Math.cos(a) * 0.07 * s, yy * s, z + Math.sin(a) * 0.07 * s, 0.07 * s, 0.05 * s, 0.07 * s, [0.22, 0.22, 0.24], 0, a);
        beam([x, 1.2 * s, z], [x + 0.22 * s, 1.55 * s, z + 0.08 * s], 0.04 * s, 0.04 * s, [0.90, 0.89, 0.84], 0, 0);
        crown(x, z, 0, s, leaf, seed, [[0, 1.78, 0, 0.56, 0.5, 0.56, 3, 8, 1.0], [0.3, 1.4, 0.14, 0.38, 0.34, 0.38, 3, 6, 0.93], [-0.26, 2.06, -0.1, 0.4, 0.36, 0.4, 3, 6, 1.07], [0.1, 2.3, 0.2, 0.28, 0.26, 0.28, 3, 6, 1.12]], 0.3);
      } },
      cherry: { r: 0.98, draw: (x, z, s, seed) => {
        const leaf = hash(seed, 15) > 0.5 ? [0.96, 0.74, 0.82] : [0.95, 0.67, 0.77], h = 0.78 * s;
        trunk(x, z, 0.12 * s, h, [0.40, 0.28, 0.22], [[0.3 * s, 0.34 * s, 0.1 * s], [-0.26 * s, 0.3 * s, -0.12 * s]]);
        crown(x, z, h, s, leaf, seed, [[0, 0.74, 0, 0.98, 0.78, 0.98, 4, 9, 1.0], [0.5, 0.42, 0.18, 0.52, 0.42, 0.52, 3, 7, 0.93], [-0.42, 0.54, -0.22, 0.48, 0.4, 0.48, 3, 7, 1.04], [0.08, 1.3, 0, 0.5, 0.36, 0.5, 3, 7, 1.08]], 0.22);
      } },
      autumn: { r: 0.95, draw: (x, z, s, seed) => {           // a rare warm accent, muted so it never shouts
        const leaf = varyLeaf(AUTUMN[seed % 3], seed), h = 0.8 * s;
        trunk(x, z, 0.12 * s, h, null, [[0.26 * s, 0.34 * s, 0.1 * s]]);
        crown(x, z, h, s, leaf, seed, [[0, 0.74, 0, 0.94, 0.8, 0.94, 4, 8, 1.0], [0.5, 0.44, 0.2, 0.52, 0.44, 0.52, 3, 7, 0.9], [-0.44, 0.5, -0.22, 0.48, 0.42, 0.48, 3, 7, 1.06], [0.04, 1.34, 0, 0.48, 0.38, 0.48, 3, 7, 1.1]], 0.22);
      } },
      willow: { r: 1.3, draw: (x, z, s, seed) => {
        const h = 1.0 * s, top = [0.36, 0.60, 0.28], low = [0.55, 0.74, 0.34];
        trunk(x, z, 0.18 * s, h, [0.42, 0.32, 0.22], [[0.4 * s, 0.4 * s, 0.1 * s], [-0.36 * s, 0.34 * s, -0.12 * s]]);
        lump(x, h + 0.50 * s, z, 1.02 * s, 0.60 * s, 1.02 * s, 3, 8, top, 0.12, seed);
        lump(x + 0.1 * s, h + 0.92 * s, z, 0.58 * s, 0.42 * s, 0.58 * s, 2, 6, shade(top, 1.1), 0.1, seed + 1);
        for (const [n, rr0, lenK, w0, off] of [[17, 1.0, 1.55, 0.36, 0.0], [11, 0.74, 1.05, 0.34, 0.27]]) {
          for (let i = 0; i < n; i++) {
            const a = (i + off) / n * TAU + hash(seed, i + off * 9) * 0.25, rr = (rr0 + 0.12 * hash(seed, 20 + i)) * s, len = (lenK * (0.75 + 0.5 * hash(seed, 40 + i))) * s;
            const ca = Math.cos(a), sa = Math.sin(a), yT = h + (rr0 > 0.9 ? 0.62 : 0.80) * s, yB = Math.max(0.12, yT - len), r2 = rr + 0.14 * s, ww = w0 * s * 0.5;
            T([x + ca * rr - sa * ww, yT, z + sa * rr + ca * ww], [x + ca * rr + sa * ww, yT, z + sa * rr - ca * ww], [x + ca * r2, yB, z + sa * r2], mixc(top, low, 0.25 + 0.65 * hash(seed, 60 + i)), 0, [ca, 0.1, sa]);
          }
        }
      } },
      bush: { r: 0.54, draw: (x, z, s, seed) => {
        const leaf = pickLeaf(seed + 9);
        lump(x, 0.25 * s, z, 0.50 * s, 0.32 * s, 0.46 * s, 3, 7, leaf, 0.2, seed);
        lump(x + 0.30 * s, 0.20 * s, z + 0.14 * s, 0.34 * s, 0.26 * s, 0.32 * s, 3, 6, shade(leaf, 1.1), 0.2, seed + 1);
        lump(x - 0.28 * s, 0.17 * s, z - 0.1 * s, 0.30 * s, 0.22 * s, 0.28 * s, 2, 5, shade(leaf, 0.88), 0.2, seed + 2);
        if (hash(seed, 21) > 0.62) {                                  // some bushes carry blossom
          const c = FLOWER[Math.floor(hash(seed, 22) * FLOWER.length)];
          for (let i = 0; i < 5; i++) { const a = hash(seed, 23 + i) * TAU, d = 0.12 + 0.28 * hash(seed, 30 + i); pyramid(x + Math.cos(a) * d * s, 0.38 * s - d * 0.3 * s, z + Math.sin(a) * d * s, 0.045, 0.1, shade(c, 0.94 + 0.12 * hash(seed, 40 + i))); }
        }
      } }
    };
    const plant = (kind, x, z, s, seed, pad, margin) => {
      const sp = SPECIES[kind], r = sp.r * s * (pad || 1);
      if (!fastClear(x, z, r + (margin || 0))) return false;
      sp.draw(x, z, s, seed);
      claimMine(x, z, r * 0.9);
      return true;
    };
    let treeCount = 0;
    const plantT = (kind, x, z, s, seed, pad, margin) => { const ok = plant(kind, x, z, s, seed, pad, margin); if (ok) treeCount++; return ok; };
    // Line of trees with jitter; skipP is the chance to leave a gap.
    const treeRow = (x0, z0, x1, z1, step, kinds, seed, sMin, sMax, skipP, jit) => {
      const r = api.rng(seed), len = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.floor(len / step));
      for (let i = 0; i <= n; i++) {
        const t = i / n, j = jit || 0.3;
        const x = x0 + (x1 - x0) * t + (r() - 0.5) * step * j, z = z0 + (z1 - z0) * t + (r() - 0.5) * step * j;
        if (r() < (skipP || 0)) continue;
        const kind = kinds[Math.floor(r() * kinds.length)];
        plantT(kind, x, z, sMin + (sMax - sMin) * r(), Math.floor(r() * 9999));
      }
    };
    // Hedge: a rounded green run with a lighter top.
    const hedge = (x0, z0, x1, z1, h, w, col) => {
      const c = col || [0.27, 0.51, 0.25], len = Math.hypot(x1 - x0, z1 - z0);
      beam([x0, h * 0.36, z0], [x1, h * 0.36, z1], w * 0.92, h * 0.72, shade(c, 0.9), 0, 0.0);
      const n = Math.max(1, Math.round(len / 0.62));
      for (let i = 0; i < n; i++) {
        const t = (i + 0.5) / n, k = 1.0 + 0.16 * (hash(i, Math.round(x0 * 3 + z0)) - 0.5);
        lump(x0 + (x1 - x0) * t, h * 0.72, z0 + (z1 - z0) * t, w * 0.58 * k, h * 0.34, w * 0.58 * k, 2, 6, shade(c, 1.08 + 0.16 * hash(i, 7)), 0.1, i + 3);
      }
    };
    // Flower bed: soil bed with a grid of small pyramids in mixed colours.
    const FLOWER = [[0.92, 0.25, 0.32], [0.99, 0.82, 0.22], [0.96, 0.55, 0.72], [0.98, 0.96, 0.92], [0.62, 0.38, 0.82], [0.99, 0.60, 0.20]];
    const pyramid = (x, y0, z, r, h, col) => {
      const p = [[x - r, y0, z - r], [x + r, y0, z - r], [x + r, y0, z + r], [x - r, y0, z + r]], ap = [x, y0 + h, z];
      for (let i = 0; i < 4; i++) T(p[i], p[(i + 1) % 4], ap, col, 0, [(p[i][0] + p[(i + 1) % 4][0]) / 2 - x, 0.6, (p[i][2] + p[(i + 1) % 4][2]) / 2 - z]);
    };
    const flowerBed = (x0, x1, z0, z1, seed, y0) => {
      const y = y0 || 0;
      slab(x0, x1, z0, z1, y, y + 0.06, [0.36, 0.26, 0.19]);
      const r = api.rng(seed), n = Math.max(1, Math.round((x1 - x0) / 0.24)), m = Math.max(1, Math.round((z1 - z0) / 0.24));
      const c1 = FLOWER[Math.floor(r() * FLOWER.length)], c2 = FLOWER[Math.floor(r() * FLOWER.length)];
      for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) {
        const x = x0 + (i + 0.5) * (x1 - x0) / n, z = z0 + (j + 0.5) * (z1 - z0) / m, c = ((i + j) % 3 === 0) ? c2 : c1;
        pyramid(x, y + 0.06, z, 0.075, 0.13, shade(c, 0.9 + 0.2 * r()));
      }
    };
    // Reed clump: thin cones with brown cattail heads, growing from the wet bank.
    const reed = (x, z, y0, seed, n) => {
      const r = api.rng(seed), cnt = n || 5;
      for (let i = 0; i < cnt; i++) {
        const a = r() * TAU, d = 0.05 + r() * 0.14, bx = x + Math.cos(a) * d, bz = z + Math.sin(a) * d, h = 0.55 + r() * 0.5, lean = (r() - 0.5) * 0.14;
        cone(bx, y0, bz, 0.028, h, 3, [0.45, 0.60, 0.28], seed + i, lean, (r() - 0.5) * 0.14);
        if (r() > 0.55) box(bx + lean * 0.9, y0 + h * 0.86, bz, 0.04, 0.13, 0.04, [0.45, 0.30, 0.18]);
      }
    };
    const rock = (x, z, s, seed, y0) => lump(x, (y0 || 0) + 0.07 * s, z, 0.22 * s, 0.14 * s, 0.18 * s, 2, 6, [0.62 + 0.08 * hash(seed, 1), 0.60 + 0.06 * hash(seed, 1), 0.57], 0.2, seed);


    // Flower tubs along the town street sidewalks, between the lamps.
    const planter = (x, z, seed) => {
      const y = Y_WALK, c1 = FLOWER[Math.floor(hash(seed, 1) * FLOWER.length)], c2 = FLOWER[Math.floor(hash(seed, 2) * FLOWER.length)];
      box(x, y + 0.09, z, 0.44, 0.18, 0.44, COL.brick2);
      box(x, y + 0.195, z, 0.50, 0.03, 0.50, COL.stoneLight);
      lump(x, y + 0.26, z, 0.17, 0.12, 0.17, 2, 6, [0.30, 0.55, 0.28], 0.15, seed);
      for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + 0.4; pyramid(x + Math.cos(a) * 0.15, y + 0.21, z + Math.sin(a) * 0.15, 0.04, 0.12, i % 2 ? c1 : c2); }
    };
    for (let x = -W2 + 8.6, k = 0; x < W2 - 4; x += 7.2, k++) {
      if (SIDE_X.some(sx => Math.abs(x - sx) < 2.0)) continue;
      if (k % 2 === 1 && busStopSpan(x)) continue;
      planter(x, k % 2 ? TZ + 1.55 : TZ - 1.55, 500 + k);
    }


    // ------------------------------------------------------------------ 6. polder fields, bulb fields, ditches
    const ridges = (x0, x1, z0, z1, alongX, pitch, h, colAt, y0) => {
      const n = Math.max(1, Math.floor((alongX ? z1 - z0 : x1 - x0) / pitch));
      const step = (alongX ? z1 - z0 : x1 - x0) / n, hw = step * 0.48;
      for (let i = 0; i < n; i++) {
        const c = (alongX ? z0 : x0) + (i + 0.5) * step, col = colAt(i, n);
        if (alongX) {
          const a0 = [x0, y0, c - hw], a1 = [x1, y0, c - hw], k0 = [x0, y0 + h, c], k1 = [x1, y0 + h, c], b0 = [x0, y0, c + hw], b1 = [x1, y0, c + hw];
          Q(a0, a1, k1, k0, col, 0, [0, 1, -0.6]); Q(b1, b0, k0, k1, col, 0, [0, 1, 0.6]);
          T(a0, k0, b0, col, 0, [-1, 0, 0]); T(a1, b1, k1, col, 0, [1, 0, 0]);
        } else {
          const a0 = [c - hw, y0, z0], a1 = [c - hw, y0, z1], k0 = [c, y0 + h, z0], k1 = [c, y0 + h, z1], b0 = [c + hw, y0, z0], b1 = [c + hw, y0, z1];
          Q(a1, a0, k0, k1, col, 0, [-0.6, 1, 0]); Q(b0, b1, k1, k0, col, 0, [0.6, 1, 0]);
          T(a0, b0, k0, col, 0, [0, 0, -1]); T(a1, k1, b1, col, 0, [0, 0, 1]);
        }
      }
    };
    const CROPS = {
      potato: { slab: [0.44, 0.33, 0.23], pitch: 0.42, h: 0.10, col: (i) => mixc([0.40, 0.62, 0.27], [0.34, 0.55, 0.25], (i % 3) / 2) },
      wheat: { slab: [0.80, 0.68, 0.34], pitch: 0.30, h: 0.055, col: (i) => mixc([0.90, 0.77, 0.38], [0.84, 0.70, 0.32], (i % 2)) },
      rape: { slab: [0.52, 0.62, 0.28], pitch: 0.34, h: 0.07, col: (i) => mixc([0.97, 0.85, 0.20], [0.92, 0.80, 0.18], (i % 2)) },
      plough: { slab: [0.46, 0.34, 0.25], pitch: 0.52, h: 0.14, col: (i) => mixc([0.58, 0.42, 0.30], [0.50, 0.36, 0.26], (i % 2)) },
      maize: { slab: [0.40, 0.45, 0.24], pitch: 0.46, h: 0.17, col: (i) => mixc([0.33, 0.56, 0.26], [0.28, 0.50, 0.24], (i % 2)) },
      beet: { slab: [0.40, 0.32, 0.22], pitch: 0.40, h: 0.09, col: (i) => mixc([0.44, 0.64, 0.30], [0.38, 0.57, 0.26], (i % 3) / 2) },
      hay: { slab: [0.78, 0.69, 0.38], pitch: 0.55, h: 0.03, col: (i) => (i % 2 ? [0.84, 0.75, 0.42] : [0.72, 0.64, 0.34]) }
    };
    const TULIPS = [[0.92, 0.22, 0.30], [0.99, 0.82, 0.20], [0.96, 0.50, 0.70], [0.62, 0.34, 0.80], [0.98, 0.96, 0.92], [0.98, 0.58, 0.18]];
    // One parcel: ditch bank + water frame, soil slab, ridged rows. Everything stays at least 0.02 apart vertically.
    const parcel = (x0, x1, z0, z1, type, alongX, seed) => {
      slab(x0 - 0.62, x1 + 0.62, z0 - 0.62, z1 + 0.62, 0, 0.06, [0.55, 0.50, 0.36]);
      slab(x0 - 0.46, x1 + 0.46, z0 - 0.46, z1 + 0.46, 0, 0.08, shade(COL.water, 0.86), 0.05);
      const cp = type === 'tulip' ? null : CROPS[type];
      slab(x0, x1, z0, z1, 0, 0.105, type === 'tulip' ? [0.30, 0.46, 0.22] : cp.slab);
      if (type === 'tulip') {
        const bw = 1.30, n = Math.max(2, Math.round((alongX ? z1 - z0 : x1 - x0) / bw));
        for (let b = 0; b < n; b++) {
          const f0 = b / n, f1 = (b + 1) / n, col = TULIPS[(b + seed) % TULIPS.length];
          const a0 = alongX ? z0 + (z1 - z0) * f0 : x0 + (x1 - x0) * f0, a1 = alongX ? z0 + (z1 - z0) * f1 : x0 + (x1 - x0) * f1;
          const inset = 0.10;
          if (alongX) ridges(x0 + 0.12, x1 - 0.12, a0 + inset, a1 - inset, true, 0.26, 0.10, (i) => shade(col, i % 2 ? 0.93 : 1.04), 0.105);
          else ridges(a0 + inset, a1 - inset, z0 + 0.12, z1 - 0.12, false, 0.26, 0.10, (i) => shade(col, i % 2 ? 0.93 : 1.04), 0.105);
        }
      } else if (type === 'hay') {
        ridges(x0 + 0.1, x1 - 0.1, z0 + 0.1, z1 - 0.1, alongX, 0.8, 0.03, (i) => cp.col(i), 0.105);
        const nb = 3 + Math.floor(hash(seed, 77) * 4);
        for (let b = 0; b < nb; b++) {
          const bx = x0 + 1.2 + hash(seed, 80 + b) * (x1 - x0 - 2.4), bz = z0 + 1.2 + hash(seed, 90 + b) * (z1 - z0 - 2.4), wrapped = hash(seed, 100 + b) > 0.5;
          main.addCylinder(bx, 0.115, bz, 0.22, 0.22, 0.34, 8, wrapped ? [0.86, 0.89, 0.84] : [0.88, 0.76, 0.40], 0, -1);
          main.addCylinder(bx, 0.455, bz, 0.22, 0.17, 0.05, 8, wrapped ? [0.78, 0.82, 0.78] : [0.80, 0.68, 0.34], 0, -1);
        }
      } else {
        ridges(x0 + 0.14, x1 - 0.14, z0 + 0.14, z1 - 0.14, alongX, cp.pitch, cp.h, (i) => shade(cp.col(i), 0.96 + 0.08 * hash(seed, i)), 0.105);
      }
    };
    const ptsOf = [];
    // Pack ragged parcels into the free cells of a region: grow rectangles of free 1 x 1 cells (one cell of margin for the ditch),
    // keep `gap` cells of open meadow around every rectangle, and leave a share of the rectangles empty (o.take is the share kept).
    const packFields = (X0, X1, Z0, Z1, seed, kinds, o) => {
      const r = api.rng(seed), nx = Math.floor(X1 - X0), nz = Math.floor(Z1 - Z0), gap = o.gap === undefined ? 2 : o.gap, take = o.take === undefined ? 0.7 : o.take;
      const free = [], used = [];
      for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) free[i * nz + j] = fastClear(X0 + i + 0.5, Z0 + j + 0.5, 0.9);
      const ok = (i, j) => i >= 0 && j >= 0 && i < nx && j < nz && free[i * nz + j] && !used[i * nz + j];
      const rectOk = (i0, i1, j0, j1) => { for (let i = i0; i < i1; i++) for (let j = j0; j < j1; j++) if (!ok(i, j)) return false; return true; };
      const wmin = o.wmin || 6, dmin = o.dmin || 5;
      for (let j = 0; j < nz; j++) {
        for (let i = 0; i < nx; i++) {
          if (!ok(i, j)) continue;
          const wT = wmin + Math.floor(r() * (o.wmax - wmin + 1)), dT = dmin + Math.floor(r() * (o.dmax - dmin + 1));
          let w = 0; while (w < wT && rectOk(i, i + w + 1, j, j + dmin)) w++;
          if (w < wmin) continue;
          let d = dmin; while (d < dT && rectOk(i, i + w, j, j + d + 1)) d++;
          if (d < dmin) continue;
          for (let a = i - gap; a < i + w + gap; a++) for (let b = j - gap; b < j + d + gap; b++) if (a >= 0 && b >= 0 && a < nx && b < nz) used[a * nz + b] = true;
          if (r() > take) { i += w; continue; }                       // this one stays open meadow
          const x0 = X0 + i + 1, x1 = X0 + i + w - 1, z0 = Z0 + j + 1, z1 = Z0 + j + d - 1;
          const type = kinds[Math.floor(r() * kinds.length)], alongX = o.alongX === undefined ? r() > 0.5 : o.alongX;
          parcel(x0, x1, z0, z1, type, alongX, Math.floor(r() * 100));
          // a hedgerow along one side, in the grass gap outside the ditch (drawn before the parcel claims its surroundings)
          if (r() < 0.55) {
            const side = Math.floor(r() * 4), off = 1.2, hz = [x0 - 0.6, z0 - off, x1 + 0.6, z0 - off], hs = [x0 - 0.6, z1 + off, x1 + 0.6, z1 + off], hw = [x0 - off, z0 - 0.6, x0 - off, z1 + 0.6], he = [x1 + off, z0 - 0.6, x1 + off, z1 + 0.6];
            const ln = [hz, hs, hw, he][side], len = Math.hypot(ln[2] - ln[0], ln[3] - ln[1]), nseg = Math.max(1, Math.round(len / 3.6));
            for (let q = 0; q < nseg; q++) {
              const t0 = q / nseg + 0.02, t1 = (q + 1) / nseg - 0.02;
              const ax = ln[0] + (ln[2] - ln[0]) * t0, az = ln[1] + (ln[3] - ln[1]) * t0, bx = ln[0] + (ln[2] - ln[0]) * t1, bz = ln[1] + (ln[3] - ln[1]) * t1;
              if (fastClear(ax, az, 0.32) && fastClear(bx, bz, 0.32) && fastClear((ax + bx) / 2, (az + bz) / 2, 0.32)) hedge(ax, az, bx, bz, 0.30 + 0.07 * r(), 0.38, [0.28 + 0.07 * r(), 0.54 + 0.04 * r(), 0.25]);
            }
          }
          claimRect(x0, x1, z0, z1, 0.6);
          ptsOf.push([x0, x1, z0, z1, type]);
          i += w;
        }
      }
    };

    // ------------------------------------------------------------------ 7. paddocks with cows and sheep
    const frame = (x, z, yaw, k) => {
      const c = Math.cos(yaw), s = Math.sin(yaw), m = k || 1;
      return {
        p: (lx, ly, lz) => [x + (lx * c - lz * s) * m, ly * m, z + (lx * s + lz * c) * m],
        ax: [c, 0, s], az: [-s, 0, c],
        b: (lx, ly, lz, sx, sy, sz, col, e) => main.addBox(x + (lx * c - lz * s) * m, ly * m, z + (lx * s + lz * c) * m, sx * m, sy * m, sz * m, col, e || 0, -1, yaw)
      };
    };
    const COW_PATCH = [0.17, 0.16, 0.18], COW_BROWN = [0.56, 0.35, 0.22];
    const cow = (x, z, yaw, brown, seed) => {
      const F = frame(x, z, yaw, 1.3), body = brown ? COW_BROWN : [0.95, 0.94, 0.91], patch = brown ? [0.94, 0.92, 0.88] : COW_PATCH;
      F.b(0, 0.33, 0, 0.74, 0.32, 0.34, body);                                  // body
      F.b(0.40, 0.46, 0, 0.20, 0.18, 0.20, body);                                // head
      F.b(0.51, 0.40, 0, 0.08, 0.10, 0.15, [0.93, 0.72, 0.70]);                  // muzzle
      F.b(0.37, 0.58, -0.07, 0.05, 0.05, 0.03, [0.88, 0.84, 0.74]); F.b(0.37, 0.58, 0.07, 0.05, 0.05, 0.03, [0.88, 0.84, 0.74]);
      F.b(0.31, 0.50, -0.12, 0.07, 0.04, 0.05, patch); F.b(0.31, 0.50, 0.12, 0.07, 0.04, 0.05, patch);
      for (const [lx, lz] of [[0.26, -0.11], [0.26, 0.11], [-0.26, -0.11], [-0.26, 0.11]]) { F.b(lx, 0.105, lz, 0.075, 0.21, 0.075, body); F.b(lx, 0.02, lz, 0.08, 0.04, 0.08, [0.25, 0.22, 0.2]); }
      F.b(-0.40, 0.30, 0, 0.03, 0.26, 0.03, patch); F.b(-0.40, 0.14, 0, 0.05, 0.07, 0.05, patch);   // tail
      F.b(-0.12, 0.15, 0, 0.18, 0.04, 0.14, [0.93, 0.72, 0.70]);                  // udder
      const ps = hash(seed, 3);
      F.b(0.0 + (ps - 0.5) * 0.2, 0.495, (hash(seed, 4) - 0.5) * 0.12, 0.26, 0.012, 0.2, patch);                 // patches on the back
      F.b(-0.24, 0.34, 0.172, 0.20, 0.17, 0.012, patch); F.b(0.18, 0.31, -0.172, 0.18, 0.15, 0.012, patch);
    };
    const sheep = (x, z, yaw, seed, dark) => {
      const F = frame(x, z, yaw, 1.25), wool = dark ? [0.42, 0.37, 0.33] : [0.95, 0.93, 0.86];
      lump(x, 0.27 * 1.25, z, 0.25 * 1.25, 0.16 * 1.25, 0.16 * 1.25, 3, 6, wool, 0.12, seed);
      F.b(0.27, 0.30, 0, 0.12, 0.12, 0.11, [0.30, 0.26, 0.25]);
      for (const [lx, lz] of [[0.12, -0.07], [0.12, 0.07], [-0.12, -0.07], [-0.12, 0.07]]) F.b(lx, 0.07, lz, 0.035, 0.14, 0.035, [0.28, 0.25, 0.24]);
      F.b(0.24, 0.36, -0.07, 0.04, 0.03, 0.02, [0.30, 0.26, 0.25]); F.b(0.24, 0.36, 0.07, 0.04, 0.03, 0.02, [0.30, 0.26, 0.25]);
    };
    const fenceRun = (x0, z0, x1, z1) => {
      const len = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(len / 1.1));
      for (let i = 0; i <= n; i++) { const x = x0 + (x1 - x0) * i / n, z = z0 + (z1 - z0) * i / n; box(x, 0.2, z, 0.07, 0.4, 0.07, COL.wood2); }
      beam([x0, 0.34, z0], [x1, 0.34, z1], 0.035, 0.05, COL.wood, 0, 0.03);
      beam([x0, 0.20, z0], [x1, 0.20, z1], 0.035, 0.05, COL.wood, 0, 0.03);
    };
    const paddock = (cx, cz, w, d, kind, seed) => {
      const x0 = cx - w / 2, x1 = cx + w / 2, z0 = cz - d / 2, z1 = cz + d / 2, r = api.rng(seed);
      blob(cx, cz, w * 0.62, d * 0.64, 0.06, [0.56, 0.74, 0.36], seed, 0.12, 16, 0);
      // fence with a gate gap on the south side
      fenceRun(x0, z0, x1, z0); fenceRun(x0, z0, x0, z1); fenceRun(x1, z0, x1, z1);
      fenceRun(x0, z1, cx - 0.9, z1); fenceRun(cx + 0.9, z1, x1, z1);
      box(cx - 0.9, 0.24, z1, 0.1, 0.48, 0.1, COL.woodDark); box(cx + 0.9, 0.24, z1, 0.1, 0.48, 0.1, COL.woodDark);
      // water trough and a hay feeder
      slab(x1 - 1.8, x1 - 0.8, z0 + 0.6, z0 + 1.0, 0, 0.18, COL.steelLight); slab(x1 - 1.72, x1 - 0.88, z0 + 0.66, z0 + 0.94, 0.17, 0.2, COL.water, 0.1);
      const nAn = kind === 'cow' ? 3 + Math.floor(r() * 3) : 6 + Math.floor(r() * 4);
      for (let i = 0; i < nAn; i++) {
        const ax = cx + (r() - 0.5) * (w - 2.6), az = cz + (r() - 0.5) * (d - 2.6), yaw = r() * TAU;
        if (kind === 'cow') cow(ax, az, yaw, r() < 0.3, Math.floor(r() * 999)); else sheep(ax, az, yaw, Math.floor(r() * 999), r() < 0.15);
      }
      for (const [tx, tz, k] of [[x0 - 1.0, z0 - 1.0, 'round'], [x1 + 1.0, z0 - 0.9, 'oak'], [x1 + 1.0, z1 + 0.9, 'tall'], [x0 - 1.1, z1 + 0.8, 'round']]) if (r() < 0.5) plantT(k, tx, tz, 0.78 + r() * 0.3, Math.floor(r() * 9999), 1.0);
      claimRect(x0, x1, z0, z1, 0.8);
    };
    const findSpot = (w, d, reg, seed, tries) => {
      const r = api.rng(seed);
      for (let k = 0; k < (tries || 140); k++) {
        const cx = reg[0] + r() * (reg[1] - reg[0]), cz = reg[2] + r() * (reg[3] - reg[2]);
        if (rectFree(cx - w / 2 - 2.2, cx + w / 2 + 2.2, cz - d / 2 - 2.2, cz + d / 2 + 2.2, 0.6)) return [cx, cz];
      }
      return null;
    };
    // ------------------------------------------------------------------ 9. water props: reeds, jetties, ducks
    // Reeds along both banks of the main canal and along the second canal, leaving the bridge approaches open.
    const nearBridge = nearBridgeX;
    const wr = api.rng(9001);
    for (const sg of [-1, 1]) {
      for (let x = -W2 + 3; x < W2 - 3; x += 2.2 + wr() * 3.4) {
        if (nearBridge(x, 0.9) || (x > dW - 1.5 && x < dE + 1.5 && sg < 0)) continue;
        if (wr() < 0.35) continue;
        reed(x, CZ + sg * 1.64, mAt(CANAL.top, CANAL.top - CANAL.bed, -0.20) > 0 ? -0.22 : -0.22, Math.floor(wr() * 9999), 4 + Math.floor(wr() * 3));
      }
    }
    for (const sg of [-1, 1]) for (let z = -D2 + 4; z < CZ - 4; z += 3 + wr() * 4) if (wr() > 0.35) reed(C2X + sg * 1.44, z, -0.22, Math.floor(wr() * 9999), 4);
    const jetty = (x, sg, len) => {
      const zIn = CZ + sg * 2.3, zOut = CZ + sg * (2.3 - (len || 2.2)), n = 11;
      for (let i = 0; i < n; i++) {
        const z = zIn + (zOut - zIn) * (i + 0.5) / n;
        box(x, 0.075, z, 0.78, 0.04, Math.abs(zOut - zIn) / n - 0.02, i % 2 ? COL.wood : COL.wood2);
      }
      for (const dx of [-0.3, 0.3]) beam([x + dx, 0.05, zIn], [x + dx, 0.05, zOut], 0.07, 0.07, COL.woodDark, 0, 0);
      for (const t of [0.12, 0.55, 0.96]) for (const dx of [-0.42, 0.42]) {
        const z = zIn + (zOut - zIn) * t, base = Math.abs(z - CZ) > 1.55 ? -0.1 : BED + 0.02;
        main.addCylinder(x + dx, base, z, 0.05, 0.05, 0.30 - base, 5, COL.woodDark, 0, -1);
      }
      main.addCylinder(x + 0.42, 0.095, zOut, 0.06, 0.06, 0.15, 6, [0.30, 0.30, 0.32], 0, -1);
    };
    jetty(-43.0, 1, 2.2); jetty(-13.5, -1, 2.0); jetty(47.0, 1, 2.2); jetty(13.2, 1, 2.0);
    const duck = (x, y, z, yaw) => {
      const F = frame(x, z, yaw);
      F.b(0, y + 0.05, 0, 0.17, 0.09, 0.11, [0.95, 0.94, 0.90]); F.b(0.10, y + 0.12, 0, 0.07, 0.08, 0.07, [0.20, 0.45, 0.30]); F.b(0.16, y + 0.115, 0, 0.05, 0.02, 0.04, [0.96, 0.66, 0.18]);
    };
    for (const [x, off, yw] of [[-30.4, 0.3, 0.4], [-29.7, -0.2, 0.8], [15.6, 0.4, 3.4], [58.0, -0.3, 1.0]]) duck(x, WL + 0.04, CZ + off, yw);

    // ------------------------------------------------------------------ 10. park with a pond (placed on the calmest free lawn, away from pylons, power links and grid zones)
    const blobPts = (cx, cz, rx, rz, seed, wob, n, rot) => {
      const out = [], c = Math.cos(rot || 0), s = Math.sin(rot || 0);
      for (let i = 0; i < n; i++) {
        const a = i / n * TAU, k = 1 + wob * (vnoise(Math.cos(a) * 1.7 + seed, Math.sin(a) * 1.7 + seed * 0.37) - 0.5) * 2;
        const lx = Math.cos(a) * rx * k, lz = Math.sin(a) * rz * k;
        out.push([cx + lx * c - lz * s, cz + lx * s + lz * c]);
      }
      return out;
    };
    const fanFlat = (pts, cx, cz, y, col, e) => { for (let i = 0; i < pts.length; i++) T([cx, y, cz], [pts[i][0], y, pts[i][1]], [pts[(i + 1) % pts.length][0], y, pts[(i + 1) % pts.length][1]], col, e || 0, UP); };
    const ringFlat = (outer, inner, yO, yI, col, e) => {
      const n = outer.length;
      for (let i = 0; i < n; i++) { const j = (i + 1) % n; Q([outer[i][0], yO, outer[i][1]], [outer[j][0], yO, outer[j][1]], [inner[j][0], yI, inner[j][1]], [inner[i][0], yI, inner[i][1]], col, e || 0, UP); }
    };
    const park = (cx, cz) => {
      const n = 20, seed = 31, rot = 0.2;
      const lawn = blobPts(cx, cz, 9.6, 4.9, seed, 0.12, n, 0), px = cx + 1.0, pz = cz;
      const sandO = blobPts(px, pz, 4.2, 2.5, seed + 5, 0.14, n, rot), pond = blobPts(px, pz, 3.1, 1.75, seed + 5, 0.14, n, rot);
      const deep = blobPts(px, pz, 1.7, 0.9, seed + 9, 0.14, n, rot);
      ringFlat(lawn, sandO, 0.07, 0.07, [0.57, 0.76, 0.39]);
      ringFlat(sandO, pond, 0.07, 0.03, [0.80, 0.72, 0.52]);
      fanFlat(pond, px, pz, 0.065, COL.waterLight, 0.08);
      fanFlat(deep, px, pz, 0.085, COL.water, 0.08);
      // gravel path around the pond and a spur to the street
      const pathO = blobPts(px, pz, 5.2, 3.35, seed + 5, 0.08, n, rot), pathI = blobPts(px, pz, 4.55, 2.8, seed + 5, 0.08, n, rot);
      ringFlat(pathO, pathI, 0.09, 0.09, [0.86, 0.80, 0.66]);
      // a gravel spur to the nearest jetty when the canal bank is close
      const jx = [47.0, 13.2, -43.0].find(x => Math.abs(x - px) < 6.5 && cz - 4.5 < CZ + 8);
      if (jx !== undefined) slab(jx - 0.35, jx + 0.35, CZ + 2.3, cz - 2.5, 0, 0.09, [0.86, 0.80, 0.66]);
      // pond edge: rocks, reeds, lily pads, ducks
      for (let i = 0; i < n; i += 2) { const p = sandO[i], q = pond[i]; rock((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 0.7 + hash(i, 4) * 0.8, i + 20, 0.05); }
      for (const i of [3, 8, 14, 17]) { const p = pond[i]; reed(p[0], p[1], 0.04, 700 + i, 5); }
      const lr = api.rng(9301);
      for (let i = 0; i < 9; i++) {
        const a = lr() * TAU, d = Math.sqrt(lr()) * 0.8, lx = px + Math.cos(a) * 2.2 * d, lz = pz + Math.sin(a) * 1.2 * d, rr = 0.15 + lr() * 0.1;
        disc([lx, 0.10, lz], [1, 0, 0], [0, 0, 1], rr, 7, [0.28 + 0.1 * lr(), 0.52 + 0.08 * lr(), 0.26], 0, UP);
        if (i % 3 === 0) lump(lx + 0.03, 0.12, lz, 0.06, 0.05, 0.06, 2, 5, i % 2 ? [0.97, 0.66, 0.78] : [0.99, 0.97, 0.92], 0.1, i + 3);
      }
      duck(px - 0.6, 0.09, pz + 0.3, 0.5); duck(px - 0.2, 0.09, pz + 0.55, 1.1); duck(px + 1.3, 0.09, pz - 0.5, 4.0);
      // benches, lamps, flower beds, trees and hedges
      for (const [a, b, yw] of [[-3.9, -1.0, PI / 2], [5.9, 1.2, -PI / 2], [1.0, 3.9, PI], [2.0, -3.9, 0]]) bench(px + a * 1.0, pz + b * 0.9, yw, 0.09);
      postLamp(cx - 4.4, cz - 3.0, 1.45); postLamp(cx + 4.7, cz + 2.8, 1.45); postLamp(cx - 6.6, cz + 0.4, 1.45);
      flowerBed(cx - 8.0, cx - 6.4, cz - 2.6, cz - 1.2, 41, 0.07); flowerBed(cx + 6.4, cx + 8.2, cz + 0.8, cz + 2.2, 42, 0.07);
      flowerBed(cx - 2.8, cx - 1.2, cz + 3.0, cz + 3.8, 43, 0.07); flowerBed(cx + 3.2, cx + 4.8, cz - 3.9, cz - 3.1, 44, 0.07);
      hedge(cx - 8.6, cz + 4.4, cx - 3.2, cz + 4.4, 0.34, 0.34); hedge(cx + 2.6, cz + 4.5, cx + 8.2, cz + 4.5, 0.34, 0.34);
      for (const [dx, dz, k, s] of [[-7.4, 1.2, 'cherry', 1.0], [7.6, -2.0, 'cherry', 0.95], [-2.6, -4.2, 'willow', 0.9], [-6.2, 3.2, 'round', 0.9], [8.2, 3.4, 'tall', 0.85], [-1.0, 3.6, 'birch', 0.9]]) plantT(k, cx + dx, cz + dz, s, 3000 + Math.round(dx * 7), 0.35);
      for (const [dx, dz] of [[-5.4, -3.8], [1.9, -4.4], [6.8, -3.2], [-8.4, 3.0], [0.8, 4.2], [5.6, 3.6]]) plantT('bush', cx + dx, cz + dz, 0.8, 3200 + Math.round(dx * 5), 0.3);
      claimRect(cx - 9.8, cx + 9.8, cz - 5.2, cz + 5.2, 0.2);
    };
    // "Calm" = how far a point is from grid assets (power-link curves, zone footprints, wind turbines). Leisure scenery
    // (park, pitch, orchards) is placed where this is high, so a lawn never ends up under EHV pylons or power-link tubes.
    const linkPts = [], zoneDiscs = [];
    api.links.forEach(l => { for (let t = 0; t <= 1.0001; t += 0.05) { const o = 1 - t; linkPts.push([o * o * l.p0[0] + 2 * o * t * l.ctrl[0] + t * t * l.p1[0], o * o * l.p0[2] + 2 * o * t * l.ctrl[2] + t * t * l.p1[2]]); } });
    for (const [id, zr] of [['hs_ms_substation', 6.5], ['tennet_ehv', 8.0], ['solar_park', 7.2], ['ms_ring_switch', 5.5], ['sme_hub', 6.5], ['ev_plaza', 6.2], ['neighborhood', 6.8], ['housing_queue', 6.8], ['industrial_cluster', 7.2]]) {
      const zp = api.zonePos(id); zoneDiscs.push([zp[0], zp[2], zr]);
    }
    const calm = (x, z) => {
      let d = 99;
      for (const q of linkPts) d = Math.min(d, Math.hypot(x - q[0], z - q[1]));
      for (const q of zoneDiscs) d = Math.min(d, Math.hypot(x - q[0], z - q[1]) - q[2]);
      for (const t of api.turbines) d = Math.min(d, Math.hypot(x - t.x, z - t.z) - 3.5);
      return d;
    };
    const calmRect = (cx, cz, hw, hd) => { let m = 99; for (const [ox, oz] of [[-1, -1], [1, -1], [-1, 1], [1, 1], [0, 0], [-1, 0], [1, 0], [0, -1], [0, 1]]) m = Math.min(m, calm(cx + ox * hw, cz + oz * hd)); return m; };
    {
      // the park goes to the free lawn that is calmest (far from pylons, links and grid zones), nearest to the housing district
      let best = null;
      for (let cx = -54; cx <= 54; cx += 1.5) {
        for (let cz = -50; cz <= 52; cz += 1.5) {
          const cm = calmRect(cx, cz, 9.9, 5.3), score = Math.min(cm, 12) - 0.08 * Math.hypot(cx - 40, cz + 2);
          if (cm < 3.5 || (best && score <= best[2])) continue;
          if (rectFree(cx - 9.9, cx + 9.9, cz - 5.3, cz + 5.3, 0.35)) best = [cx, cz, score];
        }
      }
      if (best) {
        park(best[0], best[1]);
        // a gravel spur from the lawn to the north road when it lies close by
        if (Math.abs(best[0] - NX) < 26 && best[0] > NX) {
          const x0 = NX + 1.95, x1 = best[0] - 9.0, zz = best[1] + 0.2;
          if (x1 > x0) slab(x0, x1, zz - 0.35, zz + 0.35, 0, 0.09, [0.86, 0.80, 0.66]);
        }
      }
    }

    // ------------------------------------------------------------------ 10b. village pitch and orchard in leftover lawns
    const pitch = (cx, cz, w, d) => {
      const x0 = cx - w / 2, x1 = cx + w / 2, z0 = cz - d / 2, z1 = cz + d / 2;
      slab(x0 - 0.5, x1 + 0.5, z0 - 0.5, z1 + 0.5, 0, 0.06, [0.50, 0.68, 0.34]);
      const n = 10;
      for (let i = 0; i < n; i++) slab(x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n, z0, z1, 0, 0.09, i % 2 ? [0.40, 0.64, 0.30] : [0.45, 0.69, 0.33]);
      const line = (a0, a1, b0, b1) => slab(a0, a1, b0, b1, 0.09, 0.11, [0.95, 0.95, 0.92]);
      line(x0, x1, z0, z0 + 0.07); line(x0, x1, z1 - 0.07, z1); line(x0, x0 + 0.07, z0, z1); line(x1 - 0.07, x1, z0, z1); line(cx - 0.035, cx + 0.035, z0, z1);
      for (const sg of [-1, 1]) {
        line(sg < 0 ? x0 : x1 - 1.3, sg < 0 ? x0 + 1.3 : x1, cz - 1.5, cz - 1.5 + 0.06); line(sg < 0 ? x0 : x1 - 1.3, sg < 0 ? x0 + 1.3 : x1, cz + 1.5 - 0.06, cz + 1.5);
        line(sg < 0 ? x0 + 1.3 - 0.06 : x1 - 1.3, sg < 0 ? x0 + 1.3 : x1 - 1.3 + 0.06, cz - 1.5, cz + 1.5);
        const gx = sg < 0 ? x0 - 0.02 : x1 + 0.02;
        box(gx, 0.27, cz - 0.62, 0.06, 0.40, 0.06, COL.white); box(gx, 0.27, cz + 0.62, 0.06, 0.40, 0.06, COL.white); box(gx, 0.47, cz, 0.06, 0.06, 1.30, COL.white);
        box(gx + (sg < 0 ? -0.2 : 0.2), 0.26, cz, 0.02, 0.38, 1.20, [0.84, 0.86, 0.84], 0);
      }
      const rim = blobPts(cx, cz, 0.9, 0.9, 5, 0, 18, 0), rim2 = blobPts(cx, cz, 0.97, 0.97, 5, 0, 18, 0);
      ringFlat(rim2, rim, 0.11, 0.11, [0.95, 0.95, 0.92]);
      // clubhouse bench row and hedge along the long side
      for (let i = 0; i < 3; i++) bench(cx - 1.2 + i * 1.2, z1 + 0.9, PI, 0);
      hedge(x0 - 0.4, z0 - 0.8, x1 + 0.4, z0 - 0.8, 0.32, 0.34);
      claimRect(x0 - 0.5, x1 + 0.5, z0 - 1.1, z1 + 1.4, 0.2);
    };
    const orchard = (x0, x1, z0, z1, seed) => {
      const r = api.rng(seed);
      slab(x0, x1, z0, z1, 0, 0.06, [0.50, 0.66, 0.33]);
      for (let z = z0 + 1.1, row = 0; z < z1 - 0.6; z += 2.0, row++) {
        slab(x0 + 0.4, x1 - 0.4, z - 0.42, z + 0.42, 0.06, 0.085, [0.44, 0.62, 0.30]);
        for (let x = x0 + 1.2 + (row % 2) * 1.1; x < x1 - 0.8; x += 2.3) {
          const kind = (row + Math.round(x)) % 3 === 0 ? 'cherry' : 'round', s = 0.58 + r() * 0.1;
          SPECIES[kind].draw(x, z, s, Math.floor(r() * 9999));
        }
      }
      claimRect(x0, x1, z0, z1, 0.3);
    };
    {
      const place = (w, d, scoreFn, seed) => {
        let best = null;
        for (let cx = -54; cx <= 54; cx += 2) for (let cz = -50; cz <= 53; cz += 2) {
          const sc = scoreFn(cx, cz);
          if (sc >= 1e8 || (best && sc >= best[2]) || calmRect(cx, cz, w / 2, d / 2) < 6) continue;
          if (rectFree(cx - w / 2 - 1.2, cx + w / 2 + 1.2, cz - d / 2 - 1.2, cz + d / 2 + 1.2, 0.6)) best = [cx, cz, sc];
        }
        return best;
      };
      const pt = place(10.2, 7.0, (x, z) => Math.hypot(x - 18, (z + 42) * 1.2), 1);
      if (pt) pitch(pt[0], pt[1], 9.6, 6.2);
      const orch = place(13, 8, (x, z) => Math.hypot(x + 52, (z + 44) * 1.0), 2);
      if (orch) orchard(orch[0] - 6.5, orch[0] + 6.5, orch[1] - 4, orch[1] + 4, 777);
      const orch2 = place(13, 8, (x, z) => Math.hypot(x - 20, (z - 48) * 1.3) + (z < 20 ? 60 : 0), 3);
      if (orch2) orchard(orch2[0] - 6.5, orch2[0] + 6.5, orch2[1] - 4, orch2[1] + 4, 778);
    }

    // ------------------------------------------------------------------ 12. woods in the largest free corners, then groves and a few single trees
    const woodCands = [];
    for (let x = -56; x <= 56; x += 4) {
      for (let z = -50; z <= 52; z += 4) {
        let fr = 0;
        for (const rr of [3.2, 4.4, 5.6, 6.8]) { if (fastClear(x, z, rr + 1.0)) fr = rr; else break; }
        if (fr >= 4.4 && calm(x, z) > 8 && !(x > -36 && x < 14 && z > -38 && z < -6)) woodCands.push([x, z, fr, hash(Math.round(x * 3), Math.round(z * 7))]);
      }
    }
    woodCands.sort((a, b) => (b[2] + b[3] * 2.2) - (a[2] + a[3] * 2.2));
    const woods = [];
    for (const c of woodCands) { if (woods.length >= 4) break; if (woods.every(w => Math.hypot(w[0] - c[0], w[1] - c[1]) > 26)) woods.push(c); }
    const wood = (cx, cz, rad, seed, style) => {
      const r = api.rng(seed), n = Math.round(rad * rad * 0.36);
      const mixes = [['spruce', 'spruce', 'spruce', 'pine', 'birch'], ['round', 'oak', 'lime', 'birch', 'tall'], ['pine', 'pine', 'birch', 'spruce', 'round'], ['oak', 'round', 'cherry', 'autumn', 'lime']];
      const mix = mixes[style % 4];
      let placedN = 0;
      for (let k = 0; k < n * 4 && placedN < n; k++) {
        const a = r() * TAU, d = Math.sqrt(r()) * rad, x = cx + Math.cos(a) * d * 1.15, z = cz + Math.sin(a) * d * 0.9;
        const kind = mix[Math.floor(r() * mix.length)];
        if (plantT(kind, x, z, 0.78 + r() * 0.45, Math.floor(r() * 9999), 1.12)) placedN++;
      }
      for (let k = 0; k < 5; k++) { const a = r() * TAU, d = (0.5 + r() * 0.6) * rad; plantT('bush', cx + Math.cos(a) * d, cz + Math.sin(a) * d * 0.8, 0.8 + r() * 0.4, Math.floor(r() * 9999), 1.0); }
      for (let k = 0; k < 3; k++) { const a = r() * TAU, d = r() * rad; rock(cx + Math.cos(a) * d, cz + Math.sin(a) * d * 0.8, 1.2 + r(), Math.floor(r() * 99), 0); }
    };
    woods.forEach((w, k) => wood(w[0], w[1], Math.min(6.8, w[2] * 0.9), 9100 + k, k));
    // polder fields: the northern belt, the bulb fields east of the second canal and a few plots in the west. Open meadow is kept
    // between the parcels, so the map breathes.
    packFields(-59, 27, -54, -32, 4101, ['potato', 'wheat', 'rape', 'plough', 'maize', 'beet', 'hay', 'wheat'], { wmin: 7, wmax: 12, dmin: 6, dmax: 8, gap: 3, take: 0.85 });
    packFields(35, 60, -7, 23, 4102, ['tulip', 'tulip', 'tulip', 'tulip', 'rape', 'tulip'], { wmin: 8, wmax: 11, dmin: 7, dmax: 9, alongX: false, gap: 2, take: 1.0 });
    packFields(-59, -37, -6, 23, 4103, ['wheat', 'beet', 'potato', 'hay'], { wmin: 7, wmax: 10, dmin: 6, dmax: 8, gap: 3, take: 0.75 });

    [[10, 7, 'cow', [-58, 28, -50, -34], 5101], [9, 6.5, 'sheep', [-58, 28, -50, -34], 5102], [10, 7, 'cow', [34, 59, -8, 22], 5103], [9, 6.5, 'sheep', [-59, -36, -5, 22], 5104],
      [10, 7, 'cow', [-59, -36, -5, 22], 5105], [9, 6.5, 'sheep', [34, 59, 24, 36], 5106]].forEach(([w, d, kind, reg, seed]) => {
      const sp = findSpot(w, d, reg, seed);
      if (sp) paddock(sp[0], sp[1], w, d, kind, seed);
    });

    // small groves in the leftover meadows, well away from the woods and from each other
    const groveCands = [];
    for (let x = -56; x <= 56; x += 3) for (let z = -50; z <= 52; z += 3) if (fastClear(x, z, 3.4)) groveCands.push([x, z, hash(Math.round(x * 5), Math.round(z * 3))]);
    groveCands.sort((a, b) => b[2] - a[2]);
    const groves = [];
    for (const c of groveCands) {
      if (groves.length >= 6) break;
      if (groves.every(g => Math.hypot(g[0] - c[0], g[1] - c[1]) > 23) && woods.every(w => Math.hypot(w[0] - c[0], w[1] - c[1]) > 19)) groves.push(c);
    }
    groves.forEach((g, k) => {
      const r = api.rng(9500 + k), mixes = [['round', 'oak', 'birch', 'round'], ['tall', 'birch', 'cherry', 'lime'], ['spruce', 'pine', 'birch', 'round'], ['oak', 'round', 'autumn', 'cherry'], ['lime', 'round', 'tall', 'birch'], ['pine', 'spruce', 'oak', 'birch']], mix = mixes[k % 6];
      let n = 0;
      for (let t = 0; t < 30 && n < 4 + (k % 3); t++) {
        const a = r() * TAU, d = Math.sqrt(r()) * 2.8;
        if (plantT(mix[Math.floor(r() * mix.length)], g[0] + Math.cos(a) * d * 1.2, g[1] + Math.sin(a) * d, 0.8 + r() * 0.4, Math.floor(r() * 9999), 1.15)) n++;
      }
      for (let t = 0; t < 3; t++) { const a = r() * TAU, d = 1.2 + r() * 2.2; plantT('bush', g[0] + Math.cos(a) * d, g[1] + Math.sin(a) * d * 0.8, 0.8 + r() * 0.4, Math.floor(r() * 9999), 1.0); }
      if (k % 3 === 1 && fastClear(g[0] + 0.6, g[1] + 3.1, 0.5)) { bench(g[0] + 0.6, g[1] + 3.1, PI, 0); claimMine(g[0] + 0.6, g[1] + 3.1, 0.6); }
      rock(g[0] + (r() - 0.5) * 3, g[1] + 2.4 + r(), 1.3 + r(), Math.floor(r() * 99), 0);
    });

    // ------------------------------------------------------------------ 11. structured plantings: dyke rows, canal willows, road verges
    // Rows are loose on purpose (step 5-12 units, a share of gaps and a little jitter), so they frame the map without fencing it in.
    treeRow(-W2 + 3, -D2 + 2.7, W2 - 3, -D2 + 2.7, 4.6, ['poplar', 'poplar', 'poplar', 'tall', 'lime'], 8101, 1.0, 1.3, 0.22, 0.4);
    treeRow(-W2 + 3, D2 - 2.7, W2 - 3, D2 - 2.7, 5.4, ['poplar', 'poplar', 'tall', 'birch'], 8102, 0.95, 1.2, 0.3, 0.4);
    treeRow(-W2 + 2.6, -D2 + 5, -W2 + 2.6, D2 - 5, 5.2, ['poplar', 'tall', 'birch', 'pine'], 8103, 0.9, 1.2, 0.3, 0.4);
    treeRow(W2 - 2.6, -D2 + 5, W2 - 2.6, D2 - 5, 5.2, ['poplar', 'tall', 'birch', 'pine'], 8104, 0.9, 1.2, 0.3, 0.4);
    for (const sg of [-1, 1]) treeRow(-W2 + 6, CZ + sg * 3.35, W2 - 6, CZ + sg * 3.35, 12.0, ['willow', 'willow', 'tall', 'willow'], 8110 + sg, 0.82, 1.05, 0.25, 0.6);
    for (const sg of [-1, 1]) treeRow(C2X + sg * 3.0, -D2 + 7, C2X + sg * 3.0, CZ - 5, 9.5, ['poplar', 'willow', 'poplar', 'tall'], 8115 + sg, 0.9, 1.1, 0.3, 0.5);
    for (const sg of [-1, 1]) treeRow(NX + sg * 2.85, -D2 + 6, NX + sg * 2.85, HZ0 - 2.5, 9.5, ['tall', 'round', 'lime', 'poplar'], 8120 + sg, 0.78, 0.98, 0.25, 0.5);
    treeRow(-W2 + 5, HZ0 - 2.0, W2 - 5, HZ0 - 2.0, 11.0, ['tall', 'round', 'birch', 'cherry'], 8125, 0.72, 0.9, 0.35, 0.5);

    // single trees: sparse, denser where a slow noise field says "woodland", almost none in the open polder
    const sr = api.rng(9201);
    for (let x = -59; x <= 59; x += 6.4) {
      for (let z = -53; z <= 54; z += 6.4) {
        const px = x + (sr() - 0.5) * 5.2, pz = z + (sr() - 0.5) * 5.2, f = vnoise(px * 0.05 + 7, pz * 0.05 + 2), g = vnoise(px * 0.11 + 31, pz * 0.11 + 17);
        const dens = 0.05 + 0.34 * clamp01((f - 0.42) * 2.4);
        if (sr() > dens) continue;
        const kind = g > 0.78 ? 'oak' : g > 0.62 ? 'round' : g > 0.5 ? 'lime' : g > 0.4 ? 'tall' : g > 0.31 ? 'birch' : g > 0.23 ? 'pine' : g > 0.14 ? 'spruce' : g > 0.07 ? 'cherry' : 'autumn';
        plantT(kind, px, pz, 0.78 + 0.42 * sr(), Math.floor(sr() * 9999), 1.2, 0.5);
      }
    }
    // shrubs and hedgerow bushes
    for (let x = -59; x <= 59; x += 3.6) for (let z = -53; z <= 54; z += 3.6) {
      const px = x + (sr() - 0.5) * 3.0, pz = z + (sr() - 0.5) * 3.0;
      if (sr() > 0.04) continue;
      plantT('bush', px, pz, 0.7 + 0.5 * sr(), Math.floor(sr() * 9999), 1.0, 0.4);
    }

    // flower meadows: colour clusters in the open grass, a handful only
    {
      const FM = [[[0.99, 0.84, 0.25], [0.98, 0.96, 0.92]], [[0.95, 0.55, 0.70], [0.70, 0.45, 0.85]], [[0.92, 0.25, 0.30], [0.35, 0.50, 0.90]], [[0.99, 0.62, 0.22], [0.99, 0.84, 0.25]]];
      const cands = [];
      for (let x = -57; x <= 57; x += 2.5) for (let z = -51; z <= 53; z += 2.5) if (fastClear(x, z, 2.4)) cands.push([x, z, hash(Math.round(x * 7), Math.round(z * 11))]);
      cands.sort((a, b) => b[2] - a[2]);
      const spots = [];
      for (const c of cands) { if (spots.length >= 9) break; if (spots.every(s2 => Math.hypot(s2[0] - c[0], s2[1] - c[1]) > 17)) spots.push(c); }
      spots.forEach((sp, k) => {
        const r = api.rng(9600 + k), pal = FM[k % FM.length];
        blob(sp[0], sp[1], 1.9, 1.5, 0.06, [0.50, 0.70, 0.33], 90 + k, 0.3, 11, r() * PI);
        for (let t = 0; t < 30; t++) {
          const a = r() * TAU, d = Math.sqrt(r()) * 1.7, x = sp[0] + Math.cos(a) * d * 1.1, z = sp[1] + Math.sin(a) * d * 0.85;
          pyramid(x, 0.07, z, 0.05, 0.14 + r() * 0.06, shade(pal[t % 2], 0.92 + 0.16 * r()));
        }
        claimMine(sp[0], sp[1], 2.2);
      });
    }

    // ------------------------------------------------------------------ 13. ground cover: grass tufts and wild flowers
    const gr = api.rng(9401);
    const TUFT = [[0.40, 0.62, 0.28], [0.34, 0.56, 0.26], [0.50, 0.68, 0.30]];
    const WILD = [[0.99, 0.84, 0.25], [0.98, 0.96, 0.92], [0.95, 0.55, 0.70], [0.70, 0.45, 0.85]];
    for (let x = -59; x <= 59; x += 2.7) {
      for (let z = -53; z <= 54; z += 2.7) {
        const px = x + (gr() - 0.5) * 2.2, pz = z + (gr() - 0.5) * 2.2, p = gr();
        if (p > 0.22 || !fastClear(px, pz, 0.34)) continue;
        if (p < 0.07) {
          const c = WILD[Math.floor(gr() * WILD.length)];
          for (let k = 0; k < 4; k++) pyramid(px + (gr() - 0.5) * 0.4, 0.02, pz + (gr() - 0.5) * 0.4, 0.045, 0.12 + gr() * 0.04, shade(c, 0.92 + 0.14 * gr()));
        } else {
          const t = TUFT[Math.floor(gr() * TUFT.length)];
          for (let k = 0; k < 3; k++) cone(px + (gr() - 0.5) * 0.18, 0.02, pz + (gr() - 0.5) * 0.18, 0.05, 0.20 + gr() * 0.12, 3, t, Math.floor(gr() * 99), (gr() - 0.5) * 0.1, (gr() - 0.5) * 0.1);
        }
      }
    }
  };
"""
