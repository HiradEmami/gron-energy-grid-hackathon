/**
 * End-to-End Repository Structure, JSON Schema, Provenance & Dual HTTP Server
 * Security Parity Test Suite (`test_project_structure.test.mjs`).
 */

import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { runQualityGate } from '../scripts/quality_gate.mjs';
import { createAppServer } from '../scripts/dev_server.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.resolve(__dirname, '..');

function rawHttpRequest(port, rawPath, method = 'GET') {
  return new Promise((resolve, reject) => {
    const req = http.request(
      {
        hostname: '127.0.0.1',
        port,
        path: rawPath,
        method
      },
      (res) => {
        const chunks = [];
        res.on('data', (c) => chunks.push(c));
        res.on('end', () => {
          resolve({
            statusCode: res.statusCode,
            headers: res.headers,
            body: Buffer.concat(chunks).toString('utf8')
          });
        });
      }
    );
    req.on('error', reject);
    req.end();
  });
}

async function verifyServerContract(port, label) {
  // 1. Root index.html + strict security headers
  const rootRes = await rawHttpRequest(port, '/', 'GET');
  assert.equal(rootRes.statusCode, 200, `${label}: GET / must return 200`);
  assert.ok(rootRes.body.includes('<!DOCTYPE html>') || rootRes.body.includes('<html lang="en">'));
  assert.equal(rootRes.headers['x-content-type-options'], 'nosniff');
  assert.equal(rootRes.headers['x-frame-options'], 'DENY');
  assert.equal(rootRes.headers['referrer-policy'], 'no-referrer');
  assert.equal(rootRes.headers['cross-origin-opener-policy'], 'same-origin');
  assert.equal(rootRes.headers['cross-origin-resource-policy'], 'same-origin');
  assert.ok(String(rootRes.headers['content-security-policy']).includes("default-src 'none'"));

  // 2. HEAD / returns matching Content-Length with empty body
  const headRes = await rawHttpRequest(port, '/', 'HEAD');
  assert.equal(headRes.statusCode, 200);
  assert.equal(headRes.body, '');
  assert.ok(Number(headRes.headers['content-length']) > 200000);

  // 3. RFC 9116 /.well-known/security.txt explicitly permitted
  const secRes = await rawHttpRequest(port, '/.well-known/security.txt', 'GET');
  assert.equal(secRes.statusCode, 200);
  assert.ok(secRes.body.includes('Contact:') && secRes.body.includes('Expires:'));

  // 4. Read-only JSON API endpoints & query filters
  const health = JSON.parse((await rawHttpRequest(port, '/api/health')).body);
  assert.equal(health.status, 'ok');
  assert.equal(health.stations, 119);
  assert.equal(health.clusters, 20);
  assert.equal(health.provinces, 12);

  const nbStations = JSON.parse((await rawHttpRequest(port, '/api/stations?province=Noord-Brabant')).body);
  assert.equal(nbStations.count, 34);
  assert.equal(nbStations.stations.length, 34);

  const msClusters = JSON.parse((await rawHttpRequest(port, '/api/clusters?domain=Enexis_MS_Primary')).body);
  assert.ok(msClusters.count >= 1);
  assert.ok(msClusters.clusters.every((c) => c.grid_operator_domain === 'Enexis_MS_Primary'));

  // 4b. Canonical /pages/* routes + short aliases (/start, /3d, /market, /congestion) & JSON APIs
  for (const route of ['/pages/start.html', '/start', '/start.html']) {
    const startHtmlRes = await rawHttpRequest(port, route, 'GET');
    assert.equal(startHtmlRes.statusCode, 200, `${label}: GET ${route} must return 200`);
    assert.ok(startHtmlRes.body.includes('id="hero-launchpad"') && startHtmlRes.body.includes('id="start-nl-map"'));
  }

  for (const route of ['/pages/grid_congestion_3d.html', '/3d', '/grid_congestion_3d.html']) {
    const twin3dRes = await rawHttpRequest(port, route, 'GET');
    assert.equal(twin3dRes.statusCode, 200, `${label}: GET ${route} must return 200`);
    assert.ok(twin3dRes.body.includes('id="gl-canvas"') && twin3dRes.body.includes('id="chapters-container"'));
  }

  for (const route of ['/pages/energy_market_nl.html', '/market', '/energy_market_nl.html']) {
    const mktHtmlRes = await rawHttpRequest(port, route, 'GET');
    assert.equal(mktHtmlRes.statusCode, 200, `${label}: GET ${route} must return 200`);
    assert.ok(mktHtmlRes.body.includes('EDSN') && mktHtmlRes.body.includes('Allocatie 2.0'));
  }

  const mktApi = JSON.parse((await rawHttpRequest(port, '/api/market')).body);
  assert.equal(mktApi.entities.length, 24);
  assert.equal(mktApi.edsn_platforms.length, 6);

  for (const route of ['/pages/grid_congestion_nl.html', '/congestion', '/grid_congestion_nl.html']) {
    const cngHtmlRes = await rawHttpRequest(port, route, 'GET');
    assert.equal(cngHtmlRes.statusCode, 200, `${label}: GET ${route} must return 200`);
    assert.ok(cngHtmlRes.body.includes('id="cng-sec-top5"') && cngHtmlRes.body.includes('id="cng-mcda-panel"'));
  }

  for (const route of ['/pages/congestion_scale_dashboard.html', '/dashboard', '/scale', '/congestion_scale_dashboard.html']) {
    const scaleRes = await rawHttpRequest(port, route, 'GET');
    assert.equal(scaleRes.statusCode, 200, `${label}: GET ${route} must return 200`);
    assert.ok(scaleRes.body.includes('id="bento-dashboard-root"') && scaleRes.body.includes('id="bento-dot-num"'));
  }

  const cngApi = JSON.parse((await rawHttpRequest(port, '/api/congestion')).body);
  assert.equal(cngApi.top_5_ranked_solutions.length, 5);
  assert.equal(cngApi.evidence_ledger.length, 28);

  for (const route of ['/pages/powerup_drenthe.html', '/powerup', '/hackathon', '/powerup_drenthe.html']) {
    const puRes = await rawHttpRequest(port, route, 'GET');
    assert.equal(puRes.statusCode, 200, `${label}: GET ${route} must return 200`);
    assert.ok(puRes.body.includes('id="powerup-drenthe-root"') && puRes.body.includes('id="pu-don-svg"'));
  }

  const puApi = JSON.parse((await rawHttpRequest(port, '/api/powerup')).body);
  assert.equal(puApi.challenge_tracks.length, 5);
  assert.equal(puApi.don_work_packages.length, 10);
  assert.equal(puApi.don_regio_stations.length, 43);

  for (const route of ['/pages/hackathon_winning_ideas.html', '/ideas', '/winning-ideas', '/hackathon_winning_ideas.html']) {
    const wiRes = await rawHttpRequest(port, route, 'GET');
    assert.equal(wiRes.statusCode, 200, `${label}: GET ${route} must return 200`);
    assert.ok(wiRes.body.includes('id="winning-ideas-root"') && wiRes.body.includes('id="ideas-quadrant-svg"'));
  }

  const wiApi = JSON.parse((await rawHttpRequest(port, '/api/ideas')).body);
  assert.equal(wiApi.winning_ideas.length, 10);
  assert.equal(wiApi.strategy_presets.length, 6);
  assert.equal(wiApi.submission_checklist.length, 8);

  // 4c. 7-Volume Reading Series PDF & Vector SVG Plates served with exact MIME types
  const pdfRes = await rawHttpRequest(port, '/docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.pdf', 'GET');
  assert.equal(pdfRes.statusCode, 200, `${label}: GET reading_series Vol 01 PDF must return 200`);
  assert.equal(pdfRes.headers['content-type'], 'application/pdf');
  assert.ok(pdfRes.body.startsWith('%PDF-1.'));

  const svgRes = await rawHttpRequest(port, '/assets/figures/fig01_nl_12_provinces_scarcity_and_380kv_map.svg', 'GET');
  assert.equal(svgRes.statusCode, 200, `${label}: GET fig01 SVG must return 200`);
  assert.equal(svgRes.headers['content-type'], 'image/svg+xml');
  assert.ok(svgRes.body.includes('<svg'));

  const fmRes = await rawHttpRequest(port, '/assets/vendor/framer-motion.js', 'GET');
  assert.equal(fmRes.statusCode, 200, `${label}: GET /assets/vendor/framer-motion.js must return 200`);
  assert.equal(fmRes.headers['content-type'], 'text/javascript; charset=utf-8');
  assert.ok(fmRes.body.length > 50000);

  const tokRes = await rawHttpRequest(port, '/assets/design-tokens.json', 'GET');
  assert.equal(tokRes.statusCode, 200, `${label}: GET /assets/design-tokens.json must return 200`);
  assert.equal(tokRes.headers['content-type'], 'application/json; charset=utf-8');
  assert.ok(tokRes.body.includes('framer-motion@14.6.0'));

  // 5. Dotfile, traversal, backslash & internal source blocking (403)
  for (const blockedPath of [
    '/.env',
    '/.gitignore',
    '/../package.json',
    '/%2e%2e/package.json',
    '/data%5cenexis_hs_ms_stations_ip2026_matrix.csv',
    '/src/enexis_graph_topology_pipeline.py',
    '/scripts/dev_server.mjs',
    '/server.py',
    '/tests/test_topology_and_distflow.py'
  ]) {
    const res = await rawHttpRequest(port, blockedPath, 'GET');
    assert.equal(res.statusCode, 403, `${label}: ${blockedPath} must be blocked with 403 (got ${res.statusCode})`);
  }

  // 6. Disallowed HTTP methods return 405 Method Not Allowed
  const postRes = await rawHttpRequest(port, '/api/health', 'POST');
  assert.equal(postRes.statusCode, 405, `${label}: POST must return 405`);
  assert.ok(String(postRes.headers['allow']).includes('GET'));
}

test('QG-01..QG-05: Repository structure, JSON Schemas, relative links, LF hygiene & SHA-256 provenance pass', () => {
  const verdicts = runQualityGate(ROOT_DIR);
  assert.equal(verdicts.length, 5);
  for (const v of verdicts) {
    assert.ok(v.includes('PASS'), `Expected PASS in verdict: ${v}`);
  }
});

test('Reading Series: 7 Markdown volumes, 7 matching 1:1 Vector PDFs & 28 SVG visual plates pass parity', () => {
  const readingDir = path.join(ROOT_DIR, 'docs', 'reading_series');
  const figDir = path.join(ROOT_DIR, 'assets', 'figures');
  const mdFiles = fs.readdirSync(readingDir).filter((f) => f.endsWith('.md')).sort();
  const pdfFiles = fs.readdirSync(readingDir).filter((f) => f.endsWith('.pdf')).sort();
  const svgFiles = fs.readdirSync(figDir).filter((f) => f.endsWith('.svg')).sort();

  assert.equal(mdFiles.length, 7, 'Must have exactly 7 Markdown volumes (<= 7 max requirement)');
  assert.equal(pdfFiles.length, 7, 'Must have exactly 7 matching PDF volumes');
  assert.equal(svgFiles.length, 28, 'Must have all 28 geospatial & engineering vector SVG plates');

  for (let i = 0; i < 7; i++) {
    const mdStem = path.basename(mdFiles[i], '.md');
    const pdfStem = path.basename(pdfFiles[i], '.pdf');
    assert.equal(mdStem, pdfStem, `1:1 stem parity required: ${mdStem} vs ${pdfStem}`);

    const mdText = fs.readFileSync(path.join(readingDir, mdFiles[i]), 'utf8');
    const embeddedFigs = [...mdText.matchAll(/!\[[^\]]+\]\(\.\.\/\.\.\/assets\/figures\/(fig\d+[^)]+\.svg)\)/g)];
    assert.ok(embeddedFigs.length >= 2, `${mdFiles[i]} must embed at least 2 visual SVG plates`);

    const pdfBuf = fs.readFileSync(path.join(readingDir, pdfFiles[i]));
    assert.equal(pdfBuf.subarray(0, 6).toString('ascii'), '%PDF-1');
    const pdfAscii = pdfBuf.toString('latin1');
    const pageMatches = pdfAscii.match(/\/Type\s*\/Page\b/g) || [];
    assert.ok(pageMatches.length >= 4, `${pdfFiles[i]} must have >= 4 rendered A4 pages`);
    assert.match(pdfAscii, /\[SHA:[0-9a-f]{16}\]/, `${pdfFiles[i]} must embed deterministic SHA cache stamp`);
  }
});

test('QG-12a: Hardened Node.js HTTP & Dataset API server passes security and route contract', async () => {
  const srv = createAppServer(ROOT_DIR);
  await new Promise((resolve) => srv.listen(0, '127.0.0.1', resolve));
  const addr = srv.address();
  const port = typeof addr === 'object' && addr ? addr.port : 0;
  try {
    await verifyServerContract(port, 'NodeServer');
  } finally {
    await new Promise((resolve) => srv.close(resolve));
  }
});

test('QG-12b: Companion Python HTTP server (server.py) maintains 100% security & API parity with Node.js', async () => {
  const proc = spawn('python', ['-B', 'server.py', '0'], {
    cwd: ROOT_DIR,
    env: { ...process.env, HOST: '127.0.0.1', ENEXIS_SERVER_QUIET: '1', PYTHONDONTWRITEBYTECODE: '1' },
    stdio: ['ignore', 'pipe', 'pipe']
  });

  const port = await new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error('Timed out waiting for server.py startup')), 8000);
    let out = '';
    proc.stdout.on('data', (chunk) => {
      out += chunk.toString('utf8');
      const m = out.match(/http:\/\/127\.0\.0\.1:(\d+)/);
      if (m) {
        clearTimeout(timer);
        resolve(Number(m[1]));
      }
    });
    proc.on('error', (err) => {
      clearTimeout(timer);
      reject(err);
    });
  });

  try {
    await verifyServerContract(port, 'PythonServer');
  } finally {
    proc.kill();
    await new Promise((resolve) => proc.once('close', resolve));
  }
});
