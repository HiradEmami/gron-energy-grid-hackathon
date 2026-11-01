/**
 * Hardened Local Preview & Read-Only Dataset API Server (`dev_server.mjs`)
 * Binds exclusively to `127.0.0.1` by default and serves:
 *   - `/` or `/index.html`                     -> Standalone 7-Tab Interactive GIS Suite
 *   - `/widget`                                -> Embeddable PDOK Congestion Map Widget
 *   - `/.well-known/security.txt`              -> RFC 9116 Security Disclosure Metadata
 *   - `/api/health`, `/api/stations`, `/api/clusters`, `/api/provinces`, `/api/schema`
 */

import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.resolve(__dirname, '..');

const SECURITY_HEADERS = Object.freeze({
  'Content-Security-Policy':
    "default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
  'X-Content-Type-Options': 'nosniff',
  'X-Frame-Options': 'DENY',
  'Referrer-Policy': 'no-referrer',
  'Cross-Origin-Opener-Policy': 'same-origin',
  'Cross-Origin-Resource-Policy': 'same-origin',
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=(), usb=()',
  'Cache-Control': 'no-store'
});

const MIME_TYPES = Object.freeze({
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.csv': 'text/csv; charset=utf-8',
  '.md': 'text/markdown; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.pdf': 'application/pdf',
  '.png': 'image/png'
});

export const ALLOWED_PUBLIC_DIRS = new Set(['assets', 'data', 'docs', 'pages', 'schemas', 'hackathon-idea-prep', 'hackathon-solution-draft']);
const FORBIDDEN_PREFIXES = ['/src/', '/scripts/', '/tests/', '/.git/', '/.github/'];
export const FORBIDDEN_EXACT = new Set([
  '/server.py',
  '/package.json',
  '/pyproject.toml',
  '/.env',
  '/.env.example',
  '/.gitignore',
  '/.gitattributes',
  '/.editorconfig',
  '/.nvmrc',
  '/.python-version'
]);

export function parseCsvRecords(csvText) {
  const rows = [];
  let row = [];
  let field = '';
  let inQuotes = false;

  for (let i = 0; i < csvText.length; i++) {
    const ch = csvText[i];
    if (inQuotes) {
      if (ch === '"') {
        if (csvText[i + 1] === '"') {
          field += '"';
          i++;
        } else {
          inQuotes = false;
        }
      } else {
        field += ch;
      }
    } else if (ch === '"') {
      inQuotes = true;
    } else if (ch === ',') {
      row.push(field);
      field = '';
    } else if (ch === '\n') {
      row.push(field);
      field = '';
      if (row.length > 1 || row[0] !== '') rows.push(row);
      row = [];
    } else if (ch !== '\r') {
      field += ch;
    }
  }
  if (field.length > 0 || row.length > 0) {
    row.push(field);
    rows.push(row);
  }
  if (rows.length === 0) return [];
  const headers = rows[0];
  return rows.slice(1).map((vals) => {
    const obj = Object.create(null);
    headers.forEach((h, idx) => {
      obj[h] = vals[idx] ?? '';
    });
    return obj;
  });
}

function sendResponse(res, statusCode, contentType, bodyBuffer, method = 'GET', extraHeaders = {}) {
  res.writeHead(statusCode, {
    ...SECURITY_HEADERS,
    ...extraHeaders,
    'Content-Type': contentType,
    'Content-Length': bodyBuffer.byteLength
  });
  if (method === 'HEAD') {
    res.end();
  } else {
    res.end(bodyBuffer);
  }
}

function sendJson(res, statusCode, payload, method = 'GET', extraHeaders = {}) {
  const buf = Buffer.from(JSON.stringify(payload, null, 2) + '\n', 'utf8');
  sendResponse(res, statusCode, 'application/json; charset=utf-8', buf, method, extraHeaders);
}

export function createAppServer(rootDir = ROOT_DIR) {
  return http.createServer((req, res) => {
    const method = req.method || 'GET';
    if (method !== 'GET' && method !== 'HEAD') {
      return sendJson(res, 405, { error: 'Method Not Allowed' }, method, { Allow: 'GET, HEAD' });
    }

    const rawUrl = req.url || '/';
    const lowerRaw = rawUrl.toLowerCase();
    if (
      rawUrl.includes('\\') ||
      lowerRaw.includes('%5c') ||
      lowerRaw.includes('%2e%2e') ||
      lowerRaw.includes('%00') ||
      rawUrl.includes('..')
    ) {
      return sendJson(res, 403, { error: 'Forbidden path sequence' }, method);
    }

    let parsedUrl;
    try {
      parsedUrl = new URL(rawUrl, 'http://127.0.0.1');
    } catch {
      return sendJson(res, 400, { error: 'Malformed URL' }, method);
    }

    const pathname = decodeURIComponent(parsedUrl.pathname);
    if (pathname.includes('\\') || pathname.includes('..') || pathname.includes('\0')) {
      return sendJson(res, 403, { error: 'Forbidden path' }, method);
    }

    // Explicit RFC 9116 security.txt allowlist before dotfile blocking
    if (pathname === '/.well-known/security.txt') {
      const secPath = path.join(rootDir, '.well-known', 'security.txt');
      if (fs.existsSync(secPath)) {
        return sendResponse(res, 200, 'text/plain; charset=utf-8', fs.readFileSync(secPath), method);
      }
      return sendJson(res, 404, { error: 'Not Found' }, method);
    }

    // Block all other dotfiles, hidden segments, and internal code/snapshot paths
    const segments = pathname.split('/').filter(Boolean);
    if (
      segments.some((seg) => seg.startsWith('.')) ||
      (segments.length > 1 && segments[0] !== 'api' && !ALLOWED_PUBLIC_DIRS.has(segments[0])) ||
      FORBIDDEN_EXACT.has(pathname) ||
      FORBIDDEN_PREFIXES.some((pref) => pathname.startsWith(pref)) ||
      pathname.endsWith('.py') ||
      pathname.endsWith('.mjs')
    ) {
      return sendJson(res, 403, { error: 'Forbidden resource' }, method);
    }

    // Read-only JSON API routes
    if (pathname === '/api/health') {
      return sendJson(
        res,
        200,
        {
          status: 'ok',
          project: 'enexis-grid-congestion-research',
          version: '2.2.0',
          stations: 119,
          clusters: 20,
          provinces: 12,
          marketEntities: 24
        },
        method
      );
    }

    if (pathname === '/api/stations') {
      const csvPath = path.join(rootDir, 'data', 'enexis_hs_ms_stations_ip2026_matrix.csv');
      let records = parseCsvRecords(fs.readFileSync(csvPath, 'utf8'));
      const prov = parsedUrl.searchParams.get('province');
      if (prov) {
        records = records.filter((r) => r.province.toLowerCase() === prov.toLowerCase());
      }
      return sendJson(res, 200, { count: records.length, stations: records }, method);
    }

    if (pathname === '/api/clusters') {
      const csvPath = path.join(rootDir, 'data', 'enexis_grootverbruikers_industrial_clusters.csv');
      let records = parseCsvRecords(fs.readFileSync(csvPath, 'utf8'));
      const prov = parsedUrl.searchParams.get('province');
      const domain = parsedUrl.searchParams.get('domain');
      if (prov) {
        records = records.filter((r) => r.province.toLowerCase() === prov.toLowerCase());
      }
      if (domain) {
        records = records.filter((r) => r.grid_operator_domain.toLowerCase() === domain.toLowerCase());
      }
      return sendJson(res, 200, { count: records.length, clusters: records }, method);
    }

    if (pathname === '/api/provinces') {
      const jsonPath = path.join(rootDir, 'data', 'nl_provinces_pdok_cbs_2024.json');
      return sendResponse(res, 200, 'application/json; charset=utf-8', fs.readFileSync(jsonPath), method);
    }

    if (pathname === '/api/schema') {
      const jsonPath = path.join(rootDir, 'data', 'enexis_v2_data_schema_and_lineage.json');
      return sendResponse(res, 200, 'application/json; charset=utf-8', fs.readFileSync(jsonPath), method);
    }

    if (pathname === '/api/market') {
      const jsonPath = path.join(rootDir, 'data', 'nl_energy_market_and_edsn.json');
      return sendResponse(res, 200, 'application/json; charset=utf-8', fs.readFileSync(jsonPath), method);
    }

    if (pathname === '/api/congestion') {
      const jsonPath = path.join(rootDir, 'data', 'nl_grid_congestion_economics_and_solutions.json');
      return sendResponse(res, 200, 'application/json; charset=utf-8', fs.readFileSync(jsonPath), method);
    }

    if (pathname === '/api/powerup') {
      const jsonPath = path.join(rootDir, 'data', 'powerup_drenthe_hackathon_tracks.json');
      return sendResponse(res, 200, 'application/json; charset=utf-8', fs.readFileSync(jsonPath), method);
    }

    if (pathname === '/api/ideas') {
      const jsonPath = path.join(rootDir, 'data', 'powerup_winning_ideas.json');
      return sendResponse(res, 200, 'application/json; charset=utf-8', fs.readFileSync(jsonPath), method);
    }

    // Static allowlisted files (index.html, pages/*, widget, data/*, docs/*, assets/*, schemas/*)
    let relTarget =
      pathname === '/'
        ? 'index.html'
        : pathname === '/start' || pathname === '/start.html'
          ? 'pages/start.html'
          : pathname === '/3d' || pathname === '/grid_congestion_3d.html'
            ? 'pages/grid_congestion_3d.html'
            : pathname === '/market' || pathname === '/energy_market_nl.html'
              ? 'pages/energy_market_nl.html'
              : pathname === '/congestion' || pathname === '/grid_congestion_nl.html'
                ? 'pages/grid_congestion_nl.html'
                : pathname === '/dashboard' || pathname === '/scale' || pathname === '/congestion_scale_dashboard.html'
                  ? 'pages/congestion_scale_dashboard.html'
                  : pathname === '/powerup' || pathname === '/hackathon' || pathname === '/powerup_drenthe.html'
                    ? 'pages/powerup_drenthe.html'
                    : pathname === '/ideas' || pathname === '/winning-ideas' || pathname === '/hackathon_winning_ideas.html'
                      ? 'pages/hackathon_winning_ideas.html'
                      : pathname === '/widget'
                        ? 'assets/enexis_congestion_map_inline_widget.html'
                        : pathname.slice(1);
    const resolved = path.resolve(rootDir, relTarget);
    if (!resolved.startsWith(rootDir + path.sep) && resolved !== path.join(rootDir, 'index.html')) {
      return sendJson(res, 403, { error: 'Forbidden traversal' }, method);
    }

    if (!fs.existsSync(resolved) || !fs.statSync(resolved).isFile()) {
      return sendJson(res, 404, { error: 'Not Found' }, method);
    }

    const ext = path.extname(resolved).toLowerCase();
    const mime = MIME_TYPES[ext];
    if (!mime) {
      return sendJson(res, 403, { error: 'Unsupported media type' }, method);
    }

    return sendResponse(res, 200, mime, fs.readFileSync(resolved), method);
  });
}

if (process.argv[1] && path.resolve(process.argv[1]) === __filename) {
  const cliPort = process.argv[2] !== undefined ? Number(process.argv[2]) : undefined;
  const host = process.env.HOST || '127.0.0.1';
  const port = cliPort !== undefined && !Number.isNaN(cliPort) ? cliPort : Number(process.env.PORT || 8765);
  const srv = createAppServer(ROOT_DIR);
  srv.listen(port, host, () => {
    const addr = srv.address();
    const actualPort = typeof addr === 'object' && addr ? addr.port : port;
    console.log(`Enexis Grid Congestion Server listening on http://${host}:${actualPort}`);
  });
}
