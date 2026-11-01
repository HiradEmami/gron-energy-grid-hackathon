/* Assembles the GitHub Pages site: exactly the files the local servers make public (see scripts/dev_server.mjs),
   minus tests and code, then checks that every relative link and asset in the copied pages resolves inside the site.
   Usage: node scripts/build_pages_site.mjs [outDir]   (default: _site) */
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { ALLOWED_PUBLIC_DIRS, FORBIDDEN_EXACT } from './dev_server.mjs';

const ROOT = path.resolve(fileURLToPath(new URL('..', import.meta.url)));
const OUT = path.resolve(ROOT, process.argv[2] || '_site');
// Served locally, but not pages: the lockfile, and the template the build renders hackathon-idea-prep.html from.
const SKIP_FILES = new Set(['package-lock.json', 'hackathon-idea-prep/template.html', 'AGENTS.md']);
// Internal QA screenshots: useful in the repository, of no use to a reader of the site.
const SKIP_DIRS = ['docs/ui-review/', 'docs/fact-check/rendered/', 'hackathon-idea-prep/qa/'];
const SKIP_SEGMENTS = new Set(['tests', 'node_modules', '__pycache__']);

function isPublic(rel) {
  const parts = rel.split('/');
  if (parts.some(part => part.startsWith('.') || SKIP_SEGMENTS.has(part))) return false;
  if (/\.(py|mjs)$/.test(rel) || SKIP_FILES.has(rel) || SKIP_DIRS.some(dir => rel.startsWith(dir))) return false;
  if (parts.length === 1) return !FORBIDDEN_EXACT.has(`/${rel}`);
  return ALLOWED_PUBLIC_DIRS.has(parts[0]);
}

function* walk(dir, rel = '') {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const childRel = rel ? `${rel}/${entry.name}` : entry.name;
    if (entry.isDirectory()) {
      if (!rel && !ALLOWED_PUBLIC_DIRS.has(entry.name)) continue;
      yield* walk(path.join(dir, entry.name), childRel);
    } else if (entry.isFile() && isPublic(childRel)) {
      yield childRel;
    }
  }
}

// CI publishes a fresh checkout, so git-ignored local copies never reach the site; leave them out here too.
function gitIgnored(paths) {
  const run = spawnSync('git', ['check-ignore', '--stdin'], { cwd: ROOT, input: paths.join('\n'), encoding: 'utf8' });
  return run.status === 0 || run.status === 1 ? new Set(run.stdout.split(/\r?\n/).filter(Boolean)) : new Set();
}

fs.rmSync(OUT, { recursive: true, force: true });
let bytes = 0;
const candidates = [...walk(ROOT)];
const ignored = gitIgnored(candidates);
const files = candidates.filter(rel => !ignored.has(rel));
for (const rel of files) {
  const target = path.join(OUT, rel);
  fs.mkdirSync(path.dirname(target), { recursive: true });
  fs.copyFileSync(path.join(ROOT, rel), target);
  bytes += fs.statSync(target).size;
}
for (const entry of ['index.html', 'hackathon-idea-prep.html', 'hackathon-solution-draft/index.html']) {
  if (!files.includes(entry)) throw new Error(`The site is missing ${entry}`);
}

// Every relative href/src in a published page must land on a published file; root-absolute paths
// would break under the project-site prefix (https://<owner>.github.io/<repo>/).
const broken = [];
let checked = 0;
for (const rel of files.filter(f => f.endsWith('.html'))) {
  const html = fs.readFileSync(path.join(OUT, rel), 'utf8');
  for (const [, value] of html.matchAll(/\b(?:href|src)="([^"]*)"/g)) {
    if (!value || /^(#|[a-z][a-z0-9+.-]*:|\/\/)/i.test(value) || /[\s'"+$<>{}()\\]/.test(value)) continue;
    checked++;
    if (value.startsWith('/')) { broken.push(`${rel}: root-absolute ${value}`); continue; }
    const clean = decodeURIComponent(value.split(/[?#]/)[0]);
    if (!clean) continue;
    let target = path.join(OUT, path.dirname(rel), clean);
    if (fs.existsSync(target) && fs.statSync(target).isDirectory()) target = path.join(target, 'index.html');
    if (!fs.existsSync(target)) broken.push(`${rel}: ${value}`);
  }
}

console.log(`Pages site: ${files.length} files, ${(bytes / 1048576).toFixed(1)} MB in ${path.relative(ROOT, OUT) || OUT}; ${checked} relative links checked.`);
if (broken.length) {
  console.error(`${broken.length} link(s) do not resolve inside the site:\n  ${[...new Set(broken)].join('\n  ')}`);
  process.exit(1);
}
