/**
 * Universal 50-Item Product Delight, Physics Motion & Strict CSP Regression Suite (D-49 / D-50)
 * Run via: node test_delight_and_motion_suite.mjs  (or node --test test_delight_and_motion_suite.mjs)
 *
 * Uses 100% Node.js standard library (`node:test`, `node:assert/strict`, `node:vm`, `node:fs`, `node:path`).
 */

import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.resolve(__dirname, '..');
const DEMO_HTML_PATH = path.join(ROOT_DIR, 'index.html');
const START_HTML_PATH = path.join(ROOT_DIR, 'pages', 'start.html');
const GRID_3D_HTML_PATH = path.join(ROOT_DIR, 'pages', 'grid_congestion_3d.html');
const MARKET_HTML_PATH = path.join(ROOT_DIR, 'pages', 'energy_market_nl.html');
const CONGESTION_HTML_PATH = path.join(ROOT_DIR, 'pages', 'grid_congestion_nl.html');
const SCALE_DASHBOARD_HTML_PATH = path.join(ROOT_DIR, 'pages', 'congestion_scale_dashboard.html');
const POWERUP_HTML_PATH = path.join(ROOT_DIR, 'pages', 'powerup_drenthe.html');
const WINNING_IDEAS_HTML_PATH = path.join(ROOT_DIR, 'pages', 'hackathon_winning_ideas.html');
const WIDGET_HTML_PATH = path.join(ROOT_DIR, 'assets', 'enexis_congestion_map_inline_widget.html');
const FRAMER_MOTION_BUNDLE_PATH = path.join(ROOT_DIR, 'assets', 'vendor', 'framer-motion.js');
const DESIGN_TOKENS_PATH = path.join(ROOT_DIR, 'assets', 'design-tokens.json');

const demoHtml = fs.readFileSync(DEMO_HTML_PATH, 'utf8');

function extractScriptBlocks(html) {
  const blocks = [];
  const re = /<script\b[^>]*>([\s\S]*?)<\/script>/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    blocks.push(m[1]);
  }
  return blocks;
}

function extractStyleBlocks(html) {
  const blocks = [];
  const re = /<style\b[^>]*>([\s\S]*?)<\/style>/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    blocks.push(m[1]);
  }
  return blocks;
}

/**
 * Lightweight deterministic DOM + EventTarget harness for executing the full
 * standalone Enexis v2 interactive application inside `node:vm`.
 */
function createHeadlessDomHarness(
  html,
  { reducedMotion = true, preloadFramerMotion = false, initialWindowName = '', initialSearch = '' } = {}
) {
  let focusedEl = null;
  let clipboardText = '';
  const storage = new Map();

  class MockClassList {
    constructor(el, initial = '') {
      this._el = el;
      this._set = new Set(String(initial).split(/\s+/).filter(Boolean));
    }
    _sync() {
      this._el._attrs.set('class', Array.from(this._set).join(' '));
    }
    add(...names) { names.forEach(n => { if (n) this._set.add(n); }); this._sync(); }
    remove(...names) { names.forEach(n => this._set.delete(n)); this._sync(); }
    contains(name) { return this._set.has(name); }
    toggle(name, force) {
      const shouldHave = force !== undefined ? Boolean(force) : !this._set.has(name);
      if (shouldHave) this._set.add(name); else this._set.delete(name);
      this._sync();
      return shouldHave;
    }
    toString() { return Array.from(this._set).join(' '); }
  }

  class MockElement {
    constructor(tagName = 'DIV', attrs = {}, ownerDoc = null) {
      this.nodeType = 1;
      this.tagName = String(tagName).toUpperCase();
      this._ownerDoc = ownerDoc;
      this._attrs = new Map();
      this.dataset = {};
      this.style = {
        setProperty(k, v) { this[k] = String(v); },
        removeProperty(k) { delete this[k]; }
      };
      this.children = [];
      this.parentNode = null;
      this._listeners = new Map();
      this._innerHTML = '';
      this._textContent = '';
      this.value = '';
      this.checked = false;
      this.disabled = false;
      this.isContentEditable = false;
      this.offsetLeft = 10;
      this.offsetTop = 4;
      this.offsetWidth = 96;
      this.offsetHeight = 32;

      Object.entries(attrs).forEach(([k, v]) => this.setAttribute(k, v));
      this.classList = new MockClassList(this, this._attrs.get('class') || '');
      if (this._attrs.has('value')) this.value = this._attrs.get('value');
      if (this._attrs.has('checked')) this.checked = true;
    }

    get id() { return this._attrs.get('id') || ''; }
    set id(v) { this.setAttribute('id', v); }

    get className() { return this.classList.toString(); }
    set className(v) {
      this.classList = new MockClassList(this, v);
      this._attrs.set('class', String(v));
    }

    get type() { return this._attrs.get('type') || (this.tagName === 'INPUT' ? 'text' : ''); }
    set type(v) { this.setAttribute('type', v); }

    setAttribute(name, val) {
      const k = String(name);
      const s = String(val);
      this._attrs.set(k, s);
      if (k === 'id' && this._ownerDoc) {
        this._ownerDoc._idMap.set(s, this);
      }
      if (k === 'class' && this.classList) {
        this.classList._set = new Set(s.split(/\s+/).filter(Boolean));
      }
      if (k.startsWith('data-')) {
        const camel = k.slice(5).replace(/-([a-z])/g, (_, c) => c.toUpperCase());
        this.dataset[camel] = s;
      }
    }

    getAttribute(name) {
      return this._attrs.has(name) ? this._attrs.get(name) : null;
    }

    hasAttribute(name) {
      return this._attrs.has(name);
    }

    removeAttribute(name) {
      this._attrs.delete(name);
      if (name.startsWith('data-')) {
        const camel = name.slice(5).replace(/-([a-z])/g, (_, c) => c.toUpperCase());
        delete this.dataset[camel];
      }
    }

    appendChild(child) {
      if (!child) return child;
      child.parentNode = this;
      this.children.push(child);
      if (this.tagName === 'SELECT' && child.tagName === 'OPTION' && (!this.value || child.hasAttribute('selected'))) {
        this.value = child.getAttribute('value') ?? '';
      }
      if (this._ownerDoc) this._ownerDoc._indexSubtree(child);
      return child;
    }

    insertBefore(child, ref) {
      if (!child) return child;
      child.parentNode = this;
      const idx = ref ? this.children.indexOf(ref) : -1;
      if (idx >= 0) this.children.splice(idx, 0, child);
      else this.children.unshift(child);
      if (this._ownerDoc) this._ownerDoc._indexSubtree(child);
      return child;
    }

    removeChild(child) {
      const idx = this.children.indexOf(child);
      if (idx >= 0) {
        this.children.splice(idx, 1);
        child.parentNode = null;
      }
      return child;
    }

    get firstChild() { return this.children[0] || null; }

    get innerHTML() { return this._innerHTML; }
    set innerHTML(val) {
      this._innerHTML = String(val ?? '');
      this.children = [];
      if (this._ownerDoc && this._innerHTML.includes('<')) {
        const parsed = this._ownerDoc._parseFragment(this._innerHTML);
        parsed.forEach(ch => this.appendChild(ch));
      }
    }

    get outerHTML() {
      const attrs = Array.from(this._attrs.entries()).map(([k, v]) => `${k}="${v}"`).join(' ');
      return `<${this.tagName.toLowerCase()}${attrs ? ' ' + attrs : ''}>${this._innerHTML}</${this.tagName.toLowerCase()}>`;
    }

    get textContent() { return this._textContent || this._innerHTML.replace(/<[^>]+>/g, ''); }
    set textContent(val) {
      this._textContent = String(val ?? '');
      this._innerHTML = this._textContent;
      this.children = [];
    }

    focus() { focusedEl = this; }
    blur() { if (focusedEl === this) focusedEl = null; }
    select() {}
    scrollIntoView() {}
    getBoundingClientRect() { return { left: 0, top: 0, width: 620, height: 575, right: 620, bottom: 575 }; }

    click(mods = {}) {
      const ev = createMockEvent('click', { bubbles: true, target: this, ...mods });
      this.dispatchEvent(ev);
    }

    addEventListener(type, fn) {
      if (!this._listeners.has(type)) this._listeners.set(type, []);
      this._listeners.get(type).push(fn);
    }

    removeEventListener(type, fn) {
      const arr = this._listeners.get(type);
      if (!arr) return;
      const idx = arr.indexOf(fn);
      if (idx >= 0) arr.splice(idx, 1);
    }

    dispatchEvent(ev) {
      if (!ev.target) ev.target = this;
      const handlers = this._listeners.get(ev.type) || [];
      for (const fn of [...handlers]) {
        fn.call(this, ev);
      }
      if (ev.bubbles && !ev._stopped) {
        if (this.parentNode && typeof this.parentNode.dispatchEvent === 'function') {
          this.parentNode.dispatchEvent(ev);
        } else if (this._ownerDoc) {
          this._ownerDoc.dispatchEvent(ev);
        }
      }
      return !ev.defaultPrevented;
    }

    contains(other) {
      let cur = other;
      while (cur) {
        if (cur === this) return true;
        cur = cur.parentNode;
      }
      return false;
    }

    matches(selector) {
      return matchesSimpleSelector(this, selector);
    }

    closest(selector) {
      let cur = this;
      while (cur && cur.nodeType === 1) {
        if (matchesSimpleSelector(cur, selector)) return cur;
        cur = cur.parentNode;
      }
      return null;
    }

    querySelectorAll(selector) {
      const out = [];
      if (selector.startsWith(':scope > ')) {
        const sub = selector.slice(9).trim();
        this.children.forEach(ch => { if (matchesCompound(ch, sub)) out.push(ch); });
        return out;
      }
      const visit = (node) => {
        for (const ch of node.children) {
          if (matchesMultiSelector(ch, selector)) out.push(ch);
          visit(ch);
        }
      };
      visit(this);
      return out;
    }

    querySelector(selector) {
      return this.querySelectorAll(selector)[0] || null;
    }
  }

  function matchesSingleToken(el, tok) {
    if (!tok || tok === '*') return true;
    if (tok.includes(':not(')) {
      const [base, rest] = tok.split(':not(');
      const neg = rest.replace(/\)$/, '');
      return matchesSingleToken(el, base) && !matchesSingleToken(el, neg);
    }
    if (tok.startsWith('#')) return el.id === tok.slice(1);
    if (tok.startsWith('.') && !tok.includes('[')) {
      return tok.slice(1).split('.').filter(Boolean).every(cls => el.classList.contains(cls));
    }
    if (tok.startsWith('[') && tok.endsWith(']')) {
      const inner = tok.slice(1, -1);
      const eqIdx = inner.indexOf('=');
      if (eqIdx < 0) return el.hasAttribute(inner);
      const attr = inner.slice(0, eqIdx).trim();
      const val = inner.slice(eqIdx + 1).trim().replace(/^["']|["']$/g, '');
      return el.getAttribute(attr) === val;
    }
    // Tag with optional class or attr: e.g. tr.clickable-row, button:not([disabled]), a[href]
    const attrMatch = tok.match(/^([a-zA-Z0-9_-]+)?(\.[a-zA-Z0-9_-]+)?(\[[^\]]+\])?$/);
    if (attrMatch && (attrMatch[1] || attrMatch[2] || attrMatch[3])) {
      if (attrMatch[1] && el.tagName !== attrMatch[1].toUpperCase()) return false;
      if (attrMatch[2] && !el.classList.contains(attrMatch[2].slice(1))) return false;
      if (attrMatch[3] && !matchesSingleToken(el, attrMatch[3])) return false;
      return true;
    }
    return el.tagName === tok.toUpperCase();
  }

  function matchesCompound(el, sel) {
    const parts = sel.trim().split(/\s+/);
    if (parts.length === 1) return matchesSingleToken(el, parts[0]);
    if (!matchesSingleToken(el, parts[parts.length - 1])) return false;
    let ancestor = el.parentNode;
    for (let i = parts.length - 2; i >= 0; i--) {
      while (ancestor && ancestor.nodeType === 1 && !matchesSingleToken(ancestor, parts[i])) {
        ancestor = ancestor.parentNode;
      }
      if (!ancestor || ancestor.nodeType !== 1) return false;
      ancestor = ancestor.parentNode;
    }
    return true;
  }

  function matchesMultiSelector(el, selector) {
    return selector.split(',').some(s => matchesCompound(el, s.trim()));
  }

  function matchesSimpleSelector(el, selector) {
    return matchesMultiSelector(el, selector);
  }

  function parseAttrs(attrStr) {
    const attrs = {};
    const re = /([a-zA-Z_:][-a-zA-Z0-9_:.]*)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+)))?/g;
    let m;
    while ((m = re.exec(attrStr)) !== null) {
      attrs[m[1]] = m[2] ?? m[3] ?? m[4] ?? '';
    }
    return attrs;
  }

  function createMockEvent(type, init = {}) {
    return {
      type,
      bubbles: Boolean(init.bubbles),
      key: init.key || '',
      ctrlKey: Boolean(init.ctrlKey),
      metaKey: Boolean(init.metaKey),
      altKey: Boolean(init.altKey),
      shiftKey: Boolean(init.shiftKey),
      button: init.button ?? 0,
      clientX: init.clientX ?? 240,
      clientY: init.clientY ?? 260,
      target: init.target || null,
      defaultPrevented: false,
      _stopped: false,
      preventDefault() { this.defaultPrevented = true; },
      stopPropagation() { this._stopped = true; }
    };
  }

  const document = {
    title: '',
    _idMap: new Map(),
    _listeners: new Map(),
    documentElement: null,
    head: null,
    body: null,
    get activeElement() { return focusedEl || this.body; },
    createElement(tag) { return new MockElement(tag, {}, this); },
    createElementNS(_ns, tag) { return new MockElement(tag, {}, this); },
    createTextNode(txt) { const el = new MockElement('SPAN', {}, this); el.textContent = String(txt ?? ''); return el; },
    getElementById(id) { return this._idMap.get(id) || null; },
    querySelectorAll(sel) { return this.documentElement.querySelectorAll(sel); },
    querySelector(sel) { return this.documentElement.querySelector(sel); },
    addEventListener(type, fn) {
      if (!this._listeners.has(type)) this._listeners.set(type, []);
      this._listeners.get(type).push(fn);
    },
    removeEventListener(type, fn) {
      const arr = this._listeners.get(type);
      if (arr) { const i = arr.indexOf(fn); if (i >= 0) arr.splice(i, 1); }
    },
    dispatchEvent(ev) {
      if (!ev.target) ev.target = this.activeElement;
      const arr = this._listeners.get(ev.type) || [];
      for (const fn of [...arr]) fn.call(this, ev);
      return !ev.defaultPrevented;
    },
    execCommand() { return true; },
    _indexSubtree(el) {
      if (el.id) this._idMap.set(el.id, el);
      el.children.forEach(c => this._indexSubtree(c));
    },
    _parseFragment(fragmentHtml) {
      const roots = [];
      const stack = [];
      const voidTags = new Set(['META', 'LINK', 'INPUT', 'BR', 'HR', 'IMG', 'PATH', 'LINE', 'CIRCLE', 'RECT', 'POLYGON', 'STOP']);
      const tagRe = /<\/?([a-zA-Z][a-zA-Z0-9-]*)([^>]*?)(\/?)>/g;
      let m;
      while ((m = tagRe.exec(fragmentHtml)) !== null) {
        const full = m[0];
        const tag = m[1].toUpperCase();
        const attrPart = m[2] || '';
        const selfClose = m[3] === '/' || voidTags.has(tag);
        if (full.startsWith('</')) {
          for (let i = stack.length - 1; i >= 0; i--) {
            if (stack[i].tagName === tag) { stack.length = i; break; }
          }
        } else {
          const el = new MockElement(tag, parseAttrs(attrPart), this);
          if (stack.length > 0) stack[stack.length - 1].appendChild(el);
          else roots.push(el);
          if (!selfClose) stack.push(el);
        }
      }
      return roots;
    }
  };

  document.documentElement = new MockElement('HTML', { lang: 'en' }, document);
  document.head = new MockElement('HEAD', {}, document);
  document.body = new MockElement('BODY', {}, document);
  document.documentElement.appendChild(document.head);
  document.documentElement.appendChild(document.body);

  // Strip <script> and <style> before parsing static DOM skeleton for speed & precision
  const strippedHtml = html
    .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, '')
    .replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '');
  const headMatch = strippedHtml.match(/<head[^>]*>([\s\S]*?)<\/head>/i);
  const bodyMatch = strippedHtml.match(/<body[^>]*>([\s\S]*?)<\/body>/i);
  if (headMatch) document._parseFragment(headMatch[1]).forEach(el => document.head.appendChild(el));
  if (bodyMatch) document._parseFragment(bodyMatch[1]).forEach(el => document.body.appendChild(el));

  let replacedUrl = '/';
  const windowObj = {
    document,
    name: String(initialWindowName || ''),
    innerWidth: 1280,
    innerHeight: 820,
    scrollY: 0,
    scrollTo(options, y) {
      this.scrollY = Math.max(0, Number(typeof options === 'object' ? options.top : y) || 0);
    },
    __FORCE_REDUCED_MOTION__: reducedMotion,
    location: { pathname: '/demo.html', search: String(initialSearch || ''), hash: '' },
    history: {
      replaceState(_s, _t, url) {
        replacedUrl = String(url);
        const qIdx = replacedUrl.indexOf('?');
        windowObj.location.search = qIdx >= 0 ? replacedUrl.slice(qIdx) : '';
      }
    },
    localStorage: {
      getItem(k) { return storage.has(k) ? storage.get(k) : null; },
      setItem(k, v) { storage.set(k, String(v)); },
      removeItem(k) { storage.delete(k); }
    },
    matchMedia(query) {
      return {
        media: query,
        matches: query.includes('prefers-reduced-motion') ? reducedMotion : false,
        addEventListener() {},
        removeEventListener() {}
      };
    },
    requestAnimationFrame(cb) { return setTimeout(() => cb(Date.now()), 0); },
    cancelAnimationFrame(id) { clearTimeout(id); },
    addEventListener() {},
    removeEventListener() {}
  };

  const sandbox = {
    window: windowObj,
    document,
    localStorage: windowObj.localStorage,
    navigator: {
      clipboard: {
        writeText(txt) { clipboardText = String(txt); return Promise.resolve(); }
      }
    },
    performance: { now: () => Date.now() },
    URL: {
      createObjectURL: () => 'blob:enexis-test',
      revokeObjectURL: () => {}
    },
    URLSearchParams,
    TextEncoder,
    Blob: class MockBlob { constructor(parts, opts) { this.parts = parts; this.type = opts && opts.type; } },
    Event: class MockDOMEvent { constructor(type, opts = {}) { Object.assign(this, createMockEvent(type, opts)); } },
    NodeList: Array,
    console,
    Math,
    Date,
    JSON,
    Object,
    Array,
    String,
    Number,
    Boolean,
    RegExp,
    Set,
    Map,
    WeakMap,
    WeakSet,
    Promise,
    Error,
    parseInt,
    parseFloat,
    isNaN,
    encodeURIComponent,
    decodeURIComponent,
    setTimeout,
    clearTimeout,
    setInterval,
    clearInterval,
    queueMicrotask,
    requestAnimationFrame: windowObj.requestAnimationFrame,
    cancelAnimationFrame: windowObj.cancelAnimationFrame
  };
  windowObj.window = windowObj;

  const ctx = vm.createContext(sandbox);
  if (preloadFramerMotion && fs.existsSync(FRAMER_MOTION_BUNDLE_PATH)) {
    const fmCode = fs.readFileSync(FRAMER_MOTION_BUNDLE_PATH, 'utf8');
    vm.runInContext(fmCode, ctx, { filename: 'framer-motion.js' });
  }
  const scripts = extractScriptBlocks(html);
  scripts.forEach((code, idx) => {
    if (code && code.trim()) {
      vm.runInContext(code, ctx, { filename: `demo_script_${idx}.js` });
    }
  });

  return {
    ctx,
    window: windowObj,
    document,
    MockElement,
    createMockEvent,
    getClipboard: () => clipboardText,
    getReplacedUrl: () => replacedUrl,
    setFocused: (el) => { focusedEl = el; }
  };
}

// ============================================================================
// 1. STATIC CSP, LINE-ENDING, SYNTAX & DESIGN TOKEN AUDIT (D-32..D-48, D-50)
// ============================================================================
test('D-46..D-50: Standalone HTML, Market Guide & Inline Widget pass strict CSP, LF-only, zero inline handlers & CSS token checks', () => {
  const targets = [{ label: 'Standalone v2 HTML', html: demoHtml, kind: 'atlas' }];
  if (fs.existsSync(START_HTML_PATH)) {
    targets.push({ label: 'Project Starting Page HTML', html: fs.readFileSync(START_HTML_PATH, 'utf8'), kind: 'start' });
  }
  if (fs.existsSync(GRID_3D_HTML_PATH)) {
    targets.push({ label: '3D Grid Congestion Twin HTML', html: fs.readFileSync(GRID_3D_HTML_PATH, 'utf8'), kind: '3d' });
  }
  if (fs.existsSync(MARKET_HTML_PATH)) {
    targets.push({ label: 'Dutch Energy Market 1-Page HTML', html: fs.readFileSync(MARKET_HTML_PATH, 'utf8'), kind: 'market' });
  }
  if (fs.existsSync(CONGESTION_HTML_PATH)) {
    targets.push({ label: 'Dutch Network Congestion & Top-5 HTML', html: fs.readFileSync(CONGESTION_HTML_PATH, 'utf8'), kind: 'congestion' });
  }
  if (fs.existsSync(SCALE_DASHBOARD_HTML_PATH)) {
    targets.push({ label: 'Congestion Cost & Scale Bento HTML', html: fs.readFileSync(SCALE_DASHBOARD_HTML_PATH, 'utf8'), kind: 'scale' });
  }
  if (fs.existsSync(WIDGET_HTML_PATH)) {
    targets.push({ label: 'Inline Widget HTML', html: fs.readFileSync(WIDGET_HTML_PATH, 'utf8'), kind: 'widget' });
  }

  for (const { label, html, kind } of targets) {
    // D-50: Strictly LF line endings
    assert.equal(html.includes('\r\n'), false, `${label} must use LF (\\n) line endings only`);

    // Strict CSP: Zero inline HTML event handlers (`onclick=`, `oninput=`, `onkeydown=`, `onerror=`, etc.)
    const inlineHandlerMatch = html.match(/<[a-zA-Z][^>]*?\bon[a-z]+\s*=/i);
    assert.equal(inlineHandlerMatch, null, `${label} contains forbidden inline event handler: ${inlineHandlerMatch && inlineHandlerMatch[0]}`);

    // Strict CSP: Zero eval(), new Function(), string setTimeout(), or external CDN scripts/stylesheets
    assert.equal(/\beval\s*\(/.test(html), false, `${label} must not use eval()`);
    assert.equal(/\bnew\s+Function\s*\(/.test(html), false, `${label} must not use new Function()`);
    assert.equal(/setTimeout\s*\(\s*["'`]/.test(html), false, `${label} must not use string setTimeout()`);
    assert.equal(/<script[^>]+src=["']https?:\/\//i.test(html), false, `${label} must not load external CDN scripts`);
    assert.equal(/<link[^>]+href=["']https?:\/\//i.test(html), false, `${label} must not load external CDN stylesheets`);

    // CSS brace balance & mandatory tokens
    const css = extractStyleBlocks(html).join('\n');
    const openBraces = (css.match(/\{/g) || []).length;
    const closeBraces = (css.match(/\}/g) || []).length;
    assert.equal(openBraces, closeBraces, `${label} CSS braces must be balanced (${openBraces} vs ${closeBraces})`);

    for (const requiredToken of [
      '--ease-out-expo',
      '--ease-spring',
      '--dur-fast',
      '--dur-med',
      '--dur-slow',
      'prefers-reduced-motion: reduce',
      '@media print',
      '@container',
      'scrollbar-width: thin',
      'tabular-nums',
      '::selection',
      ':focus-visible'
    ]) {
      assert.equal(css.includes(requiredToken), true, `${label} CSS missing required token/rule: ${requiredToken}`);
    }

    if (kind === 'widget') {
      assert.equal(html.includes(':root'), false, 'Inline widget must never use :root');
    } else {
      assert.equal(html.includes('id="scrollProgressBar"'), true, `${label}: Missing #scrollProgressBar (D-04)`);
      assert.equal(html.includes('aria-live="polite"'), true, `${label}: Missing aria-live="polite" region (D-21)`);
      assert.equal(html.includes('role="switch"'), true, `${label}: Missing role="switch" diagnostic control (D-37)`);
      assert.equal(html.includes('id="meta-color-scheme"'), true, `${label}: Missing #meta-color-scheme tag (D-31)`);
    }

    // Parse every <script> block with V8 compiler
    const scripts = extractScriptBlocks(html);
    assert.ok(scripts.length >= 1, `${label} must have at least 1 script block`);
    scripts.forEach((s, i) => {
      assert.doesNotThrow(() => new vm.Script(s, { filename: `${label}_script_${i}.js` }));
    });
  }
});

// ============================================================================
// 2. MOTION ADAPTER, VESTIBULAR GUARD & IMMUTABLE DATASETS (D-01..D-10, D-27)
// ============================================================================
test('D-01..D-10 & D-27: Headless VM boot, WCAG 2.3.3 reduced-motion guard, spring primitives & frozen datasets', () => {
  const env = createHeadlessDomHarness(demoHtml, { reducedMotion: true });
  const dev = env.window.EnexisDev;
  assert.ok(dev, 'window.EnexisDev must be exposed (D-30)');
  assert.equal(env.window.AppDev, dev, 'window.AppDev alias must match window.EnexisDev');

  const stats = dev.stats();
  assert.equal(stats.stations, 119);
  assert.equal(stats.clusters, 20);
  assert.equal(stats.solutions, 33);
  assert.equal(stats.auditSources, 48);
  assert.equal(stats.canAnimate, false, 'canAnimate() must be false under prefers-reduced-motion: reduce');

  const { M } = dev._internals;
  assert.equal(M.clamp(0, 10, 14), 10);
  assert.equal(M.clamp(0, 10, -3), 0);
  assert.equal(M.transform(50, [0, 100], [-1.8, 1.8]), 0);
  const staggerFn = M.stagger(0.035);
  assert.ok(Math.abs(staggerFn(2) - 0.07) < 1e-9);

  // Under reduced motion, M.animate snaps immediately to final keyframe state and clears willChange
  const card = env.document.getElementById('map-inspector');
  let completed = false;
  M.animate(card, { opacity: [0, 1], y: [20, 0], scale: [0.96, 1] }, { onComplete: () => { completed = true; } });
  assert.equal(completed, true);
  assert.equal(card.style.opacity, '1');
  assert.equal(card.style.willChange, '');

  // D-27: Primary datasets are deeply frozen against accidental mutation
  const st0 = vm.runInContext('STATIONS[0]', env.ctx);
  assert.equal(vm.runInContext('Object.isFrozen(STATIONS)', env.ctx), true);
  assert.equal(Object.isFrozen(st0), true);

  env.window.EnexisDev._internals.TimerRegistry.teardownAll();

  // Active motion harness (reducedMotion: false) verifies spring physics & canAnimate() === true
  const liveEnv = createHeadlessDomHarness(demoHtml, { reducedMotion: false });
  assert.equal(liveEnv.window.EnexisDev.stats().canAnimate, true, 'canAnimate() must be true when reduced-motion is off');
  const { evalUnderdampedSpring } = liveEnv.window.EnexisDev._internals;
  assert.equal(evalUnderdampedSpring(0, 290, 24, 1), 0);
  const midSpring = evalUnderdampedSpring(0.14, 290, 24, 1);
  assert.ok(midSpring > 0.7 && midSpring < 1.3, `Expected realistic spring response at t=0.14s, got ${midSpring}`);
  assert.ok(Math.abs(evalUnderdampedSpring(1.2, 290, 24, 1) - 1) < 0.002, 'Spring must settle cleanly to 1.0');
  liveEnv.window.EnexisDev._internals.TimerRegistry.teardownAll();
});

// ============================================================================
// 3. KEYBOARD ERGONOMICS, NON-HIJACK GUARD, ROVING TABINDEX & ESCAPE STACK
// ============================================================================
test('D-11..D-15 & D-19: Strict modifier/input shortcut guard, roving arrow navigation & deterministic Escape stack', () => {
  const env = createHeadlessDomHarness(demoHtml, { reducedMotion: true });
  const { document, MockElement, createMockEvent, setFocused } = env;

  // D-13: Ctrl/Cmd/Alt combinations (except Ctrl/Cmd+K) must NEVER be hijacked
  const initialTheme = env.window.EnexisDev.stats().theme;
  for (const modCombo of [
    { key: 'r', ctrlKey: true },
    { key: 't', metaKey: true },
    { key: '2', altKey: true },
    { key: '/', ctrlKey: true }
  ]) {
    const ev = createMockEvent('keydown', { bubbles: true, target: document.body, ...modCombo });
    document.dispatchEvent(ev);
    assert.equal(ev.defaultPrevented, false, `Modifier combo ${JSON.stringify(modCombo)} must not call preventDefault()`);
  }
  assert.equal(env.window.EnexisDev.stats().theme, initialTheme);
  assert.equal(env.window.EnexisDev.stats().activeTab, 'tab-map');

  // D-11: Ctrl+K focuses global quick search
  const ctrlKEv = createMockEvent('keydown', { bubbles: true, target: document.body, key: 'k', ctrlKey: true });
  document.dispatchEvent(ctrlKEv);
  assert.equal(ctrlKEv.defaultPrevented, true);
  assert.equal(document.activeElement.id, 'global-quick-search');

  // D-13: Typing '/', '?', 'r', '2', 't', 'e' inside INPUT, TEXTAREA, SELECT or contenteditable must NEVER trigger shortcuts
  const fakeTextarea = new MockElement('TEXTAREA', {}, document);
  const fakeEditable = new MockElement('DIV', {}, document);
  fakeEditable.isContentEditable = true;
  const targetsToTest = [
    document.getElementById('station-search'),
    document.getElementById('station-prov-filter'),
    fakeTextarea,
    fakeEditable
  ];

  for (const inputTarget of targetsToTest) {
    setFocused(inputTarget);
    for (const k of ['/', '?', 'r', '2', '8', '9', 'g', 'm', 'l', 't', 'e']) {
      const ev = createMockEvent('keydown', { bubbles: true, target: inputTarget, key: k });
      document.dispatchEvent(ev);
      assert.equal(ev.defaultPrevented, false, `Key "${k}" inside ${inputTarget.tagName} must never be intercepted`);
    }
  }
  assert.equal(env.window.EnexisDev.stats().activeTab, 'tab-map');

  // D-14: Arrow-key roving tabindex with wrap-around on main tablist (8 topics; Market and Costs & top-5 are standalone pages)
  setFocused(document.body);
  const tab1 = document.getElementById('btn-tab-map');
  const tab10 = document.getElementById('btn-tab-glossary');
  tab1.focus();
  const leftWrapEv = createMockEvent('keydown', { bubbles: true, target: tab1, key: 'ArrowLeft' });
  tab1.dispatchEvent(leftWrapEv);
  assert.equal(leftWrapEv.defaultPrevented, true);
  assert.equal(document.activeElement, tab10, 'ArrowLeft on topic 01 must wrap around to the last topic (Glossary)');
  assert.equal(tab10.getAttribute('tabindex'), '0');
  assert.equal(tab1.getAttribute('tabindex'), '-1');
  assert.equal(env.window.EnexisDev.stats().activeTab, 'tab-glossary');

  // D-15 & D-19: Deterministic Escape priority stack (1 layer per press + focus restore to opener)
  const shortcutsBtn = document.getElementById('shortcuts-btn');
  const workspaceMenu = shortcutsBtn.closest('.workspace-menu');
  workspaceMenu.setAttribute('open', '');
  shortcutsBtn.focus();
  shortcutsBtn.click(); // Opens #shortcut-modal with shortcutsBtn recorded as opener
  const shortcutModal = document.getElementById('shortcut-modal');
  assert.equal(shortcutModal.classList.contains('hidden'), false, 'Shortcut modal should be open');

  // Also open omnibox popover and activate a station search + solution tier filter
  const omniInp = document.getElementById('global-quick-search');
  omniInp.value = 'Moerdijk';
  omniInp.dispatchEvent(createMockEvent('input', { bubbles: true, target: omniInp }));
  const omniPop = document.getElementById('omnibox-popover');
  assert.equal(omniPop.classList.contains('hidden'), false, 'Omnibox popover should be open');

  const stSearch = document.getElementById('station-search');
  stSearch.value = 'Buggenum';
  stSearch.dispatchEvent(createMockEvent('input', { bubbles: true, target: stSearch }));

  const { handleEscapePriorityStack } = env.window.EnexisDev._internals;

  // Press 1 -> dismisses topmost popover ONLY; modal remains open!
  assert.equal(handleEscapePriorityStack(createMockEvent('keydown', { key: 'Escape' })), 'popover');
  assert.equal(omniPop.classList.contains('hidden'), true);
  assert.equal(shortcutModal.classList.contains('hidden'), false, 'Modal must stay open on Escape #1');

  // Press 2 -> dismisses modal AND restores focus to exact opener (#shortcuts-btn); station filter remains intact!
  assert.equal(handleEscapePriorityStack(createMockEvent('keydown', { key: 'Escape' })), 'modal');
  assert.equal(shortcutModal.classList.contains('hidden'), true);
  assert.equal(document.activeElement?.id, shortcutsBtn.id, 'Focus must return to exact visible trigger button on modal close (D-19)');
  assert.equal(stSearch.value, 'Buggenum', 'Search filter must remain intact on Escape #2');

  // Press 3 (with stSearch focused) -> clears focused text input ONLY
  stSearch.focus();
  assert.equal(handleEscapePriorityStack(createMockEvent('keydown', { key: 'Escape' })), 'input');
  assert.equal(stSearch.value, '');

  // Set a transient category filter and verify Press 4 resets active filters
  setFocused(document.body);
  document.getElementById('audcat-ACM').click();
  assert.equal(handleEscapePriorityStack(createMockEvent('keydown', { key: 'Escape' })), 'filters');
  assert.equal(document.getElementById('audcat-ALL').classList.contains('active'), true);

  // A keyboard shortcut can launch the same dialog with its menu closed. Its
  // focus destination must stay visible when the dialog closes.
  workspaceMenu.removeAttribute('open');
  setFocused(document.body);
  document.dispatchEvent(createMockEvent('keydown', { key: '?', target: document.body }));
  assert.equal(shortcutModal.classList.contains('hidden'), false);
  assert.equal(handleEscapePriorityStack(createMockEvent('keydown', { key: 'Escape' })), 'modal');
  assert.equal(document.activeElement?.tagName, 'SUMMARY', 'Closed-menu shortcuts must restore focus to the visible menu summary');

  env.window.EnexisDev._internals.TimerRegistry.teardownAll();
});

// ============================================================================
// 4. FISHER-YATES NON-REPEATING "SURPRISE ME" SHUFFLE BAG (D-16)
// ============================================================================
test('D-16: ShuffleBag visits all 119 HS/MS stations with zero repeats before starting cycle 2', () => {
  const env = createHeadlessDomHarness(demoHtml, { reducedMotion: true });
  const { ShuffleBag } = env.window.EnexisDev._internals;
  const bag = new ShuffleBag(119);
  const firstCycle = [];
  for (let i = 0; i < 119; i++) {
    firstCycle.push(bag.next());
  }
  assert.equal(new Set(firstCycle).size, 119, 'All 119 stations must be visited without a single repeat');
  assert.equal(Math.min(...firstCycle), 0);
  assert.equal(Math.max(...firstCycle), 118);

  const cycle2First = bag.next();
  assert.ok(cycle2First >= 0 && cycle2First < 119, '120th draw must cleanly refill cycle 2');
  assert.equal(bag.cycle, 2);

  env.window.EnexisDev._internals.TimerRegistry.teardownAll();
});

// ============================================================================
// 5. EXPORTS, POWER COPY, EMPTY STATES, THEMES, ASYNC GUARD & DIAGNOSTICS
// ============================================================================
test('D-20..D-31 & D-43..D-45: Multi-format exports, modifier power-copy, empty-state recovery, 5 themes, AsyncGuard & TimerRegistry', () => {
  const env = createHeadlessDomHarness(demoHtml, { reducedMotion: true });
  const dev = env.window.EnexisDev;
  const { document, createMockEvent, getClipboard } = env;

  // D-24: All 5 export formats produce valid non-empty content
  const jsonOut = JSON.parse(dev.export('json', 'all'));
  assert.equal(jsonOut.station_count, 119);
  assert.equal(jsonOut.stations.length, 119);

  const csvOut = dev.export('csv', 'all');
  assert.equal(csvOut.trim().split('\n').length, 120, 'CSV export must have 1 header + 119 station rows');

  const mdOut = dev.export('md', 'all');
  assert.ok(mdOut.includes('# Enexis Netbeheer Congestion Export Brief'));
  assert.ok(mdOut.includes('| Station | Province |'));

  const cssOut = dev.export('css', 'active');
  assert.ok(cssOut.includes('$value') && cssOut.includes('--enexis-phase-2-red'));

  const svgOut = dev.export('svg', 'active');
  assert.ok(svgOut.startsWith('<?xml version="1.0"') && svgOut.includes('<svg'));

  const htmlOut = dev.export('html', 'active');
  assert.ok(htmlOut.startsWith('<!DOCTYPE html>') && htmlOut.includes('Enexis Netbeheer Grid Congestion'), 'Standalone HTML report export must be valid HTML5');

  // D-22 & D-23: Click vs Shift+Click vs Alt+Click power copy + inline "Copied ✓" morph
  const copyBtn = document.querySelector('[data-copy-kind="station"]');
  assert.ok(copyBtn, 'Station table must render [data-copy-kind="station"] power-copy chips');

  copyBtn.click();
  assert.ok(getClipboard().includes('MW'), 'Standard Click must copy summary');
  assert.equal(copyBtn.classList.contains('is-copied'), true);
  assert.ok(copyBtn.textContent.includes('Copied'));

  copyBtn.click({ shiftKey: true });
  assert.ok(getClipboard().startsWith('| '), 'Shift+Click must copy Markdown table row');

  copyBtn.click({ altKey: true });
  assert.doesNotThrow(() => JSON.parse(getClipboard()), 'Alt+Click must copy valid JSON record');

  // D-20 & D-28: Impossible query renders expressive empty-state card with 1-click Reset All Filters
  const stSearch = document.getElementById('station-search');
  stSearch.value = 'zzzz_impossible_station_query_999';
  stSearch.dispatchEvent(createMockEvent('input', { bubbles: true, target: stSearch }));
  assert.ok(document.getElementById('station-count-badge').textContent.includes('Showing 0 of 119'));
  assert.equal(document.getElementById('tabpill-stations').textContent, '0');
  const resetBtn = document.querySelector('#station-empty-wrap [data-action="reset-active-filters"]');
  assert.ok(resetBtn, 'Empty state must provide 1-click Reset All Filters button (D-20)');
  resetBtn.click();
  assert.ok(document.getElementById('station-count-badge').textContent.includes('Showing 119 of 119'));
  assert.equal(document.getElementById('tabpill-stations').textContent, '119');

  // D-31 & D-29: 5 curated Dark & Daylight studio themes + dynamic SVG favicon sync
  assert.equal(dev.themes().length, 5);
  for (const th of dev.themes()) {
    dev.theme(th.id);
    assert.equal(document.documentElement.getAttribute('data-studio-theme'), th.id);
    assert.equal(document.documentElement.getAttribute('data-studio-mode'), th.mode);
    assert.equal(env.window.localStorage.getItem('enexis_studio_theme'), th.id);
  }
  assert.ok(document.getElementById('dyn-favicon').getAttribute('href').startsWith('data:image/svg+xml,'));

  // D-43: Monotonic AsyncGuard discards stale request IDs
  const { AsyncGuard, TimerRegistry } = dev._internals;
  const req1 = AsyncGuard.next('test-chan');
  const req2 = AsyncGuard.next('test-chan');
  assert.equal(AsyncGuard.isCurrent(req1, 'test-chan'), false);
  assert.equal(AsyncGuard.isCurrent(req2, 'test-chan'), true);

  // D-44: TimerRegistry deterministic teardown leaves 0 orphaned timers
  TimerRegistry.setTimer(() => {}, 50000, 'leak-check');
  assert.ok(TimerRegistry.activeCount() >= 1);
  TimerRegistry.teardownAll();
  assert.equal(TimerRegistry.activeCount(), 0);

  // D-45: PII-free diagnostic bundle
  const diag = dev.diagnostic();
  assert.equal(diag.pii_scrubbed, true);
  assert.equal(diag.dataset_counts.stations, 119);
});

// ============================================================================
// 6. DRAG-DROP VALIDATION, URL SYNC, GIS HUD, DIAGNOSTIC SWITCH & RECOVERY
// ============================================================================
test('D-18, D-25, D-26, D-36, D-37, D-38 & D-45: Scenario import validation, URL state sync, RD HUD, diagnostic switch & fault recovery', async () => {
  const env = createHeadlessDomHarness(demoHtml, { reducedMotion: true });
  const dev = env.window.EnexisDev;
  const { document, MockElement } = env;

  // D-37: Diagnostic role="switch" cycles off -> luminance -> wireframe -> off
  const diagBtn = document.getElementById('diagnostic-switch-btn');
  assert.equal(diagBtn.getAttribute('aria-checked'), 'false');
  diagBtn.click();
  assert.equal(document.documentElement.getAttribute('data-diagnostic'), 'luminance');
  assert.equal(diagBtn.getAttribute('aria-checked'), 'true');
  diagBtn.click();
  assert.equal(document.documentElement.getAttribute('data-diagnostic'), 'wireframe');
  diagBtn.click();
  assert.equal(document.documentElement.getAttribute('data-diagnostic'), null);
  assert.equal(diagBtn.getAttribute('aria-checked'), 'false');

  // D-36: Inverse SVG -> WGS84 & Amersfoort RD New (EPSG:28992) coordinate telemetry (both pointer & keyboard focusin)
  const geo = vm.runInContext('inverseSvgToGeoAndRd(322.0, 368.0)', env.ctx);
  assert.ok(geo.lat > 51.5 && geo.lat < 52.8, `Expected NL latitude, got ${geo.lat}`);
  assert.ok(geo.lon > 4.5 && geo.lon < 6.5, `Expected NL longitude, got ${geo.lon}`);
  assert.ok(geo.rdX > 100000 && geo.rdX < 230000, `Expected RD X in NL range, got ${geo.rdX}`);
  assert.ok(geo.rdY > 400000 && geo.rdY < 520000, `Expected RD Y in NL range, got ${geo.rdY}`);

  const stCircle = document.querySelector('#nl-map-svg [data-station-idx="0"]');
  assert.ok(stCircle, 'GIS SVG must contain focusable station circle [data-station-idx="0"]');
  stCircle.dispatchEvent(env.createMockEvent('focusin', { bubbles: true, target: stCircle }));
  assert.ok(document.getElementById('map-coord-hud').textContent.includes('RD ('), 'Keyboard focusin on GIS node must update live RD coordinate HUD');

  // D-25 & D-26: Scenario file validation rejects invalid extension / >2MB and accepts valid JSON/CSV
  vm.runInContext(`handleScenarioFileObject({ name: 'malware.exe', size: 512, text: () => Promise.resolve('') })`, env.ctx);
  assert.equal(dev.stats().isDirty, false, 'Unsupported .exe file must be rejected before mutating state');

  vm.runInContext(`handleScenarioFileObject({ name: 'oversized.json', size: 3 * 1024 * 1024, text: () => Promise.resolve('{}') })`, env.ctx);
  assert.equal(dev.stats().isDirty, false, 'File > 2 MB must be rejected');

  const validScenario = JSON.stringify({
    distflow_simulation: { open_switch: 'E_RING_2_3', load_multiplier: 1.25, nominal_voltage_kv: 20 }
  });
  const reqId = vm.runInContext(`AsyncGuard.next('file-import')`, env.ctx);
  const okImport = vm.runInContext(`processImportedScenarioText('zwolle_opt.json', ${JSON.stringify(validScenario)}, ${reqId})`, env.ctx);
  assert.equal(okImport, true);
  assert.equal(dev.stats().isDirty, true, 'Importing valid scenario marks workspace dirty with sync pulse (D-25)');
  assert.equal(document.getElementById('export-sync-pulse').classList.contains('hidden'), false);

  // D-18: URL query state sync writes deep-linkable query params via history.replaceState
  dev.theme('midnight-oled');
  document.getElementById('btn-tab-network').click();
  const syncedUrl = env.getReplacedUrl();
  assert.ok(syncedUrl.includes('tab=tab-network'), `Expected tab=tab-network in URL, got ${syncedUrl}`);
  assert.ok(syncedUrl.includes('theme=midnight-oled'), `Expected theme=midnight-oled in URL, got ${syncedUrl}`);

  // D-38: Broken image capture-phase fallback injects inline SVG data URI without infinite loop
  const brokenImg = new MockElement('IMG', { alt: 'Substation Diagram' }, document);
  vm.runInContext('handleMediaLoadError', env.ctx)({ target: brokenImg });
  assert.ok(brokenImg.src.startsWith('data:image/svg+xml,'));
  assert.equal(brokenImg.dataset.fallbackApplied, 'true');

  // D-45: Fault banner & 1-click Recover Workspace
  vm.runInContext(`recordWorkspaceFault('unit-test', new Error('Simulated transient fault'))`, env.ctx);
  const errBanner = document.getElementById('error-boundary-banner');
  assert.equal(errBanner.classList.contains('hidden'), false);
  document.querySelector('[data-action="recover-workspace"]').click();
  assert.equal(errBanner.classList.contains('hidden'), true);
  assert.equal(dev.stats().activeTab, 'tab-map');

  dev._internals.TimerRegistry.teardownAll();
});

// ============================================================================
// 7. 3-REGISTER DOMAIN GLOSSARY OF ABBREVIATIONS & DUTCH GRID PHRASES (112 TERMS)
// ============================================================================
test('Glossary of Abbreviations & Dutch Grid Phrases: 112 frozen terms, 6 categories, instant search, Omnibox acronym jump & modifier power-copy', () => {
  const env = createHeadlessDomHarness(demoHtml, { reducedMotion: true });
  const dev = env.window.EnexisDev;
  const { document, createMockEvent, getClipboard, setFocused } = env;

  assert.equal(dev.stats().glossaryTerms, 112);
  assert.equal(vm.runInContext('Object.isFrozen(GLOSSARY_TERMS)', env.ctx), true);
  assert.equal(vm.runInContext('Object.isFrozen(GLOSSARY_TERMS[0])', env.ctx), true);

  // Keyboard shortcut 'g' opens Tab 08 Glossary and focuses #glossary-search
  setFocused(document.body);
  const gEv = createMockEvent('keydown', { bubbles: true, target: document.body, key: 'g' });
  document.dispatchEvent(gEv);
  assert.equal(gEv.defaultPrevented, true);
  assert.equal(dev.stats().activeTab, 'tab-glossary');
  assert.equal(document.activeElement.id, 'glossary-search');

  // Category filter pill narrows to ACM & Market (19 terms) and Dutch Grid Phrases (14 terms)
  document.getElementById('gloscat-ACM & Market').click();
  assert.ok(document.getElementById('glossary-count-badge').textContent.includes('Showing 19 of 112'));
  assert.equal(document.getElementById('tabpill-glossary').textContent, '19');

  document.getElementById('gloscat-Dutch Grid Phrases').click();
  assert.ok(document.getElementById('glossary-count-badge').textContent.includes('Showing 14 of 112'));
  assert.equal(document.getElementById('tabpill-glossary').textContent, '14');

  document.getElementById('gloscat-ALL').click();

  // Search narrows to GOPACS
  const gSearch = document.getElementById('glossary-search');
  gSearch.value = 'GOPACS';
  gSearch.dispatchEvent(createMockEvent('input', { bubbles: true, target: gSearch }));
  assert.ok(document.getElementById('glossary-count-badge').textContent.includes('of 112'));
  const gCopy = document.querySelector('[data-copy-kind="glossary"]');
  assert.ok(gCopy, 'Glossary rows must render [data-copy-kind="glossary"] chips');

  gCopy.click();
  assert.ok(getClipboard().includes('GOPACS') || getClipboard().includes('Congestion'));
  gCopy.click({ shiftKey: true });
  assert.ok(getClipboard().startsWith('- **'), 'Shift+Click on glossary row must copy Markdown bullet');
  gCopy.click({ altKey: true });
  assert.doesNotThrow(() => JSON.parse(getClipboard()), 'Alt+Click on glossary row must copy valid JSON');

  // Impossible glossary query shows empty state + 1-click reset
  gSearch.value = 'zzzz_nonexistent_acronym_999';
  gSearch.dispatchEvent(createMockEvent('input', { bubbles: true, target: gSearch }));
  assert.ok(document.getElementById('glossary-count-badge').textContent.includes('Showing 0 of 112'));
  const resetBtn = document.querySelector('#glossary-empty-wrap [data-action="reset-active-filters"]');
  assert.ok(resetBtn, 'Glossary empty state must provide 1-click Reset All Filters');
  resetBtn.click();
  assert.ok(document.getElementById('glossary-count-badge').textContent.includes('Showing 112 of 112'));

  // Global Omnibox prioritizes acronym lookup (e.g. "GTV") and jumps directly to highlighted Glossary row
  document.getElementById('btn-tab-map').click();
  const omni = document.getElementById('global-quick-search');
  omni.value = 'GTV';
  omni.dispatchEvent(createMockEvent('input', { bubbles: true, target: omni }));
  const glosHit = document.querySelector('#omnibox-popover [data-jump-kind="glos"]');
  assert.ok(glosHit, 'Global Omnibox must surface matching Glossary abbreviation for "GTV"');
  glosHit.click();
  assert.equal(dev.stats().activeTab, 'tab-glossary');

  dev._internals.TimerRegistry.teardownAll();
});

// ============================================================================
// 8. THREE-MODE LANGUAGE & TERMINOLOGY ENGINE (nl | en | en-nl)
// ============================================================================
test('Three-Mode Language & Terminology Engine: Full Dutch (nl), Full English (en), English + Dutch Domain Terms Preserved (en-nl) & 3-Mode Glossary Comparison', () => {
  const env = createHeadlessDomHarness(demoHtml, { reducedMotion: true });
  const dev = env.window.EnexisDev;
  const { document, createMockEvent, setFocused } = env;

  // Boot default is 'en-nl' (English + Dutch Domain Terms Preserved)
  assert.equal(dev.stats().langMode, 'en-nl');
  assert.deepEqual(Array.from(dev.langs()), ['nl', 'en', 'en-nl']);
  assert.equal(document.documentElement.getAttribute('lang'), 'en');
  assert.equal(document.getElementById('lang-btn-en-nl').getAttribute('aria-pressed'), 'true');
  assert.ok(document.getElementById('station-table-body').innerHTML.includes('Fase 2 met CM'), 'en-nl mode must preserve Fase 2 met CM');

  // Switch to Mode 1: Full Dutch ('nl') via topbar button click
  document.getElementById('lang-btn-nl').click();
  assert.equal(dev.stats().langMode, 'nl');
  assert.equal(document.documentElement.getAttribute('lang'), 'nl');
  assert.equal(document.documentElement.getAttribute('data-lang-mode'), 'nl');
  assert.equal(document.getElementById('lang-btn-nl').getAttribute('aria-pressed'), 'true');
  assert.equal(document.getElementById('lang-btn-en-nl').getAttribute('aria-pressed'), 'false');
  assert.equal(env.window.localStorage.getItem('enexis_lang_mode'), 'nl');
  assert.ok(env.getReplacedUrl().includes('lang=nl'), 'URL state sync must persist lang=nl');
  assert.ok(document.getElementById('glossary-count-badge').textContent.includes('Toont 112 van 112 begrippen'));
  assert.ok(document.getElementById('solutions-grid').innerHTML.includes('Operationeel op schaal'), 'Full Dutch mode must localize Solutions Catalog');
  assert.ok(document.getElementById('audit-count-badge').textContent.includes('Toont 48 van 48'), 'Full Dutch mode must localize Audit count badge');
  assert.ok(document.getElementById('audit-ledger-list').innerHTML.includes('Broncontrole'), 'Dutch mode must preserve localized evidence dispositions');
  assert.equal(document.getElementById('audit-ledger-list').innerHTML.includes('Geverifieerd (HTTP 200)'), false, 'Language switching must not restore blanket verification');

  // Switch to Mode 2: Full English ('en') via topbar button click
  document.getElementById('lang-btn-en').click();
  assert.equal(dev.stats().langMode, 'en');
  assert.equal(document.documentElement.getAttribute('lang'), 'en');
  assert.equal(document.documentElement.getAttribute('data-lang-mode'), 'en');
  assert.equal(document.getElementById('lang-btn-en').getAttribute('aria-pressed'), 'true');
  assert.ok(document.getElementById('zbtn-Noord-Brabant').textContent.startsWith('North Brabant'), 'Full English mode must translate Noord-Brabant -> North Brabant');
  assert.ok(document.getElementById('station-table-body').innerHTML.includes('Phase 2 (with CM)'), 'Full English mode must translate Fase 2 met CM -> Phase 2 (with CM)');
  assert.ok(document.getElementById('station-table-body').innerHTML.includes('HV/MV transformer'), 'Full English mode must deterministically translate station planned_measure strings');

  // Switch back to Mode 3: English + Dutch Domain Terms Preserved ('en-nl')
  dev.lang('en-nl');
  assert.equal(dev.stats().langMode, 'en-nl');
  assert.ok(document.getElementById('zbtn-Noord-Brabant').textContent.startsWith('Noord-Brabant'), 'en-nl mode must preserve Noord-Brabant');
  assert.ok(document.getElementById('station-table-body').innerHTML.includes('Fase 2 met CM'));

  // Keyboard shortcut 'l' cycles language mode cleanly outside inputs ('en-nl' -> 'nl')
  setFocused(document.body);
  const lEv = createMockEvent('keydown', { bubbles: true, target: document.body, key: 'l' });
  document.dispatchEvent(lEv);
  assert.equal(lEv.defaultPrevented, true);
  assert.equal(dev.stats().langMode, 'nl');
  dev.lang('en-nl');

  // Tab 08 3-Mode Comparison Toggle renders all 3 registers side-by-side
  const cmpBtn = document.getElementById('glossary-compare-btn');
  assert.ok(cmpBtn, 'Tab 08 must render #glossary-compare-btn');
  assert.equal(dev.stats().glossaryCompareAll, false);
  cmpBtn.click();
  assert.equal(dev.stats().glossaryCompareAll, true);
  assert.equal(cmpBtn.getAttribute('aria-pressed'), 'true');
  const gHeadHtml = document.getElementById('glossary-table-head').innerHTML;
  assert.ok(gHeadHtml.includes('Volledig Nederlands') && gHeadHtml.includes('Full English') && gHeadHtml.includes('Dutch Domain Preserved'));

  dev._internals.TimerRegistry.teardownAll();
});

// ============================================================================
// 9. TAB 09 & STANDALONE DUTCH ENERGY INDUSTRY, EDSN & MARKET-SHARE SUITE
// ============================================================================
test('Tab 09 & Standalone Dutch Energy Industry Page: EDSN/Allocatie 2.0, SVG Market-Share Charts, 24 Entities, Role Filters, Omnibox & 3-Mode Localization', () => {
  const env = createHeadlessDomHarness(demoHtml, { reducedMotion: true });
  const dev = env.window.EnexisDev;
  const { document, createMockEvent, getClipboard, setFocused } = env;

  assert.equal(dev.stats().marketEntities, 24, 'Must embed all 24 verified Dutch energy entities');
  assert.equal(document.getElementById('btn-tab-market'), null, 'Market is a standalone page, not an atlas topic');
  assert.equal(document.getElementById('market-quick-btn'), null, 'the duplicate Market chip is gone');

  // Shortcut 'm' opens the standalone Energy market page; the atlas keeps its current topic
  document.getElementById('btn-tab-map').click();
  setFocused(document.body);
  const mKey = createMockEvent('keydown', { bubbles: true, target: document.body, key: 'm' });
  document.dispatchEvent(mKey);
  assert.equal(mKey.defaultPrevented, true);
  assert.equal(dev.stats().lastPageLink, 'pages/energy_market_nl.html');
  assert.equal(dev.stats().activeTab, 'tab-map');

  // Verify EDSN 6-module grid & graphical SVG market-share charts rendered
  assert.ok(document.getElementById('edsn-modules-grid').innerHTML.includes('Allocatie 2.0'));
  assert.ok(document.getElementById('edsn-modules-grid').innerHTML.includes('C-AR'));
  assert.ok(document.getElementById('nl-value-chain-svg'), 'Must render value-chain SVG');
  assert.ok(document.getElementById('nl-dso-concession-svg'), 'Must render Kadaster/CBS DSO concession SVG map');

  // Role filter chips sum to 8 + 4 + 6 + 6 = 24
  document.getElementById('mktrole-TSO & DSO').click();
  assert.ok(document.getElementById('market-count-badge').textContent.includes('Showing 8 of 24'));
  document.getElementById('mktrole-Data & Market Hub').click();
  assert.ok(document.getElementById('market-count-badge').textContent.includes('Showing 4 of 24'));
  document.getElementById('mktrole-Supplier').click();
  assert.ok(document.getElementById('market-count-badge').textContent.includes('Showing 6 of 24'));
  document.getElementById('mktrole-Producer').click();
  assert.ok(document.getElementById('market-count-badge').textContent.includes('Showing 6 of 24'));
  document.getElementById('mktrole-ALL').click();
  assert.ok(document.getElementById('market-count-badge').textContent.includes('Showing 24 of 24'));

  // Search narrows to EDSN (MKT-09) and supports Click / Shift+Click / Alt+Click power-copy
  const mSearch = document.getElementById('market-search');
  mSearch.value = 'Energie Data Services Nederland';
  mSearch.dispatchEvent(createMockEvent('input', { bubbles: true, target: mSearch }));
  assert.ok(document.getElementById('market-count-badge').textContent.includes('Showing 1 of 24'));
  const mCopy = document.querySelector('[data-copy-kind="market"]');
  assert.ok(mCopy, 'Market rows must render [data-copy-kind="market"] chips');
  mCopy.click();
  assert.ok(getClipboard().includes('EDSN'));
  mCopy.click({ shiftKey: true });
  assert.ok(getClipboard().startsWith('| '), 'Shift+Click must copy Markdown table row');
  mCopy.click({ altKey: true });
  assert.doesNotThrow(() => JSON.parse(getClipboard()), 'Alt+Click must copy valid JSON');

  // Keep the rendered data under its actual column heading: the atlas and
  // standalone guide share headers but have separate row renderers.
  const marketRecord = JSON.parse(getClipboard());
  const marketHeadings = document.getElementById('market-table-head').querySelectorAll('th');
  assert.deepEqual(marketHeadings.map(th => th.getAttribute('data-i18n')),
    ['thMktEntity', 'thMktOwner', 'thMktShare', 'thMktFoot', 'thMktCong', 'thMktSrc']);
  const marketCells = Array.from(document.getElementById('market-table-body').innerHTML.matchAll(/<td\b[^>]*>([\s\S]*?)<\/td>/g), m => m[1]);
  assert.equal(marketCells.length, 6, 'The filtered market row must match its six headers');
  const escapeCell = value => String(value).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  ['ownership', 'share_metric', 'footprint', 'congestion_role'].forEach((field, index) => {
    assert.equal(marketCells[index + 1].trim(), escapeCell(marketRecord[field]), `${field} must remain in its labeled market column`);
  });
  assert.ok(marketCells[0].includes(escapeCell(marketRecord.name)), 'The first cell must identify the organization');
  assert.ok(marketCells[0].includes(escapeCell(marketRecord.id)), 'The first cell must retain the organization ID');
  assert.equal(mCopy.closest('td'), mCopy.closest('tr').querySelectorAll('td')[5], 'Copy must be in Source & Copy, not an unrelated data column');
  assert.equal(mCopy.closest('td').querySelector('a').getAttribute('href'), marketRecord.url, 'Source & Copy must link to this row\'s primary source');

  // Empty-state reset recovery
  mSearch.value = 'nonexistent_market_party_xyz';
  mSearch.dispatchEvent(createMockEvent('input', { bubbles: true, target: mSearch }));
  assert.ok(document.getElementById('market-count-badge').textContent.includes('Showing 0 of 24'));
  const resetBtn = document.querySelector('#market-empty-wrap [data-action="reset-active-filters"]');
  assert.ok(resetBtn, 'Market empty state must expose Reset All Filters button');
  resetBtn.click();
  assert.ok(document.getElementById('market-count-badge').textContent.includes('Showing 24 of 24'));

  // Global Omnibox finds market actors (e.g. "Essent") and opens the Energy market page
  document.getElementById('btn-tab-map').click();
  const omni = document.getElementById('global-quick-search');
  omni.value = 'Essent';
  omni.dispatchEvent(createMockEvent('input', { bubbles: true, target: omni }));
  const mktHit = document.querySelector('#omnibox-popover [data-jump-kind="mkt"]');
  assert.ok(mktHit, 'Global Omnibox must surface market entity match for "Essent"');
  mktHit.click();
  assert.equal(dev.stats().lastPageLink, 'pages/energy_market_nl.html');

  // 3-Mode localization on EDSN & Market table
  dev.lang('nl');
  assert.ok(document.getElementById('market-count-badge').textContent.includes('Toont 24 van 24 partijen'));
  assert.ok(document.getElementById('edsn-modules-grid').innerHTML.includes('Kwartierallocatie'));
  dev.lang('en');
  assert.ok(document.getElementById('edsn-modules-grid').innerHTML.includes('Central Connection Registry'));
  dev.lang('en-nl');

  dev._internals.TimerRegistry.teardownAll();

  // Also boot standalone 1-page energy_market_nl.html in headless VM
  if (fs.existsSync(MARKET_HTML_PATH)) {
    const standaloneHtml = fs.readFileSync(MARKET_HTML_PATH, 'utf8');
    const saEnv = createHeadlessDomHarness(standaloneHtml, { reducedMotion: true });
    assert.ok(saEnv.document.getElementById('market-standalone-hero'));
    assert.ok(saEnv.document.getElementById('market-count-badge').textContent.includes('Showing 24 of 24'));
    saEnv.document.getElementById('lang-btn-nl').click();
    assert.ok(saEnv.document.getElementById('market-count-badge').textContent.includes('Toont 24 van 24 partijen'));
  }
});

// ============================================================================
// 10. STANDALONE PROJECT STARTING PAGE & 12-PROVINCE HERO PORTAL (start.html — D-01..D-50)
// ============================================================================
test('Standalone Starting Page (start.html): Full 50-Item Delight, Physics Motion, Omnibox, 6-Format Export Studio, Power-Copy & Fault Recovery', () => {
  assert.equal(fs.existsSync(START_HTML_PATH), true, 'start.html must exist in canonical root');
  const startHtml = fs.readFileSync(START_HTML_PATH, 'utf8');
  const env = createHeadlessDomHarness(startHtml, { reducedMotion: true });
  env.window.__HEADLESS_TEST__ = true;
  const dev = env.window.StartPortalDev;
  const { document, createMockEvent, getClipboard, getReplacedUrl, setFocused, MockElement } = env;
  const internals = dev._internals;

  assert.ok(dev && env.window.AppDev === dev, 'window.StartPortalDev & window.AppDev must be exposed on start.html (D-30)');
  assert.ok(dev.help().includes('StartPortalDev.export'), 'help() must document console commands (D-30)');
  assert.equal(dev.stats().provinces, 12);
  assert.equal(dev.stats().operators, 7, 'All 7 Dutch electricity network operators must be represented individually');
  assert.equal(dev.stats().modules, 10);
  assert.ok(document.getElementById('hero-launchpad'), 'start.html must render #hero-launchpad');
  assert.ok(document.getElementById('start-nl-map'), 'start.html must render #start-nl-map');
  assert.ok(startHtml.includes('434,989'), 'start.html must display exact canonical 434,989 PC6 Afname count');
  assert.ok(startHtml.includes('47.30%'), 'start.html must display exact canonical 47.30% Double-Lock share');
  assert.ok(startHtml.includes('grid_congestion_3d.html?ch=ch5'), 'start.html hero must include direct 5-chapter 3D story links');
  assert.equal(document.getElementById('start-cta-atlas').getAttribute('href'), '../index.html');
  assert.equal(document.getElementById('start-cta-solver').getAttribute('href'), '../index.html?tab=tab-network');
  assert.equal(document.getElementById('start-cta-market').getAttribute('href'), 'energy_market_nl.html');
  assert.equal(document.getElementById('start-cta-congestion').getAttribute('href'), 'grid_congestion_nl.html');

  // Interactive 7-Operator sorting & province-concession highlighting
  assert.equal(dev.sortOperators('afname')[0], 'Coteq Netbeheer', 'Sorting by Afname lock must place 100.0% Coteq first');
  assert.equal(dev.sortOperators('conn')[0], 'Liander / Alliander', 'Sorting by connections must place 3.36M Liander first');
  assert.equal(dev.sortOperators('default')[0], 'Enexis Netbeheer', 'Default sort restores Enexis focus first');
  dev.focusOperator(2); // Stedin (ZH, UT, ZE)
  assert.equal(document.querySelector('#start-nl-map [data-prov="Utrecht"]').classList.contains('s-op-highlight'), true);
  dev.focusOperator(0); // Restore Enexis

  // Verify index.html itself kept its clean original header (no #hero-launchpad inside index.html)
  assert.equal(demoHtml.includes('id="hero-launchpad"'), false, 'index.html must retain its original clean header layout');

  // D-01 & D-27: Reduced-motion guard, underdamped spring physics & deep-frozen primary datasets
  assert.equal(internals.canAnimate(), false, 'canAnimate() must respect prefers-reduced-motion: reduce');
  assert.ok(internals.evalUnderdampedSpring(0.26, 290, 24, 1) > 1.0, 'Underdamped spring must exhibit physical overshoot');
  assert.ok(Math.abs(internals.evalUnderdampedSpring(1.5, 290, 24, 1) - 1.0) < 0.002, 'Spring must converge to 1.0');
  assert.equal(Object.isFrozen(internals.PROV_TEL), true, 'PROV_TEL must be deep-frozen (D-27)');
  assert.equal(Object.isFrozen(internals.OPERATORS_LIST), true, 'OPERATORS_LIST must be deep-frozen (D-27)');
  assert.equal(Object.isFrozen(internals.MODULES_LIST), true, 'MODULES_LIST must be deep-frozen (D-27)');

  // D-36 & D-29: Province selection updates live HUD, RD New (EPSG:28992) coordinates, favicon & URL query (D-18)
  const nbPath = document.querySelector('#start-nl-map [data-prov="Limburg"]');
  assert.ok(nbPath, '12-province map must contain [data-prov="Limburg"]');
  nbPath.dispatchEvent(createMockEvent('focusin', { bubbles: true, target: nbPath }));
  assert.equal(dev.stats().selectedProvince, 'Limburg');
  assert.ok(document.getElementById('start-map-hud-text').innerHTML.includes('Limburg'));
  assert.ok(document.getElementById('start-coord-hud').textContent.includes('RD ('), 'Coordinate HUD must display RD New coordinates (D-36)');
  assert.ok(getReplacedUrl().includes('prov=Limburg'), 'URL query must sync selected province via replaceState (D-18)');
  assert.ok(document.getElementById('dyn-favicon').getAttribute('href').startsWith('data:image/svg+xml,'), 'Dynamic SVG favicon must update (D-29)');

  // D-16: Fisher-Yates ShuffleBag visits all 12 provinces without repeat in a single cycle
  const seenProvs = new Set();
  for (let i = 0; i < 12; i++) {
    const r = dev.random('provinces');
    seenProvs.add(r.province);
  }
  assert.equal(seenProvs.size, 12, 'ShuffleBag must visit all 12 Dutch provinces before any repeat (D-16)');

  // D-11..D-15 & D-19: Omnibox, Non-Hijack Guard, Roving Arrow Keys, Focus Restoration & Escape Priority Stack
  const modInp = document.getElementById('module-filter-search');
  setFocused(modInp);
  // Typing 't' inside input or pressing Ctrl+T must NOT hijack theme!
  const prevTheme = dev.stats().theme;
  document.dispatchEvent(createMockEvent('keydown', { key: 't', bubbles: true, target: modInp }));
  document.dispatchEvent(createMockEvent('keydown', { key: 't', ctrlKey: true, bubbles: true, target: document.body }));
  assert.equal(dev.stats().theme, prevTheme, 'Single-key shortcuts must never fire inside INPUT or with Ctrl/Cmd/Alt (D-13)');

  // Ctrl+K focuses global omnibox & searches across provinces, operators & modules
  document.dispatchEvent(createMockEvent('keydown', { key: 'k', ctrlKey: true, bubbles: true, target: document.body }));
  const omni = document.getElementById('global-quick-search');
  omni.value = 'Groningen';
  omni.dispatchEvent(createMockEvent('input', { bubbles: true, target: omni }));
  assert.equal(document.getElementById('omnibox-popover').classList.contains('hidden'), false);
  // Open shortcut modal on top, then verify deterministic 1-layer-per-Escape stack!
  const scBtn = document.getElementById('shortcuts-btn');
  scBtn.closest('.workspace-menu').setAttribute('open', '');
  setFocused(scBtn);
  scBtn.click();
  assert.equal(document.getElementById('shortcut-modal').classList.contains('hidden'), false);

  // Filter modules so all 4 Escape layers exist simultaneously: popover -> modal -> input -> filters
  dev.filterModules({ cat: 'GIS', q: 'DistFlow' });
  assert.equal(dev.stats().visibleModules, 1);
  omni.value = 'Groningen';
  omni.dispatchEvent(createMockEvent('input', { bubbles: true, target: omni }));
  assert.equal(internals.escapePriority(), 'popover', 'Esc #1 must close omnibox popover only');
  assert.equal(internals.escapePriority(), 'modal', 'Esc #2 must close topmost modal & restore opener focus (D-19)');
  assert.equal(document.activeElement?.id, scBtn.id, 'Closing modal must restore focus to exact opener button (D-19)');
  setFocused(omni);
  assert.equal(internals.escapePriority(), 'input', 'Esc #3 must clear focused search input');
  assert.equal(internals.escapePriority(), 'filters', 'Esc #4 must reset transient module filters');
  assert.equal(dev.stats().visibleModules, 10);

  // D-14: Arrow-key roving tabindex wrap-around on category pills
  const catAll = document.getElementById('modcat-ALL');
  setFocused(catAll);
  document.dispatchEvent(createMockEvent('keydown', { key: 'ArrowLeft', bubbles: true, target: catAll }));
  assert.equal(document.getElementById('modcat-GOV').getAttribute('tabindex'), '0', 'ArrowLeft on first pill must wrap to last pill (D-14)');

  // D-20 & D-28: Zero-dead-end empty state with 1-click Reset
  dev.filterModules({ cat: 'DATA', q: 'impossible_module_xyz_999' });
  assert.equal(dev.stats().visibleModules, 0);
  assert.equal(document.getElementById('start-empty-wrap').classList.contains('hidden'), false);
  const resetBtn = document.querySelector('#start-empty-wrap [data-action="reset-active-filters"]');
  assert.ok(resetBtn, 'Empty state must render 1-click Reset All Filters button (D-20)');
  resetBtn.click();
  assert.equal(dev.stats().visibleModules, 10);

  // D-22 & D-23: Modifier-Click Power Copy (Click = Summary, Shift+Click = Markdown, Alt+Click = JSON) + "Copied ✓" Morph
  const provCopy = document.getElementById('prov-copy-btn');
  provCopy.dispatchEvent(createMockEvent('click', { bubbles: true, target: provCopy }));
  assert.ok(getClipboard().includes('Afname lock'), 'Click must copy concise summary');
  assert.ok(provCopy.innerHTML.includes('Copied'), 'Copy button must morph to "Copied ✓" (D-22)');
  provCopy.dispatchEvent(createMockEvent('click', { shiftKey: true, bubbles: true, target: provCopy }));
  assert.ok(getClipboard().startsWith('| **'), 'Shift+Click must copy Markdown table row (D-23)');
  provCopy.dispatchEvent(createMockEvent('click', { altKey: true, bubbles: true, target: provCopy }));
  assert.equal(JSON.parse(getClipboard()).is_enexis !== undefined, true, 'Alt+Click must copy structured JSON record (D-23)');

  // D-24..D-27: 6-Format Export Studio + Scenario Import + Sync Pulse Indicator
  for (const fmt of ['json', 'csv', 'md', 'css', 'svg', 'html']) {
    const out = dev.export(fmt, 'all');
    assert.ok(out.content.length > 80, `Export format "${fmt}" must generate non-empty content`);
  }
  const censusJson = JSON.parse(dev.export('json', 'all').content).national_census;
  assert.equal(censusJson.pc6_afname_locked, 434989);
  assert.equal(censusJson.double_locked_pct, 47.30);
  const okImport = internals.importScenarioText('portal_scenario.json', JSON.stringify({
    studio_theme: 'nordic-slate',
    selected_province: 'Overijssel',
    active_module_category: 'GIS'
  }));
  assert.equal(okImport, true);
  assert.equal(dev.stats().theme, 'nordic-slate');
  assert.equal(dev.stats().selectedProvince, 'Overijssel');
  assert.equal(dev.stats().isDirty, true, 'Importing scenario must activate #export-sync-pulse dirty state (D-25)');
  assert.equal(internals.importScenarioText('bad.json', '{broken_json'), false, 'Malformed JSON import must fail safely without throwing');

  // 3-Mode localization ('nl' | 'en' | 'en-nl'), Theme cycling & Diagnostic role="switch" (D-31, D-37)
  document.getElementById('start-lang-nl').click();
  assert.equal(dev.stats().langMode, 'nl');
  assert.equal(document.querySelector('[data-i18n="ctaPrimary"]').textContent, 'Open Interactieve GIS-Atlas');
  assert.equal(document.querySelector('[data-i18n="cta3d"]').textContent, 'Open 3D Netcongestie Twin');
  assert.equal(document.getElementById('surprise-me-btn').textContent, 'Verras');
  assert.ok(document.getElementById('global-quick-search').getAttribute('placeholder').includes('Zoek provincies'));
  document.getElementById('start-lang-en').click();
  assert.equal(dev.stats().langMode, 'en');
  assert.equal(document.querySelector('[data-i18n="ctaPrimary"]').textContent, 'Enter Interactive GIS Atlas');
  document.getElementById('start-diag-switch').click();
  assert.equal(document.documentElement.getAttribute('data-diagnostic'), 'luminance');

  // D-38, D-44 & D-45: Broken-IMG SVG fallback, Fault Isolation Recovery & Zero Leaked Timers
  const brokenImg = new MockElement('IMG', { alt: 'Offline Test Schematic' }, document);
  internals.handleMediaLoadError({ target: brokenImg });
  assert.ok(brokenImg.src.startsWith('data:image/svg+xml,'), 'Broken IMG must swap to inline SVG fallback (D-38)');

  internals.recordFault('unit-test', new Error('Simulated UI fault'));
  assert.equal(document.getElementById('error-boundary-banner').classList.contains('hidden'), false);
  internals.recoverFault();
  assert.equal(document.getElementById('error-boundary-banner').classList.contains('hidden'), true);
  internals.TimerRegistry.teardownAll();
  assert.equal(internals.TimerRegistry.activeCount(), 0, 'TimerRegistry teardown must leave 0 leaked timers (D-44)');
});

// ============================================================================
// 11. STANDALONE 3D GRID CONGESTION DIGITAL TWIN (grid_congestion_3d.html — D-01..D-50 + ADVERSARIAL PHYSICS AUDIT)
// ============================================================================
test('Standalone 3D Grid Congestion Digital Twin (grid_congestion_3d.html): Authored 5-Chapter Scenarios, Per-Feeder Flows, Daylight Contrast, Cinema Mode, 9-Zone Filter & 6-Format Export', () => {
  assert.equal(fs.existsSync(GRID_3D_HTML_PATH), true, 'grid_congestion_3d.html must exist in canonical root');
  const html3d = fs.readFileSync(GRID_3D_HTML_PATH, 'utf8');
  const env = createHeadlessDomHarness(html3d, { reducedMotion: true });
  const dev = env.window.Congestion3DDev;
  const { document, createMockEvent, getClipboard, getReplacedUrl, setFocused } = env;
  const internals = dev._internals;

  // Verify standalone desktop CSS utility classes & WCAG AA/AAA daylight contrast tokens
  assert.ok(html3d.includes('[data-studio-theme="academic-light"]'), '3D CSS must scope light-mode tokens explicitly');
  assert.ok(html3d.includes('--fg: #0f172a'), 'Daylight themes must enforce dark slate foreground contrast');
  assert.ok(html3d.includes('.btn-chip {'), 'Standalone pages must bundle .btn-chip desktop base CSS');
  assert.ok(html3d.includes('.badge {'), 'Standalone pages must bundle .badge desktop base CSS');

  assert.ok(dev && env.window.AppDev === dev, 'window.Congestion3DDev & window.AppDev must be exposed on grid_congestion_3d.html (D-30)');
  assert.ok(dev.help().includes('Congestion3DDev.export'), 'help() must document 3D console commands (D-30)');
  assert.equal(dev.stats().chaptersCount, 5);
  assert.equal(dev.stats().zonesCount, 9);
  assert.equal(dev.stats().chapterId, 'ch3', 'Boots in Chapter 3 (Winter Evening Crunch) by default');

  // Authored Chapter 3 (18:30 Winter Afname Peak): >125% Afname overload, EN 50160 voltage sag <207V, 0 MW solar feeder!
  const st3 = dev.stats();
  assert.ok(st3.loadingPct > 125, `Chapter 3 must show >125% Afname overload, got ${st3.loadingPct}`);
  assert.ok(st3.netFlowMw > 120, `Chapter 3 must show >120 MW forward Afname flow, got ${st3.netFlowMw}`);
  assert.ok(st3.lvVolt < 207, `Chapter 3 must trigger EN 50160 undervoltage sag (<207V), got ${st3.lvVolt}`);
  assert.ok(st3.hotSpotC > 85, `Chapter 3 IEC 60076-7 thermal hot-spot must exceed 85C, got ${st3.hotSpotC}`);
  assert.equal(st3.linkFlowsMw[2], 0, 'Solar Park feeder (link 2) must carry 0 MW at 0% winter evening irradiance');
  assert.equal(st3.queueUnlocked, false, 'Waiting queue must be locked during overload');
  assert.ok(document.getElementById('queue-status-banner').textContent.includes('LOCKED'));

  // Authored Chapter 1 (09:30 Morning N-1 Baseline): Nominal EN 50160 voltage & Fase 0 safe headroom
  dev.chapter('ch1');
  const st1 = dev.stats();
  assert.ok(st1.loadingPct < 70 && st1.netFlowMw > 30, `Chapter 1 must show balanced Afname <70%, got ${st1.loadingPct}%`);
  assert.ok(st1.lvVolt >= 207 && st1.lvVolt <= 253, `Chapter 1 LV voltage must be within EN 50160 [207V, 253V], got ${st1.lvVolt}`);
  assert.equal(st1.queueUnlocked, true);

  // Authored Chapter 2 (13:00 Midday Solar & Wind Surge): Reverse Opwek <-100 MW & EN 50160 >253V PV inverter trip!
  dev.chapter('ch2');
  const st2 = dev.stats();
  assert.ok(st2.netFlowMw < -100, `Chapter 2 must show <-100 MW reverse Opwek feed-in, got ${st2.netFlowMw}`);
  assert.ok(st2.loadingPct > 115, `Chapter 2 must overload transformer >115%, got ${st2.loadingPct}`);
  assert.ok(st2.lvVolt > 253, `Chapter 2 must trigger EN 50160 overvoltage PV trip (>253V), got ${st2.lvVolt}`);
  assert.ok(st2.linkFlowsMw[2] < -70, `Solar Park feeder must export <-70 MW reverse power in ch2, got ${st2.linkFlowsMw[2]}`);

  // Authored Chapter 4 (11:15 Spookcapaciteit / Ghost GTV): Physical load <80%, Contracted GTV >=105% lock, interactive #mit-ghostGtv toggle!
  dev.chapter('ch4');
  const st4 = dev.stats();
  assert.equal(st4.ghostGtv, true);
  assert.ok(st4.physicalLoadingPct < 80, `Chapter 4 modeled physical load must be <80%, got ${st4.physicalLoadingPct}`);
  assert.ok(st4.loadingPct >= 105, `Chapter 4 contracted GTV lock must be >=105%, got ${st4.loadingPct}`);
  assert.equal(st4.queueUnlocked, false);
  const ghostChk = document.getElementById('mit-ghostGtv');
  assert.ok(ghostChk, '#mit-ghostGtv toggle must exist in Mitigation Deck');
  ghostChk.click();
  assert.equal(dev.stats().ghostGtv, false);
  assert.ok(dev.stats().loadingPct < 80, 'Releasing Ghost GTV lock (GOTORK) must drop effective loading to physical <80%');
  assert.equal(dev.stats().queueUnlocked, true);

  // Authored Chapter 5 (18:30 Smart Grid Relief): Energy-conserving GTO BESS discharge, >45 pp relief & queue UNLOCKED!
  dev.chapter('ch5');
  const st5 = dev.stats();
  assert.equal(st5.chapterId, 'ch5');
  assert.ok(st5.loadingPct < 90, `Expected <90% loading with 4 mitigations active, got ${st5.loadingPct}`);
  assert.ok(st5.bessMw < -5, `GTO BESS must discharge (< -5 MW) from conserved SoC during 18:30 peak, got ${st5.bessMw}`);
  assert.ok(st5.bessSocPct >= 0, 'GTO BESS SoC must remain non-negative');
  assert.ok(st5.peakReliefPp > 45, `Mitigations must achieve >45 percentage-point relief vs unmitigated baseline, got ${st5.peakReliefPp}`);
  assert.equal(st5.queueUnlocked, true);
  assert.ok(document.getElementById('queue-status-banner').textContent.includes('ILLUSTRATIVE QUEUE RELEASE'));

  // Cinema Mode ('H' / dev.cinema) & Collapsible Side Drawers
  dev.cinema(true);
  assert.equal(dev.stats().cinemaMode, true);
  assert.equal(document.body.classList.contains('hud-cinema'), true);
  dev.cinema(false);
  assert.equal(dev.stats().cinemaMode, false);
  const scrubbed = dev.scrubHour(13.0);
  assert.equal(scrubbed.hour, 13.0, 'Congestion3DDev.scrubHour(13.0) must scrub diurnal timeline to 13:00');

  // D-01 & D-27: Reduced-motion guard & deep-frozen 3D datasets
  assert.equal(internals.canAnimate(), false);
  assert.equal(Object.isFrozen(internals.CHAPTERS_DATA), true, 'CHAPTERS_DATA must be deep-frozen (D-27)');
  assert.equal(Object.isFrozen(internals.ZONES_DATA), true, 'ZONES_DATA must be deep-frozen (D-27)');

  // Select affected stakeholder zone ('housing_queue') & verify dossier, 3D coordinates HUD (D-36) & URL sync (D-18)
  dev.selectZone('housing_queue');
  assert.equal(dev.stats().selectedZoneId, 'housing_queue');
  assert.ok(document.getElementById('actor-dossier-card').innerHTML.includes('85k Homes'));
  assert.ok(document.getElementById('hud-3d-coords').textContent.includes('17.5'), '3D coordinate HUD must reflect housing_queue world position (D-36)');
  assert.ok(getReplacedUrl().includes('zone=housing_queue'), 'URL query must sync active 3D zone via replaceState (D-18)');

  // D-16: Fisher-Yates ShuffleBag visits all 9 3D zones without repeat in a single cycle
  const seenZones = new Set();
  for (let i = 0; i < 9; i++) {
    const r = dev.random('zones');
    seenZones.add(r.zone.id);
  }
  assert.equal(seenZones.size, 9, 'ShuffleBag must visit all 9 3D diorama zones before any repeat (D-16)');

  // D-11..D-15 & D-20: Omnibox jump, Non-Hijack Guard, Zero-Dead-End Empty State & Deterministic Escape Stack
  const zInp = document.getElementById('actor-filter-search');
  setFocused(zInp);
  const curCh = dev.stats().chapterId;
  document.dispatchEvent(createMockEvent('keydown', { key: '1', bubbles: true, target: zInp }));
  assert.equal(dev.stats().chapterId, curCh, 'Chapter shortcut "1" must not fire when typing inside #actor-filter-search (D-13)');

  const omni3d = document.getElementById('global-quick-search');
  omni3d.value = 'Solar';
  omni3d.dispatchEvent(createMockEvent('input', { bubbles: true, target: omni3d }));
  const zoneHit = document.querySelector('#omnibox-popover [data-jump-kind="zone"]');
  assert.ok(zoneHit, '3D Omnibox must match Solar Park zone (D-11)');
  zoneHit.click();
  assert.equal(dev.stats().selectedZoneId, 'solar_park');

  // Filter zones to 0 matches -> verify expressive empty state & 1-click Reset (D-20)
  assert.equal(dev.filterZones({ cat: 'GRID', q: 'nonexistent_zone_999' }), 0);
  assert.equal(document.getElementById('actor-empty-wrap').classList.contains('hidden'), false);
  document.querySelector('#actor-empty-wrap [data-action="reset-active-filters"]').click();
  assert.equal(dev.stats().visibleZonesCount, 9);

  // D-22 & D-23: Power-Copy on Live Substation Telemetry (Click, Shift+Click, Alt+Click)
  const telCopy = document.getElementById('tel-copy-btn');
  telCopy.dispatchEvent(createMockEvent('click', { bubbles: true, target: telCopy }));
  assert.ok(getClipboard().includes('3D Substation'), 'Click copies telemetry summary');
  telCopy.dispatchEvent(createMockEvent('click', { shiftKey: true, bubbles: true, target: telCopy }));
  assert.ok(getClipboard().startsWith('| **'), 'Shift+Click copies Markdown row');
  telCopy.dispatchEvent(createMockEvent('click', { altKey: true, bubbles: true, target: telCopy }));
  assert.equal(typeof JSON.parse(getClipboard()).loading_pct, 'number', 'Alt+Click copies structured JSON telemetry');

  // D-24..D-27: 6-Format Export Studio + Scenario JSON Import + Dirty Sync Pulse
  for (const fmt of ['json', 'csv', 'md', 'css', 'svg', 'html']) {
    const out = dev.export(fmt, 'all');
    assert.ok(out.content.length > 80, `3D export format "${fmt}" must generate non-empty content`);
  }
  assert.equal(internals.importScenarioText('twin_state.json', JSON.stringify({
    scenario: { chapterId: 'ch2', selectedZoneId: 'tennet_ehv', hour: 13.0, solarPct: 140, demandPct: 44 }
  })), true);
  assert.equal(dev.stats().selectedZoneId, 'tennet_ehv');
  assert.equal(dev.stats().isDirty, true, 'Scenario import must light up #export-sync-pulse (D-25)');

  // 3-Mode localization ('nl' | 'en' | 'en-nl'), Theme cycling ('control-dark' -> 'nordic-slate') & Diagnostic switch
  dev.chapter('ch5');
  assert.equal(document.getElementById('actor-count-badge').textContent, 'Showing 9 of 9');
  document.getElementById('lang-3d-nl').click();
  assert.equal(dev.stats().langMode, 'nl');
  assert.equal(document.getElementById('actor-count-badge').textContent, 'Toont 9 van 9');
  assert.ok(document.getElementById('queue-status-banner').textContent.includes('ILLUSTRATIEVE VRIJGAVE'));
  assert.ok(document.getElementById('global-quick-search').getAttribute('placeholder').includes('Zoek 3D-zones'));
  assert.equal(dev.stats().theme, 'control-dark');
  assert.equal(document.getElementById('meta-color-scheme').getAttribute('content'), 'dark light');
  dev.theme('academic-light');
  assert.equal(document.getElementById('meta-color-scheme').getAttribute('content'), 'light dark');
  document.getElementById('btn-3d-theme').click();
  assert.equal(dev.stats().theme, 'solar-paper');
  document.getElementById('diag-3d-switch').click();
  assert.equal(document.documentElement.getAttribute('data-diagnostic'), 'luminance');

  // D-44 & D-45: Fault Recovery & Zero Leaked Timers
  internals.recordFault('webgl-test', new Error('Simulated 3D HUD fault'));
  assert.equal(document.getElementById('error-boundary-banner').classList.contains('hidden'), false);
  internals.recoverFault();
  assert.equal(document.getElementById('error-boundary-banner').classList.contains('hidden'), true);
  internals.TimerRegistry.teardownAll();
  assert.equal(internals.TimerRegistry.activeCount(), 0, 'TimerRegistry teardown must leave 0 leaked timers (D-44)');
});

// ============================================================================
// 12. STANDALONE DUTCH ENERGY MARKET & EDSN GUIDE (energy_market_nl.html — D-01..D-50)
// ============================================================================
test('Standalone Dutch Energy Market & EDSN Guide (energy_market_nl.html): Full 50-Item Delight, 24-Actor ShuffleBag, Omnibox, 6-Format Export Studio & Fault Recovery', () => {
  assert.equal(fs.existsSync(MARKET_HTML_PATH), true, 'energy_market_nl.html must exist in canonical root');
  const mktHtml = fs.readFileSync(MARKET_HTML_PATH, 'utf8');
  const env = createHeadlessDomHarness(mktHtml, { reducedMotion: true });
  const dev = env.window.MarketPortalDev;
  const { document, createMockEvent, getClipboard, getReplacedUrl, setFocused } = env;
  const internals = dev._internals;

  assert.ok(dev && env.window.AppDev === dev, 'window.MarketPortalDev & window.AppDev must be exposed on energy_market_nl.html (D-30)');
  assert.ok(dev.help().includes('MarketPortalDev.export'), 'help() must document console API (D-30)');
  assert.equal(dev.stats().entities, 24);
  assert.equal(dev.stats().visibleEntities, 24);
  assert.equal(dev.stats().edsnPlatforms, 6);
  assert.equal(Object.isFrozen(internals.MARKET_ENTITIES), true, 'MARKET_ENTITIES must be deep-frozen (D-27)');
  assert.equal(Object.isFrozen(internals.EDSN_PLATFORMS), true, 'EDSN_PLATFORMS must be deep-frozen (D-27)');

  // D-16: Fisher-Yates ShuffleBag visits all 24 Dutch energy actors without repeat in a single cycle
  const seenIds = new Set();
  for (let i = 0; i < 24; i++) {
    const r = dev.random();
    seenIds.add(r.entity.id);
  }
  assert.equal(seenIds.size, 24, 'ShuffleBag must visit all 24 verified Dutch energy entities before any repeat (D-16)');
  assert.ok(document.getElementById('mkt-hover-telemetry').textContent.includes('MKT-'), 'Live hover telemetry pill must update on entity discovery (D-36)');

  // D-11..D-15 & D-20: Global Omnibox search, Zero-Dead-End Empty State & Deterministic Escape Stack
  const omni = document.getElementById('global-quick-search');
  omni.value = 'TenneT';
  omni.dispatchEvent(createMockEvent('input', { bubbles: true, target: omni }));
  assert.equal(document.getElementById('omnibox-popover').classList.contains('hidden'), false);
  const scBtn = document.getElementById('shortcuts-btn');
  scBtn.closest('.workspace-menu').setAttribute('open', '');
  setFocused(scBtn);
  scBtn.click();
  dev.filter({ role: 'Supplier', q: 'Essent' });
  assert.equal(dev.stats().visibleEntities, 1);
  assert.ok(getReplacedUrl().includes('mrole=Supplier'), 'URL query must sync active market role via replaceState (D-18)');

  omni.value = 'TenneT';
  omni.dispatchEvent(createMockEvent('input', { bubbles: true, target: omni }));
  assert.equal(internals.escapePriority(), 'popover', 'Esc #1 closes omnibox popover');
  assert.equal(internals.escapePriority(), 'modal', 'Esc #2 closes shortcut modal & restores focus');
  assert.equal(document.activeElement?.id, scBtn.id);
  setFocused(omni);
  assert.equal(internals.escapePriority(), 'input', 'Esc #3 clears & blurs focused search input');
  assert.equal(internals.escapePriority(), 'filters', 'Esc #4 resets transient market filters');
  assert.equal(dev.stats().visibleEntities, 24);

  // Zero-dead-end empty state
  assert.equal(dev.filter({ role: 'Producer', q: 'impossible_actor_xyz_999' }), 0);
  const resetBtn = document.querySelector('#market-empty-wrap [data-action="reset-active-filters"]');
  assert.ok(resetBtn, 'Empty state must render 1-click Reset All Filters button (D-20)');
  resetBtn.click();
  assert.equal(dev.stats().visibleEntities, 24);

  // D-22 & D-23: Modifier-Click Power Copy + "Copied ✓" Morph
  const cpBtn = document.querySelector('#market-table-body [data-copy-kind="market"]');
  cpBtn.dispatchEvent(createMockEvent('click', { bubbles: true, target: cpBtn }));
  assert.ok(getClipboard().includes('TenneT'), 'Click copies concise summary');
  assert.ok(cpBtn.innerHTML.includes('Copied'), 'Copy button morphs to "Copied ✓" (D-22)');
  cpBtn.dispatchEvent(createMockEvent('click', { shiftKey: true, bubbles: true, target: cpBtn }));
  assert.ok(getClipboard().startsWith('| **'), 'Shift+Click copies Markdown citation row (D-23)');
  cpBtn.dispatchEvent(createMockEvent('click', { altKey: true, bubbles: true, target: cpBtn }));
  assert.equal(JSON.parse(getClipboard()).id, 'MKT-01', 'Alt+Click copies structured JSON record (D-23)');

  // D-24..D-27: 6-Format Export Studio + Scenario Import + Sync Pulse Indicator
  for (const fmt of ['json', 'csv', 'md', 'css', 'svg', 'html']) {
    const out = dev.export(fmt, 'all');
    assert.ok(out.content.length > 80, `Market export format "${fmt}" must generate non-empty content`);
  }
  assert.equal(internals.importScenarioText('market_scenario.json', JSON.stringify({
    studio_theme: 'midnight-oled',
    active_market_role: 'TSO & DSO'
  })), true);
  assert.equal(dev.stats().theme, 'midnight-oled');
  assert.equal(document.getElementById('meta-color-scheme').getAttribute('content'), 'dark light');
  assert.equal(dev.stats().visibleEntities, 8);
  assert.equal(dev.stats().isDirty, true);

  // Diagnostic switch, Fault Recovery & Zero Leaked Timers (D-37, D-44, D-45)
  document.getElementById('mkt-diag-switch').click();
  assert.equal(document.documentElement.getAttribute('data-diagnostic'), 'luminance');
  internals.recordFault('market-test', new Error('Simulated market UI fault'));
  assert.equal(document.getElementById('error-boundary-banner').classList.contains('hidden'), false);
  internals.recoverFault();
  assert.equal(document.getElementById('error-boundary-banner').classList.contains('hidden'), true);

  // Interactive Allocatie 2.0 (cSMA) & Dynamic Spot Peak-Shaving Simulator check
  const dynSlider = document.getElementById('mkt-sim-dynamic');
  assert.ok(dynSlider, 'Market guide must embed interactive Allocatie 2.0 #mkt-sim-dynamic slider');
  dynSlider.value = '48';
  dynSlider.dispatchEvent(createMockEvent('input', { bubbles: true, target: dynSlider }));
  assert.ok(document.getElementById('mkt-kpi-shave').textContent.includes('GW'), 'Allocatie 2.0 simulator must update live GW peak-shave KPI');

  internals.TimerRegistry.teardownAll();
  assert.equal(internals.TimerRegistry.activeCount(), 0, 'TimerRegistry teardown must leave 0 leaked timers (D-44)');
});

// ============================================================================
// 13. STANDALONE NETWORK CONGESTION ECONOMICS & TOP-5 SOLUTIONS (grid_congestion_nl.html + #tab-congestion — D-01..D-50)
// ============================================================================
test('Standalone Network Congestion Economics & Top-5 Solutions (grid_congestion_nl.html + #tab-congestion): Full 50-Item Delight, Live MCDA Ranker, Illustrative 52% Scenario Cap, 28-Claim ShuffleBag & 6-Format Export Studio', () => {
  assert.equal(fs.existsSync(CONGESTION_HTML_PATH), true, 'grid_congestion_nl.html must exist in canonical root');
  const cngHtml = fs.readFileSync(CONGESTION_HTML_PATH, 'utf8');
  const env = createHeadlessDomHarness(cngHtml, { reducedMotion: true });
  const dev = env.window.CongestionPortalDev;
  const { document, createMockEvent, getClipboard, getReplacedUrl, setFocused } = env;
  const internals = dev._internals;

  assert.ok(dev && env.window.AppDev === dev, 'window.CongestionPortalDev & window.AppDev must be exposed on grid_congestion_nl.html (D-30)');
  assert.ok(dev.help().includes('rerank'), 'help() must document MCDA rerank & relief simulator CLI (D-30)');
  assert.equal(dev.stats().evidenceClaims, 28);
  assert.equal(dev.stats().visibleClaims, 28);
  assert.equal(dev.stats().top5Leader, 'TOP-01', 'Balanced MCDA weights rank TOP-01 (#1 Gate-2 Purge + ATR85 + GTV Sub-Leasing) first');
  assert.equal(Object.isFrozen(internals.CONGESTION_DATA), true, 'CONGESTION_DATA must be deep-frozen (D-27)');

  // Live MCDA Sensitivity Ranker: switching to "housing" (Housing & Equity First) promotes TOP-02 (Connect & Steer LV Right) to #1!
  const housingOrder = dev.rerank('housing');
  assert.equal(housingOrder[0].id, 'TOP-02', 'Housing & Equity preset must promote TOP-02 (Connect & Steer 4.2 kW LV Floor + P(U) Droop) to Rank #1');
  const capOrder = dev.rerank('industrial');
  assert.equal(capOrder[0].id, 'TOP-05', '2035 Heavy Industrial Baseload preset must promote TOP-05 (ToU Tariffs + 10->20 kV + Hybrid Shield) to Rank #1');
  dev.rerank('balanced');
  assert.equal(dev.stats().top5Leader, 'TOP-01');

  // Coincident Relief Waterfall Simulator & Adversarial 52% Non-Copper Physics Ceiling:
  // Without TOP-05 (physical HV/MV buildout), chronic >400h Enexis deficit closure is strictly bounded <= 52%!
  const noCopper = dev.simulateRelief({
    horizon: '2035',
    region: 'ALL',
    intensityPct: 100,
    levers: { 'TOP-01': true, 'TOP-02': true, 'TOP-03': true, 'TOP-04': true, 'TOP-05': false }
  });
  assert.equal(noCopper.enexisDeficitClosedPct, 52, `Without TOP-05 physical grid buildout, Enexis chronic deficit closure must cap at 52% (got ${noCopper.enexisDeficitClosedPct}%)`);
  const fullPortfolio = dev.simulateRelief({
    horizon: '2035',
    region: 'ALL',
    intensityPct: 100,
    levers: { 'TOP-01': true, 'TOP-02': true, 'TOP-03': true, 'TOP-04': true, 'TOP-05': true }
  });
  assert.ok(fullPortfolio.enexisDeficitClosedPct > 70, `Full Top-5 portfolio including TOP-05 buildout must close >70% Enexis deficit by 2035 (got ${fullPortfolio.enexisDeficitClosedPct}%)`);
  assert.ok(fullPortfolio.avoidedMacroDamageEurBn > 10, 'Full Top-5 portfolio must avoid >€10B/yr macro damage');

  // D-16: Fisher-Yates ShuffleBag visits all 28 primary-source claims without repeat in a single cycle
  const seenClaims = new Set();
  for (let i = 0; i < 28; i++) {
    const r = dev.random();
    seenClaims.add(r.claim.id);
  }
  assert.equal(seenClaims.size, 28, 'ShuffleBag must visit all 28 congestion evidence claims before any repeat (D-16)');
  assert.ok(document.getElementById('cng-hover-telemetry').textContent.includes('CNG-'), 'Live hover telemetry pill must update on claim discovery (D-36)');

  // D-11..D-15 & D-20: Global Omnibox search, Zero-Dead-End Empty State & Deterministic Escape Stack
  const omni = document.getElementById('global-quick-search');
  omni.value = 'Ecorys';
  omni.dispatchEvent(createMockEvent('input', { bubbles: true, target: omni }));
  assert.equal(document.getElementById('omnibox-popover').classList.contains('hidden'), false);
  const scBtn = document.getElementById('shortcuts-btn');
  scBtn.closest('.workspace-menu').setAttribute('open', '');
  setFocused(scBtn);
  scBtn.click();
  assert.equal(dev.filter({ verdict: 'CONCERNS', cat: 'Economic Damage', q: 'Ecorys' }), 1);
  omni.value = 'Ecorys';
  omni.dispatchEvent(createMockEvent('input', { bubbles: true, target: omni }));
  assert.equal(internals.escapePriority(), 'popover', 'Esc #1 closes omnibox popover');
  assert.equal(internals.escapePriority(), 'modal', 'Esc #2 closes shortcut modal & restores focus');
  assert.equal(document.activeElement?.id, scBtn.id);
  setFocused(omni);
  assert.equal(internals.escapePriority(), 'input', 'Esc #3 clears focused search input');
  assert.equal(internals.escapePriority(), 'filters', 'Esc #4 resets transient congestion filters');
  assert.equal(dev.stats().visibleClaims, 28);

  // Zero-dead-end empty state with 1-click Reset
  assert.equal(dev.filter({ q: 'nonexistent_congestion_claim_xyz_999' }), 0);
  const resetBtn = document.querySelector('#cng-ledger-empty [data-action="reset-active-filters"]');
  assert.ok(resetBtn, 'Empty state must render 1-click Reset All Filters button (D-20)');
  resetBtn.click();
  assert.equal(dev.stats().visibleClaims, 28);

  // D-22 & D-23: Modifier-Click Power Copy + "Copied ✓" Morph
  const cpBtn = document.querySelector('#cng-ledger-tbody [data-copy-kind="congestion"]');
  cpBtn.dispatchEvent(createMockEvent('click', { bubbles: true, target: cpBtn }));
  assert.ok(getClipboard().includes('CNG-01'), 'Click copies concise citation');
  assert.ok(cpBtn.innerHTML.includes('Copied'), 'Copy button morphs to "Copied ✓" (D-22)');
  cpBtn.dispatchEvent(createMockEvent('click', { shiftKey: true, bubbles: true, target: cpBtn }));
  assert.ok(getClipboard().startsWith('| `CNG-01`'), 'Shift+Click copies Markdown table row (D-23)');
  cpBtn.dispatchEvent(createMockEvent('click', { altKey: true, bubbles: true, target: cpBtn }));
  assert.equal(JSON.parse(getClipboard()).id, 'CNG-01', 'Alt+Click copies structured JSON record (D-23)');

  // D-24..D-27: 6-Format Export Studio + Scenario Import + 3-Mode Localization ('nl' | 'en' | 'en-nl')
  for (const fmt of ['json', 'csv', 'md', 'css', 'svg', 'html']) {
    const out = dev.export(fmt, 'all');
    assert.ok(out.content.length > 80, `Congestion export format "${fmt}" must generate non-empty content`);
  }
  assert.equal(internals.importScenarioText('congestion_scenario.json', JSON.stringify({
    studio_theme: 'nordic-slate',
    lang_mode: 'nl',
    sim_state: { horizon: '2030', intensityPct: 110 }
  })), true);
  assert.equal(dev.stats().theme, 'nordic-slate');
  assert.equal(dev.stats().langMode, 'nl');
  assert.equal(dev.stats().isDirty, true);
  assert.ok(getReplacedUrl().includes('lang=nl'));

  // In index.html, shortcut 'c' opens the standalone Costs & top-5 page ('0' is no longer bound)
  const atlasEnv = createHeadlessDomHarness(fs.readFileSync(DEMO_HTML_PATH, 'utf8'), { reducedMotion: true });
  atlasEnv.document.dispatchEvent(atlasEnv.createMockEvent('keydown', { key: 'c', bubbles: true, target: atlasEnv.document.body }));
  assert.equal(atlasEnv.window.EnexisDev.stats().lastPageLink, 'pages/grid_congestion_nl.html', 'Shortcut "c" must open the Costs & top-5 page');
  assert.ok(atlasEnv.document.getElementById('cng-mcda-status').textContent.includes('TOP-01'), 'Tab 10 inside index.html must hydrate live MCDA #1 leader');
  assert.ok(atlasEnv.document.getElementById('cng-top5-cards-grid').innerHTML.includes('Rank #1'), 'Tab 10 inside index.html must hydrate live Top-5 MCDA cards');

  // Diagnostic switch, Fault Recovery & Zero Leaked Timers (D-37, D-44, D-45)
  dev.diag();
  assert.equal(document.documentElement.getAttribute('data-diagnostic'), 'luminance');
  internals.recordFault('congestion-test', new Error('Simulated congestion UI fault'));
  assert.equal(document.getElementById('error-boundary-banner').classList.contains('hidden'), false);
  internals.recoverFault();
  assert.equal(document.getElementById('error-boundary-banner').classList.contains('hidden'), true);
  internals.TimerRegistry.teardownAll();
  assert.equal(internals.TimerRegistry.activeCount(), 0, 'TimerRegistry teardown must leave 0 leaked timers (D-44)');
});

// ============================================================================
// 14. FRAMER-MOTION@14.6.0 LOCAL BUNDLE, THREE-LAYER DESIGN TOKENS & UI PRO MAX
// ============================================================================
test('Framer Motion (framer-motion@14.6.0) offline UMD bundle, Three-Layer W3C Design Tokens & 5-Page Motion Binding', () => {
  // 1. Verify assets/vendor/framer-motion.js CSP, portability & LF hygiene
  assert.ok(fs.existsSync(FRAMER_MOTION_BUNDLE_PATH), 'assets/vendor/framer-motion.js must exist');
  const fmRaw = fs.readFileSync(FRAMER_MOTION_BUNDLE_PATH, 'utf8');
  assert.ok(fmRaw.length > 50000, 'framer-motion.js bundle must contain full framer-motion/dom engine');
  assert.equal(fmRaw.includes('\r\n'), false, 'framer-motion.js must use LF line endings');
  assert.equal(/\beval\s*\(/.test(fmRaw), false, 'framer-motion.js must have zero eval() calls');
  assert.equal(/\bnew\s+Function\s*\(/.test(fmRaw), false, 'framer-motion.js must have zero new Function() calls');
  assert.equal(/https?:\/\//i.test(fmRaw), false, 'framer-motion.js must contain zero external URLs');

  // 2. Verify assets/design-tokens.json Three-Layer W3C DTCG token manifest
  assert.ok(fs.existsSync(DESIGN_TOKENS_PATH), 'assets/design-tokens.json must exist');
  const tokens = JSON.parse(fs.readFileSync(DESIGN_TOKENS_PATH, 'utf8'));
  assert.ok(tokens.primitive && tokens.semantic && tokens.component && tokens.motion, 'design-tokens.json must define primitive, semantic, component, and motion layers');
  assert.ok(tokens.meta.motionEngine.includes('framer-motion@14.6.0'));
  assert.equal(tokens.motion.springDefault.stiffness, 290);
  assert.equal(tokens.motion.springDefault.damping, 24);
  assert.equal(tokens.motion.exitFast.duration, 0.15);

  // 3. Execute window.Motion primitives directly in VM
  const fmSandbox = {
    window: {},
    document: { querySelectorAll: () => [] },
    performance: { now: () => Date.now() },
    setTimeout,
    clearTimeout,
    queueMicrotask,
    requestAnimationFrame: (cb) => setTimeout(() => cb(Date.now()), 0),
    cancelAnimationFrame: (id) => clearTimeout(id)
  };
  fmSandbox.window = fmSandbox;
  vm.runInNewContext(fmRaw, fmSandbox, { filename: 'framer-motion.js' });
  const FM = fmSandbox.Motion;
  assert.ok(FM, 'window.Motion must be exposed');
  assert.equal(FM.version, '14.6.0');
  assert.equal(FM.engine, 'framer-motion/dom');
  for (const fnName of ['animate', 'animateMini', 'stagger', 'inView', 'scroll', 'spring', 'inertia', 'transform', 'clamp', 'mix', 'hover', 'press', 'motionValue', 'cubicBezier']) {
    assert.equal(typeof FM[fnName], 'function', `window.Motion.${fnName} must be a function`);
  }
  assert.equal(FM.clamp(0, 100, 145), 100);
  assert.equal(FM.transform(50, [0, 100], [0, 1]), 0.5);
  const stFn = FM.stagger(0.035, { startDelay: 0.1 });
  assert.ok(Math.abs(stFn(2, 5) - 0.17) < 1e-6, 'FM.stagger must compute exact per-index delay');

  // 4. Boot all 5 interactive HTML pages with window.Motion preloaded and verify Framer Motion binding + UI Pro Max surfaces
  const pageSpecs = [
    { path: DEMO_HTML_PATH, api: 'EnexisDev', label: 'index.html', scriptSrc: 'assets/vendor/framer-motion.js' },
    { path: START_HTML_PATH, api: 'StartPortalDev', label: 'pages/start.html', scriptSrc: '../assets/vendor/framer-motion.js' },
    { path: CONGESTION_HTML_PATH, api: 'CongestionPortalDev', label: 'pages/grid_congestion_nl.html', scriptSrc: '../assets/vendor/framer-motion.js' },
    { path: SCALE_DASHBOARD_HTML_PATH, api: 'ScaleDashboardDev', label: 'pages/congestion_scale_dashboard.html', scriptSrc: '../assets/vendor/framer-motion.js' },
    { path: POWERUP_HTML_PATH, api: 'PowerUpDev', label: 'pages/powerup_drenthe.html', scriptSrc: '../assets/vendor/framer-motion.js' },
    { path: WINNING_IDEAS_HTML_PATH, api: 'IdeasDev', label: 'pages/hackathon_winning_ideas.html', scriptSrc: '../assets/vendor/framer-motion.js' },
    { path: MARKET_HTML_PATH, api: 'MarketPortalDev', label: 'pages/energy_market_nl.html', scriptSrc: '../assets/vendor/framer-motion.js' },
    { path: GRID_3D_HTML_PATH, api: 'Congestion3DDev', label: 'pages/grid_congestion_3d.html', scriptSrc: '../assets/vendor/framer-motion.js' }
  ];

  for (const spec of pageSpecs) {
    const html = fs.readFileSync(spec.path, 'utf8');
    assert.ok(html.includes(`<script src="${spec.scriptSrc}"></script>`), `${spec.label} must load local ${spec.scriptSrc}`);
    const env = createHeadlessDomHarness(html, { reducedMotion: true, preloadFramerMotion: true });
    const dev = env.window[spec.api];
    assert.ok(dev, `${spec.label} must expose window.${spec.api}`);
    const st = dev.stats();
    assert.equal(st.isFramerMotion, true, `${spec.label} must bind window.Motion (isFramerMotion === true)`);
    assert.ok(String(st.motionEngine).startsWith('framer-motion'), `${spec.label} must report framer-motion engine (got ${st.motionEngine})`);

    if (spec.api === 'StartPortalDev') {
      assert.ok(html.includes('text-wrap: balance'), 'start.html must enforce ui-ux-pro-max heading-line-balance');
      assert.ok(html.includes('.story-3d-strip > [data-i18n="storyStripKicker"]'), 'start.html must span storyStripKicker full width above 5 chapter pills');
      assert.ok(html.includes('.modules-bento:not(.is-filtered) > #card-mod1'), 'start.html must render 4-column Bento grid with zero orphan cards');
      assert.ok(html.includes('grid-template-columns: repeat(5, minmax(0, 1fr))'), 'start.html must align 5 monograph doc-cards on 1 desktop row');
      dev.filterModules({ cat: 'GIS' });
      assert.equal(env.document.getElementById('modules-bento-grid').classList.contains('is-filtered'), true);
      dev.filterModules({ cat: 'ALL', q: '' });
      assert.equal(env.document.getElementById('modules-bento-grid').classList.contains('is-filtered'), false);
    }

    if (spec.api === 'Congestion3DDev') {
      assert.ok(env.document.getElementById('kpi-load-bar'), 'grid_congestion_3d.html must render #kpi-load-bar N-1 load meter');
      assert.ok(env.document.getElementById('cinema-btn-lbl'), 'grid_congestion_3d.html must preserve SVG icon + #cinema-btn-lbl inside #btn-cinema-mode');
      dev.cinema(true);
      assert.ok(env.document.getElementById('cinema-btn-lbl').textContent.includes('Cinema'));
      dev.cinema(false);
    }

    if (spec.api === 'CongestionPortalDev') {
      const jumpStrip = env.document.querySelector('[data-flip-group="cng-sec-jumps"]');
      assert.ok(jumpStrip, 'grid_congestion_nl.html must render 8-section jump strip with FLIP glider group');
      const jumpBtns = env.document.querySelectorAll('[data-action="jump-cng-sec"]');
      assert.equal(jumpBtns.length, 8, 'grid_congestion_nl.html must render all 8 section jump buttons');
      assert.equal(env.document.querySelectorAll('.kpi-stat-card').length, 4, 'Hero KPI strip must render all 4 semantic .kpi-stat-card tiles');
      assert.ok(env.document.querySelector('#cng-intl-grid .pro-con-grid'), 'International benchmarks must render 2-column .pro-con-grid cards');
      assert.ok(env.document.querySelector('#cng-top5-cards-grid .score-meter-track'), 'Top-5 MCDA cards must render animated .score-meter-track bars');
    }

    if (spec.api === 'ScaleDashboardDev') {
      assert.equal(st.heroDotLabel, '€25.0B', 'Default 2026 EUR_B DotNumber hero must read €25.0B');
      assert.equal(st.historyYears, 17, 'Streamgraph must span 17 annual milestones (2019–2035)');
      assert.equal(st.quadrants, 4, 'Gauge must render 4 PC6 scarcity quadrants');
      assert.equal(st.capsules, 5, 'Capsules card must render all 5 Top-5 solutions');
      assert.equal(env.document.querySelectorAll('#bento-gauge-svg line').length, 56, 'Scarcity gauge must render 56 radial ticks');
      assert.equal(env.document.querySelectorAll('#bento-backlog-bars rect').length, 36, 'Backlog cliff card must render 36 vertical barcode ticks');

      dev.setUnit('EUR_HH');
      assert.equal(dev.stats().heroDotLabel, '€2,976', 'EUR_HH lens must divide €25.0B across 8.40M NL households (€2,976/HH)');
      dev.setUnit('PHYS');
      assert.equal(dev.stats().heroDotLabel, '76.0GW', 'PHYS lens must display 76.0GW gross 2026 national queue');
      dev.setScenario('mitigated');
      assert.equal(env.document.getElementById('bento-gauge-pct').textContent, '35.5%', 'Mitigated scenario must update scarcity gauge lock to 35.5%');
      dev.setHorizon('2035');
      assert.equal(dev.stats().horizon, '2035');
      dev.lang('nl');
      assert.equal(dev.stats().lang, 'nl');
      dev.toggleDark();
      assert.equal(dev.stats().theme, 'midnight-oled');
      const csvExp = dev.export('csv', 'all');
      assert.ok(csvExp.content.includes('industry_44pct') && csvExp.content.includes('2035'), 'CSV export must serialize 2019–2035 channels');
    }

    if (spec.api === 'PowerUpDev') {
      assert.equal(st.tracksCount, 5, 'PowerUp Drenthe must expose all 5 official Challenge Tracks');
      assert.equal(st.stationsCount, 43, 'DON-regio cartography must include all 43 Drenthe + Overijssel HS/MS stations');
      assert.equal(st.workPackagesCount, 10, 'Track 5 Beslismodel must include all 10 DON-regio work packages');
      assert.equal(st.selectedTrack, 'TRK-05', 'Default selected track must be TRK-05');

      dev.selectTrack('TRK-03');
      assert.equal(dev.stats().selectedTrack, 'TRK-03');
      assert.ok(env.document.getElementById('pu-track-inspector').textContent.includes('unconfirmed'));

      dev.setMapScope('ALL_43');
      assert.equal(dev.stats().mapScope, 'ALL_43');
      dev.selectStation('EME');
      assert.equal(dev.stats().selectedStation, 'EME');

      dev.setPreset('housing_care');
      assert.equal(dev.stats().preset, 'housing_care');
      assert.ok(dev.stats().topWorkPackage.startsWith('DON-'));

      dev.answerQuiz(1);
      assert.equal(dev.stats().quizScore, 1, 'Answering PQ-01 option 1 (TenneT, Enexis & N.V. RENDO) must increment quiz score');

      for (const fmt of ['json', 'csv', 'md', 'css', 'svg', 'html']) {
        const expOut = dev.export(fmt, 'all');
        assert.ok(expOut.content.length > 80, `PowerUp export "${fmt}" must generate non-empty content`);
      }
      dev.lang('nl');
      assert.equal(dev.stats().lang, 'nl');
      dev.theme('midnight-oled');
      assert.equal(dev.stats().theme, 'midnight-oled');
    }

    if (spec.api === 'IdeasDev') {
      assert.equal(st.ideasCount, 10, 'Winning Ideas Lab must expose all 10 flagship concepts (WIN-01..WIN-10)');
      assert.equal(st.presetsCount, 6, 'Winning Ideas Lab must expose 6 prize/strategy presets');
      assert.equal(st.checklistTotal, 8, 'Ideas Lab must expose 8 preparation checklist items');
      assert.equal(st.checkedCount, 0, 'Preparation must not be pre-approved for the user');
      const panelPick = env.document.getElementById('ideas-kpi-top-pick').textContent;

      dev.setPreset('blue_ocean');
      assert.equal(dev.stats().preset, 'blue_ocean');
      const comparison = JSON.parse(dev.export('json', 'all').content);
      assert.equal(comparison.ranked_ideas[0].id, dev.stats().topIdea);
      assert.ok(comparison.ranked_ideas.every((idea, i, arr) => i === 0 || arr[i - 1].winScore >= idea.winScore), 'Preference sorting must reflect current weights');
      assert.equal(env.document.getElementById('ideas-kpi-top-pick').textContent, panelPick, 'Preference controls must not change the panel recommendation');
      assert.ok(comparison.ranked_ideas.every(i => i.review.ballots.length === 3 && i.metrics.bc_ratio === null));
      assert.ok(comparison.review_meta.confidence_scale.includes('not winning probability'));

      dev.filterTrack('TRK-05');
      assert.equal(dev.stats().visibleCount, 2, 'Each Challenge Track must have 2 dedicated winning ideas');
      dev.filterTrack('ALL');
      assert.equal(dev.stats().visibleCount, 10);

      dev.selectIdea('WIN-01');
      assert.equal(dev.stats().selectedIdea, 'WIN-01');
      for (const tabId of ['sprint', 'video', 'qa', 'arch']) {
        dev.setTab(tabId);
        assert.equal(dev.stats().blueprintTab, tabId);
        assert.ok(env.document.getElementById('ideas-blueprint-inspector').innerHTML.length > 200);
      }

      const beforeChk = dev.stats().checkedCount;
      dev.toggleCheck('CHK-02');
      assert.equal(dev.stats().checkedCount, beforeChk + 1);

      for (const fmt of ['json', 'csv', 'md', 'css', 'svg', 'html']) {
        const expOut = dev.export(fmt, 'all');
        assert.ok(expOut.content.length > 80, `IdeasDev export "${fmt}" must generate non-empty content`);
      }
      dev.lang('nl');
      assert.equal(dev.stats().lang, 'nl');
      dev.theme('midnight-oled');
      assert.equal(dev.stats().theme, 'midnight-oled');
    }

    dev._internals.TimerRegistry.teardownAll();
    assert.equal(dev._internals.TimerRegistry.activeCount(), 0, `${spec.label} must leave 0 active timers after teardown`);
  }

  // 5. Verify live Framer Motion spring choreography when reducedMotion === false on start.html & grid_congestion_3d.html
  for (const liveSpec of [
    { path: START_HTML_PATH, api: 'StartPortalDev', label: 'start.html (live motion)' },
    { path: GRID_3D_HTML_PATH, api: 'Congestion3DDev', label: 'grid_congestion_3d.html (live motion)' },
    { path: SCALE_DASHBOARD_HTML_PATH, api: 'ScaleDashboardDev', label: 'congestion_scale_dashboard.html (live motion)' },
    { path: POWERUP_HTML_PATH, api: 'PowerUpDev', label: 'powerup_drenthe.html (live motion)' },
    { path: WINNING_IDEAS_HTML_PATH, api: 'IdeasDev', label: 'hackathon_winning_ideas.html (live motion)' }
  ]) {
    const html = fs.readFileSync(liveSpec.path, 'utf8');
    const env = createHeadlessDomHarness(html, { reducedMotion: false, preloadFramerMotion: true });
    const dev = env.window[liveSpec.api];
    const internals = dev._internals;
    assert.equal(internals.canAnimate(), true);
    assert.equal(internals.M.isFramerMotion, true);
    assert.equal(internals.M.engine, 'framer-motion/dom');
    assert.equal(typeof internals.M.motionValue, 'function');
    const mv = internals.M.motionValue(12.5);
    assert.equal(mv.get(), 12.5);
    mv.set(42);
    assert.equal(mv.get(), 42);

    if (liveSpec.api === 'StartPortalDev') {
      dev.selectProvince('Groningen');
      dev.sortOperators('afname');
      assert.equal(dev.stats().selectedProvince, 'Groningen');
    } else if (liveSpec.api === 'Congestion3DDev') {
      dev.chapter('ch5');
      dev.selectZone('housing_queue');
      assert.equal(dev.stats().queueUnlocked, true);
    } else if (liveSpec.api === 'PowerUpDev') {
      dev.selectTrack('TRK-01');
      dev.setPreset('exec_first');
      assert.equal(dev.stats().selectedTrack, 'TRK-01');
      assert.equal(dev.stats().preset, 'exec_first');
    } else if (liveSpec.api === 'IdeasDev') {
      dev.selectIdea('WIN-01');
      dev.setPreset('student_prize');
      assert.equal(dev.stats().selectedIdea, 'WIN-01');
      assert.equal(dev.stats().preset, 'student_prize');
    } else {
      dev.setHorizon('ALL');
      dev.setScenario('mitigated');
      assert.equal(dev.stats().horizon, 'ALL');
      assert.equal(dev.stats().scenario, 'mitigated');
    }

    internals.M.stopAll();
    internals.TimerRegistry.teardownAll();
    assert.equal(internals.TimerRegistry.activeCount(), 0, `${liveSpec.label} must cleanly cancel all timers & springs on teardown`);
  }
});

test('Scale Bento anti-height-drift CSS, live SVG graph animations & 6-page cross-origin/file:// theme persistence', async () => {
  // 1. Verify fixed card heights + absolute SVG containment prevent infinite ResizeObserver vertical growth
  const scaleHtml = fs.readFileSync(SCALE_DASHBOARD_HTML_PATH, 'utf8');
  const scaleCss = extractStyleBlocks(scaleHtml).join('\n');
  assert.ok(scaleCss.includes('.bento-h1 { height: 392px; }'), 'Row 1 Bento cards must enforce fixed height');
  assert.ok(scaleCss.includes('.bento-h2 { height: 192px; }'), 'Row 2 KPI Bento cards must enforce fixed height');
  assert.ok(scaleCss.includes('.bento-h3 { height: 356px; }'), 'Row 3 Bento cards must enforce fixed height');
  assert.ok(/\.bento-in\s*\{[^}]*position:\s*absolute;[^}]*inset:\s*0;[^}]*overflow:\s*hidden;/s.test(scaleCss), '.bento-in must lock inside .bento-card via position:absolute; inset:0; overflow:hidden');
  assert.ok(/\.bento-plot-stage\s*>\s*svg\s*\{[^}]*position:\s*absolute;[^}]*inset:\s*0;/s.test(scaleCss), '.bento-plot-stage > svg must use position:absolute; inset:0 so SVG never stretches flex height');
  assert.equal(scaleHtml.includes('style="display:block;overflow:visible;"'), false, 'Plot SVGs must not use overflow:visible inline styles');

  // 2. Verify live 60-FPS graph animations across ALL Bento charts when reducedMotion === false
  const liveScale = createHeadlessDomHarness(scaleHtml, { reducedMotion: false, preloadFramerMotion: true });
  const sDev = liveScale.window.ScaleDashboardDev;
  const sInt = sDev._internals;
  assert.equal(sInt.canAnimate(), true);
  assert.ok(sInt.activeGraphTweens.size >= 6, `Expected >=6 simultaneous Bento graph tweens on boot, got ${sInt.activeGraphTweens.size}`);

  const streamPaths0 = liveScale.document.querySelectorAll('#bento-stream-svg path');
  assert.equal(streamPaths0.length, 3, 'Streamgraph must mount 3 channel <path> elements immediately');
  const dInitial = streamPaths0[0].getAttribute('d') || '';
  assert.ok(dInitial.startsWith('M'), 'Streamgraph path must have valid initial center-spine geometry at t=0');

  const wavePaths0 = liveScale.document.querySelectorAll('#bento-waves-svg path');
  assert.ok(wavePaths0.length >= 8, 'Seasonal waves must mount mirrored Afname/Opwek strokes & gradient washes');

  const sparkStrokes = liveScale.document.querySelectorAll('#bento-region-rows svg path');
  assert.ok(
    Array.from(sparkStrokes).some(p => p.getAttribute('stroke-dashoffset') !== null),
    'Regional sparklines must animate path drawing via stroke-dashoffset'
  );

  // Advance clock + animation frames and verify tween progression
  await new Promise(resolve => setTimeout(resolve, 35));
  const dMid = liveScale.document.querySelectorAll('#bento-stream-svg path')[0].getAttribute('d') || '';
  assert.notEqual(dMid, dInitial, 'Streamgraph SVG path geometry must actively interpolate across animation frames');

  // Trigger scenario & unit switch and verify fresh graph tweens launch cleanly
  sDev.setScenario('mitigated');
  sDev.setUnit('PHYS');
  assert.ok(sInt.activeGraphTweens.size >= 6, 'Interactive control switches must re-trigger smooth Bento graph tweens');

  sInt.M.stopAll();
  sInt.TimerRegistry.teardownAll();
  assert.equal(sInt.activeGraphTweens.size, 0, 'Teardown must cancel 100% of active Bento graph tweens');
  assert.equal(sInt.TimerRegistry.activeCount(), 0);

  // 3. Verify cross-page theme & language persistence across ALL 6 pages (even with partitioned localStorage on file://)
  const allSuitePages = [
    { path: DEMO_HTML_PATH, label: 'index.html', getTheme: w => w.EnexisDev.stats().theme, getLang: w => w.EnexisDev.stats().langMode },
    { path: START_HTML_PATH, label: 'pages/start.html', getTheme: w => w.StartPortalDev.stats().theme, getLang: w => w.StartPortalDev.stats().langMode },
    { path: SCALE_DASHBOARD_HTML_PATH, label: 'pages/congestion_scale_dashboard.html', getTheme: w => w.ScaleDashboardDev.stats().theme, getLang: w => w.ScaleDashboardDev.stats().lang },
    { path: CONGESTION_HTML_PATH, label: 'pages/grid_congestion_nl.html', getTheme: w => w.CongestionPortalDev.stats().theme, getLang: w => w.CongestionPortalDev.stats().langMode },
    { path: MARKET_HTML_PATH, label: 'pages/energy_market_nl.html', getTheme: w => w.MarketPortalDev.stats().theme, getLang: w => w.MarketPortalDev.stats().langMode },
    { path: GRID_3D_HTML_PATH, label: 'pages/grid_congestion_3d.html', getTheme: w => w.Congestion3DDev.stats().theme, getLang: w => w.Congestion3DDev.stats().langMode },
    { path: POWERUP_HTML_PATH, label: 'pages/powerup_drenthe.html', getTheme: w => w.PowerUpDev.stats().theme, getLang: w => w.PowerUpDev.stats().lang },
    { path: WINNING_IDEAS_HTML_PATH, label: 'pages/hackathon_winning_ideas.html', getTheme: w => w.IdeasDev.stats().theme, getLang: w => w.IdeasDev.stats().lang }
  ];

  for (const p of allSuitePages) {
    const raw = fs.readFileSync(p.path, 'utf8');
    assert.equal(raw.includes('enexis_theme_rev'), false, `${p.label} must not contain destructive legacy enexis_theme_rev wipe`);
    assert.ok(raw.includes('window.__enexisReadPrefs'), `${p.label} must include shared <head> __enexisReadPrefs bootstrap`);
  }

  // User selects Carbon Contrast ('midnight-oled') + Dutch ('nl') on pages/start.html
  const startEnv = createHeadlessDomHarness(fs.readFileSync(START_HTML_PATH, 'utf8'), { reducedMotion: true });
  startEnv.window.StartPortalDev.theme('midnight-oled');
  startEnv.window.StartPortalDev.lang('nl');

  const persistedWindowName = startEnv.window.name;
  assert.ok(persistedWindowName.includes('"midnight-oled"') && persistedWindowName.includes('"nl"'), 'window.name must persist chosen theme & language across file:// pages');

  const atlasAnchor = startEnv.document.getElementById('start-cta-atlas');
  assert.ok(atlasAnchor.getAttribute('href').includes('theme=midnight-oled'), 'Internal <a href> links must carry ?theme=midnight-oled');
  assert.ok(atlasAnchor.getAttribute('href').includes('lang=nl'), 'Internal <a href> links must carry &lang=nl');

  const solverAnchor = startEnv.document.getElementById('start-cta-solver');
  assert.ok(
    solverAnchor.getAttribute('href').includes('tab=tab-network') && solverAnchor.getAttribute('href').includes('theme=midnight-oled'),
    'Link decoration must preserve existing query params (?tab=tab-network)'
  );
  startEnv.window.StartPortalDev._internals.TimerRegistry.teardownAll();

  // Navigate across ALL 6 pages with isolated/empty localStorage (simulating file:// origin partitioning!)
  for (const target of allSuitePages) {
    const html = fs.readFileSync(target.path, 'utf8');
    const navEnv = createHeadlessDomHarness(html, {
      reducedMotion: true,
      initialWindowName: persistedWindowName,
      initialSearch: ''
    });
    assert.equal(
      navEnv.document.documentElement.getAttribute('data-studio-theme'),
      'midnight-oled',
      `${target.label} <head>/boot must preserve midnight-oled via window.name without bright flash`
    );
    assert.equal(
      navEnv.document.documentElement.getAttribute('data-studio-mode'),
      'dark',
      `${target.label} must stay in dark mode across page navigation`
    );
    assert.equal(target.getTheme(navEnv.window), 'midnight-oled', `${target.label} runtime must hydrate midnight-oled`);
    assert.equal(target.getLang(navEnv.window), 'nl', `${target.label} runtime must hydrate nl language mode`);
    navEnv.window.AppDev._internals.TimerRegistry.teardownAll();
  }
});





