"""
Self-Contained WebGL + GLSL 3D Dutch Grid Congestion Engine (`CONGESTION_3D_ENGINE_JS`).

Zero external CDN dependencies, strict CSP compliant, 60 FPS MSAA WebGL with:
  1. Calibrated 24-hour Dutch sectoral feeder balance, IEC 60076-7 Top-Oil/Hot-Spot ODE & energy-conserving 48 MWh BESS
  2. Lit 3D architectural mesh shader (5 studio lighting atmospheres + sun/moon + GI + fog + Fresnel rim)
  3. Per-feeder 3D catenary & underground power-tube shader (`uLinkDir[10]`, `uLinkSpeed[10]`, `uLinkLoad[10]` + fog)
  4. Volumetric halo shader (daylight-safe alpha vs dark-mode HDR additive) & 3D ground selection ring
  5. Unprojected 3D ray-sphere picking, clamped XZ pan, pinch-zoom, Cinema Mode (`H`) & scrubbable 24h envelope
"""

from __future__ import annotations

CONGESTION_3D_ENGINE_JS = r"""
  // D-27: Deep-Freeze Primary Audited 3D Datasets
  deepFreezeDataset(CHAPTERS_DATA);
  deepFreezeDataset(ZONES_DATA);
  deepFreezeDataset(UI_STRINGS_3D);
  deepFreezeDataset(AUDITED_META);

  const zoneBag = new ShuffleBag(ZONES_DATA.length);
  const chapterBag = new ShuffleBag(CHAPTERS_DATA.length);
  let bootHydrating = true;
  let delightCtrl = null;

  // ==========================================================================
  // 1. CALIBRATED 24-HOUR SECTORAL FEEDER, IEC 60076-7 ODE & BESS PHYSICS
  // ==========================================================================
  const state = {
    lang: 'en-nl',
    theme: 'control-dark',
    chapterId: 'ch3',
    selectedZoneId: 'hs_ms_substation',
    hoveredZoneId: null,
    activeZoneCat: 'ALL',
    zoneQuery: '',
    hour: 18.5,
    solarPct: 0,
    demandPct: 144,
    ghostGtv: false,
    playing24h: false,
    autoOrbit: false,
    cinemaMode: false,
    leftCollapsed: false,
    rightCollapsed: false,
    mitigations: {
      distflow: false,
      tdtr: false,
      gtoBess: false,
      spitsstrook: false
    },
    unlockBlend: 0.0,
    simTime: 0.0
  };

  const ZERO_MITIGATIONS = Object.freeze({
    distflow: false,
    tdtr: false,
    gtoBess: false,
    spitsstrook: false
  });

  function simulateDayTrajectory(solarSlider, demandSlider, mit, ghostGtv) {
    const dt = 0.5;
    const bessCapMwh = 48.0;
    const bessPmaxMw = 14.5;
    const eta = 0.94;
    const tauOil = 2.5;
    let soc = 26.0;
    let oilC = 44.0;
    let steps = [];

    // 2 periodic 24-hour passes (96 half-hour steps) for diurnal steady-state BESS SoC & IEC 60076-7 Top-Oil
    for (let passIdx = 0; passIdx < 2; passIdx++) {
      const prevStep0Bess = steps.length > 0 ? steps[0].bessMw : 0.0;
      steps = [];
      for (let i = 0; i <= 48; i++) {
        const h = (i * 0.5) % 24.0;
        const sunElev = (h > 5.75 && h < 20.25)
          ? Math.max(0.0, Math.sin(((h - 5.75) / 14.5) * Math.PI))
          : 0.0;
        const pvCurve = sunElev > 0.0 ? Math.pow(sunElev, 1.48) : 0.0;
        const windCf = (solarSlider <= 2.0 ? 0.06 : (0.18 + 0.14 * (solarSlider / 100.0))) *
                       (0.85 + 0.15 * Math.cos(((h - 3.0) / 24.0) * Math.PI * 2.0));

        const dScale = demandSlider / 100.0;
        const sScale = solarSlider / 100.0;

        // Sectoral gross demand profiles (MW on a 100 MVA N-1 reference substation pocket)
        const indProf = 0.64 + 0.26 * (1.0 / (1.0 + Math.exp(-(h - 6.5) * 1.8))) * (1.0 / (1.0 + Math.exp((h - 20.5) * 1.4)));
        let indMw = dScale * indProf * 28.6;

        const smeProf = 0.24 + 0.72 * Math.exp(-Math.pow((h - 14.0) / 5.0, 2)) + 0.22 * Math.exp(-Math.pow((h - 17.8) / 2.4, 2));
        const smeMw = dScale * smeProf * 19.2;

        const evProf = 0.08 + 0.24 * Math.exp(-Math.pow((h - 8.3) / 1.6, 2)) + 0.92 * Math.exp(-Math.pow((h - 18.4) / 2.2, 2));
        let evMw = dScale * evProf * 23.4;

        const resProf = 0.22 + 0.30 * Math.exp(-Math.pow((h - 7.8) / 1.8, 2)) + 0.88 * Math.exp(-Math.pow((h - 18.5) / 2.5, 2));
        const resGrossMw = dScale * resProf * 30.8;

        const rooftopPvMw = sScale * pvCurve * 25.0;
        const utilPvMw = sScale * pvCurve * 81.2;
        const windMw = windCf * 16.5;

        // 1) TDTR / Blokstroom + Netbewust EV: shifts evening peak into 00:00-05:30 night valley
        if (mit.tdtr) {
          const eveW = Math.exp(-Math.pow((h - 18.5) / 2.2, 2));
          const nightW = (h < 5.5 || h > 23.0) ? 1.0 : 0.0;
          evMw = evMw * (1.0 - 0.45 * eveW) + dScale * 5.6 * nightW;
          indMw = indMw * (1.0 - 0.19 * eveW) + dScale * 4.0 * nightW;
        }

        // 2) Spitsstrook dynamic N-1 (+15% firm rating) + CBC solar curtailment cap
        const firmCap = mit.spitsstrook ? 115.0 : 100.0;
        const utilPvEff = mit.spitsstrook ? Math.min(utilPvMw, 68.0) : utilPvMw;

        // 3) Energy-conserving GTO 48 MWh / 14.5 MW BESS (positive = charging load, negative = discharging injection)
        let bessMw = 0.0;
        if (mit.gtoBess) {
          const unmitNet = (indMw + smeMw + evMw + resGrossMw) - (rooftopPvMw + utilPvEff + windMw);
          if (i < 48) {
            if (unmitNet < -14.0 && soc < bessCapMwh) {
              const chP = Math.min(bessPmaxMw, (-unmitNet - 14.0) * 0.75, (bessCapMwh - soc) / (dt * eta));
              bessMw = Math.max(0.0, chP);
              soc += bessMw * dt * eta;
            } else if ((h <= 5.25 || (h >= 11.0 && h <= 15.25 && unmitNet < 68.0)) && soc < bessCapMwh * 0.94) {
              const chP = Math.min(9.5, (bessCapMwh * 0.94 - soc) / (dt * eta));
              bessMw = Math.max(0.0, chP);
              soc += bessMw * dt * eta;
            } else if (h >= 16.5 && h <= 21.5 && unmitNet > 50.0 && soc > 3.5) {
              const eveShape = 0.65 + 0.35 * Math.exp(-Math.pow((h - 18.5) / 1.8, 2));
              const disP = Math.min(bessPmaxMw * eveShape, unmitNet - 46.0, ((soc - 3.5) * eta) / dt);
              bessMw = -Math.max(0.0, disP);
              soc += (bessMw * dt) / eta;
            }
          } else {
            bessMw = prevStep0Bess;
          }
        }

        // 4) AC DistFlow netopening reconfiguration: transfers overloaded radial ring load to adjacent feeder
        const rawDemand = indMw + smeMw + evMw + resGrossMw + Math.max(0.0, bessMw);
        const rawGen = rooftopPvMw + utilPvEff + windMw + Math.max(0.0, -bessMw);
        const netBeforeTie = rawDemand - rawGen;
        const tieTransferMw = mit.distflow ? (netBeforeTie * 0.115) : 0.0;
        const netFlow = netBeforeTie - tieTransferMw;

        const physicalLoadingPct = (Math.abs(netFlow) / firmCap) * 100.0;

        // IEC 60076-7 Top-Oil thermal inertia ODE (ambient + no-load core loss + K^1.55 copper loss)
        const ambC = 12.0 + 6.0 * sScale + 3.0 * sunElev;
        const ssOilC = ambC + 19.5 + 50.5 * Math.pow(physicalLoadingPct / 100.0, 1.55);
        if (i < 48) {
          const alpha = 1.0 - Math.exp(-dt / tauOil);
          oilC = oilC + (ssOilC - oilC) * alpha;
        }
        const hotSpotC = oilC + 14.5 * Math.pow(physicalLoadingPct / 100.0, 1.6);

        // LV 0.4 kV Feeder voltage (nominal 230 V; EN 50160 statutory band 207 V .. 253 V)
        const resNetMw = resGrossMw - rooftopPvMw;
        const lvVolt = 230.0 - netFlow * 0.142 - resNetMw * 0.195;

        // Contracted GTV reservation ceiling (reduced when GTO pooling or TDTR reclaims unused GTV)
        const gtvCeilingPct = 105.0 - (mit.gtoBess ? 16.0 : 0.0) - (mit.tdtr ? 12.0 : 0.0);
        const gtvContractedPct = ghostGtv ? Math.max(physicalLoadingPct, gtvCeilingPct) : physicalLoadingPct;
        const isCongested = gtvContractedPct > 100.0;

        let phase = 'Fase 0';
        if (gtvContractedPct > 100.0) phase = 'Fase 2 met CM';
        else if (gtvContractedPct > 78.0) phase = 'Fase 1 (Onderzoek)';

        steps.push({
          h: i * 0.5,
          netFlow,
          effDemand: rawDemand,
          effGen: rawGen,
          firmCap,
          loadingPct: physicalLoadingPct,
          physicalLoadingPct,
          gtvContractedPct,
          isCongested,
          topOilC: oilC,
          hotSpotC,
          lvVolt,
          bessMw,
          bessSocMwh: soc,
          bessSocPct: (soc / bessCapMwh) * 100.0,
          sunElev,
          pvCurve,
          windMw,
          utilPvEff,
          rooftopPvMw,
          indMw,
          smeMw,
          evMw,
          resGrossMw,
          resNetMw,
          tieTransferMw,
          phase
        });
      }
    }
    return steps;
  }

  function interpolateStep(steps, hourVal) {
    const clampedH = Math.max(0.0, Math.min(24.0, hourVal));
    const exactIdx = clampedH * 2.0;
    const i0 = Math.min(48, Math.floor(exactIdx));
    const i1 = Math.min(48, i0 + 1);
    const frac = exactIdx - i0;
    if (frac <= 0.001 || i0 === i1) return { ...steps[i0] };
    const a = steps[i0];
    const b = steps[i1];
    const lerp = (x, y) => x + (y - x) * frac;
    const gtvContractedPct = lerp(a.gtvContractedPct, b.gtvContractedPct);
    let phase = 'Fase 0';
    if (gtvContractedPct > 100.0) phase = 'Fase 2 met CM';
    else if (gtvContractedPct > 78.0) phase = 'Fase 1 (Onderzoek)';
    return {
      h: clampedH,
      netFlow: lerp(a.netFlow, b.netFlow),
      effDemand: lerp(a.effDemand, b.effDemand),
      effGen: lerp(a.effGen, b.effGen),
      firmCap: a.firmCap,
      loadingPct: lerp(a.loadingPct, b.loadingPct),
      physicalLoadingPct: lerp(a.physicalLoadingPct, b.physicalLoadingPct),
      gtvContractedPct,
      isCongested: gtvContractedPct > 100.0,
      topOilC: lerp(a.topOilC, b.topOilC),
      hotSpotC: lerp(a.hotSpotC, b.hotSpotC),
      lvVolt: lerp(a.lvVolt, b.lvVolt),
      bessMw: lerp(a.bessMw, b.bessMw),
      bessSocMwh: lerp(a.bessSocMwh, b.bessSocMwh),
      bessSocPct: lerp(a.bessSocPct, b.bessSocPct),
      sunElev: lerp(a.sunElev, b.sunElev),
      pvCurve: lerp(a.pvCurve, b.pvCurve),
      windMw: lerp(a.windMw, b.windMw),
      utilPvEff: lerp(a.utilPvEff, b.utilPvEff),
      rooftopPvMw: lerp(a.rooftopPvMw, b.rooftopPvMw),
      indMw: lerp(a.indMw, b.indMw),
      smeMw: lerp(a.smeMw, b.smeMw),
      evMw: lerp(a.evMw, b.evMw),
      resGrossMw: lerp(a.resGrossMw, b.resGrossMw),
      resNetMw: lerp(a.resNetMw, b.resNetMw),
      tieTransferMw: lerp(a.tieTransferMw, b.tieTransferMw),
      phase
    };
  }

  function computeFeederLinks(cur, queueUnlocked) {
    // Signed MW on each of the 10 3D POWER_LINKS (+ = p0->p1 downstream, - = p1->p0 upstream reverse flow)
    const queueMw = queueUnlocked ? Math.max(2.4, cur.resGrossMw * 0.24) : 0.0;
    const rawMw = [
      cur.windMw,                                              // 0: Wind -> EHV Pylon 1 (always >= 0)
      cur.netFlow,                                             // 1: EHV Pylon -> Substation (+ Afname, - Opwek)
      -cur.utilPvEff,                                          // 2: Substation <-> Solar Park (0 at night, - reverse at noon!)
      cur.indMw,                                               // 3: Substation -> Heavy Industry (always >= 0 load)
      cur.resNetMw + cur.evMw + queueMw - cur.tieTransferMw,   // 4: Substation <-> MS Ring Vault
      cur.smeMw + cur.bessMw + cur.tieTransferMw,              // 5: Substation <-> SME + GTO BESS (- when BESS exports!)
      state.mitigations.distflow ? -cur.tieTransferMw : 0.0,   // 6: SME Hub <-> MS Ring Tie-Switch (0 when netopening open!)
      cur.evMw,                                                // 7: MS Ring -> EV Fast-Charging Plaza
      cur.resNetMw + queueMw,                                  // 8: MS Ring <-> Neighborhood (+ evening, - midday PV!)
      queueMw                                                  // 9: Neighborhood -> Queued Housing (0 when locked!)
    ];
    const ratingMw = [18.0, cur.firmCap, 62.0, 38.0, 52.0, 32.0, 22.0, 26.0, 34.0, 14.0];
    const dirs = new Float32Array(10);
    const speeds = new Float32Array(10);
    const loads = new Float32Array(10);
    for (let i = 0; i < 10; i++) {
      const mw = rawMw[i];
      const absMw = Math.abs(mw);
      const loadRatio = absMw / Math.max(1.0, ratingMw[i]);
      loads[i] = Math.min(1.6, loadRatio);
      if (absMw < 0.22) {
        dirs[i] = 0.0;
        speeds[i] = 0.0;
      } else {
        dirs[i] = mw >= 0.0 ? 1.0 : -1.0;
        speeds[i] = 0.32 + Math.min(2.25, loadRatio * 1.42);
      }
    }
    return { rawMw, dirs, speeds, loads };
  }

  function computeDaySummary() {
    const activeSteps = simulateDayTrajectory(state.solarPct, state.demandPct, state.mitigations, state.ghostGtv);
    const baseSteps = simulateDayTrajectory(state.solarPct, state.demandPct, ZERO_MITIGATIONS, false);
    let maxLoad = 0.0;
    let baseMaxLoad = 0.0;
    const series = [];
    const baselineSeries = [];
    for (let i = 0; i <= 48; i++) {
      const s = activeSteps[i];
      const b = baseSteps[i];
      if (s.gtvContractedPct > maxLoad) maxLoad = s.gtvContractedPct;
      if (b.physicalLoadingPct > baseMaxLoad) baseMaxLoad = b.physicalLoadingPct;
      series.push({
        h: s.h,
        net: s.netFlow,
        cap: s.firmCap,
        loadPct: s.gtvContractedPct,
        physPct: s.physicalLoadingPct,
        socPct: s.bessSocPct
      });
      baselineSeries.push({
        h: b.h,
        net: b.netFlow,
        loadPct: b.physicalLoadingPct
      });
    }
    const cur = interpolateStep(activeSteps, state.hour);
    const baseCur = interpolateStep(baseSteps, state.hour);
    const queueUnlocked = (!state.ghostGtv && cur.physicalLoadingPct <= 100.0 && maxLoad <= 104.0);
    const links = computeFeederLinks(cur, queueUnlocked);
    return {
      cur,
      baseCur,
      maxLoad,
      baseMaxLoad,
      peakReliefPp: baseMaxLoad - maxLoad,
      queueUnlocked,
      series,
      baselineSeries,
      links
    };
  }

  // ==========================================================================
  // 2. COMPACT 4x4 MATRIX, INVERT & 3D RAY-SPHERE PICKING
  // ==========================================================================
  function mat4Identity() {
    const m = new Float32Array(16);
    m[0] = 1; m[5] = 1; m[10] = 1; m[15] = 1;
    return m;
  }

  function mat4Perspective(fovyRad, aspect, near, far) {
    const f = 1.0 / Math.tan(fovyRad * 0.5);
    const nf = 1.0 / (near - far);
    const out = new Float32Array(16);
    out[0] = f / aspect;
    out[5] = f;
    out[10] = (far + near) * nf;
    out[11] = -1;
    out[14] = (2 * far * near) * nf;
    return out;
  }

  function mat4LookAt(eye, center, up) {
    let zx = eye[0] - center[0], zy = eye[1] - center[1], zz = eye[2] - center[2];
    let len = Math.hypot(zx, zy, zz) || 1;
    zx /= len; zy /= len; zz /= len;
    let xx = up[1] * zz - up[2] * zy;
    let xy = up[2] * zx - up[0] * zz;
    let xz = up[0] * zy - up[1] * zx;
    len = Math.hypot(xx, xy, xz) || 1;
    xx /= len; xy /= len; xz /= len;
    const yx = zy * xz - zz * xy;
    const yy = zz * xx - zx * xz;
    const yz = zx * xy - zy * xx;
    const out = new Float32Array(16);
    out[0] = xx; out[1] = yx; out[2] = zx; out[3] = 0;
    out[4] = xy; out[5] = yy; out[6] = zy; out[7] = 0;
    out[8] = xz; out[9] = yz; out[10] = zz; out[11] = 0;
    out[12] = -(xx * eye[0] + xy * eye[1] + xz * eye[2]);
    out[13] = -(yx * eye[0] + yy * eye[1] + yz * eye[2]);
    out[14] = -(zx * eye[0] + zy * eye[1] + zz * eye[2]);
    out[15] = 1;
    return out;
  }

  function mat4Mul(a, b) {
    const out = new Float32Array(16);
    for (let col = 0; col < 4; col++) {
      const b0 = b[col * 4], b1 = b[col * 4 + 1], b2 = b[col * 4 + 2], b3 = b[col * 4 + 3];
      out[col * 4]     = a[0] * b0 + a[4] * b1 + a[8]  * b2 + a[12] * b3;
      out[col * 4 + 1] = a[1] * b0 + a[5] * b1 + a[9]  * b2 + a[13] * b3;
      out[col * 4 + 2] = a[2] * b0 + a[6] * b1 + a[10] * b2 + a[14] * b3;
      out[col * 4 + 3] = a[3] * b0 + a[7] * b1 + a[11] * b2 + a[15] * b3;
    }
    return out;
  }

  function mat4Invert(m) {
    const inv = new Float32Array(16);
    inv[0] = m[5] * m[10] * m[15] - m[5] * m[11] * m[14] - m[9] * m[6] * m[15] + m[9] * m[7] * m[14] + m[13] * m[6] * m[11] - m[13] * m[7] * m[10];
    inv[4] = -m[4] * m[10] * m[15] + m[4] * m[11] * m[14] + m[8] * m[6] * m[15] - m[8] * m[7] * m[14] - m[12] * m[6] * m[11] + m[12] * m[7] * m[10];
    inv[8] = m[4] * m[9] * m[15] - m[4] * m[11] * m[13] - m[8] * m[5] * m[15] + m[8] * m[7] * m[13] + m[12] * m[5] * m[11] - m[12] * m[7] * m[9];
    inv[12] = -m[4] * m[9] * m[14] + m[4] * m[10] * m[13] + m[8] * m[5] * m[14] - m[8] * m[6] * m[13] - m[12] * m[5] * m[10] + m[12] * m[6] * m[9];
    inv[1] = -m[1] * m[10] * m[15] + m[1] * m[11] * m[14] + m[9] * m[2] * m[15] - m[9] * m[3] * m[14] - m[13] * m[2] * m[11] + m[13] * m[3] * m[10];
    inv[5] = m[0] * m[10] * m[15] - m[0] * m[11] * m[14] - m[8] * m[2] * m[15] + m[8] * m[3] * m[14] + m[12] * m[2] * m[11] - m[12] * m[3] * m[10];
    inv[9] = -m[0] * m[9] * m[15] + m[0] * m[11] * m[13] + m[8] * m[1] * m[15] - m[8] * m[3] * m[13] - m[12] * m[1] * m[11] + m[12] * m[3] * m[9];
    inv[13] = m[0] * m[9] * m[14] - m[0] * m[10] * m[13] - m[8] * m[1] * m[14] + m[8] * m[2] * m[13] + m[12] * m[1] * m[10] - m[12] * m[2] * m[9];
    inv[2] = m[1] * m[6] * m[15] - m[1] * m[7] * m[14] - m[5] * m[2] * m[15] + m[5] * m[3] * m[14] + m[13] * m[2] * m[7] - m[13] * m[3] * m[6];
    inv[6] = -m[0] * m[6] * m[15] + m[0] * m[7] * m[14] + m[4] * m[2] * m[15] - m[4] * m[3] * m[14] - m[12] * m[2] * m[7] + m[12] * m[3] * m[6];
    inv[10] = m[0] * m[5] * m[15] - m[0] * m[7] * m[13] - m[4] * m[1] * m[15] + m[4] * m[3] * m[13] + m[12] * m[1] * m[7] - m[12] * m[3] * m[5];
    inv[14] = -m[0] * m[5] * m[14] + m[0] * m[6] * m[13] + m[4] * m[1] * m[14] - m[4] * m[2] * m[13] - m[12] * m[1] * m[6] + m[12] * m[2] * m[5];
    inv[3] = -m[1] * m[6] * m[11] + m[1] * m[7] * m[10] + m[5] * m[2] * m[11] - m[5] * m[3] * m[10] - m[9] * m[2] * m[7] + m[9] * m[3] * m[6];
    inv[7] = m[0] * m[6] * m[11] - m[0] * m[7] * m[10] - m[4] * m[2] * m[11] + m[4] * m[3] * m[10] + m[8] * m[2] * m[7] - m[8] * m[3] * m[6];
    inv[11] = -m[0] * m[5] * m[11] + m[0] * m[7] * m[9] + m[4] * m[1] * m[11] - m[4] * m[3] * m[9] - m[8] * m[1] * m[7] + m[8] * m[3] * m[5];
    inv[15] = m[0] * m[5] * m[10] - m[0] * m[6] * m[9] - m[4] * m[1] * m[10] + m[4] * m[2] * m[9] + m[8] * m[1] * m[6] - m[8] * m[2] * m[5];
    const det = m[0] * inv[0] + m[1] * inv[4] + m[2] * inv[8] + m[3] * inv[12];
    if (Math.abs(det) < 1e-8) return null;
    const invDet = 1.0 / det;
    for (let i = 0; i < 16; i++) inv[i] *= invDet;
    return inv;
  }

  function mat4TranslateRotateZ(tx, ty, tz, rotY, rotZ) {
    const cy = Math.cos(rotY), sy = Math.sin(rotY);
    const cz = Math.cos(rotZ), sz = Math.sin(rotZ);
    const out = mat4Identity();
    out[0] = cy * cz; out[1] = sz; out[2] = -sy * cz;
    out[4] = -cy * sz; out[5] = cz; out[6] = sy * sz;
    out[8] = sy; out[9] = 0; out[10] = cy;
    out[12] = tx; out[13] = ty; out[14] = tz;
    return out;
  }

  function projectWorldToScreen(mvp, wx, wy, wz, width, height) {
    const cx = mvp[0] * wx + mvp[4] * wy + mvp[8]  * wz + mvp[12];
    const cy = mvp[1] * wx + mvp[5] * wy + mvp[9]  * wz + mvp[13];
    const cz = mvp[2] * wx + mvp[6] * wy + mvp[10] * wz + mvp[14];
    const cw = mvp[3] * wx + mvp[7] * wy + mvp[11] * wz + mvp[15];
    if (cw <= 0.05) return null;
    const ndcX = cx / cw;
    const ndcY = cy / cw;
    const ndcZ = cz / cw;
    if (ndcZ < -1.0 || ndcZ > 1.0) return null;
    return {
      x: (ndcX * 0.5 + 0.5) * width,
      y: (1.0 - (ndcY * 0.5 + 0.5)) * height,
      depth: cw
    };
  }

  function pick3DZoneAtPointer(mvp, mx, my, width, height) {
    if (width <= 1 || height <= 1) return null;
    const inv = mat4Invert(mvp);
    if (inv) {
      const ndcX = (mx / width) * 2.0 - 1.0;
      const ndcY = 1.0 - (my / height) * 2.0;
      const unproj = zNdc => {
        const x = inv[0] * ndcX + inv[4] * ndcY + inv[8]  * zNdc + inv[12];
        const y = inv[1] * ndcX + inv[5] * ndcY + inv[9]  * zNdc + inv[13];
        const z = inv[2] * ndcX + inv[6] * ndcY + inv[10] * zNdc + inv[14];
        const w = inv[3] * ndcX + inv[7] * ndcY + inv[11] * zNdc + inv[15];
        const iw = 1.0 / (Math.abs(w) > 1e-6 ? w : 1e-6);
        return [x * iw, y * iw, z * iw];
      };
      const pNear = unproj(-1.0);
      const pFar = unproj(1.0);
      let dx = pFar[0] - pNear[0], dy = pFar[1] - pNear[1], dz = pFar[2] - pNear[2];
      const dl = Math.hypot(dx, dy, dz) || 1.0;
      dx /= dl; dy /= dl; dz /= dl;

      let bestZone = null;
      let bestT = 1e9;
      for (const z of ZONES_DATA) {
        const ocx = pNear[0] - z.pos[0];
        const ocy = pNear[1] - (z.pos[1] * 0.65);
        const ocz = pNear[2] - z.pos[2];
        const rad = (z.radius || 6.0) * 0.86;
        const b = ocx * dx + ocy * dy + ocz * dz;
        const c = (ocx * ocx + ocy * ocy + ocz * ocz) - rad * rad;
        const disc = b * b - c;
        if (disc >= 0.0) {
          const t = -b - Math.sqrt(disc);
          if (t > 0.0 && t < bestT) {
            bestT = t;
            bestZone = z;
          }
        }
      }
      if (bestZone) return bestZone;
    }

    // Screen-space projected fallback for edge grazing clicks
    let hitZone = null, bestD = 46.0;
    for (const z of ZONES_DATA) {
      const sp = projectWorldToScreen(mvp, z.pos[0], z.pos[1], z.pos[2], width, height);
      if (sp) {
        const d = Math.hypot(sp.x - mx, sp.y - my);
        if (d < bestD) { bestD = d; hitZone = z; }
      }
    }
    return hitZone;
  }

  // Vertex layout for LIT_MESH: [x, y, z, nx, ny, nz, r, g, b, emissive, zoneIdx] = 11 floats
  class MeshBuilder {
    constructor() {
      this.verts = [];
    }
    pushTri(p1, p2, p3, col, emis, zIdx, customNormal) {
      let nx, ny, nz;
      if (customNormal) {
        nx = customNormal[0]; ny = customNormal[1]; nz = customNormal[2];
      } else {
        const ux = p2[0] - p1[0], uy = p2[1] - p1[1], uz = p2[2] - p1[2];
        const vx = p3[0] - p1[0], vy = p3[1] - p1[1], vz = p3[2] - p1[2];
        nx = uy * vz - uz * vy;
        ny = uz * vx - ux * vz;
        nz = ux * vy - uy * vx;
        const l = Math.hypot(nx, ny, nz) || 1;
        nx /= l; ny /= l; nz /= l;
      }
      for (const p of [p1, p2, p3]) {
        this.verts.push(p[0], p[1], p[2], nx, ny, nz, col[0], col[1], col[2], emis, zIdx);
      }
    }
    pushQuad(p1, p2, p3, p4, col, emis = 0.0, zIdx = -1) {
      this.pushTri(p1, p2, p3, col, emis, zIdx);
      this.pushTri(p1, p3, p4, col, emis, zIdx);
    }
    addBox(cx, cy, cz, sx, sy, sz, col, emis = 0.0, zIdx = -1, rotY = 0.0) {
      const hx = sx * 0.5, hy = sy * 0.5, hz = sz * 0.5;
      const c = Math.cos(rotY), s = Math.sin(rotY);
      const xf = (lx, ly, lz) => [cx + lx * c - lz * s, cy + ly, cz + lx * s + lz * c];
      const v000 = xf(-hx, -hy, -hz), v100 = xf(hx, -hy, -hz), v110 = xf(hx, hy, -hz), v010 = xf(-hx, hy, -hz);
      const v001 = xf(-hx, -hy,  hz), v101 = xf(hx, -hy,  hz), v111 = xf(hx, hy,  hz), v011 = xf(-hx, hy,  hz);
      this.pushQuad(v001, v101, v111, v011, col, emis, zIdx);
      this.pushQuad(v100, v000, v010, v110, col, emis, zIdx);
      this.pushQuad(v011, v111, v110, v010, col, emis, zIdx);
      this.pushQuad(v000, v100, v101, v001, col, emis, zIdx);
      this.pushQuad(v101, v100, v110, v111, col, emis, zIdx);
      this.pushQuad(v000, v001, v011, v010, col, emis, zIdx);
    }
    addGableRoof(cx, yBase, cz, sx, roofH, sz, col, emis = 0.0, zIdx = -1, pvSide = false) {
      const hx = sx * 0.5, hz = sz * 0.5;
      const a0 = [cx - hx, yBase, cz - hz], a1 = [cx + hx, yBase, cz - hz];
      const b0 = [cx - hx, yBase, cz + hz], b1 = [cx + hx, yBase, cz + hz];
      const r0 = [cx - hx, yBase + roofH, cz], r1 = [cx + hx, yBase + roofH, cz];
      this.pushQuad(b0, b1, r1, r0, col, emis, zIdx);
      this.pushQuad(a1, a0, r0, r1, col, emis, zIdx);
      this.pushTri(a0, b0, r0, col, emis, zIdx);
      this.pushTri(b1, a1, r1, col, emis, zIdx);
      if (pvSide) {
        const pvCol = [0.09, 0.22, 0.48];
        const p0 = [cx - hx * 0.82, yBase + roofH * 0.22 + 0.06, cz + hz * 0.78];
        const p1 = [cx + hx * 0.82, yBase + roofH * 0.22 + 0.06, cz + hz * 0.78];
        const p2 = [cx + hx * 0.82, yBase + roofH * 0.86 + 0.06, cz + hz * 0.14];
        const p3 = [cx - hx * 0.82, yBase + roofH * 0.86 + 0.06, cz + hz * 0.14];
        this.pushQuad(p0, p1, p2, p3, pvCol, 0.15, zIdx);
      }
    }
    addCylinder(cx, y0, cz, rBot, rTop, h, segs, col, emis = 0.0, zIdx = -1) {
      for (let i = 0; i < segs; i++) {
        const a0 = (i / segs) * Math.PI * 2;
        const a1 = ((i + 1) / segs) * Math.PI * 2;
        const c0 = Math.cos(a0), s0 = Math.sin(a0), c1 = Math.cos(a1), s1 = Math.sin(a1);
        const b0 = [cx + c0 * rBot, y0, cz + s0 * rBot];
        const b1 = [cx + c1 * rBot, y0, cz + s1 * rBot];
        const t1 = [cx + c1 * rTop, y0 + h, cz + s1 * rTop];
        const t0 = [cx + c0 * rTop, y0 + h, cz + s0 * rTop];
        this.pushQuad(b0, b1, t1, t0, col, emis, zIdx);
        this.pushTri([cx, y0 + h, cz], t0, t1, col, emis, zIdx, [0, 1, 0]);
      }
    }
    addRing(cx, y0, cz, rInner, rOuter, segs, col, emis = 0.85, zIdx = -1) {
      for (let i = 0; i < segs; i++) {
        const a0 = (i / segs) * Math.PI * 2;
        const a1 = ((i + 1) / segs) * Math.PI * 2;
        const c0 = Math.cos(a0), s0 = Math.sin(a0), c1 = Math.cos(a1), s1 = Math.sin(a1);
        const p0 = [cx + c0 * rInner, y0, cz + s0 * rInner];
        const p1 = [cx + c0 * rOuter, y0, cz + s0 * rOuter];
        const p2 = [cx + c1 * rOuter, y0, cz + s1 * rOuter];
        const p3 = [cx + c1 * rInner, y0, cz + s1 * rInner];
        this.pushQuad(p0, p1, p2, p3, col, emis, zIdx);
      }
    }
    addPylon(cx, cz, h, zIdx) {
      const steel = [0.62, 0.68, 0.76];
      const bw = 1.35, tw = 0.35;
      const corners = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
      for (const [ sx, sz ] of corners) {
        const p0 = [cx + sx * bw, 0, cz + sz * bw];
        const p1 = [cx + sx * tw, h, cz + sz * tw];
        this.addBox((p0[0] + p1[0]) * 0.5, h * 0.5, (p0[2] + p1[2]) * 0.5, 0.18, h, 0.18, steel, 0.0, zIdx);
      }
      this.addBox(cx, h * 0.64, cz, 4.4, 0.22, 0.28, steel, 0.0, zIdx);
      this.addBox(cx, h * 0.86, cz, 3.4, 0.20, 0.26, steel, 0.0, zIdx);
      this.addBox(cx, h + 0.22, cz, 0.28, 0.28, 0.28, [0.95, 0.22, 0.22], 0.9, zIdx);
    }
    toFloat32() {
      return new Float32Array(this.verts);
    }
  }

  function buildPowerTubes(links) {
    const out = [];
    const segsAround = 6;
    links.forEach((lnk, lIdx) => {
      const pts = [];
      const steps = 18;
      for (let i = 0; i <= steps; i++) {
        const t = i / steps;
        const omt = 1 - t;
        const x = omt * omt * lnk.p0[0] + 2 * omt * t * lnk.ctrl[0] + t * t * lnk.p1[0];
        const y = omt * omt * lnk.p0[1] + 2 * omt * t * lnk.ctrl[1] + t * t * lnk.p1[1];
        const z = omt * omt * lnk.p0[2] + 2 * omt * t * lnk.ctrl[2] + t * t * lnk.p1[2];
        pts.push([x, y, z, t]);
      }
      const rad = lnk.radius || 0.15;
      for (let i = 0; i < steps; i++) {
        const a = pts[i], b = pts[i + 1];
        let dx = b[0] - a[0], dy = b[1] - a[1], dz = b[2] - a[2];
        const dl = Math.hypot(dx, dy, dz) || 1;
        dx /= dl; dy /= dl; dz /= dl;
        let ux = -dz, uy = 0, uz = dx;
        let ul = Math.hypot(ux, uy, uz);
        if (ul < 0.01) { ux = 1; uy = 0; uz = 0; ul = 1; }
        ux /= ul; uy /= ul; uz /= ul;
        const vx = dy * uz - dz * uy, vy = dz * ux - dx * uz, vz = dx * uy - dy * ux;

        for (let k = 0; k < segsAround; k++) {
          const ang0 = (k / segsAround) * Math.PI * 2;
          const ang1 = ((k + 1) / segsAround) * Math.PI * 2;
          const c0 = Math.cos(ang0), s0 = Math.sin(ang0);
          const c1 = Math.cos(ang1), s1 = Math.sin(ang1);
          const r00 = [a[0] + (ux * c0 + vx * s0) * rad, a[1] + (uy * c0 + vy * s0) * rad, a[2] + (uz * c0 + vz * s0) * rad];
          const r01 = [a[0] + (ux * c1 + vx * s1) * rad, a[1] + (uy * c1 + vy * s1) * rad, a[2] + (uz * c1 + vz * s1) * rad];
          const r11 = [b[0] + (ux * c1 + vx * s1) * rad, b[1] + (uy * c1 + vy * s1) * rad, b[2] + (uz * c1 + vz * s1) * rad];
          const r10 = [b[0] + (ux * c0 + vx * s0) * rad, b[1] + (uy * c0 + vy * s0) * rad, b[2] + (uz * c0 + vz * s0) * rad];

          for (const [p, uVal] of [[r00, a[3]], [r01, a[3]], [r11, b[3]], [r00, a[3]], [r11, b[3]], [r10, b[3]]]) {
            out.push(p[0], p[1], p[2], uVal * lnk.pulseRepeats, 1.0, lIdx);
          }
        }
      }
    });
    return new Float32Array(out);
  }

  // ==========================================================================
  // 3. PROCEDURAL DUTCH GRID DIORAMA SCENE DEFINITION
  // ==========================================================================
  const ZONE_INDEX_MAP = {};
  ZONES_DATA.forEach((z, idx) => { ZONE_INDEX_MAP[z.id] = idx; });

  const WIND_TURBINES = [
    { x: -23.0, z: -17.5, h: 11.2, phase: 0.0 },
    { x: -17.0, z: -19.2, h: 10.6, phase: 2.1 },
    { x: -11.5, z: -17.8, h: 10.2, phase: 4.2 }
  ];

  const POWER_LINKS = [
    // 0: Wind -> Pylon 1 -> 1: Pylon 2 -> HS/MS Substation (Overhead 380/150 kV)
    { p0: [-17.0, 10.4, -19.2], ctrl: [-15.5, 9.2, -14.5], p1: [-14.0, 8.8, -10.5], radius: 0.14, pulseRepeats: 4.0, kind: 'wind' },
    { p0: [-14.0, 8.8, -10.5],  ctrl: [-8.5, 6.8, -6.2],   p1: [-2.8, 4.4, -2.5],   radius: 0.17, pulseRepeats: 5.0, kind: 'ehv' },
    // 2: Substation <-> Solar Park (10/20 kV Renewable Feeder - reverses strongly on sunny midday, 0 at night!)
    { p0: [-0.8, 0.35, -2.2],   ctrl: [7.0, 0.25, -10.0],  p1: [14.8, 0.45, -15.2], radius: 0.16, pulseRepeats: 6.0, kind: 'solar' },
    // 3: Substation -> Heavy Industrial Cluster
    { p0: [-3.4, 0.35, -0.8],   ctrl: [-11.0, 0.25, 3.0],  p1: [-18.2, 0.45, 7.8],  radius: 0.17, pulseRepeats: 6.0, kind: 'ind' },
    // 4: Substation <-> MS Ring Switch Vault (Primary MS Feeder A)
    { p0: [-0.5, 0.35, -0.5],   ctrl: [2.0, 0.22, 1.2],    p1: [4.5, 0.35, 2.5],    radius: 0.16, pulseRepeats: 3.5, kind: 'ringA' },
    // 5: Substation <-> Business Park / GTO Battery Hub
    { p0: [0.2, 0.35, -1.6],    ctrl: [8.0, 0.25, -2.2],   p1: [15.2, 0.40, -1.5],  radius: 0.16, pulseRepeats: 5.0, kind: 'sme' },
    // 6: SME Hub <-> MS Ring Tie-Switch (Open netopening until AC DistFlow is toggled!)
    { p0: [15.2, 0.40, -1.5],   ctrl: [10.5, 0.25, 1.2],   p1: [4.5, 0.35, 2.5],    radius: 0.15, pulseRepeats: 4.5, kind: 'ringB' },
    // 7: MS Ring -> EV Fast-Charging Plaza
    { p0: [3.8, 0.32, 3.0],     ctrl: [-4.5, 0.22, 9.8],   p1: [-13.2, 0.38, 16.2], radius: 0.15, pulseRepeats: 6.0, kind: 'ev' },
    // 8: MS Ring <-> Existing Neighborhood E-ruimte
    { p0: [4.6, 0.32, 3.0],     ctrl: [4.6, 0.22, 8.8],    p1: [4.5, 0.38, 13.8],   radius: 0.16, pulseRepeats: 4.5, kind: 'home' },
    // 9: Existing E-ruimte -> Blocked New-Build Housing Queue
    { p0: [5.2, 0.35, 14.0],    ctrl: [11.5, 0.22, 13.8],  p1: [17.2, 0.38, 13.5],  radius: 0.15, pulseRepeats: 4.5, kind: 'queue' }
  ];

  function buildStaticDioramaMeshes() {
    const main = new MeshBuilder();
    const queue = new MeshBuilder();
    const blade = new MeshBuilder();
    const gtvCage = new MeshBuilder();
    const ring = new MeshBuilder();

    // Diorama Architectural Plinth, Polder Dykes & Subtle 6m Grid Lines
    main.addBox(0, -1.35, 0, 54.0, 2.2, 48.0, [0.11, 0.15, 0.22], 0.0, -1);
    main.addBox(0, -0.14, 0, 52.4, 0.28, 46.4, [0.17, 0.26, 0.21], 0.0, -1);
    main.addBox(0, 0.24, -22.8, 52.2, 0.48, 0.85, [0.22, 0.31, 0.24], 0.0, -1);
    for (let gx = -24; gx <= 24; gx += 8) {
      main.addBox(gx, 0.01, 0, 0.04, 0.02, 46.0, [0.24, 0.33, 0.28], 0.04, -1);
    }
    for (let gz = -20; gz <= 20; gz += 8) {
      main.addBox(0, 0.01, gz, 52.0, 0.02, 0.04, [0.24, 0.33, 0.28], 0.04, -1);
    }

    // Dutch Polder Canal + Bridge
    main.addBox(-4.0, 0.02, -8.2, 48.0, 0.06, 2.6, [0.10, 0.32, 0.52], 0.14, -1, 0.12);
    main.addBox(-1.8, 0.16, -8.0, 3.2, 0.24, 3.4, [0.34, 0.38, 0.44], 0.0, -1, 0.12);

    // Asphalt Highway & Neighborhood Roadways
    main.addBox(0, 0.03, 19.6, 51.0, 0.06, 2.6, [0.14, 0.16, 0.20], 0.0, -1);
    for (let x = -22; x <= 22; x += 4.5) {
      main.addBox(x, 0.07, 19.6, 1.8, 0.02, 0.14, [0.75, 0.78, 0.84], 0.18, -1);
    }
    main.addBox(4.5, 0.03, 8.5, 2.0, 0.05, 22.0, [0.17, 0.19, 0.24], 0.0, -1);

    // Zone 1: TenneT EHV Pylons & Wind Tower Masts
    const zEhv = ZONE_INDEX_MAP['tennet_ehv'];
    main.addPylon(-14.0, -10.5, 10.2, zEhv);
    main.addPylon(-7.5, -5.8, 9.4, zEhv);
    for (const wt of WIND_TURBINES) {
      main.addCylinder(wt.x, 0.0, wt.z, 0.46, 0.24, wt.h, 10, [0.88, 0.91, 0.95], 0.04, zEhv);
      main.addBox(wt.x, wt.h + 0.22, wt.z + 0.15, 0.65, 0.58, 1.35, [0.92, 0.94, 0.98], 0.05, zEhv);
    }
    // Clean 3-blade rotor with hub cone & 120-deg symmetry
    blade.addCylinder(0, -0.15, 0.26, 0.28, 0.10, 0.36, 8, [0.94, 0.96, 0.99], 0.08, zEhv);
    for (let b = 0; b < 3; b++) {
      const a = (b / 3) * Math.PI * 2;
      const ca = Math.cos(a), sa = Math.sin(a);
      const nx = -sa, ny = ca;
      const r0 = 0.2, r1 = 4.8, w0 = 0.24, w1 = 0.07;
      const p1 = [ca * r0 - nx * w0, sa * r0 - ny * w0, 0.28];
      const p2 = [ca * r0 + nx * w0, sa * r0 + ny * w0, 0.24];
      const p3 = [ca * r1 + nx * w1, sa * r1 + ny * w1, 0.20];
      const p4 = [ca * r1 - nx * w1, sa * r1 - ny * w1, 0.22];
      blade.pushQuad(p1, p2, p3, p4, [0.92, 0.95, 0.99], 0.08, zEhv);
      blade.pushQuad(p2, p1, p4, p3, [0.86, 0.90, 0.96], 0.06, zEhv);
    }

    // Zone 2: Primary Enexis HS/MS Substation
    const zSub = ZONE_INDEX_MAP['hs_ms_substation'];
    main.addBox(-2.0, 0.16, -1.5, 9.6, 0.32, 7.8, [0.28, 0.32, 0.38], 0.0, zSub);
    main.addBox(-4.6, 1.45, -2.6, 3.2, 2.3, 4.2, [0.44, 0.50, 0.58], 0.04, zSub);
    main.addBox(-4.6, 1.75, -0.46, 2.2, 0.45, 0.08, [0.35, 0.72, 0.98], 0.85, zSub);
    for (const tz of [-3.0, 0.2]) {
      main.addBox(-0.6, 1.35, tz, 2.5, 2.1, 1.9, [0.34, 0.39, 0.46], 0.05, zSub);
      for (let f = -0.9; f <= 0.9; f += 0.45) {
        main.addBox(-0.6 + f, 1.30, tz + 1.02, 0.14, 1.65, 0.22, [0.26, 0.31, 0.38], 0.0, zSub);
      }
      for (const bx of [-1.2, -0.6, 0.0]) {
        main.addCylinder(bx, 2.4, tz - 0.35, 0.12, 0.07, 1.05, 6, [0.76, 0.58, 0.46], 0.08, zSub);
      }
    }
    main.addBox(1.4, 2.2, -1.5, 0.22, 3.8, 5.6, [0.56, 0.62, 0.70], 0.0, zSub);

    // Architectural Wireframe Amber "Ghost GTV" Reservation Cage (12 struts so transformers stay visible inside!)
    const gCol = [0.98, 0.68, 0.14];
    const gx = -0.6, gy = 3.2, gz = -1.4, gsx = 5.4, gsy = 4.6, gsz = 5.6, gt = 0.16;
    for (const sx of [-1, 1]) {
      for (const sz of [-1, 1]) {
        gtvCage.addBox(gx + sx * gsx * 0.5, gy, gz + sz * gsz * 0.5, gt, gsy, gt, gCol, 0.88, zSub);
      }
      gtvCage.addBox(gx + sx * gsx * 0.5, gy + gsy * 0.5, gz, gt, gt, gsz, gCol, 0.88, zSub);
      gtvCage.addBox(gx + sx * gsx * 0.5, gy - gsy * 0.5, gz, gt, gt, gsz, gCol, 0.88, zSub);
    }
    for (const sz of [-1, 1]) {
      gtvCage.addBox(gx, gy + gsy * 0.5, gz + sz * gsz * 0.5, gsx, gt, gt, gCol, 0.88, zSub);
      gtvCage.addBox(gx, gy - gsy * 0.5, gz + sz * gsz * 0.5, gsx, gt, gt, gCol, 0.88, zSub);
    }

    // Zone 3: Utility-Scale Solar Park
    const zSol = ZONE_INDEX_MAP['solar_park'];
    main.addBox(15.0, 0.06, -15.5, 12.6, 0.12, 9.6, [0.14, 0.26, 0.18], 0.0, zSol);
    for (let r = 0; r < 4; r++) {
      for (let c = 0; c < 5; c++) {
        const px = 10.4 + c * 2.3;
        const pz = -18.8 + r * 2.2;
        main.addBox(px, 0.45, pz, 0.14, 0.85, 0.14, [0.55, 0.60, 0.66], 0.0, zSol);
        const p0 = [px - 0.98, 0.48, pz + 0.72], p1 = [px + 0.98, 0.48, pz + 0.72];
        const p2 = [px + 0.98, 1.18, pz - 0.62], p3 = [px - 0.98, 1.18, pz - 0.62];
        main.pushQuad(p0, p1, p2, p3, [0.08, 0.26, 0.58], 0.24, zSol);
      }
    }

    // Zone 4: Heavy Industrial Cluster & Queued E-Boiler
    const zInd = ZONE_INDEX_MAP['industrial_cluster'];
    main.addBox(-18.5, 0.12, 8.0, 11.4, 0.24, 10.4, [0.24, 0.27, 0.32], 0.0, zInd);
    main.addBox(-20.4, 2.2, 6.4, 5.4, 4.0, 5.6, [0.42, 0.46, 0.52], 0.03, zInd);
    main.addBox(-20.4, 2.6, 9.25, 3.8, 0.55, 0.08, [0.96, 0.76, 0.38], 0.85, zInd);
    main.addCylinder(-22.2, 4.2, 4.6, 0.48, 0.34, 5.4, 8, [0.68, 0.70, 0.74], 0.0, zInd);
    main.addCylinder(-22.2, 8.8, 4.6, 0.36, 0.34, 0.85, 8, [0.88, 0.24, 0.22], 0.35, zInd);
    main.addCylinder(-15.2, 0.24, 5.2, 1.25, 1.25, 3.2, 10, [0.56, 0.61, 0.68], 0.02, zInd);
    queue.addBox(-15.4, 1.85, 10.2, 4.2, 3.3, 3.8, [0.22, 0.76, 0.58], 0.45, zInd);

    // Zone 5: SME Business Park & GTO Containerized Battery Hub
    const zSme = ZONE_INDEX_MAP['sme_hub'];
    main.addBox(15.8, 0.10, -1.5, 11.2, 0.20, 9.4, [0.25, 0.29, 0.35], 0.0, zSme);
    main.addBox(17.4, 1.75, -3.4, 6.2, 3.2, 3.8, [0.48, 0.53, 0.60], 0.02, zSme);
    main.addBox(17.4, 3.40, -3.4, 5.2, 0.08, 2.8, [0.09, 0.24, 0.52], 0.18, zSme);
    main.addBox(17.4, 1.95, -1.46, 4.4, 0.45, 0.08, [0.95, 0.80, 0.44], 0.82, zSme);
    main.addBox(12.2, 1.05, 0.8, 2.8, 1.7, 1.3, [0.86, 0.92, 0.96], 0.12, zSme);
    main.addBox(12.2, 1.05, 2.5, 2.8, 1.7, 1.3, [0.86, 0.92, 0.96], 0.12, zSme);
    main.addBox(10.76, 1.15, 0.8, 0.10, 0.85, 0.75, [0.12, 0.88, 0.64], 0.92, zSme);
    main.addBox(10.76, 1.15, 2.5, 0.10, 0.85, 0.75, [0.12, 0.88, 0.64], 0.92, zSme);

    // Zone 6: 10/20 kV Underground MS Ring & Netopening Vault
    const zRing = ZONE_INDEX_MAP['ms_ring_switch'];
    main.addBox(4.5, 0.14, 2.5, 4.2, 0.28, 4.2, [0.20, 0.25, 0.34], 0.06, zRing);
    main.addBox(4.5, 1.05, 2.5, 1.9, 1.65, 1.9, [0.22, 0.52, 0.86], 0.32, zRing);

    // Zone 7: Highway EV Fast-Charging Canopy & Fleet Plaza
    const zEv = ZONE_INDEX_MAP['ev_plaza'];
    main.addBox(-13.5, 0.08, 16.2, 10.4, 0.16, 4.8, [0.22, 0.25, 0.31], 0.0, zEv);
    main.addBox(-13.5, 2.65, 15.8, 8.8, 0.22, 3.4, [0.12, 0.32, 0.64], 0.32, zEv);
    main.addBox(-16.8, 1.35, 15.8, 0.28, 2.5, 0.28, [0.64, 0.70, 0.78], 0.0, zEv);
    main.addBox(-10.2, 1.35, 15.8, 0.28, 2.5, 0.28, [0.64, 0.70, 0.78], 0.0, zEv);
    for (let i = 0; i < 4; i++) {
      const ex = -16.2 + i * 1.85;
      main.addBox(ex, 0.85, 14.7, 0.42, 1.45, 0.34, [0.88, 0.92, 0.96], 0.15, zEv);
      main.addBox(ex, 1.15, 14.89, 0.24, 0.48, 0.06, [0.18, 0.85, 0.96], 0.95, zEv);
      main.addBox(ex, 0.42, 16.4, 0.98, 0.48, 1.95, [0.22 + i * 0.12, 0.46, 0.78], 0.05, zEv);
      main.addBox(ex, 0.78, 16.3, 0.84, 0.36, 1.05, [0.72, 0.84, 0.96], 0.25, zEv);
    }

    // Zone 8: Existing Dutch Row-House Neighborhood, PV & Heat Pumps
    const zHome = ZONE_INDEX_MAP['neighborhood'];
    main.addBox(4.5, 0.85, 12.6, 1.65, 1.55, 1.35, [0.24, 0.56, 0.38], 0.14, zHome);
    const brickCols = [[0.68, 0.34, 0.26], [0.62, 0.38, 0.30], [0.72, 0.44, 0.32], [0.56, 0.32, 0.26]];
    for (let r = 0; r < 2; r++) {
      for (let h = 0; h < 4; h++) {
        const hx = -1.2 + h * 2.1 + (h >= 2 ? 3.4 : 0.0);
        const hz = 12.8 + r * 3.8;
        const bCol = brickCols[(h + r) % brickCols.length];
        main.addBox(hx, 1.05, hz, 1.92, 2.0, 2.35, bCol, 0.0, zHome);
        main.addGableRoof(hx, 2.05, hz, 1.96, 1.15, 2.45, [0.24, 0.26, 0.32], 0.0, zHome, true);
        main.addBox(hx, 1.05, hz + 1.19, 1.10, 0.62, 0.06, [1.0, 0.82, 0.44], 0.95, zHome);
        main.addBox(hx + 0.65, 0.36, hz - 1.28, 0.48, 0.58, 0.28, [0.88, 0.90, 0.94], 0.05, zHome);
      }
    }

    // Zone 9: Blocked New-Build Housing, School & Clinic Queue
    const zQueue = ZONE_INDEX_MAP['housing_queue'];
    main.addBox(17.6, 0.06, 13.5, 10.6, 0.12, 8.6, [0.24, 0.26, 0.30], 0.0, zQueue);
    queue.addBox(15.2, 1.65, 11.2, 4.4, 3.1, 3.2, [0.84, 0.88, 0.94], 0.28, zQueue);
    queue.addBox(15.2, 2.05, 12.84, 3.4, 0.65, 0.08, [0.98, 0.84, 0.48], 0.95, zQueue);
    for (let h = 0; h < 3; h++) {
      const qx = 14.6 + h * 2.5;
      const qz = 15.6;
      queue.addBox(qx, 1.15, qz, 2.15, 2.1, 2.4, [0.76, 0.46, 0.34], 0.22, zQueue);
      queue.addGableRoof(qx, 2.20, qz, 2.2, 1.1, 2.5, [0.22, 0.30, 0.42], 0.18, zQueue, true);
      queue.addBox(qx, 1.15, qz + 1.22, 1.2, 0.62, 0.06, [1.0, 0.85, 0.48], 0.95, zQueue);
    }

    // Unit Ground Selection Ring (scaled per selected/hovered zone radius)
    ring.addRing(0, 0.12, 0, 0.86, 1.0, 28, [0.24, 0.64, 1.0], 0.95, -9);

    return {
      mainVerts: main.toFloat32(),
      queueVerts: queue.toFloat32(),
      bladeVerts: blade.toFloat32(),
      gtvVerts: gtvCage.toFloat32(),
      ringVerts: ring.toFloat32(),
      tubeVerts: buildPowerTubes(POWER_LINKS)
    };
  }

  // ==========================================================================
  // 4. WEBGL SHADERS & RENDERING PIPELINE (+ CANVAS2D PERSPECTIVE FALLBACK)
  // ==========================================================================
  const VS_LIT = `
    attribute vec3 aPos;
    attribute vec3 aNorm;
    attribute vec3 aCol;
    attribute float aEmis;
    attribute float aZone;
    uniform mat4 uMVP;
    uniform mat4 uModel;
    varying vec3 vNorm;
    varying vec3 vWorldPos;
    varying vec3 vCol;
    varying float vEmis;
    varying float vZone;
    void main() {
      vec4 wp = uModel * vec4(aPos, 1.0);
      vWorldPos = wp.xyz;
      vNorm = normalize(mat3(uModel) * aNorm);
      vCol = aCol;
      vEmis = aEmis;
      vZone = aZone;
      gl_Position = uMVP * wp;
    }
  `;

  const FS_LIT = `
    precision mediump float;
    varying vec3 vNorm;
    varying vec3 vWorldPos;
    varying vec3 vCol;
    varying float vEmis;
    varying float vZone;
    uniform vec3 uSunDir;
    uniform vec3 uSunCol;
    uniform vec3 uSkyCol;
    uniform vec3 uFogCol;
    uniform vec3 uCamPos;
    uniform float uNightMix;
    uniform float uSelZone;
    uniform float uHovZone;
    uniform float uAlpha;
    uniform vec3 uTintCol;
    uniform float uTintMix;
    void main() {
      vec3 N = normalize(vNorm);
      vec3 V = normalize(uCamPos - vWorldPos);
      float ndl = max(dot(N, uSunDir), 0.0);
      vec3 H = normalize(uSunDir + V);
      float spec = pow(max(dot(N, H), 0.0), 28.0) * 0.28;
      float hemi = N.y * 0.5 + 0.5;
      vec3 base = mix(vCol, uTintCol, uTintMix);
      vec3 lit = base * (uSkyCol * (0.38 + 0.36 * hemi) + uSunCol * ndl * 0.88) + uSunCol * spec;

      float winGlow = vEmis * (0.28 + 0.92 * uNightMix);
      lit += base * winGlow;

      float isSel = (abs(vZone - uSelZone) < 0.25) ? 1.0 : 0.0;
      float isHov = (abs(vZone - uHovZone) < 0.25) ? 1.0 : 0.0;
      if (isSel > 0.5 || isHov > 0.5) {
        float rim = pow(1.0 - max(dot(N, V), 0.0), 2.2);
        vec3 rimCol = (isSel > 0.5) ? vec3(0.28, 0.68, 1.0) : vec3(0.76, 0.88, 1.0);
        lit += rimCol * (0.20 + 0.58 * rim);
      }

      float dist = length(uCamPos - vWorldPos);
      float fog = clamp(1.0 - exp(-max(dist - 30.0, 0.0) * 0.013), 0.0, 0.80);
      vec3 finalCol = mix(lit, uFogCol, fog);
      gl_FragColor = vec4(finalCol, uAlpha);
    }
  `;

  const VS_TUBE = `
    attribute vec3 aPos;
    attribute float aU;
    attribute float aRad;
    attribute float aLink;
    uniform mat4 uMVP;
    varying float vU;
    varying float vLink;
    varying vec3 vWorldPos;
    void main() {
      vU = aU;
      vLink = aLink;
      vWorldPos = aPos;
      gl_Position = uMVP * vec4(aPos, 1.0);
    }
  `;

  const FS_TUBE = `
    precision mediump float;
    varying float vU;
    varying float vLink;
    varying vec3 vWorldPos;
    uniform float uTime;
    uniform float uLinkDir[10];
    uniform float uLinkSpeed[10];
    uniform float uLinkLoad[10];
    uniform vec3 uCamPos;
    uniform vec3 uFogCol;
    uniform float uIsLight;
    uniform float uDistFlowActive;
    uniform float uQueueOpen;
    void main() {
      float dir = 0.0;
      float spd = 0.0;
      float load = 0.0;
      for (int i = 0; i < 10; i++) {
        if (abs(vLink - float(i)) < 0.3) {
          dir = uLinkDir[i];
          spd = uLinkSpeed[i];
          load = uLinkLoad[i];
        }
      }

      vec3 baseCable = (uIsLight > 0.5) ? vec3(0.22, 0.30, 0.42) : vec3(0.18, 0.27, 0.40);
      vec3 pulseCol = vec3(0.08, 0.80, 0.54);
      if (load > 0.98) {
        pulseCol = vec3(0.96, 0.20, 0.22);
      } else if (load > 0.72) {
        pulseCol = vec3(0.96, 0.65, 0.12);
      }
      if (abs(vLink - 6.0) < 0.3 && uDistFlowActive > 0.5) {
        pulseCol = vec3(0.20, 0.76, 0.98);
      }
      if (dir < -0.5 && abs(vLink - 2.0) < 0.3 && load <= 0.98) {
        pulseCol = vec3(0.98, 0.72, 0.16);
      }

      float colMix = 0.08;
      if (spd > 0.02) {
        float phase = fract(vU * (-dir) + uTime * spd);
        float head = smoothstep(0.55, 0.96, phase) * smoothstep(1.0, 0.94, phase);
        float tail = smoothstep(0.15, 0.72, phase) * 0.32;
        colMix = clamp(0.24 + head * 0.95 + tail, 0.0, 1.0);
      } else if (abs(vLink - 9.0) < 0.3 && uQueueOpen < 0.5) {
        baseCable = vec3(0.42, 0.20, 0.22);
        colMix = 0.05;
      }

      vec3 col = mix(baseCable, pulseCol, colMix);
      float dist = length(uCamPos - vWorldPos);
      float fog = clamp(1.0 - exp(-max(dist - 30.0, 0.0) * 0.013), 0.0, 0.78);
      gl_FragColor = vec4(mix(col, uFogCol, fog), 0.96);
    }
  `;

  const VS_HALO = `
    attribute vec2 aCorner;
    uniform mat4 uProj;
    uniform mat4 uView;
    uniform vec3 uCenter;
    uniform float uSize;
    varying vec2 vUv;
    void main() {
      vUv = aCorner;
      vec4 vc = uView * vec4(uCenter, 1.0);
      vc.xy += aCorner * uSize;
      gl_Position = uProj * vc;
    }
  `;

  const FS_HALO = `
    precision mediump float;
    varying vec2 vUv;
    uniform vec3 uHaloCol;
    uniform float uIntensity;
    uniform float uIsLight;
    void main() {
      float d = length(vUv);
      float falloff = exp(-d * d * 3.6) * smoothstep(1.0, 0.08, d);
      if (uIsLight > 0.5) {
        gl_FragColor = vec4(uHaloCol, falloff * uIntensity * 0.58);
      } else {
        gl_FragColor = vec4(uHaloCol * uIntensity, falloff * uIntensity);
      }
    }
  `;

  function compileProgram(gl, vsSrc, fsSrc) {
    const compile = (type, src) => {
      const sh = gl.createShader(type);
      gl.shaderSource(sh, src);
      gl.compileShader(sh);
      if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) {
        gl.deleteShader(sh);
        return null;
      }
      return sh;
    };
    const vs = compile(gl.VERTEX_SHADER, vsSrc);
    const fs = compile(gl.FRAGMENT_SHADER, fsSrc);
    if (!vs || !fs) return null;
    const prog = gl.createProgram();
    gl.attachShader(prog, vs);
    gl.attachShader(prog, fs);
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return null;
    return prog;
  }

  const cam = {
    theta: -0.35, phi: 0.54, radius: 58.0, tx: -2.0, ty: 1.8, tz: 4.0,
    goalTheta: -0.35, goalPhi: 0.54, goalRadius: 58.0, goalTx: -2.0, goalTy: 1.8, goalTz: 4.0,
    eye: [0, 28, 52],
    mvp: mat4Identity()
  };

  function setCameraGoal(preset) {
    cam.goalTheta = preset.theta;
    cam.goalPhi = preset.phi;
    cam.goalRadius = preset.radius;
    cam.goalTx = preset.tx;
    cam.goalTy = preset.ty;
    cam.goalTz = preset.tz;
    if (!canAnimate()) {
      cam.theta = cam.goalTheta; cam.phi = cam.goalPhi; cam.radius = cam.goalRadius;
      cam.tx = cam.goalTx; cam.ty = cam.goalTy; cam.tz = cam.goalTz;
    }
  }

  function resetActiveCamera() {
    const ch = CHAPTERS_DATA.find(c => c.id === state.chapterId) || CHAPTERS_DATA[0];
    setCameraGoal(ch.cam);
  }

  // ==========================================================================
  // 5. DOM HUD WIRING, COLLAPSIBLE DRAWERS, 2-LINE 3D PINS & SCRUBBABLE CHART
  // ==========================================================================
  const canvas = document.getElementById('gl-canvas');
  const pinsLayer = document.getElementById('pins-layer');
  const hoverTooltip = document.getElementById('hover-3d-tooltip');
  const pinEls = {};

  function syncTopbarOffset() {
    const tb = document.getElementById('hud-topbar');
    if (tb && tb.offsetHeight && tb.offsetHeight > 24) {
      document.documentElement.style.setProperty('--topbar-offset', (tb.offsetHeight + 18) + 'px');
    }
  }

  let prevPillShown = false;
  function syncDrawerClasses() {
    if (!document.body) return;
    document.body.classList.toggle('hud-cinema', Boolean(state.cinemaMode));
    document.body.classList.toggle('left-collapsed', Boolean(state.leftCollapsed));
    document.body.classList.toggle('right-collapsed', Boolean(state.rightCollapsed));
    const cBtn = document.getElementById('btn-cinema-mode');
    const ui = UI_STRINGS_3D[state.lang] || UI_STRINGS_3D['en-nl'];
    if (cBtn) {
      cBtn.classList.toggle('active', Boolean(state.cinemaMode));
      cBtn.setAttribute('aria-pressed', state.cinemaMode ? 'true' : 'false');
      const cLbl = document.getElementById('cinema-btn-lbl') || cBtn;
      cLbl.textContent = state.cinemaMode ? (ui.btnCinemaOn || 'Exit Cinema') : (ui.btnCinema || 'Cinema');
    }
    const pillShown = Boolean(state.cinemaMode || state.rightCollapsed);
    if (pillShown && !prevPillShown && !bootHydrating) {
      const cPillTxt = document.getElementById('cinema-pill-text');
      if (cPillTxt) animateContentSwap(cPillTxt, 'cinema-pill');
    }
    prevPillShown = pillShown;
  }

  function build3DPins() {
    if (!pinsLayer) return;
    pinsLayer.innerHTML = '';
    ZONES_DATA.forEach(z => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'pin-3d';
      btn.setAttribute('data-action', 'select-zone');
      btn.setAttribute('data-zone', z.id);
      const sName = (z.shortName && (z.shortName[state.lang] || z.shortName['en-nl'])) || z.badge;
      btn.innerHTML =
        '<span class="pin-dot"></span>' +
        '<span class="pin-lbl-stack">' +
          '<span class="pin-lbl">' + escapeHtml(sName) + '</span>' +
          '<span class="pin-tele">' + escapeHtml(z.badge) + '</span>' +
        '</span>';
      pinsLayer.appendChild(btn);
      pinEls[z.id] = btn;
    });
  }

  function formatZoneLiveMetric(z, summary) {
    const cur = summary.cur;
    if (z.id === 'hs_ms_substation') {
      return Math.round(cur.gtvContractedPct) + '% \u2022 ' + Math.round(cur.topOilC) + '\u00b0C';
    }
    if (z.id === 'tennet_ehv') {
      return (cur.netFlow >= 0 ? '+' : '') + cur.netFlow.toFixed(0) + ' MW \u2022 Wind ' + cur.windMw.toFixed(1) + 'MW';
    }
    if (z.id === 'solar_park') {
      return cur.utilPvEff < 0.25 ? '0 MW (Night)' : ('-' + cur.utilPvEff.toFixed(0) + ' MW \u2191 PV');
    }
    if (z.id === 'industrial_cluster') {
      return '+' + cur.indMw.toFixed(0) + ' MW' + (state.mitigations.tdtr ? ' \u2022 TDTR' : '');
    }
    if (z.id === 'sme_hub') {
      if (state.mitigations.gtoBess) {
        const bSign = cur.bessMw < -0.2 ? (cur.bessMw.toFixed(1) + 'MW \u2191') : (cur.bessMw > 0.2 ? ('+' + cur.bessMw.toFixed(1) + 'MW \u2193') : 'Idle');
        return 'BESS ' + bSign + ' (' + Math.round(cur.bessSocPct) + '%)';
      }
      return '+' + cur.smeMw.toFixed(0) + ' MW \u2022 10/20 kV';
    }
    if (z.id === 'ms_ring_switch') {
      return state.mitigations.distflow
        ? ('CLOSED \u2022 ' + Math.abs(cur.tieTransferMw).toFixed(1) + ' MW')
        : 'OPEN (0 MW)';
    }
    if (z.id === 'ev_plaza') {
      return '+' + cur.evMw.toFixed(1) + ' MW' + (state.mitigations.tdtr ? ' \u2022 Smart' : '');
    }
    if (z.id === 'neighborhood') {
      return Math.round(cur.lvVolt) + ' V \u2022 ' + (cur.resNetMw >= 0 ? ('+' + cur.resNetMw.toFixed(0) + 'MW') : (cur.resNetMw.toFixed(0) + 'MW \u2191'));
    }
    if (z.id === 'housing_queue') {
      return summary.queueUnlocked ? 'LIVE \u2713 Connected' : 'LOCKED Queue';
    }
    return z.badge;
  }

  function render24hMiniChart(summary) {
    const svg = document.getElementById('diurnal-svg');
    if (!svg) return;
    const padL = 26, padR = 8, topY = 8, botY = 88;
    const plotW = 336 - padL - padR;
    const midY = 48;
    const scaleY = 23.0; // 1.0 * firmCap = 23px

    const capRatio = summary.cur.firmCap / 100.0;
    const capTopY = (midY - capRatio * scaleY).toFixed(1);
    const capBotY = (midY + capRatio * scaleY).toFixed(1);

    const activePts = summary.series.map(pt => {
      const x = padL + (pt.h / 24.0) * plotW;
      const norm = Math.max(-1.62, Math.min(1.62, pt.net / 100.0));
      const y = midY - norm * scaleY;
      return x.toFixed(1) + ',' + y.toFixed(1);
    }).join(' ');

    const basePts = summary.baselineSeries.map(pt => {
      const x = padL + (pt.h / 24.0) * plotW;
      const norm = Math.max(-1.62, Math.min(1.62, pt.net / 100.0));
      const y = midY - norm * scaleY;
      return x.toFixed(1) + ',' + y.toFixed(1);
    }).join(' ');

    const anyMit = Boolean(state.mitigations.distflow || state.mitigations.tdtr || state.mitigations.gtoBess || state.mitigations.spitsstrook);
    const curX = (padL + (state.hour / 24.0) * plotW).toFixed(1);
    const curNorm = Math.max(-1.62, Math.min(1.62, summary.cur.netFlow / 100.0));
    const curY = (midY - curNorm * scaleY).toFixed(1);
    const strokeCol = summary.cur.isCongested ? '#ef4444' : '#10b981';

    let gtvLineSvg = '';
    if (state.ghostGtv) {
      const gtvY = (midY - 1.05 * scaleY).toFixed(1);
      gtvLineSvg =
        '<line x1="' + padL + '" y1="' + gtvY + '" x2="' + (padL + plotW) + '" y2="' + gtvY + '" stroke="#f59e0b" stroke-dasharray="4,2" stroke-width="1.3" />' +
        '<text x="' + (padL + 3) + '" y="' + (parseFloat(gtvY) - 2.5).toFixed(1) + '" fill="#f59e0b" font-size="7.5" font-weight="700">105% GTV Lock</text>';
    }

    let socLineSvg = '';
    if (state.mitigations.gtoBess) {
      const socPts = summary.series.map(pt => {
        const x = padL + (pt.h / 24.0) * plotW;
        const y = 92 - (pt.socPct / 100.0) * 10.0;
        return x.toFixed(1) + ',' + y.toFixed(1);
      }).join(' ');
      socLineSvg = '<polyline fill="none" stroke="#38bdf8" stroke-width="1.2" opacity="0.85" points="' + socPts + '" />';
    }

    const ticksSvg = [0, 6, 12, 18, 24].map(hr => {
      const tx = (padL + (hr / 24.0) * plotW).toFixed(1);
      const anchor = hr === 0 ? 'start' : (hr === 24 ? 'end' : 'middle');
      return (
        '<line x1="' + tx + '" y1="' + topY + '" x2="' + tx + '" y2="' + botY + '" stroke="rgba(148,163,184,0.12)" stroke-width="1" />' +
        '<text x="' + tx + '" y="104" text-anchor="' + anchor + '" fill="var(--muted)" font-size="8" font-family="ui-monospace,monospace">' + String(hr).padStart(2, '0') + 'h</text>'
      );
    }).join('');

    const deltaBadge = document.getElementById('chart-delta-badge');
    if (deltaBadge) {
      if (anyMit && Math.abs(summary.peakReliefPp) >= 1.0) {
        deltaBadge.textContent =
          '\u0394 \u2212' + Math.max(0, summary.peakReliefPp).toFixed(0) + ' pp peak' +
          (state.mitigations.gtoBess ? (' \u2022 SoC ' + Math.round(summary.cur.bessSocPct) + '%') : '');
      } else if (state.ghostGtv) {
        deltaBadge.textContent = Math.round(summary.cur.physicalLoadingPct) + '% real vs 105% GTV';
      } else {
        deltaBadge.textContent = AUDITED_META.enexis_station_records + ' st \u2022 ' + AUDITED_META.enexis_2026_afname_deficit_mw + ' MW';
      }
    }

    svg.innerHTML =
      '<rect x="' + padL + '" y="' + capTopY + '" width="' + plotW + '" height="' + (parseFloat(capBotY) - parseFloat(capTopY)).toFixed(1) + '" fill="rgba(16,185,129,0.10)" rx="2" />' +
      ticksSvg +
      '<line x1="' + padL + '" y1="' + capTopY + '" x2="' + (padL + plotW) + '" y2="' + capTopY + '" stroke="#ef4444" stroke-dasharray="3,3" stroke-width="1" />' +
      '<line x1="' + padL + '" y1="' + midY + '" x2="' + (padL + plotW) + '" y2="' + midY + '" stroke="rgba(148,163,184,0.35)" stroke-width="1" />' +
      '<line x1="' + padL + '" y1="' + capBotY + '" x2="' + (padL + plotW) + '" y2="' + capBotY + '" stroke="#f59e0b" stroke-dasharray="3,3" stroke-width="1" />' +
      '<text x="2" y="' + (parseFloat(capTopY) + 3).toFixed(1) + '" fill="#ef4444" font-size="7.5" font-family="ui-monospace,monospace">+' + Math.round(summary.cur.firmCap) + '</text>' +
      '<text x="6" y="' + (midY + 3) + '" fill="var(--muted)" font-size="7.5" font-family="ui-monospace,monospace">0</text>' +
      '<text x="2" y="' + (parseFloat(capBotY) + 3).toFixed(1) + '" fill="#f59e0b" font-size="7.5" font-family="ui-monospace,monospace">\u2212' + Math.round(summary.cur.firmCap) + '</text>' +
      gtvLineSvg +
      (anyMit ? ('<polyline fill="none" stroke="rgba(148,163,184,0.62)" stroke-dasharray="3,2" stroke-width="1.35" points="' + basePts + '" />') : '') +
      socLineSvg +
      '<polyline fill="none" stroke="' + strokeCol + '" stroke-width="2.2" points="' + activePts + '" />' +
      '<line x1="' + curX + '" y1="' + topY + '" x2="' + curX + '" y2="' + botY + '" stroke="#3b82f6" stroke-width="1.35" />' +
      '<circle cx="' + curX + '" cy="' + curY + '" r="4.2" fill="' + strokeCol + '" stroke="#ffffff" stroke-width="1.3" />';
  }

  function formatClock(h) {
    const hrs = Math.floor(h) % 24;
    const mins = Math.round((h - Math.floor(h)) * 60) % 60;
    return String(hrs).padStart(2, '0') + ':' + String(mins).padStart(2, '0');
  }

  function syncUrlQuery3D() {
    if (bootHydrating || typeof window === 'undefined' || !window.history || typeof window.history.replaceState !== 'function') {
      return;
    }
    try {
      const params = new URLSearchParams(window.location.search || '');
      params.set('theme', state.theme);
      params.set('lang', state.lang);
      params.set('ch', state.chapterId);
      params.set('zone', state.selectedZoneId);
      if (state.activeZoneCat && state.activeZoneCat !== 'ALL') params.set('zcat', state.activeZoneCat);
      else params.delete('zcat');
      if (state.zoneQuery) params.set('zq', state.zoneQuery);
      else params.delete('zq');
      const qs = params.toString();
      const nextUrl = (window.location.pathname || 'grid_congestion_3d.html') + (qs ? '?' + qs : '') + (window.location.hash || '');
      window.history.replaceState(null, '', nextUrl);
    } catch (_) {}
  }

  function update3DCoordHud(zoneObj) {
    const el = document.getElementById('hud-3d-coords');
    if (!el || !zoneObj || !Array.isArray(zoneObj.pos)) return;
    const [px, py, pz] = zoneObj.pos;
    el.textContent =
      '3D (' + px.toFixed(1) + ', ' + py.toFixed(1) + ', ' + pz.toFixed(1) + ' m) \u2022 ' + zoneObj.badge;
  }

  function getFilteredZones() {
    const q = String(state.zoneQuery || '').trim().toLowerCase();
    return ZONES_DATA.filter(z => {
      const catOk = state.activeZoneCat === 'ALL' || z.cat === state.activeZoneCat;
      if (!catOk) return false;
      if (!q) return true;
      const hay = (
        z.id + ' ' + z.badge + ' ' + z.cat + ' ' +
        (z.name[state.lang] || z.name['en-nl']) + ' ' +
        (z.who[state.lang] || z.who['en-nl'])
      ).toLowerCase();
      return hay.includes(q);
    });
  }

  let prevHudChapterId = '';
  let prevHudZoneId = '';
  let prevQueueUnlocked = null;
  let prevLoadRatio = 0.92;

  function refreshAllHud(opts = {}) {
    const ui = UI_STRINGS_3D[state.lang] || UI_STRINGS_3D['en-nl'];
    const summary = computeDaySummary();
    const cur = summary.cur;

    document.querySelectorAll('[data-i18n]').forEach(el => {
      const k = el.getAttribute('data-i18n');
      if (k && Object.prototype.hasOwnProperty.call(ui, k)) el.textContent = ui[k];
    });
    document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
      const k = el.getAttribute('data-i18n-placeholder');
      if (k && Object.prototype.hasOwnProperty.call(ui, k)) el.setAttribute('placeholder', ui[k]);
    });

    syncDrawerClasses();
    syncTopbarOffset();

    ['nl', 'en', 'en-nl'].forEach(m => {
      const b = document.getElementById('lang-3d-' + m);
      if (b) {
        const act = m === state.lang;
        b.classList.toggle('active', act);
        b.setAttribute('aria-pressed', act ? 'true' : 'false');
        b.setAttribute('tabindex', act ? '0' : '-1');
      }
    });

    const chWrap = document.getElementById('chapters-container');
    if (chWrap) {
      chWrap.innerHTML = CHAPTERS_DATA.map(ch => {
        const isAct = ch.id === state.chapterId;
        return (
          '<button type="button" class="chapter-btn' + (isAct ? ' is-active' : '') + '" data-roving-item ' +
            'tabindex="' + (isAct ? '0' : '-1') + '" data-action="pick-chapter" data-chapter="' + ch.id + '">' +
            '<span class="ch-num">' + ch.num + '</span>' +
            '<span class="ch-title">' + (ch.title[state.lang] || ch.title['en-nl']) + '</span>' +
            '<span class="ch-tag">' + (ch.tag[state.lang] || ch.tag['en-nl']) + '</span>' +
          '</button>'
        );
      }).join('');
    }
    const activeCh = CHAPTERS_DATA.find(c => c.id === state.chapterId) || CHAPTERS_DATA[0];
    const chExp = document.getElementById('chapter-explain');
    const chapterChanged = prevHudChapterId !== '' && prevHudChapterId !== state.chapterId;
    prevHudChapterId = state.chapterId;
    if (chExp) {
      chExp.innerHTML = activeCh.explain[state.lang] || activeCh.explain['en-nl'];
      if (chapterChanged && !bootHydrating) animateContentSwap(chExp, 'ch-explain');
    }

    const sHour = document.getElementById('slider-hour');
    const sSolar = document.getElementById('slider-solar');
    const sDemand = document.getElementById('slider-demand');
    if (sHour) sHour.value = String(state.hour);
    if (sSolar) sSolar.value = String(state.solarPct);
    if (sDemand) sDemand.value = String(state.demandPct);

    const vHour = document.getElementById('val-hour');
    const vSolar = document.getElementById('val-solar');
    const vDemand = document.getElementById('val-demand');
    if (vHour) vHour.textContent = formatClock(state.hour);
    if (vSolar) vSolar.textContent = Math.round(state.solarPct) + '%';
    if (vDemand) vDemand.textContent = Math.round(state.demandPct) + '%';

    const playBtn = document.getElementById('btn-play-24h');
    if (playBtn) playBtn.textContent = state.playing24h ? ui.btnPause : ui.btnPlay;

    ['distflow', 'tdtr', 'gtoBess', 'spitsstrook'].forEach(k => {
      const btn = document.getElementById('mit-' + k);
      if (btn) {
        const on = Boolean(state.mitigations[k]);
        btn.classList.toggle('is-on', on);
        btn.setAttribute('aria-pressed', on ? 'true' : 'false');
        const chk = btn.querySelector('.mit-check');
        if (chk) chk.textContent = on ? '\u2713' : '';
      }
    });
    const ghostBtn = document.getElementById('mit-ghostGtv');
    if (ghostBtn) {
      ghostBtn.classList.toggle('is-on', Boolean(state.ghostGtv));
      ghostBtn.setAttribute('aria-pressed', state.ghostGtv ? 'true' : 'false');
      const gChk = ghostBtn.querySelector('.mit-check');
      if (gChk) gChk.textContent = state.ghostGtv ? '\u2713' : '';
    }

    // Live Telemetry KPIs (showing physical vs GTV contracted lock clearly when Spookcapaciteit is active!)
    const elLoad = document.getElementById('kpi-load-val');
    const elLoadSub = document.getElementById('kpi-load-sub');
    const elTemp = document.getElementById('kpi-temp-val');
    const elTempSub = document.getElementById('kpi-temp-sub');
    if (elLoad) {
      if (state.ghostGtv && cur.gtvContractedPct > cur.physicalLoadingPct + 2.0) {
        elLoad.dataset.numVal = String(cur.gtvContractedPct);
        elLoad.textContent = Math.round(cur.physicalLoadingPct) + '% (' + Math.round(cur.gtvContractedPct) + '% GTV)';
      } else if (opts.animateKpi && canAnimate()) {
        animateCounter(elLoad, cur.gtvContractedPct, v => Math.round(v) + '%');
      } else {
        elLoad.dataset.numVal = String(cur.gtvContractedPct);
        elLoad.textContent = cur.gtvContractedPct.toFixed(0) + '%';
      }
      elLoad.style.color = cur.isCongested ? 'var(--red-text)' : (cur.gtvContractedPct > 78 ? 'var(--amber-text)' : 'var(--emerald-text)');
    }
    const loadBar = document.getElementById('kpi-load-bar');
    if (loadBar) {
      const nextRatio = M.clamp(0.04, 1.0, cur.gtvContractedPct / 150.0);
      loadBar.style.background = cur.isCongested ? 'var(--red)' : (cur.gtvContractedPct > 78 ? 'var(--amber)' : 'var(--emerald)');
      if (opts.animateKpi && canAnimate() && !state.playing24h) {
        M.animate(loadBar, { scaleX: [prevLoadRatio, nextRatio] }, { ...SPRING_SNAPPY, scope: 'load-bar' });
      } else {
        loadBar.style.transform = 'scaleX(' + nextRatio.toFixed(4) + ')';
      }
      prevLoadRatio = nextRatio;
    }
    if (elLoadSub) {
      const dirTxt = cur.netFlow >= 0
        ? (state.lang === 'en' ? 'Demand \u2193' : 'Afname \u2193')
        : (state.lang === 'en' ? 'Feed-In \u2191' : 'Opwek \u2191');
      elLoadSub.textContent = dirTxt + ' \u2022 ' + cur.phase;
    }
    if (elTemp) {
      elTemp.textContent = cur.topOilC.toFixed(0) + '\u00b0C / ' + cur.lvVolt.toFixed(0) + 'V';
      elTemp.style.color = (cur.lvVolt > 253 || cur.lvVolt < 207 || cur.topOilC > 95) ? 'var(--red-text)' : 'var(--fg)';
    }
    if (elTempSub) {
      if (cur.lvVolt > 253.0) {
        elTempSub.textContent = ui.voltOver || '>253V PV Inverter Trip!';
      } else if (cur.lvVolt < 207.0) {
        elTempSub.textContent = ui.voltUnder || '<207V EN 50160 Voltage Sag!';
      } else {
        elTempSub.textContent = ui.voltNominal || 'EN 50160 Nominal (207\u2013253 V)';
      }
    }

    const qBanner = document.getElementById('queue-status-banner');
    const queueFlipped = prevQueueUnlocked !== null && prevQueueUnlocked !== summary.queueUnlocked;
    prevQueueUnlocked = summary.queueUnlocked;
    if (qBanner) {
      qBanner.classList.toggle('is-unlocked', summary.queueUnlocked);
      qBanner.textContent = summary.queueUnlocked ? ui.queueOpen : ui.queueLocked;
      if (queueFlipped && !bootHydrating && !state.playing24h) {
        M.animate(qBanner, { scale: [0.97, 1.02, 1] }, { duration: 0.28, type: 'tween', scope: 'queue-pop' });
      }
    }

    const cPillTxt = document.getElementById('cinema-pill-text');
    if (cPillTxt) {
      const dirSym = cur.netFlow >= 0 ? 'Afname \u2193' : 'Opwek \u2191';
      cPillTxt.textContent =
        formatClock(state.hour) + ' \u2022 ' + Math.round(cur.gtvContractedPct) + '% ' + dirSym +
        ' \u2022 ' + Math.round(cur.topOilC) + '\u00b0C / ' + Math.round(cur.lvVolt) + 'V \u2022 ' +
        (summary.queueUnlocked ? 'UNLOCKED \u2713' : 'LOCKED');
    }

    render24hMiniChart(summary);

    ['ALL', 'GRID', 'BIZ', 'CIVIC'].forEach(cat => {
      const cBtn = document.getElementById('zcat-' + cat);
      if (cBtn) {
        const isAct = cat === state.activeZoneCat;
        cBtn.classList.toggle('active', isAct);
        cBtn.setAttribute('tabindex', isAct ? '0' : '-1');
      }
    });
    syncFlipGlider('zone-cats', Boolean(opts.immediate));

    const visibleZones = getFilteredZones();
    const visibleSet = new Set(visibleZones.map(z => z.id));

    // Sync localized 2-line 3D Pins text & filter state
    ZONES_DATA.forEach(z => {
      const pEl = pinEls[z.id];
      if (!pEl) return;
      const lblEl = pEl.querySelector('.pin-lbl');
      const teleEl = pEl.querySelector('.pin-tele');
      if (lblEl) {
        lblEl.textContent = (z.shortName && (z.shortName[state.lang] || z.shortName['en-nl'])) || z.badge;
      }
      if (teleEl) {
        teleEl.textContent = formatZoneLiveMetric(z, summary);
      }
      pEl.classList.toggle('is-filtered-out', !visibleSet.has(z.id) && z.id !== state.selectedZoneId);
    });

    const countBadge = document.getElementById('actor-count-badge');
    if (countBadge) {
      countBadge.textContent = state.lang === 'nl'
        ? ('Toont ' + visibleZones.length + ' van ' + ZONES_DATA.length)
        : ('Showing ' + visibleZones.length + ' of ' + ZONES_DATA.length);
    }

    const actorGrid = document.getElementById('actor-chips-grid');
    const emptyWrap = document.getElementById('actor-empty-wrap');
    if (actorGrid) {
      if (visibleZones.length === 0) {
        actorGrid.innerHTML = '';
        if (emptyWrap) {
          const qLbl = state.zoneQuery ? ('"' + escapeHtml(state.zoneQuery) + '"') : state.activeZoneCat;
          emptyWrap.innerHTML =
            '<div class="empty-state-card" style="padding:10px;">' +
              '<div class="font-bold text-xs mb-1">' + (state.lang === 'nl' ? '0 zones voor ' : '0 zones match ') + qLbl + '</div>' +
              '<div class="text-xs text-muted mb-2">' + (state.lang === 'nl' ? 'Alle 9 3D-zones blijven zichtbaar in het model.' : 'All 9 3D zones remain active in the scene.') + '</div>' +
              '<button type="button" class="btn-chip active" style="padding:3px 9px; font-size:11px;" data-action="reset-active-filters">' +
                (state.lang === 'nl' ? 'Herstel Filters' : 'Reset All Filters') +
              '</button>' +
            '</div>';
          emptyWrap.classList.remove('hidden');
        }
      } else {
        if (emptyWrap) {
          emptyWrap.classList.add('hidden');
          emptyWrap.innerHTML = '';
        }
        const activeInVisible = visibleZones.some(z => z.id === state.selectedZoneId);
        actorGrid.innerHTML = visibleZones.map((z, idx) => {
          const act = z.id === state.selectedZoneId;
          const tabIdx = act || (!activeInVisible && idx === 0) ? '0' : '-1';
          const shortLbl = (z.shortName && (z.shortName[state.lang] || z.shortName['en-nl'])) ||
                           ((z.name[state.lang] || z.name['en-nl']).split(' ')[0] + ' \u2022 ' + z.badge.split(' ')[0]);
          return (
            '<button type="button" class="actor-chip' + (act ? ' is-active' : '') + '" data-roving-item ' +
              'tabindex="' + tabIdx + '" data-action="select-zone" data-zone="' + z.id + '" title="' + escapeHtml((z.name[state.lang] || z.name['en-nl']) + ' (' + z.badge + ')') + '">' +
              escapeHtml(shortLbl) +
            '</button>'
          );
        }).join('');
      }
    }

    const selZone = ZONES_DATA.find(z => z.id === state.selectedZoneId) || ZONES_DATA[0];
    const zoneChanged = prevHudZoneId !== '' && prevHudZoneId !== selZone.id;
    prevHudZoneId = selZone.id;
    update3DCoordHud(selZone);
    const dossier = document.getElementById('actor-dossier-card');
    if (dossier && selZone) {
      dossier.innerHTML =
        '<div style="display:flex; align-items:center; justify-content:space-between; gap:6px; margin-bottom:5px; padding-bottom:4px; border-bottom:1px solid var(--border);">' +
          '<strong style="font-size:12.6px;">' + (selZone.name[state.lang] || selZone.name['en-nl']) + '</strong>' +
          '<span class="flex items-center gap-1">' +
            '<span class="ch-tag">' + selZone.badge + '</span>' +
            '<button type="button" class="copy-chip" data-copy-kind="zone" data-copy-key="' + selZone.id + '" title="Click: Summary \u2022 Shift+Click: Markdown \u2022 Alt+Click: JSON">' + escapeHtml(ui.btnCopy || 'Copy') + '</button>' +
          '</span>' +
        '</div>' +
        '<div style="font-size:11px; color:var(--blue-text); font-weight:650; margin-bottom:5px;">' + (selZone.who[state.lang] || selZone.who['en-nl']) + '</div>' +
        '<div style="color:var(--fg-soft); margin-bottom:5px;"><strong style="color:var(--fg);">' + ui.whoHowLbl + '</strong> ' + (selZone.how[state.lang] || selZone.how['en-nl']) + '</div>' +
        '<div style="color:var(--emerald-text); font-size:11.3px;"><strong>' + ui.whoFixLbl + '</strong> ' + (selZone.fix[state.lang] || selZone.fix['en-nl']) + '</div>';
      if (zoneChanged && !bootHydrating) {
        animateContentSwap(dossier, 'actor-dossier');
        M.animate('#hud-3d-coords', { scale: [0.95, 1.04, 1] }, { duration: 0.24, type: 'tween', scope: 'coord-pop' });
      }
    }

    if (delightCtrl && !state.playing24h) {
      const ringCol = cur.isCongested ? '#ef4444' : (summary.queueUnlocked ? '#10b981' : '#f59e0b');
      const zTitle = selZone ? (selZone.name[state.lang] || selZone.name['en-nl']) : '3D Twin';
      delightCtrl.syncFaviconAndTitle(ringCol, Math.round(cur.gtvContractedPct) + '% Load \u2022 ' + zTitle + ' \u2014 3D Grid Congestion Twin');
    }
    if (!state.playing24h) syncUrlQuery3D();
  }

  function applyChapter(chapterId, silent = false) {
    const ch = CHAPTERS_DATA.find(c => c.id === chapterId);
    if (!ch) return;
    state.chapterId = ch.id;
    state.hour = ch.hour;
    state.solarPct = ch.solar;
    state.demandPct = ch.demand;
    state.ghostGtv = Boolean(ch.ghostGtv);
    state.mitigations = { ...ch.mitigations };
    setCameraGoal(ch.cam);
    refreshAllHud({ animateKpi: !silent });
  }

  function syncThemeRadioCards3D(themeId) {
    document.querySelectorAll('[data-theme-option]').forEach(card => {
      const isSel = card.getAttribute('data-theme-option') === themeId;
      card.setAttribute('aria-checked', isSel ? 'true' : 'false');
      card.setAttribute('tabindex', isSel ? '0' : '-1');
    });
  }

  function applyStudioTheme(themeId, silent = false) {
    const found = STUDIO_THEMES.find(t => t.id === themeId) || STUDIO_THEMES[2];
    state.theme = found.id;
    const isLight = found.mode === 'light';
    document.documentElement.setAttribute('data-studio-theme', state.theme);
    document.documentElement.setAttribute('data-studio-mode', isLight ? 'light' : 'dark');
    if (isLight) document.documentElement.setAttribute('data-theme', 'light');
    else document.documentElement.removeAttribute('data-theme');
    syncColorSchemeMeta(found.mode);
    const thBtn = document.getElementById('btn-3d-theme');
    if (thBtn) thBtn.textContent = found.label;
    syncThemeRadioCards3D(found.id);
    try { localStorage.setItem('enexis_studio_theme', state.theme); } catch (_) {}
    if (!silent && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
      window.__enexisSyncPrefs(state.theme, state.lang);
    }
    syncUrlQuery3D();
    if (!silent && !bootHydrating) {
      showRichToast({
        title: '3D Lighting Theme: ' + found.label,
        detail: isLight ? 'Daylight polder atmosphere & high-contrast ink active' : 'Control-room night atmosphere active',
        swatchColor: found.swatch,
        badge: 'THEME'
      });
    }
    return state.theme;
  }

  function cycleStudioTheme() {
    const idx = STUDIO_THEMES.findIndex(t => t.id === state.theme);
    return applyStudioTheme(STUDIO_THEMES[(idx + 1) % STUDIO_THEMES.length].id, false);
  }

  function applyLanguage(langMode, silent = false) {
    state.lang = LANG_MODES.includes(langMode) ? langMode : 'en-nl';
    document.documentElement.setAttribute('lang', state.lang === 'nl' ? 'nl' : 'en');
    document.documentElement.setAttribute('data-lang-mode', state.lang);
    try { localStorage.setItem('enexis_lang_mode', state.lang); } catch (_) {}
    if (!silent && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
      window.__enexisSyncPrefs(state.theme, state.lang);
    }
    const dBtn = document.getElementById('diag-3d-switch');
    if (dBtn && delightCtrl) {
      const m = delightCtrl.getDiagnosticMode();
      dBtn.textContent = state.lang === 'nl'
        ? (m === 'off' ? 'Inspectie: Uit' : (m === 'luminance' ? 'Inspectie: Contrast' : 'Inspectie: Raster'))
        : (m === 'off' ? 'Inspect: Off' : (m === 'luminance' ? 'Inspect: Contrast' : 'Inspect: Grid'));
    }
    refreshAllHud({ immediate: true });
    if (!silent && !bootHydrating) {
      showRichToast({
        title: 'Language: ' + state.lang.toUpperCase(),
        detail: state.lang === 'nl' ? 'Volledig Nederlands 3D-verhaal' : (state.lang === 'en' ? 'International English 3D story' : 'Bilingual EN+NL nomenclature'),
        swatchColor: '#3b82f6',
        badge: 'LANG'
      });
    }
    return state.lang;
  }

  function cycleLanguage3D() {
    const order = ['en-nl', 'nl', 'en'];
    return applyLanguage(order[(order.indexOf(state.lang) + 1) % order.length], false);
  }

  function select3DZone(zid, opts = {}) {
    const z = ZONES_DATA.find(item => item.id === zid);
    if (!z) return null;
    state.selectedZoneId = z.id;
    setCameraGoal(z.cam);
    refreshAllHud({ animateKpi: false });
    if (!opts.silent && !bootHydrating) {
      const dossier = document.getElementById('actor-dossier-card');
      if (dossier) {
        dossier.classList.remove('card-discovery-pulse');
        dossier.classList.add('card-discovery-pulse');
        TimerRegistry.setTimer(() => dossier.classList.remove('card-discovery-pulse'), 900, 'pulse');
      }
    }
    return z;
  }

  function resetZoneFilters(silent = false) {
    state.activeZoneCat = 'ALL';
    state.zoneQuery = '';
    const zInp = document.getElementById('actor-filter-search');
    if (zInp) zInp.value = '';
    const gInp = document.getElementById('global-quick-search');
    if (gInp) gInp.value = '';
    closeOmniboxPopover();
    refreshAllHud({ immediate: silent });
    if (!silent) {
      showRichToast({
        title: state.lang === 'nl' ? 'Filters Hersteld' : 'Zone Filters Reset',
        detail: 'Showing all 9 3D grid zones & affected actors',
        swatchColor: '#10b981',
        badge: 'RESET'
      });
    }
  }

  function runSurprise3D(scope = 'zones') {
    if (scope === 'chapters') {
      const idx = chapterBag.next();
      const ch = CHAPTERS_DATA[idx];
      if (!ch) return null;
      applyChapter(ch.id, false);
      return { scope: 'chapters', chapter: ch, visitedInCycle: chapterBag.visitedInCurrentCycle(), cycle: chapterBag.cycle };
    }
    if (state.activeZoneCat !== 'ALL' || state.zoneQuery) resetZoneFilters(true);
    const idx = zoneBag.next();
    const z = ZONES_DATA[idx];
    if (!z) return null;
    select3DZone(z.id, { silent: false });
    const sBtn = document.getElementById('surprise-me-btn');
    if (sBtn) triggerConfirmPop(sBtn);
    showRichToast({
      title: 'Surprise 3D Zone (' + zoneBag.visitedInCurrentCycle() + '/9): ' + (z.name[state.lang] || z.name['en-nl']),
      detail: z.badge + ' \u2022 ' + (z.who[state.lang] || z.who['en-nl']),
      swatchColor: '#3b82f6',
      badge: '3D TOUR'
    });
    return { scope: 'zones', zone: z, visitedInCycle: zoneBag.visitedInCurrentCycle(), cycle: zoneBag.cycle };
  }

  function build3DPowerCopy(kind, key, e) {
    const isAlt = Boolean(e && e.altKey);
    const isShift = Boolean(e && e.shiftKey);
    const summary = computeDaySummary();
    const cur = summary.cur;

    if (kind === 'telemetry') {
      const rec = {
        chapter: state.chapterId,
        clock: formatClock(state.hour),
        loading_pct: Number(cur.gtvContractedPct.toFixed(1)),
        physical_loading_pct: Number(cur.physicalLoadingPct.toFixed(1)),
        phase: cur.phase,
        top_oil_c: Number(cur.topOilC.toFixed(1)),
        hot_spot_c: Number(cur.hotSpotC.toFixed(1)),
        lv_volt_v: Number(cur.lvVolt.toFixed(1)),
        bess_soc_pct: Number(cur.bessSocPct.toFixed(1)),
        queue_unlocked: summary.queueUnlocked,
        ghost_gtv: state.ghostGtv,
        mitigations: { ...state.mitigations }
      };
      if (isAlt) return { fmt: 'JSON Record', title: 'Live Substation Telemetry', swatch: '#8b5cf6', text: JSON.stringify(rec, null, 2) };
      if (isShift) {
        return {
          fmt: 'Markdown Row',
          title: 'Live Substation Telemetry',
          swatch: '#3b82f6',
          text: '| **' + rec.clock + '** | ' + rec.loading_pct + '% | ' + rec.phase + ' | ' + rec.top_oil_c + '\u00b0C / ' + rec.lv_volt_v + 'V | ' + (rec.queue_unlocked ? 'UNLOCKED' : 'LOCKED') + ' |'
        };
      }
      return {
        fmt: 'Summary',
        title: 'Substation Telemetry',
        swatch: '#10b981',
        text: '3D Substation (' + rec.clock + '): ' + rec.loading_pct + '% (' + rec.phase + '), ' + rec.top_oil_c + '\u00b0C / ' + rec.lv_volt_v + 'V, Queue ' + (rec.queue_unlocked ? 'UNLOCKED' : 'LOCKED')
      };
    }

    if (kind === 'zone') {
      const z = ZONES_DATA.find(item => item.id === key) || ZONES_DATA.find(item => item.id === state.selectedZoneId) || ZONES_DATA[0];
      const title = z.name[state.lang] || z.name['en-nl'];
      const who = z.who[state.lang] || z.who['en-nl'];
      const fix = z.fix[state.lang] || z.fix['en-nl'];
      if (isAlt) {
        return {
          fmt: 'JSON Record',
          title,
          swatch: '#8b5cf6',
          text: JSON.stringify({ id: z.id, category: z.cat, badge: z.badge, pos_3d_m: z.pos, name: title, who, fix }, null, 2)
        };
      }
      if (isShift) {
        return {
          fmt: 'Markdown Row',
          title,
          swatch: '#3b82f6',
          text: '| **' + title + '** | `' + z.badge + '` | ' + who + ' | ' + fix + ' |'
        };
      }
      return {
        fmt: 'Summary',
        title,
        swatch: '#10b981',
        text: title + ' (' + z.badge + '): ' + who + ' \u2014 Fix: ' + fix
      };
    }
    return null;
  }

  function generate3DExportPayload(fmt = 'json', scope = 'active') {
    const f = String(fmt || 'json').toLowerCase();
    const isAll = scope === 'all';
    const summary = computeDaySummary();
    const zonesList = isAll ? ZONES_DATA : getFilteredZones();
    const zoneRows = zonesList.map(z => ({
      id: z.id,
      category: z.cat,
      badge: z.badge,
      pos_x_m: z.pos[0],
      pos_y_m: z.pos[1],
      pos_z_m: z.pos[2],
      name: z.name[state.lang] || z.name['en-nl'],
      affected_actors: z.who[state.lang] || z.who['en-nl'],
      verified_solution: z.fix[state.lang] || z.fix['en-nl']
    }));
    const curveRows = summary.series.map((pt, idx) => ({
      hour: pt.h.toFixed(1),
      clock: formatClock(pt.h),
      net_flow_mw: Number(pt.net.toFixed(2)),
      baseline_net_mw: Number(summary.baselineSeries[idx].net.toFixed(2)),
      firm_cap_mw: Number(pt.cap.toFixed(1)),
      loading_pct: Number(pt.loadPct.toFixed(2)),
      bess_soc_pct: Number(pt.socPct.toFixed(1))
    }));

    if (f === 'csv') {
      const csvText = rowsToCSV(isAll ? curveRows : (zoneRows.length > 0 ? zoneRows : curveRows));
      return { filename: 'nl_3d_congestion_' + scope + '.csv', mime: 'text/csv;charset=utf-8', content: csvText };
    }

    if (f === 'md') {
      const mdLines = [
        '# 3D Dutch Grid Congestion Digital Twin Briefing (' + scope.toUpperCase() + ')',
        '',
        '- **Active Story Chapter:** `' + state.chapterId + '` (' + formatClock(state.hour) + ', Solar ' + Math.round(state.solarPct) + '%, Demand ' + Math.round(state.demandPct) + '%)',
        '- **HS/MS Transformer Loading:** ' + summary.cur.gtvContractedPct.toFixed(1) + '% (Physical: ' + summary.cur.physicalLoadingPct.toFixed(1) + '% \u2022 ' + summary.cur.phase + ')',
        '- **IEC 60076-7 Top-Oil / Hot-Spot / LV Voltage:** ' + summary.cur.topOilC.toFixed(1) + ' \u00b0C / ' + summary.cur.hotSpotC.toFixed(1) + ' \u00b0C / ' + summary.cur.lvVolt.toFixed(1) + ' V',
        '- **Waiting Queue Status:** ' + (summary.queueUnlocked ? 'UNLOCKED (Live in 3D)' : 'LOCKED (11,128 GV + >85k Homes)'),
        '- **Active Mitigations:** ' + (Object.entries(state.mitigations).filter(([, v]) => v).map(([k]) => k).join(', ') || 'None'),
        '',
        '## 3D Grid Zones & Affected Stakeholders (' + zoneRows.length + ')',
        '',
        '| Zone | Tier / Badge | Affected Stakeholders | Verified Mitigation |',
        '| :--- | :---: | :--- | :--- |',
        ...zoneRows.map(r => '| **' + r.name + '** | `' + r.badge + '` | ' + r.affected_actors + ' | ' + r.verified_solution + ' |')
      ];
      return { filename: 'nl_3d_congestion_' + scope + '.md', mime: 'text/markdown;charset=utf-8', content: mdLines.join('\n') };
    }

    if (f === 'css') {
      const th = STUDIO_THEMES.find(t => t.id === state.theme) || STUDIO_THEMES[2];
      const cssTokens = [
        '/* 3D Grid Congestion Digital Twin — Active Studio & Telemetry Tokens (' + th.id + ') */',
        ':root[data-studio-theme="' + th.id + '"] {',
        '  --studio-theme-id: "' + th.id + '";',
        '  --studio-mode: "' + th.mode + '";',
        '  --studio-surface: ' + th.bg + ';',
        '  --studio-accent: ' + th.swatch + ';',
        '  --substation-loading-pct: ' + summary.cur.gtvContractedPct.toFixed(1) + '%;',
        '  --substation-top-oil-c: ' + summary.cur.topOilC.toFixed(1) + 'deg;',
        '}',
        '/* W3C Design Tokens JSON: ' + JSON.stringify({
          theme: { $value: th.id, $type: 'string' },
          accent: { $value: th.swatch, $type: 'color' },
          loadingPct: { $value: Number(summary.cur.gtvContractedPct.toFixed(1)), $type: 'number' }
        }) + ' */'
      ].join('\n');
      return { filename: 'nl_3d_tokens_' + th.id + '.css', mime: 'text/css;charset=utf-8', content: cssTokens };
    }

    if (f === 'svg') {
      const chartSvg = document.getElementById('diurnal-svg');
      const rawSvg = chartSvg ? chartSvg.outerHTML : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 336 108"></svg>';
      const xmlSvg = rawSvg.includes('xmlns=') ? rawSvg : rawSvg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
      return {
        filename: 'nl_3d_diurnal_load_envelope.svg',
        mime: 'image/svg+xml;charset=utf-8',
        content: '<?xml version="1.0" encoding="UTF-8"?>\n' + xmlSvg
      };
    }

    if (f === 'html') {
      const zHtml = zoneRows.map(r =>
        '<tr><td><strong>' + escapeHtml(r.name) + '</strong></td><td>' + escapeHtml(r.badge) + '</td><td>' + escapeHtml(r.affected_actors) + '</td><td>' + escapeHtml(r.verified_solution) + '</td></tr>'
      ).join('');
      const docHtml = [
        '<!DOCTYPE html>',
        '<html lang="en"><head><meta charset="UTF-8"><title>3D Dutch Grid Congestion Snapshot</title>',
        '<style>body{font-family:system-ui,sans-serif;max-width:920px;margin:32px auto;padding:0 20px;color:#0f172a;line-height:1.55}table{width:100%;border-collapse:collapse;margin-top:16px}th,td{border:1px solid #cbd5e1;padding:8px 10px;text-align:left;font-size:13px}th{background:#f1f5f9}</style>',
        '</head><body>',
        '<h1>3D Dutch Grid Congestion Digital Twin Report (' + escapeHtml(scope.toUpperCase()) + ')</h1>',
        '<p><strong>Peak Loading:</strong> ' + summary.cur.gtvContractedPct.toFixed(1) + '% (' + escapeHtml(summary.cur.phase) + ') &bull; <strong>Queue:</strong> ' + (summary.queueUnlocked ? 'UNLOCKED' : 'LOCKED') + '</p>',
        '<table><thead><tr><th>3D Zone</th><th>Tier</th><th>Who It Affects</th><th>Verified Solution</th></tr></thead><tbody>' + zHtml + '</tbody></table>',
        '</body></html>'
      ].join('\n');
      return { filename: 'nl_3d_congestion_report_' + scope + '.html', mime: 'text/html;charset=utf-8', content: docHtml };
    }

    const jsonObj = {
      suite: 'Netherlands & Enexis Grid Congestion Research Suite v2.2',
      page: 'grid_congestion_3d.html',
      scope,
      studio_theme: state.theme,
      lang_mode: state.lang,
      scenario: {
        chapterId: state.chapterId,
        selectedZoneId: state.selectedZoneId,
        hour: state.hour,
        solarPct: state.solarPct,
        demandPct: state.demandPct,
        ghostGtv: state.ghostGtv,
        mitigations: { ...state.mitigations }
      },
      live_telemetry: {
        loading_pct: Number(summary.cur.gtvContractedPct.toFixed(1)),
        physical_loading_pct: Number(summary.cur.physicalLoadingPct.toFixed(1)),
        max_24h_loading_pct: Number(summary.maxLoad.toFixed(1)),
        peak_relief_pp: Number(summary.peakReliefPp.toFixed(1)),
        phase: summary.cur.phase,
        top_oil_c: Number(summary.cur.topOilC.toFixed(1)),
        hot_spot_c: Number(summary.cur.hotSpotC.toFixed(1)),
        lv_volt_v: Number(summary.cur.lvVolt.toFixed(1)),
        bess_soc_pct: Number(summary.cur.bessSocPct.toFixed(1)),
        queue_unlocked: summary.queueUnlocked
      },
      audited_national_context: AUDITED_META,
      zones: zoneRows,
      diurnal_series: isAll ? curveRows : curveRows.filter((_, idx) => idx % 2 === 0)
    };
    return {
      filename: 'nl_3d_congestion_' + scope + '.json',
      mime: 'application/json;charset=utf-8',
      content: JSON.stringify(jsonObj, null, 2)
    };
  }

  function apply3DImportedScenario(filename, rawText) {
    const prev = {
      theme: state.theme,
      lang: state.lang,
      chapterId: state.chapterId,
      selectedZoneId: state.selectedZoneId,
      hour: state.hour,
      solarPct: state.solarPct,
      demandPct: state.demandPct,
      ghostGtv: state.ghostGtv,
      mitigations: { ...state.mitigations },
      activeZoneCat: state.activeZoneCat,
      zoneQuery: state.zoneQuery
    };
    const restorePrev = () => {
      applyStudioTheme(prev.theme, true);
      applyLanguage(prev.lang, true);
      state.chapterId = prev.chapterId;
      state.selectedZoneId = prev.selectedZoneId;
      state.hour = prev.hour;
      state.solarPct = prev.solarPct;
      state.demandPct = prev.demandPct;
      state.ghostGtv = prev.ghostGtv;
      state.mitigations = { ...prev.mitigations };
      state.activeZoneCat = prev.activeZoneCat;
      state.zoneQuery = prev.zoneQuery;
      const zInp = document.getElementById('actor-filter-search');
      if (zInp) zInp.value = state.zoneQuery;
      refreshAllHud({ immediate: true });
      if (delightCtrl) delightCtrl.clearWorkspaceDirty();
    };

    if (/\.csv$/i.test(filename)) {
      const lines = rawText.split(/\r?\n/).map(l => l.trim()).filter(Boolean);
      if (lines.length < 2) return { ok: false, error: 'CSV must include header and at least 1 row' };
      const firstCell = lines[1].split(',')[0].replace(/^"|"$/g, '').trim();
      const matchZ = ZONES_DATA.find(z => z.id === firstCell);
      if (matchZ) {
        select3DZone(matchZ.id, { silent: true });
        return { ok: true, detail: 'Focused 3D zone ' + matchZ.id + ' from CSV', undoAction: restorePrev };
      }
      state.zoneQuery = firstCell;
      const zInp = document.getElementById('actor-filter-search');
      if (zInp) zInp.value = state.zoneQuery;
      refreshAllHud();
      return { ok: true, detail: 'Filtered 3D zones by "' + firstCell + '"', undoAction: restorePrev };
    }

    const parsed = JSON.parse(rawText);
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
      return { ok: false, error: '3D scenario JSON root must be an object' };
    }
    if (parsed.studio_theme || parsed.theme) applyStudioTheme(parsed.studio_theme || parsed.theme, true);
    if (parsed.lang_mode || parsed.lang) applyLanguage(parsed.lang_mode || parsed.lang, true);
    const sc = parsed.scenario && typeof parsed.scenario === 'object' ? parsed.scenario : parsed;
    if (sc.chapterId && CHAPTERS_DATA.some(c => c.id === sc.chapterId)) {
      applyChapter(sc.chapterId, true);
    }
    if (typeof sc.hour === 'number') state.hour = M.clamp(0, 24, sc.hour);
    if (typeof sc.solarPct === 'number') state.solarPct = M.clamp(0, 150, sc.solarPct);
    if (typeof sc.demandPct === 'number') state.demandPct = M.clamp(30, 160, sc.demandPct);
    if (typeof sc.ghostGtv === 'boolean') state.ghostGtv = sc.ghostGtv;
    if (sc.mitigations && typeof sc.mitigations === 'object') {
      ['distflow', 'tdtr', 'gtoBess', 'spitsstrook'].forEach(k => {
        if (typeof sc.mitigations[k] === 'boolean') state.mitigations[k] = sc.mitigations[k];
      });
    }
    if (sc.selectedZoneId && ZONES_DATA.some(z => z.id === sc.selectedZoneId)) {
      select3DZone(sc.selectedZoneId, { silent: true });
    }
    refreshAllHud({ animateKpi: true });
    return {
      ok: true,
      detail: 'Applied 3D scenario (' + formatClock(state.hour) + ', ' + state.selectedZoneId + ')',
      undoAction: restorePrev
    };
  }

  function search3DOmnibox(q) {
    const results = [];
    CHAPTERS_DATA.forEach(ch => {
      const t = ch.title[state.lang] || ch.title['en-nl'];
      const tg = ch.tag[state.lang] || ch.tag['en-nl'];
      if (t.toLowerCase().includes(q) || tg.toLowerCase().includes(q) || ch.id.includes(q)) {
        results.push({ kind: 'chapter', key: ch.id, badge: 'CH ' + ch.num, badgeClass: 'badge-blue', title: t, meta: tg });
      }
    });
    ZONES_DATA.forEach(z => {
      const nm = z.name[state.lang] || z.name['en-nl'];
      const wh = z.who[state.lang] || z.who['en-nl'];
      if (nm.toLowerCase().includes(q) || wh.toLowerCase().includes(q) || z.badge.toLowerCase().includes(q) || z.id.includes(q)) {
        results.push({ kind: 'zone', key: z.id, badge: z.cat, badgeClass: 'badge-amber', title: nm, meta: z.badge });
      }
    });
    const mitDefs = [
      { key: 'distflow', title: 'AC DistFlow Netopening Shift', meta: '-18 pp feeder balance' },
      { key: 'tdtr', title: 'TDTR / Blokstroom + Netbewust EV', meta: '-17 pp night valley shift' },
      { key: 'gtoBess', title: 'GTO Energy Hub + 48 MWh BESS', meta: '-15 pp energy-balanced peak shave' },
      { key: 'spitsstrook', title: 'Spitsstrook N-1 + CBC Peak Cap', meta: '+15% dynamic N-1 headroom' },
      { key: 'ghostGtv', title: 'Contracted GTV Lock (Spookcapaciteit)', meta: '105% booked GTV reservation cage' }
    ];
    mitDefs.forEach(m => {
      if (m.title.toLowerCase().includes(q) || m.key.toLowerCase().includes(q)) {
        results.push({ kind: 'mit', key: m.key, badge: 'LEVER', badgeClass: 'badge-emerald', title: m.title, meta: m.meta });
      }
    });
    return results;
  }

  function on3DOmniboxJump(kind, key) {
    if (kind === 'chapter') {
      applyChapter(key, false);
    } else if (kind === 'zone') {
      if (state.activeZoneCat !== 'ALL' || state.zoneQuery) resetZoneFilters(true);
      select3DZone(key, { silent: false });
    } else if (kind === 'mit') {
      if (key === 'ghostGtv') {
        state.ghostGtv = !state.ghostGtv;
      } else if (Object.prototype.hasOwnProperty.call(state.mitigations, key)) {
        state.mitigations[key] = !state.mitigations[key];
      }
      if (delightCtrl) delightCtrl.markWorkspaceDirty('Toggled lever ' + key);
      refreshAllHud({ animateKpi: true });
    }
  }

  // Instantiate Shared Standalone Delight Controller for 3D Twin
  delightCtrl = createStandaloneDelightController({
    appName: '3D Dutch Grid Congestion Digital Twin (v2.2)',
    themeBtnId: 'btn-3d-theme',
    diagBtnId: 'diag-3d-switch',
    customScrollRibbon: true,
    getTheme: () => state.theme,
    setTheme: (id) => applyStudioTheme(id, false),
    cycleTheme: cycleStudioTheme,
    getLang: () => state.lang,
    setLang: (m) => applyLanguage(m, false),
    cycleLang: cycleLanguage3D,
    formatDiagLabel: (mode) => state.lang === 'nl'
      ? (mode === 'off' ? 'Inspectie: Uit' : (mode === 'luminance' ? 'Inspectie: Contrast' : 'Inspectie: Raster'))
      : (mode === 'off' ? 'Inspect: Off' : (mode === 'luminance' ? 'Inspect: Contrast' : 'Inspect: Grid')),
    getDatasetCounts: () => ({
      chapters: CHAPTERS_DATA.length,
      zones: ZONES_DATA.length,
      visible_zones: getFilteredZones().length,
      power_links: POWER_LINKS.length
    }),
    hasTransientFilters: () => state.activeZoneCat !== 'ALL' || Boolean(state.zoneQuery) || Boolean(state.cinemaMode),
    onResetFilters: (silent) => {
      state.cinemaMode = false;
      state.leftCollapsed = false;
      state.rightCollapsed = false;
      resetZoneFilters(silent);
    },
    onRecoverExtra() {
      state.cinemaMode = false;
      state.leftCollapsed = false;
      state.rightCollapsed = false;
      applyChapter('ch3', true);
      if ((gl || ctx2d) && typeof window.requestAnimationFrame === 'function') {
        TimerRegistry.requestFrame(renderFrame, 'webgl-loop');
      }
    },
    onSurpriseMe: () => runSurprise3D('zones'),
    buildPowerCopy: build3DPowerCopy,
    generateExportPayload: generate3DExportPayload,
    applyImportedScenario: apply3DImportedScenario,
    searchOmnibox: search3DOmnibox,
    onOmniboxJump: on3DOmniboxJump,
    onRovingActivate(nextEl) {
      if (!nextEl || !nextEl.getAttribute) return;
      const chId = nextEl.getAttribute('data-chapter');
      const zId = nextEl.getAttribute('data-zone');
      if (chId) applyChapter(chId, false);
      else if (zId) select3DZone(zId, { silent: true });
    },
    onCustomAction(act, btn) {
      if (act === 'pick-chapter') {
        applyChapter(btn.getAttribute('data-chapter'), false);
      } else if (act === 'select-zone') {
        select3DZone(btn.getAttribute('data-zone'), { silent: false });
      } else if (act === 'set-zone-cat') {
        state.activeZoneCat = btn.getAttribute('data-cat') || 'ALL';
        refreshAllHud();
      } else if (act === 'toggle-mit') {
        const k = btn.getAttribute('data-mit');
        if (k && Object.prototype.hasOwnProperty.call(state.mitigations, k)) {
          state.mitigations[k] = !state.mitigations[k];
          triggerConfirmPop(btn);
          delightCtrl.markWorkspaceDirty('Mitigation lever ' + k);
          refreshAllHud({ animateKpi: true });
        }
      } else if (act === 'toggle-ghost-gtv') {
        state.ghostGtv = !state.ghostGtv;
        triggerConfirmPop(btn);
        delightCtrl.markWorkspaceDirty('Ghost GTV reservation cage');
        refreshAllHud({ animateKpi: true });
      } else if (act === 'toggle-cinema') {
        state.cinemaMode = !state.cinemaMode;
        if (state.cinemaMode) {
          state.leftCollapsed = false;
          state.rightCollapsed = false;
        }
        refreshAllHud();
      } else if (act === 'toggle-left-drawer') {
        if (state.cinemaMode) {
          state.cinemaMode = false;
          state.leftCollapsed = false;
          state.rightCollapsed = true;
        } else {
          state.leftCollapsed = !state.leftCollapsed;
        }
        refreshAllHud();
      } else if (act === 'toggle-right-drawer') {
        if (state.cinemaMode) {
          state.cinemaMode = false;
          state.rightCollapsed = false;
          state.leftCollapsed = true;
        } else {
          state.rightCollapsed = !state.rightCollapsed;
        }
        refreshAllHud();
      } else if (act === 'toggle-play-24h') {
        state.playing24h = !state.playing24h;
        refreshAllHud();
      } else if (act === 'toggle-orbit') {
        state.autoOrbit = !state.autoOrbit;
        btn.classList.toggle('active', state.autoOrbit);
      } else if (act === 'reset-cam') {
        resetActiveCamera();
      } else if (act === 'set-lang-3d') {
        applyLanguage(btn.getAttribute('data-lang'), false);
      }
    },
    onCustomShortcut(key, e) {
      if (key >= '1' && key <= '5') {
        e.preventDefault();
        applyChapter('ch' + key, false);
      } else if (key === ' ') {
        e.preventDefault();
        state.playing24h = !state.playing24h;
        refreshAllHud();
      } else if (key === 'h' || key === 'H') {
        e.preventDefault();
        state.cinemaMode = !state.cinemaMode;
        refreshAllHud();
      } else if (key === 'z' || key === 'Z') {
        e.preventDefault();
        resetActiveCamera();
      } else if (key === 'o' || key === 'O') {
        e.preventDefault();
        state.autoOrbit = !state.autoOrbit;
        const ob = document.getElementById('btn-auto-orbit');
        if (ob) ob.classList.toggle('active', state.autoOrbit);
      }
    }
  });

  delightCtrl.bindSharedInteractions();

  // Hydrate initial URL query, window.name & localStorage preferences (D-18, D-31)
  build3DPins();
  try {
    const params = new URLSearchParams(window.location.search || '');
    const sharedPrefs = (typeof window !== 'undefined' && typeof window.__enexisReadPrefs === 'function')
      ? window.__enexisReadPrefs('control-dark', 'en-nl')
      : null;
    const savedLg = params.get('lang') || (sharedPrefs && sharedPrefs.lang) || localStorage.getItem('enexis_lang_mode');
    if (savedLg && LANG_MODES.includes(savedLg)) state.lang = savedLg;
    const savedTh = params.get('theme') || (sharedPrefs && sharedPrefs.theme) || localStorage.getItem('enexis_studio_theme') || 'control-dark';
    applyStudioTheme(savedTh, true);
    applyLanguage(state.lang, true);
    if (sharedPrefs && (sharedPrefs.hasExplicitTheme || sharedPrefs.hasExplicitLang) && typeof window.__enexisSyncPrefs === 'function') {
      window.__enexisSyncPrefs(state.theme, state.lang);
    }
    const qCh = params.get('ch');
    applyChapter(qCh && CHAPTERS_DATA.some(c => c.id === qCh) ? qCh : 'ch3', true);
    const qZone = params.get('zone');
    if (qZone && ZONES_DATA.some(z => z.id === qZone)) select3DZone(qZone, { silent: true });
    const qCat = params.get('zcat');
    if (qCat && ['ALL', 'GRID', 'BIZ', 'CIVIC'].includes(qCat)) state.activeZoneCat = qCat;
    const qStr = params.get('zq');
    if (qStr) {
      state.zoneQuery = qStr;
      const zInp = document.getElementById('actor-filter-search');
      if (zInp) zInp.value = qStr;
    }
    refreshAllHud({ immediate: true });
  } catch (_) {
    applyStudioTheme('control-dark', true);
    applyChapter('ch3', true);
  }
  bootHydrating = false;

  if (typeof window !== 'undefined' && typeof window.addEventListener === 'function') {
    window.addEventListener('resize', syncTopbarOffset, { passive: true });
  }

  // ==========================================================================
  // 6. SLIDERS, SCRUBBABLE 24H SVG CHART, ORBIT/PAN/PINCH & RAY-SPHERE PICKING
  // ==========================================================================
  document.addEventListener('input', function (e) {
    const t = e.target;
    if (!t || !t.id) return;
    if (t.id === 'slider-hour') {
      state.hour = parseFloat(t.value) || 0;
      delightCtrl.markWorkspaceDirty('Adjusted 24h clock');
      refreshAllHud();
    } else if (t.id === 'slider-solar') {
      state.solarPct = parseFloat(t.value) || 0;
      delightCtrl.markWorkspaceDirty('Adjusted solar/wind output');
      refreshAllHud();
    } else if (t.id === 'slider-demand') {
      state.demandPct = parseFloat(t.value) || 0;
      delightCtrl.markWorkspaceDirty('Adjusted EV/heat-pump/industrial demand');
      refreshAllHud();
    } else if (t.id === 'actor-filter-search') {
      state.zoneQuery = t.value || '';
      refreshAllHud();
    }
  });

  // D-09: Boundary Horizontal Micro-Shake on Range Limits & 0-Match Filter Enter
  document.addEventListener('keydown', function (e) {
    const t = e.target;
    if (!t || !t.id) return;
    if (t.id === 'actor-filter-search' && e.key === 'Enter') {
      if (getFilteredZones().length === 0) triggerMicroShake(t);
    } else if ((t.id === 'slider-hour' || t.id === 'slider-solar' || t.id === 'slider-demand') &&
               (e.key === 'ArrowLeft' || e.key === 'ArrowRight')) {
      const v = parseFloat(t.value);
      const mn = parseFloat(t.min);
      const mx = parseFloat(t.max);
      if ((e.key === 'ArrowLeft' && v <= mn) || (e.key === 'ArrowRight' && v >= mx)) {
        triggerMicroShake(t.closest('.slider-row') || t);
      }
    }
  });

  // D-04: Drive Top #scrollProgressBar from Side-Panel Scroll Progress
  ['panel-left', 'panel-right'].forEach(pid => {
    const pEl = document.getElementById(pid);
    if (pEl) {
      pEl.addEventListener('scroll', () => {
        const ribbon = document.getElementById('scrollProgressBar');
        if (!ribbon) return;
        const maxScr = Math.max(1, (pEl.scrollHeight || 1) - (pEl.clientHeight || 1));
        const prog = M.clamp(0, 1, (pEl.scrollTop || 0) / maxScr);
        ribbon.style.transform = 'scaleX(' + prog.toFixed(4) + ')';
      }, { passive: true });
    }
  });

  // Direct Pointer Scrubbing on #diurnal-svg (Click or Drag to Sweep 00:00..24:00!)
  const diurnalSvg = document.getElementById('diurnal-svg');
  if (diurnalSvg && typeof diurnalSvg.addEventListener === 'function') {
    let scrubbingChart = false;
    const applyChartScrub = evt => {
      const rect = diurnalSvg.getBoundingClientRect();
      const w = (rect && rect.width > 10) ? rect.width : 336;
      const left = (rect && typeof rect.left === 'number') ? rect.left : 0;
      const clientX = typeof evt.clientX === 'number' ? evt.clientX : left + w * 0.5;
      const svgX = ((clientX - left) / w) * 336.0;
      const frac = M.clamp(0, 1, (svgX - 26.0) / (336.0 - 34.0));
      state.playing24h = false;
      state.hour = Math.round(frac * 96.0) * 0.25;
      delightCtrl.markWorkspaceDirty('Scrubbed 24h chart');
      refreshAllHud();
    };
    diurnalSvg.addEventListener('pointerdown', e => {
      scrubbingChart = true;
      applyChartScrub(e);
    });
    window.addEventListener('pointermove', e => {
      if (scrubbingChart) applyChartScrub(e);
    });
    window.addEventListener('pointerup', () => {
      scrubbingChart = false;
    });
  }

  // Pointer Orbit / Clamped XZ Pan / Touch Pinch-Zoom / 3D Ray-Sphere Picking on Canvas
  if (canvas && typeof canvas.addEventListener === 'function') {
    let dragging = false, panMode = false, startX = 0, startY = 0, movedPx = 0;
    const activePointers = new Map();
    let lastPinchDist = 0;

    canvas.addEventListener('contextmenu', e => e.preventDefault());
    canvas.addEventListener('pointerdown', e => {
      activePointers.set(e.pointerId || 0, { x: e.clientX, y: e.clientY });
      if (activePointers.size === 2) {
        const pts = Array.from(activePointers.values());
        lastPinchDist = Math.hypot(pts[1].x - pts[0].x, pts[1].y - pts[0].y);
        dragging = false;
        return;
      }
      dragging = true;
      panMode = (e.button === 2 || e.shiftKey);
      startX = e.clientX;
      startY = e.clientY;
      movedPx = 0;
      state.autoOrbit = false;
      const ob = document.getElementById('btn-auto-orbit');
      if (ob) ob.classList.remove('active');
    });

    window.addEventListener('pointermove', e => {
      if (activePointers.has(e.pointerId || 0)) {
        activePointers.set(e.pointerId || 0, { x: e.clientX, y: e.clientY });
      }
      if (activePointers.size === 2) {
        const pts = Array.from(activePointers.values());
        const dist = Math.hypot(pts[1].x - pts[0].x, pts[1].y - pts[0].y);
        if (lastPinchDist > 8 && dist > 8) {
          const ratio = lastPinchDist / dist;
          cam.goalRadius = M.clamp(20.0, 96.0, cam.goalRadius * ratio);
        }
        lastPinchDist = dist;
        return;
      }

      if (!dragging) {
        if (e.target !== canvas) {
          if (hoverTooltip) hoverTooltip.classList.add('hidden');
          canvas.classList.remove('is-hover-zone');
          return;
        }
        const rect = canvas.getBoundingClientRect();
        const w = rect.width || 1280, h = rect.height || 720;
        const mx = e.clientX - (rect.left || 0), my = e.clientY - (rect.top || 0);
        const hit = pick3DZoneAtPointer(cam.mvp, mx, my, w, h);
        const bestId = hit ? hit.id : null;
        canvas.classList.toggle('is-hover-zone', Boolean(bestId));
        if (hoverTooltip) {
          if (hit) {
            hoverTooltip.textContent = (hit.name[state.lang] || hit.name['en-nl']) + ' \u2022 ' + hit.badge;
            hoverTooltip.style.left = Math.min(w - 220, Math.max(12, e.clientX)) + 'px';
            hoverTooltip.style.top = Math.max(68, e.clientY) + 'px';
            hoverTooltip.classList.remove('hidden');
          } else {
            hoverTooltip.classList.add('hidden');
          }
        }
        if (state.hoveredZoneId !== bestId) {
          state.hoveredZoneId = bestId;
          const hz = hit || ZONES_DATA.find(item => item.id === state.selectedZoneId);
          if (hz) update3DCoordHud(hz);
        }
        return;
      }

      const dx = e.clientX - startX;
      const dy = e.clientY - startY;
      startX = e.clientX;
      startY = e.clientY;
      movedPx += Math.hypot(dx, dy);

      if (panMode) {
        const panScale = cam.goalRadius * 0.0014;
        const ct = Math.cos(cam.theta), st = Math.sin(cam.theta);
        cam.goalTx = M.clamp(-24.0, 24.0, cam.goalTx - (ct * dx + st * dy * 0.65) * panScale);
        cam.goalTz = M.clamp(-22.0, 22.0, cam.goalTz - (-st * dx + ct * dy * 0.65) * panScale);
      } else {
        cam.goalTheta -= dx * 0.0065;
        cam.goalPhi = M.clamp(0.22, 1.28, cam.goalPhi + dy * 0.0055);
      }
    });

    const endPointer = e => {
      activePointers.delete(e.pointerId || 0);
      if (activePointers.size < 2) lastPinchDist = 0;
      if (!dragging) return;
      dragging = false;
      if (movedPx < 6 && e.target === canvas) {
        const rect = canvas.getBoundingClientRect();
        const w = rect.width || 1280, h = rect.height || 720;
        const mx = e.clientX - (rect.left || 0), my = e.clientY - (rect.top || 0);
        const hitZone = pick3DZoneAtPointer(cam.mvp, mx, my, w, h);
        if (hitZone) {
          select3DZone(hitZone.id, { silent: false });
        }
      }
    };
    window.addEventListener('pointerup', endPointer);
    window.addEventListener('pointercancel', endPointer);

    canvas.addEventListener('wheel', e => {
      e.preventDefault();
      cam.goalRadius = M.clamp(20.0, 96.0, cam.goalRadius * (1.0 + e.deltaY * 0.001));
    }, { passive: false });
  }

  // ==========================================================================
  // 7. BOOT WEBGL, CONTEXT RECOVERY, 5-THEME ATMOSPHERES & 60-FPS LOOP
  // ==========================================================================
  let gl = null;
  let ctx2d = null;
  let glRes = null;

  function initWebGLResources() {
    if (!gl) return null;
    const meshes = buildStaticDioramaMeshes();
    const progLit = compileProgram(gl, VS_LIT, FS_LIT);
    const progTube = compileProgram(gl, VS_TUBE, FS_TUBE);
    const progHalo = compileProgram(gl, VS_HALO, FS_HALO);
    if (!progLit || !progTube || !progHalo) return null;

    const makeBuf = arr => {
      const b = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, b);
      gl.bufferData(gl.ARRAY_BUFFER, arr, gl.STATIC_DRAW);
      return b;
    };
    const haloCorners = new Float32Array([-1, -1, 1, -1, 1, 1, -1, -1, 1, 1, -1, 1]);
    const pillarBuilder = new MeshBuilder();
    pillarBuilder.addCylinder(0, 0, 0, 0.72, 0.72, 1.0, 10, [1.0, 1.0, 1.0], 0.65, ZONE_INDEX_MAP['hs_ms_substation']);
    const pillarVerts = pillarBuilder.toFloat32();

    const carBuilder = new MeshBuilder();
    carBuilder.addBox(0, 0.34, 0, 1.55, 0.44, 0.86, [0.92, 0.95, 0.99], 0.35, ZONE_INDEX_MAP['ev_plaza']);
    const carVerts = carBuilder.toFloat32();

    return {
      progLit,
      progTube,
      progHalo,
      haloBuf: makeBuf(haloCorners),
      mainBuf: makeBuf(meshes.mainVerts),   mainCount: meshes.mainVerts.length / 11,
      queueBuf: makeBuf(meshes.queueVerts), queueCount: meshes.queueVerts.length / 11,
      bladeBuf: makeBuf(meshes.bladeVerts), bladeCount: meshes.bladeVerts.length / 11,
      gtvBuf: makeBuf(meshes.gtvVerts),     gtvCount: meshes.gtvVerts.length / 11,
      ringBuf: makeBuf(meshes.ringVerts),   ringCount: meshes.ringVerts.length / 11,
      pillarBuf: makeBuf(pillarVerts),      pillarCount: pillarVerts.length / 11,
      carBuf: makeBuf(carVerts),            carCount: carVerts.length / 11,
      tubeBuf: makeBuf(meshes.tubeVerts),   tubeCount: meshes.tubeVerts.length / 6
    };
  }

  if (canvas && typeof canvas.getContext === 'function') {
    gl = canvas.getContext('webgl2', { antialias: true, alpha: false }) ||
         canvas.getContext('webgl',  { antialias: true, alpha: false });
    if (gl) {
      glRes = initWebGLResources();
    }
    if (!gl || !glRes) {
      gl = null;
      ctx2d = canvas.getContext('2d');
    }
    if (typeof canvas.addEventListener === 'function') {
      canvas.addEventListener('webglcontextlost', e => {
        e.preventDefault();
        glRes = null;
      });
      canvas.addEventListener('webglcontextrestored', () => {
        if (gl) glRes = initWebGLResources();
      });
    }
  }

  function bindLitBuffer(buf) {
    const p = glRes.progLit;
    gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    const stride = 11 * 4;
    const locPos = gl.getAttribLocation(p, 'aPos');
    const locNorm = gl.getAttribLocation(p, 'aNorm');
    const locCol = gl.getAttribLocation(p, 'aCol');
    const locEmis = gl.getAttribLocation(p, 'aEmis');
    const locZone = gl.getAttribLocation(p, 'aZone');
    if (locPos >= 0)  { gl.enableVertexAttribArray(locPos);  gl.vertexAttribPointer(locPos,  3, gl.FLOAT, false, stride, 0); }
    if (locNorm >= 0) { gl.enableVertexAttribArray(locNorm); gl.vertexAttribPointer(locNorm, 3, gl.FLOAT, false, stride, 12); }
    if (locCol >= 0)  { gl.enableVertexAttribArray(locCol);  gl.vertexAttribPointer(locCol,  3, gl.FLOAT, false, stride, 24); }
    if (locEmis >= 0) { gl.enableVertexAttribArray(locEmis); gl.vertexAttribPointer(locEmis, 1, gl.FLOAT, false, stride, 36); }
    if (locZone >= 0) { gl.enableVertexAttribArray(locZone); gl.vertexAttribPointer(locZone, 1, gl.FLOAT, false, stride, 40); }
  }

  function getStudioAtmosphere(themeId, dayFactor) {
    if (themeId === 'academic-light') {
      return {
        isLight: true,
        bg: [0.85 + 0.08 * dayFactor, 0.89 + 0.06 * dayFactor, 0.94 + 0.04 * dayFactor],
        sky: [0.74, 0.80, 0.90]
      };
    }
    if (themeId === 'solar-paper') {
      return {
        isLight: true,
        bg: [0.89 + 0.06 * dayFactor, 0.86 + 0.06 * dayFactor, 0.79 + 0.05 * dayFactor],
        sky: [0.80, 0.76, 0.68]
      };
    }
    if (themeId === 'midnight-oled') {
      return {
        isLight: false,
        bg: [0.02 + 0.04 * dayFactor, 0.03 + 0.06 * dayFactor, 0.05 + 0.10 * dayFactor],
        sky: [0.24, 0.32, 0.48]
      };
    }
    if (themeId === 'nordic-slate') {
      return {
        isLight: false,
        bg: [0.04 + 0.07 * dayFactor, 0.08 + 0.12 * dayFactor, 0.15 + 0.18 * dayFactor],
        sky: [0.34, 0.44, 0.62]
      };
    }
    return {
      isLight: false,
      bg: [0.05 + 0.07 * dayFactor, 0.07 + 0.11 * dayFactor, 0.11 + 0.16 * dayFactor],
      sky: [0.32, 0.40, 0.56]
    };
  }

  let lastTs = performance.now ? performance.now() : Date.now();
  let lastPlayHudTs = 0;

  function renderFrame(nowTs) {
    const dt = Math.min(0.05, Math.max(0.001, (nowTs - lastTs) * 0.001));
    lastTs = nowTs;
    const motionOk = canAnimate();

    if (motionOk) {
      state.simTime += dt;
      if (state.playing24h) {
        state.hour = (state.hour + dt * 1.35) % 24.0;
        if (nowTs - lastPlayHudTs > 90) {
          lastPlayHudTs = nowTs;
          refreshAllHud();
        }
      }
      if (state.autoOrbit) {
        cam.goalTheta += dt * 0.16;
      }
    }

    const summary = computeDaySummary();
    const cur = summary.cur;
    const targetUnlock = summary.queueUnlocked ? 1.0 : 0.0;
    state.unlockBlend += (targetUnlock - state.unlockBlend) * (!motionOk ? 1.0 : Math.min(1.0, dt * 4.5));

    const damp = !motionOk ? 1.0 : (1.0 - Math.exp(-7.5 * dt));
    cam.theta += (cam.goalTheta - cam.theta) * damp;
    cam.phi += (cam.goalPhi - cam.phi) * damp;
    cam.radius += (cam.goalRadius - cam.radius) * damp;
    cam.tx += (cam.goalTx - cam.tx) * damp;
    cam.ty += (cam.goalTy - cam.ty) * damp;
    cam.tz += (cam.goalTz - cam.tz) * damp;

    const cp = Math.cos(cam.phi), sp = Math.sin(cam.phi);
    const ct = Math.cos(cam.theta), st = Math.sin(cam.theta);
    cam.eye = [
      cam.tx + cam.radius * sp * st,
      cam.ty + cam.radius * cp,
      cam.tz + cam.radius * sp * ct
    ];

    const cssW = (canvas && canvas.clientWidth)  ? canvas.clientWidth  : 1280;
    const cssH = (canvas && canvas.clientHeight) ? canvas.clientHeight : 720;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    if (canvas && (canvas.width !== Math.round(cssW * dpr) || canvas.height !== Math.round(cssH * dpr))) {
      canvas.width = Math.round(cssW * dpr);
      canvas.height = Math.round(cssH * dpr);
    }

    const proj = mat4Perspective(0.68, Math.max(0.4, cssW / Math.max(1, cssH)), 1.0, 260.0);
    const view = mat4LookAt(cam.eye, [cam.tx, cam.ty, cam.tz], [0, 1, 0]);
    cam.mvp = mat4Mul(proj, view);

    // Panel bounding boxes for desktop 3D pin occlusion culling
    const isDesktop = cssW > 960;
    const leftPanelOpen = isDesktop && !state.cinemaMode && !state.leftCollapsed;
    const rightPanelOpen = isDesktop && !state.cinemaMode && !state.rightCollapsed;
    const leftGuardX = leftPanelOpen ? 370 : 0;
    const rightGuardX = rightPanelOpen ? (cssW - 384) : cssW;

    const placedPins = [];
    const orderedZones = [...ZONES_DATA].sort((a, b) => (a.id === state.selectedZoneId ? -1 : (b.id === state.selectedZoneId ? 1 : 0)));
    orderedZones.forEach(z => {
      const el = pinEls[z.id];
      if (!el) return;
      const scr = projectWorldToScreen(cam.mvp, z.pos[0], z.pos[1] + 2.3, z.pos[2], cssW, cssH);
      if (!scr || scr.x < 14 || scr.x > cssW - 14 || scr.y < 58 || scr.y > cssH - 28) {
        el.style.display = 'none';
      } else {
        let py = scr.y;
        if (z.id !== state.selectedZoneId) {
          for (let k = 0; k < placedPins.length; k++) {
            const o = placedPins[k];
            if (Math.abs(scr.x - o.x) < 68 && Math.abs(py - o.y) < 24) {
              py = py >= o.y ? Math.min(cssH - 28, o.y + 24) : Math.max(58, o.y - 24);
            }
          }
        }
        placedPins.push({ x: scr.x, y: py });
        el.style.display = 'inline-flex';
        el.style.transform = 'translate(' + scr.x.toFixed(1) + 'px, ' + py.toFixed(1) + 'px) translate(-50%, -100%)';
        el.style.zIndex = z.id === state.selectedZoneId ? '90' : String(Math.max(10, Math.min(80, Math.round(120 - scr.depth))));
        const underSidePanel = (scr.x < leftGuardX || scr.x > rightGuardX) && z.id !== state.selectedZoneId;
        el.classList.toggle('is-occluded', underSidePanel);
        el.classList.toggle('is-selected', z.id === state.selectedZoneId);
        el.classList.toggle('is-overload', cur.isCongested && (z.id === 'hs_ms_substation' || z.id === 'housing_queue'));
        const dot = el.querySelector('.pin-dot');
        if (dot) {
          dot.style.background = cur.isCongested
            ? (z.id === 'hs_ms_substation' || z.id === 'housing_queue' ? '#ef4444' : '#f59e0b')
            : '#10b981';
        }
      }
    });

    if (gl && glRes) {
      const dayFactor = cur.sunElev;
      const nightMix = 1.0 - dayFactor;
      const atmo = getStudioAtmosphere(state.theme, dayFactor);
      const [bgR, bgG, bgB] = atmo.bg;

      gl.viewport(0, 0, canvas.width, canvas.height);
      gl.clearColor(bgR, bgG, bgB, 1.0);
      gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.enable(gl.DEPTH_TEST);
      gl.disable(gl.BLEND);

      const sunAz = ((state.hour - 12.0) / 12.0) * Math.PI * 0.85;
      const sunY = Math.max(0.22, cur.sunElev * 0.95);
      const sunX = Math.sin(sunAz) * 0.75;
      const sunZ = Math.cos(sunAz) * 0.65;
      const sLen = Math.hypot(sunX, sunY, sunZ) || 1;

      const p = glRes.progLit;
      gl.useProgram(p);
      gl.uniformMatrix4fv(gl.getUniformLocation(p, 'uMVP'), false, cam.mvp);
      gl.uniformMatrix4fv(gl.getUniformLocation(p, 'uModel'), false, mat4Identity());
      gl.uniform3f(gl.getUniformLocation(p, 'uSunDir'), sunX / sLen, sunY / sLen, sunZ / sLen);
      gl.uniform3f(
        gl.getUniformLocation(p, 'uSunCol'),
        0.55 + 0.45 * dayFactor,
        0.58 + 0.38 * dayFactor,
        0.72 + 0.22 * dayFactor
      );
      gl.uniform3f(gl.getUniformLocation(p, 'uSkyCol'), atmo.sky[0], atmo.sky[1], atmo.sky[2]);
      gl.uniform3f(gl.getUniformLocation(p, 'uFogCol'), bgR, bgG, bgB);
      gl.uniform3f(gl.getUniformLocation(p, 'uCamPos'), cam.eye[0], cam.eye[1], cam.eye[2]);
      gl.uniform1f(gl.getUniformLocation(p, 'uNightMix'), atmo.isLight ? (nightMix * 0.38) : nightMix);
      gl.uniform1f(gl.getUniformLocation(p, 'uSelZone'), ZONE_INDEX_MAP[state.selectedZoneId] ?? -9);
      gl.uniform1f(gl.getUniformLocation(p, 'uHovZone'), state.hoveredZoneId ? (ZONE_INDEX_MAP[state.hoveredZoneId] ?? -9) : -9);
      gl.uniform1f(gl.getUniformLocation(p, 'uAlpha'), 1.0);
      gl.uniform3f(gl.getUniformLocation(p, 'uTintCol'), 1.0, 1.0, 1.0);
      gl.uniform1f(gl.getUniformLocation(p, 'uTintMix'), 0.0);

      // 1) Main Static Polder & Infrastructure
      bindLitBuffer(glRes.mainBuf);
      gl.drawArrays(gl.TRIANGLES, 0, glRes.mainCount);

      // 2) Rotating Wind Turbine Blades (calm in Dunkelflaute when windMw is low!)
      bindLitBuffer(glRes.bladeBuf);
      const spinRate = 0.22 + cur.windMw * 0.36;
      WIND_TURBINES.forEach(wt => {
        const mBlade = mat4TranslateRotateZ(wt.x, wt.h + 0.22, wt.z + 0.78, 0.0, -(state.simTime * spinRate + wt.phase));
        gl.uniformMatrix4fv(gl.getUniformLocation(p, 'uModel'), false, mBlade);
        gl.drawArrays(gl.TRIANGLES, 0, glRes.bladeCount);
      });

      // 3) Animated Highway EVs
      bindLitBuffer(glRes.carBuf);
      for (let c = 0; c < 4; c++) {
        const dir = (c % 2 === 0) ? 1 : -1;
        const cx = ((((state.simTime * 6.2 * dir) + c * 13.0) % 48.0 + 48.0) % 48.0) - 24.0;
        const cz = 19.6 + (dir > 0 ? 0.55 : -0.55);
        gl.uniformMatrix4fv(gl.getUniformLocation(p, 'uModel'), false, mat4TranslateRotateZ(cx, 0.06, cz, 0, 0));
        gl.drawArrays(gl.TRIANGLES, 0, glRes.carCount);
      }

      // 4) Dynamic Substation Load Thermal Pillar
      bindLitBuffer(glRes.pillarBuf);
      const hScale = Math.max(0.6, Math.min(7.0, (cur.physicalLoadingPct / 100.0) * 4.2));
      const mPillar = mat4Identity();
      mPillar[5] = hScale;
      mPillar[12] = -0.6; mPillar[13] = 2.6; mPillar[14] = -1.4;
      gl.uniformMatrix4fv(gl.getUniformLocation(p, 'uModel'), false, mPillar);
      const pCol = cur.isCongested ? [0.96, 0.20, 0.22] : (cur.gtvContractedPct > 78 ? [0.96, 0.65, 0.14] : [0.10, 0.82, 0.56]);
      gl.uniform3f(gl.getUniformLocation(p, 'uTintCol'), pCol[0], pCol[1], pCol[2]);
      gl.uniform1f(gl.getUniformLocation(p, 'uTintMix'), 0.92);
      gl.drawArrays(gl.TRIANGLES, 0, glRes.pillarCount);

      // 5) Per-Feeder Power Flow Catenary & Underground Tubes
      const pt = glRes.progTube;
      gl.useProgram(pt);
      gl.uniformMatrix4fv(gl.getUniformLocation(pt, 'uMVP'), false, cam.mvp);
      gl.uniform1f(gl.getUniformLocation(pt, 'uTime'), state.simTime);
      gl.uniform1fv(gl.getUniformLocation(pt, 'uLinkDir'), summary.links.dirs);
      gl.uniform1fv(gl.getUniformLocation(pt, 'uLinkSpeed'), summary.links.speeds);
      gl.uniform1fv(gl.getUniformLocation(pt, 'uLinkLoad'), summary.links.loads);
      gl.uniform3f(gl.getUniformLocation(pt, 'uCamPos'), cam.eye[0], cam.eye[1], cam.eye[2]);
      gl.uniform3f(gl.getUniformLocation(pt, 'uFogCol'), bgR, bgG, bgB);
      gl.uniform1f(gl.getUniformLocation(pt, 'uIsLight'), atmo.isLight ? 1.0 : 0.0);
      gl.uniform1f(gl.getUniformLocation(pt, 'uDistFlowActive'), state.mitigations.distflow ? 1.0 : 0.0);
      gl.uniform1f(gl.getUniformLocation(pt, 'uQueueOpen'), state.unlockBlend);

      gl.bindBuffer(gl.ARRAY_BUFFER, glRes.tubeBuf);
      const tStride = 6 * 4;
      const tPos = gl.getAttribLocation(pt, 'aPos');
      const tU = gl.getAttribLocation(pt, 'aU');
      const tRad = gl.getAttribLocation(pt, 'aRad');
      const tLink = gl.getAttribLocation(pt, 'aLink');
      if (tPos >= 0)  { gl.enableVertexAttribArray(tPos);  gl.vertexAttribPointer(tPos,  3, gl.FLOAT, false, tStride, 0); }
      if (tU >= 0)    { gl.enableVertexAttribArray(tU);    gl.vertexAttribPointer(tU,    1, gl.FLOAT, false, tStride, 12); }
      if (tRad >= 0)  { gl.enableVertexAttribArray(tRad);  gl.vertexAttribPointer(tRad,  1, gl.FLOAT, false, tStride, 16); }
      if (tLink >= 0) { gl.enableVertexAttribArray(tLink); gl.vertexAttribPointer(tLink, 1, gl.FLOAT, false, tStride, 20); }
      gl.drawArrays(gl.TRIANGLES, 0, glRes.tubeCount);

      // 6) Translucent Meshes: 3D Ground Selection Ring, Queue Buildings & Wireframe Ghost GTV Cage
      gl.enable(gl.BLEND);
      gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
      gl.useProgram(p);

      // Ground Selection Ring under Active Zone
      const selZoneObj = ZONES_DATA.find(z => z.id === state.selectedZoneId);
      if (selZoneObj) {
        bindLitBuffer(glRes.ringBuf);
        const rPulse = 1.0 + (motionOk ? Math.sin(state.simTime * 3.2) * 0.045 : 0.0);
        const rScale = (selZoneObj.radius || 6.0) * 0.88 * rPulse;
        const mRing = mat4Identity();
        mRing[0] = rScale;
        mRing[10] = rScale;
        mRing[12] = selZoneObj.pos[0];
        mRing[13] = 0.04;
        mRing[14] = selZoneObj.pos[2];
        gl.uniformMatrix4fv(gl.getUniformLocation(p, 'uModel'), false, mRing);
        gl.uniform1f(gl.getUniformLocation(p, 'uAlpha'), 0.82);
        gl.uniform3f(gl.getUniformLocation(p, 'uTintCol'), 0.24, 0.64, 1.0);
        gl.uniform1f(gl.getUniformLocation(p, 'uTintMix'), 0.85);
        gl.drawArrays(gl.TRIANGLES, 0, glRes.ringCount);
      }

      gl.uniformMatrix4fv(gl.getUniformLocation(p, 'uModel'), false, mat4Identity());
      bindLitBuffer(glRes.queueBuf);
      const qAlpha = 0.34 + 0.66 * state.unlockBlend;
      gl.uniform1f(gl.getUniformLocation(p, 'uAlpha'), qAlpha);
      gl.uniform3f(gl.getUniformLocation(p, 'uTintCol'), 0.96, 0.36, 0.22);
      gl.uniform1f(gl.getUniformLocation(p, 'uTintMix'), (1.0 - state.unlockBlend) * 0.72);
      gl.drawArrays(gl.TRIANGLES, 0, glRes.queueCount);

      if (state.ghostGtv) {
        bindLitBuffer(glRes.gtvBuf);
        gl.uniform1f(gl.getUniformLocation(p, 'uAlpha'), 0.88);
        gl.uniform3f(gl.getUniformLocation(p, 'uTintCol'), 0.98, 0.68, 0.14);
        gl.uniform1f(gl.getUniformLocation(p, 'uTintMix'), 0.90);
        gl.drawArrays(gl.TRIANGLES, 0, glRes.gtvCount);
      }

      // 7) Volumetric Halos (Daylight-safe alpha blend vs Dark-mode HDR additive)
      const ph = glRes.progHalo;
      gl.useProgram(ph);
      gl.blendFunc(gl.SRC_ALPHA, atmo.isLight ? gl.ONE_MINUS_SRC_ALPHA : gl.ONE);
      gl.depthMask(false);
      gl.uniformMatrix4fv(gl.getUniformLocation(ph, 'uProj'), false, proj);
      gl.uniformMatrix4fv(gl.getUniformLocation(ph, 'uView'), false, view);
      gl.uniform1f(gl.getUniformLocation(ph, 'uIsLight'), atmo.isLight ? 1.0 : 0.0);
      gl.bindBuffer(gl.ARRAY_BUFFER, glRes.haloBuf);
      const hCorner = gl.getAttribLocation(ph, 'aCorner');
      if (hCorner >= 0) {
        gl.enableVertexAttribArray(hCorner);
        gl.vertexAttribPointer(hCorner, 2, gl.FLOAT, false, 8, 0);
      }
      const drawHalo = (wx, wy, wz, size, r, g, b, inten) => {
        gl.uniform3f(gl.getUniformLocation(ph, 'uCenter'), wx, wy, wz);
        gl.uniform1f(gl.getUniformLocation(ph, 'uSize'), size);
        gl.uniform3f(gl.getUniformLocation(ph, 'uHaloCol'), r, g, b);
        gl.uniform1f(gl.getUniformLocation(ph, 'uIntensity'), inten);
        gl.drawArrays(gl.TRIANGLES, 0, 6);
      };
      const pulseBeat = cur.isCongested ? (0.68 + 0.24 * Math.sin(state.simTime * 5.2)) : 0.46;
      drawHalo(-0.6, 3.2 + hScale * 0.5, -1.4, 5.2 + hScale * 0.5, pCol[0], pCol[1], pCol[2], pulseBeat);
      drawHalo(sunX * 42.0, 14.0 + cur.sunElev * 22.0, -28.0, 9.5, dayFactor > 0.15 ? 0.98 : 0.45, dayFactor > 0.15 ? 0.78 : 0.65, dayFactor > 0.15 ? 0.30 : 0.98, 0.58);
      if (state.mitigations.gtoBess) {
        drawHalo(12.2, 1.8, 1.65, 4.2, 0.10, 0.86, 0.62, 0.60);
      }
      if (state.mitigations.distflow) {
        drawHalo(4.5, 1.5, 2.5, 3.6, 0.20, 0.66, 0.98, 0.58);
      }
      gl.depthMask(true);
      gl.disable(gl.BLEND);
    } else if (ctx2d) {
      // Labeled Theme-Aware Perspective 2D Schematic Fallback when WebGL is Unavailable
      const isLight = state.theme === 'academic-light' || state.theme === 'solar-paper';
      ctx2d.fillStyle = isLight ? '#e8eef6' : '#0b101b';
      ctx2d.fillRect(0, 0, canvas.width, canvas.height);
      POWER_LINKS.forEach((lnk, idx) => {
        const s0 = projectWorldToScreen(cam.mvp, lnk.p0[0], lnk.p0[1], lnk.p0[2], canvas.width, canvas.height);
        const s1 = projectWorldToScreen(cam.mvp, lnk.p1[0], lnk.p1[1], lnk.p1[2], canvas.width, canvas.height);
        if (s0 && s1) {
          const ld = summary.links.loads[idx];
          ctx2d.strokeStyle = summary.links.speeds[idx] < 0.02
            ? 'rgba(148,163,184,0.35)'
            : (ld > 0.98 ? '#ef4444' : (ld > 0.72 ? '#f59e0b' : '#10b981'));
          ctx2d.lineWidth = Math.max(2.0, 2.5 * dpr);
          ctx2d.beginPath();
          ctx2d.moveTo(s0.x, s0.y);
          ctx2d.lineTo(s1.x, s1.y);
          ctx2d.stroke();
        }
      });
      ZONES_DATA.forEach(z => {
        const sp = projectWorldToScreen(cam.mvp, z.pos[0], z.pos[1], z.pos[2], canvas.width, canvas.height);
        if (sp) {
          ctx2d.fillStyle = z.id === state.selectedZoneId ? '#3b82f6' : (isLight ? '#1e293b' : '#e2e8f0');
          ctx2d.beginPath();
          ctx2d.arc(sp.x, sp.y, (z.id === state.selectedZoneId ? 7 : 5) * dpr, 0, Math.PI * 2);
          ctx2d.fill();
        }
      });
    }

    if ((gl || ctx2d) && typeof window.requestAnimationFrame === 'function') {
      TimerRegistry.requestFrame(renderFrame, 'webgl-loop');
    }
  }

  // Choreograph Boot Entrance Cascade & FLIP Gliders (D-02, D-05)
  syncAllFlipGliders(true);
  cascadeReveal('#chapters-container .chapter-btn, .tel-box, #actor-chips-grid .actor-chip', 'boot-3d');

  // D-30: Structured Developer Console & Deterministic Automation API
  const dev3DApi = Object.freeze({
    version: '2.2.0-delight50',
    help() {
      const cmds = [
        'Congestion3DDev.stats()                      -> Live 3D substation, IEC 60076-7, BESS, feeder & timer telemetry',
        'Congestion3DDev.themes()                     -> List all 5 studio lighting themes',
        'Congestion3DDev.theme(id)                    -> Switch studio lighting theme',
        'Congestion3DDev.langs()                      -> List ["nl", "en", "en-nl"] language modes',
        'Congestion3DDev.lang(mode)                   -> Switch language mode',
        'Congestion3DDev.chapter(chId)                -> Jump to story chapter ("ch1" .. "ch5")',
        'Congestion3DDev.selectZone(zoneId)           -> Fly 3D camera & inspect zone dossier',
        'Congestion3DDev.filterZones({ cat, q })      -> Filter 9 stakeholder zones ("ALL"|"GRID"|"BIZ"|"CIVIC")',
        'Congestion3DDev.toggleMitigation(key)        -> Toggle "distflow"|"tdtr"|"gtoBess"|"spitsstrook"|"ghostGtv"',
        'Congestion3DDev.cinema(on)                   -> Toggle Full-3D Cinema Mode (Shortcut: H)',
        'Congestion3DDev.export(fmt, scope)           -> Generate json|csv|md|css|svg|html payload',
        'Congestion3DDev.random(scope)                -> Fisher-Yates discovery ("zones" | "chapters")',
        'Congestion3DDev.diagnostic()                 -> Toggle contrast / wireframe inspection mode'
      ];
      return cmds.join('\n');
    },
    chapter: (id) => applyChapter(id, false),
    scrubHour: (h) => {
      state.playing24h = false;
      state.hour = M.clamp(0, 24, Number(h) || 0);
      refreshAllHud();
      return { hour: state.hour, ...computeDaySummary().cur };
    },
    lang: (m) => applyLanguage(m, false),
    langs: () => [...LANG_MODES],
    theme: (id) => applyStudioTheme(id, false),
    themes: () => STUDIO_THEMES.map(t => ({ ...t })),
    cinema: (on) => {
      state.cinemaMode = typeof on === 'boolean' ? on : !state.cinemaMode;
      refreshAllHud();
      return state.cinemaMode;
    },
    toggleMitigation: key => {
      if (key === 'ghostGtv') {
        state.ghostGtv = !state.ghostGtv;
        delightCtrl.markWorkspaceDirty('Toggled Ghost GTV');
        refreshAllHud({ animateKpi: false });
      } else if (Object.prototype.hasOwnProperty.call(state.mitigations, key)) {
        state.mitigations[key] = !state.mitigations[key];
        delightCtrl.markWorkspaceDirty('Toggled mitigation ' + key);
        refreshAllHud({ animateKpi: false });
      }
    },
    selectZone: zid => select3DZone(zid, { silent: false }),
    filterZones({ cat, q } = {}) {
      if (cat && ['ALL', 'GRID', 'BIZ', 'CIVIC'].includes(cat)) state.activeZoneCat = cat;
      if (typeof q === 'string') {
        state.zoneQuery = q;
        const zInp = document.getElementById('actor-filter-search');
        if (zInp) zInp.value = q;
      }
      refreshAllHud();
      return getFilteredZones().length;
    },
    export: (fmt = 'json', scope = 'active') => generate3DExportPayload(fmt, scope),
    random: (scope = 'zones') => runSurprise3D(scope),
    diagnostic: () => delightCtrl.toggleDiagnosticMode(false),
    stats: () => {
      const s = computeDaySummary();
      return {
        langMode: state.lang,
        theme: state.theme,
        diagnosticMode: delightCtrl.getDiagnosticMode(),
        chapterId: state.chapterId,
        selectedZoneId: state.selectedZoneId,
        activeZoneCategory: state.activeZoneCat,
        zoneQuery: state.zoneQuery,
        zonesCount: ZONES_DATA.length,
        visibleZonesCount: getFilteredZones().length,
        chaptersCount: CHAPTERS_DATA.length,
        hour: Number(state.hour.toFixed(2)),
        loadingPct: Number(s.cur.gtvContractedPct.toFixed(1)),
        physicalLoadingPct: Number(s.cur.physicalLoadingPct.toFixed(1)),
        netFlowMw: Number(s.cur.netFlow.toFixed(1)),
        topOilC: Number(s.cur.topOilC.toFixed(1)),
        hotSpotC: Number(s.cur.hotSpotC.toFixed(1)),
        lvVolt: Number(s.cur.lvVolt.toFixed(1)),
        bessMw: Number(s.cur.bessMw.toFixed(2)),
        bessSocPct: Number(s.cur.bessSocPct.toFixed(1)),
        peakReliefPp: Number(s.peakReliefPp.toFixed(1)),
        ghostGtv: state.ghostGtv,
        cinemaMode: state.cinemaMode,
        queueUnlocked: s.queueUnlocked,
        linkFlowsMw: s.links.rawMw.map(v => Number(v.toFixed(2))),
        canAnimate: canAnimate(),
        isFramerMotion: M.isFramerMotion,
        motionEngine: M.isFramerMotion ? ('framer-motion@' + M.version) : 'builtin-spring',
        motionDomEngine: M.engine,
        motionVersion: M.version,
        activeTimers: TimerRegistry.activeCount(),
        isDirty: delightCtrl.isDirty()
      };
    },
    _internals: Object.freeze({
      canAnimate,
      evalUnderdampedSpring,
      M,
      TimerRegistry,
      AsyncGuard,
      ShuffleBag,
      escapePriority: () => delightCtrl.handleEscapePriorityStack(null),
      importScenarioText: (name, txt) => delightCtrl.processImportedScenarioText(name, txt, AsyncGuard.next('file-import')),
      recordFault: (ctx, err) => delightCtrl.recordWorkspaceFault(ctx, err),
      recoverFault: () => delightCtrl.recoverWorkspaceFromFault(),
      handleMediaLoadError,
      CHAPTERS_DATA,
      ZONES_DATA,
      AUDITED_META
    })
  });

  window.Congestion3DDev = dev3DApi;
  window.AppDev = dev3DApi;

  // Boot HUD entrance choreography via Framer Motion
  M.animate('#chapters-container .chapter-btn', { opacity: [0.42, 1], x: [-8, 0] }, { ...SPRING_SNAPPY, delay: M.stagger(0.03), scope: 'ch-boot' });
  M.animate('#panel-right .tel-box, #queue-status-banner, #actor-dossier-card', { opacity: [0.45, 1], y: [8, 0] }, { ...SPRING_DEFAULT, delay: M.stagger(0.035), scope: 'tel-boot' });

  // Render initial frame synchronously, then continue 60-FPS rAF loop in live browsers
  renderFrame(lastTs);
"""
