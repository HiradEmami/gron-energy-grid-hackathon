"""
Universal 50-Item Product Delight, Physics Motion & Power-User Ergonomics JS Engine (`D-01`..`D-50`)
for `enexis_grid_congestion_interactive_demo_v2.html`.

Strict CSP & Safety Guarantees:
  - Zero `eval()`, zero `new Function()`, zero string `setTimeout()`.
  - Zero inline HTML event handlers (`onclick`, `oninput`, `onchange`, `onkeydown`, `onerror`, etc.).
  - Every animation routes through `canAnimate()` (`WCAG 2.3.3` `prefers-reduced-motion: reduce`)
    with graceful no-op snapping in headless `node:vm` unit tests.
"""

from __future__ import annotations

DELIGHT_ENGINE_JS = r"""
  // =========================================================================
  // IMMUTABILITY LOCK ON AUDITED PRIMARY DATASETS (D-27)
  // =========================================================================
  [
    STATIONS, CLUSTERS, AUDIT_LEDGER, SOLUTIONS_CATALOG, GLOSSARY_TERMS,
    RAW_STATIONS_CSV_ROWS, RAW_CLUSTERS_CSV_ROWS,
    typeof MARKET_ENTITIES !== 'undefined' ? MARKET_ENTITIES : [],
    typeof EDSN_PLATFORMS !== 'undefined' ? EDSN_PLATFORMS : [],
    typeof CONGESTION_DATA !== 'undefined' && CONGESTION_DATA.evidence_ledger ? CONGESTION_DATA.evidence_ledger : [],
    typeof CONGESTION_DATA !== 'undefined' && CONGESTION_DATA.top_5_ranked_solutions ? CONGESTION_DATA.top_5_ranked_solutions : []
  ].forEach(arr => {
    if (Array.isArray(arr)) {
      arr.forEach(row => { if (row && typeof row === 'object') Object.freeze(row); });
      Object.freeze(arr);
    }
  });

  // =========================================================================
  // THREE-MODE LANGUAGE & TERMINOLOGY ENGINE (`nl` | `en` | `en-nl`)
  // =========================================================================
  const LANG_MODES = Object.freeze(['nl', 'en', 'en-nl']);

  function tUi(key, fallback = '') {
    if (typeof I18N_BUNDLE !== 'undefined' && I18N_BUNDLE && I18N_BUNDLE.ui) {
      const dict = I18N_BUNDLE.ui[currentLangMode] || I18N_BUNDLE.ui['en-nl'];
      if (dict && Object.prototype.hasOwnProperty.call(dict, key)) return dict[key];
    }
    return fallback;
  }

  function fmtProv(prov) {
    if (currentLangMode === 'en' && prov === 'Noord-Brabant') return 'North Brabant';
    return prov;
  }

  function fmtPhase(ph) {
    const s = String(ph || '');
    if (currentLangMode === 'en') {
      return s
        .replace('Fase 2 met CM', 'Phase 2 (with CM)')
        .replace('Fase 1a', 'Phase 1a')
        .replace('Fase 1', 'Phase 1')
        .replace('Fase 0', 'Phase 0');
    }
    return s;
  }

  function fmtInvStatus(status) {
    const s = String(status || '');
    if (currentLangMode === 'en') {
      return s.replace(/Opdracht/g, 'Commissioned').replace(/Studie/g, 'Study');
    }
    return s;
  }

  function fmtMeasure(measure) {
    const s = String(measure || '');
    if (currentLangMode !== 'en') return s;
    return s
      .replace(/HS\/MS-transformator verzwaren/g, 'HV/MV transformer uprating')
      .replace(/HS\/MS-trafo verzwaren/g, 'HV/MV transformer uprating')
      .replace(/TS\/MS-transformator verzwaren/g, 'IV/MV transformer uprating')
      .replace(/Trafo verzwaren/g, 'Transformer uprating')
      .replace(/HS-veld\/trafo\/MS-inst\./g, 'HV bay/transformer/MV switchgear')
      .replace(/HS-veld\/trafo/g, 'HV bay/transformer')
      .replace(/HS\/MS-transformator/g, 'HV/MV transformer')
      .replace(/HS\/MS-trafo/g, 'HV/MV transformer')
      .replace(/HS-veld/g, 'HV bay')
      .replace(/N-1 voeden MS-schakelinstallatie/g, 'N-1 feed to MV switchgear')
      .replace(/MS-schakelinstallatie bijplaatsen/g, 'Additional MV switchgear')
      .replace(/MS-schakelinstallatie/g, 'MV switchgear')
      .replace(/MS-inst\./g, 'MV switchgear')
      .replace(/\btrafo\b/g, 'transformer')
      .replace(/MS-net omzwaaien naar/g, 'MV feeder load transfer to')
      .replace(/MS-net omzwaaien \(naar/g, 'MV feeder load transfer (to')
      .replace(/MS-net omzwaaien/g, 'MV feeder load transfer')
      .replace(/Nieuw HS\/MS-station /g, 'New HV/MV substation ')
      .replace(/Nieuwe stations /g, 'New substations ')
      .replace(/Nieuw station Omgeving /g, 'New substation area ')
      .replace(/Nieuw station Gemeente /g, 'New substation municipality ')
      .replace(/Nieuw station /g, 'New substation ')
      .replace(/ Omgeving /g, ' area ')
      .replace(/ stichten/g, ' (greenfield)')
      .replace(/Tekort MS velden;/g, 'MV bay shortage;')
      .replace(/Uitbreiding /g, 'Expansion ')
      .replace(/opgeleverd okt 2026/g, 'commissioned Oct 2026')
      .replace(/gekoppeld aan/g, 'coupled to')
      .replace(/i\.c\.m\./g, 'with')
      .replace(/ en /g, ' and ');
  }

  function toPureEnText(raw) {
    const str = String(raw ?? '');
    if (currentLangMode !== 'en' || !str) return str;
    return str.split(/(https?:\/\/[^\s)"<>]+)/g).map((seg, i) => {
      if (i % 2 === 1) return seg;
      return seg
        .replace(/Definitief Investeringsplan Net op Orde 2026[–-]2035/g, 'Final Investment Plan 2026–2035')
        .replace(/Definitief Investeringsplan 2026[–-]2035/g, 'Final Investment Plan 2026–2035')
        .replace(/Definitief Investeringsplan/g, 'Final Investment Plan')
        .replace(/Definitief IP/g, 'Final Plan')
        .replace(/Ontwerp Investeringsplan/g, 'Draft Investment Plan')
        .replace(/Ontwerp IP/g, 'Draft Plan')
        .replace(/Bijlagen /g, 'Appendices ')
        .replace(/Bijlage /g, 'Appendix ')
        .replace(/Tabel /g, 'Table ')
        .replace(/Paragraaf /g, 'Section ')
        .replace(/Fase 2 met CM/g, 'Phase 2 (with CM)')
        .replace(/Fase 1a/g, 'Phase 1a')
        .replace(/Fase 1/g, 'Phase 1')
        .replace(/Fase 0/g, 'Phase 0')
        .replace(/Koersvaste Middenweg/g, 'Central Pathway')
        .replace(/Eigen Vermogen/g, 'High Electrification Pathway')
        .replace(/Groepstransportovereenkomst/g, 'Group Transport Agreement')
        .replace(/Spitsstrook op het net/g, 'Peak-Lane N-1 Grid Exemption')
        .replace(/Blokstroom/g, 'Night-Block Power')
        .replace(/Maatschappelijk Prioriteren/g, 'Societal Queue Prioritization')
        .replace(/Eerder aanvragen/g, 'Early Municipal Bundling')
        .replace(/Grootverbruikers/g, 'Large-Scale Commercial Users')
        .replace(/Grootverbruiker/g, 'Large-Scale Commercial')
        .replace(/Grootverbruik/g, 'Large-Scale Connections')
        .replace(/grootverbruik/g, 'large-scale connections')
        .replace(/Kleinverbruikers/g, 'Small-Scale Customers')
        .replace(/Kleinverbruik/g, 'Small-Scale Connections')
        .replace(/kleinverbruik/g, 'small-scale connections')
        .replace(/Buurtaanpak/g, 'Neighborhood Reinforcement')
        .replace(/\bbuurten\b/g, 'neighborhoods')
        .replace(/[Mm]aakbaarheidsgat/g, 'deliverability gap')
        .replace(/\bnetopeningen\b/g, 'normally-open tie switches')
        .replace(/\bnetopening\b/g, 'open tie switch')
        .replace(/[Rr]egelstations/g, 'MV switching stations')
        .replace(/[Rr]egelstation/g, 'MV switching station')
        .replace(/E-ruimtes/g, 'MV/LV transformer houses')
        .replace(/E-ruimte/g, 'MV/LV transformer house')
        .replace(/10\/20-regel/g, '10/20 confidentiality rule')
        .replace(/Noord-Brabant/g, 'North Brabant')
        .replace(/Regio Noord/g, 'North Region')
        .replace(/Regio Zuid/g, 'South Region')
        .replace(/Private GDS/g, 'Private CDS')
        .replace(/\bGDS\b/g, 'CDS')
        .replace(/Jaarverslag/g, 'Annual Report')
        .replace(/peildatum/g, 'reference date')
        .replace(/Zienswijze/g, 'Consultation Filing')
        .replace(/aandachtsgebieden/g, 'winter watchlist areas')
        .replace(/Spookcongestie/g, 'Phantom Queue Congestion')
        .replace(/spookcongestie/g, 'phantom queue congestion')
        .replace(/Aansluitoffensief/g, 'Grid Connection Offensive')
        .replace(/Groengasboosters/g, 'Biomethane Compression Boosters')
        .replace(/Groengasbooster/g, 'Biomethane Compression Booster')
        .replace(/grijze weide/g, 'pre-built greenfield substation')
        .replace(/Regelbare Distributietransformatoren/g, 'On-Load Tap-Changing Distribution Transformers')
        .replace(/Regelbare Distributietransformator/g, 'On-Load Tap-Changing Distribution Transformer')
        .replace(/tijdsafhankelijke nettarieven/g, 'time-differentiated network tariffs')
        .replace(/HS\/MS/g, 'HV/MV')
        .replace(/MS\/LS/g, 'MV/LV')
        .replace(/Enexis MS/g, 'Enexis MV')
        .replace(/MS-T/g, 'MV-T')
        .replace(/MS-D/g, 'MV-D')
        .replace(/\bAfname\b/g, 'Demand')
        .replace(/\bafname\b/g, 'demand')
        .replace(/\bOpwek\b/g, 'Feed-In')
        .replace(/\bopwek\b/g, 'feed-in');
    }).join('');
  }

  function fmtClusterDomain(dom) {
    if (currentLangMode === 'nl') {
      const m = {
        Enexis_MS_Primary: 'Primair Enexis MS',
        Mixed_TenneT_HS_and_Enexis_MS: 'Gemengd TenneT HS + Enexis MS',
        Private_GDS_TenneT_Coupled: 'Particulier GDS + TenneT',
        TenneT_EHV_HS_Direct: 'Direct TenneT EHV/HS'
      };
      return m[dom] || String(dom || '').replaceAll('_', ' ');
    }
    if (currentLangMode === 'en') {
      const m = {
        Enexis_MS_Primary: 'Enexis MV Primary',
        Mixed_TenneT_HS_and_Enexis_MS: 'Mixed TenneT HV + Enexis MV',
        Private_GDS_TenneT_Coupled: 'Private CDS + TenneT Coupled',
        TenneT_EHV_HS_Direct: 'TenneT EHV/HV Direct'
      };
      return m[dom] || String(dom || '').replaceAll('_', ' ');
    }
    return String(dom || '').replaceAll('_', ' ');
  }

  function fmtGlossaryCat(cat) {
    if (currentLangMode === 'nl') {
      const m = {
        'Grid & Voltage': 'Net & Spanning',
        'Congestion & Planning': 'Congestie & Planning',
        'ACM & Market': 'ACM & Markt',
        'Physics & Assets': 'Fysica & Assets',
        'GIS & Industry': 'GIS & Industrie',
        'Dutch Grid Phrases': 'Nederlandse Netbegrippen'
      };
      return m[cat] || cat;
    }
    if (currentLangMode === 'en' && cat === 'Dutch Grid Phrases') {
      return 'Dutch Policy Concepts';
    }
    return cat;
  }

  function getLocalizedProvince(provName) {
    const base = PROVINCE_SUMMARIES[provName];
    if (!base) return null;
    if (currentLangMode === 'nl' && typeof I18N_BUNDLE !== 'undefined' && I18N_BUNDLE.provinces && I18N_BUNDLE.provinces.nl && I18N_BUNDLE.provinces.nl[provName]) {
      return { ...base, ...I18N_BUNDLE.provinces.nl[provName] };
    }
    if (currentLangMode === 'en' && typeof I18N_BUNDLE !== 'undefined' && I18N_BUNDLE.provinces && I18N_BUNDLE.provinces.en && I18N_BUNDLE.provinces.en[provName]) {
      return { ...base, ...I18N_BUNDLE.provinces.en[provName] };
    }
    return base;
  }

  function getLocalizedSolution(item) {
    if (!item) return null;
    if (currentLangMode === 'nl' && typeof I18N_BUNDLE !== 'undefined' && I18N_BUNDLE.solutions_nl && I18N_BUNDLE.solutions_nl[item.id]) {
      return { ...item, ...I18N_BUNDLE.solutions_nl[item.id], rawTier: item.tier };
    }
    if (currentLangMode === 'en') {
      return {
        ...item,
        rawTier: item.tier,
        domain: toPureEnText(item.domain),
        title: toPureEnText(item.title),
        mechanism: toPureEnText(item.mechanism),
        quantified_impact: toPureEnText(item.quantified_impact),
        target_bottleneck: toPureEnText(item.target_bottleneck),
        source_title: toPureEnText(item.source_title)
      };
    }
    return { ...item, rawTier: item.tier };
  }

  function getLocalizedAudit(item) {
    if (!item) return null;
    if (currentLangMode === 'nl' && typeof I18N_BUNDLE !== 'undefined' && I18N_BUNDLE.audit_nl && I18N_BUNDLE.audit_nl[item.id]) {
      return { ...item, ...I18N_BUNDLE.audit_nl[item.id] };
    }
    if (currentLangMode === 'en') {
      return {
        ...item,
        category: toPureEnText(item.category),
        claim: toPureEnText(item.claim),
        source_title: toPureEnText(item.source_title)
      };
    }
    return item;
  }

  function getLocalizedCluster(cl) {
    if (!cl) return null;
    if (currentLangMode === 'nl' && typeof I18N_BUNDLE !== 'undefined' && I18N_BUNDLE.clusters_nl && I18N_BUNDLE.clusters_nl[cl.name]) {
      return {
        ...cl,
        ...I18N_BUNDLE.clusters_nl[cl.name],
        method_note: I18N_BUNDLE.cluster_method_nl || cl.method_note
      };
    }
    if (currentLangMode === 'en') {
      return {
        ...cl,
        name: toPureEnText(cl.name),
        municipality: toPureEnText(cl.municipality),
        facilities: toPureEnText(cl.facilities),
        sector: toPureEnText(cl.sector),
        tier: toPureEnText(cl.tier),
        tech: toPureEnText(cl.tech),
        stations: toPureEnText(cl.stations),
        notes: toPureEnText(cl.notes),
        method_note: (typeof I18N_BUNDLE !== 'undefined' && I18N_BUNDLE.cluster_method_en) || toPureEnText(cl.method_note)
      };
    }
    return cl;
  }

  function getLocalizedSchema(dsKey) {
    const ds = DATASET_SCHEMAS[dsKey];
    if (!ds) return null;
    if (currentLangMode === 'nl' && typeof I18N_BUNDLE !== 'undefined' && I18N_BUNDLE.schemas_nl && I18N_BUNDLE.schemas_nl[dsKey]) {
      const nlS = I18N_BUNDLE.schemas_nl[dsKey];
      return {
        ...ds,
        title: nlS.title,
        record_granularity: nlS.granularity,
        reference_date: nlS.ref_date,
        primary_source: nlS.source,
        columns: ds.columns.map((c, idx) => ({
          ...c,
          description: nlS.cols[idx] || c.description,
          lineage: c.lineage.replace(/^Derived from /, 'Afgeleid uit ').replace(/^Audited /, 'Geverifieerde ')
        }))
      };
    }
    if (currentLangMode === 'en') {
      return {
        ...ds,
        title: toPureEnText(ds.title),
        record_granularity: toPureEnText(ds.record_granularity),
        reference_date: toPureEnText(ds.reference_date),
        primary_source: toPureEnText(ds.primary_source),
        columns: ds.columns.map(c => ({
          ...c,
          description: toPureEnText(c.description),
          lineage: toPureEnText(c.lineage)
        }))
      };
    }
    return ds;
  }

  function getGlossaryRegisterFields(g) {
    if (currentLangMode === 'nl') {
      return {
        primaryTerm: g.nl,
        secondaryTerm: g.en,
        definition: g.def_nl || g.def,
        where: g.where_nl || g.where
      };
    }
    if (currentLangMode === 'en') {
      return {
        primaryTerm: g.en,
        secondaryTerm: g.nl,
        definition: g.def_en || toPureEnText(g.def),
        where: g.where_en || toPureEnText(g.where)
      };
    }
    return {
      primaryTerm: g.ennl || `${g.nl} — ${g.en}`,
      secondaryTerm: g.en,
      definition: g.def_ennl || g.def,
      where: g.where
    };
  }

  // =========================================================================
  // D-44: DETERMINISTIC TIMER, RAF & TEMP LISTENER REGISTRY
  // =========================================================================
  const TimerRegistry = (() => {
    const timers = new Map();
    const intervals = new Map();
    const frames = new Map();
    const listeners = [];
    let seq = 0;

    function setTimer(fn, delayMs, scope = 'global') {
      if (typeof fn !== 'function') return 0;
      const id = ++seq;
      const handle = setTimeout(() => {
        timers.delete(id);
        fn();
      }, Math.max(0, Number(delayMs) || 0));
      timers.set(id, { handle, scope });
      return id;
    }

    function clearTimer(id) {
      const entry = timers.get(id);
      if (entry) {
        clearTimeout(entry.handle);
        timers.delete(id);
      }
    }

    function requestFrame(fn, scope = 'global') {
      if (typeof fn !== 'function') return 0;
      if (typeof window === 'undefined' || typeof window.requestAnimationFrame !== 'function') {
        fn(typeof performance !== 'undefined' ? performance.now() : Date.now());
        return 0;
      }
      const id = ++seq;
      const handle = window.requestAnimationFrame((ts) => {
        frames.delete(id);
        fn(ts);
      });
      frames.set(id, { handle, scope });
      return id;
    }

    function cancelFrame(id) {
      const entry = frames.get(id);
      if (entry && typeof window !== 'undefined' && typeof window.cancelAnimationFrame === 'function') {
        window.cancelAnimationFrame(entry.handle);
      }
      frames.delete(id);
    }

    function addTempListener(target, type, handler, options, scope = 'global') {
      if (!target || typeof target.addEventListener !== 'function') return () => {};
      target.addEventListener(type, handler, options);
      const rec = { target, type, handler, options, scope };
      listeners.push(rec);
      return () => {
        try { target.removeEventListener(type, handler, options); } catch (_) {}
        const idx = listeners.indexOf(rec);
        if (idx >= 0) listeners.splice(idx, 1);
      };
    }

    function clearScope(scope) {
      for (const [id, entry] of Array.from(timers.entries())) {
        if (entry.scope === scope) {
          clearTimeout(entry.handle);
          timers.delete(id);
        }
      }
      for (const [id, entry] of Array.from(intervals.entries())) {
        if (entry.scope === scope) {
          clearInterval(entry.handle);
          intervals.delete(id);
        }
      }
      for (const [id, entry] of Array.from(frames.entries())) {
        if (entry.scope === scope) {
          if (typeof window !== 'undefined' && typeof window.cancelAnimationFrame === 'function') {
            window.cancelAnimationFrame(entry.handle);
          }
          frames.delete(id);
        }
      }
      for (let i = listeners.length - 1; i >= 0; i--) {
        if (listeners[i].scope === scope) {
          const rec = listeners[i];
          try { rec.target.removeEventListener(rec.type, rec.handler, rec.options); } catch (_) {}
          listeners.splice(i, 1);
        }
      }
    }

    const teardownHooks = [];
    function onTeardown(fn) {
      if (typeof fn === 'function') teardownHooks.push(fn);
    }

    function teardownAll() {
      for (const entry of timers.values()) clearTimeout(entry.handle);
      timers.clear();
      for (const entry of intervals.values()) clearInterval(entry.handle);
      intervals.clear();
      if (typeof window !== 'undefined' && typeof window.cancelAnimationFrame === 'function') {
        for (const entry of frames.values()) window.cancelAnimationFrame(entry.handle);
      }
      frames.clear();
      while (listeners.length) {
        const rec = listeners.pop();
        try { rec.target.removeEventListener(rec.type, rec.handler, rec.options); } catch (_) {}
      }
      teardownHooks.forEach(fn => { try { fn(); } catch (_) {} });
    }

    function activeCount() {
      return timers.size + intervals.size + frames.size + listeners.length;
    }

    return { setTimer, clearTimer, requestFrame, cancelFrame, addTempListener, clearScope, teardownAll, onTeardown, activeCount };
  })();

  // =========================================================================
  // D-43: MONOTONIC ASYNC REQUEST-ID RACE GUARD
  // =========================================================================
  const AsyncGuard = (() => {
    const state = { latestReqId: 0, channels: Object.create(null) };
    return {
      state,
      next(channel = 'default') {
        const reqId = ++state.latestReqId;
        state.channels[channel] = reqId;
        return reqId;
      },
      isCurrent(reqId, channel = 'default') {
        return state.channels[channel] === reqId;
      }
    };
  })();

  // =========================================================================
  // D-01 & D-46: CENTRALIZED MOTION ADAPTER & WCAG 2.3.3 canAnimate() GUARD
  // =========================================================================
  const SPRING_DEFAULT = Object.freeze({ type: 'spring', stiffness: 290, damping: 24, mass: 1 });
  const SPRING_SNAPPY  = Object.freeze({ type: 'spring', stiffness: 390, damping: 28, mass: 0.9 });
  const SPRING_POP     = Object.freeze({ type: 'spring', stiffness: 420, damping: 18, mass: 0.85 });

  function canAnimate() {
    if (typeof window === 'undefined' || typeof document === 'undefined') return false;
    if (window.__FORCE_REDUCED_MOTION__ === true) return false;
    if (document.documentElement && document.documentElement.getAttribute('data-reduced-motion') === 'true') {
      return false;
    }
    if (typeof window.matchMedia === 'function') {
      try {
        const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
        if (mq && mq.matches) return false;
      } catch (_) {}
    }
    return typeof window.requestAnimationFrame === 'function';
  }

  function resolveElements(target) {
    if (!target) return [];
    if (typeof target === 'string') {
      if (typeof document === 'undefined' || !document.querySelectorAll) return [];
      return Array.from(document.querySelectorAll(target));
    }
    if (Array.isArray(target)) return target.filter(Boolean);
    if (typeof NodeList !== 'undefined' && target instanceof NodeList) return Array.from(target);
    if (typeof target === 'object' && target.nodeType === 1) return [target];
    return [];
  }

  function finalKeyframeVal(v) {
    return Array.isArray(v) ? v[v.length - 1] : v;
  }

  function startKeyframeVal(v, fallback) {
    return Array.isArray(v) && v.length > 0 ? v[0] : fallback;
  }

  function evalUnderdampedSpring(tSec, stiffness = 290, damping = 24, mass = 1) {
    if (tSec <= 0) return 0;
    const w0 = Math.sqrt(stiffness / mass);
    const zeta = damping / (2 * Math.sqrt(stiffness * mass));
    if (zeta < 1) {
      const wd = w0 * Math.sqrt(1 - zeta * zeta);
      const env = Math.exp(-zeta * w0 * tSec);
      return 1 - env * (Math.cos(wd * tSec) + ((zeta * w0) / wd) * Math.sin(wd * tSec));
    }
    const env = Math.exp(-w0 * tSec);
    return 1 - env * (1 + w0 * tSec);
  }

  function composeGpuTransform(tx, ty, sc) {
    const x = Math.abs(tx) < 0.01 ? 0 : tx;
    const y = Math.abs(ty) < 0.01 ? 0 : ty;
    const s = Math.abs(sc - 1) < 0.001 ? 1 : sc;
    if (x === 0 && y === 0 && s === 1) return '';
    return `translate3d(${x.toFixed(2)}px, ${y.toFixed(2)}px, 0) scale(${s.toFixed(4)})`;
  }

  function applyFinalStaticState(els, keyframes) {
    if (!keyframes || typeof keyframes !== 'object') return;
    els.forEach(el => {
      if (!el || !el.style) return;
      if ('opacity' in keyframes) el.style.opacity = String(finalKeyframeVal(keyframes.opacity));
      if ('width' in keyframes) el.style.width = typeof finalKeyframeVal(keyframes.width) === 'number' ? `${finalKeyframeVal(keyframes.width)}px` : String(finalKeyframeVal(keyframes.width));
      if ('height' in keyframes) el.style.height = typeof finalKeyframeVal(keyframes.height) === 'number' ? `${finalKeyframeVal(keyframes.height)}px` : String(finalKeyframeVal(keyframes.height));
      const fx = 'x' in keyframes ? Number(finalKeyframeVal(keyframes.x)) : 0;
      const fy = 'y' in keyframes ? Number(finalKeyframeVal(keyframes.y)) : 0;
      const fs = 'scale' in keyframes ? Number(finalKeyframeVal(keyframes.scale)) : 1;
      if ('x' in keyframes || 'y' in keyframes || 'scale' in keyframes) {
        el.style.transform = composeGpuTransform(fx, fy, fs);
      }
      el.style.willChange = '';
    });
  }

  const RawMotion = (typeof window !== 'undefined' && window.Motion) ? window.Motion : null;

  const M = (() => {
    const isFramerMotion = Boolean(RawMotion && typeof RawMotion.animate === 'function');
    const version = (RawMotion && RawMotion.version) ? String(RawMotion.version) : 'builtin-spring';
    const activeMotionSet = new Set();
    const activeElScopeMap = new WeakMap();

    function stopAll() {
      for (const ctrl of Array.from(activeMotionSet)) {
        try { if (ctrl && typeof ctrl.stop === 'function') ctrl.stop(); } catch (_) {}
      }
      activeMotionSet.clear();
    }
    TimerRegistry.onTeardown(stopAll);

    function clamp(min, max, v) {
      if (RawMotion && typeof RawMotion.clamp === 'function') return RawMotion.clamp(min, max, v);
      return Math.min(max, Math.max(min, v));
    }

    function transform(value, inputRange, outputRange) {
      if (RawMotion && typeof RawMotion.transform === 'function') {
        try { return RawMotion.transform(value, inputRange, outputRange); } catch (_) {}
      }
      if (!Array.isArray(inputRange) || !Array.isArray(outputRange) || inputRange.length < 2) return outputRange[0] || 0;
      const n = Math.min(inputRange.length, outputRange.length);
      if (value <= inputRange[0]) return outputRange[0];
      if (value >= inputRange[n - 1]) return outputRange[n - 1];
      for (let i = 0; i < n - 1; i++) {
        const a = inputRange[i], b = inputRange[i + 1];
        if (value >= a && value <= b) {
          const t = b === a ? 0 : (value - a) / (b - a);
          return outputRange[i] + t * (outputRange[i + 1] - outputRange[i]);
        }
      }
      return outputRange[n - 1];
    }

    function stagger(step = 0.035, opts = {}) {
      const startDelay = Number(opts.startDelay ?? opts.start ?? 0);
      if (RawMotion && typeof RawMotion.stagger === 'function') {
        try { return RawMotion.stagger(step, { ...opts, startDelay }); } catch (_) {}
      }
      return (index) => startDelay + index * step;
    }

    function spring(opts = {}) {
      if (RawMotion && typeof RawMotion.spring === 'function') {
        try { return RawMotion.spring(opts); } catch (_) {}
      }
      return {
        next(tMs) {
          const kfs = Array.isArray(opts.keyframes) ? opts.keyframes : [0, 1];
          const p = evalUnderdampedSpring(tMs / 1000, opts.stiffness || 290, opts.damping || 24, opts.mass || 1);
          return { done: tMs >= 900, value: kfs[0] + (kfs[kfs.length - 1] - kfs[0]) * p };
        }
      };
    }

    function hover(target, onHoverStart) {
      if (!canAnimate() || typeof onHoverStart !== 'function') return () => {};
      if (RawMotion && typeof RawMotion.hover === 'function' && typeof Element !== 'undefined') {
        try {
          const cancel = RawMotion.hover(target, onHoverStart);
          return typeof cancel === 'function' ? cancel : () => {};
        } catch (_) {}
      }
      return () => {};
    }

    function press(target, onPressStart) {
      if (!canAnimate() || typeof onPressStart !== 'function') return () => {};
      if (RawMotion && typeof RawMotion.press === 'function' && typeof Element !== 'undefined') {
        try {
          const cancel = RawMotion.press(target, onPressStart);
          return typeof cancel === 'function' ? cancel : () => {};
        } catch (_) {}
      }
      return () => {};
    }

    function animate(target, keyframes, opts = {}) {
      // Numeric interpolation overload: M.animate(from, to, { onUpdate, duration, ... })
      if (typeof target === 'number' && typeof keyframes === 'number') {
        const from = target, to = keyframes;
        const cfg = opts || {};
        const onUpdate = typeof cfg.onUpdate === 'function' ? cfg.onUpdate : () => {};
        const onComplete = typeof cfg.onComplete === 'function' ? cfg.onComplete : () => {};
        if (!canAnimate() || Math.abs(to - from) < 1e-9) {
          onUpdate(to);
          onComplete();
          return { stop() {}, finished: Promise.resolve() };
        }
        if (RawMotion && typeof RawMotion.animate === 'function' && typeof Element !== 'undefined') {
          try {
            const { scope: _sc, onComplete: _oc, ...fmNumOpts } = cfg;
            const ctrl = RawMotion.animate(from, to, {
              type: cfg.type || 'spring',
              stiffness: cfg.stiffness || 310,
              damping: cfg.damping || 26,
              mass: cfg.mass || 0.9,
              duration: cfg.duration || 0.38,
              ...fmNumOpts,
              onUpdate
            });
            activeMotionSet.add(ctrl);
            const done = ctrl && ctrl.finished ? Promise.resolve(ctrl.finished) : Promise.resolve();
            done.finally(() => {
              activeMotionSet.delete(ctrl);
              onComplete();
            });
            return {
              stop() { activeMotionSet.delete(ctrl); if (ctrl && typeof ctrl.stop === 'function') ctrl.stop(); },
              finished: done
            };
          } catch (_) {}
        }
        const durMs = Math.max(80, (Number(cfg.duration) || 0.42) * 1000);
        const startTs = typeof performance !== 'undefined' ? performance.now() : Date.now();
        let stopped = false;
        let frameId = 0;
        let resolveDone;
        const finished = new Promise(res => { resolveDone = res; });
        const stepFn = (now) => {
          if (stopped) return;
          const elapsed = Math.max(0, now - startTs);
          const p = Math.min(1, elapsed / durMs);
          const eased = cfg.type === 'spring'
            ? evalUnderdampedSpring(elapsed / 1000, cfg.stiffness || 290, cfg.damping || 24, cfg.mass || 1)
            : (1 - Math.pow(1 - p, 3));
          onUpdate(p >= 1 ? to : (from + (to - from) * eased));
          if (p < 1) {
            frameId = TimerRegistry.requestFrame(stepFn, cfg.scope || 'counter');
          } else {
            onComplete();
            resolveDone();
          }
        };
        frameId = TimerRegistry.requestFrame(stepFn, cfg.scope || 'counter');
        return {
          stop() { stopped = true; TimerRegistry.cancelFrame(frameId); resolveDone(); },
          finished
        };
      }

      const els = resolveElements(target);
      const onComplete = typeof opts.onComplete === 'function' ? opts.onComplete : null;
      if (!els.length) {
        if (onComplete) onComplete();
        return { stop() {}, finished: Promise.resolve() };
      }

      if (!canAnimate()) {
        applyFinalStaticState(els, keyframes);
        if (onComplete) onComplete();
        return { stop() {}, finished: Promise.resolve() };
      }

      const scopeKey = opts.scope || 'motion';
      els.forEach(el => {
        const map = activeElScopeMap.get(el);
        if (map && map[scopeKey]) {
          try { map[scopeKey].stop(); } catch (_) {}
          delete map[scopeKey];
        }
      });

      if (RawMotion && typeof RawMotion.animate === 'function' && typeof Element !== 'undefined' && els[0] instanceof Element) {
        try {
          const { scope: _timerScope, onComplete: _userDone, ...fmOpts } = opts;
          els.forEach(el => { if (el.style) el.style.willChange = 'transform, opacity'; });
          const ctrl = RawMotion.animate(els, keyframes, fmOpts);
          activeMotionSet.add(ctrl);
          els.forEach(el => {
            let map = activeElScopeMap.get(el);
            if (!map) { map = Object.create(null); activeElScopeMap.set(el, map); }
            map[scopeKey] = ctrl;
          });
          const done = ctrl && ctrl.finished ? Promise.resolve(ctrl.finished) : Promise.resolve();
          done.finally(() => {
            activeMotionSet.delete(ctrl);
            els.forEach(el => {
              if (el.style) el.style.willChange = '';
              const map = activeElScopeMap.get(el);
              if (map && map[scopeKey] === ctrl) delete map[scopeKey];
            });
            if (onComplete) onComplete();
          });
          return {
            stop: () => {
              activeMotionSet.delete(ctrl);
              if (ctrl && typeof ctrl.stop === 'function') ctrl.stop();
            },
            finished: done
          };
        } catch (_) {}
      }

      // Self-contained GPU spring / keyframe choreographer (zero external CDN)
      const isSpring = (opts.type || 'spring') === 'spring' && !Array.isArray(keyframes.x && keyframes.x.length > 2 ? keyframes.x : null);
      const durMs = opts.duration ? opts.duration * 1000 : (isSpring ? 460 : 280);
      const delayFn = typeof opts.delay === 'function' ? opts.delay : (() => (Number(opts.delay) || 0));
      const scope = opts.scope || 'motion';
      const startTs = typeof performance !== 'undefined' ? performance.now() : Date.now();
      let stopped = false;
      let frameId = 0;
      let resolveDone;
      const finished = new Promise(res => { resolveDone = res; });

      // Prepare per-element keyframe endpoints & apply initial frame immediately to prevent stagger FOUC (D-46)
      const useSpInit = (opts.type || 'spring') === 'spring';
      const states = els.map((el, idx) => {
        const stObj = {
          el,
          delayMs: Math.max(0, delayFn(idx, els.length) * 1000),
          op0: 'opacity' in keyframes ? Number(startKeyframeVal(keyframes.opacity, parseFloat(el.style.opacity || '1'))) : null,
          op1: 'opacity' in keyframes ? Number(finalKeyframeVal(keyframes.opacity)) : null,
          xArr: Array.isArray(keyframes.x) ? keyframes.x.map(Number) : ('x' in keyframes ? [0, Number(keyframes.x)] : null),
          yArr: Array.isArray(keyframes.y) ? keyframes.y.map(Number) : ('y' in keyframes ? [0, Number(keyframes.y)] : null),
          sArr: Array.isArray(keyframes.scale) ? keyframes.scale.map(Number) : ('scale' in keyframes ? [1, Number(keyframes.scale)] : null),
          w0: Array.isArray(keyframes.width) ? Number(keyframes.width[0]) : null,
          w1: 'width' in keyframes ? Number(finalKeyframeVal(keyframes.width)) : null,
          h0: Array.isArray(keyframes.height) ? Number(keyframes.height[0]) : null,
          h1: 'height' in keyframes ? Number(finalKeyframeVal(keyframes.height)) : null
        };
        if (el.style) {
          el.style.willChange = 'transform, opacity';
          if (stObj.op0 !== null) el.style.opacity = stObj.op0.toFixed(3);
          if (stObj.xArr || stObj.yArr || stObj.sArr) {
            const tx0 = stObj.xArr ? stObj.xArr[0] : 0;
            const ty0 = stObj.yArr ? stObj.yArr[0] : 0;
            const sc0 = stObj.sArr ? stObj.sArr[0] : 1;
            el.style.transform = composeGpuTransform(tx0, ty0, sc0);
          }
        }
        return stObj;
      });

      function sampleArray(arr, p, springVal, useSpring) {
        if (!arr) return null;
        if (arr.length === 2 && useSpring) {
          return arr[0] + (arr[1] - arr[0]) * springVal;
        }
        const scaled = clamp(0, 1, p) * (arr.length - 1);
        const idx = Math.min(arr.length - 2, Math.floor(scaled));
        const frac = scaled - idx;
        return arr[idx] + (arr[idx + 1] - arr[idx]) * frac;
      }

      const tick = (now) => {
        if (stopped) return;
        let allDone = true;
        for (const st of states) {
          const localMs = now - startTs - st.delayMs;
          if (localMs < 0) {
            allDone = false;
            continue;
          }
          const p = Math.min(1, localMs / durMs);
          if (p < 1) allDone = false;
          const sp = evalUnderdampedSpring(localMs / 1000, opts.stiffness || 290, opts.damping || 24, opts.mass || 1);
          const easeP = 1 - Math.pow(1 - p, 3);
          const k = (opts.type || 'spring') === 'spring' ? sp : easeP;

          if (st.op0 !== null) {
            const op = p >= 1 ? st.op1 : clamp(0, 1, st.op0 + (st.op1 - st.op0) * easeP);
            st.el.style.opacity = op.toFixed(3);
          }
          if (st.w0 !== null && st.w1 !== null) {
            st.el.style.width = `${(p >= 1 ? st.w1 : st.w0 + (st.w1 - st.w0) * k).toFixed(1)}px`;
          }
          if (st.h0 !== null && st.h1 !== null) {
            st.el.style.height = `${(p >= 1 ? st.h1 : st.h0 + (st.h1 - st.h0) * k).toFixed(1)}px`;
          }
          if (st.xArr || st.yArr || st.sArr) {
            const useSp = (opts.type || 'spring') === 'spring';
            const tx = st.xArr ? (p >= 1 ? st.xArr[st.xArr.length - 1] : sampleArray(st.xArr, p, sp, useSp && st.xArr.length === 2)) : 0;
            const ty = st.yArr ? (p >= 1 ? st.yArr[st.yArr.length - 1] : sampleArray(st.yArr, p, sp, useSp && st.yArr.length === 2)) : 0;
            const sc = st.sArr ? (p >= 1 ? st.sArr[st.sArr.length - 1] : sampleArray(st.sArr, p, sp, useSp && st.sArr.length === 2)) : 1;
            st.el.style.transform = composeGpuTransform(tx, ty, sc);
          }
        }

        if (!allDone) {
          frameId = TimerRegistry.requestFrame(tick, scope);
        } else {
          applyFinalStaticState(els, keyframes);
          if (onComplete) onComplete();
          resolveDone();
        }
      };

      frameId = TimerRegistry.requestFrame(tick, scope);
      return {
        stop() {
          stopped = true;
          TimerRegistry.cancelFrame(frameId);
          applyFinalStaticState(els, keyframes);
          resolveDone();
        },
        finished
      };
    }

    // D-03: Viewport-Aware Scroll Reveal (latched once revealed so upward scroll never flickers)
    const revealedWeak = new WeakSet();
    function inView(target, callback, opts = { amount: 0.15 }) {
      const els = resolveElements(target);
      if (!els.length) return () => {};
      if (!canAnimate() || typeof IntersectionObserver !== 'function') {
        els.forEach(el => {
          if (!revealedWeak.has(el)) {
            revealedWeak.add(el);
            el.setAttribute('data-revealed', 'true');
            callback(el);
          }
        });
        return () => {};
      }
      if (RawMotion && typeof RawMotion.inView === 'function' && typeof Element !== 'undefined' && els[0] instanceof Element) {
        try {
          const stopInView = RawMotion.inView(els, (targetEl, entry) => {
            if (!revealedWeak.has(targetEl)) {
              revealedWeak.add(targetEl);
              targetEl.setAttribute('data-revealed', 'true');
              callback(targetEl, entry);
            }
          }, { amount: opts.amount || 0.15 });
          return typeof stopInView === 'function' ? stopInView : () => {};
        } catch (_) {}
      }
      const io = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting && !revealedWeak.has(entry.target)) {
            revealedWeak.add(entry.target);
            entry.target.setAttribute('data-revealed', 'true');
            io.unobserve(entry.target);
            callback(entry.target);
          }
        });
      }, { threshold: opts.amount || 0.15 });
      els.forEach(el => {
        if (!revealedWeak.has(el)) io.observe(el);
      });
      return () => io.disconnect();
    }

    // D-04: Scroll Progress Driver
    function scroll(callback) {
      if (typeof window === 'undefined' || typeof document === 'undefined') return () => {};
      if (RawMotion && typeof RawMotion.scroll === 'function' && typeof Element !== 'undefined' && document.scrollingElement) {
        try {
          const stopScroll = RawMotion.scroll((prog, info) => {
            callback(clamp(0, 1, Number(prog) || 0), info);
          });
          if (typeof stopScroll === 'function') {
            TimerRegistry.onTeardown(stopScroll);
            return stopScroll;
          }
        } catch (_) {}
      }
      let ticking = false;
      const update = () => {
        ticking = false;
        const doc = document.documentElement;
        const maxScroll = Math.max(1, (doc.scrollHeight || 1) - (window.innerHeight || doc.clientHeight || 1));
        const current = window.scrollY || doc.scrollTop || 0;
        callback(clamp(0, 1, current / maxScroll));
      };
      const onScroll = () => {
        if (!ticking) {
          ticking = true;
          TimerRegistry.requestFrame(update, 'scroll-ribbon');
        }
      };
      window.addEventListener('scroll', onScroll, { passive: true });
      window.addEventListener('resize', onScroll, { passive: true });
      update();
      return () => {
        window.removeEventListener('scroll', onScroll);
        window.removeEventListener('resize', onScroll);
      };
    }

    return {
      isFramerMotion,
      version,
      canAnimate,
      animate,
      spring,
      stagger,
      inView,
      scroll,
      hover,
      press,
      transform,
      clamp,
      stopAll,
      presets: { SPRING_DEFAULT, SPRING_SNAPPY, SPRING_POP }
    };
  })();

  // =========================================================================
  // D-02, D-05, D-06, D-08, D-09, D-10: CHOREOGRAPHY PRIMITIVES
  // =========================================================================
  function cascadeReveal(selectorOrEls, scope = 'cascade') {
    const els = resolveElements(selectorOrEls).slice(0, 18);
    if (!els.length) return;
    M.animate(
      els,
      { opacity: [0.65, 1], y: [10, 0], scale: [0.99, 1] },
      { ...SPRING_DEFAULT, delay: M.stagger(0.03), scope }
    );
  }

  // D-05: Shared-Layout Sliding Active Pill (FLIP Glider)
  const gliderCache = new Map();
  function syncFlipGlider(groupIdOrEl, immediate = false) {
    const group = typeof groupIdOrEl === 'string'
      ? document.querySelector(`[data-flip-group="${groupIdOrEl}"]`)
      : groupIdOrEl;
    if (!group) return;
    let glider = group.querySelector(':scope > .flip-glider');
    if (!glider) {
      glider = document.createElement('span');
      glider.className = 'flip-glider';
      glider.setAttribute('aria-hidden', 'true');
      group.insertBefore(glider, group.firstChild);
    }
    const activeBtn = group.querySelector('[aria-selected="true"], .btn-chip.active, .section-jump-btn.active');
    if (!activeBtn) {
      glider.style.opacity = '0';
      return;
    }
    const nextBox = {
      x: activeBtn.offsetLeft || 0,
      y: activeBtn.offsetTop || 0,
      w: activeBtn.offsetWidth || 0,
      h: activeBtn.offsetHeight || 0
    };
    if (nextBox.w <= 0 || nextBox.h <= 0) {
      // Headless VM or hidden tab fallback: mark ready cleanly without broken zero-px animation
      gliderCache.set(group, nextBox);
      return;
    }
    const prevBox = gliderCache.get(group) || nextBox;
    gliderCache.set(group, nextBox);
    group.classList.add('glider-ready');
    glider.style.opacity = '1';

    if (immediate || !canAnimate() || (prevBox.x === nextBox.x && prevBox.y === nextBox.y && prevBox.w === nextBox.w)) {
      glider.style.width = `${nextBox.w}px`;
      glider.style.height = `${nextBox.h}px`;
      glider.style.transform = `translate3d(${nextBox.x}px, ${nextBox.y}px, 0)`;
      return;
    }

    M.animate(
      glider,
      {
        x: [prevBox.x, nextBox.x],
        y: [prevBox.y, nextBox.y],
        width: [prevBox.w, nextBox.w],
        height: [prevBox.h, nextBox.h]
      },
      { ...SPRING_SNAPPY, scope: 'glider' }
    );
  }

  function syncAllFlipGliders(immediate = false) {
    document.querySelectorAll('[data-flip-group]').forEach(g => syncFlipGlider(g, immediate));
  }

  // D-06: Tactile Button Press & Action Confirmation Pop
  function triggerTactilePress(el) {
    if (!el || !canAnimate()) return;
    M.animate(el, { scale: [1, 0.96, 1] }, { duration: 0.16, type: 'tween', scope: 'press' });
  }

  function triggerConfirmPop(el) {
    if (!el) return;
    M.animate(el, { scale: [1, 1.24, 0.94, 1] }, { duration: 0.34, type: 'tween', scope: 'pop' });
  }

  // D-09: Invalid-Input & Boundary Horizontal Micro-Shake
  function triggerMicroShake(el) {
    if (!el) return;
    if (canAnimate()) {
      M.animate(el, { x: [0, -5, 5, -3, 3, 0] }, { duration: 0.32, type: 'tween', scope: 'shake' });
    } else if (el.classList) {
      el.classList.remove('is-shaking');
      el.classList.add('is-shaking');
      TimerRegistry.setTimer(() => el.classList.remove('is-shaking'), 320, 'shake');
    }
  }

  // D-10: Smooth Animated Numeric Counters
  function animateCounter(el, targetVal, formatFn) {
    if (!el) return;
    const prev = el.dataset && el.dataset.numVal !== undefined ? parseFloat(el.dataset.numVal) : targetVal;
    if (el.dataset) el.dataset.numVal = String(targetVal);
    M.animate(prev, targetVal, {
      duration: 0.38,
      type: 'tween',
      scope: 'counter',
      onUpdate(val) {
        el.textContent = formatFn ? formatFn(val) : Math.round(val).toLocaleString();
      }
    });
  }

  // =========================================================================
  // D-31 & D-17: 5-THEME STUDIO ENGINE + SHORT-PRESS CYCLE / 420ms LONG-PRESS
  // =========================================================================
  const STUDIO_THEMES = Object.freeze([
    { id: 'academic-light', mode: 'light', label: 'Editorial Daylight', swatch: '#1d4ed8', bg: '#f6f8fa', desc: 'Clean white & slate institutional report surface' },
    { id: 'solar-paper',    mode: 'light', label: 'Archival Warm Paper', swatch: '#1e40af', bg: '#f5f2eb', desc: 'Low-glare warm ivory paper for extended reading' },
    { id: 'control-dark',   mode: 'dark',  label: 'Graphite Slate',     swatch: '#3b82f6', bg: '#111317', desc: 'Calm neutral charcoal surface without glare' },
    { id: 'nordic-slate',   mode: 'dark',  label: 'Architectural Navy', swatch: '#60a5fa', bg: '#0f1621', desc: 'Deep muted slate tailored for technical schematics' },
    { id: 'midnight-oled',  mode: 'dark',  label: 'Carbon Contrast',    swatch: '#60a5fa', bg: '#0a0b0e', desc: 'Deep carbon dark theme for high-contrast displays' }
  ]);

  let currentStudioTheme = 'academic-light';

  function applyStudioTheme(themeId, silent = false) {
    const found = STUDIO_THEMES.find(t => t.id === themeId) || STUDIO_THEMES[0];
    currentStudioTheme = found.id;
    const root = document.documentElement;
    root.setAttribute('data-studio-theme', found.id);
    root.setAttribute('data-studio-mode', found.mode);
    if (found.mode === 'light') {
      root.setAttribute('data-theme', 'light');
    } else {
      root.removeAttribute('data-theme');
    }
    const metaScheme = document.getElementById('meta-color-scheme');
    if (metaScheme) metaScheme.setAttribute('content', found.mode === 'light' ? 'light dark' : 'dark light');

    const btn = document.getElementById('theme-toggle-btn');
    if (btn) {
      btn.innerHTML = `<span class="ellipsis-guard" style="max-width:124px;">${found.label}</span>`;
      btn.setAttribute('title', `Active Theme: ${found.label} (${found.mode}). Short-click to cycle • Hold 420ms for Theme Gallery (Shortcut: T)`);
    }

    document.querySelectorAll('[data-theme-option]').forEach(card => {
      const active = card.getAttribute('data-theme-option') === found.id;
      card.setAttribute('aria-checked', active ? 'true' : 'false');
      card.setAttribute('tabindex', active ? '0' : '-1');
    });

    try {
      if (typeof localStorage !== 'undefined') localStorage.setItem('enexis_studio_theme', found.id);
    } catch (_) {}
    if (!silent && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
      window.__enexisSyncPrefs(found.id, currentLangMode);
    }

    syncFaviconAndTitle();
    syncStateToUrl();
    if (!silent) {
      showRichToast({
        title: `Theme: ${found.label}`,
        detail: `${found.mode.toUpperCase()} mode • Persisted locally`,
        swatchColor: found.swatch,
        badge: 'THEME'
      });
    }
  }

  function cycleStudioTheme() {
    const idx = STUDIO_THEMES.findIndex(t => t.id === currentStudioTheme);
    const next = STUDIO_THEMES[(idx + 1) % STUDIO_THEMES.length];
    applyStudioTheme(next.id, false);
  }

  // Backward-compatible toggleTheme() verified by Gate 5
  function toggleTheme() {
    cycleStudioTheme();
  }

  // =========================================================================
  // RUNTIME LANGUAGE SWITCHER (`nl` | `en` | `en-nl`) & 3-MODE GLOSSARY COMPARE
  // =========================================================================
  function applyLanguageMode(mode, silent = false) {
    const nextMode = LANG_MODES.includes(mode) ? mode : 'en-nl';
    currentLangMode = nextMode;

    if (typeof document !== 'undefined' && document.documentElement) {
      document.documentElement.setAttribute('lang', nextMode === 'nl' ? 'nl' : 'en');
      document.documentElement.setAttribute('data-lang-mode', nextMode);
    }

    LANG_MODES.forEach(m => {
      const btn = document.getElementById('lang-btn-' + m);
      if (btn) {
        const isAct = m === nextMode;
        btn.classList.toggle('active', isAct);
        btn.setAttribute('aria-pressed', isAct ? 'true' : 'false');
        btn.setAttribute('tabindex', isAct ? '0' : '-1');
      }
    });

    if (typeof I18N_BUNDLE !== 'undefined' && I18N_BUNDLE && I18N_BUNDLE.ui) {
      const dict = I18N_BUNDLE.ui[nextMode] || I18N_BUNDLE.ui['en-nl'];
      if (dict && typeof document !== 'undefined') {
        document.querySelectorAll('[data-i18n]').forEach(el => {
          const k = el.getAttribute('data-i18n');
          if (k && Object.prototype.hasOwnProperty.call(dict, k)) el.textContent = dict[k];
        });
        document.querySelectorAll('[data-i18n-html]').forEach(el => {
          const k = el.getAttribute('data-i18n-html');
          if (k && Object.prototype.hasOwnProperty.call(dict, k)) el.innerHTML = dict[k];
        });
        document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
          const k = el.getAttribute('data-i18n-placeholder');
          if (k && Object.prototype.hasOwnProperty.call(dict, k)) el.setAttribute('placeholder', dict[k]);
        });
      }
    }

    const diagBtn = document.getElementById('diagnostic-switch-btn');
    if (diagBtn) {
      const dMode = workspaceState.diagnosticMode;
      diagBtn.textContent = dMode === 'off' ? tUi('inspectOff', 'Inspect: Off')
        : (dMode === 'luminance' ? tUi('inspectContrast', 'Inspect: Contrast') : tUi('inspectGrid', 'Inspect: Grid'));
    }

    const cmpBtn = document.getElementById('glossary-compare-btn');
    if (cmpBtn) {
      cmpBtn.textContent = glossaryCompareAll
        ? tUi('btnGlosCompareActive', '\u2713 3-Mode Comparison Active')
        : tUi('btnGlosCompare', '\u21c4 Compare All 3 Modes');
      cmpBtn.classList.toggle('active', glossaryCompareAll);
      cmpBtn.setAttribute('aria-pressed', glossaryCompareAll ? 'true' : 'false');
    }

    if (typeof syncTopicNavigation === 'function') syncTopicNavigation();
    if (typeof populateQuickJump === 'function') populateQuickJump();
    if (typeof renderMapNodes === 'function') renderMapNodes();
    if (selectedItem && selectedItem.type === 'province' && typeof selectProvince === 'function') {
      selectProvince(selectedItem.id, true);
    } else if (selectedItem && selectedItem.type === 'station' && typeof selectStation === 'function') {
      selectStation(selectedItem.id, true);
    } else if (selectedItem && selectedItem.type === 'cluster' && typeof selectCluster === 'function') {
      selectCluster(selectedItem.id, true);
    }
    if (typeof runLiveDistFlow === 'function') runLiveDistFlow();
    if (typeof renderTopStationsByYear === 'function') renderTopStationsByYear(activeHorizonYear || 2026);
    if (typeof renderClusterTable === 'function') renderClusterTable();
    if (typeof renderStationTable === 'function') renderStationTable();
    if (typeof renderSchemaTab === 'function') renderSchemaTab();
    if (typeof renderSolutionsTab === 'function') renderSolutionsTab();
    if (typeof renderAuditLedger === 'function') renderAuditLedger();
    if (typeof renderGlossaryTab === 'function') renderGlossaryTab();
    if (typeof renderMarketTab === 'function') renderMarketTab();
    if (typeof renderCongestionCardsAndLedger === 'function') renderCongestionCardsAndLedger(currentLangMode);

    try {
      if (typeof localStorage !== 'undefined') localStorage.setItem('enexis_lang_mode', nextMode);
    } catch (_) {}
    if (!silent && typeof window !== 'undefined' && typeof window.__enexisSyncPrefs === 'function') {
      window.__enexisSyncPrefs(currentStudioTheme, nextMode);
    }

    syncAllFlipGliders(true);
    syncFaviconAndTitle();
    syncStateToUrl();

    if (!silent) {
      const descMap = {
        'nl': 'Volledige Nederlandse net- en reguleringsterminologie geactiveerd',
        'en': 'Pure international power-systems English (Dutch jargon translated)',
        'en-nl': 'International English prose with authoritative Dutch domain terms preserved'
      };
      showRichToast({
        title: `${tUi('modeBadge', nextMode.toUpperCase())}`,
        detail: descMap[nextMode] || '',
        swatchColor: '#1d4ed8',
        badge: 'LANG'
      });
    }
    return currentLangMode;
  }

  function cycleLanguageMode() {
    const order = ['en-nl', 'nl', 'en'];
    const idx = order.indexOf(currentLangMode);
    const next = order[(idx + 1) % order.length];
    return applyLanguageMode(next, false);
  }

  function toggleGlossaryCompare() {
    glossaryCompareAll = !glossaryCompareAll;
    const cmpBtn = document.getElementById('glossary-compare-btn');
    if (cmpBtn) {
      cmpBtn.classList.toggle('active', glossaryCompareAll);
      cmpBtn.setAttribute('aria-pressed', glossaryCompareAll ? 'true' : 'false');
      cmpBtn.textContent = glossaryCompareAll
        ? tUi('btnGlosCompareActive', '\u2713 3-Mode Comparison Active')
        : tUi('btnGlosCompare', '\u21c4 Compare All 3 Modes');
      triggerConfirmPop(cmpBtn);
    }
    if (typeof renderGlossaryTab === 'function') renderGlossaryTab();
    return glossaryCompareAll;
  }

  // =========================================================================
  // D-21: CONTEXT-AWARE RICH TOAST NOTIFICATIONS (aria-live="polite")
  // =========================================================================
  let activeToastTimer = 0;
  function showRichToast({ title, detail = '', swatchColor = '#38bdf8', badge = 'INFO', undoLabel = '', onUndo = null }) {
    const stack = document.getElementById('toast-stack');
    if (!stack) return;
    TimerRegistry.clearTimer(activeToastTimer);
    stack.innerHTML = '';

    const card = document.createElement('div');
    card.className = 'toast-card';
    const safeTitle = escapeHtml(title || 'Updated');
    const safeDetail = escapeHtml(detail || '');
    const safeBadge = escapeHtml(badge || 'INFO');

    card.innerHTML = `
      <span class="toast-swatch" style="background:${swatchColor}; color:${swatchColor};"></span>
      <div style="flex:1; min-width:0;">
        <div class="flex items-center gap-1">
          <span class="badge badge-blue" style="font-size:9.5px; padding:1px 6px;">${safeBadge}</span>
          <strong class="ellipsis-guard">${safeTitle}</strong>
        </div>
        ${safeDetail ? `<div class="text-muted ellipsis-guard" style="font-size:11px; margin-top:2px;" title="${safeDetail}">${safeDetail}</div>` : ''}
      </div>
      ${undoLabel && typeof onUndo === 'function' ? `<button type="button" class="copy-chip" id="toast-undo-btn">${escapeHtml(undoLabel)}</button>` : ''}
      <span class="toast-progress" id="toast-prog-bar"></span>
    `;
    stack.appendChild(card);

    if (undoLabel && typeof onUndo === 'function') {
      const uBtn = card.querySelector('#toast-undo-btn');
      if (uBtn) {
        uBtn.addEventListener('click', () => {
          TimerRegistry.clearTimer(activeToastTimer);
          stack.innerHTML = '';
          onUndo();
        });
      }
    }

    M.animate(card, { opacity: [0, 1], y: [14, 0], scale: [0.96, 1] }, { ...SPRING_SNAPPY, scope: 'toast' });
    const prog = card.querySelector('#toast-prog-bar');
    if (prog && canAnimate()) {
      prog.style.transition = 'transform 3.2s linear';
      TimerRegistry.requestFrame(() => { prog.style.transform = 'scaleX(0)'; }, 'toast');
    }

    activeToastTimer = TimerRegistry.setTimer(() => {
      M.animate(card, { opacity: [1, 0], y: [0, 8], scale: [1, 0.97] }, {
        duration: 0.18,
        type: 'tween',
        scope: 'toast',
        onComplete() { if (card.parentNode === stack) stack.removeChild(card); }
      });
    }, 3200, 'toast');
  }

  function escapeHtml(str) {
    return String(str ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  // =========================================================================
  // D-07 & D-19: MODAL SPRING ENTER/EXIT + FOCUS TRAP & TRIGGER RESTORATION
  // =========================================================================
  const openModalStack = []; // [{ id, opener }]

  function getFocusableInside(root) {
    if (!root || !root.querySelectorAll) return [];
    return Array.from(root.querySelectorAll(
      'button:not([disabled]), a[href], input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
    )).filter(el => !el.closest('.hidden'));
  }

  function openModal(modalId, explicitOpener = null) {
    const backdrop = document.getElementById(modalId);
    if (!backdrop) return;
    let opener = explicitOpener || (typeof document !== 'undefined' ? document.activeElement : null);
      const closedMenu = opener && opener.closest ? opener.closest('.workspace-menu:not([open])') : null;
      if (closedMenu) opener = closedMenu.querySelector('summary');
    const existingIdx = openModalStack.findIndex(m => m.id === modalId);
    if (existingIdx >= 0) openModalStack.splice(existingIdx, 1);
    openModalStack.push({ id: modalId, opener });

    backdrop.classList.remove('hidden');
    backdrop.setAttribute('aria-hidden', 'false');
    const panel = backdrop.querySelector('.modal-panel');
    M.animate(backdrop, { opacity: [0, 1] }, { duration: 0.22, type: 'tween', ease: 'easeOut', scope: 'modal' });
    if (panel) {
      M.animate(panel, { opacity: [0, 1], y: [14, 0], scale: [0.965, 1] }, { ...SPRING_SNAPPY, scope: 'modal' });
    }

    const focusables = getFocusableInside(panel || backdrop);
    if (focusables.length && typeof focusables[0].focus === 'function') {
      focusables[0].focus();
    }
  }

  function closeModal(modalId) {
    const idx = modalId
      ? openModalStack.findIndex(m => m.id === modalId)
      : (openModalStack.length - 1);
    if (idx < 0) return false;
    const entry = openModalStack.splice(idx, 1)[0];
    const backdrop = document.getElementById(entry.id);
    if (!backdrop) return false;

    TimerRegistry.clearScope('modal-temp');
    const panel = backdrop.querySelector('.modal-panel');
    const finalize = () => {
      backdrop.classList.add('hidden');
      backdrop.setAttribute('aria-hidden', 'true');
      if (entry.opener && typeof entry.opener.focus === 'function') {
        try { entry.opener.focus(); } catch (_) {}
      }
    };

    if (!canAnimate()) {
      finalize();
    } else {
      if (panel) M.animate(panel, { opacity: [1, 0], y: [0, 8], scale: [1, 0.98] }, { duration: 0.14, type: 'tween', ease: 'easeIn', scope: 'modal' });
      M.animate(backdrop, { opacity: [1, 0] }, { duration: 0.15, type: 'tween', ease: 'easeIn', scope: 'modal', onComplete: finalize });
    }
    return true;
  }

  // =========================================================================
  // D-25 & D-27: UNSAVED-CHANGES PULSE + NON-DESTRUCTIVE UNDO SNAPSHOTS
  // =========================================================================
  const workspaceState = {
    activeTab: 'tab-map',
    isDirty: false,
    dirtyReason: '',
    importedFilterCodes: null, // Set<string> or null
    importedScenarioLabel: '',
    bookmarkedStations: new Set(),
    lastUndoSnapshot: null,
    diagnosticMode: 'off'
  };

  function markWorkspaceDirty(reason) {
    workspaceState.isDirty = true;
    workspaceState.dirtyReason = reason || 'Modified workspace parameters';
    const dot = document.getElementById('export-sync-pulse');
    if (dot) {
      dot.classList.remove('hidden');
      dot.setAttribute('title', `Unsaved scenario changes: ${workspaceState.dirtyReason}`);
    }
  }

  function clearWorkspaceDirty() {
    workspaceState.isDirty = false;
    workspaceState.dirtyReason = '';
    const dot = document.getElementById('export-sync-pulse');
    if (dot) dot.classList.add('hidden');
  }

  function captureWorkspaceSnapshot() {
    return {
      tab: workspaceState.activeTab,
      selectedItem: { ...selectedItem },
      openSwitch: activeOpenSwitch,
      loadScale: document.getElementById('df-load-scale') ? document.getElementById('df-load-scale').value : '1.00',
      voltageKv: document.getElementById('df-voltage-kv') ? document.getElementById('df-voltage-kv').value : '10',
      stSearch: document.getElementById('station-search') ? document.getElementById('station-search').value : '',
      stProv: document.getElementById('station-prov-filter') ? document.getElementById('station-prov-filter').value : 'ALL',
      clDomain: document.getElementById('cluster-domain-filter') ? document.getElementById('cluster-domain-filter').value : 'ALL',
      schemaQ: document.getElementById('schema-col-search') ? document.getElementById('schema-col-search').value : '',
      solTier: activeSolutionTier,
      solQ: document.getElementById('sol-search') ? document.getElementById('sol-search').value : '',
      auditCat: activeAuditCat,
      auditQ: document.getElementById('audit-search') ? document.getElementById('audit-search').value : '',
      glossaryCat: activeGlossaryCat,
      glossaryQ: document.getElementById('glossary-search') ? document.getElementById('glossary-search').value : '',
      marketRole: typeof activeMarketRole !== 'undefined' ? activeMarketRole : 'ALL',
      marketQ: document.getElementById('market-search') ? document.getElementById('market-search').value : '',
      importedCodes: workspaceState.importedFilterCodes ? Array.from(workspaceState.importedFilterCodes) : null,
      importedLabel: workspaceState.importedScenarioLabel
    };
  }

  function restoreWorkspaceSnapshot(snap) {
    if (!snap) return;
    activeOpenSwitch = snap.openSwitch || 'E_TIE_4_5';
    if (document.getElementById('df-load-scale')) document.getElementById('df-load-scale').value = snap.loadScale;
    if (document.getElementById('df-voltage-kv')) document.getElementById('df-voltage-kv').value = snap.voltageKv;
    if (document.getElementById('station-search')) document.getElementById('station-search').value = snap.stSearch;
    if (document.getElementById('station-prov-filter')) document.getElementById('station-prov-filter').value = snap.stProv;
    if (document.getElementById('cluster-domain-filter')) document.getElementById('cluster-domain-filter').value = snap.clDomain;
    if (document.getElementById('schema-col-search')) document.getElementById('schema-col-search').value = snap.schemaQ;
    if (document.getElementById('sol-search')) document.getElementById('sol-search').value = snap.solQ;
    if (document.getElementById('audit-search')) document.getElementById('audit-search').value = snap.auditQ;
    if (document.getElementById('glossary-search')) document.getElementById('glossary-search').value = snap.glossaryQ || '';
    if (document.getElementById('market-search')) document.getElementById('market-search').value = snap.marketQ || '';
    workspaceState.importedFilterCodes = snap.importedCodes ? new Set(snap.importedCodes) : null;
    workspaceState.importedScenarioLabel = snap.importedLabel || '';
    activeSolutionTier = snap.solTier || 'ALL';
    activeAuditCat = snap.auditCat || 'ALL';
    activeGlossaryCat = snap.glossaryCat || 'ALL';
    if (typeof activeMarketRole !== 'undefined') activeMarketRole = snap.marketRole || 'ALL';
    runLiveDistFlow();
    renderClusterTable();
    renderStationTable();
    renderSchemaTab();
    setSolutionTier(activeSolutionTier);
    setAuditCat(activeAuditCat);
    setGlossaryCat(activeGlossaryCat);
    if (typeof setMarketRole === 'function') setMarketRole(activeMarketRole);
    if (snap.tab) switchTab(snap.tab);
    showRichToast({ title: 'Workspace Restored', detail: 'Previous filters & DistFlow state recovered', swatchColor: '#10b981', badge: 'UNDO' });
  }

  function resetActiveFilters() {
    const snap = captureWorkspaceSnapshot();
    workspaceState.lastUndoSnapshot = snap;
    workspaceState.importedFilterCodes = null;
    workspaceState.importedScenarioLabel = '';
    ['global-quick-search', 'station-search', 'schema-col-search', 'sol-search', 'audit-search', 'glossary-search', 'market-search', 'cng-ledger-search'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.value = '';
    });
    if (typeof cngSimState !== 'undefined') {
      cngSimState.regionFilter = 'ALL';
      cngSimState.intlFit = 'ALL';
      cngSimState.nlVerdict = 'ALL';
      cngSimState.ledgerCat = 'ALL';
      cngSimState.ledgerQuery = '';
    }
    if (document.getElementById('station-prov-filter')) document.getElementById('station-prov-filter').value = 'ALL';
    if (document.getElementById('cluster-domain-filter')) document.getElementById('cluster-domain-filter').value = 'ALL';
    activeSolutionTier = 'ALL';
    activeAuditCat = 'ALL';
    activeGlossaryCat = 'ALL';
    if (typeof activeMarketRole !== 'undefined') activeMarketRole = 'ALL';
    ['ALL', 'Deployed at Scale', 'In Trial / Pilot', 'High-Potential R&D Lead'].forEach(t => {
      const b = document.getElementById('soltier-' + t);
      if (b) b.classList.toggle('active', t === 'ALL');
    });
    ['ALL', 'IP', 'QUEUE', 'ACM', 'IND', 'PILOT'].forEach(c => {
      const b = document.getElementById('audcat-' + c);
      if (b) b.classList.toggle('active', c === 'ALL');
    });
    ['ALL', 'Grid & Voltage', 'Congestion & Planning', 'ACM & Market', 'Physics & Assets', 'GIS & Industry', 'Dutch Grid Phrases'].forEach(gc => {
      const b = document.getElementById('gloscat-' + gc);
      if (b) b.classList.toggle('active', gc === 'ALL');
    });
    ['ALL', 'TSO & DSO', 'Data & Market Hub', 'Supplier', 'Producer'].forEach(mr => {
      const b = document.getElementById('mktrole-' + mr);
      if (b) b.classList.toggle('active', mr === 'ALL');
    });
    renderClusterTable();
    renderStationTable();
    renderSchemaTab();
    renderSolutionsTab();
    renderAuditLedger();
    renderGlossaryTab();
    if (typeof renderMarketTab === 'function') renderMarketTab();
    if (typeof renderCongestionCardsAndLedger === 'function') renderCongestionCardsAndLedger(currentLangMode);
    syncAllFlipGliders();
    syncStateToUrl();
    showRichToast({
      title: 'All Filters Reset',
      detail: 'Showing 100% of audited records across all tabs',
      swatchColor: '#10b981',
      badge: 'RESET',
      undoLabel: 'Undo',
      onUndo: () => restoreWorkspaceSnapshot(snap)
    });
  }

  // =========================================================================
  // D-16: NON-REPEATING FISHER-YATES "SURPRISE ME" DISCOVERY BAG
  // =========================================================================
  class ShuffleBag {
    constructor(totalCount) {
      this.totalCount = Math.max(0, Number(totalCount) || 0);
      this.bag = [];
      this.cycle = 0;
    }
    _refill() {
      this.bag = Array.from({ length: this.totalCount }, (_, i) => i);
      for (let i = this.bag.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        const tmp = this.bag[i];
        this.bag[i] = this.bag[j];
        this.bag[j] = tmp;
      }
      this.cycle += 1;
    }
    next() {
      if (this.totalCount === 0) return -1;
      if (this.bag.length === 0) this._refill();
      return this.bag.pop();
    }
    visitedInCurrentCycle() {
      return this.bag.length === 0 && this.cycle === 0 ? 0 : (this.totalCount - this.bag.length);
    }
  }

  const discoveryBags = {
    stations: new ShuffleBag(STATIONS.length),
    clusters: new ShuffleBag(CLUSTERS.length),
    solutions: new ShuffleBag(SOLUTIONS_CATALOG.length),
    audit: new ShuffleBag(AUDIT_LEDGER.length),
    glossary: new ShuffleBag(GLOSSARY_TERMS.length),
    market: new ShuffleBag(typeof MARKET_ENTITIES !== 'undefined' ? MARKET_ENTITIES.length : 0),
    congestion: new ShuffleBag(typeof CONGESTION_DATA !== 'undefined' && CONGESTION_DATA.evidence_ledger ? CONGESTION_DATA.evidence_ledger.length : 0)
  };

  function jumpToMarketEntity(idx) {
    if (typeof MARKET_ENTITIES === 'undefined' || !MARKET_ENTITIES[idx]) return;
    switchTab('tab-market');
    const searchEl = document.getElementById('market-search');
    if (searchEl && searchEl.value) searchEl.value = '';
    if (typeof setMarketRole === 'function') setMarketRole('ALL');
    const row = document.getElementById('mkt-row-' + idx);
    if (row) {
      document.querySelectorAll('tr.glossary-highlight').forEach(r => r.classList.remove('glossary-highlight'));
      row.classList.add('glossary-highlight');
      if (typeof row.scrollIntoView === 'function') {
        row.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
      }
      TimerRegistry.setTimer(() => row.classList.remove('glossary-highlight'), 2400, 'market-hl');
    }
  }

  function jumpToGlossaryTerm(idx) {
    const term = GLOSSARY_TERMS[idx];
    if (!term) return;
    switchTab('tab-glossary');
    const searchEl = document.getElementById('glossary-search');
    if (searchEl && searchEl.value) searchEl.value = '';
    setGlossaryCat('ALL');
    const row = document.getElementById('glos-row-' + idx);
    if (row) {
      document.querySelectorAll('tr.glossary-highlight').forEach(r => r.classList.remove('glossary-highlight'));
      row.classList.add('glossary-highlight');
      if (typeof row.scrollIntoView === 'function') {
        row.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
      }
      TimerRegistry.setTimer(() => row.classList.remove('glossary-highlight'), 2400, 'glossary-hl');
    }
  }

  function surpriseMeDiscovery(explicitScope) {
    const scope = explicitScope || (
      workspaceState.activeTab === 'tab-solutions' ? 'solutions'
      : workspaceState.activeTab === 'tab-audit' ? 'audit'
      : workspaceState.activeTab === 'tab-glossary' ? 'glossary'
      : workspaceState.activeTab === 'tab-market' ? 'market'
      : workspaceState.activeTab === 'tab-congestion' ? 'congestion'
      : workspaceState.activeTab === 'tab-contributors' ? 'clusters'
      : 'stations'
    );
    const btn = document.getElementById('surprise-me-btn');
    if (btn) triggerConfirmPop(btn);

    if (scope === 'congestion' && typeof CONGESTION_DATA !== 'undefined' && CONGESTION_DATA.evidence_ledger.length > 0) {
      const idx = discoveryBags.congestion.next();
      const ev = CONGESTION_DATA.evidence_ledger[idx];
      switchTab('tab-congestion');
      if (typeof cngSimState !== 'undefined') {
        cngSimState.ledgerCat = 'ALL';
        cngSimState.ledgerQuery = '';
        const lInp = document.getElementById('cng-ledger-search');
        if (lInp) lInp.value = '';
        if (typeof renderCongestionCardsAndLedger === 'function') renderCongestionCardsAndLedger(currentLangMode);
      }
      const row = document.getElementById('cng-ev-row-' + idx);
      if (row && typeof row.scrollIntoView === 'function') {
        row.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
        if (typeof row.focus === 'function') row.focus();
      }
      showRichToast({
        title: `Congestion Claim (${discoveryBags.congestion.visitedInCurrentCycle()}/${CONGESTION_DATA.evidence_ledger.length}): ${ev.id}`,
        detail: `${ev.metric} — ${ev.source_title}`,
        swatchColor: '#dc2626',
        badge: 'CONGESTION'
      });
      return ev;
    }

    if (scope === 'market' && typeof MARKET_ENTITIES !== 'undefined' && MARKET_ENTITIES.length > 0) {
      const idx = discoveryBags.market.next();
      const ent = MARKET_ENTITIES[idx];
      jumpToMarketEntity(idx);
      showRichToast({
        title: `Market Actor (${discoveryBags.market.visitedInCurrentCycle()}/${MARKET_ENTITIES.length}): ${ent.name}`,
        detail: `${ent.role} — ${currentLangMode === 'nl' ? ent.share_metric_nl : ent.share_metric}`,
        swatchColor: '#4338ca',
        badge: 'MARKET'
      });
      return ent;
    }

    if (scope === 'glossary') {
      const idx = discoveryBags.glossary.next();
      const term = GLOSSARY_TERMS[idx];
      jumpToGlossaryTerm(idx);
      showRichToast({
        title: `Abbreviation (${discoveryBags.glossary.visitedInCurrentCycle()}/${GLOSSARY_TERMS.length}): ${term.abbr}`,
        detail: `${term.nl} — ${term.en}`,
        swatchColor: '#1d4ed8',
        badge: 'GLOSSARY'
      });
      return term;
    }

    if (scope === 'solutions') {
      const idx = discoveryBags.solutions.next();
      const sol = SOLUTIONS_CATALOG[idx];
      switchTab('tab-solutions');
      setSolutionTier('ALL');
      const cards = document.querySelectorAll('#solutions-grid .sol-card');
      if (cards[idx] && typeof cards[idx].scrollIntoView === 'function') {
        cards[idx].scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
        cards[idx].focus();
      }
      showRichToast({
        title: `Discovery (${discoveryBags.solutions.visitedInCurrentCycle()}/${SOLUTIONS_CATALOG.length}): ${sol.id}`,
        detail: `${sol.title} [${sol.tier}]`,
        swatchColor: '#10b981',
        badge: 'RANDOM'
      });
      return sol;
    }
    if (scope === 'audit') {
      const idx = discoveryBags.audit.next();
      const aud = AUDIT_LEDGER[idx];
      switchTab('tab-audit');
      setAuditCat('ALL');
      const cards = document.querySelectorAll('#audit-ledger-list .sol-card');
      if (cards[idx] && typeof cards[idx].scrollIntoView === 'function') {
        cards[idx].scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
      }
      showRichToast({
        title: `Source (${discoveryBags.audit.visitedInCurrentCycle()}/${AUDIT_LEDGER.length}): ${aud.id}`,
        detail: aud.source_title,
        swatchColor: '#3b82f6',
        badge: 'AUDIT'
      });
      return aud;
    }
    if (scope === 'clusters') {
      const idx = discoveryBags.clusters.next();
      const cl = CLUSTERS[idx];
      switchTab('tab-map');
      flyToEntity('cl:' + idx);
      showRichToast({
        title: `Cluster (${discoveryBags.clusters.visitedInCurrentCycle()}/${CLUSTERS.length}): ${cl.name}`,
        detail: `${cl.province} • +${cl.add_mw} MW (${cl.domain.replaceAll('_', ' ')})`,
        swatchColor: '#22d3ee',
        badge: 'CLUSTER'
      });
      return cl;
    }

    const idx = discoveryBags.stations.next();
    const st = STATIONS[idx];
    switchTab('tab-map');
    flyToEntity('st:' + idx);
    const sevCol = st.def_1st_a >= 20 ? '#ef4444' : (st.def_1st_a > 0 ? '#f59e0b' : '#10b981');
    showRichToast({
      title: `Station (${discoveryBags.stations.visitedInCurrentCycle()}/${STATIONS.length}): ${st.name}`,
      detail: `${st.province} • ${st.def_1st_a} MW Afname • ${st.flex_2026.toLocaleString()} MWh Flex`,
      swatchColor: sevCol,
      badge: 'DISCOVER'
    });
    return st;
  }

  // =========================================================================
  // D-22 & D-23: INLINE "Copied ✓" MORPH & MODIFIER-CLICK POWER COPY
  // =========================================================================
  function copyTextToClipboard(text) {
    const str = String(text ?? '');
    if (typeof navigator !== 'undefined' && navigator.clipboard && typeof navigator.clipboard.writeText === 'function') {
      return navigator.clipboard.writeText(str).catch(() => fallbackExecCopy(str));
    }
    return Promise.resolve(fallbackExecCopy(str));
  }

  function fallbackExecCopy(str) {
    try {
      if (typeof document === 'undefined') return str;
      const ta = document.createElement('textarea');
      ta.value = str;
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      if (typeof document.execCommand === 'function') document.execCommand('copy');
      document.body.removeChild(ta);
    } catch (_) {}
    return str;
  }

  const copyBtnTimers = new WeakMap();
  function morphCopyButton(btn, morphLabel = 'Copied \u2713') {
    if (!btn) return;
    if (!btn.dataset.origHtml) btn.dataset.origHtml = btn.innerHTML;
    const prevTimer = copyBtnTimers.get(btn);
    if (prevTimer) TimerRegistry.clearTimer(prevTimer);

    btn.innerHTML = escapeHtml(morphLabel);
    btn.classList.add('is-copied');
    triggerConfirmPop(btn);

    const tid = TimerRegistry.setTimer(() => {
      btn.classList.remove('is-copied');
      if (btn.dataset.origHtml) btn.innerHTML = btn.dataset.origHtml;
      copyBtnTimers.delete(btn);
    }, 1200, 'copy-morph');
    copyBtnTimers.set(btn, tid);
  }

  function buildPowerCopyString(kind, idxOrKey, event) {
    const isAlt = Boolean(event && event.altKey);
    const isShift = Boolean(event && event.shiftKey);

    if (kind === 'station') {
      const st = STATIONS[Number(idxOrKey)];
      if (!st) return null;
      if (isAlt) {
        return { text: JSON.stringify(st, null, 2), fmt: 'JSON Record', swatch: '#a855f7', title: st.name };
      }
      if (isShift) {
        const md = `| ${st.name} (${st.id_a}) | ${st.province} | ${st.def_1st_a} MW (${st.yr_a}) | ${st.flex_2026.toLocaleString()} MWh | RD (${st.rd_x}, ${st.rd_y}) | [IP 2026](${IP2026_PDF_URL}) |`;
        return { text: md, fmt: 'Markdown Row', swatch: '#f59e0b', title: st.name };
      }
      const summary = `${st.id_a} | ${st.name} (${st.province}, ${st.voltage}) — '26 Afname: ${st.def_1st_a} MW, Flex: ${st.flex_2026.toLocaleString()} MWh, Enexis: ${st.enexis_a}, TenneT: ${st.tennet_a}`;
      return { text: summary, fmt: 'ID & Summary', swatch: '#10b981', title: st.name };
    }

    if (kind === 'cluster') {
      const cl = CLUSTERS[Number(idxOrKey)];
      if (!cl) return null;
      if (isAlt) return { text: JSON.stringify(cl, null, 2), fmt: 'JSON Record', swatch: '#a855f7', title: cl.name };
      if (isShift) {
        return { text: `| ${cl.name} | ${cl.province} | ${cl.domain} | ~${cl.exist_mw} MW (${cl.exist_range}) | +${cl.add_mw} MW | ${cl.stations} |`, fmt: 'Markdown Row', swatch: '#f59e0b', title: cl.name };
      }
      return { text: `${cl.name} (${cl.province}) — Domain: ${cl.domain}, Baseload: ~${cl.exist_mw} MW, +'30-'35: +${cl.add_mw} MW`, fmt: 'Cluster Summary', swatch: '#22d3ee', title: cl.name };
    }

    if (kind === 'solution') {
      const sol = SOLUTIONS_CATALOG.find(s => s.id === idxOrKey) || SOLUTIONS_CATALOG[Number(idxOrKey)];
      if (!sol) return null;
      if (isAlt) return { text: JSON.stringify(sol, null, 2), fmt: 'JSON Record', swatch: '#a855f7', title: sol.id };
      if (isShift) return { text: `- **${sol.id} (${sol.tier}):** ${sol.title} — ${sol.quantified_impact} ([${sol.source_title}](${sol.url}))`, fmt: 'Markdown Citation', swatch: '#f59e0b', title: sol.id };
      return { text: `${sol.id}: ${sol.title} (${sol.quantified_impact}) — ${sol.url}`, fmt: 'Solution Ref', swatch: '#10b981', title: sol.id };
    }

    if (kind === 'audit') {
      const aud = AUDIT_LEDGER.find(a => a.id === idxOrKey) || AUDIT_LEDGER[Number(idxOrKey)];
      if (!aud) return null;
      if (isAlt) return { text: JSON.stringify(aud, null, 2), fmt: 'JSON Record', swatch: '#a855f7', title: aud.id };
      if (isShift) return { text: `[${aud.id}] ${aud.source_title} (${aud.date}): ${aud.url}`, fmt: 'Academic Citation', swatch: '#f59e0b', title: aud.id };
      return { text: `${aud.id} — ${aud.claim} (${aud.url})`, fmt: 'Audit Claim', swatch: '#3b82f6', title: aud.id };
    }

    if (kind === 'schema-col') {
      const [dsKey, colName] = String(idxOrKey).split(':');
      const ds = DATASET_SCHEMAS[dsKey];
      const col = ds && ds.columns ? ds.columns.find(c => c.name === colName) : null;
      if (!col) return null;
      if (isAlt) return { text: JSON.stringify(col, null, 2), fmt: 'Column Schema JSON', swatch: '#a855f7', title: col.name };
      if (isShift) return { text: `\`${col.name}\` (${col.type}, ${col.unit}) — ${col.description}`, fmt: 'Markdown Spec', swatch: '#f59e0b', title: col.name };
      return { text: col.name, fmt: 'Column Name', swatch: '#22d3ee', title: col.name };
    }

    if (kind === 'glossary') {
      const term = GLOSSARY_TERMS[Number(idxOrKey)] || GLOSSARY_TERMS.find(g => g.abbr === idxOrKey);
      if (!term) return null;
      const reg = getGlossaryRegisterFields(term);
      if (isAlt) return { text: JSON.stringify(term, null, 2), fmt: 'JSON Record', swatch: '#1d4ed8', title: term.abbr };
      if (isShift) return { text: `- **${term.abbr}** (*${term.nl}* — ${term.en}): ${reg.definition}`, fmt: 'Markdown Definition', swatch: '#d97706', title: term.abbr };
      return { text: `${term.abbr} (${reg.primaryTerm}) — ${reg.definition}`, fmt: 'Glossary Definition', swatch: '#059669', title: term.abbr };
    }

    if (kind === 'market' && typeof MARKET_ENTITIES !== 'undefined') {
      const ent = MARKET_ENTITIES[Number(idxOrKey)] || MARKET_ENTITIES.find(m => m.id === idxOrKey);
      if (!ent) return null;
      const isNl = currentLangMode === 'nl';
      const own = isNl ? (ent.ownership_nl || ent.ownership) : ent.ownership;
      const shr = isNl ? (ent.share_metric_nl || ent.share_metric) : ent.share_metric;
      const fp = isNl ? (ent.footprint_nl || ent.footprint) : ent.footprint;
      if (isAlt) return { text: JSON.stringify(ent, null, 2), fmt: 'JSON Record', swatch: '#4338ca', title: ent.name };
      if (isShift) return { text: `| ${ent.id} | **${ent.name}** | ${ent.role} | ${own} | ${shr} | [Source](${ent.url}) |`, fmt: 'Markdown Row', swatch: '#d97706', title: ent.name };
      return { text: `${ent.name} [${ent.role}] — ${shr} • ${own} — ${fp} (${ent.url})`, fmt: 'Market Profile', swatch: '#059669', title: ent.name };
    }

    if (kind === 'congestion' && typeof CONGESTION_DATA !== 'undefined') {
      const ev = CONGESTION_DATA.evidence_ledger[Number(idxOrKey)];
      if (!ev) return null;
      const clTxt = currentLangMode === 'nl' ? ev.claim_nl : ev.claim;
      if (isAlt) return { text: JSON.stringify(ev, null, 2), fmt: 'JSON Record', swatch: '#2563eb', title: ev.id };
      if (isShift) return { text: `| \`${ev.id}\` | **${ev.metric}** | ${clTxt} | [${ev.source_title}](${ev.url}) |`, fmt: 'Markdown Row', swatch: '#d97706', title: ev.id };
      return { text: `${ev.id} (${ev.metric}): ${clTxt} — ${ev.source_title} (${ev.url})`, fmt: 'Citation', swatch: '#059669', title: ev.id };
    }
    return null;
  }

  // =========================================================================
  // D-24: MULTI-FORMAT LIVE EXPORT & CODE PREVIEW STUDIO (JSON/CSV/MD/CSS/SVG)
  // =========================================================================
  let currentExportFormat = 'json';
  let currentExportScope = 'active';

  function getFilteredStationsForExport() {
    const q = (document.getElementById('station-search') ? document.getElementById('station-search').value : '').trim().toLowerCase();
    const prov = document.getElementById('station-prov-filter') ? document.getElementById('station-prov-filter').value : 'ALL';
    return RAW_STATIONS_CSV_ROWS.filter(r => {
      if (workspaceState.importedFilterCodes && !workspaceState.importedFilterCodes.has(r.station_name.toLowerCase()) && !workspaceState.importedFilterCodes.has(r.bottleneck_id_afname.toLowerCase())) {
        return false;
      }
      if (prov !== 'ALL' && r.province !== prov) return false;
      if (!q) return true;
      return JSON.stringify(r).toLowerCase().includes(q);
    });
  }

  function generateExportPayload(fmt = 'json', scope = 'active') {
    const scale = document.getElementById('df-load-scale') ? parseFloat(document.getElementById('df-load-scale').value) : 1.0;
    const vKv = document.getElementById('df-voltage-kv') ? parseFloat(document.getElementById('df-voltage-kv').value) : 10.0;
    const dfRes = solveRadialDistFlowJS(activeOpenSwitch, scale, vKv);
    const stRows = scope === 'all' ? RAW_STATIONS_CSV_ROWS : getFilteredStationsForExport();

    if (fmt === 'csv') {
      return {
        filename: `enexis_stations_${scope}_${stRows.length}rows.csv`,
        mime: 'text/csv;charset=utf-8',
        content: rowsToCSV(stRows)
      };
    }

    if (fmt === 'md') {
      const topRows = stRows.slice(0, 15);
      const lines = [
        `# Enexis Netbeheer Congestion Export Brief (v2.0 Audited)`,
        `- **Active Studio Theme:** \`${currentStudioTheme}\` | **Selected Tab:** \`${workspaceState.activeTab}\``,
        `- **Station Scope:** ${stRows.length} / ${RAW_STATIONS_CSV_ROWS.length} records (IP 2026-2035 Bijlage 10.2-10.6)`,
        `- **Live AC DistFlow State:** Switch \`${activeOpenSwitch}\` @ \`${vKv} kV\`, Load \`${scale.toFixed(2)}x\` -> Peak Ampacity **${dfRes.maxLoadPct.toFixed(1)}%**, Loss **${dfRes.lossKw.toFixed(1)} kW**, Min V **${dfRes.minV.toFixed(4)} p.u.**`,
        ``,
        `| Station | Province | '26 Afname (MW) | '35 Afname (MW) | '26 Flex (A/O MWh) | Enexis / TenneT Afname | Joint IBN |`,
        `|---|---|---:|---:|---:|---|---|`,
        ...topRows.map(r => `| ${r.station_name} | ${r.province} | ${r.deficit_1st_yr_km_afname_mw} | ${r.deficit_2035_km_afname_mw} | ${r.flex_need_2026_afname_mwh} / ${r.flex_need_2026_opwek_mwh} | ${r.enexis_scarcity_afname} / ${r.tennet_scarcity_afname} | ${r.joint_ibn_year} |`)
      ];
      if (stRows.length > 15) lines.push(``, `_... plus ${stRows.length - 15} additional audited station records._`);
      return {
        filename: 'enexis_congestion_research_brief.md',
        mime: 'text/markdown;charset=utf-8',
        content: lines.join('\n')
      };
    }

    if (fmt === 'css') {
      const th = STUDIO_THEMES.find(t => t.id === currentStudioTheme) || STUDIO_THEMES[0];
      const cssAndTokens = [
        `/* Enexis v2.0 Studio CSS & W3C Design Tokens (${th.label}) */`,
        `:root[data-studio-theme="${th.id}"] {`,
        `  --enexis-surface-bg: ${th.bg};`,
        `  --enexis-accent-primary: ${th.swatch};`,
        `  --enexis-phase-2-red: #ef4444;`,
        `  --enexis-phase-1-amber: #f59e0b;`,
        `  --enexis-phase-0-emerald: #10b981;`,
        `  --enexis-ehv-380kv-cyan: #38bdf8;`,
        `  --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);`,
        `  --ease-spring: cubic-bezier(0.22, 1.18, 0.36, 1);`,
        `}`,
        `/* W3C Design Tokens Format ($value / $type):`,
        JSON.stringify({
          enexis: {
            theme: { id: { $value: th.id, $type: 'string' }, accent: { $value: th.swatch, $type: 'color' } },
            scarcity: {
              fase2_cm: { $value: '#ef4444', $type: 'color' },
              fase1_onderzoek: { $value: '#f59e0b', $type: 'color' },
              fase0_beschikbaar: { $value: '#10b981', $type: 'color' }
            }
          }
        }, null, 2),
        `*/`
      ].join('\n');
      return {
        filename: `enexis_design_tokens_${th.id}.css`,
        mime: 'text/css;charset=utf-8',
        content: cssAndTokens
      };
    }

    if (fmt === 'svg') {
      const targetSvgId = workspaceState.activeTab === 'tab-network' ? 'distflow-svg' : 'nl-map-svg';
      const svgEl = document.getElementById(targetSvgId);
      const rawSvg = svgEl ? svgEl.outerHTML : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"></svg>';
      const withNs = rawSvg.includes('xmlns=') ? rawSvg : rawSvg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
      return {
        filename: `enexis_${targetSvgId}_snapshot.svg`,
        mime: 'image/svg+xml;charset=utf-8',
        content: `<?xml version="1.0" encoding="UTF-8"?>\n${withNs}`
      };
    }

    if (fmt === 'html') {
      const topRows = stRows.slice(0, 25);
      const htmlRows = topRows.map(r => (
        `<tr><td>${escapeHtml(r.province)}</td><td><strong>${escapeHtml(r.station_name)}</strong></td>` +
        `<td style="text-align:right">${escapeHtml(r.deficit_1st_yr_km_afname_mw)}</td>` +
        `<td style="text-align:right">${escapeHtml(r.deficit_2035_km_afname_mw)}</td>` +
        `<td style="text-align:right">${escapeHtml(r.flex_need_2026_afname_mwh)}</td>` +
        `<td>${escapeHtml(r.enexis_scarcity_afname)} / ${escapeHtml(r.tennet_scarcity_afname)}</td>` +
        `<td>${escapeHtml(r.joint_ibn_year)}</td></tr>`
      )).join('\n      ');
      const reportHtml = [
        '<!DOCTYPE html>',
        '<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
        '<title>Enexis Grid Congestion Standalone Brief (v2.0)</title>',
        '<style>body{font-family:system-ui,sans-serif;margin:24px;color:#0f172a;background:#f8fafc;font-variant-numeric:tabular-nums}',
        'table{width:100%;border-collapse:collapse;background:#fff;font-size:13px}th,td{border:1px solid #cbd5e1;padding:6px 8px;text-align:left}',
        'th{background:#f1f5f9}</style></head><body>',
        '<h1>Enexis Netbeheer Grid Congestion Standalone Brief (v2.0 Audited)</h1>',
        `<p><strong>Scope:</strong> ${stRows.length} / ${RAW_STATIONS_CSV_ROWS.length} HS/MS records &bull; `,
        `<strong>Live AC DistFlow:</strong> Switch <code>${escapeHtml(activeOpenSwitch)}</code> @ ${vKv} kV (${scale.toFixed(2)}x) &rarr; `,
        `Peak Ampacity <strong>${dfRes.maxLoadPct.toFixed(1)}%</strong>, Loss <strong>${dfRes.lossKw.toFixed(1)} kW</strong>, Min V <strong>${dfRes.minV.toFixed(4)} p.u.</strong></p>`,
        '<table><thead><tr><th>Province</th><th>Station</th><th>\'26 Afname (MW)</th><th>\'35 Afname (MW)</th><th>\'26 Flex (MWh)</th><th>Enexis / TenneT</th><th>Joint IBN</th></tr></thead>',
        `<tbody>\n      ${htmlRows}\n    </tbody></table></body></html>`
      ].join('\n');
      return {
        filename: `enexis_congestion_standalone_report_${scope}.html`,
        mime: 'text/html;charset=utf-8',
        content: reportHtml
      };
    }

    // Default: JSON bundle
    const payload = {
      suite: 'Enexis Netbeheer Grid Congestion Interactive Atlas v2.0',
      exported_at: new Date().toISOString(),
      studio_theme: currentStudioTheme,
      selected_entity: selectedItem,
      distflow_simulation: {
        open_switch: activeOpenSwitch,
        load_multiplier: scale,
        nominal_voltage_kv: vKv,
        peak_cable_ampacity_pct: Number(dfRes.maxLoadPct.toFixed(2)),
        total_i2r_loss_kw: Number(dfRes.lossKw.toFixed(2)),
        min_nodal_voltage_pu: Number(dfRes.minV.toFixed(4))
      },
      station_count: stRows.length,
      stations: stRows.slice(0, scope === 'all' ? 119 : 25)
    };
    return {
      filename: `enexis_v2_export_${scope}.json`,
      mime: 'application/json;charset=utf-8',
      content: JSON.stringify(payload, null, 2)
    };
  }

  function renderExportStudio() {
    const reqId = AsyncGuard.next('export-preview');
    const out = generateExportPayload(currentExportFormat, currentExportScope);
    if (!AsyncGuard.isCurrent(reqId, 'export-preview')) return;

    const previewEl = document.getElementById('export-code-preview');
    if (previewEl) {
      previewEl.textContent = out.content.length > 14000
        ? out.content.slice(0, 14000) + `\n\n/* ... Preview truncated at 14 KB (${out.content.length.toLocaleString()} chars total — Copy/Download exports 100% full file) ... */`
        : out.content;
    }
    const bytes = typeof TextEncoder !== 'undefined' ? new TextEncoder().encode(out.content).length : out.content.length;
    const lines = out.content.split('\n').length;
    const metaBadge = document.getElementById('export-byte-badge');
    if (metaBadge) {
      const kb = bytes >= 1024 ? `${(bytes / 1024).toFixed(1)} KB` : `${bytes} B`;
      metaBadge.textContent = `${out.filename} • ${kb} • ${lines.toLocaleString()} lines`;
    }
    ['json', 'csv', 'md', 'css', 'svg', 'html'].forEach(f => {
      const btn = document.getElementById('expfmt-' + f);
      if (btn) {
        const isAct = f === currentExportFormat;
        btn.classList.toggle('active', isAct);
        btn.setAttribute('tabindex', isAct ? '0' : '-1');
      }
    });
    syncFlipGlider('export-formats');
  }

  function openExportStudio(triggerEl) {
    renderExportStudio();
    openModal('export-studio-modal', triggerEl || document.getElementById('export-studio-btn'));
  }

  // =========================================================================
  // D-26 & D-43: DRAG-AND-DROP SCENARIO / STATION FILTER IMPORT WITH VALIDATION
  // =========================================================================
  function processImportedScenarioText(filename, rawText, reqId) {
    if (!AsyncGuard.isCurrent(reqId, 'file-import')) return;
    const dropEl = document.getElementById('scenario-dropzone');
    const lowerName = String(filename || '').toLowerCase();

    try {
      const prevSnap = captureWorkspaceSnapshot();
      if (lowerName.endsWith('.json')) {
        const parsed = JSON.parse(rawText);
        if (parsed && parsed.distflow_simulation) {
          const sim = parsed.distflow_simulation;
          if (sim.open_switch && RING_EDGES.some(e => e.id === sim.open_switch)) {
            activeOpenSwitch = sim.open_switch;
          }
          if (typeof sim.load_multiplier === 'number' && document.getElementById('df-load-scale')) {
            document.getElementById('df-load-scale').value = String(M.clamp(0.5, 1.5, sim.load_multiplier));
          }
          if ((sim.nominal_voltage_kv === 10 || sim.nominal_voltage_kv === 20) && document.getElementById('df-voltage-kv')) {
            document.getElementById('df-voltage-kv').value = String(sim.nominal_voltage_kv);
          }
          runLiveDistFlow();
        }
        if (Array.isArray(parsed.stations) && parsed.stations.length) {
          const codes = new Set();
          parsed.stations.forEach(s => {
            if (s.station_name) codes.add(String(s.station_name).toLowerCase());
            if (s.name) codes.add(String(s.name).toLowerCase());
            if (s.bottleneck_id_afname) codes.add(String(s.bottleneck_id_afname).toLowerCase());
          });
          if (codes.size > 0 && codes.size < STATIONS.length) {
            workspaceState.importedFilterCodes = codes;
            workspaceState.importedScenarioLabel = filename;
            renderStationTable();
          }
        }
        markWorkspaceDirty(`Imported JSON scenario (${filename})`);
        showRichToast({
          title: `Imported ${filename}`,
          detail: 'Scenario parameters applied non-destructively',
          swatchColor: '#10b981',
          badge: 'IMPORT',
          undoLabel: 'Undo',
          onUndo: () => restoreWorkspaceSnapshot(prevSnap)
        });
        return true;
      }

      if (lowerName.endsWith('.csv')) {
        const lines = rawText.split(/\r?\n/).map(l => l.trim()).filter(Boolean);
        if (lines.length < 2) throw new Error('CSV must contain a header and at least 1 station row');
        const codes = new Set();
        lines.slice(1).forEach(line => {
          const cols = line.split(',').map(c => c.replace(/^"|"$/g, '').trim().toLowerCase());
          cols.forEach(tok => { if (tok) codes.add(tok); });
        });
        const matched = STATIONS.filter(s => codes.has(s.name.toLowerCase()) || codes.has(s.id_a.toLowerCase()));
        if (!matched.length) throw new Error('No matching Enexis HS/MS station names or IDs found in CSV');
        workspaceState.importedFilterCodes = codes;
        workspaceState.importedScenarioLabel = filename;
        switchTab('tab-stations');
        renderStationTable();
        markWorkspaceDirty(`Filtered to ${matched.length} CSV stations (${filename})`);
        showRichToast({
          title: `CSV Filter Active (${matched.length} Stations)`,
          detail: `Matched from ${filename}`,
          swatchColor: '#38bdf8',
          badge: 'CSV',
          undoLabel: 'Undo',
          onUndo: () => restoreWorkspaceSnapshot(prevSnap)
        });
        return true;
      }

      throw new Error('Unsupported extension — drop a .json or .csv file');
    } catch (err) {
      triggerMicroShake(dropEl);
      showRichToast({
        title: 'Import Validation Failed',
        detail: err && err.message ? err.message : 'Invalid file structure',
        swatchColor: '#ef4444',
        badge: 'ERROR'
      });
      return false;
    }
  }

  function handleScenarioFileObject(file) {
    const dropEl = document.getElementById('scenario-dropzone');
    if (!file) return;
    const name = String(file.name || '');
    const maxBytes = 2 * 1024 * 1024; // 2 MB strict cap
    if (!/\.(json|csv)$/i.test(name)) {
      triggerMicroShake(dropEl);
      showRichToast({ title: 'Unsupported File Type', detail: `"${name}" rejected — only .json or .csv allowed`, swatchColor: '#ef4444', badge: 'INVALID' });
      return;
    }
    if (file.size === 0 || file.size > maxBytes) {
      triggerMicroShake(dropEl);
      showRichToast({ title: 'File Size Out of Bounds', detail: `File must be between 1 B and 2.0 MB`, swatchColor: '#ef4444', badge: 'SIZE' });
      return;
    }
    const reqId = AsyncGuard.next('file-import');
    if (typeof file.text === 'function') {
      file.text().then(txt => processImportedScenarioText(name, txt, reqId)).catch(() => triggerMicroShake(dropEl));
    } else if (typeof FileReader !== 'undefined') {
      const reader = new FileReader();
      reader.onload = () => processImportedScenarioText(name, String(reader.result || ''), reqId);
      reader.onerror = () => triggerMicroShake(dropEl);
      reader.readAsText(file);
    }
  }

  // =========================================================================
  // D-29: DYNAMIC SVG FAVICON & DOCUMENT TITLE SYNC
  // =========================================================================
  function syncFaviconAndTitle() {
    if (typeof document === 'undefined') return;
    let ringColor = '#1d4ed8';
    let contextLabel = 'GIS Atlas';

    if (workspaceState.activeTab === 'tab-map' || workspaceState.activeTab === 'tab-stations') {
      if (selectedItem.type === 'station' && STATIONS[selectedItem.id]) {
        const st = STATIONS[selectedItem.id];
        ringColor = st.def_1st_a >= 20 ? '#dc2626' : (st.def_1st_a > 0 ? '#d97706' : '#059669');
        contextLabel = `${st.name} (${st.def_1st_a} MW)`;
      } else if (selectedItem.type === 'cluster' && CLUSTERS[selectedItem.id]) {
        ringColor = '#1e293b';
        contextLabel = CLUSTERS[selectedItem.id].name;
      } else if (selectedItem.type === 'province') {
        ringColor = selectedItem.id === 'Noord-Brabant' ? '#dc2626' : '#1d4ed8';
        contextLabel = selectedItem.id;
      }
    } else if (workspaceState.activeTab === 'tab-network') {
      ringColor = '#1d4ed8';
      contextLabel = `AC DistFlow (${activeOpenSwitch})`;
    } else if (workspaceState.activeTab === 'tab-solutions') {
      ringColor = '#059669';
      contextLabel = `${SOLUTIONS_CATALOG.length} Solutions & Pilots`;
    } else if (workspaceState.activeTab === 'tab-schema') {
      ringColor = '#334155';
      contextLabel = '65-Col Data Schema';
    } else if (workspaceState.activeTab === 'tab-audit') {
      ringColor = '#1d4ed8';
      contextLabel = `${AUDIT_LEDGER.length} Primary Sources`;
    } else if (workspaceState.activeTab === 'tab-glossary') {
      ringColor = '#1d4ed8';
      contextLabel = currentLangMode === 'nl' ? `${GLOSSARY_TERMS.length} Begrippenlijst` : `${GLOSSARY_TERMS.length} Terms Glossary`;
    } else if (workspaceState.activeTab === 'tab-market') {
      ringColor = '#4338ca';
      contextLabel = currentLangMode === 'nl' ? 'NL Energiemarkt & EDSN' : 'NL Energy Market & EDSN';
    } else if (workspaceState.activeTab === 'tab-congestion') {
      ringColor = '#dc2626';
      contextLabel = currentLangMode === 'nl' ? 'Netcongestie & Top 5' : 'Congestion Economics & Top 5';
    }

    document.title = `${contextLabel} • Enexis Grid Congestion Atlas (v2.2)`;
    const fav = document.getElementById('dyn-favicon');
    if (fav) {
      const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="${ringColor}"/><circle cx="16" cy="16" r="9" fill="none" stroke="#ffffff" stroke-width="2.8"/><circle cx="16" cy="16" r="3.5" fill="#ffffff"/></svg>`;
      fav.setAttribute('href', 'data:image/svg+xml,' + encodeURIComponent(svg));
    }
  }

  // =========================================================================
  // D-18: DEEP-LINKABLE URL QUERY STATE SYNC (history.replaceState)
  // =========================================================================
  function syncStateToUrl() {
    if (typeof window === 'undefined' || !window.history || typeof window.history.replaceState !== 'function') return;
    try {
      const params = new URLSearchParams();
      if (workspaceState.activeTab !== 'tab-map') params.set('tab', workspaceState.activeTab);
      if (currentStudioTheme !== 'academic-light') params.set('theme', currentStudioTheme);
      if (currentLangMode !== 'en-nl') params.set('lang', currentLangMode);
      if (selectedItem.type === 'station') params.set('st', String(selectedItem.id));
      else if (selectedItem.type === 'cluster') params.set('cl', String(selectedItem.id));
      else if (selectedItem.type === 'province' && selectedItem.id !== 'Noord-Brabant') params.set('prov', selectedItem.id);
      if (activeOpenSwitch !== 'E_TIE_4_5') params.set('sw', activeOpenSwitch);
      if (activeSolutionTier !== 'ALL') params.set('tier', activeSolutionTier);
      if (activeAuditCat !== 'ALL') params.set('cat', activeAuditCat);
      if (activeGlossaryCat !== 'ALL') params.set('gcat', activeGlossaryCat);
      if (typeof activeMarketRole !== 'undefined' && activeMarketRole !== 'ALL') params.set('mrole', activeMarketRole);
      const stQ = document.getElementById('station-search') ? document.getElementById('station-search').value.trim() : '';
      if (stQ) params.set('q', stQ);

      const qs = params.toString();
      const base = window.location.pathname || '';
      const hash = window.location.hash || '';
      window.history.replaceState(null, '', qs ? `${base}?${qs}${hash}` : `${base}${hash}`);
    } catch (_) {}
  }

  function hydrateStateFromUrl() {
    if (typeof window === 'undefined' || !window.location) return;
    try {
      const sharedPrefs = typeof window.__enexisReadPrefs === 'function'
        ? window.__enexisReadPrefs('academic-light', 'en-nl')
        : null;
      let savedTheme = sharedPrefs && sharedPrefs.theme ? sharedPrefs.theme : null;
      let savedLang = sharedPrefs && sharedPrefs.lang ? sharedPrefs.lang : null;
      try {
        if (typeof localStorage !== 'undefined') {
          if (!savedTheme) savedTheme = localStorage.getItem('enexis_studio_theme');
          if (!savedLang) savedLang = localStorage.getItem('enexis_lang_mode');
        }
      } catch (_) {}
      const params = new URLSearchParams(window.location.search || '');
      const urlTheme = params.get('theme') || savedTheme || 'academic-light';
      applyStudioTheme(urlTheme, true);

      const urlLang = params.get('lang') || savedLang || 'en-nl';
      if (urlLang && LANG_MODES.includes(urlLang)) {
        applyLanguageMode(urlLang, true);
      }
      if (sharedPrefs && (sharedPrefs.hasExplicitTheme || sharedPrefs.hasExplicitLang) && typeof window.__enexisSyncPrefs === 'function') {
        window.__enexisSyncPrefs(currentStudioTheme, currentLangMode);
      }

      const q = params.get('q');
      if (q && document.getElementById('station-search')) {
        document.getElementById('station-search').value = q;
        renderStationTable();
      }
      const sw = params.get('sw');
      if (sw && RING_EDGES.some(e => e.id === sw)) {
        setOpenSwitch(sw, true);
      }
      const tier = params.get('tier');
      if (tier) setSolutionTier(tier);
      const cat = params.get('cat');
      if (cat) setAuditCat(cat);
      const gcat = params.get('gcat');
      if (gcat) setGlossaryCat(gcat);
      const mrole = params.get('mrole');
      if (mrole && typeof setMarketRole === 'function') setMarketRole(mrole);

      if (params.has('st')) {
        const idx = parseInt(params.get('st'), 10);
        if (idx >= 0 && idx < STATIONS.length) flyToEntity('st:' + idx, true);
      } else if (params.has('cl')) {
        const idx = parseInt(params.get('cl'), 10);
        if (idx >= 0 && idx < CLUSTERS.length) flyToEntity('cl:' + idx, true);
      } else if (params.get('prov') && PROVINCE_SUMMARIES[params.get('prov')]) {
        selectProvince(params.get('prov'));
      }

      const tab = params.get('tab');
      if (tab && document.getElementById(tab)) {
        switchTab(tab, true);
      }
    } catch (_) {}
  }

  // =========================================================================
  // D-36: LIVE CARTOGRAPHIC COORDINATE TELEMETRY (WGS84 + RD EPSG:28992)
  // =========================================================================
  function inverseSvgToGeoAndRd(svgX, svgY) {
    const lon = 3.30 + (svgX - 33.0) / (0.6136642 * 228.0702);
    const lat = 50.72 + (685.0 - svgY) / 228.0702;
    // Schreutelkamp & Strang van Hees approximation WGS84 -> Amersfoort RD New (EPSG:28992)
    const dPhi = 0.36 * (lat - 52.15517440);
    const dLam = 0.36 * (lon - 5.38720621);
    const rdX = 155000 + 190094.945 * dLam - 11832.228 * dPhi * dLam - 114.221 * dPhi * dPhi * dLam - 32.391 * Math.pow(dLam, 3);
    const rdY = 463000 + 309056.544 * dPhi + 3638.893 * dLam * dLam + 73.077 * dPhi * dPhi - 157.984 * dPhi * dLam * dLam;
    return {
      lat: M.clamp(50.5, 53.8, lat),
      lon: M.clamp(3.1, 7.5, lon),
      rdX: Math.round(rdX),
      rdY: Math.round(rdY)
    };
  }

  function updateMapCoordHud(clientX, clientY) {
    const svg = document.getElementById('nl-map-svg');
    const hud = document.getElementById('map-coord-hud');
    if (!svg || !hud) return;
    const rect = svg.getBoundingClientRect();
    if (!rect.width || !rect.height) return;
    const relX = M.clamp(0, 1, (clientX - rect.left) / rect.width);
    const relY = M.clamp(0, 1, (clientY - rect.top) / rect.height);
    const svgX = curVB[0] + relX * curVB[2];
    const svgY = curVB[1] + relY * curVB[3];
    const g = inverseSvgToGeoAndRd(svgX, svgY);
    const zoomFactor = (620 / Math.max(1, curVB[2])).toFixed(1);
    hud.textContent = `${g.lat.toFixed(2)}\u00b0N, ${g.lon.toFixed(2)}\u00b0E \u2022 RD (${g.rdX}, ${g.rdY}) \u2022 ${zoomFactor}x`;
  }

  // =========================================================================
  // D-37: QUICK VISUAL DIAGNOSTIC MODE (role="switch")
  // =========================================================================
  const DIAGNOSTIC_MODES = ['off', 'luminance', 'wireframe'];
  function toggleDiagnosticMode() {
    const idx = DIAGNOSTIC_MODES.indexOf(workspaceState.diagnosticMode);
    const next = DIAGNOSTIC_MODES[(idx + 1) % DIAGNOSTIC_MODES.length];
    workspaceState.diagnosticMode = next;
    const root = document.documentElement;
    if (next === 'off') root.removeAttribute('data-diagnostic');
    else root.setAttribute('data-diagnostic', next);

    const btn = document.getElementById('diagnostic-switch-btn');
    if (btn) {
      btn.setAttribute('aria-checked', next === 'off' ? 'false' : 'true');
      btn.classList.toggle('active', next !== 'off');
      const lbl = next === 'off' ? tUi('inspectOff', 'Inspect: Off') : (next === 'luminance' ? tUi('inspectContrast', 'Inspect: Contrast') : tUi('inspectGrid', 'Inspect: Grid'));
      btn.textContent = lbl;
    }
    showRichToast({
      title: `Inspection Mode: ${next.toUpperCase()}`,
      detail: next === 'off' ? 'Standard publication rendering restored' : (next === 'luminance' ? 'Grayscale contrast inspection active' : 'Layout grid inspection active'),
      swatchColor: next === 'off' ? '#059669' : '#1d4ed8',
      badge: 'VIEW'
    });
  }

  // =========================================================================
  // D-11: GLOBAL OMNIBOX SEARCH & INSTANT ENTITY JUMP
  // =========================================================================
  function focusGlobalSearch() {
    const input = document.getElementById('global-quick-search');
    if (input && typeof input.focus === 'function') {
      input.focus();
      if (typeof input.select === 'function') input.select();
    }
  }

  function renderOmniboxResults(rawQuery) {
    const reqId = AsyncGuard.next('omnibox');
    const pop = document.getElementById('omnibox-popover');
    if (!pop) return;
    const q = String(rawQuery || '').trim().toLowerCase();
    if (!q) {
      pop.classList.add('hidden');
      pop.innerHTML = '';
      return;
    }
    if (!AsyncGuard.isCurrent(reqId, 'omnibox')) return;

    const matches = [];
    // Prioritize exact or prefix acronym hits in the Glossary
    GLOSSARY_TERMS.forEach((g, idx) => {
      if (matches.length >= 3) return;
      const abbrLower = g.abbr.toLowerCase();
      if (abbrLower === q || abbrLower.startsWith(q) || abbrLower.split(/[\s/()&]+/).some(tok => tok === q)) {
        const reg = getGlossaryRegisterFields(g);
        matches.push({ kind: 'glos', idx, badge: 'ABBR', color: 'badge-amber', title: `${g.abbr} — ${reg.primaryTerm}`, meta: reg.secondaryTerm });
      }
    });
    STATIONS.forEach((st, idx) => {
      if (matches.length >= 9) return;
      if (`${st.name} ${st.id_a} ${st.province} ${st.enexis_a}`.toLowerCase().includes(q)) {
        matches.push({ kind: 'st', idx, badge: 'STATION', color: 'badge-blue', title: `${st.name} (${fmtProv(st.province)})`, meta: `${st.def_1st_a} MW • ${st.flex_2026.toLocaleString()} MWh` });
      }
    });
    CLUSTERS.forEach((cl, idx) => {
      if (matches.length >= 12) return;
      const locCl = getLocalizedCluster(cl);
      if (`${cl.name} ${locCl.name} ${cl.facilities} ${cl.province}`.toLowerCase().includes(q)) {
        matches.push({ kind: 'cl', idx, badge: 'CLUSTER', color: 'badge-cyan', title: locCl.name, meta: `+${cl.add_mw} MW (${fmtProv(cl.province)})` });
      }
    });
    SOLUTIONS_CATALOG.forEach((sol, idx) => {
      if (matches.length >= 15) return;
      const locSol = getLocalizedSolution(sol);
      if (`${sol.id} ${sol.title} ${locSol.title} ${sol.mechanism}`.toLowerCase().includes(q)) {
        matches.push({ kind: 'sol', idx, badge: sol.id, color: 'badge-emerald', title: locSol.title, meta: locSol.tier });
      }
    });
    GLOSSARY_TERMS.forEach((g, idx) => {
      if (matches.length >= 16) return;
      if (matches.some(m => m.kind === 'glos' && m.idx === idx)) return;
      if (`${g.abbr} ${g.nl} ${g.en} ${g.def_nl || ''} ${g.def_en || ''} ${g.def}`.toLowerCase().includes(q)) {
        const reg = getGlossaryRegisterFields(g);
        matches.push({ kind: 'glos', idx, badge: 'ABBR', color: 'badge-amber', title: `${g.abbr} — ${reg.primaryTerm}`, meta: fmtGlossaryCat(g.cat) });
      }
    });
    if (typeof MARKET_ENTITIES !== 'undefined') {
      MARKET_ENTITIES.forEach((ent, idx) => {
        if (matches.length >= 20) return;
        if (`${ent.id} ${ent.name} ${ent.role} ${ent.ownership} ${ent.share_metric} ${ent.footprint}`.toLowerCase().includes(q)) {
          const shareTxt = currentLangMode === 'nl' ? (ent.share_metric_nl || ent.share_metric) : ent.share_metric;
          matches.push({ kind: 'mkt', idx, badge: ent.id, color: 'badge-purple', title: ent.name, meta: shareTxt });
        }
      });
    }
    if (typeof CONGESTION_DATA !== 'undefined' && Array.isArray(CONGESTION_DATA.top_5_ranked_solutions)) {
      CONGESTION_DATA.top_5_ranked_solutions.forEach((t, idx) => {
        if (matches.length >= 23) return;
        if (`${t.id} ${t.title_ennl} ${t.origin_pool} ${t.why_ranked_ennl}`.toLowerCase().includes(q)) {
          matches.push({ kind: 'cng-top5', idx, badge: `TOP #${t.rank}`, color: 'badge-red', title: t.title_ennl, meta: `${t.total_score}/100` });
        }
      });
    }
    if (typeof CONGESTION_DATA !== 'undefined' && Array.isArray(CONGESTION_DATA.evidence_ledger)) {
      CONGESTION_DATA.evidence_ledger.forEach((ev, idx) => {
        if (matches.length >= 25) return;
        if (`${ev.id} ${ev.metric} ${ev.claim} ${ev.source_title}`.toLowerCase().includes(q)) {
          matches.push({ kind: 'cng-ev', idx, badge: ev.id, color: 'badge-blue', title: `${ev.metric} — ${ev.source_title}`, meta: ev.category });
        }
      });
    }

    if (!matches.length) {
      pop.innerHTML = `
        <div class="p-2 text-xs text-muted flex items-center justify-between">
          <span>0 matches across ${STATIONS.length} stations, ${CLUSTERS.length} clusters, ${SOLUTIONS_CATALOG.length} solutions, 24 market actors &amp; ${GLOSSARY_TERMS.length} abbreviations for "<strong>${escapeHtml(rawQuery)}</strong>"</span>
          <button type="button" class="copy-chip" data-action="clear-omnibox">Clear</button>
        </div>`;
      pop.classList.remove('hidden');
      return;
    }

    pop.innerHTML = matches.map((m, i) => `
      <button type="button" class="omnibox-item" role="option" aria-selected="${i === 0 ? 'true' : 'false'}"
              tabindex="${i === 0 ? '0' : '-1'}"
              data-action="omnibox-jump" data-jump-kind="${m.kind}" data-jump-idx="${m.idx}">
        <span class="ellipsis-guard"><span class="badge ${m.color}" style="margin-right:6px;">${escapeHtml(m.badge)}</span><strong>${escapeHtml(m.title)}</strong></span>
        <span class="text-muted text-xs" style="flex-shrink:0;">${escapeHtml(m.meta)}</span>
      </button>
    `).join('');
    pop.classList.remove('hidden');
  }

  function closeOmniboxPopover() {
    const pop = document.getElementById('omnibox-popover');
    if (pop && !pop.classList.contains('hidden')) {
      pop.classList.add('hidden');
      return true;
    }
    return false;
  }

  // =========================================================================
  // D-13, D-14, D-15: KEYBOARD GUARD, ROVING TABINDEX & ESCAPE PRIORITY STACK
  // =========================================================================
  function isEditableTarget(el) {
    if (!el || typeof el !== 'object') return false;
    const tag = String(el.tagName || '').toUpperCase();
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return true;
    if (el.isContentEditable === true) return true;
    return false;
  }

  function hasCommandModifier(e) {
    return Boolean(e.ctrlKey || e.metaKey || e.altKey);
  }

  // D-15: Deterministic Escape Priority Stack (dismisses ONLY 1 topmost layer per press)
  function handleEscapePriorityStack(e) {
    // Priority 1: Topmost transient popover / floating tooltip
    if (closeOmniboxPopover()) {
      if (e) e.preventDefault();
      return 'popover';
    }
    const tip = document.getElementById('map-tooltip');
    if (tip && tip.classList.contains('visible')) {
      hideMapTooltip();
      if (e) e.preventDefault();
      return 'tooltip';
    }

    // Priority 2: Active topmost modal/drawer (restores focus to exact opener via D-19)
    if (openModalStack.length > 0) {
      closeModal();
      if (e) e.preventDefault();
      return 'modal';
    }

    // Priority 3: Active focused text input (clear text first, else blur)
    const activeEl = typeof document !== 'undefined' ? document.activeElement : null;
    if (activeEl && String(activeEl.tagName || '').toUpperCase() === 'INPUT' && activeEl.type === 'text') {
      if (activeEl.value) {
        activeEl.value = '';
        activeEl.dispatchEvent(new Event('input', { bubbles: true }));
      } else if (typeof activeEl.blur === 'function') {
        activeEl.blur();
      }
      if (e) e.preventDefault();
      return 'input';
    }

    // Priority 4: Active transient filters or zoomed map state
    const hasFilter = Boolean(
      workspaceState.importedFilterCodes ||
      activeSolutionTier !== 'ALL' ||
      activeAuditCat !== 'ALL' ||
      activeGlossaryCat !== 'ALL' ||
      (typeof activeMarketRole !== 'undefined' && activeMarketRole !== 'ALL') ||
      (document.getElementById('station-search') && document.getElementById('station-search').value) ||
      (document.getElementById('glossary-search') && document.getElementById('glossary-search').value) ||
      (document.getElementById('market-search') && document.getElementById('market-search').value) ||
      (document.getElementById('station-prov-filter') && document.getElementById('station-prov-filter').value !== 'ALL')
    );
    if (hasFilter) {
      resetActiveFilters();
      if (e) e.preventDefault();
      return 'filters';
    }
    if (curVB[2] < 615) {
      zoomToProvince('ALL');
      if (e) e.preventDefault();
      return 'zoom';
    }
    return 'none';
  }

  // D-14: Arrow-Key Stepping & Roving Tabindex with Wrap-Around
  function handleRovingArrowNavigation(e) {
    const key = e.key;
    if (!['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Home', 'End'].includes(key)) return false;
    const target = e.target;
    if (!target || isEditableTarget(target)) return false;

    let items = null;
    const tablist = target.closest('[role="tablist"]');
    const langGroup = target.closest('.lang-switch-group');
    const flipGroup = target.closest('[data-flip-group]');
    const tbody = target.closest('tbody');
    const solGrid = target.closest('#solutions-grid');
    const auditList = target.closest('#audit-ledger-list');
    const topBars = target.closest('#top-stations-bars');
    const dfMetrics = target.closest('#distflow-metrics');
    const themeGrid = target.closest('[data-roving-group="themes"]');
    const omniPop = target.closest('#omnibox-popover');

    if (tablist) items = Array.from(tablist.querySelectorAll('[role="tab"]'));
    else if (langGroup) items = Array.from(langGroup.querySelectorAll('.lang-btn'));
    else if (flipGroup) items = Array.from(flipGroup.querySelectorAll('button'));
    else if (themeGrid) items = Array.from(themeGrid.querySelectorAll('[data-theme-option]'));
    else if (omniPop) items = Array.from(omniPop.querySelectorAll('.omnibox-item'));
    else if (tbody && target.classList && target.classList.contains('clickable-row')) {
      items = Array.from(tbody.querySelectorAll('tr.clickable-row'));
    } else if (solGrid && target.classList && target.classList.contains('sol-card')) {
      items = Array.from(solGrid.querySelectorAll('.sol-card'));
    } else if (auditList && target.classList && target.classList.contains('sol-card')) {
      items = Array.from(auditList.querySelectorAll('.sol-card'));
    } else if (topBars && target.getAttribute && target.getAttribute('data-action') === 'fly-entity') {
      items = Array.from(topBars.querySelectorAll('[data-action="fly-entity"]'));
    } else if (dfMetrics && target.getAttribute && target.getAttribute('data-action') === 'set-switch') {
      items = Array.from(dfMetrics.querySelectorAll('[data-action="set-switch"]'));
    }

    if (!items || items.length < 2) return false;
    const curIdx = items.indexOf(target);
    if (curIdx < 0) return false;

    e.preventDefault();
    let nextIdx = curIdx;
    if (key === 'Home') nextIdx = 0;
    else if (key === 'End') nextIdx = items.length - 1;
    else if (key === 'ArrowRight' || key === 'ArrowDown') nextIdx = (curIdx + 1) % items.length;
    else if (key === 'ArrowLeft' || key === 'ArrowUp') nextIdx = (curIdx - 1 + items.length) % items.length;

    items.forEach((el, idx) => el.setAttribute('tabindex', idx === nextIdx ? '0' : '-1'));
    const nextEl = items[nextIdx];
    if (nextEl && typeof nextEl.focus === 'function') nextEl.focus();
    if (tablist && nextEl) {
      const tId = nextEl.getAttribute('data-tab');
      if (tId) { switchTab(tId); revealActiveTopic(); }
    } else if (langGroup && nextEl) {
      const lMode = nextEl.getAttribute('data-lang');
      if (lMode) applyLanguageMode(lMode);
    }
    return true;
  }

  // =========================================================================
  // D-38 & D-45: BROKEN-MEDIA FALLBACK + GRACEFUL ERROR BOUNDARY RECOVERY
  // =========================================================================
  const faultLog = [];
  function recordWorkspaceFault(contextLabel, errObj) {
    const msg = errObj && errObj.message ? errObj.message : String(errObj || 'Unknown runtime error');
    faultLog.push({
      ts: new Date().toISOString(),
      context: String(contextLabel || 'runtime'),
      message: msg.slice(0, 240)
    });
    const banner = document.getElementById('error-boundary-banner');
    const msgEl = document.getElementById('error-boundary-msg');
    if (banner && msgEl) {
      msgEl.textContent = `Workspace caught an unexpected UI fault in ${contextLabel}: ${msg}`;
      banner.classList.remove('hidden');
    }
  }

  function safeExec(contextLabel, fn) {
    try {
      return fn();
    } catch (err) {
      recordWorkspaceFault(contextLabel, err);
      return null;
    }
  }

  function buildPiiFreeDiagnosticBundle() {
    return {
      app: 'Enexis Grid Congestion Suite v2.0',
      generated_at: new Date().toISOString(),
      pii_scrubbed: true,
      active_tab: workspaceState.activeTab,
      studio_theme: currentStudioTheme,
      diagnostic_mode: workspaceState.diagnosticMode,
      can_animate: canAnimate(),
      active_timers: TimerRegistry.activeCount(),
      latest_req_id: AsyncGuard.state.latestReqId,
      dataset_counts: {
        stations: STATIONS.length,
        clusters: CLUSTERS.length,
        solutions: SOLUTIONS_CATALOG.length,
        audit_sources: AUDIT_LEDGER.length,
        glossary_terms: GLOSSARY_TERMS.length,
        market_entities: typeof MARKET_ENTITIES !== 'undefined' ? MARKET_ENTITIES.length : 0
      },
      recent_faults: faultLog.slice(-5)
    };
  }

  function recoverWorkspaceFromFault() {
    TimerRegistry.teardownAll();
    while (openModalStack.length) closeModal();
    const banner = document.getElementById('error-boundary-banner');
    if (banner) banner.classList.add('hidden');
    resetActiveFilters();
    switchTab('tab-map');
    zoomToProvince('ALL');
    showRichToast({
      title: 'Workspace Recovered Cleanly',
      detail: 'All timers torn down and audited views re-synchronized',
      swatchColor: '#10b981',
      badge: 'RECOVERED'
    });
  }

  // D-38: Capture-phase broken-media fallback (no inline onerror= attribute)
  function handleMediaLoadError(e) {
    const t = e && e.target;
    if (!t || String(t.tagName || '').toUpperCase() !== 'IMG') return;
    if (t.dataset && t.dataset.fallbackApplied === 'true') return;
    if (t.dataset) t.dataset.fallbackApplied = 'true';
    const alt = escapeHtml(t.getAttribute('alt') || 'Diagram unavailable offline');
    const fallbackSvg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 120"><rect width="320" height="120" rx="10" fill="#0f172a" stroke="#334155"/><text x="160" y="64" fill="#94a3b8" font-family="sans-serif" font-size="12" text-anchor="middle">${alt}</text></svg>`;
    t.src = 'data:image/svg+xml,' + encodeURIComponent(fallbackSvg);
  }

  // =========================================================================
  // D-30: DEVELOPER CONSOLE COMPANION (window.EnexisDev & window.AppDev)
  // =========================================================================
  const EnexisDev = Object.freeze({
    help() {
      return [
        'EnexisDev / AppDev Console Companion (v2.2):',
        '  .stats()                       -> Live dataset, language, motion & timer telemetry',
        '  .langs()                       -> List all 3 language modes ("nl" | "en" | "en-nl")',
        '  .lang(mode)                    -> Switch language mode ("nl", "en", or "en-nl")',
        '  .themes()                      -> List all 5 Dark & Daylight studio themes',
        '  .theme(id)                     -> Switch theme (e.g. "midnight-oled", "solar-paper")',
        '  .export(fmt, scope)            -> Return "json" | "csv" | "md" | "css" | "svg" | "html" payload',
        '  .random(scope)                 -> Non-repeating Fisher-Yates discovery ("stations"|"clusters"|"solutions"|"audit"|"glossary")',
        '  .distflow(edgeId, scale, kv)   -> Run exact AC radial DistFlow solver',
        '  .diagnostic()                  -> Return PII-free diagnostic bundle'
      ].join('\n');
    },
    stats() {
      return {
        stations: STATIONS.length,
        clusters: CLUSTERS.length,
        solutions: SOLUTIONS_CATALOG.length,
        auditSources: AUDIT_LEDGER.length,
        glossaryTerms: GLOSSARY_TERMS.length,
        marketEntities: typeof MARKET_ENTITIES !== 'undefined' ? MARKET_ENTITIES.length : 0,
        congestionClaims: typeof CONGESTION_DATA !== 'undefined' && CONGESTION_DATA.evidence_ledger ? CONGESTION_DATA.evidence_ledger.length : 0,
        langMode: currentLangMode,
        glossaryCompareAll,
        activeTab: workspaceState.activeTab,
        theme: currentStudioTheme,
        canAnimate: canAnimate(),
        isFramerMotion: M.isFramerMotion,
        motionEngine: M.isFramerMotion ? ('framer-motion@' + M.version) : 'builtin-spring',
        activeTimers: TimerRegistry.activeCount(),
        latestReqId: AsyncGuard.state.latestReqId,
        isDirty: workspaceState.isDirty
      };
    },
    langs() { return LANG_MODES; },
    lang(mode) { return applyLanguageMode(mode); },
    themes() { return STUDIO_THEMES; },
    theme(id) { applyStudioTheme(id); return currentStudioTheme; },
    export(fmt = 'json', scope = 'active') { return generateExportPayload(fmt, scope).content; },
    random(scope) { return surpriseMeDiscovery(scope); },
    distflow(edgeId = activeOpenSwitch, scale = 1.0, kv = 10) { return solveRadialDistFlowJS(edgeId, scale, kv); },
    diagnostic() { return buildPiiFreeDiagnosticBundle(); },
    _internals: { TimerRegistry, AsyncGuard, ShuffleBag, handleEscapePriorityStack, isEditableTarget, hasCommandModifier, M, canAnimate, evalUnderdampedSpring }
  });

  if (typeof window !== 'undefined') {
    window.EnexisDev = EnexisDev;
    window.AppDev = EnexisDev;
  }

  // =========================================================================
  // CENTRALIZED DELEGATED EVENT BINDING (ZERO INLINE HTML HANDLERS)
  // =========================================================================
  function initDelightEventDelegation() {
    if (typeof document === 'undefined') return;

    // 1. Long-press (420ms) vs short-press on Theme Switcher (D-17)
    const themeBtn = document.getElementById('theme-toggle-btn');
    let longPressTimer = 0;
    let longPressTriggered = false;
    if (themeBtn) {
      themeBtn.addEventListener('pointerdown', (e) => {
        if (e.button && e.button !== 0) return;
        longPressTriggered = false;
        TimerRegistry.clearTimer(longPressTimer);
        longPressTimer = TimerRegistry.setTimer(() => {
          longPressTriggered = true;
          openModal('theme-picker-modal', themeBtn);
        }, 420, 'long-press');
      });
      const cancelHold = () => TimerRegistry.clearTimer(longPressTimer);
      themeBtn.addEventListener('pointerup', cancelHold);
      themeBtn.addEventListener('pointerleave', cancelHold);
      themeBtn.addEventListener('pointercancel', cancelHold);
    }

    // 2. Delegated Click Handler across entire document
    document.addEventListener('click', (e) => {
      const target = e.target;
      if (!target || typeof target.closest !== 'function') return;

      // Close modal when clicking directly on backdrop
      if (target.classList && target.classList.contains('modal-backdrop')) {
        closeModal(target.id);
        return;
      }

      // Close omnibox if clicking outside
      if (!target.closest('.omnibox-wrap')) {
        closeOmniboxPopover();
      }

      // Tactile press feedback on interactive chips/buttons (D-06)
      const btnLike = target.closest('.btn-chip, .lang-btn, .tab-btn, .zoom-btn, .hero-btn-primary, .hero-btn-secondary, .hero-doc-pill');
      if (btnLike) triggerTactilePress(btnLike);

      // Power Copy handler (D-22 & D-23)
      const copyEl = target.closest('[data-copy-kind]');
      if (copyEl) {
        e.stopPropagation();
        const kind = copyEl.getAttribute('data-copy-kind');
        const key = copyEl.getAttribute('data-copy-key');
        const payload = buildPowerCopyString(kind, key, e);
        if (payload) {
          copyTextToClipboard(payload.text);
          const cpLabel = currentLangMode === 'nl'
            ? `Gekopieerd ${payload.fmt === 'JSON Record' ? 'JSON' : '\u2713'}`
            : `Copied ${payload.fmt === 'JSON Record' ? 'JSON' : '\u2713'}`;
          morphCopyButton(copyEl, cpLabel);
          showRichToast({
            title: `${currentLangMode === 'nl' ? 'Gekopieerd' : 'Copied'} ${payload.fmt}: ${payload.title}`,
            detail: payload.text.slice(0, 92),
            swatchColor: payload.swatch,
            badge: 'CLIPBOARD'
          });
        }
        return;
      }

      const actEl = target.closest('[data-action]');
      if (!actEl) return;
      const action = actEl.getAttribute('data-action');

      safeExec(action, () => {
        if (action === 'theme-cycle') {
          if (longPressTriggered) { longPressTriggered = false; return; }
          cycleStudioTheme();
        } else if (action === 'set-lang-mode') {
          applyLanguageMode(actEl.getAttribute('data-lang'));
        } else if (action === 'toggle-glossary-compare') {
          toggleGlossaryCompare();
        } else if (action === 'open-theme-picker') {
          openModal('theme-picker-modal', actEl);
        } else if (action === 'pick-studio-theme') {
          applyStudioTheme(actEl.getAttribute('data-theme-option'));
          closeModal('theme-picker-modal');
        } else if (action === 'open-shortcuts') {
          openModal('shortcut-modal', actEl);
        } else if (action === 'open-glossary') {
          switchTab('tab-glossary');
          const gInp = document.getElementById('glossary-search');
          if (gInp && typeof gInp.focus === 'function') gInp.focus();
        } else if (action === 'open-market') {
          switchTab('tab-market');
          const mInp = document.getElementById('market-search');
          if (mInp && typeof mInp.focus === 'function') mInp.focus();
        } else if (action === 'open-congestion') {
          switchTab('tab-congestion');
          const cInp = document.getElementById('cng-ledger-search');
          if (cInp && typeof cInp.focus === 'function') cInp.focus();
        } else if (action === 'open-export-studio') {
          openExportStudio(actEl);
        } else if (action === 'close-modal') {
          closeModal(actEl.getAttribute('data-modal'));
        } else if (action === 'surprise-me') {
          surpriseMeDiscovery();
        } else if (action === 'toggle-diagnostic') {
          toggleDiagnosticMode();
        } else if (action === 'switch-tab') {
          switchTab(actEl.getAttribute('data-tab'));
          revealActiveTopic(true);
        } else if (action === 'hero-launch') {
          const targetTab = actEl.getAttribute('data-tab') || 'tab-map';
          switchTab(targetTab);
          const navEl = document.getElementById('workspace-nav');
          if (navEl && typeof navEl.scrollIntoView === 'function') {
            navEl.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
          }
        } else if (action === 'select-province') {
          selectProvince(actEl.getAttribute('data-prov'));
        } else if (action === 'zoom-prov') {
          zoomToProvince(actEl.getAttribute('data-prov'));
        } else if (action === 'step-zoom') {
          stepZoom(parseFloat(actEl.getAttribute('data-factor')));
        } else if (action === 'fly-entity') {
          const ent = actEl.getAttribute('data-entity');
          if (workspaceState.activeTab !== 'tab-map') switchTab('tab-map');
          flyToEntity(ent);
        } else if (action === 'omnibox-jump') {
          const jk = actEl.getAttribute('data-jump-kind');
          const ji = parseInt(actEl.getAttribute('data-jump-idx'), 10);
          closeOmniboxPopover();
          if (jk === 'st') { switchTab('tab-map'); flyToEntity('st:' + ji); }
          else if (jk === 'cl') { switchTab('tab-map'); flyToEntity('cl:' + ji); }
          else if (jk === 'sol') {
            switchTab('tab-solutions');
            setSolutionTier('ALL');
            const cards = document.querySelectorAll('#solutions-grid .sol-card');
            if (cards[ji] && cards[ji].scrollIntoView) cards[ji].scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
          } else if (jk === 'glos') {
            jumpToGlossaryTerm(ji);
          } else if (jk === 'mkt') {
            jumpToMarketEntity(ji);
          } else if (jk === 'cng-top5') {
            switchTab('tab-congestion');
            const topSec = document.getElementById('cng-sec-top5');
            if (topSec && topSec.scrollIntoView) topSec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
          } else if (jk === 'cng-ev') {
            switchTab('tab-congestion');
            const evRow = document.getElementById('cng-ev-row-' + ji);
            if (evRow && evRow.scrollIntoView) evRow.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'center' });
          }
        } else if (action === 'clear-omnibox') {
          const inp = document.getElementById('global-quick-search');
          if (inp) { inp.value = ''; inp.focus(); }
          closeOmniboxPopover();
        } else if (action === 'set-switch') {
          setOpenSwitch(actEl.getAttribute('data-edge'));
        } else if (action === 'set-horizon-year') {
          renderTopStationsByYear(parseInt(actEl.getAttribute('data-year'), 10));
        } else if (action === 'set-sol-tier') {
          setSolutionTier(actEl.getAttribute('data-tier'));
        } else if (action === 'set-audit-cat') {
          setAuditCat(actEl.getAttribute('data-cat'));
        } else if (action === 'set-glossary-cat') {
          setGlossaryCat(actEl.getAttribute('data-cat'));
        } else if (action === 'set-market-role') {
          if (typeof setMarketRole === 'function') setMarketRole(actEl.getAttribute('data-role'));
        } else if (action === 'set-mkt-preset') {
          if (typeof applyAllocatiePreset === 'function') applyAllocatiePreset(actEl.getAttribute('data-preset') || 'live2026');
          triggerConfirmPop(actEl);
          markWorkspaceDirty('Allocatie 2.0 preset');
        } else if (action === 'filter-dso-map') {
          const dsoQ = actEl.getAttribute('data-dso-query') || '';
          const mInp = document.getElementById('market-search');
          if (mInp) mInp.value = dsoQ;
          if (typeof setMarketRole === 'function') setMarketRole('TSO & DSO');
        } else if (action === 'select-cng-region' && typeof cngSimState !== 'undefined') {
          const rid = actEl.getAttribute('data-region-id') || 'ALL';
          cngSimState.regionFilter = (cngSimState.regionFilter === rid && actEl.tagName.toLowerCase() === 'path') ? 'ALL' : rid;
          cngSimState.simRegion = cngSimState.regionFilter;
          const rSel = document.getElementById('cng-sim-region');
          if (rSel) rSel.value = cngSimState.simRegion;
          if (typeof renderCongestionCardsAndLedger === 'function') renderCongestionCardsAndLedger(currentLangMode);
          if (typeof animateCongestionGridCascade === 'function') animateCongestionGridCascade('cng-regions-grid');
          syncFlipGlider('cng-regions');
        } else if (action === 'set-cng-intl-fit' && typeof cngSimState !== 'undefined') {
          cngSimState.intlFit = actEl.getAttribute('data-fit') || 'ALL';
          if (typeof renderCongestionCardsAndLedger === 'function') renderCongestionCardsAndLedger(currentLangMode);
          if (typeof animateCongestionGridCascade === 'function') animateCongestionGridCascade('cng-intl-grid');
          syncFlipGlider('cng-intl-fit');
        } else if (action === 'set-cng-verdict' && typeof cngSimState !== 'undefined') {
          cngSimState.nlVerdict = actEl.getAttribute('data-verdict') || 'ALL';
          if (typeof renderCongestionCardsAndLedger === 'function') renderCongestionCardsAndLedger(currentLangMode);
          if (typeof animateCongestionGridCascade === 'function') animateCongestionGridCascade('cng-nltried-grid');
          syncFlipGlider('cng-verdict');
        } else if (action === 'set-cng-mcda-preset' && typeof cngSimState !== 'undefined') {
          const pk = actEl.getAttribute('data-preset') || 'balanced';
          const p = MCDA_PRESETS[pk] || MCDA_PRESETS.balanced;
          cngSimState.mcdaPreset = MCDA_PRESETS[pk] ? pk : 'balanced';
          cngSimState.weights = { cap: p.cap, spd: p.spd, cst: p.cst, fit: p.fit, eq: p.eq };
          if (typeof evalCongestionMcda === 'function') evalCongestionMcda(currentLangMode, true);
          triggerConfirmPop(actEl);
          markWorkspaceDirty('MCDA preset: ' + pk);
        } else if (action === 'toggle-cng-lever' && typeof cngSimState !== 'undefined') {
          const lv = actEl.getAttribute('data-lever');
          if (lv && lv in cngSimState.levers) {
            cngSimState.levers[lv] = !cngSimState.levers[lv];
            if (typeof evalCongestionReliefSim === 'function') evalCongestionReliefSim(true);
            triggerConfirmPop(actEl);
            markWorkspaceDirty('Toggled ' + lv);
          }
        } else if (action === 'set-cng-ledger-cat' && typeof cngSimState !== 'undefined') {
          cngSimState.ledgerCat = actEl.getAttribute('data-cat') || 'ALL';
          if (typeof renderCongestionCardsAndLedger === 'function') renderCongestionCardsAndLedger(currentLangMode);
          if (typeof animateCongestionGridCascade === 'function') animateCongestionGridCascade('cng-ledger-tbody');
          syncFlipGlider('cng-ledger-cat');
        } else if (action === 'jump-cng-sec') {
          const secId = actEl.getAttribute('data-sec');
          document.querySelectorAll('.section-jump-btn').forEach(b => b.classList.toggle('active', b.getAttribute('data-sec') === secId));
          syncFlipGlider('cng-sec-jumps');
          const sec = document.getElementById(secId);
          if (sec && typeof sec.scrollIntoView === 'function') sec.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
        } else if (action === 'reset-active-filters') {
          triggerConfirmPop(actEl);
          resetActiveFilters();
        } else if (action === 'export-stations-csv') {
          exportStationsCSV();
          morphCopyButton(actEl, 'Exported \u2713');
          clearWorkspaceDirty();
        } else if (action === 'export-clusters-csv') {
          exportClustersCSV();
          morphCopyButton(actEl, 'Exported \u2713');
          clearWorkspaceDirty();
        } else if (action === 'export-schema-json') {
          exportSchemaJSON();
          morphCopyButton(actEl, 'Exported \u2713');
          clearWorkspaceDirty();
        } else if (action === 'export-glossary-csv') {
          exportGlossaryCSV();
          morphCopyButton(actEl, 'Exported \u2713');
          clearWorkspaceDirty();
        } else if (action === 'export-market-csv') {
          if (typeof exportMarketCSV === 'function') exportMarketCSV();
          morphCopyButton(actEl, 'Exported \u2713');
          clearWorkspaceDirty();
        } else if (action === 'set-export-fmt') {
          currentExportFormat = actEl.getAttribute('data-fmt') || 'json';
          renderExportStudio();
        } else if (action === 'copy-export-preview') {
          const out = generateExportPayload(currentExportFormat, currentExportScope);
          copyTextToClipboard(out.content);
          morphCopyButton(actEl, 'Copied \u2713');
          clearWorkspaceDirty();
          showRichToast({ title: `Copied ${currentExportFormat.toUpperCase()} Preview`, detail: out.filename, swatchColor: '#10b981', badge: 'EXPORT' });
        } else if (action === 'download-export-preview') {
          const out = generateExportPayload(currentExportFormat, currentExportScope);
          downloadBlob(out.filename, out.content, out.mime);
          morphCopyButton(actEl, 'Downloaded \u2713');
          clearWorkspaceDirty();
          showRichToast({ title: `Downloaded ${out.filename}`, detail: '100% offline Blob export complete', swatchColor: '#38bdf8', badge: 'SAVED' });
        } else if (action === 'trigger-file-input') {
          const fi = document.getElementById('scenario-file-input');
          if (fi) fi.click();
        } else if (action === 'scroll-to-inspector') {
          const insp = document.getElementById('map-inspector');
          if (insp && insp.scrollIntoView) insp.scrollIntoView({ behavior: canAnimate() ? 'smooth' : 'auto', block: 'start' });
        } else if (action === 'recover-workspace') {
          recoverWorkspaceFromFault();
        } else if (action === 'copy-diagnostic') {
          const diag = JSON.stringify(buildPiiFreeDiagnosticBundle(), null, 2);
          copyTextToClipboard(diag);
          morphCopyButton(actEl, 'Copied \u2713');
          showRichToast({ title: 'Diagnostic JSON Copied', detail: 'Zero PII • Ready for bug report', swatchColor: '#38bdf8', badge: 'DIAG' });
        } else if (action === 'download-diagnostic') {
          const diag = JSON.stringify(buildPiiFreeDiagnosticBundle(), null, 2);
          downloadBlob('enexis_v2_diagnostic_bundle.json', diag, 'application/json;charset=utf-8');
        } else if (action === 'bookmark-station') {
          const sIdx = parseInt(actEl.getAttribute('data-station-idx'), 10);
          if (workspaceState.bookmarkedStations.has(sIdx)) workspaceState.bookmarkedStations.delete(sIdx);
          else workspaceState.bookmarkedStations.add(sIdx);
          markWorkspaceDirty('Updated pinned stations');
          selectStation(sIdx);
          triggerConfirmPop(actEl);
          showRichToast({
            title: workspaceState.bookmarkedStations.has(sIdx) ? `Pinned ${STATIONS[sIdx].name}` : `Unpinned ${STATIONS[sIdx].name}`,
            detail: `${workspaceState.bookmarkedStations.size} station(s) pinned in session`,
            swatchColor: '#f59e0b',
            badge: 'PIN'
          });
        }
      });
    });

    // 3. Form / Input / Select Listeners (no inline oninput/onchange)
    const bindInput = (id, ev, handler) => {
      const el = document.getElementById(id);
      if (el) el.addEventListener(ev, handler);
    };
    bindInput('map-color-mode', 'change', () => renderMapNodes());
    bindInput('toggle-clusters', 'change', () => renderMapNodes());
    bindInput('map-quick-jump', 'change', (e) => flyToEntity(e.target.value));
    bindInput('df-load-scale', 'input', () => { markWorkspaceDirty('Adjusted DistFlow load scale'); runLiveDistFlow(); });
    bindInput('df-voltage-kv', 'change', () => { markWorkspaceDirty('Changed DistFlow ring voltage'); runLiveDistFlow(); });
    bindInput('cluster-domain-filter', 'change', () => renderClusterTable());
    bindInput('station-search', 'input', () => { renderStationTable(); syncStateToUrl(); });
    bindInput('station-prov-filter', 'change', () => { renderStationTable(); syncStateToUrl(); });
    bindInput('station-sort', 'change', () => renderStationTable());
    bindInput('schema-dataset-select', 'change', () => renderSchemaTab());
    bindInput('schema-col-search', 'input', () => renderSchemaTab());
    bindInput('sol-search', 'input', () => renderSolutionsTab());
    bindInput('audit-search', 'input', () => renderAuditLedger());
    bindInput('glossary-search', 'input', () => renderGlossaryTab());
    bindInput('market-search', 'input', () => { if (typeof renderMarketTab === 'function') renderMarketTab(); syncStateToUrl(); });
    ['mkt-sim-dynamic', 'mkt-sim-hems', 'mkt-sim-bess'].forEach(simId => {
      bindInput(simId, 'input', (e) => {
        if (typeof allocSimState !== 'undefined' && typeof evalAllocatie2Sim === 'function') {
          allocSimState.preset = 'custom';
          if (simId === 'mkt-sim-dynamic') allocSimState.dynamicPct = Number(e.target.value) || 12;
          else if (simId === 'mkt-sim-hems') allocSimState.hemsPct = Number(e.target.value) || 22;
          else if (simId === 'mkt-sim-bess') allocSimState.bessPct = Number(e.target.value) || 14;
          evalAllocatie2Sim();
          markWorkspaceDirty('Adjusted Allocatie 2.0 slider');
        }
      });
    });
    ['cap', 'spd', 'cst', 'fit', 'eq'].forEach(k => {
      bindInput('mcda-w-' + k, 'input', (e) => {
        if (typeof cngSimState !== 'undefined' && typeof evalCongestionMcda === 'function') {
          cngSimState.mcdaPreset = 'custom';
          cngSimState.weights[k] = Number(e.target.value) || 15;
          evalCongestionMcda(currentLangMode);
          markWorkspaceDirty('Adjusted MCDA weight ' + k);
        }
      });
    });
    bindInput('cng-sim-intensity', 'input', (e) => {
      if (typeof cngSimState !== 'undefined' && typeof evalCongestionReliefSim === 'function') {
        cngSimState.intensityPct = Number(e.target.value) || 80;
        evalCongestionReliefSim(false);
        markWorkspaceDirty('Adjusted relief intensity');
      }
    });
    bindInput('cng-sim-horizon', 'change', (e) => {
      if (typeof cngSimState !== 'undefined' && typeof evalCongestionReliefSim === 'function') {
        cngSimState.horizon = e.target.value;
        evalCongestionReliefSim(true);
      }
    });
    bindInput('cng-sim-region', 'change', (e) => {
      if (typeof cngSimState !== 'undefined' && typeof renderCongestionCardsAndLedger === 'function') {
        cngSimState.simRegion = e.target.value;
        cngSimState.regionFilter = e.target.value;
        renderCongestionCardsAndLedger(currentLangMode);
      }
    });
    bindInput('cng-ledger-search', 'input', (e) => {
      if (typeof cngSimState !== 'undefined' && typeof renderCongestionCardsAndLedger === 'function') {
        cngSimState.ledgerQuery = (e.target.value || '').trim();
        renderCongestionCardsAndLedger(currentLangMode);
      }
    });
    bindInput('export-scope-select', 'change', (e) => { currentExportScope = e.target.value; renderExportStudio(); });
    bindInput('global-quick-search', 'input', (e) => renderOmniboxResults(e.target.value));
    bindInput('scenario-file-input', 'change', (e) => {
      const f = e.target.files && e.target.files[0];
      if (f) handleScenarioFileObject(f);
      e.target.value = '';
    });

    // Shake search input on Enter if 0 results (D-09)
    ['station-search', 'schema-col-search', 'sol-search', 'audit-search', 'glossary-search', 'market-search'].forEach(id => {
      const el = document.getElementById(id);
      if (!el) return;
      el.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && document.querySelector('.tab-panel:not(.hidden) .empty-state-card')) {
          triggerMicroShake(el);
        }
      });
    });

    // 4. Delegated Map Hover / Tooltip & Live RD/WGS84 Telemetry (D-36)
    const mapSvg = document.getElementById('nl-map-svg');
    if (mapSvg) {
      mapSvg.addEventListener('pointermove', (e) => {
        updateMapCoordHud(e.clientX, e.clientY);
        moveMapTooltip(e);
      });
      mapSvg.addEventListener('pointerover', (e) => {
        const t = e.target;
        if (!t || !t.getAttribute) return;
        if (t.hasAttribute('data-station-idx')) {
          const idx = parseInt(t.getAttribute('data-station-idx'), 10);
          const st = STATIONS[idx];
          const [col, , tip] = getStationMetricAndStyle(st, document.getElementById('map-color-mode').value);
          showMapTooltip(
            `<div class="font-bold">${escapeHtml(st.name)} <span class="text-muted">(${escapeHtml(st.voltage)})</span></div>` +
            `<div class="text-muted" style="font-size:10.5px;">${escapeHtml(fmtProv(st.province))} &bull; RD (${st.rd_x}, ${st.rd_y})</div>` +
            `<div class="mt-1 font-semibold" style="color:${col};">${escapeHtml(tip)}</div>` +
            `<div class="mt-1" style="font-size:10.5px;">Enexis: <strong>${escapeHtml(fmtPhase(st.enexis_a))}</strong> | TenneT: <strong>${escapeHtml(fmtPhase(st.tennet_a))}</strong></div>`,
            e
          );
        } else if (t.hasAttribute('data-cluster-idx')) {
          const idx = parseInt(t.getAttribute('data-cluster-idx'), 10);
          const cl = getLocalizedCluster(CLUSTERS[idx]);
          const baseLbl = currentLangMode === 'nl' ? 'Basislast' : 'Baseload';
          showMapTooltip(
            `<div class="font-bold text-cyan">${escapeHtml(cl.name)}</div>` +
            `<div class="text-muted" style="font-size:10.5px;">${escapeHtml(fmtProv(cl.province))} &bull; ${escapeHtml(fmtClusterDomain(cl.domain))}</div>` +
            `<div class="mt-1">${baseLbl}: <strong>~${cl.exist_mw} MW</strong> &rarr; <strong class="text-amber">+${cl.add_mw} MW</strong> ('30–'35)</div>`,
            e
          );
        } else if (t.hasAttribute('data-prov')) {
          showProvTooltip(e, t.getAttribute('data-prov'));
        }
      });
      mapSvg.addEventListener('pointerleave', () => hideMapTooltip());
      mapSvg.addEventListener('focusin', (e) => {
        const t = e.target;
        const hud = document.getElementById('map-coord-hud');
        if (!t || !t.getAttribute || !hud) return;
        const zoomFactor = (620 / Math.max(1, curVB[2])).toFixed(1);
        if (t.hasAttribute('data-station-idx')) {
          const st = STATIONS[parseInt(t.getAttribute('data-station-idx'), 10)];
          if (st) {
            const g = inverseSvgToGeoAndRd(st.svg_x, st.svg_y);
            hud.textContent = `${st.name} \u2022 ${g.lat.toFixed(2)}\u00b0N, ${g.lon.toFixed(2)}\u00b0E \u2022 RD (${st.rd_x}, ${st.rd_y}) \u2022 ${st.def_1st_a} MW \u2022 ${zoomFactor}x`;
          }
        } else if (t.hasAttribute('data-cluster-idx')) {
          const cl = CLUSTERS[parseInt(t.getAttribute('data-cluster-idx'), 10)];
          if (cl) {
            hud.textContent = `${cl.name} \u2022 RD (${cl.rd_x}, ${cl.rd_y}) \u2022 +${cl.add_mw} MW \u2022 ${zoomFactor}x`;
          }
        } else if (t.hasAttribute('data-prov')) {
          const prov = t.getAttribute('data-prov');
          const pSum = PROVINCE_SUMMARIES[prov];
          if (pSum) hud.textContent = `${prov} \u2022 ${pSum.stations} \u2022 ${zoomFactor}x`;
        }
      });
      mapSvg.addEventListener('click', (e) => {
        const t = e.target;
        if (!t || !t.getAttribute) return;
        if (t.hasAttribute('data-station-idx')) {
          e.stopPropagation();
          selectStation(parseInt(t.getAttribute('data-station-idx'), 10));
        } else if (t.hasAttribute('data-cluster-idx')) {
          e.stopPropagation();
          selectCluster(parseInt(t.getAttribute('data-cluster-idx'), 10));
        }
      });
    }

    // 5. Spotlight Sheen & Micro-Parallax on interactive cards (D-08)
    document.addEventListener('pointermove', (e) => {
      if (!canAnimate()) return;
      const card = e.target && e.target.closest ? e.target.closest('[data-spotlight]') : null;
      if (!card) return;
      const rect = card.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      const px = M.clamp(0, 100, ((e.clientX - rect.left) / rect.width) * 100);
      const py = M.clamp(0, 100, ((e.clientY - rect.top) / rect.height) * 100);
      card.style.setProperty('--mx', `${px.toFixed(1)}%`);
      card.style.setProperty('--my', `${py.toFixed(1)}%`);
      if (card.hasAttribute('data-tilt')) {
        const ry = M.transform(px, [0, 100], [-1.8, 1.8]);
        const rx = M.transform(py, [0, 100], [1.8, -1.8]);
        card.style.transform = `perspective(720px) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg)`;
      }
    }, { passive: true });

    document.addEventListener('pointerout', (e) => {
      const spotCard = e.target && e.target.closest ? e.target.closest('[data-spotlight]') : null;
      if (spotCard && (!e.relatedTarget || !spotCard.contains(e.relatedTarget))) {
        spotCard.style.setProperty('--mx', '50%');
        spotCard.style.setProperty('--my', '50%');
        if (spotCard.hasAttribute('data-tilt')) {
          spotCard.style.transform = '';
        }
      }
    }, { passive: true });

    // 6. Drag-and-Drop Dropzone Elevation (D-26)
    const dropEl = document.getElementById('scenario-dropzone');
    if (dropEl) {
      ['dragenter', 'dragover'].forEach(ev => {
        dropEl.addEventListener(ev, (e) => {
          e.preventDefault();
          dropEl.classList.add('drag-active');
        });
      });
      ['dragleave', 'drop'].forEach(ev => {
        dropEl.addEventListener(ev, (e) => {
          e.preventDefault();
          dropEl.classList.remove('drag-active');
        });
      });
      dropEl.addEventListener('drop', (e) => {
        const f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
        if (f) handleScenarioFileObject(f);
      });
    }

    // 7. Global Keyboard Handler (D-11..D-15, D-19)
    document.addEventListener('keydown', (e) => {
      // Cmd/Ctrl + K always focuses global search (D-11)
      if ((e.ctrlKey || e.metaKey) && !e.altKey && (e.key === 'k' || e.key === 'K')) {
        e.preventDefault();
        focusGlobalSearch();
        return;
      }

      // Deterministic Escape Priority Stack (D-15)
      if (e.key === 'Escape') {
        handleEscapePriorityStack(e);
        return;
      }

      // Modal Focus Trap (D-19)
      if (openModalStack.length > 0 && e.key === 'Tab') {
        const top = openModalStack[openModalStack.length - 1];
        const backdrop = document.getElementById(top.id);
        const focusables = getFocusableInside(backdrop);
        if (focusables.length > 0) {
          const first = focusables[0];
          const last = focusables[focusables.length - 1];
          if (e.shiftKey && document.activeElement === first) {
            e.preventDefault();
            last.focus();
          } else if (!e.shiftKey && document.activeElement === last) {
            e.preventDefault();
            first.focus();
          }
        }
        return;
      }

      // Enter / Space activation on non-button focusable elements ([role="button"], .clickable-row, SVG nodes)
      if ((e.key === 'Enter' || e.key === ' ') && e.target && !isEditableTarget(e.target)) {
        const tag = String(e.target.tagName || '').toUpperCase();
        if (tag !== 'BUTTON' && tag !== 'A') {
          if (e.target.hasAttribute && (e.target.hasAttribute('data-action') || e.target.hasAttribute('data-station-idx') || e.target.hasAttribute('data-cluster-idx'))) {
            e.preventDefault();
            e.target.click();
            return;
          }
        }
      }

      // Arrow-key roving tabindex navigation (D-14)
      if (handleRovingArrowNavigation(e)) return;

      // D-13 STRICT NON-HIJACK GUARD: Never fire single-key shortcuts when modifiers are held or inside inputs!
      if (hasCommandModifier(e) || isEditableTarget(e.target) || openModalStack.length > 0) {
        return;
      }

      const key = e.key;
      if (key === '/') {
        e.preventDefault();
        focusGlobalSearch();
      } else if (key === '?') {
        e.preventDefault();
        openModal('shortcut-modal', document.getElementById('shortcuts-btn'));
      } else if (key === '0' || key === 'c' || key === 'C') {
        e.preventDefault();
        switchTab('tab-congestion');
        revealActiveTopic(true);
      } else if (key >= '1' && key <= '9') {
        const tabIds = ['tab-map', 'tab-network', 'tab-contributors', 'tab-stations', 'tab-schema', 'tab-solutions', 'tab-audit', 'tab-glossary', 'tab-market', 'tab-congestion'];
        const tId = tabIds[parseInt(key, 10) - 1];
        if (tId) { e.preventDefault(); switchTab(tId); revealActiveTopic(true); }
      } else if (key === 'g' || key === 'G') {
        e.preventDefault();
        switchTab('tab-glossary');
        const gInp = document.getElementById('glossary-search');
        if (gInp && typeof gInp.focus === 'function') gInp.focus();
      } else if (key === 'm' || key === 'M') {
        e.preventDefault();
        switchTab('tab-market');
        const mInp = document.getElementById('market-search');
        if (mInp && typeof mInp.focus === 'function') mInp.focus();
      } else if (key === 'l' || key === 'L') {
        e.preventDefault();
        cycleLanguageMode();
      } else if (key === 'r' || key === 'R') {
        e.preventDefault();
        surpriseMeDiscovery();
      } else if (key === 't' || key === 'T') {
        e.preventDefault();
        cycleStudioTheme();
      } else if (key === 'e' || key === 'E') {
        e.preventDefault();
        openExportStudio();
      } else if (key === 'd' || key === 'D') {
        e.preventDefault();
        toggleDiagnosticMode();
      } else if (key === 'z' || key === 'Z') {
        e.preventDefault();
        zoomToProvince('ALL');
      } else if (key === '+' || key === '=') {
        e.preventDefault();
        stepZoom(0.75);
      } else if (key === '-' || key === '_') {
        e.preventDefault();
        stepZoom(1.33);
      }
    });

    // 8. Mobile Touch Horizontal Swipe Across Tabs (D-41, strictly <= 960px & outside SVG/scrollable tables)
    let touchStartX = 0, touchStartY = 0, touchValid = false;
    document.addEventListener('touchstart', (e) => {
      if (typeof window !== 'undefined' && window.innerWidth > 960) { touchValid = false; return; }
      if (!e.touches || e.touches.length !== 1) { touchValid = false; return; }
      if (e.target && e.target.closest && e.target.closest('svg, table, .table-frame, .tablist, input, select, .modal-panel')) {
        touchValid = false;
        return;
      }
      touchStartX = e.touches[0].clientX;
      touchStartY = e.touches[0].clientY;
      touchValid = true;
    }, { passive: true });

    document.addEventListener('touchend', (e) => {
      if (!touchValid || !e.changedTouches || !e.changedTouches.length) return;
      touchValid = false;
      const dx = e.changedTouches[0].clientX - touchStartX;
      const dy = e.changedTouches[0].clientY - touchStartY;
      if (Math.abs(dx) >= 72 && Math.abs(dx) > Math.abs(dy) * 2.0) {
        const tabIds = ['tab-map', 'tab-network', 'tab-contributors', 'tab-stations', 'tab-schema', 'tab-solutions', 'tab-audit', 'tab-glossary', 'tab-market', 'tab-congestion'];
        const cur = tabIds.indexOf(workspaceState.activeTab);
        if (cur >= 0) {
          const next = dx < 0 ? Math.min(tabIds.length - 1, cur + 1) : Math.max(0, cur - 1);
          if (next !== cur) { switchTab(tabIds[next]); revealActiveTopic(true); }
        }
      }
    }, { passive: true });

    // 9. Global Error Boundary & Broken Media Fallback (D-38, D-45)
    if (typeof window !== 'undefined') {
      window.addEventListener('error', (e) => {
        if (e && e.target && e.target !== window) {
          handleMediaLoadError(e);
        } else if (e && e.error) {
          recordWorkspaceFault('window.onerror', e.error);
        }
      }, true);
      window.addEventListener('unhandledrejection', (e) => {
        recordWorkspaceFault('unhandledrejection', e && e.reason ? e.reason : 'Unhandled promise rejection');
      });
      window.addEventListener('resize', () => syncAllFlipGliders(true), { passive: true });
    }

    // 10. Top Scroll-Progress Ribbon (D-04) & Viewport Scroll Reveal (D-03)
    const ribbon = document.getElementById('scrollProgressBar');
    if (ribbon) {
      M.scroll((prog) => {
        ribbon.style.transform = `scaleX(${prog.toFixed(4)})`;
      });
    }
    M.inView('[data-scroll-reveal]', (el) => {
      M.animate(el, { opacity: [0.85, 1], y: [8, 0] }, { ...SPRING_DEFAULT, scope: 'inview' });
    }, { amount: 0.08 });

    // 11. Framer Motion Hover-Lift & Tactile Press Micro-Choreography
    M.hover('.subcard[data-spotlight], .card-interactive, .kpi-stat-card, .kpi-card', (el) => {
      if (el.hasAttribute('data-tilt')) return;
      M.animate(el, { y: -2 }, { ...SPRING_SNAPPY, scope: 'hover-lift' });
      return () => {
        M.animate(el, { y: 0 }, { ...SPRING_DEFAULT, scope: 'hover-lift' });
      };
    });
    M.press('.btn-chip, .lang-btn, .tab-btn, .section-jump-btn, .zoom-btn', (el) => {
      M.animate(el, { scale: 0.965 }, { ...SPRING_SNAPPY, scope: 'press' });
      return () => {
        M.animate(el, { scale: 1 }, { ...SPRING_POP, scope: 'press' });
      };
    });
  }
"""
