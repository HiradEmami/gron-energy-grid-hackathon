/**
 * Deterministic Local Bundler for `framer-motion` (`framer-motion/dom` -> `assets/vendor/framer-motion.js`).
 *
 * Compiles the official MIT-licensed `framer-motion` vanilla DOM & physics engine into a
 * 100% offline-capable, strict-CSP-safe (`0` eval, `0` new Function, `0` external URLs)
 * classic browser script exposing `window.Motion`.
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as esbuild from 'esbuild';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.resolve(__dirname, '..');

const fmPkgPath = path.join(ROOT_DIR, 'node_modules', 'framer-motion', 'package.json');
const fmPkg = JSON.parse(fs.readFileSync(fmPkgPath, 'utf8'));
const fmVersion = fmPkg.version;

const entrySource = `
import {
  animate,
  animateMini,
  stagger,
  inView,
  scroll,
  spring,
  inertia,
  transform,
  clamp,
  mix,
  delay,
  hover,
  press,
  frame,
  cancelFrame,
  motionValue,
  easeIn,
  easeOut,
  easeInOut,
  circOut,
  backOut,
  anticipate,
  cubicBezier,
  MotionGlobalConfig
} from 'framer-motion/dom';

const MotionBundle = Object.freeze({
  version: ${JSON.stringify(fmVersion)},
  engine: 'framer-motion/dom',
  animate,
  animateMini,
  stagger,
  inView,
  scroll,
  spring,
  inertia,
  transform,
  clamp,
  mix,
  delay,
  hover,
  press,
  frame,
  cancelFrame,
  motionValue,
  easeIn,
  easeOut,
  easeInOut,
  circOut,
  backOut,
  anticipate,
  cubicBezier,
  MotionGlobalConfig
});

if (typeof window !== 'undefined') {
  window.Motion = MotionBundle;
}
if (typeof globalThis !== 'undefined' && !globalThis.Motion) {
  globalThis.Motion = MotionBundle;
}
`;

const outDir = path.join(ROOT_DIR, 'assets', 'vendor');
fs.mkdirSync(outDir, { recursive: true });
const outFile = path.join(outDir, 'framer-motion.js');

const banner = [
  '/*!',
  ` * framer-motion v${fmVersion} (framer-motion/dom standalone bundle)`,
  ' * License: MIT (Copyright (c) 2018 Framer B.V.)',
  ' * Bundled locally for 100% offline & strict-CSP execution (window.Motion).',
  ' */'
].join('\n');

const result = await esbuild.build({
  stdin: {
    contents: entrySource,
    resolveDir: ROOT_DIR,
    sourcefile: 'framer-motion-dom-entry.mjs',
    loader: 'js'
  },
  bundle: true,
  minify: true,
  format: 'iife',
  target: ['es2020'],
  platform: 'browser',
  legalComments: 'none',
  banner: { js: banner },
  write: false
});

let code = result.outputFiles[0].text.replace(/\r\n/g, '\n').replace(/\r/g, '\n');
if (!code.endsWith('\n')) code += '\n';

if (/\beval\s*\(/.test(code) || /\bnew\s+Function\s*\(/.test(code)) {
  throw new Error('CSP violation: bundled framer-motion.js contains eval() or new Function()');
}

fs.writeFileSync(outFile, code, 'utf8');
console.log(`[OK] Bundled framer-motion@${fmVersion} -> assets/vendor/framer-motion.js (${Buffer.byteLength(code, 'utf8')} bytes)`);
