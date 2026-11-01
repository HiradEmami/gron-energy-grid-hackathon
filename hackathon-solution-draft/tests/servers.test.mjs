import test from 'node:test';
import assert from 'node:assert/strict';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { createAppServer } from '../../scripts/dev_server.mjs';

// Both local servers must serve the solution drafts and keep their code withheld.
// path.resolve drops the trailing separator, which the server's traversal guard expects.
const ROOT = path.resolve(fileURLToPath(new URL('../../', import.meta.url)));
const BASE = '/hackathon-solution-draft';
const IDEAS = ['buurtsynergie', 'don-kompas', 'maatregelpaspoort'];
const SERVED = [
  ['/index.html', 'text/html'],
  ['/strings.js', 'javascript'],
  ['/shared/base.css', 'text/css'],
  ['/shared/deck.css', 'text/css'],
  ['/shared/chart.js', 'javascript'],
  ['/shared/deck.js', 'javascript'],
  ['/shared/i18n.js', 'javascript'],
  ['/shared/icon.svg', 'image/svg+xml'],
  ...IDEAS.flatMap(idea => [
    [`/${idea}/index.html`, 'text/html'],
    [`/${idea}/presentation.html`, 'text/html'],
    [`/${idea}/model.js`, 'javascript'],
    [`/${idea}/app.js`, 'javascript'],
    [`/${idea}/presentation.js`, 'javascript'],
    [`/${idea}/data.js`, 'javascript'],
    [`/${idea}/strings.js`, 'javascript'],
    [`/${idea}/delight.js`, 'javascript'],
    [`/${idea}/delight.css`, 'text/css'],
    [`/${idea}/sim-delight.js`, 'javascript'],
    [`/${idea}/sim-delight.css`, 'text/css'],
    [`/${idea}/sim-delight-2.js`, 'javascript'],
    [`/${idea}/sim-delight-2.css`, 'text/css'],
  ]),
  ['/don-kompas/share.js', 'javascript'],
];
const WITHHELD = ['/build_data.py', '/tests/i18n.test.mjs', ...IDEAS.map(idea => `/${idea}/tests/model.test.mjs`), '/buurtsynergie/tests/delight.test.mjs'];

async function verify(port, label) {
  const base = `http://127.0.0.1:${port}${BASE}`;
  for (const [path, type] of SERVED) {
    const res = await fetch(base + path);
    assert.equal(res.status, 200, `${label} serves ${path}`);
    assert.ok((res.headers.get('content-type') || '').includes(type), `${label} sends ${type} for ${path}`);
    assert.equal(res.headers.get('x-content-type-options'), 'nosniff', `${label} keeps nosniff on ${path}`);
    await res.arrayBuffer();
  }
  for (const path of WITHHELD) {
    const res = await fetch(base + path);
    assert.equal(res.status, 403, `${label} withholds ${path}`);
    await res.arrayBuffer();
  }
}

test('the Node.js server (npm start) serves the solution drafts and withholds their code', async () => {
  const server = createAppServer(ROOT);
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  try {
    await verify(server.address().port, 'Node server');
  } finally {
    await new Promise(resolve => server.close(resolve));
  }
});

test('the Python server (npm run start:python) does the same', async () => {
  const proc = spawn('python', ['-B', 'server.py', '0'], {
    cwd: ROOT,
    env: { ...process.env, HOST: '127.0.0.1', ENEXIS_SERVER_QUIET: '1', PYTHONDONTWRITEBYTECODE: '1' },
    stdio: ['ignore', 'pipe', 'pipe'],
  });
  const port = await new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error('Timed out waiting for server.py')), 8000);
    let out = '';
    proc.stdout.on('data', chunk => {
      out += chunk.toString('utf8');
      const match = out.match(/http:\/\/127\.0\.0\.1:(\d+)/);
      if (match) { clearTimeout(timer); resolve(Number(match[1])); }
    });
    proc.on('error', err => { clearTimeout(timer); reject(err); });
  });
  try {
    await verify(port, 'Python server');
  } finally {
    proc.kill();
    await new Promise(resolve => proc.once('close', resolve));
  }
});
