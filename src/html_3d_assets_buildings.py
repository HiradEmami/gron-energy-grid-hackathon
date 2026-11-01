"""3D congestion page asset module: buildings. Injected as its own <script> before the engine; a failure here only
blanks this asset family (the engine calls it inside try/catch)."""

ASSETS_BUILDINGS_JS = r"""
  window.G3DAssets = window.G3DAssets || {};
  // Buildings: a Dutch town (canal houses, terraces, church, apartments, square, windmill), farmsteads, Venlo
  // greenhouses, logistics sheds, and the buildings of the industrial, SME, neighbourhood and housing-queue zones.
  // Contract: see the header of html_3d_webgl_engine.py (buildStaticDioramaMeshes). Zone content is written in the
  // zone's original data coordinates after api.at(zoneId); scenery uses absolute coordinates on the spread map.
  // Everything is deterministic: variety comes from api.rng(seed). Flat layers sit at least 0.02 apart.
  window.G3DAssets.buildings = function (api) {
    'use strict';
    const { main, queue, Z } = api;
    const PI = Math.PI;
    const clamp01 = v => Math.max(0, Math.min(1, v));
    const lerp = (a, b, t) => a + (b - a) * t;
    const tone = (c, k) => [clamp01(c[0] * k), clamp01(c[1] * k), clamp01(c[2] * k)];
    const mixc = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
    const pick = (r, a) => a[Math.min(a.length - 1, Math.floor(r() * a.length))];

    // Walls turned away from the sun get the engine's camera-side fill light (FS_LIT), so no per-module colour lift.
    // Flat ring facing up (the engine's addRing faces down and renders black from above).
    function flatRing(b, cx, y, cz, ri, ro, segs, col, em, zi) {
      for (let i = 0; i < segs; i++) {
        const a0 = (i / segs) * 2 * PI, a1 = ((i + 1) / segs) * 2 * PI, c0 = Math.cos(a0), s0 = Math.sin(a0), c1 = Math.cos(a1), s1 = Math.sin(a1);
        b.pushQuad([cx + c0 * ri, y, cz + s0 * ri], [cx + c1 * ri, y, cz + s1 * ri], [cx + c1 * ro, y, cz + s1 * ro], [cx + c0 * ro, y, cz + s0 * ro], col, em || 0, zi);
      }
    }
    // ---------------------------------------------------------------- palette
    const K = {
      trim: [0.95, 0.93, 0.87], cream: [0.90, 0.84, 0.70], stone: [0.74, 0.72, 0.67], plinth: [0.47, 0.43, 0.41],
      lit: [1.0, 0.88, 0.62], litCool: [0.84, 0.92, 1.0], glass: [0.40, 0.50, 0.62], glassSky: [0.52, 0.68, 0.80],
      pv: [0.10, 0.16, 0.31], pvFrame: [0.68, 0.72, 0.78], zinc: [0.58, 0.61, 0.65], wood: [0.52, 0.37, 0.25],
      paving: [0.79, 0.75, 0.68], asphalt: [0.28, 0.30, 0.34], lawn: [0.52, 0.70, 0.38], hedge: [0.30, 0.53, 0.28],
      steel: [0.62, 0.67, 0.74], dark: [0.31, 0.33, 0.38], white: [0.93, 0.94, 0.94], soil: [0.50, 0.37, 0.27],
      gravel: [0.70, 0.67, 0.60]
    };
    const BRICKS = [[0.72, 0.35, 0.27], [0.63, 0.30, 0.23], [0.79, 0.45, 0.31], [0.56, 0.31, 0.26], [0.83, 0.66, 0.45],
      [0.67, 0.50, 0.38], [0.90, 0.84, 0.70], [0.60, 0.42, 0.38], [0.74, 0.40, 0.30], [0.85, 0.72, 0.52]];
    const ROOFS = [[0.77, 0.37, 0.27], [0.62, 0.29, 0.23], [0.36, 0.38, 0.45], [0.30, 0.31, 0.37], [0.82, 0.50, 0.34], [0.52, 0.30, 0.26]];
    const DOORS = [[0.16, 0.27, 0.42], [0.18, 0.37, 0.31], [0.52, 0.16, 0.14], [0.89, 0.71, 0.27], [0.30, 0.52, 0.56],
      [0.22, 0.24, 0.28], [0.40, 0.27, 0.20], [0.90, 0.90, 0.86]];
    const FLOWERS = [[0.93, 0.34, 0.42], [0.98, 0.80, 0.26], [0.95, 0.55, 0.74], [0.66, 0.42, 0.84], [0.98, 0.95, 0.90], [0.98, 0.58, 0.24]];
    const GREENS = [[0.30, 0.55, 0.29], [0.38, 0.62, 0.30], [0.26, 0.48, 0.27], [0.46, 0.66, 0.32]];

    // ---------------------------------------------------------------- frames
    // A Frame maps a local coordinate system (x to the right, +z = the facing direction, y up and absolute) onto the world:
    // origin (ox, oz) and a rotation about y. Every shape helper writes into the builder b with the zone index zi.
    function Frame(b, ox, oz, rot, zi) {
      const co = Math.cos(rot), si = Math.sin(rot);
      const f = { b, rot, zi };
      f.P = (x, y, z) => [ox + x * co - z * si, y, oz + x * si + z * co];
      f.sub = (lx, lz, d) => { const p = f.P(lx, 0, lz); return Frame(b, p[0], p[2], rot + (d || 0), zi); };
      f.quad = (a, b2, c2, d, col, em) => b.pushQuad(f.P(a[0], a[1], a[2]), f.P(b2[0], b2[1], b2[2]), f.P(c2[0], c2[1], c2[2]), f.P(d[0], d[1], d[2]), col, em || 0, zi);
      f.tri = (a, b2, c2, col, em) => b.pushTri(f.P(a[0], a[1], a[2]), f.P(b2[0], b2[1], b2[2]), f.P(c2[0], c2[1], c2[2]), col, em || 0, zi);
      // Quads and triangles that face away from the interior reference point ref (local coordinates).
      const outward = (pts, ref) => {
        const a = pts[0], b2 = pts[1], c2 = pts[2];
        const ux = b2[0] - a[0], uy = b2[1] - a[1], uz = b2[2] - a[2], vx = c2[0] - a[0], vy = c2[1] - a[1], vz = c2[2] - a[2];
        const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
        let cx = 0, cy = 0, cz = 0;
        for (const p of pts) { cx += p[0]; cy += p[1]; cz += p[2]; }
        cx /= pts.length; cy /= pts.length; cz /= pts.length;
        return nx * (cx - ref[0]) + ny * (cy - ref[1]) + nz * (cz - ref[2]) >= 0;
      };
      f.quadOut = (a, b2, c2, d, col, em, ref) => (outward([a, b2, c2, d], ref) ? f.quad(a, b2, c2, d, col, em) : f.quad(d, c2, b2, a, col, em));
      f.triOut = (a, b2, c2, col, em, ref) => (outward([a, b2, c2], ref) ? f.tri(a, b2, c2, col, em) : f.tri(c2, b2, a, col, em));
      // Box standing on y0 (no bottom face).
      f.box = (cx, y0, cz, sx, sy, sz, col, em) => {
        const x0 = cx - sx / 2, x1 = cx + sx / 2, z0 = cz - sz / 2, z1 = cz + sz / 2, y1 = y0 + sy;
        const A = f.P(x0, y0, z0), B = f.P(x1, y0, z0), Cc = f.P(x1, y0, z1), D = f.P(x0, y0, z1);
        const E = f.P(x0, y1, z0), F = f.P(x1, y1, z0), G = f.P(x1, y1, z1), H = f.P(x0, y1, z1);
        const e = em || 0;
        b.pushQuad(D, Cc, G, H, col, e, zi);
        b.pushQuad(B, A, E, F, col, e, zi);
        b.pushQuad(H, G, F, E, col, e, zi);
        b.pushQuad(Cc, B, F, G, col, e, zi);
        b.pushQuad(A, D, H, E, col, e, zi);
      };
      // Flat horizontal rectangle facing up.
      f.flat = (x0, z0, x1, z1, y, col, em) => b.pushQuad(f.P(x0, y, z0), f.P(x0, y, z1), f.P(x1, y, z1), f.P(x1, y, z0), col, em || 0, zi);
      f.cyl = (cx, y0, cz, rB, rT, h, n, col, em) => { const p = f.P(cx, 0, cz); b.addCylinder(p[0], y0, p[2], rB, rT, h, n, col, em || 0, zi); };
      f.sphere = (cx, cy, cz, r, rings, segs, col, em, squash) => { const p = f.P(cx, 0, cz); b.addSphere(p[0], cy, p[2], r, rings, segs, col, em || 0, zi, squash || 1); };
      // Cone / pyramid with n sides.
      f.cone = (cx, y0, cz, r, h, n, rot0, col, em) => {
        const apex = [cx, y0 + h, cz], ref = [cx, y0 + h * 0.3, cz];
        for (let k = 0; k < n; k++) {
          const a0 = rot0 + (k / n) * 2 * PI, a1 = rot0 + ((k + 1) / n) * 2 * PI;
          f.triOut([cx + Math.cos(a0) * r, y0, cz + Math.sin(a0) * r], [cx + Math.cos(a1) * r, y0, cz + Math.sin(a1) * r], apex, col, em, ref);
        }
      };
      // Rectangular pyramid (hip roof without a ridge).
      f.pyr = (cx, y0, cz, sx, sz, h, col, em) => {
        const hx = sx / 2, hz = sz / 2, apex = [cx, y0 + h, cz], ref = [cx, y0 + h * 0.3, cz];
        const c = [[cx - hx, y0, cz - hz], [cx + hx, y0, cz - hz], [cx + hx, y0, cz + hz], [cx - hx, y0, cz + hz]];
        for (let k = 0; k < 4; k++) f.triOut(c[k], c[(k + 1) % 4], apex, col, em, ref);
      };
      // Horizontal prism / cylinder along local x or z.
      f.hcyl = (cx, cy, cz, r, len, axis, n, col, em, caps) => {
        const ring = (u, k) => {
          const a = (k / n) * 2 * PI, s = Math.sin(a) * r, c = Math.cos(a) * r;
          return axis === 'x' ? [cx + u, cy + s, cz + c] : [cx + c, cy + s, cz + u];
        };
        const ref = [cx, cy, cz], u0 = -len / 2, u1 = len / 2;
        for (let k = 0; k < n; k++) f.quadOut(ring(u0, k), ring(u0, k + 1), ring(u1, k + 1), ring(u1, k), col, em, ref);
        if (caps !== false) {
          const c0 = axis === 'x' ? [cx + u0, cy, cz] : [cx, cy, cz + u0], c1 = axis === 'x' ? [cx + u1, cy, cz] : [cx, cy, cz + u1];
          for (let k = 0; k < n; k++) { f.triOut(c0, ring(u0, k), ring(u0, k + 1), col, em, ref); f.triOut(c1, ring(u1, k), ring(u1, k + 1), col, em, ref); }
        }
      };
      // Gable roof, ridge along local x or z. Eaves at height yb, the ridge rh above. ovV: eave overhang, ovU0/ovU1:
      // overhang at the -u/+u ends, ends: close the end triangles. The slope planes keep their pitch through the overhang.
      f.gable = (cx, yb, cz, len, span, rh, col, em, axis, o) => {
        o = o || {};
        const ovV = o.ovV || 0, ovU0 = o.ovU0 || 0, ovU1 = o.ovU1 || 0, ends = o.ends || [true, true];
        const hu = len / 2, hv = span / 2, drop = rh * ovV / hv, ccw = axis === 'x';
        const M = (u, y, v) => (axis === 'x' ? [cx + u, y, cz + v] : [cx + v, y, cz + u]);
        const Q = (A, B, Cc, D) => (ccw ? f.quad(A, B, Cc, D, col, em) : f.quad(D, Cc, B, A, col, em));
        const T = (A, B, Cc) => (ccw ? f.tri(A, B, Cc, col, em) : f.tri(Cc, B, A, col, em));
        const u0 = -hu - ovU0, u1 = hu + ovU1, ye = yb - drop;
        Q(M(u0, ye, hv + ovV), M(u1, ye, hv + ovV), M(u1, yb + rh, 0), M(u0, yb + rh, 0));
        Q(M(u1, ye, -hv - ovV), M(u0, ye, -hv - ovV), M(u0, yb + rh, 0), M(u1, yb + rh, 0));
        if (ends[1]) T(M(hu, yb, hv), M(hu, yb, -hv), M(hu, yb + rh, 0));
        if (ends[0]) T(M(-hu, yb, -hv), M(-hu, yb, hv), M(-hu, yb + rh, 0));
      };
      return f;
    }
    const mkF = (b, x, z, rot, zi) => Frame(b, x, z, rot, zi === undefined ? -1 : zi);

    // Free-standing PV module array on the plane of a roof: ridge along local `axis`, side = +1/-1 (which slope), u0..u1
    // along the ridge, s0..s1 from the eave (0) to the ridge (1), cols x rows modules with a light frame behind.
    function roofPV(F, axis, H, rh, hv, ovV, side, u0, u1, s0, s1, cols, rows) {
      const drop = rh * ovV / hv, ye = H - drop, yr = H + rh, vE = side * (hv + ovV);
      const pt = (u, s, off) => {
        const v = vE * (1 - s), y = ye + (yr - ye) * s;
        // offset along the roof normal (pointing up and outwards)
        const ln = Math.hypot(yr - ye, vE) || 1;
        const nv = (yr - ye) / ln * side, ny = Math.abs(vE) / ln;
        const vv = v + nv * off, yy = y + ny * off;
        return axis === 'x' ? [u, yy, vv] : [vv, yy, u];
      };
      const ref = axis === 'x' ? [(u0 + u1) / 2, H - 1.0, 0] : [0, H - 1.0, (u0 + u1) / 2];
      F.quadOut(pt(u0 - 0.03, s0 - 0.03, 0.045), pt(u1 + 0.03, s0 - 0.03, 0.045), pt(u1 + 0.03, s1 + 0.03, 0.045), pt(u0 - 0.03, s1 + 0.03, 0.045), K.pvFrame, 0.03, ref);
      const gx = 0.035;
      for (let i = 0; i < cols; i++) {
        for (let j = 0; j < rows; j++) {
          const ua = lerp(u0, u1, i / cols) + gx / 2, ub = lerp(u0, u1, (i + 1) / cols) - gx / 2;
          const sa = lerp(s0, s1, j / rows) + 0.012, sb = lerp(s0, s1, (j + 1) / rows) - 0.012;
          F.quadOut(pt(ua, sa, 0.068), pt(ub, sa, 0.068), pt(ub, sb, 0.068), pt(ua, sb, 0.068), K.pv, 0.05, ref);
        }
      }
    }

    // Tile courses: thin darker lines across a roof slope, parallel to the eave.
    function roofLines(F, axis, H, rh, hv, ovV, side, u0, u1, n, col) {
      const drop = rh * ovV / hv, ye = H - drop, yr = H + rh, vE = side * (hv + ovV);
      const ln = Math.hypot(yr - ye, vE) || 1, nv = (yr - ye) / ln * side, ny = Math.abs(vE) / ln, off = 0.02;
      const pt = (u, s) => {
        const v = vE * (1 - s) + nv * off, y = ye + (yr - ye) * s + ny * off;
        return axis === 'x' ? [u, y, v] : [v, y, u];
      };
      const ref = axis === 'x' ? [(u0 + u1) / 2, H - 1.0, 0] : [0, H - 1.0, (u0 + u1) / 2];
      for (let k = 1; k <= n; k++) {
        const s = k / (n + 1);
        F.quadOut(pt(u0, s - 0.014), pt(u1, s - 0.014), pt(u1, s + 0.014), pt(u0, s + 0.014), col, 0, ref);
      }
    }

    // ---------------------------------------------------------------- wall details (W = wall frame, +z outwards)
    // Window: white frame block, glass pane (warm when lit), mullion and transom, sill; optional lintel and shutters.
    function win(W, x, y0, ww, hh, lit, o) {
      o = o || {};
      W.box(x, y0 - 0.05, 0.0225, ww + 0.1, hh + 0.1, 0.045, o.frame || K.trim);
      const warm = lit ? (o.cool ? K.litCool : (o.glow || K.lit)) : (o.dark || K.glass);
      W.quad([x - ww / 2, y0, 0.07], [x + ww / 2, y0, 0.07], [x + ww / 2, y0 + hh, 0.07], [x - ww / 2, y0 + hh, 0.07], warm, lit ? 0.66 : 0);
      if (!o.noMull) {
        const fc = o.frame || K.trim;
        W.quad([x - 0.016, y0, 0.092], [x + 0.016, y0, 0.092], [x + 0.016, y0 + hh, 0.092], [x - 0.016, y0 + hh, 0.092], fc, 0);
        W.quad([x - ww / 2, y0 + hh * 0.62 - 0.016, 0.092], [x + ww / 2, y0 + hh * 0.62 - 0.016, 0.092], [x + ww / 2, y0 + hh * 0.62 + 0.016, 0.092], [x - ww / 2, y0 + hh * 0.62 + 0.016, 0.092], fc, 0);
      }
      if (!o.noSill) W.box(x, y0 - 0.095, 0.07, ww + 0.22, 0.045, 0.14, o.frame || K.trim);
      if (o.lintel) W.box(x, y0 + hh + 0.05, 0.05, ww + 0.2, 0.065, 0.1, o.lintel);
      if (o.flowers) {
        W.box(x, y0 - 0.16, 0.11, ww + 0.04, 0.08, 0.1, [0.46, 0.34, 0.26]);
        for (let i = 0; i < 4; i++) W.box(x - ww * 0.36 + i * ww * 0.24, y0 - 0.08, 0.11, 0.08, 0.08, 0.08, o.flowers[i % o.flowers.length]);
      }
      if (o.shutter) {
        for (const s of [-1, 1]) W.box(x + s * (ww / 2 + 0.2), y0 - 0.04, 0.03, 0.2, hh + 0.08, 0.04, o.shutter);
      }
    }
    // Front door: frame, door leaf with a lit pane, step, canopy and an optional porch lamp.
    function door(W, x, w, h, col, o) {
      o = o || {};
      W.box(x, 0.06, 0.0225, w + 0.12, h + 0.06, 0.045, K.trim);
      W.box(x, 0.07, 0.0525, w, h - 0.01, 0.035, col);
      W.quad([x - w * 0.28, 0.07 + h * 0.5, 0.092], [x + w * 0.28, 0.07 + h * 0.5, 0.092], [x + w * 0.28, 0.07 + h * 0.86, 0.092], [x - w * 0.28, 0.07 + h * 0.86, 0.092], K.lit, 0.55);
      W.box(x + w * 0.34, 0.07 + h * 0.46, 0.11, 0.035, 0.035, 0.04, [0.85, 0.74, 0.40]);
      W.box(x, 0, 0.14, w + 0.34, 0.07, 0.28, K.stone);
      W.box(x, 0.07 + h + 0.08, 0.17, w + 0.4, 0.05, 0.34, o.canopy || K.dark);
      if (o.lamp) W.box(x + w / 2 + 0.2, 0.07 + h * 0.8, 0.05, 0.07, 0.09, 0.07, [1.0, 0.88, 0.62], 0.9);
    }
    function heatPump(W, x) {
      W.box(x, 0, 0.14, 0.4, 0.34, 0.26, [0.88, 0.90, 0.92]);
      W.quad([x - 0.13, 0.05, 0.282], [x + 0.13, 0.05, 0.282], [x + 0.13, 0.29, 0.282], [x - 0.13, 0.29, 0.282], [0.22, 0.25, 0.30], 0);
    }
    function chimney(F, x, z, yTop, col) {
      F.box(x, yTop - 0.9, z, 0.27, 0.9, 0.27, col);
      F.box(x, yTop, z, 0.37, 0.06, 0.37, K.zinc);
      F.box(x, yTop + 0.06, z, 0.12, 0.14, 0.12, [0.60, 0.34, 0.27]);
    }
    // Flat-roofed dormer on the slope of a ridge-along-x roof (side +1 front, -1 rear).
    function dormer(F, x, side, H, rh, d, ovV, col, lit) {
      const hv = d / 2, zf = hv * 0.64, rise = rh * (1 - zf / hv), yb = H + rise - 0.03;
      const zc = side * (zf - 0.21);
      F.box(x, yb, zc, 0.66, 0.5, 0.42, col);
      F.box(x, yb + 0.5, zc, 0.78, 0.055, 0.56, K.zinc);
      const Wd = F.sub(x, side * zf, side > 0 ? 0 : PI);
      win(Wd, 0, yb + 0.1, 0.34, 0.28, lit, { noSill: true, noMull: true });
    }
    // Rear extension (aanbouw) with a flat roof and a glass door.
    function rearExt(Wr, w, brick, lit) {
      const ew = w * 0.78;
      Wr.box(0, 0, 0.45, ew, 0.98, 0.9, brick);
      Wr.box(0, 0.98, 0.47, ew + 0.1, 0.055, 1.0, K.zinc);
      Wr.quad([-ew * 0.34, 0.12, 0.92], [ew * 0.34, 0.12, 0.92], [ew * 0.34, 0.86, 0.92], [-ew * 0.34, 0.86, 0.92], lit ? K.lit : K.glass, lit ? 0.62 : 0);
      Wr.box(0, 0.12, 0.905, ew * 0.68 + 0.06, 0.03, 0.03, K.trim);
      Wr.box(0, 0.86, 0.905, ew * 0.68 + 0.06, 0.03, 0.03, K.trim);
      Wr.box(0, 0.12, 0.905, 0.03, 0.74, 0.03, K.trim);
    }

    // ---------------------------------------------------------------- gables (stepped, bell, neck, cornice)
    // prof: list of [half-width fraction, minimum height]; heights grow so the roof behind always stays below the parapet.
    const GABLES = {
      step: [[1.0, 0.30], [0.80, 0.30], [0.60, 0.28], [0.40, 0.28]],
      step3: [[1.0, 0.36], [0.70, 0.34], [0.42, 0.30]],
      bell: [[1.0, 0.14], [0.90, 0.14], [0.77, 0.14], [0.64, 0.14], [0.55, 0.14], [0.50, 0.15], [0.56, 0.17]],
      neck: [[1.0, 0.14], [0.78, 0.14], [0.60, 0.14], [0.46, 0.64], [0.56, 0.16]],
      cornice: [[1.0, 0.92], [0.56, 0.12], [0.30, 0.2]]
    };
    function profileGable(W, w, H, rh, prof, brick, cap) {
      const hw = w / 2, t = 0.14;
      let y = H + 0.03;
      const roofAt = x => H + rh * (1 - Math.min(1, Math.abs(x) / hw));
      let atticY = H + 0.16;
      for (let k = 0; k < prof.length; k++) {
        const a = hw * prof[k][0], aN = k + 1 < prof.length ? hw * prof[k + 1][0] : 0;
        let top = y + prof[k][1];
        if (k + 1 < prof.length) { if (aN < a) top = Math.max(top, roofAt(aN) + 0.12); } else top = Math.max(top, H + rh + 0.26);
        W.box(0, y, -t / 2, 2 * a, top - y, t, brick);
        if (k + 1 < prof.length) {
          if (aN < a - 0.02) for (const s of [-1, 1]) W.box(s * (a + aN) / 2, top, -t / 2 + 0.02, a - aN + 0.04, 0.05, t + 0.06, cap);
        } else W.box(0, top, -t / 2 + 0.02, 2 * a + 0.07, 0.055, t + 0.06, cap);
        y = top;
      }
      return { top: y, atticY };
    }

    // ---------------------------------------------------------------- facade
    function shopFront(W, x, ww, col, r) {
      W.box(x, 0.1, 0.0225, ww + 0.1, 0.74, 0.045, K.trim);
      W.quad([x - ww / 2, 0.16, 0.07], [x + ww / 2, 0.16, 0.07], [x + ww / 2, 0.78, 0.07], [x - ww / 2, 0.78, 0.07], K.lit, 0.7);
      for (let i = 1; i < 3; i++) W.box(x - ww / 2 + i * ww / 3, 0.16, 0.09, 0.03, 0.62, 0.02, K.trim);
      const n = 8, sw = (ww + 0.3) / n;
      for (let i = 0; i < n; i++) {
        const xa = x - ww / 2 - 0.15 + i * sw;
        W.quad([xa, 0.74, 0.55], [xa + sw, 0.74, 0.55], [xa + sw, 0.93, 0.02], [xa, 0.93, 0.02], i % 2 ? K.trim : col, 0);
      }
      W.box(x + ww / 2 + 0.2, 0, 0.45, 0.28, 0.42, 0.04, [0.34, 0.30, 0.28]);
    }
    // Ground-floor bay window (erker) with side panes and a flat zinc roof.
    function bayWindow(W, x, ww, brick, lit) {
      const bw = ww + 0.3, bd = 0.38, bh = 0.86, p = lit ? K.lit : K.glass, em = lit ? 0.66 : 0;
      W.box(x, 0, bd / 2, bw, bh, bd, brick);
      W.box(x, bh, bd / 2 + 0.02, bw + 0.14, 0.05, bd + 0.1, K.zinc);
      W.box(x, 0.12, bd + 0.02, bw - 0.04, 0.07, 0.04, K.trim);
      W.quad([x - bw / 2 + 0.07, 0.2, bd + 0.025], [x + bw / 2 - 0.07, 0.2, bd + 0.025], [x + bw / 2 - 0.07, 0.8, bd + 0.025], [x - bw / 2 + 0.07, 0.8, bd + 0.025], p, em);
      W.quad([x - 0.016, 0.2, bd + 0.05], [x + 0.016, 0.2, bd + 0.05], [x + 0.016, 0.8, bd + 0.05], [x - 0.016, 0.8, bd + 0.05], K.trim, 0);
      for (const s of [-1, 1]) {
        const xx = x + s * (bw / 2 + 0.02);
        W.quadOut([xx, 0.2, 0.07], [xx, 0.2, bd - 0.05], [xx, 0.8, bd - 0.05], [xx, 0.8, 0.07], p, em, [x, 0.4, bd / 2]);
      }
    }
    function facade(W, w, floors, o, r, front) {
      const FH = 0.95, two = w >= 1.75;
      const xs = two ? [-w * 0.26, w * 0.26] : [0];
      const ww = two ? 0.5 : 0.46, tall = o.kind === 'canal' ? 0.14 : 0;
      const doorI = front ? (o.doorLeft ? 0 : xs.length - 1) : -1;
      const opts = { lintel: o.lintel, shutter: o.shutter, frame: o.frame };
      const fl = o.flowerBox ? [FLOWERS[(o.flowerBox) % FLOWERS.length], FLOWERS[(o.flowerBox + 2) % FLOWERS.length], GREENS[1]] : null;
      for (let f = 0; f < floors; f++) {
        for (let i = 0; i < xs.length; i++) {
          if (front && f === 0 && i === doorI) continue;
          if (front && f === 0 && o.shop) { shopFront(W, xs[i], w * 0.46, o.awning, r); continue; }
          if (front && f === 0 && o.bay) { bayWindow(W, xs[i], ww, o.brick, r() < 0.7); continue; }
          const lit = r() < (o.litP === undefined ? 0.58 : o.litP);
          const wo = Object.assign({ cool: lit && r() < 0.16 }, opts);
          if (fl && f > 0 && front) wo.flowers = fl;
          if (!front && f === 0 && i === xs.length - 1) { win(W, xs[i], 0.12, 0.62, 0.74, lit, wo); continue; }
          win(W, xs[i], f === 0 ? 0.25 : f * FH + 0.2, ww, 0.52 + (f === 0 ? tall * 0.7 : tall), lit, wo);
        }
      }
      if (front) door(W, xs[doorI], 0.42, 0.72, o.door, { canopy: o.canopy, lamp: o.lamp });
    }
    function sideWall(Ws, d, floors, r, o) {
      for (let f = 1; f < floors; f++) win(Ws, 0, f * 0.95 + 0.2, 0.46, 0.52, r() < 0.5, { frame: o && o.frame });
      if (floors > 1 && r() < 0.5) win(Ws, d * 0.28, 0.25, 0.4, 0.5, r() < 0.5, { frame: o && o.frame });
    }

    // ---------------------------------------------------------------- a Dutch house
    // F: frame at the footprint centre, y = 0, front toward +z.
    // o: w, d, floors, kind ('canal' = gable to the street, 'terrace' = ridge along the street, 'cottage' = simple gable),
    //    gable (key of GABLES), brick, roof, door, endL/endR (exposed ends), pv, dormer, chimney, heat, ext, lamp.
    function dutchHouse(F, o, r) {
      const w = o.w, d = o.d, FH = 0.95, H = o.floors * FH;
      const Wf = F.sub(0, d / 2, 0), Wr = F.sub(0, -d / 2, PI);
      F.box(0, 0, 0, w, H, d, o.brick);
      Wf.box(0, 0, 0.015, w, 0.17, 0.03, K.plinth);
      Wr.box(0, 0, 0.015, w, 0.17, 0.03, K.plinth);
      facade(Wf, w, o.floors, o, r, true);
      facade(Wr, w, o.floors, o, r, false);
      if (o.endL) sideWall(F.sub(-w / 2, 0, PI / 2), d, o.floors, r, o);
      if (o.endR) sideWall(F.sub(w / 2, 0, -PI / 2), d, o.floors, r, o);
      if (o.ext) rearExt(Wr, w, tone(o.brick, 1.05), r() < 0.6);
      if (o.heat) heatPump(Wr, o.heatX === undefined ? -w * 0.3 : o.heatX);
      const lit = () => r() < 0.55;
      if (o.kind === 'terrace') {
        const rh = o.rh || d * 0.3, hv = d / 2, ov = 0.13, drop = rh * ov / hv;
        F.gable(0, H, 0, w, d, rh, o.roof, 0, 'x', { ovV: ov, ovU0: o.endL ? 0.06 : 0, ovU1: o.endR ? 0.06 : 0, ends: [false, false] });
        for (const s of [-1, 1]) {
          F.tri([s * w / 2, H, s > 0 ? d / 2 : -d / 2], [s * w / 2, H, s > 0 ? -d / 2 : d / 2], [s * w / 2, H + rh, 0], o.brick);
        }
        // gutters along both eaves
        F.box(0, H - drop - 0.05, hv + ov, w, 0.07, 0.06, K.trim);
        F.box(0, H - drop - 0.05, -hv - ov, w, 0.07, 0.06, K.trim);
        for (const sd of [1, -1]) {
          const busy = (o.pv && (o.pvSide || 1) === sd) || (o.dormer && (o.dormerSide || 1) === sd);
          if (!busy) roofLines(F, 'x', H, rh, hv, ov, sd, -w / 2 + 0.03, w / 2 - 0.03, 4, tone(o.roof, 0.82));
        }
        if (o.dormer) dormer(F, o.dormerX || 0, o.dormerSide || 1, H, rh, d, ov, K.trim, lit());
        if (o.pv) {
          const same = o.dormer && (o.dormerSide || 1) === (o.pvSide || 1);
          roofPV(F, 'x', H, rh, hv, ov, o.pvSide || 1, same ? w * 0.06 : -w * 0.38, w * 0.43, 0.22, 0.8, same ? 2 : 3, 2);
        }
        if (o.chimney) chimney(F, o.chimneyX === undefined ? w * 0.34 : o.chimneyX, 0, H + rh + 0.42, tone(o.brick, 0.85));
      } else {
        const rh = o.rh || w * 0.52, ov = 0.0;
        if (o.kind === 'canal') {
          F.gable(0, H, -0.07, d + 0.06, w, rh, o.roof, 0, 'z', { ends: [true, false] });
          const g = profileGable(Wf, w, H, rh, GABLES[o.gable || 'step'], o.brick, K.cream);
          Wf.box(0, H - 0.07, 0.035, w + 0.03, 0.095, 0.07, K.cream);
          // attic window and hoist beam
          win(Wf, 0, H + 0.2, 0.32, 0.42, lit(), { frame: o.frame, noSill: false });
          if (o.hoist) { Wf.box(0, g.top - 0.02, 0.2, 0.07, 0.07, 0.42, K.wood); Wf.box(0, g.top - 0.2, 0.4, 0.03, 0.2, 0.03, K.plinth); }
          roofLines(F, 'z', H, rh, w / 2, 0, 1, -d / 2 + 0.05, d / 2 - 0.2, 3, tone(o.roof, 0.82));
          if (o.pv) roofPV(F, 'z', H, rh, w / 2, 0, -1, -d * 0.36, d * 0.2, 0.2, 0.78, 3, 2);
          else roofLines(F, 'z', H, rh, w / 2, 0, -1, -d / 2 + 0.05, d / 2 - 0.2, 3, tone(o.roof, 0.82));
          if (o.chimney) chimney(F, 0, -d * 0.18, H + rh + 0.4, tone(o.brick, 0.85));
        } else {
          // cottage: ridge along z, brick-coloured gable triangle under the overhanging roof
          F.gable(0, H, 0, d + 0.2, w, rh, o.roof, 0, 'z', { ovV: 0.07, ends: [false, false] });
          Wf.tri([-w / 2, H, 0], [w / 2, H, 0], [0, H + rh, 0], o.brick);
          Wr.tri([-w / 2, H, 0], [w / 2, H, 0], [0, H + rh, 0], o.brick);
          // white barge boards along the front rake
          const zr = d / 2 + 0.1, drop = rh * 0.07 / (w / 2);
          for (const s of [-1, 1]) {
            F.quad([s * (w / 2 + 0.07), H - drop - 0.05, zr + 0.01], [s * (w / 2 + 0.07), H - drop + 0.02, zr + 0.01], [0, H + rh + 0.02, zr + 0.01], [0, H + rh - 0.05, zr + 0.01], K.trim, 0);
          }
          win(Wf, 0, H + 0.14, 0.3, 0.36, lit(), { frame: o.frame });
          roofLines(F, 'z', H, rh, w / 2, 0.07, 1, -d / 2, d / 2, 4, tone(o.roof, 0.82));
          if (o.pv) roofPV(F, 'z', H, rh, w / 2, 0.07, -1, -d * 0.36, d * 0.34, 0.2, 0.8, 3, 2);
          else roofLines(F, 'z', H, rh, w / 2, 0.07, -1, -d / 2, d / 2, 4, tone(o.roof, 0.82));
          if (o.chimney) chimney(F, w * 0.12, -d * 0.2, H + rh + 0.4, tone(o.brick, 0.85));
        }
      }
    }

    // ---------------------------------------------------------------- gardens
    function frontGarden(F, w, d, gd, doorX, r, o) {
      if (gd < 0.3) return;
      const z0 = d / 2, z1 = d / 2 + gd;
      F.flat(-w / 2, z0, w / 2, z1, 0.03, K.lawn);
      F.flat(doorX - 0.17, z0 + 0.28, doorX + 0.17, z1, 0.055, K.paving);
      const kind = r();
      const hc = pick(r, GREENS);
      const segs = [[-w / 2, doorX - 0.26], [doorX + 0.26, w / 2]];
      for (const [a, b] of segs) {
        if (b - a < 0.1) continue;
        if (kind < 0.55) F.box((a + b) / 2, 0, z1 - 0.1, b - a, 0.3, 0.2, hc);
        else { F.box((a + b) / 2, 0, z1 - 0.05, b - a, 0.2, 0.035, K.trim); }
      }
      if (gd > 0.9) {
        const sx = (doorX > 0 ? -1 : 1) * w * 0.28;
        if (r() < 0.55) F.sphere(sx, 0.2, z0 + 0.55, 0.2 + r() * 0.08, 3, 6, pick(r, GREENS), 0, 1.0);
        else {
          F.flat(sx - 0.28, z0 + 0.3, sx + 0.28, z0 + 0.6, 0.05, K.soil);
          for (let i = 0; i < 3; i++) F.box(sx - 0.2 + i * 0.2, 0.05, z0 + 0.45, 0.09, 0.1, 0.09, pick(r, FLOWERS));
        }
        if (r() < 0.3) F.box(doorX + (doorX > 0 ? 0.42 : -0.42), 0, z0 + 0.35, 0.16, 0.26, 0.14, r() < 0.5 ? [0.30, 0.50, 0.32] : [0.34, 0.38, 0.44]);
      }
    }
    function backGarden(F, w, d, bg, r, o) {
      if (bg < 0.4) return;
      const z0 = -d / 2, z1 = -d / 2 - bg;
      F.flat(-w / 2, z1, w / 2, z0, 0.03, K.lawn);
      F.box(0, 0, z1 - 0.015, w, 0.34, 0.03, K.wood);
      F.box(-w / 2 + 0.015, 0, (z0 + z1) / 2, 0.03, 0.3, bg, K.wood);
      if (o && o.fenceR) F.box(w / 2 - 0.015, 0, (z0 + z1) / 2, 0.03, 0.3, bg, K.wood);
      const k = r();
      if (bg > 1.3) {
        if (k < 0.34) {
          F.box(w * 0.2, 0, z1 + 0.42, 0.7, 0.5, 0.55, [0.58, 0.44, 0.30]);
          F.gable(w * 0.2, 0.5, z1 + 0.42, 0.78, 0.62, 0.22, [0.34, 0.37, 0.42], 0, 'x');
        } else if (k < 0.52) {
          F.cyl(w * 0.18, 0.12, z1 + 0.6, 0.42, 0.42, 0.02, 10, [0.20, 0.22, 0.26], 0);
          F.cyl(w * 0.18, 0.02, z1 + 0.6, 0.38, 0.38, 0.1, 8, [0.24, 0.30, 0.52], 0);
        } else if (k < 0.7) {
          F.flat(-w * 0.34, z1 + 0.2, w * 0.2, z1 + 0.7, 0.05, K.soil);
          for (let i = 0; i < 4; i++) F.box(-w * 0.3 + i * 0.28, 0.05, z1 + 0.45, 0.06, 0.07, 0.4, [0.40, 0.62, 0.30]);
        } else if (k < 0.85) {
          F.sphere(-w * 0.2, 0.62, z1 + 0.55, 0.38, 3, 6, pick(r, GREENS), 0, 1.1);
          F.cyl(-w * 0.2, 0, z1 + 0.55, 0.05, 0.04, 0.45, 5, [0.47, 0.34, 0.23], 0);
        } else {
          F.cyl(0, 0, z1 + 0.5, 0.03, 0.03, 0.55, 4, K.stone, 0);
          F.cone(0, 0.5, z1 + 0.5, 0.42, 0.14, 8, 0, pick(r, FLOWERS), 0);
        }
      }
    }

    // ---------------------------------------------------------------- placement helpers
    const fits = (x0, x1, z0, z1, rr) => {
      const q = rr === undefined ? 0.1 : rr;
      const nx = Math.max(1, Math.ceil((x1 - x0) / 1.2)), nz = Math.max(1, Math.ceil((z1 - z0) / 1.2));
      for (let i = 0; i <= nx; i++) for (let j = 0; j <= nz; j++) {
        if (!api.clear(x0 + (x1 - x0) * i / nx, z0 + (z1 - z0) * j / nz, q)) return false;
      }
      return true;
    };
    // Reserve a rectangle with discs (nature fills around claims).
    const claimRect = (x0, x1, z0, z1) => {
      const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, hx = (x1 - x0) / 2, hz = (z1 - z0) / 2;
      const rr = Math.min(hx, hz) + 0.2;
      if (Math.min(hx, hz) > 2.4) {
        // large area: a grid of small overlapping discs that hug the rectangle
        const nx = Math.ceil((x1 - x0) / 2.3), nz = Math.ceil((z1 - z0) / 2.3);
        const sx = (x1 - x0) / nx, sz = (z1 - z0) / nz, rd = 0.5 * Math.hypot(sx, sz) + 0.04;
        for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) api.claim(x0 + (i + 0.5) * sx, z0 + (j + 0.5) * sz, rd);
        return;
      }
      if (hx >= hz) {
        const n = Math.max(1, Math.ceil((2 * (hx - rr)) / (rr * 1.3)) + 1);
        for (let i = 0; i < n; i++) api.claim(n === 1 ? cx : lerp(x0 + rr - 0.2, x1 - rr + 0.2, i / (n - 1)), cz, rr);
      } else {
        const n = Math.max(1, Math.ceil((2 * (hz - rr)) / (rr * 1.3)) + 1);
        for (let i = 0; i < n; i++) api.claim(cx, n === 1 ? cz : lerp(z0 + rr - 0.2, z1 - rr + 0.2, i / (n - 1)), rr);
      }
    };
    const roundTree = (F, x, z, s, k) => {
      F.cyl(x, 0, z, 0.11 * s, 0.08 * s, 0.9 * s, 6, C_TRUNK, 0);
      F.sphere(x, 1.35 * s, z, 0.78 * s, 3, 7, GREENS[k % 4], 0, 1.05);
      F.sphere(x + 0.3 * s, 1.05 * s, z + 0.12 * s, 0.5 * s, 3, 6, GREENS[(k + 1) % 4], 0, 1.0);
    };
    const C_TRUNK = api.C.trunk;

    // ---------------------------------------------------------------- church (tower at the west end, nave along x)
    function lancet(W, x, y0, ww, hh, col, em) {
      const sw = ww / 2 + 0.07;
      W.box(x, y0 - 0.07, 0.02, ww + 0.14, hh + 0.07, 0.04, K.cream);
      W.tri([x - sw, y0 + hh, 0.04], [x + sw, y0 + hh, 0.04], [x, y0 + hh + ww * 0.95 + 0.1, 0.04], K.cream, 0);
      W.quad([x - ww / 2, y0, 0.065], [x + ww / 2, y0, 0.065], [x + ww / 2, y0 + hh, 0.065], [x - ww / 2, y0 + hh, 0.065], col, em);
      W.tri([x - ww / 2, y0 + hh, 0.065], [x + ww / 2, y0 + hh, 0.065], [x, y0 + hh + ww * 0.95, 0.065], col, em);
      W.quad([x - 0.014, y0, 0.088], [x + 0.014, y0, 0.088], [x + 0.014, y0 + hh + ww * 0.55, 0.088], [x - 0.014, y0 + hh + ww * 0.55, 0.088], K.cream, 0);
    }
    function clockFace(W, x, y, r, em) {
      const n = 10;
      for (let k = 0; k < n; k++) {
        const a0 = (k / n) * 2 * PI, a1 = ((k + 1) / n) * 2 * PI;
        W.tri([x, y, 0.05], [x + Math.cos(a0) * r, y + Math.sin(a0) * r, 0.05], [x + Math.cos(a1) * r, y + Math.sin(a1) * r, 0.05], [0.97, 0.93, 0.80], em);
      }
      const hand = (ang, len, th) => {
        const c = Math.cos(ang), s = Math.sin(ang), px = -s * th / 2, py = c * th / 2;
        W.quad([x - px, y - py, 0.075], [x + c * len - px, y + s * len - py, 0.075], [x + c * len + px, y + s * len + py, 0.075], [x + px, y + py, 0.075], [0.22, 0.22, 0.26], 0);
      };
      hand(1.15, r * 0.62, 0.05);
      hand(-0.4, r * 0.85, 0.035);
    }
    function church(x, z) {
      if (!fits(x - 6.8, x + 6.8, z - 2.9, z + 2.9)) return;
      const F = mkF(main, x, z, 0, -1);
      const L = 9.6, Wn = 3.4, Hn = 2.5, rh = 1.55, tx = -5.45;
      const brick = [0.66, 0.36, 0.29], brickD = [0.58, 0.31, 0.26], slate = [0.29, 0.32, 0.39];
      F.flat(-L / 2 - 2.0, -Wn / 2 - 1.2, L / 2 + 1.7, Wn / 2 + 1.4, 0.04, K.gravel);
      F.box(0, 0, 0, L, Hn, Wn, brick);
      F.box(0, 0, 0, L + 0.08, 0.28, Wn + 0.08, K.plinth);
      F.box(0, Hn - 0.12, 0, L + 0.14, 0.14, Wn + 0.14, K.cream);
      F.gable(0, Hn, 0, L, Wn, rh, slate, 0, 'x', { ovV: 0.2, ovU1: 0.14, ends: [false, false] });
      F.tri([L / 2, Hn, Wn / 2], [L / 2, Hn, -Wn / 2], [L / 2, Hn + rh, 0], brick);
      F.box(0, Hn + rh - 0.02, 0, L, 0.09, 0.14, K.zinc);
      for (const dx of [-2.8, 0.2, 3.0]) dormer(F, dx, 1, Hn, rh, Wn, 0.2, brick, true);
      roofLines(F, 'x', Hn, rh, Wn / 2, 0.2, -1, -L / 2 + 0.05, L / 2 - 0.05, 4, tone(slate, 0.82));
      for (const sgn of [1, -1]) {
        const Ws = F.sub(0, sgn * Wn / 2, sgn > 0 ? 0 : PI);
        for (let i = 0; i < 5; i++) {
          const bx = -4.0 + i * 2.0;
          Ws.box(bx, 0, 0.17, 0.3, 1.95, 0.34, brickD);
          Ws.box(bx, 1.95, 0.12, 0.24, 0.52, 0.24, brickD);
          Ws.box(bx, 2.47, 0.12, 0.3, 0.05, 0.3, K.cream);
        }
        const cols = [[1.0, 0.82, 0.52], [0.98, 0.70, 0.44], [0.62, 0.74, 0.96], [1.0, 0.82, 0.52]];
        for (let i = 0; i < 4; i++) lancet(Ws, -3.0 + i * 2.0, 0.62, 0.46, 1.1, cols[i], sgn > 0 ? 0.7 : 0.55);
      }
      // apse and east rose window
      F.cyl(L / 2 + 0.25, 0, 0, 1.4, 1.4, 2.1, 6, brick, 0);
      F.cone(L / 2 + 0.25, 2.1, 0, 1.62, 1.25, 6, 0, slate, 0);
      // tower
      const T = 2.2;
      F.box(tx, 0, 0, T, 3.0, T, brick);
      F.box(tx, 0, 0, T + 0.08, 0.26, T + 0.08, K.plinth);
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) F.box(tx + sx * (T / 2 + 0.1), 0, sz * (T / 2 + 0.1), 0.3, 2.3, 0.3, brickD);
      F.box(tx, 2.96, 0, T + 0.2, 0.1, T + 0.2, K.cream);
      F.box(tx, 3.06, 0, 2.02, 1.5, 2.02, brick);
      F.box(tx, 4.56, 0, 2.34, 0.1, 2.34, K.cream);
      F.box(tx, 4.66, 0, 2.02, 1.32, 2.02, brick);
      F.box(tx, 5.98, 0, 2.5, 0.14, 2.5, K.cream);
      for (const [lx, lz, rotF] of [[0, 1, 0], [0, -1, PI], [-1, 0, PI / 2], [1, 0, -PI / 2]]) {
        const hw3 = T / 2, hw2 = 1.01;
        const W1 = F.sub(tx + lx * hw3, lz * hw3, rotF), W2 = F.sub(tx + lx * hw2, lz * hw2, rotF), W3 = F.sub(tx + lx * hw2, lz * hw2, rotF);
        lancet(W1, 0, 0.9, 0.42, 1.0, [1.0, 0.82, 0.52], 0.65);
        clockFace(W2, 0, 3.8, 0.4, 0.7);
        lancet(W3, 0, 4.78, 0.5, 0.78, [0.17, 0.19, 0.23], 0);
        if (lx === -1) door(W1, 0, 0.5, 0.78, [0.40, 0.27, 0.20], { canopy: K.cream });
      }
      F.pyr(tx, 6.12, 0, 2.0, 2.0, 3.6, slate, 0);
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
        F.box(tx + sx * 1.1, 6.12, sz * 1.1, 0.22, 0.34, 0.22, K.cream);
        F.pyr(tx + sx * 1.1, 6.46, sz * 1.1, 0.28, 0.28, 0.3, slate, 0);
      }
      F.box(tx, 9.72, 0, 0.05, 0.5, 0.05, [0.92, 0.76, 0.34]);
      F.box(tx, 9.98, 0, 0.26, 0.05, 0.05, [0.92, 0.76, 0.34]);
      F.sphere(tx, 9.7, 0, 0.09, 2, 4, [0.92, 0.76, 0.34], 0, 1);
      // churchyard: headstones in two rows behind the nave, a yew tree at the apse, and a low hedge along the street side
      for (let row = 0; row < 2; row++) for (let i = 0; i < 9; i++) {
        const gx = -4.6 + i * 1.05 + row * 0.5, gz = -Wn / 2 - 0.5 - row * 0.62;
        F.box(gx, 0.04, gz, 0.2, 0.3 + ((i * 7 + row * 3) % 4) * 0.03, 0.05, [0.72, 0.72, 0.70]);
        F.box(gx, 0.04, gz + 0.12, 0.2, 0.025, 0.2, [0.62, 0.66, 0.54]);
      }
      F.cyl(L / 2 + 1.55, 0, -1.05, 0.12, 0.1, 0.5, 6, [0.40, 0.30, 0.22], 0);
      F.sphere(L / 2 + 1.55, 0.95, -1.05, 0.62, 3, 7, [0.20, 0.42, 0.26], 0, 1.1);
      F.box(0, 0, -Wn / 2 - 1.05, L + 3.4, 0.3, 0.2, K.hedge);
      F.box(-L / 2 - 1.8, 0, -0.2, 0.2, 0.3, Wn + 2.1, K.hedge);
      claimRect(x - L / 2 - 2.2, x + L / 2 + 1.9, z - Wn / 2 - 1.3, z + Wn / 2 + 1.5);
    }

    // ---------------------------------------------------------------- apartment block
    // F: frame at the centre, local +z = garden/balcony side, local -z = entrance side.
    function tiltPV(F, x, y, z, w) {
      const ref = [x, y - 0.5, z];
      F.quadOut([x - w / 2, y + 0.12, z + 0.34], [x + w / 2, y + 0.12, z + 0.34], [x + w / 2, y + 0.46, z - 0.34], [x - w / 2, y + 0.46, z - 0.34], K.pvFrame, 0.03, ref);
      const m = 4;
      for (let i = 0; i < m; i++) {
        const xa = x - w / 2 + (w / m) * i + 0.02, xb = x - w / 2 + (w / m) * (i + 1) - 0.02;
        F.quadOut([xa, y + 0.14, z + 0.32], [xb, y + 0.14, z + 0.32], [xb, y + 0.45, z - 0.32], [xa, y + 0.45, z - 0.32], K.pv, 0.05, ref);
      }
      for (const s of [-1, 1]) F.tri([x + s * w / 2, y, z + 0.34], [x + s * w / 2, y + 0.12, z + 0.34], [x + s * w / 2, y + 0.46, z - 0.34], K.steel, 0);
    }
    function apartment(F, w, d, floors, o, r) {
      const FH = 0.95, H = floors * FH;
      const Wb = F.sub(0, d / 2, 0), We = F.sub(0, -d / 2, PI);
      F.box(0, 0, 0, w, H, d, o.brick);
      F.box(0, 0, 0, w + 0.07, 0.22, d + 0.07, K.plinth);
      F.box(0, H, 0, w + 0.26, 0.16, d + 0.26, o.cornice || K.cream);
      const nb = Math.max(3, 2 * Math.round((w / 1.25 - 1) / 2) + 1), pitch = w / nb, mid = (nb - 1) / 2;
      for (let f = 1; f < floors; f++) {
        We.box(0, f * FH - 0.04, 0.02, w + 0.02, 0.08, 0.04, o.band || K.cream);
        Wb.box(0, f * FH - 0.04, 0.02, w + 0.02, 0.08, 0.04, o.band || K.cream);
      }
      for (let f = 0; f < floors; f++) {
        for (let i = 0; i < nb; i++) {
          const x = -w / 2 + (i + 0.5) * pitch;
          // entrance side
          if (!(f === 0 && i === mid)) win(We, x, f * FH + 0.22, pitch * 0.46, 0.56, r() < 0.55, { cool: r() < 0.15 });
          // balcony side
          const bal = f > 0 && ((i + f) % 2 === 0);
          if (bal) {
            const bw = pitch * 0.8;
            Wb.box(x, f * FH + 0.02, 0.28, bw, 0.065, 0.56, o.balcony || K.white);
            Wb.box(x, f * FH + 0.085, 0.55, bw, 0.3, 0.03, o.rail || [0.74, 0.84, 0.90]);
            for (const s of [-1, 1]) Wb.box(x + s * (bw / 2 - 0.015), f * FH + 0.085, 0.28, 0.03, 0.3, 0.5, o.rail || [0.74, 0.84, 0.90]);
            win(Wb, x, f * FH + 0.12, pitch * 0.42, 0.7, r() < 0.55, { noSill: true });
          } else {
            win(Wb, x, f * FH + 0.22, pitch * 0.46, 0.56, r() < 0.55, { cool: r() < 0.15 });
          }
        }
      }
      // entrance with a canopy and glass doors
      We.box(0, 0.0, 0.0225, 1.1, 0.95, 0.045, K.trim);
      We.quad([-0.46, 0.06, 0.07], [0.46, 0.06, 0.07], [0.46, 0.84, 0.07], [-0.46, 0.84, 0.07], K.lit, 0.7);
      We.box(0, 0.02, 0.092, 0.03, 0.82, 0.02, K.trim);
      We.box(0, 0.98, 0.42, 1.8, 0.07, 0.84, o.canopyCol || K.dark);
      for (const s of [-1, 1]) We.box(s * 0.82, 0, 0.78, 0.05, 0.98, 0.05, K.steel);
      We.box(0, 0, 0.5, 1.5, 0.05, 1.0, K.stone);
      // end walls: one stair window per floor
      for (const [sx, rotF] of [[-1, PI / 2], [1, -PI / 2]]) {
        const Ws = F.sub(sx * w / 2, 0, rotF);
        for (let f = 0; f < floors; f++) win(Ws, 0, f * FH + 0.22, 0.4, 0.56, r() < 0.5, {});
      }
      // roof: plant, lift overrun, PV on stands
      const ry = H + 0.16;
      F.box(w * 0.3, ry, -d * 0.15, 1.4, 0.46, 0.9, [0.76, 0.78, 0.80]);
      F.box(w * 0.3 + 0.35, ry + 0.46, -d * 0.15, 0.4, 0.14, 0.4, K.steel);
      F.box(-w * 0.34, ry, 0.05, 0.9, 0.62, 0.9, o.brick);
      F.box(-w * 0.34, ry + 0.62, 0.05, 1.0, 0.05, 1.0, K.cream);
      const nrow = Math.floor((w * 0.5) / 1.0);
      for (let i = 0; i < nrow; i++) tiltPV(F, -w * 0.05 + i * 1.0 - (nrow - 1) * 0.5, ry, d * 0.2, 0.9);
      if (o.pent) {
        F.box(-w * 0.05, ry, 0, w * 0.42, 0.95, d * 0.55, o.brick2 || K.cream);
        F.box(-w * 0.05, ry + 0.95, 0, w * 0.42 + 0.2, 0.07, d * 0.55 + 0.2, K.zinc);
      }
    }

    // ---------------------------------------------------------------- town square
    function bench(x, z, rot) {
      const F = mkF(main, x, z, rot, -1);
      F.box(0, 0.26, 0, 0.9, 0.05, 0.3, K.wood);
      F.box(0, 0.31, -0.15, 0.9, 0.26, 0.04, K.wood);
      for (const s of [-1, 1]) F.box(s * 0.38, 0, 0, 0.05, 0.26, 0.26, [0.26, 0.28, 0.32]);
    }
    function lamp(x, z, em) {
      main.addBox(x, 0.8, z, 0.07, 1.6, 0.07, [0.28, 0.30, 0.34], 0, -1);
      main.addBox(x, 1.68, z, 0.24, 0.12, 0.24, [0.30, 0.32, 0.36], 0, -1);
      main.addBox(x, 1.6, z, 0.17, 0.07, 0.17, [1.0, 0.88, 0.62], em === undefined ? 0.9 : em, -1);
    }
    function stall(x, z, rot, k) {
      const F = mkF(main, x, z, rot, -1);
      const cols = [[0.86, 0.26, 0.22], [0.24, 0.52, 0.72], [0.90, 0.68, 0.22]];
      const c = cols[k % 3], w = 1.5, dd = 0.9;
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) F.box(sx * (w / 2 - 0.04), 0, sz * (dd / 2 - 0.04), 0.06, 1.1, 0.06, K.wood);
      F.box(0, 0, 0.15, w - 0.1, 0.5, 0.4, K.wood);
      const n = 6, sw = w / n;
      for (let i = 0; i < n; i++) {
        const xa = -w / 2 + i * sw, xb = xa + sw, col = i % 2 ? [0.97, 0.95, 0.90] : c;
        F.quadOut([xa, 1.02, dd / 2 + 0.12], [xb, 1.02, dd / 2 + 0.12], [xb, 1.22, -dd / 2], [xa, 1.22, -dd / 2], col, 0, [0, 0.3, 0]);
      }
      for (let i = 0; i < 4; i++) F.box(-0.5 + i * 0.33, 0.5, 0.18, 0.2, 0.12, 0.2, FLOWERS[(i + k) % FLOWERS.length]);
    }
    function planter(x, z, k) {
      main.addCylinder(x, 0, z, 0.26, 0.22, 0.3, 8, [0.62, 0.40, 0.30], 0, -1);
      main.addSphere(x, 0.46, z, 0.26, 2, 6, GREENS[k % 4], 0, -1, 1);
      main.addBox(x + 0.1, 0.62, z, 0.09, 0.09, 0.09, FLOWERS[k % FLOWERS.length], 0, -1);
    }
    function townSquare(x0, z0, x1, z1) {
      if (!fits(x0, x1, z0, z1)) return;
      const F = mkF(main, 0, 0, 0, -1);
      const cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
      F.flat(x0, z0, x1, z1, 0.04, K.paving);
      // darker paving inlay: border and a big ring around the fountain
      const bd = [0.66, 0.62, 0.58];
      F.flat(x0 + 0.3, z0 + 0.3, x1 - 0.3, z0 + 0.5, 0.065, bd);
      F.flat(x0 + 0.3, z1 - 0.5, x1 - 0.3, z1 - 0.3, 0.065, bd);
      F.flat(x0 + 0.3, z0 + 0.5, x0 + 0.5, z1 - 0.5, 0.065, bd);
      F.flat(x1 - 0.5, z0 + 0.5, x1 - 0.3, z1 - 0.5, 0.065, bd);
      flatRing(main, cx, 0.065, cz, 2.1, 2.45, 24, bd, 0, -1);
      // fountain
      main.addCylinder(cx, 0.04, cz, 1.0, 1.0, 0.28, 12, K.stone, 0, -1);
      main.addCylinder(cx, 0.335, cz, 0.88, 0.88, 0.01, 12, api.C.water, 0.12, -1);
      main.addCylinder(cx, 0.34, cz, 0.14, 0.09, 0.85, 8, K.stone, 0, -1);
      main.addCylinder(cx, 1.16, cz, 0.12, 0.42, 0.15, 8, K.stone, 0, -1);
      main.addCylinder(cx, 1.31, cz, 0.4, 0.4, 0.01, 8, api.C.water, 0.12, -1);
      // benches around the ring, facing the fountain
      for (let k = 0; k < 4; k++) {
        const a = k * PI / 2 + PI / 4, rr = 3.1;
        bench(cx + Math.cos(a) * rr, cz + Math.sin(a) * rr, a + PI / 2);
      }
      // lamps in the corners, trees along the south edge, planters, stalls on the east side
      for (const [lx, lz] of [[x0 + 0.9, z0 + 0.9], [x1 - 0.9, z0 + 0.9], [x0 + 0.9, z1 - 0.9], [x1 - 0.9, z1 - 0.9]]) lamp(lx, lz);
      const R = mkF(main, 0, 0, 0, -1);
      for (let i = 0; i < 4; i++) roundTree(R, lerp(x0 + 2.0, x1 - 2.0, i / 3), z1 - 1.5 - (i % 2) * 0.5, 1.15 + (i % 2) * 0.12, i);
      for (let i = 0; i < 6; i++) planter(lerp(x0 + 1.2, x1 - 1.2, i / 5), z0 + 1.05, i);
      stall(x1 - 2.4, cz - 1.2, PI / 2 * 0 + PI / 2, 0);
      stall(x1 - 2.4, cz + 1.0, PI / 2, 1);
      stall(x0 + 2.4, cz - 0.4, -PI / 2, 2);
      claimRect(x0 - 0.2, x1 + 0.2, z0 - 0.2, z1 + 0.2);
    }

    // ---------------------------------------------------------------- windmill (sails face the south-west)
    function windmill(x, z, s) {
      if (!fits(x - 1.8, x + 1.8, z - 1.8, z + 1.8)) return;
      const F = mkF(main, x, z, PI / 4, -1);
      const white = [0.93, 0.91, 0.84], thatch = [0.30, 0.26, 0.22], wood = [0.50, 0.37, 0.26];
      F.cyl(0, 0, 0, 1.45 * s, 0.98 * s, 4.3 * s, 8, white, 0);
      F.cyl(0, 0, 0, 1.55 * s, 1.5 * s, 0.35 * s, 8, K.plinth, 0);
      F.cyl(0, 1.7 * s, 0, 1.78 * s, 1.78 * s, 0.1, 8, wood, 0);
      for (let k = 0; k < 8; k++) {
        const a = k * PI / 4 + PI / 8;
        F.box(Math.cos(a) * 1.7 * s, 1.8 * s, Math.sin(a) * 1.7 * s, 0.05, 0.28, 0.05, wood);
      }
      F.cyl(0, 4.3 * s, 0, 1.08 * s, 0.9 * s, 0.14, 8, wood, 0);
      F.cone(0, 4.44 * s, 0, 1.08 * s, 0.95 * s, 8, 0, thatch, 0);
      F.box(0, 4.55 * s, 0, 0.3, 0.3, 1.0 * s + 0.4, wood);
      const W = F.sub(0, 1.2 * s, 0);
      door(W, 0, 0.5, 0.8, [0.40, 0.27, 0.20], { canopy: K.dark });
      for (const wy of [2.3, 3.4]) win(W, 0, wy * s, 0.28, 0.4, true, { noMull: true });
      const hx = 0, hy = 4.55 * s, zS = 0.62 * s + 0.56;
      const q = (u0, u1, v0, v1, ang, zz, col) => {
        const c = Math.cos(ang), sn = Math.sin(ang);
        const P = (u, v) => [hx + c * u - sn * v, hy + sn * u + c * v, zz];
        F.quad(P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1), col, 0);
      };
      for (let k = 0; k < 4; k++) {
        const ang = 0.5 + k * PI / 2, Ls = 4.5;
        q(0.1, Ls, -0.06, 0.06, ang, zS, wood);
        q(0.7, Ls - 0.1, 0.1, 0.92, ang, zS + 0.02, [0.95, 0.92, 0.82]);
        q(0.7, Ls - 0.1, 0.92, 1.0, ang, zS + 0.04, wood);
        q(0.7, Ls - 0.1, 0.1, 0.17, ang, zS + 0.04, wood);
        for (let j = 0; j < 5; j++) q(0.8 + j * 0.74, 0.86 + j * 0.74, 0.1, 1.0, ang, zS + 0.04, wood);
      }
      F.box(0, 4.55 * s - 0.08, zS - 0.08, 0.34, 0.34, 0.16, K.dark);
      claimRect(x - 2.2, x + 2.2, z - 2.2, z + 2.2);
    }

    // ---------------------------------------------------------------- allotment gardens (volkstuinen)
    function allotments(x0, x1, z0, z1, seed) {
      if (!fits(x0, x1, z0, z1)) return;
      const r = api.rng(seed), F = mkF(main, 0, 0, 0, -1);
      F.flat(x0, z0, x1, z1, 0.03, [0.46, 0.64, 0.35]);
      const pw = 2.5, pd = 1.8, nx = Math.floor((x1 - x0) / pw), nz = Math.floor((z1 - z0) / pd);
      const shedCols = [[0.62, 0.42, 0.30], [0.30, 0.52, 0.56], [0.90, 0.84, 0.70], [0.74, 0.30, 0.26], [0.42, 0.56, 0.38]];
      for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) {
        const cx = x0 + (i + 0.5) * pw, cz = z0 + (j + 0.5) * pd;
        F.flat(cx - 1.05, cz - 0.7, cx + 0.15, cz + 0.75, 0.05, K.soil);
        for (let k = 0; k < 3; k++) F.box(cx - 0.8 + k * 0.38, 0.05, cz + 0.02, 0.1, 0.1 + r() * 0.1, 1.2, pick(r, [[0.42, 0.64, 0.30], [0.34, 0.56, 0.28], [0.80, 0.36, 0.30], [0.60, 0.70, 0.30]]));
        const sx = cx + 0.78, sz = cz - 0.3 + (r() - 0.5) * 0.3, col = pick(r, shedCols);
        F.box(sx, 0, sz, 0.56, 0.5, 0.56, col);
        F.box(sx, 0.5, sz, 0.68, 0.05, 0.68, [0.30, 0.32, 0.37]);
        win(F.sub(sx, sz + 0.28, 0), 0, 0.15, 0.22, 0.2, r() < 0.4, { noMull: true, noSill: true });
        if (r() < 0.5) F.sphere(cx + 0.7, 0.2, cz + 0.55, 0.2, 2, 5, pick(r, GREENS), 0, 1);
        if (r() < 0.4) F.box(cx - 0.9, 0.05, cz - 0.55, 0.18, 0.16, 0.18, pick(r, FLOWERS));
      }
      F.box((x0 + x1) / 2, 0, z1 - 0.06, x1 - x0, 0.3, 0.14, K.hedge);
      claimRect(x0 - 0.2, x1 + 0.2, z0 - 0.2, z1 + 0.2);
    }

    // ---------------------------------------------------------------- sports field and playground (south lawn)
    function goalPost(F, x, dir) {
      for (const sz of [-1, 1]) F.box(x, 0.05, sz * 0.5, 0.05, 0.55, 0.05, K.white);
      F.box(x, 0.6, 0, 0.05, 0.05, 1.05, K.white);
      F.box(x + dir * 0.28, 0.05, 0, 0.02, 0.55, 1.0, [0.86, 0.88, 0.88]);
    }
    function sportsField(cx, cz) {
      if (!fits(cx - 6.0, cx + 9.2, cz - 1.8, cz + 1.8)) return;
      const F = mkF(main, cx, cz, 0, -1);
      const w = 10.2, d = 3.0, stripes = 8, Hh = 1.15, ap = 0.3;
      F.flat(-w / 2 - ap, -d / 2 - ap, w / 2 + ap, d / 2 + ap, 0.03, K.gravel);
      for (let i = 0; i < stripes; i++) F.flat(-w / 2 + i * w / stripes, -d / 2, -w / 2 + (i + 1) * w / stripes, d / 2, 0.05, i % 2 ? [0.40, 0.65, 0.35] : [0.36, 0.60, 0.32]);
      const wl = [0.94, 0.94, 0.90], lw = 0.05;
      F.flat(-w / 2, -d / 2, w / 2, -d / 2 + lw, 0.075, wl);
      F.flat(-w / 2, d / 2 - lw, w / 2, d / 2, 0.075, wl);
      F.flat(-w / 2, -d / 2, -w / 2 + lw, d / 2, 0.075, wl);
      F.flat(w / 2 - lw, -d / 2, w / 2, d / 2, 0.075, wl);
      F.flat(-lw / 2, -d / 2, lw / 2, d / 2, 0.075, wl);
      const c = F.P(0, 0, 0);
      flatRing(main, c[0], 0.075, c[2], 0.5, 0.55, 16, wl, 0, -1);
      goalPost(F, -w / 2 - 0.02, -1);
      goalPost(F, w / 2 + 0.02, 1);
      // floodlight masts at two corners, dugout benches on the north side
      for (const [lx, lz] of [[-w / 2 - 0.2, -d / 2 - 0.2], [w / 2 + 0.2, d / 2 + 0.2]]) {
        F.box(lx, 0, lz, 0.07, 2.4, 0.07, K.steel);
        F.box(lx, 2.4, lz, 0.5, 0.1, 0.2, K.dark);
        F.box(lx, 2.3, lz + (lz < 0 ? 0.11 : -0.11), 0.42, 0.07, 0.03, [1.0, 0.92, 0.72], 0.8);
      }
      for (const bx of [-1.4, 1.4]) {
        F.box(bx, 0.22, d / 2 + 0.13, 1.0, 0.04, 0.18, K.wood);
        F.box(bx, 0.22, d / 2 + 0.24, 1.0, 0.26, 0.03, K.wood);
        for (const sx of [-1, 1]) F.box(bx + sx * 0.4, 0.03, d / 2 + 0.13, 0.05, 0.19, 0.14, K.dark);
      }
      // clubhouse at the east end, door and big windows towards the pitch
      const Cx = w / 2 + 2.2;
      const Ch = F.sub(Cx, 0, PI / 2);
      Ch.box(0, 0, 0, 3.0, Hh, 2.0, [0.90, 0.82, 0.66]);
      Ch.box(0, 0, 0, 3.06, 0.18, 2.06, K.plinth);
      Ch.box(0, Hh, 0, 3.3, 0.1, 2.3, [0.34, 0.50, 0.58]);
      Ch.box(0, Hh + 0.1, 0.25, 1.6, 0.12, 0.7, K.zinc);
      const Cw = Ch.sub(0, 1.0, 0);
      win(Cw, -0.85, 0.3, 0.6, 0.5, true, {});
      win(Cw, 0.1, 0.3, 0.6, 0.5, true, {});
      door(Cw, 1.0, 0.4, 0.72, [0.30, 0.52, 0.56], { canopy: K.dark, lamp: true });
      const Cs = Ch.sub(-1.5, 0, PI / 2);
      win(Cs, 0, 0.3, 0.5, 0.5, false, {});
      F.box(Cx + 0.9, 0, -1.3, 0.05, 1.1, 0.05, K.steel);
      F.box(Cx + 0.9, 1.0, -1.3, 0.34, 0.2, 0.02, [0.30, 0.52, 0.80]);
      claimRect(cx - w / 2 - 0.6, cx + w / 2 + 4.0, cz - d / 2 - 0.6, cz + d / 2 + 0.6);
    }
    function playground(cx, cz) {
      if (!fits(cx - 2.6, cx + 2.6, cz - 1.8, cz + 1.8)) return;
      const F = mkF(main, cx, cz, 0, -1), sand = [0.90, 0.82, 0.62], wood = [0.60, 0.42, 0.28];
      F.flat(-2.5, -1.7, 2.5, 1.7, 0.03, [0.62, 0.60, 0.56]);
      // sandbox
      F.box(-1.7, 0.03, 0.7, 1.2, 0.14, 0.05, wood);
      F.box(-1.7, 0.03, -0.1, 1.2, 0.14, 0.05, wood);
      F.box(-2.275, 0.03, 0.3, 0.05, 0.14, 0.85, wood);
      F.box(-1.125, 0.03, 0.3, 0.05, 0.14, 0.85, wood);
      F.flat(-2.25, -0.075, -1.15, 0.675, 0.11, sand);
      // slide tower with a pitched roof and a chute
      F.box(0.4, 0.03, -0.9, 0.7, 0.9, 0.7, wood);
      F.pyr(0.4, 0.93, -0.9, 0.9, 0.9, 0.34, [0.86, 0.30, 0.26]);
      F.quadOut([0.75, 0.88, -1.05], [0.75, 0.88, -0.75], [1.9, 0.14, -0.75], [1.9, 0.14, -1.05], [0.95, 0.78, 0.24], 0, [1.2, 0.0, -0.9]);
      for (const sz of [-1, 1]) F.quadOut([0.75, 0.88, -0.9 + sz * 0.15], [1.9, 0.14, -0.9 + sz * 0.15], [1.9, 0.26, -0.9 + sz * 0.15], [0.75, 1.0, -0.9 + sz * 0.15], [0.86, 0.30, 0.26], 0, [1.2, 0.3, -0.9 + sz * 0.5]);
      // swing set
      for (const sz of [-1, 1]) {
        F.box(0.5, 0.03, 0.75 + sz * 0.45, 0.05, 1.05, 0.05, [0.35, 0.50, 0.62]);
        F.box(1.7, 0.03, 0.75 + sz * 0.45, 0.05, 1.05, 0.05, [0.35, 0.50, 0.62]);
      }
      F.box(1.1, 1.05, 0.75, 1.3, 0.06, 0.06, [0.35, 0.50, 0.62]);
      for (const sx of [0.85, 1.35]) {
        F.box(sx - 0.1, 0.34, 0.75, 0.012, 0.72, 0.012, K.steel);
        F.box(sx + 0.1, 0.34, 0.75, 0.012, 0.72, 0.012, K.steel);
        F.box(sx, 0.3, 0.75, 0.28, 0.04, 0.14, [0.86, 0.30, 0.26]);
      }
      // spring rider
      F.cyl(2.0, 0.03, 0.2, 0.05, 0.05, 0.2, 5, K.steel, 0);
      F.sphere(2.0, 0.42, 0.2, 0.2, 2, 6, [0.92, 0.70, 0.22], 0, 1.1);
      F.box(2.0, 0.03, 0.2, 0.34, 0.03, 0.34, K.dark);
      claimRect(cx - 2.7, cx + 2.7, cz - 1.9, cz + 1.9);
    }

    // ---------------------------------------------------------------- rows of town houses
    function townRow(op) {
      const r = api.rng(op.seed);
      const face = op.face, d = op.d, gd = op.gd, bg = op.bg, old = op.kind === 'old';
      const slots = [];
      let x = op.x0;
      while (x < op.x1 - 1.8) {
        const n = old ? 5 + Math.floor(r() * 4) : 3 + Math.floor(r() * 4);
        const roof = pick(r, ROOFS), floorsG = old ? 3 : (r() < 0.72 ? 2 : 3);
        const grp = [];
        for (let i = 0; i < n; i++) {
          const w = (old ? 1.95 : 2.05) + r() * 0.45;
          if (x + w > op.x1) break;
          grp.push({ cx: x + w / 2, w });
          x += w;
        }
        grp.forEach((s, i) => slots.push(Object.assign(s, { endL: i === 0, endR: i === grp.length - 1, roof, floorsG })));
        x += 1.1 + r() * 1.3;
      }
      const pend = [];
      slots.forEach(s => {
        const roll = r();
        const kind = old ? (roll < 0.82 ? 'canal' : 'terrace') : (roll < 0.6 ? 'terrace' : (roll < 0.86 ? 'cottage' : 'canal'));
        const floors = kind === 'terrace' ? s.floorsG : (old ? (r() < 0.78 ? 3 : 2) : (r() < 0.72 ? 2 : 3));
        const rot = face > 0 ? 0 : PI;
        const cz = op.zf - face * d / 2;
        const zFront = op.zf + face * gd, zBack = cz - face * (d / 2 + bg);
        if (!fits(s.cx - s.w / 2 + 0.05, s.cx + s.w / 2 - 0.05, Math.min(zFront, zBack), Math.max(zFront, zBack))) return;
        const F = mkF(main, s.cx, cz, rot, -1);
        const doorLeft = r() < 0.5;
        const o = {
          w: s.w, d: old && kind === 'canal' ? d : d - 0.0, floors, kind, gable: pick(r, ['step', 'bell', 'neck', 'cornice', 'step3', 'bell', 'step']),
          brick: pick(r, BRICKS), roof: kind === 'canal' ? pick(r, ROOFS) : s.roof, door: pick(r, DOORS), doorLeft,
          endL: face > 0 ? s.endL : s.endR, endR: face > 0 ? s.endR : s.endL,
          pv: r() < (kind === 'canal' ? 0.18 : 0.5), pvSide: face, dormer: kind === 'terrace' && r() < 0.5, dormerSide: face, dormerX: -s.w * 0.22,
          chimney: r() < 0.5, heat: r() < 0.4, ext: r() < 0.3, lamp: r() < 0.4, hoist: r() < 0.6, litP: 0.2 + 0.58 * (Math.abs(Math.sin(s.cx * 12.9898 + op.zf * 78.233) * 43758.5453) % 1),
          shutter: kind === 'cottage' && r() < 0.5 ? [0.20, 0.38, 0.32] : null, lintel: old && r() < 0.5 ? K.cream : null,
          canopy: r() < 0.5 ? K.dark : K.trim, shop: old && kind === 'canal' && r() < 0.34, bay: kind === 'terrace' && r() < 0.3, flowerBox: r() < 0.3 ? 1 + Math.floor(r() * 5) : 0, awning: pick(r, [[0.86, 0.26, 0.22], [0.24, 0.52, 0.72], [0.30, 0.60, 0.38], [0.92, 0.64, 0.20]]), rh: kind === 'terrace' ? d * (0.28 + r() * 0.08) : undefined
        };
        const doorX = (doorLeft ? -1 : 1) * s.w * 0.26;
        dutchHouse(F, o, r);
        frontGarden(F, s.w, d, gd, doorX, r, o);
        backGarden(F, s.w, d, bg, r, { fenceR: s.endR });
        pend.push([s.cx, cz, 1.55]);
        if (gd > 0.3) pend.push([s.cx, cz + face * (d / 2 + gd / 2), 1.15]);
        if (bg > 0.4) pend.push([s.cx, cz - face * (d / 2 + bg / 2), Math.max(1.2, bg / 2 + 0.35)]);
      });
      pend.forEach(c => api.claim(c[0], c[1], c[2]));
    }

    // ---------------------------------------------------------------- farmsteads (kop-hals-romp)
    // Flat ribbon in the plane of a wall frame (from (x0,y0) to (x1,y1)).
    function rib(W, x0, y0, x1, y1, th, z, col, em) {
      const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = -dy / L * th / 2, ny = dx / L * th / 2;
      W.quad([x0 - nx, y0 - ny, z], [x1 - nx, y1 - ny, z], [x1 + nx, y1 + ny, z], [x0 + nx, y0 + ny, z], col, em || 0);
    }
    function hayBale(F, x, y0, z, rotAxis, k) {
      F.hcyl(x, y0 + 0.3, z, 0.3, 0.55, rotAxis, 8, k ? [0.86, 0.74, 0.40] : [0.90, 0.92, 0.88], 0);
    }
    function squareBale(F, x, y0, z) {
      F.box(x, y0, z, 0.55, 0.3, 0.34, [0.88, 0.75, 0.40]);
    }
    function cow(F, x, z, rot, k) {
      const C = F.sub(x, z, rot), white = [0.95, 0.94, 0.90], dark = k % 2 ? [0.20, 0.18, 0.18] : [0.52, 0.30, 0.20];
      C.box(0, 0.22, 0, 0.36, 0.34, 0.8, white);
      C.box(0, 0.4, 0.05, 0.38, 0.08, 0.34, dark);
      C.box(0.18, 0.28, -0.22, 0.04, 0.2, 0.2, dark);
      C.box(0, 0.34, 0.48, 0.24, 0.26, 0.28, white);
      C.box(0, 0.32, 0.64, 0.18, 0.14, 0.08, [0.88, 0.62, 0.58]);
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) C.box(sx * 0.12, 0, sz * 0.28, 0.07, 0.24, 0.07, white);
      C.box(0, 0.5, -0.42, 0.03, 0.26, 0.03, dark);
    }
    function tractor(F, x, z, rot) {
      const T = F.sub(x, z, rot);
      T.box(0, 0.26, 0, 0.5, 0.34, 0.95, [0.78, 0.18, 0.16]);
      T.box(0, 0.6, -0.2, 0.46, 0.5, 0.46, [0.80, 0.20, 0.17]);
      T.quad([-0.2, 0.66, 0.04], [0.2, 0.66, 0.04], [0.2, 1.04, 0.04], [-0.2, 1.04, 0.04], K.glassSky, 0);
      T.box(0, 1.1, -0.2, 0.54, 0.05, 0.54, [0.22, 0.24, 0.28]);
      for (const sx of [-1, 1]) {
        T.hcyl(sx * 0.32, 0.26, -0.3, 0.26, 0.14, 'x', 8, [0.16, 0.17, 0.19], 0);
        T.hcyl(sx * 0.3, 0.16, 0.34, 0.16, 0.1, 'x', 8, [0.16, 0.17, 0.19], 0);
      }
    }
    function farm(x, z, rot, seed, v) {
      const r = api.rng(seed);
      const F = mkF(main, x, z, rot, -1);
      for (const p of [[0, 0], [0, 4], [0, -5], [4.2, -1.5], [-4.5, -1.5], [8.8, -1.5], [-5.5, 4.8]]) {
        const w = F.P(p[0], 0, p[1]);
        if (!api.clear(w[0], w[2], 1.4)) return;
      }
      const wallC = v ? [0.60, 0.33, 0.27] : [0.72, 0.38, 0.29];
      const barnWall = v ? [0.60, 0.47, 0.38] : [0.60, 0.29, 0.24];
      const barnRoof = v ? [0.40, 0.42, 0.48] : [0.66, 0.31, 0.26];
      const houseRoof = v ? [0.78, 0.38, 0.28] : [0.36, 0.38, 0.45];
      F.flat(-6.2, -7.6, 6.6, 6.3, 0.03, K.gravel);
      // kop (the house), hals (the neck) and romp (the barn)
      dutchHouse(F.sub(0, 3.15, 0), { w: 3.6, d: 3.2, floors: 2, kind: 'terrace', brick: wallC, roof: houseRoof, door: DOORS[v ? 2 : 1], endL: true, endR: true,
        pv: true, pvSide: 1, dormer: true, dormerSide: 1, dormerX: -0.85, chimney: true, rh: 1.25, lamp: true, heat: true, heatX: 1.2 }, r);
      F.box(0, 0, 0.65, 2.2, 1.2, 1.8, wallC);
      F.gable(0, 1.2, 0.65, 1.9, 2.2, 0.62, houseRoof, 0, 'z', { ovV: 0.05, ends: [false, false] });
      win(F.sub(-1.1, 0.7, PI / 2), 0, 0.3, 0.4, 0.5, true, {});
      const RW = 4.8, RD = 6.7, RZ = -3.55, RH = 1.6, RR = 2.4;
      F.box(0, 0, RZ, RW, RH, RD, barnWall);
      F.box(0, 0, RZ, RW + 0.08, 0.3, RD + 0.08, K.plinth);
      F.gable(0, RH, RZ, RD, RW, RR, barnRoof, 0, 'z', { ovV: 0.22, ovU0: 0.22, ends: [false, false] });
      F.tri([-RW / 2, RH, RZ + RD / 2], [RW / 2, RH, RZ + RD / 2], [0, RH + RR, RZ + RD / 2], barnWall);
      F.tri([RW / 2, RH, RZ - RD / 2], [-RW / 2, RH, RZ - RD / 2], [0, RH + RR, RZ - RD / 2], barnWall);
      F.box(0, RH + RR - 0.04, RZ, 0.14, 0.09, RD + 0.3, tone(barnRoof, 0.7));
      F.box(0, RH + RR - 0.1, RZ - 0.6, 0.5, 0.42, 1.2, tone(barnWall, 1.1));
      F.gable(0, RH + RR + 0.32, RZ - 0.6, 1.3, 0.62, 0.3, tone(barnRoof, 0.8), 0, 'z', { ends: [true, true] });
      const Wg = F.sub(0, RZ + RD / 2, 0);
      Wg.box(0, RH + 0.55, 0.0225, 0.62, 0.7, 0.045, K.trim);
      Wg.box(0, RH + 0.6, 0.05, 0.5, 0.6, 0.03, [0.46, 0.20, 0.16]);
      rib(Wg, -0.25, RH + 0.6, 0.25, RH + 1.2, 0.04, 0.08, K.trim);
      rib(Wg, 0.25, RH + 0.6, -0.25, RH + 1.2, 0.04, 0.08, K.trim);
      const Ww = F.sub(-RW / 2, RZ, PI / 2);
      Ww.box(-0.9, 0.12, 0.0225, 2.0, 1.28, 0.045, K.trim);
      Ww.box(-0.9, 0.16, 0.05, 1.82, 1.2, 0.03, [0.46, 0.20, 0.16]);
      Ww.box(-0.9, 0.16, 0.05, 0.03, 1.2, 0.04, K.trim);
      rib(Ww, -1.75, 0.18, -0.9, 1.34, 0.045, 0.085, K.trim);
      rib(Ww, -0.9, 0.18, -1.75, 1.34, 0.045, 0.085, K.trim);
      rib(Ww, 0.05, 0.18, -0.9, 1.34, 0.045, 0.085, K.trim);
      rib(Ww, -0.9, 0.18, 0.05, 1.34, 0.045, 0.085, K.trim);
      for (let i = 0; i < 4; i++) Ww.quad([0.7 + i * 0.5, 0.95, 0.03], [1.0 + i * 0.5, 0.95, 0.03], [1.0 + i * 0.5, 1.3, 0.03], [0.7 + i * 0.5, 1.3, 0.03], [0.16, 0.14, 0.14], 0);
      // silos with a feed hopper
      const sil = [0.80, 0.84, 0.82], dome = [0.60, 0.65, 0.66];
      F.cyl(3.75, 0, -2.2, 0.88, 0.88, 4.6, 10, sil, 0);
      F.cone(3.75, 4.6, -2.2, 0.94, 0.7, 10, 0, dome, 0);
      for (const hy of [0.9, 2.1, 3.3]) F.cyl(3.75, hy, -2.2, 0.9, 0.9, 0.06, 10, [0.52, 0.56, 0.58], 0);
      F.box(3.1, 0.4, -2.2 + 0.7, 0.05, 4.2, 0.05, K.steel);
      F.box(3.2, 0.4, -2.2 + 0.7, 0.05, 4.2, 0.05, K.steel);
      for (let i = 0; i < 8; i++) F.box(3.15, 0.55 + i * 0.5, -2.2 + 0.7, 0.14, 0.035, 0.035, K.steel);
      F.cyl(4.95, 0, -0.4, 0.58, 0.58, 3.2, 8, sil, 0);
      F.cone(4.95, 3.2, -0.4, 0.62, 0.5, 8, 0, dome, 0);
      F.box(4.35, 1.4, -1.2, 0.08, 0.08, 1.4, K.steel);
      // open hay barn, machine shed, bales and a tractor
      const hb = F.sub(-4.5, -1.6, 0);
      for (const sx of [-1, 1]) for (const sz of [-1, 1]) hb.box(sx * 1.45, 0, sz * 1.0, 0.1, 1.6, 0.1, K.wood);
      hb.gable(0, 1.6, 0, 3.4, 2.4, 0.8, barnRoof, 0, 'z', { ovV: 0.12, ends: [false, false] });
      for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) squareBale(hb, -0.9 + i * 0.9, 0, -0.5 + j * 0.9);
      squareBale(hb, -0.45, 0.3, -0.5); squareBale(hb, 0.45, 0.3, 0.4); squareBale(hb, -0.45, 0.6, -0.5);
      const ms = F.sub(4.6, 3.3, 0);
      ms.box(0, 0, 0, 2.6, 1.25, 1.8, [0.64, 0.66, 0.70]);
      ms.quad([-1.0, 0.0, 0.905], [1.0, 0.0, 0.905], [1.0, 1.05, 0.905], [-1.0, 1.05, 0.905], [0.17, 0.18, 0.20], 0);
      ms.gable(0, 1.25, 0, 2.8, 2.0, 0.45, barnRoof, 0, 'x', { ovV: 0.12, ends: [false, false] });
      hayBale(F, -1.6, 0, 3.9, 'x', 1); hayBale(F, -0.9, 0, 3.9, 'x', 0); hayBale(F, -1.25, 0.55, 3.9, 'x', 1);
      tractor(F, 3.0, 5.5, -0.5);
      // yard fence, paddock with cows and trees
      for (let i = 0; i < 7; i++) {
        const fz = -3.4 + i * 1.2;
        F.box(6.4, 0, fz, 0.08, 0.5, 0.08, K.wood);
        if (i < 6) { F.box(6.4, 0.32, fz + 0.6, 0.04, 0.05, 1.2, K.wood); F.box(6.4, 0.16, fz + 0.6, 0.04, 0.05, 1.2, K.wood); }
      }
      for (let k = 0; k < 3; k++) cow(F, 8.4 + (k % 2) * 1.0, -2.6 + k * 1.9, (k * 1.9) % 6.28, k);
      roundTree(F, -5.3, 4.8, 1.3, 1); roundTree(F, -6.3, 2.4, 1.1, 2); roundTree(F, 5.7, 5.6, 1.2, 0); roundTree(F, -5.8, -4.6, 1.2, 3);
      for (const p of [[0, 0, 6.2], [0, 3.5, 3.0], [0, -3.5, 3.8], [4.4, -1.6, 2.4], [-4.5, -1.6, 2.3], [8.8, -1.2, 3.4]]) {
        const w = F.P(p[0], 0, p[1]);
        api.claim(w[0], w[2], p[2]);
      }
    }

    // ---------------------------------------------------------------- Venlo greenhouses
    function venlo(F, w, d, o) {
      const nb = Math.max(3, Math.round(w / 1.4)), pw = w / nb, hg = o.hg || 1.4, rh = 0.42;
      const wc = o.wall, rc = o.roof, ew = o.emW, er = o.emR, ref = [0, hg / 2, 0];
      F.box(0, 0, 0, w + 0.12, 0.1, d + 0.12, K.plinth);
      // walls in two bands: the lower band is tinted by the crop growing behind the glass
      const cc = mixc(wc, o.crop || [0.36, 0.64, 0.34], 0.5), yc = 0.62;
      for (const sx of [-1, 1]) {
        F.quadOut([sx * w / 2, 0.06, -d / 2], [sx * w / 2, 0.06, d / 2], [sx * w / 2, yc, d / 2], [sx * w / 2, yc, -d / 2], cc, ew * 0.8, ref);
        F.quadOut([sx * w / 2, yc, -d / 2], [sx * w / 2, yc, d / 2], [sx * w / 2, hg, d / 2], [sx * w / 2, hg, -d / 2], wc, ew, ref);
      }
      for (const sz of [-1, 1]) {
        F.quadOut([-w / 2, 0.06, sz * d / 2], [w / 2, 0.06, sz * d / 2], [w / 2, yc, sz * d / 2], [-w / 2, yc, sz * d / 2], cc, ew * 0.8, ref);
        F.quadOut([-w / 2, yc, sz * d / 2], [w / 2, yc, sz * d / 2], [w / 2, hg, sz * d / 2], [-w / 2, hg, sz * d / 2], wc, ew, ref);
        F.box(0, 0.06, sz * (d / 2 + 0.03), 1.0, 0.95, 0.05, tone(K.trim, 0.82));
        F.box(0, 0.06 + 0.5, sz * (d / 2 + 0.065), 0.9, 0.04, 0.025, K.steel);
      }
      for (let i = 0; i < nb; i++) {
        const xa = -w / 2 + i * pw, xb = xa + pw, xc = (xa + xb) / 2;
        const nS = 4;
        for (let sgm = 0; sgm < nS; sgm++) {
          const za = -d / 2 + sgm * d / nS, zb = za + d / nS, rcol = tone(rc, (sgm + i) % 2 ? 1.0 : 0.93);
          F.quadOut([xa, hg, za], [xa, hg, zb], [xc, hg + rh, zb], [xc, hg + rh, za], rcol, er, [xc, hg - 0.5, 0]);
          F.quadOut([xc, hg + rh, za], [xc, hg + rh, zb], [xb, hg, zb], [xb, hg, za], tone(rcol, 0.96), er, [xc, hg - 0.5, 0]);
        }
        for (const sz of [-1, 1]) F.triOut([xa, hg, sz * d / 2], [xb, hg, sz * d / 2], [xc, hg + rh, sz * d / 2], wc, ew, [xc, hg * 0.5, 0]);
        F.box(xc, hg + rh - 0.025, 0, 0.07, 0.06, d + 0.04, K.trim);
      }
      for (let i = 0; i <= nb; i++) {
        const xg = -w / 2 + i * pw;
        F.box(xg, hg - 0.08, 0, 0.1, 0.09, d + 0.04, K.trim);
        for (const sz of [-1, 1]) F.box(xg, 0.06, sz * d / 2, 0.06, hg - 0.06, 0.06, K.trim);
      }
      const nz = Math.max(2, Math.round(d / 2.3));
      for (let j = 0; j <= nz; j++) for (const sx of [-1, 1]) F.box(sx * w / 2, 0.06, -d / 2 + j * d / nz, 0.06, hg - 0.06, 0.06, K.trim);
      for (const sx of [-1, 1]) F.box(sx * w / 2, 0.55, 0, 0.05, 0.04, d, K.trim);
      for (const sz of [-1, 1]) F.box(0, 0.55, sz * d / 2, w, 0.04, 0.05, K.trim);
      // open vent flaps along some ridges
      for (let i = 1; i < nb; i += 2) F.box(-w / 2 + (i + 0.5) * pw, hg + rh + 0.02, -d * 0.25, 0.22, 0.04, d * 0.3, tone(K.trim, 0.9));
    }
    const GLASS = {
      cool: { wall: [0.56, 0.80, 0.86], roof: [0.52, 0.76, 0.86], emW: 0.26, emR: 0.34, crop: [0.30, 0.62, 0.30] },
      pink: { wall: [0.88, 0.58, 0.88], roof: [0.86, 0.52, 0.92], emW: 0.30, emR: 0.42, crop: [0.78, 0.36, 0.66] },
      warm: { wall: [0.90, 0.84, 0.58], roof: [0.88, 0.80, 0.52], emW: 0.26, emR: 0.34, crop: [0.86, 0.56, 0.22] },
      off: { wall: [0.62, 0.78, 0.80], roof: [0.58, 0.75, 0.82], emW: 0.06, emR: 0.10, crop: [0.40, 0.60, 0.40] }
    };
    function packingHall(F, w, d, h, r) {
      F.box(0, 0, 0, w, h, d, [0.88, 0.89, 0.86]);
      F.box(0, 0, 0, w + 0.06, 0.28, d + 0.06, K.plinth);
      F.gable(0, h, 0, w, d, 0.5, [0.52, 0.58, 0.62], 0, 'x', { ovV: 0.12, ovU0: 0.1, ovU1: 0.1, ends: [false, false] });
      for (const s of [-1, 1]) F.tri([s * w / 2, h, s > 0 ? d / 2 : -d / 2], [s * w / 2, h, s > 0 ? -d / 2 : d / 2], [s * w / 2, h + 0.5, 0], [0.88, 0.89, 0.86]);
      const W = F.sub(0, d / 2, 0);
      W.box(0, h - 0.5, 0.02, w - 0.2, 0.42, 0.04, [0.34, 0.66, 0.36], 0.12);
      for (let i = 0; i < 5; i++) W.box(-w * 0.3 + i * w * 0.15, h - 0.4, 0.05, w * 0.07, 0.22, 0.03, [0.96, 0.96, 0.92], 0.35);
      const nd = Math.max(3, Math.round(w / 2.6));
      for (let i = 0; i < nd; i++) {
        const x = -w / 2 + (i + 0.5) * (w / nd);
        W.box(x, 0, 0.0225, 1.2, 1.2, 0.045, K.trim);
        W.box(x, 0.04, 0.05, 1.08, 1.12, 0.03, [0.70, 0.74, 0.78]);
        for (let s = 1; s < 5; s++) W.box(x, 0.04 + s * 0.22, 0.075, 1.08, 0.025, 0.025, [0.52, 0.56, 0.62]);
        W.box(x, 0, 0.24, 1.4, 0.3, 0.48, K.stone);
        W.box(x, 1.4, 0.3, 1.5, 0.06, 0.6, K.steel);
      }
      win(F.sub(-w / 2, 0, PI / 2), 0, 0.5, 0.5, 0.5, r() < 0.5, {});
    }
    function shed(F, x, z, rot, w, d, h, col, roofCol) {
      const S = F.sub(x, z, rot);
      S.box(0, 0, 0, w, h, d, col);
      S.gable(0, h, 0, w, d, 0.34, roofCol, 0, 'x', { ovV: 0.1, ovU0: 0.07, ovU1: 0.07, ends: [false, false] });
      for (const s of [-1, 1]) S.tri([s * w / 2, h, s > 0 ? d / 2 : -d / 2], [s * w / 2, h, s > 0 ? -d / 2 : d / 2], [s * w / 2, h + 0.34, 0], col);
      const W = S.sub(0, d / 2, 0);
      W.box(-w * 0.2, 0.05, 0.0225, 0.5, 0.62, 0.045, K.trim);
      W.box(-w * 0.2, 0.08, 0.05, 0.42, 0.58, 0.03, [0.34, 0.46, 0.60]);
      win(W, w * 0.22, 0.3, 0.34, 0.3, false, { noMull: true });
    }
    function greenhouseDistrict() {
      const r = api.rng(7001);
      const cols = [41.7, 53.0], rows = [-47.6, -35.5, -23.4], kinds = ['cool', 'pink', 'warm', 'cool', 'cool', 'off'];
      const W = 9.8, D = 10.4;
      const F0 = mkF(main, 0, 0, 0, -1);
      let k = 0;
      rows.forEach((rz, ri) => cols.forEach((cx, ci) => {
        const g = GLASS[kinds[k++ % kinds.length]];
        const turn = (ri + ci) % 2 === 1 && ri > 0;
        const bw = turn ? D : W, bd = turn ? W : D;
        if (!fits(cx - bw / 2, cx + bw / 2, rz - bd / 2, rz + bd / 2)) return;
        venlo(mkF(main, cx, rz, turn ? PI / 2 : 0, -1), W, D, { wall: g.wall, roof: g.roof, emW: g.emW, emR: g.emR, crop: g.crop });
        claimRect(cx - bw / 2 - 0.2, cx + bw / 2 + 0.2, rz - bd / 2 - 0.2, rz + bd / 2 + 0.2);
      }));
      // service lanes
      F0.flat(46.6, -52.8, 48.1, -18.1, 0.03, K.gravel);
      for (const zz of [-41.45, -29.35]) F0.flat(36.8, zz - 0.8, 57.9, zz + 0.8, 0.03, K.gravel);
      F0.flat(36.8, -18.1, 59.6, -11.2, 0.03, K.gravel);
      // packing hall, boiler house with chimney, water silos, work sheds
      if (fits(36.6, 47.8, -16.4, -11.6)) {
        packingHall(mkF(main, 42.2, -14.0, 0, -1), 11.0, 4.6, 2.3, r);
        claimRect(36.4, 48.0, -16.6, -11.4);
      }
      const bh = mkF(main, 51.3, -14.4, 0, -1);
      bh.box(0, 0, 0, 2.6, 1.8, 2.4, [0.66, 0.36, 0.29]);
      bh.box(0, 0, 0, 2.7, 0.2, 2.5, K.plinth);
      bh.gable(0, 1.8, 0, 2.7, 2.4, 0.5, [0.34, 0.36, 0.42], 0, 'x', { ovV: 0.1, ends: [false, false] });
      for (const s of [-1, 1]) bh.tri([s * 1.3, 1.8, s > 0 ? 1.2 : -1.2], [s * 1.3, 1.8, s > 0 ? -1.2 : 1.2], [s * 1.3, 2.3, 0], [0.66, 0.36, 0.29]);
      win(bh.sub(0, 1.2, 0), -0.6, 0.5, 0.4, 0.5, true, {});
      door(bh.sub(0, 1.2, 0), 0.7, 0.42, 0.74, [0.22, 0.24, 0.28], {});
      bh.cyl(1.9, 0, -0.4, 0.3, 0.2, 4.4, 8, [0.62, 0.34, 0.28], 0);
      bh.cyl(1.9, 4.4, -0.4, 0.27, 0.27, 0.12, 8, K.cream, 0);
      bh.box(1.9, 4.52, -0.4, 0.06, 0.06, 0.06, [1.0, 0.3, 0.26], 0.9);
      claimRect(49.6, 53.2, -16.0, -12.6);
      const sf = mkF(main, 0, 0, 0, -1);
      for (let i = 0; i < 3; i++) {
        const sx = 55.0 + i * 1.25;
        sf.cyl(sx, 0, -14.6, 0.52, 0.52, 2.3, 10, [0.70, 0.78, 0.84], 0);
        sf.cone(sx, 2.3, -14.6, 0.56, 0.4, 10, 0, [0.52, 0.60, 0.68], 0);
        sf.cyl(sx, 0.7, -14.6, 0.54, 0.54, 0.05, 10, [0.46, 0.54, 0.62], 0);
      }
      claimRect(54.0, 58.5, -16.0, -13.2);
      shed(F0, 59.0, -47.5, PI / 2, 1.8, 1.4, 1.0, [0.82, 0.84, 0.86], [0.42, 0.48, 0.54]);
      shed(F0, 59.0, -35.4, PI / 2, 1.8, 1.4, 1.0, [0.74, 0.58, 0.44], [0.34, 0.40, 0.46]);
      shed(F0, 59.0, -23.4, PI / 2, 1.8, 1.4, 1.0, [0.82, 0.84, 0.86], [0.42, 0.48, 0.54]);
      claimRect(58.0, 60.2, -48.5, -22.4);
      for (let i = 0; i < 3; i++) F0.box(48.8 + i * 0.45, 0.03, -11.9, 0.38, 0.3, 0.38, [0.72, 0.58, 0.38]);
    }

    // ---------------------------------------------------------------- logistics park (west)
    function container(F, x, y0, z, rot, col) {
      const Cn = F.sub(x, z, rot), dark = tone(col, 0.78), L = 1.7, W = 0.62, Hh = 0.64;
      Cn.box(0, y0, 0, L, Hh, W, col);
      for (const sz of [-1, 1]) {
        for (let i = 0; i < 7; i++) {
          const rx = -L / 2 + 0.12 + i * 0.236;
          Cn.quad([rx - 0.03, y0 + 0.04, sz * (W / 2 + 0.02)], [rx + 0.03, y0 + 0.04, sz * (W / 2 + 0.02)], [rx + 0.03, y0 + Hh - 0.04, sz * (W / 2 + 0.02)], [rx - 0.03, y0 + Hh - 0.04, sz * (W / 2 + 0.02)], dark, 0);
        }
      }
      Cn.quad([L / 2 + 0.02, y0 + 0.05, -0.2], [L / 2 + 0.02, y0 + 0.05, 0.2], [L / 2 + 0.02, y0 + Hh - 0.05, 0.2], [L / 2 + 0.02, y0 + Hh - 0.05, -0.2], dark, 0);
    }
    function warehouse(F, w, d, h, o, r) {
      F.box(0, 0, 0, w, h, d, o.wall);
      F.box(0, 0, 0, w + 0.06, 0.34, d + 0.06, K.plinth);
      // roof: inner membrane inside a raised rim
      F.flat(-w / 2, -d / 2, w / 2, d / 2, h + 0.04, o.roof);
      for (const s of [-1, 1]) {
        F.box(0, h, s * (d / 2 + 0.04), w + 0.16, 0.28, 0.12, o.edge);
        F.box(s * (w / 2 + 0.04), h, 0, 0.12, 0.28, d - 0.08, o.edge);
      }
      // skylights, plant and PV rows on the roof
      for (let i = 0; i < 4; i++) F.box(-w * 0.36 + i * w * 0.24, h + 0.04, -d * 0.32, 0.9, 0.1, 0.5, [0.80, 0.90, 0.95], 0.1);
      F.box(w * 0.38, h + 0.04, d * 0.1, 1.2, 0.5, 0.8, [0.76, 0.78, 0.80]);
      F.box(w * 0.38 - 1.4, h + 0.04, d * 0.1, 0.8, 0.4, 0.8, [0.72, 0.74, 0.76]);
      const nPv = Math.floor((w - 3.4) / 1.05);
      for (let i = 0; i < nPv; i++) { tiltPV(F, -w / 2 + 0.9 + i * 1.05, h + 0.04, -d * 0.02, 0.95); tiltPV(F, -w / 2 + 0.9 + i * 1.05, h + 0.04, d * 0.3, 0.95); }
      // dock face (+z)
      const W = F.sub(0, d / 2, 0);
      W.box(0, h - 0.82, 0.02, w - 0.4, 0.58, 0.04, o.band, 0.1);
      W.box(-w * 0.28, h - 0.7, 0.05, w * 0.2, 0.34, 0.03, [0.96, 0.96, 0.93], 0.35);
      for (let i = 0; i < 4; i++) W.box(-w * 0.04 + i * 0.7, h - 0.7, 0.05, 0.4, 0.34, 0.03, [0.96, 0.96, 0.93], 0.3);
      const nd = Math.max(3, Math.round(w / 2.7));
      for (let i = 0; i < nd; i++) {
        const x = -w / 2 + (i + 0.5) * (w / nd);
        W.box(x, 0.34, 0.0225, 1.3, 1.35, 0.045, o.frame);
        W.box(x, 0.36, 0.05, 1.18, 1.3, 0.03, o.door);
        for (let s = 1; s < 6; s++) W.box(x, 0.36 + s * 0.215, 0.075, 1.18, 0.022, 0.022, tone(o.door, 0.8));
        W.box(x, 0, 0.3, 1.5, 0.34, 0.6, K.stone);
        W.box(x - 0.55, 0.04, 0.62, 0.12, 0.2, 0.06, [0.14, 0.14, 0.16]);
        W.box(x + 0.55, 0.04, 0.62, 0.12, 0.2, 0.06, [0.14, 0.14, 0.16]);
        W.box(x, 1.82, 0.34, 1.5, 0.07, 0.68, K.steel);
        if (r() < 0.6) W.box(x + 0.5, 1.58, 0.05, 0.06, 0.06, 0.06, i % 2 ? [1.0, 0.3, 0.26] : [0.3, 1.0, 0.5], 0.9);
      }
      // office strip with windows on the left of the dock face
      for (let i = 0; i < 3; i++) win(W, -w / 2 + 0.55 + i * 0.7, 1.0 + 0, 0.46, 0.5, r() < 0.6, { noSill: true });
      // west end wall: sign band, windows, man door
      const We = F.sub(-w / 2, 0, PI / 2);
      We.box(0, h - 0.82, 0.02, d - 0.4, 0.58, 0.04, o.band, 0.1);
      We.box(0, h - 0.7, 0.05, d * 0.36, 0.34, 0.03, [0.96, 0.96, 0.93], 0.35);
      door(We, d * 0.3, 0.42, 0.74, o.door, { canopy: K.dark });
      win(We, -d * 0.2, 0.9, 0.5, 0.45, r() < 0.5, { noSill: true });
    }
    // Try candidate positions until the footprint (plus a margin) is clear, then build there.
    function placeFit(cands, w, d, margin, fn) {
      for (const c of cands) {
        if (fits(c[0] - w / 2 - margin, c[0] + w / 2 + margin, c[1] - d / 2 - margin, c[1] + d / 2 + margin)) { fn(c[0], c[1]); return true; }
      }
      return false;
    }
    function logisticsPark() {
      const F0 = mkF(main, 0, 0, 0, -1);
      const x0 = -59.6, x1 = -41.2, z0 = -6.0, z1 = 24.2;
      F0.flat(x0, z0, x1, z1, 0.03, K.asphalt);
      // painted truck bays on the aprons
      for (const zz of [1.9, 16.7]) for (let i = 0; i < 6; i++) {
        const bx = -57.2 + i * 2.5;
        F0.flat(bx - 0.04, zz + 0.4, bx + 0.04, zz + 4.6, 0.055, [0.92, 0.92, 0.88]);
      }
      F0.flat(-58.2, 8.4, -42.2, 8.55, 0.055, [0.92, 0.80, 0.30]);
      const looks = [
        { wall: [0.86, 0.88, 0.90], roof: [0.64, 0.67, 0.70], edge: [0.44, 0.48, 0.54], band: [0.95, 0.58, 0.16], door: [0.34, 0.48, 0.64], frame: K.trim },
        { wall: [0.84, 0.86, 0.84], roof: [0.62, 0.66, 0.68], edge: [0.40, 0.45, 0.50], band: [0.24, 0.52, 0.80], door: [0.82, 0.50, 0.20], frame: K.trim },
        { wall: [0.90, 0.88, 0.84], roof: [0.66, 0.68, 0.70], edge: [0.50, 0.50, 0.52], band: [0.30, 0.62, 0.42], door: [0.40, 0.44, 0.50], frame: K.trim }
      ];
      const r = api.rng(8101);
      placeFit([[-50.8, -2.0], [-49.2, -2.0], [-52.4, -2.0], [-48.0, -2.0]], 14.8, 6.2, 0.3, (x, z) => warehouse(mkF(main, x, z, 0, -1), 14.8, 6.2, 3.4, looks[0], r));
      placeFit([[-48.6, 13.0], [-47.4, 13.0], [-49.8, 13.0], [-47.0, 13.8]], 11.6, 6.2, 0.3, (x, z) => warehouse(mkF(main, x, z, 0, -1), 11.6, 6.2, 3.0, looks[1], r));
      placeFit([[-54.6, 21.2], [-52.6, 21.2], [-56.0, 21.2]], 8.0, 4.0, 0.3, (x, z) => warehouse(mkF(main, x, z, 0, -1), 8.0, 4.0, 2.4, looks[2], r));
      // containers, gate house with barrier, lamps
      const cc = [[0.80, 0.30, 0.22], [0.22, 0.45, 0.70], [0.90, 0.72, 0.22], [0.28, 0.55, 0.38], [0.82, 0.82, 0.80], [0.60, 0.28, 0.46]];
      const rc = api.rng(8102);
      if (fits(-45.9, -42.1, 3.1, 6.7)) {
        for (const cx of [-44.9, -43.1]) for (let row = 0; row < 4; row++) {
          const lv = 1 + Math.floor(rc() * 3);
          for (let l = 0; l < lv; l++) container(F0, cx, 0.03 + l * 0.64, 3.5 + row * 0.8, 0, pick(rc, cc));
        }
      }
      if (fits(-44.3, -41.3, 20.4, 23.2)) {
        const gh = mkF(main, -42.8, 21.5, 0, -1);
        gh.box(0, 0, 0, 1.6, 1.0, 1.2, [0.88, 0.89, 0.90]);
        gh.box(0, 1.0, 0, 1.9, 0.07, 1.5, K.dark);
        win(gh.sub(0, 0.6, 0), -0.3, 0.4, 0.5, 0.4, true, {});
        win(gh.sub(0, 0.6, 0), 0.4, 0.4, 0.36, 0.4, false, {});
        for (let i = 0; i < 6; i++) gh.box(-1.5 + i * 0.18, 0.5, 1.4, 0.18, 0.06, 0.06, i % 2 ? [0.96, 0.96, 0.94] : [0.88, 0.22, 0.2]);
        gh.box(-1.95, 0, 1.4, 0.1, 0.55, 0.1, K.dark);
      }
      for (const [lx, lz] of [[-59.0, -4.8], [-46.0, 1.8], [-59.0, 9.0], [-46.0, 14.0], [-59.0, 18.2], [-43.5, 24.0]]) if (api.clear(lx, lz, 0.4)) lamp(lx, lz);
      claimRect(x0, x1, z0, z1);
    }

    // ================================================================ placement (absolute coordinates, no zone shift)
    api.reset();
    // ---- town south of the highway: hero buildings first, then the rows fill in around them
    townSquare(-32.0, 42.4, -18.4, 52.6);
    church(-9.8, 47.0);
    windmill(-41.6, 52.3, 1.0);
    [[24.0, 8.0, 4, 0], [34.4, 9.0, 5, 1], [44.8, 8.0, 4, 2]].forEach(([ax, aw, af, k]) => {
      const r = api.rng(900 + k);
      const looks = [
        { brick: [0.66, 0.35, 0.28], band: K.cream, balcony: K.white, rail: [0.74, 0.84, 0.90], canopyCol: K.dark },
        { brick: [0.90, 0.84, 0.70], band: [0.62, 0.45, 0.32], balcony: [0.62, 0.45, 0.32], rail: [0.62, 0.45, 0.32], canopyCol: [0.62, 0.45, 0.32], cornice: [0.62, 0.45, 0.32] },
        { brick: [0.52, 0.31, 0.27], band: K.stone, balcony: K.stone, rail: [0.30, 0.34, 0.40], canopyCol: K.steel, pent: true, brick2: K.cream }
      ][k];
      if (!fits(ax - aw / 2, ax + aw / 2, 42.9, 47.8)) return;
      apartment(mkF(main, ax, 45.8, 0, -1), aw, 3.8, af, looks, r);
      claimRect(ax - aw / 2 - 0.5, ax + aw / 2 + 0.5, 42.9, 50.0);
    });
    townRow({ x0: -57.5, x1: -25.8, zf: 36.8, face: 1, d: 3.3, gd: 1.15, bg: 2.0, kind: 'new', seed: 11 });
    townRow({ x0: -22.0, x1: 14.0, zf: 37.25, face: 1, d: 3.7, gd: 0.7, bg: 2.0, kind: 'old', seed: 23 });
    townRow({ x0: 18.0, x1: 57.5, zf: 36.8, face: 1, d: 3.3, gd: 1.15, bg: 2.0, kind: 'new', seed: 37 });
    townRow({ x0: -57.5, x1: -33.5, zf: 43.2, face: -1, d: 3.3, gd: 1.1, bg: 2.4, kind: 'new', seed: 41 });
    townRow({ x0: -1.0, x1: 18.5, zf: 43.4, face: -1, d: 3.6, gd: 0.9, bg: 2.4, kind: 'old', seed: 53 });
    townRow({ x0: 50.0, x1: 57.5, zf: 43.2, face: -1, d: 3.3, gd: 1.1, bg: 2.4, kind: 'new', seed: 61 });

    allotments(1.0, 16.0, 50.4, 54.0, 6101);
    sportsField(33.0, 52.7);
    playground(50.6, 52.7);

    // ---- farmsteads, greenhouse district and logistics park
    farm(-14.0, -44.6, 0, 3101, 0);
    farm(51.6, 14.0, PI / 2, 3202, 1);
    greenhouseDistrict();
    logisticsPark();

    // ================================================================ zone content (data coordinates after api.at)
    // ---------------------------------------------------------------- helpers for the zones
    function bandedChimney(F, x, z, h, r0, r1, zi) {
      const nb = 6, bh = h / nb;
      for (let i = 0; i < nb; i++) F.cyl(x, i * bh, z, lerp(r0, r1, i / nb), lerp(r0, r1, (i + 1) / nb), bh, 10, i % 2 ? [0.95, 0.94, 0.91] : [0.87, 0.22, 0.19], 0);
      const py = h * 0.72;
      F.cyl(x, py, z, 0.8, 0.8, 0.07, 10, K.steel, 0);
      flatRing(F.b, x, py + 0.42, z, 0.74, 0.8, 10, K.steel, 0, zi);
      for (let k = 0; k < 8; k++) {
        const a = (k / 8) * PI * 2;
        F.box(x + Math.cos(a) * 0.77, py + 0.07, z + Math.sin(a) * 0.77, 0.035, 0.36, 0.035, K.steel);
      }
      F.cyl(x, h, z, r1 + 0.05, r1 + 0.05, 0.12, 10, [0.30, 0.32, 0.36], 0);
      F.box(x, h + 0.12, z, 0.07, 0.07, 0.07, [1.0, 0.3, 0.26], 0.95);
      F.box(x + r0 * 0.92, 0.2, z, 0.04, h - 0.4, 0.07, K.dark);
    }
    function silo(F, x, z, r, h, col, cap) {
      F.cyl(x, 0, z, r, r, h, 10, col, 0);
      F.cone(x, h, z, r + 0.05, r * 0.7, 10, 0, cap, 0);
      for (const hy of [h * 0.3, h * 0.62]) F.cyl(x, hy, z, r + 0.02, r + 0.02, 0.06, 10, tone(col, 0.7), 0);
      F.box(x + r * 0.55, h + 0.5 * r * 0.7, z + r * 0.55, 0.06, 0.3, 0.06, K.steel);
    }
    function pipeRack(F, x0, x1, z, y) {
      const n = Math.round((x1 - x0) / 2.2);
      for (let i = 0; i <= n; i++) {
        const x = lerp(x0, x1, i / n);
        for (const sz of [-1, 1]) F.box(x, 0, z + sz * 0.42, 0.11, y, 0.11, K.steel);
        F.box(x, y, z, 0.11, 0.1, 1.0, K.steel);
      }
      const cols = [[0.86, 0.87, 0.89], [0.82, 0.30, 0.24], [0.30, 0.54, 0.76]];
      cols.forEach((c, k) => F.hcyl((x0 + x1) / 2, y + 0.2 + (k % 2) * 0.05, z - 0.3 + k * 0.3, 0.12, x1 - x0, 'x', 6, c, 0));
    }
    function curtain(W, w, floors, fh, r, litP) {
      const nb = Math.max(3, Math.round(w / 0.62)), pw = w / nb, H = floors * fh;
      for (let f = 0; f < floors; f++) {
        W.quad([-w / 2, f * fh, 0.03], [w / 2, f * fh, 0.03], [w / 2, f * fh + 0.26, 0.03], [-w / 2, f * fh + 0.26, 0.03], [0.34, 0.38, 0.45], 0);
        for (let i = 0; i < nb; i++) {
          const x0 = -w / 2 + i * pw + 0.025, x1 = x0 + pw - 0.05;
          const lit = r() < litP;
          W.quad([x0, f * fh + 0.28, 0.05], [x1, f * fh + 0.28, 0.05], [x1, (f + 1) * fh - 0.04, 0.05], [x0, (f + 1) * fh - 0.04, 0.05],
            lit ? K.litCool : K.glassSky, lit ? 0.5 : 0.0);
        }
      }
      for (let i = 0; i <= nb; i++) W.box(-w / 2 + i * pw, 0, 0.04, 0.05, H, 0.07, [0.82, 0.85, 0.88]);
      for (let f = 1; f <= floors; f++) W.box(0, f * fh - 0.035, 0.045, w, 0.07, 0.07, [0.82, 0.85, 0.88]);
    }

    // ---------------------------------------------------------------- industrial cluster
    api.at('industrial_cluster');
    {
      const zI = Z['industrial_cluster'];
      const I = mkF(main, 0, 0, 0, zI);
      I.box(-18.5, 0, 7.85, 11.4, 0.1, 8.0, [0.25, 0.28, 0.33]);
      I.box(-18.5, 0, 7.85, 8.8, 0.1, 10.7, [0.25, 0.28, 0.33]);
      for (let i = 0; i < 15; i++) I.flat(-22.8 + i * 0.58, 12.85, -22.8 + i * 0.58 + 0.29, 13.06, 0.125, i % 2 ? [0.2, 0.22, 0.26] : [0.94, 0.78, 0.24]);
      // sawtooth factory hall: north-light glazing faces west
      const hw = 5.6, hd = 5.0, he = 2.5, th = 0.75, wallC = [0.50, 0.55, 0.62], roofC = [0.60, 0.64, 0.68];
      const Hf = mkF(main, -21.2, 7.1, 0, zI);
      Hf.box(0, 0, 0, hw, he, hd, wallC);
      Hf.box(0, 0, 0, hw + 0.06, 0.4, hd + 0.06, [0.30, 0.33, 0.38]);
      const nT = 4, sT = hw / nT;
      for (let k = 0; k < nT; k++) {
        const xa = -hw / 2 + k * sT, xb = xa + sT, rf = tone(roofC, k % 2 ? 1.0 : 0.94);
        Hf.quadOut([xa, he + th, -hd / 2], [xa, he + th, hd / 2], [xb, he, hd / 2], [xb, he, -hd / 2], rf, 0, [xa + sT / 2, he - 0.5, 0]);
        Hf.quadOut([xa, he, -hd / 2], [xa, he, hd / 2], [xa, he + th, hd / 2], [xa, he + th, -hd / 2], [0.58, 0.80, 0.92], 0.4, [xa + 0.5, he + 0.2, 0]);
        for (const sz of [-1, 1]) Hf.triOut([xa, he, sz * hd / 2], [xb, he, sz * hd / 2], [xa, he + th, sz * hd / 2], wallC, 0, [xa + 0.3, he + 0.2, 0]);
        for (let j = 1; j < 4; j++) Hf.box(xa - 0.02, he, -hd / 2 + j * hd / 4, 0.04, th, 0.05, K.steel);
        Hf.box(xa, he + th - 0.02, 0, 0.07, 0.05, hd + 0.04, [0.38, 0.42, 0.48]);
      }
      const Wf = Hf.sub(0, hd / 2, 0), Ww = Hf.sub(-hw / 2, 0, PI / 2);
      Wf.box(-1.5, 0, 0.0225, 1.5, 1.7, 0.045, [0.94, 0.78, 0.24]);
      Wf.box(-1.5, 0.04, 0.05, 1.38, 1.62, 0.03, [0.58, 0.62, 0.68]);
      for (let s = 1; s < 6; s++) Wf.box(-1.5, 0.04 + s * 0.27, 0.075, 1.38, 0.025, 0.025, [0.42, 0.46, 0.52]);
      for (let i = 0; i < 3; i++) win(Wf, 0.5 + i * 0.85, 1.05, 0.55, 0.55, true, { frame: K.steel, noSill: true });
      Wf.box(0.5, 1.95, 0.02, 2.6, 0.28, 0.04, [0.96, 0.76, 0.38], 0.4);
      for (let i = 0; i < 2; i++) win(Ww, -1.0 + i * 1.5, 1.0, 0.6, 0.6, true, { frame: K.steel, noSill: true });
      door(Ww, 1.4, 0.45, 0.78, [0.30, 0.34, 0.40], { canopy: K.dark });
      // banded chimney with a platform, silos with a walkway, tanks, pipe rack, transformer
      bandedChimney(I, -22.5, 4.3, 8.4, 0.56, 0.34, zI);
      const sil = [[-18.0, 3.8, 0.85, 4.4, [0.90, 0.91, 0.92]], [-16.2, 3.5, 0.8, 3.8, [0.78, 0.82, 0.86]], [-14.4, 3.4, 0.85, 4.8, [0.90, 0.91, 0.92]]];
      sil.forEach(s => silo(I, s[0], s[1], s[2], s[3], s[4], [0.58, 0.63, 0.68]));
      I.box(-16.2, 3.4, 3.65, 3.6, 0.07, 0.34, K.steel);
      I.box(-18.9, 0.2, 4.5, 0.05, 3.4, 0.05, K.steel);
      I.box(-18.75, 0.2, 4.5, 0.05, 3.4, 0.05, K.steel);
      for (let i = 0; i < 7; i++) I.box(-18.82, 0.35 + i * 0.5, 4.5, 0.16, 0.035, 0.035, K.steel);
      I.hcyl(-21.7, 0.95, 11.0, 0.6, 2.8, 'x', 10, [0.84, 0.86, 0.88], 0);
      for (const sx of [-1, 1]) I.box(-21.7 + sx * 0.9, 0.1, 11.0, 0.14, 0.55, 0.9, K.steel);
      I.cyl(-23.2, 0.1, 10.6, 0.5, 0.5, 2.4, 10, [0.80, 0.84, 0.88], 0);
      I.cone(-23.2, 2.5, 10.6, 0.54, 0.45, 10, 0, [0.58, 0.63, 0.68], 0);
      pipeRack(I, -22.6, -14.4, 12.45, 2.0);
      const tr = mkF(main, -18.0, 9.2, 0, zI);
      tr.box(0, 0.1, 0, 0.9, 1.1, 0.8, [0.34, 0.39, 0.46]);
      for (let i = 0; i < 3; i++) tr.cyl(-0.28 + i * 0.28, 1.2, 0, 0.07, 0.05, 0.36, 6, [0.80, 0.72, 0.56], 0);
      for (let i = 0; i < 4; i++) tr.box(0.5, 0.2, -0.28 + i * 0.19, 0.07, 0.8, 0.1, [0.30, 0.35, 0.42]);
      tr.box(-0.46, 0.8, 0.0, 0.05, 0.1, 0.1, [0.3, 0.95, 0.7], 0.85);
      for (let i = 0; i < 3; i++) I.box(-20.8 + i * 0.5, 0.1, 10.0 + (i % 2) * 0.1, 0.42, 0.28 + i * 0.1, 0.42, [0.76, 0.62, 0.40]);
      // queued e-boiler (translucent)
      const E = mkF(queue, -15.1, 10.3, 0, zI);
      E.box(0, 0.1, 0, 4.0, 2.7, 3.4, [0.22, 0.74, 0.58], 0.34);
      E.box(0, 2.8, 0, 4.2, 0.12, 3.6, [0.17, 0.55, 0.45], 0.1);
      for (const sx of [-1, 1]) {
        E.cyl(sx * 0.95, 2.92, -0.2, 0.55, 0.55, 1.0, 10, [0.80, 0.88, 0.90], 0.12);
        E.cone(sx * 0.95, 3.92, -0.2, 0.58, 0.3, 10, 0, [0.62, 0.72, 0.76], 0.1);
        E.cyl(sx * 0.95, 4.22, -0.2, 0.09, 0.09, 0.3, 6, [0.95, 0.85, 0.40], 0.9);
      }
      E.cyl(0, 2.92, 0.9, 0.2, 0.2, 1.4, 8, K.steel, 0);
      const Ef = E.sub(0, 1.7, 0);
      for (let i = 0; i < 5; i++) Ef.box(-1.3 + i * 0.22, 0.4, 0.015, 0.14, 1.4, 0.03, [0.10, 0.36, 0.30]);
      Ef.box(0.9, 0.12, 0.0225, 0.7, 1.4, 0.045, K.trim);
      Ef.box(0.9, 0.16, 0.05, 0.6, 1.3, 0.03, [0.24, 0.30, 0.38]);
      Ef.box(1.62, 1.6, 0.03, 0.3, 0.3, 0.03, [0.98, 0.84, 0.30], 0.6);
      E.box(2.1, 0.5, 0, 0.12, 2.0, 0.9, K.steel);
    }

    // ---------------------------------------------------------------- SME hub: glass office, canteen wing and PV
    // Layout in data coordinates (zone centre (15.5, -1.5), r 6.5). The vehicles module parks three cars nose-in on the pad
    // at x 16.2, 17.3 and 18.3 (z -1.05, y 0.12), so the painted bays stay where they are; the energy module owns the
    // battery yard south of z 0.45. The office stands back from the bridge over the main canal (data x 14.4..16.5, which
    // ends at z -6.5) and keeps its entrance east of the bays.
    api.at('sme_hub');
    {
      const zS = Z['sme_hub'], rS = api.rng(5201);
      const S = mkF(main, 0, 0, 0, zS);
      const padC = [0.27, 0.31, 0.37], teal = [0.20, 0.62, 0.62];
      S.flat(15.75, -5.0, 20.85, -1.95, 0.04, K.paving);
      S.box(18.1, 0, -1.15, 5.8, 0.12, 1.8, padC);
      for (let i = 0; i < 4; i++) S.flat(15.7 + i * 1.05 - 0.025, -1.7, 15.7 + i * 1.05 + 0.025, -0.4, 0.145, [0.92, 0.92, 0.88]);
      // three-storey glass office
      const ow = 4.5, od = 3.0, fl = 3, fh = 1.05, oh = fl * fh, ex = 1.4;
      const O = mkF(main, 18.35, -3.4, 0, zS);
      O.box(0, 0, 0, ow, oh, od, [0.60, 0.66, 0.72]);
      O.box(0, 0, 0, ow + 0.06, 0.2, od + 0.06, [0.34, 0.37, 0.42]);
      const Wo = [O.sub(0, od / 2, 0), O.sub(0, -od / 2, PI), O.sub(-ow / 2, 0, PI / 2), O.sub(ow / 2, 0, -PI / 2)];
      curtain(Wo[0], ow, fl, fh, rS, 0.6);
      curtain(Wo[1], ow, fl, fh, rS, 0.45);
      curtain(Wo[2], od, fl, fh, rS, 0.55);
      curtain(Wo[3], od, fl, fh, rS, 0.5);
      // entrance: a glazed vestibule under a wide canopy on two posts, with a teal fascia
      const Wn = Wo[0];
      Wn.box(ex, 0, 0.3, 1.3, 1.0, 0.6, [0.30, 0.34, 0.40]);
      Wn.quad([ex - 0.52, 0.12, 0.62], [ex + 0.52, 0.12, 0.62], [ex + 0.52, 0.94, 0.62], [ex - 0.52, 0.94, 0.62], K.lit, 0.7);
      Wn.box(ex, 0.12, 0.64, 0.035, 0.82, 0.03, K.trim);
      Wn.box(ex, 1.02, 0.7, 2.1, 0.08, 1.4, [0.93, 0.94, 0.94]);
      for (const s of [-1, 1]) Wn.box(ex + s * 0.95, 0, 1.3, 0.06, 1.02, 0.06, K.steel);
      Wn.box(ex, 1.1, 1.39, 2.1, 0.14, 0.04, teal, 0.45);
      // roof: overhanging cap, two PV arrays, plant and lift core
      O.box(0, oh, 0, ow + 0.3, 0.16, od + 0.3, [0.93, 0.94, 0.94]);
      const ry = oh + 0.16;
      for (const rz of [-0.55, 0.45]) for (const px of [0.05, 1.3]) tiltPV(O, px, ry, rz, 1.18);
      O.box(-1.55, ry, -0.55, 0.9, 0.9, 0.9, [0.66, 0.70, 0.76]);
      O.box(-1.55, ry + 0.9, -0.55, 1.0, 0.05, 1.0, K.dark);
      O.box(-1.5, ry, 0.7, 0.8, 0.42, 0.6, [0.78, 0.80, 0.82]);
      // canteen wing with a green roof and a small terrace with two parasols
      const P = mkF(main, 14.84, -3.9, 0, zS);
      const pw = 2.6, pd = 2.0, ph = 1.1;
      P.box(0, 0, 0, pw, ph, pd, [0.62, 0.68, 0.72]);
      P.box(0, ph, 0, pw + 0.16, 0.1, pd + 0.16, [0.93, 0.94, 0.94]);
      P.flat(-pw / 2 + 0.08, -pd / 2 + 0.08, pw / 2 - 0.08, pd / 2 - 0.08, ph + 0.12, [0.46, 0.64, 0.38]);
      for (let i = 0; i < 4; i++) P.box(-0.9 + i * 0.6, ph + 0.12, -0.5 + (i % 2) * 0.5, 0.26, 0.1, 0.26, GREENS[i % 4]);
      const Pw = P.sub(0, pd / 2, 0);
      for (let i = 0; i < 4; i++) {
        const x0 = -1.2 + i * 0.6;
        Pw.quad([x0, 0.12, 0.04], [x0 + 0.56, 0.12, 0.04], [x0 + 0.56, 1.0, 0.04], [x0, 1.0, 0.04], i % 3 === 0 ? K.glassSky : K.litCool, i % 3 === 0 ? 0 : 0.62);
        Pw.box(x0, 0, 0.04, 0.045, 1.05, 0.06, [0.84, 0.86, 0.88]);
      }
      P.flat(-pw / 2, pd / 2, pw / 2 + 0.2, pd / 2 + 1.0, 0.05, K.paving);
      [[-0.65, pd / 2 + 0.55, [0.86, 0.26, 0.22]], [0.65, pd / 2 + 0.5, teal]].forEach(([tx, tz, pc]) => {
        P.cyl(tx, 0.05, tz, 0.03, 0.03, 0.92, 5, K.steel, 0);
        P.cyl(tx, 0.55, tz, 0.2, 0.2, 0.03, 8, K.white, 0);
        P.cone(tx, 0.98, tz, 0.5, 0.2, 8, 0, pc, 0);
      });
      // bike hoops along the east wall and two trees
      for (let i = 0; i < 5; i++) S.box(21.0, 0.04, -4.35 + i * 0.28, 0.4, 0.2, 0.04, K.steel);
      for (const [px, pz] of [[13.2, -5.4], [20.6, 0.35]]) { S.cyl(px, 0, pz, 0.14, 0.1, 0.5, 6, [0.47, 0.34, 0.23], 0); S.sphere(px, 0.95, pz, 0.58, 3, 7, GREENS[1], 0, 1.05); S.sphere(px + 0.22, 0.78, pz + 0.1, 0.38, 2, 6, GREENS[0], 0, 1); }
    }

    // ---------------------------------------------------------------- neighbourhood: two terraces along the north road
    api.at('neighborhood');
    {
      const zN = Z['neighborhood'], rN = api.rng(5501);
      // West row (fronts towards +x) and east row (fronts towards -x). The road corridor x 3.0..6.0 stays free and the
      // E-ruimte kiosk (energy) stands at data (7.35, 10.35), so the east row starts behind it. Both rows stay inside r 6.8.
      const rowsN = [{ xf: 2.6, face: 1, z0: 10.3, n: 4 }, { xf: 6.4, face: -1, z0: 11.6, n: 3 }];
      const roofsN = [[0.31, 0.33, 0.39], [0.77, 0.37, 0.27], [0.31, 0.33, 0.39], [0.62, 0.29, 0.23]];
      rowsN.forEach((rw, ri) => {
        for (let k = 0; k < rw.n; k++) {
          const d = 2.9, w = 2.06, zc = rw.z0 + w / 2 + k * w;
          const cx = rw.xf - rw.face * d / 2, rot = rw.face > 0 ? -PI / 2 : PI / 2;
          const F = mkF(main, cx, zc, rot, zN);
          // world +z = local -x for the west row (front towards +x), local +x for the east row
          const lowEnd = k === 0, highEnd = k === rw.n - 1;
          const o = {
            w, d, floors: k === 2 && ri === 0 ? 3 : 2, kind: 'terrace', brick: BRICKS[(k * 3 + ri * 5 + 1) % BRICKS.length], roof: roofsN[(k + ri) % 4],
            door: DOORS[(k + ri * 3) % DOORS.length], doorLeft: (k + ri) % 2 === 0, canopy: K.dark,
            endL: rw.face > 0 ? highEnd : lowEnd, endR: rw.face > 0 ? lowEnd : highEnd,
            pv: (k + ri * 2) % 3 !== 1, pvSide: rw.face > 0 ? -1 : 1, dormer: k % 2 === 1, dormerSide: rw.face > 0 ? -1 : 1, dormerX: -w * 0.22,
            chimney: k % 2 === 0, heat: true, heatX: w * 0.3, lamp: true, rh: 0.95, litP: 0.3 + 0.5 * (Math.abs(Math.sin((k + 1) * 12.9898 + ri * 78.233) * 43758.5453) % 1)
          };
          dutchHouse(F, o, rN);
          frontGarden(F, w, d, 0.4, (o.doorLeft ? -1 : 1) * w * 0.26, rN, o);
          backGarden(F, w, d, 0.5, rN, { fenceR: highEnd });
        }
      });
    }

    // ---------------------------------------------------------------- housing queue: new-build homes and a school
    function newBuild(F, o, r) {
      const w = o.w, d = o.d, FH = 1.0, H = o.floors * FH, em = 0.14;
      const Wf = F.sub(0, d / 2, 0), Wr = F.sub(0, -d / 2, PI);
      F.box(0, 0, 0, w, H, d, o.wall, em);
      Wf.box(o.side * w * 0.22, 0, 0.02, w * 0.5, H, 0.04, o.accent, 0.08);
      Wf.box(0, 0, 0.015, w, 0.16, 0.03, K.plinth);
      const x2 = -o.side * w * 0.2;
      win(Wf, x2, 0.3, 0.62, 0.52, true, { frame: o.frame, noSill: true });
      for (let f = 1; f < o.floors; f++) { win(Wf, x2, f * FH + 0.28, 0.62, 0.52, r() < 0.6, { frame: o.frame, noSill: true }); win(Wf, o.side * w * 0.22, f * FH + 0.28, 0.4, 0.52, r() < 0.5, { frame: o.frame, noSill: true }); }
      door(Wf, o.side * w * 0.22, 0.4, 0.72, o.door, { canopy: o.frame, lamp: true });
      win(Wr, 0, 0.3, 0.8, 0.55, true, { noSill: true });
      if (o.floors > 1) win(Wr, 0, FH + 0.28, 0.7, 0.52, r() < 0.5, { noSill: true });
      // mono-pitch roof rising to the back, wall colour closing the wedge
      const rise = 0.72, ov = 0.14;
      F.quadOut([-w / 2 - 0.08, H - 0.02, d / 2 + ov], [w / 2 + 0.08, H - 0.02, d / 2 + ov], [w / 2 + 0.08, H + rise, -d / 2 - 0.06], [-w / 2 - 0.08, H + rise, -d / 2 - 0.06], o.roof, em, [0, H - 0.6, 0]);
      F.quad([-w / 2, H, -d / 2], [w / 2, H, -d / 2], [w / 2, H + rise - 0.02, -d / 2], [-w / 2, H + rise - 0.02, -d / 2], o.wall, em);
      for (const s of [-1, 1]) F.triOut([s * w / 2, H, d / 2], [s * w / 2, H, -d / 2], [s * w / 2, H + rise - 0.02, -d / 2], o.wall, em, [0, H * 0.5, 0]);
      // PV on the slope
      const ln = Math.hypot(d + ov + 0.06, rise + 0.02), nz = rise / ln, ny = (d + ov) / ln;
      const P = (x, t, off) => [x, (H - 0.02) + (rise + 0.02) * t + ny * off, (d / 2 + ov) - (d + ov + 0.06) * t + nz * off];
      for (let i = 0; i < 3; i++) {
        const xa = -w / 2 + 0.2 + i * (w - 0.4) / 3 + 0.02, xb = xa + (w - 0.4) / 3 - 0.04;
        F.quadOut(P(xa, 0.25, 0.04), P(xb, 0.25, 0.04), P(xb, 0.85, 0.04), P(xa, 0.85, 0.04), K.pv, 0.06, [0, H - 0.6, 0]);
      }
    }
    api.at('housing_queue');
    {
      const zQ = Z['housing_queue'], rQ = api.rng(5701);
      const Mf = mkF(main, 0, 0, 0, zQ), Qf = mkF(queue, 0, 0, 0, zQ);
      Mf.box(17.6, 0, 13.55, 10.0, 0.1, 8.1, [0.60, 0.52, 0.42]);
      // construction hoarding along the south and east edge, material piles
      Mf.box(17.6, 0.1, 17.575, 10.0, 0.34, 0.05, [0.96, 0.58, 0.16]);
      Mf.box(22.575, 0.1, 13.55, 0.05, 0.34, 8.1, [0.96, 0.58, 0.16]);
      for (let i = 0; i < 3; i++) Mf.box(21.6, 0.1, 10.0 + i * 0.5, 0.9, 0.22, 0.4, [0.78, 0.40, 0.28]);
      Mf.cone(21.9, 0.1, 13.3, 0.7, 0.6, 7, 0, [0.82, 0.72, 0.52], 0);
      // school: two storeys, ribbon windows, porch with a yellow canopy, flat roof with PV
      const Sc = mkF(queue, 14.9, 11.0, 0, zQ);
      const sw = 5.2, sd = 2.9, sh = 2.2;
      Sc.box(0, 0, 0, sw, sh, sd, [0.92, 0.89, 0.82], 0.14);
      Sc.box(0, 0, 0, sw + 0.06, 0.2, sd + 0.06, K.plinth);
      Sc.box(0, sh, 0, sw + 0.24, 0.14, sd + 0.24, [0.30, 0.52, 0.58], 0.1);
      Sc.box(0, sh * 0.5 - 0.06, 0, sw + 0.02, 0.1, sd + 0.02, [0.30, 0.52, 0.58], 0.1);
      const Sf = Sc.sub(0, sd / 2, 0);
      for (let f = 0; f < 2; f++) for (let i = 0; i < 8; i++) {
        const x0 = -sw / 2 + 0.2 + i * 0.6, lit = rQ() < 0.6;
        Sf.quad([x0, f * 1.1 + 0.3, 0.04], [x0 + 0.5, f * 1.1 + 0.3, 0.04], [x0 + 0.5, f * 1.1 + 0.9, 0.04], [x0, f * 1.1 + 0.9, 0.04], lit ? K.lit : K.glassSky, lit ? 0.66 : 0);
        Sf.box(x0 - 0.05, f * 1.1 + 0.25, 0.04, 0.05, 0.7, 0.05, K.trim);
      }
      Sf.box(0.0, 0, 0.3, 1.3, 1.0, 0.6, [0.98, 0.80, 0.28], 0.1);
      Sf.box(0, 1.0, 0.32, 1.5, 0.07, 0.7, [0.98, 0.80, 0.28], 0.1);
      Sf.quad([-0.45, 0.06, 0.62], [0.45, 0.06, 0.62], [0.45, 0.9, 0.62], [-0.45, 0.9, 0.62], K.lit, 0.7);
      for (let i = 0; i < 3; i++) tiltPV(Sc, -1.7 + i * 1.3, sh + 0.14, -0.1, 1.15);
      Sc.box(1.9, sh + 0.14, 0.5, 0.6, 0.5, 0.5, [0.76, 0.78, 0.80]);
      // gym hall
      const Gy = mkF(queue, 19.7, 10.9, 0, zQ);
      Gy.box(0, 0, 0, 2.8, 2.0, 2.6, [0.88, 0.86, 0.78], 0.14);
      Gy.box(0, 2.0, 0, 3.0, 0.1, 2.8, [0.30, 0.52, 0.58], 0.1);
      Gy.quad([-1.3, 1.4, 1.31], [1.3, 1.4, 1.31], [1.3, 1.85, 1.31], [-1.3, 1.85, 1.31], K.lit, 0.6);
      // new-build row
      const looks = [
        { wall: [0.92, 0.91, 0.87], accent: [0.64, 0.46, 0.30], roof: [0.26, 0.28, 0.33], frame: [0.30, 0.32, 0.36], door: [0.88, 0.50, 0.20], side: 1 },
        { wall: [0.38, 0.40, 0.46], accent: [0.92, 0.91, 0.87], roof: [0.26, 0.28, 0.33], frame: [0.93, 0.93, 0.90], door: [0.90, 0.80, 0.30], side: -1 },
        { wall: [0.80, 0.52, 0.38], accent: [0.92, 0.91, 0.87], roof: [0.30, 0.32, 0.37], frame: [0.30, 0.32, 0.36], door: [0.22, 0.52, 0.56], side: 1 },
        { wall: [0.92, 0.91, 0.87], accent: [0.30, 0.52, 0.46], roof: [0.26, 0.28, 0.33], frame: [0.30, 0.32, 0.36], door: [0.80, 0.30, 0.26], side: -1 }
      ];
      looks.forEach((lk, i) => newBuild(mkF(queue, 14.1 + i * 2.3, 16.0, 0, zQ), Object.assign({ w: 2.2, d: 2.6, floors: 2 }, lk), rQ));
    }

    api.reset();
  };
"""
