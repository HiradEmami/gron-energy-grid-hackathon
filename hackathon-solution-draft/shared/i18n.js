/* Language layer for the solution drafts: English, Dutch, Farsi (right to left) and Mexican Spanish.
   Classic script, so it works from file://. Each folder's strings.js adds its phrases with
   Draft.i18n.add({ en: {...}, nl: {...}, fa: {...}, 'es-MX': {...} }); phrases are plain strings with {name} placeholders.
   Static text carries data-i18n="key" (text), data-i18n-html="key" (trusted markup from the phrase tables)
   or data-i18n-attr="title:key; aria-label:key". A page script calls Draft.i18n.start() before it renders.
   The language comes from ?lang=, then the visitor's last choice, then the browser, then English. */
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
    try {
      if (asked) localStorage.setItem(STORE, asked);
      stored = localStorage.getItem(STORE);
    } catch (error) { /* storage unavailable: the URL and the browser still decide */ }
    const browser = typeof navigator === 'undefined' ? [] : navigator.languages || [navigator.language];
    return [asked, stored, ...browser].map(match).find(Boolean) || 'en';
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

  // Links between the drafts keep the language, also from file:// where storage may not be shared.
  function carry(scope) {
    (scope || document).querySelectorAll('a[href], iframe[src]').forEach(el => {
      const attr = el.tagName === 'IFRAME' ? 'src' : 'href';
      const parts = /^([\w./-]+\.html)(#.*)?$/.exec(el.getAttribute(attr) || '');
      if (parts) el.setAttribute(attr, `${parts[1]}?lang=${encodeURIComponent(lang)}${parts[2] || ''}`);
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
    apply();
    carry();
    document.querySelectorAll('[data-lang-switch]').forEach(switcher);
  }

  // Phrases every page shares: the switcher, the evidence badges and the slide-deck controls.
  add({
    en: {
      'common.language': 'Language',
      'common.presentation': 'Presentation',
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
      'common.presentation': 'Presentatie',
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
      'common.presentation': 'ارائه',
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
      'common.presentation': 'Presentación',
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

  root.Draft = Object.assign(root.Draft || {}, {
    i18n: Object.freeze({ LANGS, CODES, lang, locale: info.locale, dir: info.dir, phrases, match, add, t, num, pct, money, digits, anchor, apply, carry, start }),
  });
})(globalThis);
