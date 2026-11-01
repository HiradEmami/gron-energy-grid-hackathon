/* Language layer for the solution drafts: English, Dutch, Farsi (right to left) and Mexican Spanish.
   Classic script, so it works from file://. Each folder's strings.js adds its phrases with
   Draft.i18n.add({ en: {...}, nl: {...}, fa: {...}, 'es-MX': {...} }); phrases are plain strings with {name} placeholders.
   Static text carries data-i18n="key" (text), data-i18n-html="key" (trusted markup from the phrase tables)
   or data-i18n-attr="title:key; aria-label:key". A page script calls Draft.i18n.start() before it renders.
   The language comes from ?lang=, then the visitor's last choice here, then their choice on the research pages
   (enexis_lang_mode: nl stays Dutch, en and en-nl read as English), then the browser, then English. */
(function (root) {
  'use strict';
  const LANGS = Object.freeze({
    en: Object.freeze({ name: 'English', locale: 'en-GB', dir: 'ltr' }),
    nl: Object.freeze({ name: 'Nederlands', locale: 'nl-NL', dir: 'ltr' }),
    fa: Object.freeze({ name: 'فارسی', locale: 'fa-IR', dir: 'rtl' }),
    'es-MX': Object.freeze({ name: 'Español (México)', locale: 'es-MX', dir: 'ltr' }),
  });
  const CODES = Object.keys(LANGS);
  const STORE = 'draft-lang';
  const phrases = Object.fromEntries(CODES.map(code => [code, {}]));

  // 'nl-BE' → 'nl', any Spanish → 'es-MX', anything unknown → null.
  function match(code) {
    if (!code) return null;
    const lower = String(code).toLowerCase();
    const exact = CODES.find(c => c.toLowerCase() === lower);
    if (exact) return exact;
    const base = lower.split('-')[0];
    if (base === 'es') return 'es-MX';
    return CODES.includes(base) ? base : null;
  }

  function choose() {
    if (typeof location === 'undefined') return 'en';
    const asked = match(new URLSearchParams(location.search).get('lang'));
    let stored = null;
    let research = null;
    try {
      if (asked) localStorage.setItem(STORE, asked);
      stored = localStorage.getItem(STORE);
      research = { nl: 'nl', en: 'en', 'en-nl': 'en' }[localStorage.getItem('enexis_lang_mode')] || null;
    } catch (error) { /* storage unavailable: the URL and the browser still decide */ }
    const browser = typeof navigator === 'undefined' ? [] : navigator.languages || [navigator.language];
    return [asked, stored, research, ...browser].map(match).find(Boolean) || 'en';
  }

  const lang = choose();
  const info = LANGS[lang];

  const format = options => new Intl.NumberFormat(info.locale, options);
  const num = (value, digits = 1) => format({ minimumFractionDigits: digits, maximumFractionDigits: digits }).format(Number(value));
  const pct = (share, digits = 1) => format({ style: 'percent', minimumFractionDigits: digits, maximumFractionDigits: digits }).format(Number(share));
  // narrowSymbol: Mexican Spanish would otherwise write "EUR 7.50" instead of "€7.50".
  const money = cents => format({ style: 'currency', currency: 'EUR', currencyDisplay: 'narrowSymbol' }).format(cents / 100);
  // Farsi writes Persian digits; text built from ASCII digits (times, years, IDs) is converted the same way.
  const zero = format({ useGrouping: false }).format(0).charCodeAt(0);
  const digits = text => (zero === 48 ? String(text) : String(text).replace(/[0-9]/g, d => String.fromCharCode(zero + Number(d))));
  // SVG text anchors follow the writing direction: in Farsi 'start' is the right-hand edge.
  const anchor = value => (info.dir === 'rtl' ? { start: 'end', end: 'start' }[value] || value : value);

  function t(key, vars, fallback) {
    let text = phrases[lang][key];
    if (text === undefined) text = phrases.en[key];
    if (text === undefined) text = fallback === undefined ? key : fallback;
    return vars ? text.replace(/\{(\w+)\}/g, (whole, name) => (name in vars ? String(vars[name]) : whole)) : text;
  }

  function add(table) {
    CODES.forEach(code => Object.assign(phrases[code], table[code] || {}));
  }

  function apply(scope) {
    const base = scope || document;
    base.querySelectorAll('[data-i18n]').forEach(el => { el.textContent = t(el.dataset.i18n, null, el.textContent); });
    base.querySelectorAll('[data-i18n-html]').forEach(el => { el.innerHTML = t(el.dataset.i18nHtml, null, el.innerHTML); });
    base.querySelectorAll('[data-i18n-attr]').forEach(el => el.dataset.i18nAttr.split(';').forEach(pair => {
      const [attr, key] = pair.split(':').map(part => part.trim());
      if (attr && key) el.setAttribute(attr, t(key, null, el.getAttribute(attr) || ''));
    }));
  }

  // A demo shown inside a deck's live-demo slide is framed; cross-origin access counts as framed too.
  function isFramed() {
    try { return root.self !== root.top; } catch (error) { return true; }
  }

  // Links between the drafts keep the language, also from file:// where storage may not be shared.
  // Links out to the research pages pass Dutch only: they know en, nl and en-nl, not fa or es-MX.
  // Inside a deck's live-demo frame, page links open in the full window instead of nesting the deck in itself.
  function carry(scope) {
    const framed = isFramed();
    (scope || document).querySelectorAll('a[href], iframe[src]').forEach(el => {
      const attr = el.tagName === 'IFRAME' ? 'src' : 'href';
      const parts = /^([\w./-]+\.html)(#.*)?$/.exec(el.getAttribute(attr) || '');
      if (!parts) return;
      const inside = /\/hackathon-solution-draft\//.test(new URL(parts[1], location.href).pathname);
      const query = inside ? `?lang=${encodeURIComponent(lang)}` : lang === 'nl' ? '?lang=nl' : '';
      el.setAttribute(attr, `${parts[1]}${query}${parts[2] || ''}`);
      if (framed && el.tagName === 'A' && !el.target) el.target = '_top';
    });
  }

  function switcher(host) {
    const select = document.createElement('select');
    select.className = 'lang-select';
    select.setAttribute('aria-label', t('common.language'));
    CODES.forEach(code => {
      const option = new Option(LANGS[code].name, code, false, code === lang);
      option.lang = code;
      option.dir = LANGS[code].dir;
      select.add(option);
    });
    select.addEventListener('change', () => {
      try { localStorage.setItem(STORE, select.value); } catch (error) { /* the URL still carries the choice */ }
      const url = new URL(location.href);
      url.searchParams.set('lang', select.value);
      location.assign(url.href);
    });
    host.replaceChildren(select);
  }

  let started = false;
  function start() {
    if (started || typeof document === 'undefined') return;
    started = true;
    document.documentElement.lang = lang;
    document.documentElement.dir = info.dir;
    // The deck around a framed demo has its own navigation, so the demo hides its site header and topbar (base.css).
    if (isFramed()) document.documentElement.classList.add('framed');
    apply();
    carry();
    document.querySelectorAll('[data-lang-switch]').forEach(switcher);
  }

  // Phrases every page shares: the switcher, the evidence badges and the slide-deck controls.
  add({
    en: {
      'common.language': 'Language',
      'common.openPresentation': 'Open the presentation',
      'common.allDrafts': 'All three drafts',
      'common.demo': 'Demo',
      'common.badge.authored': 'Authored',
      'common.badge.measured': 'Measured',
      'common.badge.official': 'Official',
      'common.legend.authored': 'example input',
      'common.legend.measured': 'public data',
      'common.legend.official': 'a value you enter from an official source',
      'common.checks': 'Checks',
      'common.assumptions': 'Assumptions and limits',
      'common.track2': 'Track 2 · The right regional choice',
      'common.track3': 'Track 3 · Growth within limits',
      'common.track5': 'Track 5 · Choosing priorities',
      'deck.slides': 'Slides',
      'deck.prev': 'Previous slide',
      'deck.next': 'Next slide',
      'deck.notes': 'Notes',
      'deck.full': 'Full screen',
      'deck.cut': '5-min cut',
      'deck.cutTitle': 'Show only the slides for a 5-minute pitch (P)',
      'deck.timerTitle': 'Pitch timer: starts when you leave the first slide; T resets it',
      'deck.notInCut': 'slide {n}, not in the cut',
      'deck.budget': 'About {s} s in the 5-minute cut',
      'deck.openDemo': 'Open the live demo',
      'deck.blocked': 'This server does not allow embedded pages, so the demo opens in its own tab.',
      'deck.demoFallback': 'If the demo does not appear below (some servers block embedded pages), <a href="index.html" target="_blank" rel="noopener">open it in a new tab</a>.',
      'deck.keys': 'N speaker notes · P 5-minute cut · F full screen',
      'deck.illustration': 'Illustration, not data',
      'deck.liveDemo': 'Live demo',
      'deck.sources': 'Sources',
      'deck.sourcesTitle': 'Where the numbers come from',
      'deck.limits': 'Limits',
      'deck.nextSteps': 'Next steps and our ask',
      'deck.status': 'Status: solution draft prepared before the event; reuse rules to be confirmed with the organizers.',
    },
    nl: {
      'common.language': 'Taal',
      'common.openPresentation': 'Open de presentatie',
      'common.allDrafts': 'Alle drie de concepten',
      'common.demo': 'Demo',
      'common.badge.authored': 'Voorbeeld',
      'common.badge.measured': 'Gemeten',
      'common.badge.official': 'Officieel',
      'common.legend.authored': 'door ons opgestelde voorbeeldinvoer',
      'common.legend.measured': 'openbare data',
      'common.legend.official': 'een waarde die je overneemt uit een officiële bron',
      'common.checks': 'Controles',
      'common.assumptions': 'Aannames en grenzen',
      'common.track2': 'Track 2 · De juiste regionale keuze',
      'common.track3': 'Track 3 · Groeien binnen grenzen',
      'common.track5': 'Track 5 · Prioriteiten kiezen',
      'deck.slides': 'Dia’s',
      'deck.prev': 'Vorige dia',
      'deck.next': 'Volgende dia',
      'deck.notes': 'Notities',
      'deck.full': 'Volledig scherm',
      'deck.cut': '5-min-versie',
      'deck.cutTitle': 'Toon alleen de dia’s voor een pitch van 5 minuten (P)',
      'deck.timerTitle': 'Pitchtimer: start zodra je de eerste dia verlaat; T zet hem op nul',
      'deck.notInCut': 'dia {n}, niet in de korte versie',
      'deck.budget': 'Circa {s} s in de 5-minutenversie',
      'deck.openDemo': 'Open de live demo',
      'deck.blocked': 'Deze server staat ingesloten pagina’s niet toe, dus de demo opent in een eigen tabblad.',
      'deck.demoFallback': 'Verschijnt de demo hieronder niet (sommige servers blokkeren ingesloten pagina’s)? <a href="index.html" target="_blank" rel="noopener">Open hem dan in een nieuw tabblad</a>.',
      'deck.keys': 'N sprekersnotities · P 5-minutenversie · F volledig scherm',
      'deck.illustration': 'Illustratie, geen data',
      'deck.liveDemo': 'Live demo',
      'deck.sources': 'Bronnen',
      'deck.sourcesTitle': 'Waar de cijfers vandaan komen',
      'deck.limits': 'Grenzen',
      'deck.nextSteps': 'Volgende stappen en onze vraag',
      'deck.status': 'Status: conceptoplossing, voorbereid vóór het evenement; de regels voor hergebruik bevestigen we nog met de organisatie.',
    },
    fa: {
      'common.language': 'زبان',
      'common.openPresentation': 'باز کردن ارائه',
      'common.allDrafts': 'هر سه پیش‌نویس',
      'common.demo': 'دمو',
      'common.badge.authored': 'نمونه',
      'common.badge.measured': 'اندازه‌گیری‌شده',
      'common.badge.official': 'رسمی',
      'common.legend.authored': 'ورودی نمونه که خودمان تهیه کرده‌ایم',
      'common.legend.measured': 'داده‌های عمومی',
      'common.legend.official': 'مقداری که از یک منبع رسمی وارد می‌کنید',
      'common.checks': 'بررسی‌ها',
      'common.assumptions': 'فرض‌ها و محدودیت‌ها',
      'common.track2': 'مسیر ۲ · انتخاب درست منطقه‌ای',
      'common.track3': 'مسیر ۳ · رشد در چارچوب محدودیت‌ها',
      'common.track5': 'مسیر ۵ · انتخاب اولویت‌ها',
      'deck.slides': 'اسلایدها',
      'deck.prev': 'اسلاید قبلی',
      'deck.next': 'اسلاید بعدی',
      'deck.notes': 'یادداشت‌ها',
      'deck.full': 'تمام‌صفحه',
      'deck.cut': 'نسخهٔ ۵ دقیقه‌ای',
      'deck.cutTitle': 'فقط اسلایدهای ارائهٔ ۵ دقیقه‌ای را نشان بده (P)',
      'deck.timerTitle': 'زمان‌سنج ارائه: با ترک اسلاید اول شروع می‌شود؛ T آن را صفر می‌کند',
      'deck.notInCut': 'اسلاید {n}، خارج از نسخهٔ کوتاه',
      'deck.budget': 'حدود {s} ثانیه در نسخهٔ ۵ دقیقه‌ای',
      'deck.openDemo': 'باز کردن دموی زنده',
      'deck.blocked': 'این سرور اجازهٔ نمایش صفحه‌های جاسازی‌شده را نمی‌دهد، پس دمو در زبانهٔ جداگانه باز می‌شود.',
      'deck.demoFallback': 'اگر دمو در پایین نمایش داده نشد (برخی سرورها صفحه‌های جاسازی‌شده را مسدود می‌کنند)، <a href="index.html" target="_blank" rel="noopener">آن را در زبانهٔ تازه باز کنید</a>.',
      'deck.keys': 'N یادداشت‌های ارائه‌دهنده · P نسخهٔ ۵ دقیقه‌ای · F تمام‌صفحه',
      'deck.illustration': 'تصویرسازی، نه داده',
      'deck.liveDemo': 'دموی زنده',
      'deck.sources': 'منابع',
      'deck.sourcesTitle': 'این اعداد از کجا می‌آیند',
      'deck.limits': 'محدودیت‌ها',
      'deck.nextSteps': 'گام‌های بعدی و درخواست ما',
      'deck.status': 'وضعیت: پیش‌نویس راه‌حل که پیش از رویداد آماده شده است؛ قواعد استفادهٔ دوباره هنوز باید با برگزارکنندگان تأیید شود.',
    },
    'es-MX': {
      'common.language': 'Idioma',
      'common.openPresentation': 'Abrir la presentación',
      'common.allDrafts': 'Los tres borradores',
      'common.demo': 'Demo',
      'common.badge.authored': 'Ejemplo',
      'common.badge.measured': 'Medido',
      'common.badge.official': 'Oficial',
      'common.legend.authored': 'dato de ejemplo elaborado por nosotros',
      'common.legend.measured': 'datos públicos',
      'common.legend.official': 'un valor que tomas de una fuente oficial',
      'common.checks': 'Verificaciones',
      'common.assumptions': 'Supuestos y límites',
      'common.track2': 'Track 2 · La decisión regional correcta',
      'common.track3': 'Track 3 · Crecer dentro de los límites',
      'common.track5': 'Track 5 · Elegir prioridades',
      'deck.slides': 'Diapositivas',
      'deck.prev': 'Diapositiva anterior',
      'deck.next': 'Diapositiva siguiente',
      'deck.notes': 'Notas',
      'deck.full': 'Pantalla completa',
      'deck.cut': 'Versión de 5 min',
      'deck.cutTitle': 'Mostrar solo las diapositivas del pitch de 5 minutos (P)',
      'deck.timerTitle': 'Cronómetro del pitch: arranca al salir de la primera diapositiva; T lo reinicia',
      'deck.notInCut': 'diapositiva {n}, fuera de la versión corta',
      'deck.budget': 'Unos {s} s en la versión de 5 minutos',
      'deck.openDemo': 'Abrir la demo en vivo',
      'deck.blocked': 'Este servidor no permite páginas incrustadas, así que la demo se abre en su propia pestaña.',
      'deck.demoFallback': 'Si la demo no aparece abajo (algunos servidores bloquean páginas incrustadas), <a href="index.html" target="_blank" rel="noopener">ábrela en una pestaña nueva</a>.',
      'deck.keys': 'N notas del orador · P versión de 5 minutos · F pantalla completa',
      'deck.illustration': 'Ilustración, no datos',
      'deck.liveDemo': 'Demo en vivo',
      'deck.sources': 'Fuentes',
      'deck.sourcesTitle': 'De dónde salen los números',
      'deck.limits': 'Límites',
      'deck.nextSteps': 'Próximos pasos y nuestra petición',
      'deck.status': 'Estado: borrador de solución preparado antes del evento; las reglas de reutilización están por confirmarse con los organizadores.',
    },
  });

  // Site navigation labels in four languages.
  // site-nav:start (generated by src/stamp_site_nav.py from src/site_nav.py; do not edit by hand)
  add({
    "en": {
      "sitenav.brand": "Grid Congestion NL",
      "sitenav.chapter.research": "Research",
      "sitenav.chapter.prep": "Prep",
      "sitenav.chapter.solutions": "Solutions",
      "sitenav.chapter.library": "Library",
      "sitenav.research.start": "Start here",
      "sitenav.teaser.research.start": "The Dutch grid in three minutes: why it is full and what this site covers.",
      "sitenav.research.3d": "3D grid model",
      "sitenav.teaser.research.3d": "See how congestion happens, step by step, in an illustrative 3D model.",
      "sitenav.research.scale": "Cost & scale",
      "sitenav.teaser.research.scale": "How big is the problem? Costs, queues and capacity, each with its source.",
      "sitenav.research.atlas": "Grid atlas",
      "sitenav.teaser.research.atlas": "The evidence, station by station: 119 Enexis substations on the map.",
      "sitenav.research.market": "Energy market",
      "sitenav.teaser.research.market": "Who runs the system: grid operators, suppliers, EDSN and how market data flows.",
      "sitenav.research.top5": "Costs & top-5 solutions",
      "sitenav.short.research.top5": "Top-5 solutions",
      "sitenav.teaser.research.top5": "What can be done: what congestion costs, and five directions that ease it.",
      "sitenav.prep.powerup": "PowerUp Drenthe 2026",
      "sitenav.teaser.prep.powerup": "The challenge: the PowerUp Drenthe hackathon, its five tracks and the regional context.",
      "sitenav.prep.ideas": "Ideas compared",
      "sitenav.teaser.prep.ideas": "Ten ideas, weighed by three separate review panels whose votes are never pooled.",
      "sitenav.prep.guide": "Prep guide",
      "sitenav.teaser.prep.guide": "The shortlisted three in depth: data, demo plan, pitch and open questions.",
      "sitenav.solutions.overview": "Our solutions",
      "sitenav.teaser.solutions.overview": "Three working demos, each with its own pitch deck.",
      "sitenav.solutions.buurtsynergie": "BuurtSynergie",
      "sitenav.teaser.solutions.buurtsynergie": "Share one grid limit as a business park, and see who pays the shared peak.",
      "sitenav.solutions.donkompas": "DON-Kompas",
      "sitenav.teaser.solutions.donkompas": "Choose which work packages to investigate first, and see exactly what would change the answer.",
      "sitenav.solutions.maatregelpaspoort": "MaatregelPaspoort",
      "sitenav.teaser.solutions.maatregelpaspoort": "Turn a station's planning record into the next good question for the grid operator.",
      "sitenav.library": "Library",
      "sitenav.teaser.library": "Every document, dataset and figure behind the numbers.",
      "sitenav.ui.skip": "Skip to content",
      "sitenav.ui.allPages": "All pages",
      "sitenav.ui.menu": "Menu",
      "sitenav.ui.story": "The story",
      "sitenav.ui.youAreHere": "You are here",
      "sitenav.ui.next": "Next in the story",
      "sitenav.ui.continue": "Continue",
      "sitenav.ui.previous": "Previous",
      "sitenav.ui.startsChapter": "Starts chapter {n}: {chapter}",
      "sitenav.ui.backToStart": "Back to the start",
      "sitenav.ui.backToSite": "Back to the site",
      "sitenav.ui.englishOnly": "English only",
      "sitenav.ui.demo": "Demo",
      "sitenav.ui.pitchDeck": "Pitch deck",
      "sitenav.ui.nextIdea": "Next: {name}",
      "sitenav.ui.tools": "Tools",
      "sitenav.ui.language": "Language",
      "sitenav.ui.chapterOf": "Chapter {n} of 3",
      "sitenav.ui.newHere": "New here? Start with the story (3 min)",
      "sitenav.library.series": "Reading series",
      "sitenav.library.reports": "Reports",
      "sitenav.library.evidence": "Evidence & fact check",
      "sitenav.library.panels": "Hackathon review panels",
      "sitenav.library.data": "Data, schemas & figures",
      "sitenav.library.about": "About the project"
    },
    "nl": {
      "sitenav.brand": "Netcongestie NL",
      "sitenav.chapter.research": "Onderzoek",
      "sitenav.chapter.prep": "Voorbereiding",
      "sitenav.chapter.solutions": "Oplossingen",
      "sitenav.chapter.library": "Bibliotheek",
      "sitenav.research.start": "Begin hier",
      "sitenav.teaser.research.start": "Het Nederlandse net in drie minuten: waarom het vol is en wat deze site behandelt.",
      "sitenav.research.3d": "3D-netmodel",
      "sitenav.teaser.research.3d": "Zie stap voor stap hoe congestie ontstaat, in een illustratief 3D-model.",
      "sitenav.research.scale": "Kosten & schaal",
      "sitenav.teaser.research.scale": "Hoe groot is het probleem? Kosten, wachtrijen en capaciteit, elk met bron.",
      "sitenav.research.atlas": "Netatlas",
      "sitenav.teaser.research.atlas": "Het bewijs, station voor station: 119 Enexis-stations op de kaart.",
      "sitenav.research.market": "Energiemarkt",
      "sitenav.teaser.research.market": "Wie het systeem draait: netbeheerders, leveranciers, EDSN en hoe marktdata stroomt.",
      "sitenav.research.top5": "Kosten & top-5 oplossingen",
      "sitenav.short.research.top5": "Top-5 oplossingen",
      "sitenav.teaser.research.top5": "Wat er kan: wat congestie kost, en vijf richtingen die haar verlichten.",
      "sitenav.prep.powerup": "PowerUp Drenthe 2026",
      "sitenav.teaser.prep.powerup": "De uitdaging: de PowerUp Drenthe-hackathon, de vijf tracks en de regionale context.",
      "sitenav.prep.ideas": "Ideeën vergeleken",
      "sitenav.teaser.prep.ideas": "Tien ideeën, gewogen door drie afzonderlijke reviewpanels waarvan de stemmen nooit worden samengevoegd.",
      "sitenav.prep.guide": "Voorbereidingsgids",
      "sitenav.teaser.prep.guide": "De drie ideeën van de shortlist in detail: data, demoplan, pitch en open vragen.",
      "sitenav.solutions.overview": "Onze oplossingen",
      "sitenav.teaser.solutions.overview": "Drie werkende demo's, elk met een eigen pitchdeck.",
      "sitenav.solutions.buurtsynergie": "BuurtSynergie",
      "sitenav.teaser.solutions.buurtsynergie": "Deel als bedrijventerrein één netgrens en zie wie de gedeelde piek betaalt.",
      "sitenav.solutions.donkompas": "DON-Kompas",
      "sitenav.teaser.solutions.donkompas": "Kies welke werkpakketten je eerst onderzoekt, en zie precies wat het antwoord zou veranderen.",
      "sitenav.solutions.maatregelpaspoort": "MaatregelPaspoort",
      "sitenav.teaser.solutions.maatregelpaspoort": "Maak van het planningsrecord van een station de volgende goede vraag aan de netbeheerder.",
      "sitenav.library": "Bibliotheek",
      "sitenav.teaser.library": "Elk document, elke dataset en elke figuur achter de cijfers.",
      "sitenav.ui.skip": "Naar de inhoud",
      "sitenav.ui.allPages": "Alle pagina's",
      "sitenav.ui.menu": "Menu",
      "sitenav.ui.story": "Het verhaal",
      "sitenav.ui.youAreHere": "Je bent hier",
      "sitenav.ui.next": "Volgende in het verhaal",
      "sitenav.ui.continue": "Verder",
      "sitenav.ui.previous": "Vorige",
      "sitenav.ui.startsChapter": "Begint hoofdstuk {n}: {chapter}",
      "sitenav.ui.backToStart": "Terug naar het begin",
      "sitenav.ui.backToSite": "Terug naar de site",
      "sitenav.ui.englishOnly": "Alleen Engels",
      "sitenav.ui.demo": "Demo",
      "sitenav.ui.pitchDeck": "Pitchdeck",
      "sitenav.ui.nextIdea": "Volgende: {name}",
      "sitenav.ui.tools": "Tools",
      "sitenav.ui.language": "Taal",
      "sitenav.ui.chapterOf": "Hoofdstuk {n} van 3",
      "sitenav.ui.newHere": "Nieuw hier? Begin bij het verhaal (3 min)",
      "sitenav.library.series": "Leesreeks",
      "sitenav.library.reports": "Rapporten",
      "sitenav.library.evidence": "Bewijs & factcheck",
      "sitenav.library.panels": "Reviewpanels hackathon",
      "sitenav.library.data": "Data, schema's & figuren",
      "sitenav.library.about": "Over het project"
    },
    "fa": {
      "sitenav.brand": "تراکم شبکهٔ هلند",
      "sitenav.chapter.research": "پژوهش",
      "sitenav.chapter.prep": "آمادگی",
      "sitenav.chapter.solutions": "راه‌حل‌ها",
      "sitenav.chapter.library": "کتابخانه",
      "sitenav.research.start": "از اینجا شروع کنید",
      "sitenav.teaser.research.start": "شبکهٔ برق هلند در سه دقیقه: چرا پر است و این سایت به چه می‌پردازد.",
      "sitenav.research.3d": "مدل سه‌بعدی شبکه",
      "sitenav.teaser.research.3d": "ببینید تراکم شبکه چگونه گام‌به‌گام رخ می‌دهد، در یک مدل سه‌بعدی نمایشی.",
      "sitenav.research.scale": "هزینه و ابعاد",
      "sitenav.teaser.research.scale": "مشکل چقدر بزرگ است؟ هزینه‌ها، صف‌های انتظار و ظرفیت، هر کدام با منبع.",
      "sitenav.research.atlas": "اطلس شبکه",
      "sitenav.teaser.research.atlas": "شواهد، پست به پست: ۱۱۹ پست Enexis روی نقشه.",
      "sitenav.research.market": "بازار انرژی",
      "sitenav.teaser.research.market": "چه کسی سیستم را اداره می‌کند: اپراتورهای شبکه، تأمین‌کنندگان، EDSN و جریان داده‌های بازار.",
      "sitenav.research.top5": "هزینه‌ها و ۵ راه‌حل برتر",
      "sitenav.short.research.top5": "۵ راه‌حل برتر",
      "sitenav.teaser.research.top5": "چه می‌توان کرد: هزینهٔ تراکم شبکه و پنج مسیری که آن را کاهش می‌دهند.",
      "sitenav.prep.powerup": "PowerUp Drenthe 2026",
      "sitenav.teaser.prep.powerup": "چالش: هکاتون PowerUp Drenthe، پنج مسیر آن و زمینهٔ منطقه‌ای.",
      "sitenav.prep.ideas": "مقایسهٔ ایده‌ها",
      "sitenav.teaser.prep.ideas": "ده ایده، سنجیده‌شده توسط سه هیئت بررسی جداگانه که آرایشان هرگز با هم جمع نمی‌شود.",
      "sitenav.prep.guide": "راهنمای آمادگی",
      "sitenav.teaser.prep.guide": "سه ایدهٔ برگزیده به‌تفصیل: داده، طرح دمو، ارائه و پرسش‌های باز.",
      "sitenav.solutions.overview": "راه‌حل‌های ما",
      "sitenav.teaser.solutions.overview": "سه دموی کارا، هر کدام با ارائهٔ خودش.",
      "sitenav.solutions.buurtsynergie": "BuurtSynergie",
      "sitenav.teaser.solutions.buurtsynergie": "یک سقف شبکه را در شهرک صنعتی با هم تقسیم کنید و ببینید چه کسی هزینهٔ پیک مشترک را می‌دهد.",
      "sitenav.solutions.donkompas": "DON-Kompas",
      "sitenav.teaser.solutions.donkompas": "انتخاب کنید کدام بسته‌های کاری اول بررسی شوند و دقیقاً ببینید چه چیزی پاسخ را تغییر می‌دهد.",
      "sitenav.solutions.maatregelpaspoort": "MaatregelPaspoort",
      "sitenav.teaser.solutions.maatregelpaspoort": "سابقهٔ برنامه‌ریزی یک پست را به پرسش خوب بعدی برای اپراتور شبکه تبدیل کنید.",
      "sitenav.library": "کتابخانه",
      "sitenav.teaser.library": "همهٔ اسناد، داده‌ها و تصاویر پشت این اعداد.",
      "sitenav.ui.skip": "پرش به محتوا",
      "sitenav.ui.allPages": "همهٔ صفحه‌ها",
      "sitenav.ui.menu": "منو",
      "sitenav.ui.story": "داستان",
      "sitenav.ui.youAreHere": "شما اینجا هستید",
      "sitenav.ui.next": "بعدی در داستان",
      "sitenav.ui.continue": "ادامه",
      "sitenav.ui.previous": "قبلی",
      "sitenav.ui.startsChapter": "آغاز فصل {n}: {chapter}",
      "sitenav.ui.backToStart": "بازگشت به آغاز",
      "sitenav.ui.backToSite": "بازگشت به سایت",
      "sitenav.ui.englishOnly": "فقط انگلیسی",
      "sitenav.ui.demo": "دمو",
      "sitenav.ui.pitchDeck": "ارائه",
      "sitenav.ui.nextIdea": "بعدی: {name}",
      "sitenav.ui.tools": "ابزارها",
      "sitenav.ui.language": "زبان",
      "sitenav.ui.chapterOf": "فصل {n} از ۳",
      "sitenav.ui.newHere": "تازه آمده‌اید؟ از داستان شروع کنید (۳ دقیقه)",
      "sitenav.library.series": "مجموعهٔ خواندنی",
      "sitenav.library.reports": "گزارش‌ها",
      "sitenav.library.evidence": "شواهد و راستی‌آزمایی",
      "sitenav.library.panels": "هیئت‌های بررسی هکاتون",
      "sitenav.library.data": "داده‌ها، طرح‌واره‌ها و تصاویر",
      "sitenav.library.about": "دربارهٔ پروژه"
    },
    "es-MX": {
      "sitenav.brand": "Congestión de la red NL",
      "sitenav.chapter.research": "Investigación",
      "sitenav.chapter.prep": "Preparación",
      "sitenav.chapter.solutions": "Soluciones",
      "sitenav.chapter.library": "Biblioteca",
      "sitenav.research.start": "Empieza aquí",
      "sitenav.teaser.research.start": "La red neerlandesa en tres minutos: por qué está llena y qué cubre este sitio.",
      "sitenav.research.3d": "Modelo 3D de la red",
      "sitenav.teaser.research.3d": "Mira paso a paso cómo se produce la congestión, en un modelo 3D ilustrativo.",
      "sitenav.research.scale": "Costo y escala",
      "sitenav.teaser.research.scale": "¿Qué tan grande es el problema? Costos, filas de espera y capacidad, cada uno con su fuente.",
      "sitenav.research.atlas": "Atlas de la red",
      "sitenav.teaser.research.atlas": "La evidencia, subestación por subestación: 119 subestaciones de Enexis en el mapa.",
      "sitenav.research.market": "Mercado de energía",
      "sitenav.teaser.research.market": "Quién opera el sistema: operadores de red, suministradores, EDSN y cómo fluyen los datos del mercado.",
      "sitenav.research.top5": "Costos y 5 mejores soluciones",
      "sitenav.short.research.top5": "5 mejores soluciones",
      "sitenav.teaser.research.top5": "Qué se puede hacer: cuánto cuesta la congestión y cinco líneas que la alivian.",
      "sitenav.prep.powerup": "PowerUp Drenthe 2026",
      "sitenav.teaser.prep.powerup": "El reto: el hackatón PowerUp Drenthe, sus cinco tracks y el contexto regional.",
      "sitenav.prep.ideas": "Ideas comparadas",
      "sitenav.teaser.prep.ideas": "Diez ideas, evaluadas por tres paneles de revisión independientes cuyos votos nunca se suman.",
      "sitenav.prep.guide": "Guía de preparación",
      "sitenav.teaser.prep.guide": "Las tres ideas finalistas a fondo: datos, plan de demo, pitch y preguntas abiertas.",
      "sitenav.solutions.overview": "Nuestras soluciones",
      "sitenav.teaser.solutions.overview": "Tres demos funcionales, cada una con su propio pitch.",
      "sitenav.solutions.buurtsynergie": "BuurtSynergie",
      "sitenav.teaser.solutions.buurtsynergie": "Comparte un límite de red como parque industrial y mira quién paga el pico compartido.",
      "sitenav.solutions.donkompas": "DON-Kompas",
      "sitenav.teaser.solutions.donkompas": "Elige qué paquetes de trabajo investigar primero y mira exactamente qué cambiaría la respuesta.",
      "sitenav.solutions.maatregelpaspoort": "MaatregelPaspoort",
      "sitenav.teaser.solutions.maatregelpaspoort": "Convierte el registro de planeación de una subestación en la siguiente buena pregunta para el operador de red.",
      "sitenav.library": "Biblioteca",
      "sitenav.teaser.library": "Cada documento, conjunto de datos y figura detrás de los números.",
      "sitenav.ui.skip": "Saltar al contenido",
      "sitenav.ui.allPages": "Todas las páginas",
      "sitenav.ui.menu": "Menú",
      "sitenav.ui.story": "La historia",
      "sitenav.ui.youAreHere": "Estás aquí",
      "sitenav.ui.next": "Siguiente en la historia",
      "sitenav.ui.continue": "Continuar",
      "sitenav.ui.previous": "Anterior",
      "sitenav.ui.startsChapter": "Comienza el capítulo {n}: {chapter}",
      "sitenav.ui.backToStart": "Volver al inicio",
      "sitenav.ui.backToSite": "Volver al sitio",
      "sitenav.ui.englishOnly": "Solo en inglés",
      "sitenav.ui.demo": "Demo",
      "sitenav.ui.pitchDeck": "Pitch",
      "sitenav.ui.nextIdea": "Siguiente: {name}",
      "sitenav.ui.tools": "Herramientas",
      "sitenav.ui.language": "Idioma",
      "sitenav.ui.chapterOf": "Capítulo {n} de 3",
      "sitenav.ui.newHere": "¿Eres nuevo? Empieza por la historia (3 min)",
      "sitenav.library.series": "Serie de lectura",
      "sitenav.library.reports": "Informes",
      "sitenav.library.evidence": "Evidencia y verificación",
      "sitenav.library.panels": "Paneles de revisión del hackatón",
      "sitenav.library.data": "Datos, esquemas y figuras",
      "sitenav.library.about": "Sobre el proyecto"
    }
  });
  // site-nav:end

  root.Draft = Object.assign(root.Draft || {}, {
    i18n: Object.freeze({ LANGS, CODES, lang, locale: info.locale, dir: info.dir, phrases, match, add, t, num, pct, money, digits, anchor, apply, carry, start, isFramed }),
  });
})(globalThis);
