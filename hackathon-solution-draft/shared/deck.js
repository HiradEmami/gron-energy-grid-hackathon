/* Slide deck controller: arrows, PageUp/PageDown, Space, Home/End, N for notes, F for fullscreen, URL #n.
   P toggles the 5-minute cut (slides marked data-pitch="seconds"); its timer starts on the first move and T resets it.
   Letter keys match by position, so they also work on a Persian keyboard layout. Needs shared/i18n.js. */
(function () {
  'use strict';
  const I = window.Draft.i18n;
  const PITCH_SECONDS = 300;
  const stage = document.querySelector('.stage');
  const slides = [...document.querySelectorAll('.slide')];
  const cut = slides.map((_, i) => i).filter(i => slides[i].hasAttribute('data-pitch'));
  const nav = document.querySelector('.deck-nav');
  const count = document.getElementById('deck-count');
  const bar = document.querySelector('.deck-progress');
  let current = 0;
  let pitch = false;
  let started = null;
  let ticker = null;

  // The cut button and timer are added here so the three decks share one implementation.
  const pitchButton = Object.assign(document.createElement('button'), { type: 'button', textContent: I.t('deck.cut'), title: I.t('deck.cutTitle') });
  pitchButton.dataset.go = 'pitch';
  pitchButton.setAttribute('aria-pressed', 'false');
  const clock = Object.assign(document.createElement('span'), { className: 'deck-timer', hidden: true, title: I.t('deck.timerTitle') });
  clock.setAttribute('role', 'timer');
  if (cut.length) nav.insertBefore(pitchButton, nav.querySelector('[data-go="notes"]'));
  nav.insertBefore(clock, count);
  // Site links in the bar: all solutions before the Demo link, and on to the next idea (the Library after the last one).
  const demoLink = nav.querySelector('a[href^="index.html"]');
  if (demoLink) {
    demoLink.before(Object.assign(document.createElement('a'), { href: '../index.html', textContent: I.t('sitenav.solutions.overview') }));
    const { nextHref, nextKey } = document.body.dataset;
    if (nextHref && nextKey) demoLink.after(Object.assign(document.createElement('a'), { href: nextHref, textContent: I.t('sitenav.ui.nextIdea', { name: I.t(nextKey) }) }));
    I.carry(nav);
  }
  slides.forEach(slide => {
    const notes = slide.querySelector('.notes');
    if (notes && slide.dataset.pitch) notes.dataset.budget = I.t('deck.budget', { s: I.digits(slide.dataset.pitch) });
  });

  function fit() {
    const scale = Math.min(window.innerWidth / 1280, (window.innerHeight - 56) / 720);
    stage.style.transform = `translate(-50%, -50%) scale(${scale})`;
  }

  const order = () => (pitch ? cut : slides.map((_, i) => i));
  const clockText = s => I.digits(`${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`);

  // Planned time at the end of the current slide, from the data-pitch budgets.
  function plannedEnd() {
    let total = 0;
    for (const i of cut) {
      total += Number(slides[i].dataset.pitch) || 0;
      if (i >= current) break;
    }
    return total;
  }

  function tick() {
    const elapsed = started === null ? 0 : (Date.now() - started) / 1000;
    clock.textContent = `${clockText(elapsed)} / ${clockText(PITCH_SECONDS)}`;
    clock.classList.toggle('over', elapsed > PITCH_SECONDS);
    clock.classList.toggle('late', started !== null && elapsed <= PITCH_SECONDS && elapsed > plannedEnd() + 10);
  }

  function resetClock() {
    clearInterval(ticker);
    ticker = null;
    started = null;
    tick();
  }

  function show(index) {
    current = Math.max(0, Math.min(slides.length - 1, index));
    slides.forEach((slide, i) => { slide.hidden = i !== current; });
    const list = order();
    const position = list.indexOf(current);
    if (pitch) count.textContent = position < 0 ? I.t('deck.notInCut', { n: I.digits(current + 1) }) : I.digits(`${position + 1} / ${list.length}`);
    else count.textContent = I.digits(`${current + 1} / ${slides.length}`);
    bar.style.width = `${100 * (position < 0 ? current + 1 : position + 1) / (position < 0 ? slides.length : list.length)}%`;
    if (location.hash !== `#${current + 1}`) history.replaceState(null, '', `#${current + 1}`);
    document.title = `${slides[current].dataset.title || ''} · ${document.body.dataset.deck || ''}`;
    if (pitch) tick();
    slides[current].dispatchEvent(new CustomEvent('slideshown', { bubbles: true }));
  }

  function step(direction) {
    const list = order();
    const target = direction > 0 ? list.find(i => i > current) : [...list].reverse().find(i => i < current);
    if (target === undefined) return;
    if (pitch && started === null && direction > 0) {
      started = Date.now();
      ticker = setInterval(tick, 500);
    }
    show(target);
  }

  function setPitch(on) {
    pitch = on && cut.length > 0;
    document.body.classList.toggle('pitch', pitch);
    pitchButton.setAttribute('aria-pressed', String(pitch));
    clock.hidden = !pitch;
    try { sessionStorage.setItem('deck-pitch', pitch ? '1' : ''); } catch (error) { /* storage unavailable: the cut still works for this view */ }
    if (!pitch) resetClock();
    show(pitch && !cut.includes(current) ? (cut.find(i => i > current) ?? cut[cut.length - 1]) : current);
  }

  const actions = {
    next: () => step(1),
    prev: () => step(-1),
    notes: () => document.body.classList.toggle('show-notes'),
    full: () => (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.()),
    pitch: () => setPitch(!pitch),
  };

  document.addEventListener('keydown', event => {
    if (event.target.closest('input, select, textarea, iframe')) return;
    if (event.ctrlKey || event.metaKey || event.altKey) return;
    const key = event.key;
    const letter = /^Key[A-Z]$/.test(event.code || '') ? event.code.slice(3).toLowerCase() : key.toLowerCase();
    if (['ArrowRight', 'PageDown', ' '].includes(key)) { event.preventDefault(); actions.next(); }
    else if (['ArrowLeft', 'PageUp'].includes(key)) { event.preventDefault(); actions.prev(); }
    else if (key === 'Home') show(order()[0]);
    else if (key === 'End') show(order()[order().length - 1]);
    else if (letter === 'n') actions.notes();
    else if (letter === 'f') actions.full();
    else if (letter === 'p') actions.pitch();
    else if (letter === 't' && pitch) resetClock();
  });
  document.querySelectorAll('[data-go]').forEach(button => button.addEventListener('click', () => actions[button.dataset.go]()));
  let touchX = null;
  document.addEventListener('touchstart', e => { touchX = e.touches[0].clientX; }, { passive: true });
  document.addEventListener('touchend', e => {
    if (touchX === null) return;
    const dx = e.changedTouches[0].clientX - touchX;
    if (Math.abs(dx) > 50) (dx < 0 ? actions.next : actions.prev)();
    touchX = null;
  });
  // Some servers forbid embedded pages (frame-src). Replace a blocked live-demo frame with a link, not an empty box.
  document.addEventListener('securitypolicyviolation', event => {
    if (event.effectiveDirective !== 'frame-src') return;
    document.querySelectorAll('iframe.demo-frame').forEach(frame => {
      const box = document.createElement('div');
      box.className = 'demo-frame demo-blocked';
      const link = Object.assign(document.createElement('a'), { className: 'button', href: frame.getAttribute('src'), target: '_blank', rel: 'noopener', textContent: I.t('deck.openDemo') });
      const text = Object.assign(document.createElement('p'), { textContent: I.t('deck.blocked') });
      box.append(text, link);
      frame.replaceWith(box);
    });
  });
  window.addEventListener('resize', fit);
  window.addEventListener('hashchange', () => show(Number(location.hash.slice(1)) - 1 || 0));
  fit();
  current = Math.max(0, Math.min(slides.length - 1, Number(location.hash.slice(1)) - 1 || 0));
  let remembered = false;
  try { remembered = sessionStorage.getItem('deck-pitch') === '1'; } catch (error) { /* storage unavailable */ }
  setPitch(remembered);
})();
