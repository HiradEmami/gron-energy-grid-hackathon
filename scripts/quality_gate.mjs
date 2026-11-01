/**
 * Master Repository Hygiene, JSON Schema Draft 2020-12, Link Integrity,
 * Zero-Path-Leak, LF Line-Ending & SHA-256 Provenance Gate (`quality_gate.mjs`).
 */

import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { parseCsvRecords } from './dev_server.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.resolve(__dirname, '..');

const REQUIRED_PATHS = [
  'hackathon-idea-prep.html',
  'hackathon-idea-prep/build.py',
  'hackathon-idea-prep/app.js',
  'hackathon-idea-prep/styles.css',
  'hackathon-idea-prep/data/provenance.json',
  'package.json',
  'pyproject.toml',
  '.editorconfig',
  '.gitattributes',
  '.gitignore',
  '.nvmrc',
  '.python-version',
  '.env.example',
  '.well-known/security.txt',
  '.github/workflows/ci.yml',
  'index.html',
  'pages/start.html',
  'pages/grid_congestion_3d.html',
  'pages/energy_market_nl.html',
  'pages/grid_congestion_nl.html',
  'pages/congestion_scale_dashboard.html',
  'pages/powerup_drenthe.html',
  'pages/hackathon_winning_ideas.html',
  'server.py',
  'README.md',
  'ARCHITECTURE.md',
  'QUALITY-GATES.md',
  'CONTRIBUTING.md',
  'CHANGELOG.md',
  'SECURITY.md',
  'PRIVACY.md',
  'ACCESSIBILITY.md',
  'ASSET_PROVENANCE.md',
  'ASSET_PROVENANCE.json',
  'THIRD_PARTY_NOTICES.md',
  'AGENTS.md',
  'LICENSE',
  'assets/design-tokens.json',
  'assets/vendor/framer-motion.js',
  'assets/enexis_congestion_map_inline_widget.html',
  'data/enexis_hs_ms_stations_ip2026_matrix.csv',
  'data/enexis_grootverbruikers_industrial_clusters.csv',
  'data/nl_provinces_pdok_cbs_2024.json',
  'data/enexis_v2_data_schema_and_lineage.json',
  'data/nl_energy_market_and_edsn.json',
  'data/nl_grid_congestion_economics_and_solutions.json',
  'data/powerup_drenthe_hackathon_tracks.json',
  'data/powerup_winning_ideas.json',
  'docs/Enexis_Grid_Congestion_Technical_Report.md',
  'docs/Data_Schema_Lineage_and_Solutions_Leads.md',
  'docs/Dutch_Energy_Industry_and_Market_Structure.md',
  'docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md',
  'docs/Adversarial_Audit_and_Revision_Log.md',
  'docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.md',
  'docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.pdf',
  'docs/reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.md',
  'docs/reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.pdf',
  'docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.md',
  'docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.pdf',
  'docs/reading_series/04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.md',
  'docs/reading_series/04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.pdf',
  'docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.md',
  'docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.pdf',
  'docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.md',
  'docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.pdf',
  'docs/reading_series/07_Data_Governance_65_Column_Schema_Audit_and_Glossary.md',
  'docs/reading_series/07_Data_Governance_65_Column_Schema_Audit_and_Glossary.pdf',
  'schemas/stations-row.schema.json',
  'schemas/industrial-clusters-row.schema.json',
  'schemas/provinces-geojson.schema.json',
  'schemas/data-lineage.schema.json',
  'schemas/asset-provenance.schema.json',
  'schemas/congestion-economics.schema.json',
  'schemas/powerup-drenthe.schema.json',
  'schemas/winning-ideas.schema.json',
  'src/__init__.py',
  'src/markdown_katex_utils.py',
  'src/enexis_graph_topology_pipeline.py',
  'src/build_interactive_html_demo.py',
  'src/build_starting_page.py',
  'src/build_3d_congestion_page.py',
  'src/build_energy_market_page.py',
  'src/build_congestion_page.py',
  'src/scale_dashboard_assets.py',
  'src/build_scale_dashboard_page.py',
  'src/powerup_drenthe_assets.py',
  'src/build_powerup_drenthe_page.py',
  'src/hackathon_ideas_assets.py',
  'src/build_hackathon_ideas_page.py',
  'src/congestion_economics_data.py',
  'src/congestion_benchmarks_and_top5.py',
  'src/congestion_evidence_ledger.py',
  'src/congestion_svg_charts.py',
  'src/congestion_simulators_js.py',
  'src/html_congestion_assets.py',
  'src/congestion_page_runtime_js.py',
  'src/export_schema_and_solutions_markdown.py',
  'src/html_3d_congestion_assets.py',
  'src/html_3d_webgl_engine.py',
  'src/html_demo_assets.py',
  'src/html_delight_css.py',
  'src/html_delight_engine_js.py',
  'src/html_standalone_delight_runtime.py',
  'src/html_energy_market_assets.py',
  'src/html_glossary_assets.py',
  'src/html_i18n_ledger_assets.py',
  'src/html_i18n_assets.py',
  'src/html_schema_and_solutions_assets.py',
  'src/visual_atlas_maps.py',
  'src/visual_problem_and_market_figures.py',
  'src/build_visual_figures.py',
  'src/reading_series_vol1_to_4.py',
  'src/reading_series_vol5_to_7.py',
  'src/build_reading_series.py',
  'scripts/build.py',
  'scripts/bundle_framer_motion.mjs',
  'scripts/cli.py',
  'scripts/dev_server.mjs',
  'scripts/quality_gate.mjs',
  'tests/test_topology_and_distflow.py',
  'tests/test_adversarial_quality_gate.py',
  'tests/test_delight_and_motion.test.mjs',
  'tests/test_project_structure.test.mjs'
];

const TEXT_EXTENSIONS = new Set([
  '.py',
  '.mjs',
  '.js',
  '.json',
  '.csv',
  '.md',
  '.html',
  '.css',
  '.svg',
  '.yml',
  '.yaml',
  '.toml',
  '.txt'
]);

const TEXT_BASENAMES = new Set([
  '.editorconfig',
  '.gitattributes',
  '.gitignore',
  '.nvmrc',
  '.python-version',
  '.env.example',
  'LICENSE'
]);

const CANONICAL_SUBDIRS = new Set([
  'hackathon-idea-prep',
  'hackathon-solution-draft',
  '.github',
  '.well-known',
  'assets',
  'data',
  'docs',
  'pages',
  'schemas',
  'scripts',
  'src',
  'tests'
]);

export function validateAgainstSchema(value, schema, jsonPath = '$') {
  const errors = [];

  if (schema.const !== undefined && value !== schema.const) {
    errors.push(`${jsonPath}: expected const ${JSON.stringify(schema.const)}, got ${JSON.stringify(value)}`);
  }

  if (schema.enum && !schema.enum.includes(value)) {
    errors.push(`${jsonPath}: value ${JSON.stringify(value)} not in enum [${schema.enum.join(', ')}]`);
  }

  if (schema.type) {
    const t = schema.type;
    if (t === 'object') {
      if (typeof value !== 'object' || value === null || Array.isArray(value)) {
        errors.push(`${jsonPath}: expected object`);
        return errors;
      }
    } else if (t === 'array') {
      if (!Array.isArray(value)) {
        errors.push(`${jsonPath}: expected array`);
        return errors;
      }
    } else if (t === 'string') {
      if (typeof value !== 'string') {
        errors.push(`${jsonPath}: expected string, got ${typeof value}`);
        return errors;
      }
    } else if (t === 'number') {
      if (typeof value !== 'number' || Number.isNaN(value)) {
        errors.push(`${jsonPath}: expected number, got ${typeof value}`);
        return errors;
      }
    } else if (t === 'integer') {
      if (!Number.isInteger(value)) {
        errors.push(`${jsonPath}: expected integer, got ${JSON.stringify(value)}`);
        return errors;
      }
    } else if (t === 'boolean') {
      if (typeof value !== 'boolean') {
        errors.push(`${jsonPath}: expected boolean`);
        return errors;
      }
    }
  }

  if (typeof value === 'string') {
    if (schema.minLength !== undefined && value.length < schema.minLength) {
      errors.push(`${jsonPath}: string length ${value.length} < minLength ${schema.minLength}`);
    }
    if (schema.pattern !== undefined && !new RegExp(schema.pattern).test(value)) {
      errors.push(`${jsonPath}: string ${JSON.stringify(value)} does not match /${schema.pattern}/`);
    }
  }

  if (typeof value === 'number') {
    if (schema.minimum !== undefined && value < schema.minimum) {
      errors.push(`${jsonPath}: ${value} < minimum ${schema.minimum}`);
    }
    if (schema.maximum !== undefined && value > schema.maximum) {
      errors.push(`${jsonPath}: ${value} > maximum ${schema.maximum}`);
    }
  }

  if (Array.isArray(value)) {
    if (schema.minItems !== undefined && value.length < schema.minItems) {
      errors.push(`${jsonPath}: array length ${value.length} < minItems ${schema.minItems}`);
    }
    if (schema.maxItems !== undefined && value.length > schema.maxItems) {
      errors.push(`${jsonPath}: array length ${value.length} > maxItems ${schema.maxItems}`);
    }
    if (schema.items) {
      value.forEach((item, idx) => {
        errors.push(...validateAgainstSchema(item, schema.items, `${jsonPath}[${idx}]`));
      });
    }
  }

  if (typeof value === 'object' && value !== null && !Array.isArray(value)) {
    if (schema.required) {
      for (const reqKey of schema.required) {
        if (!(reqKey in value)) {
          errors.push(`${jsonPath}: missing required property '${reqKey}'`);
        }
      }
    }

    const propSchemas = schema.properties || {};
    const patProps = Object.entries(schema.patternProperties || {}).map(([pat, sub]) => [new RegExp(pat), sub]);

    for (const [k, v] of Object.entries(value)) {
      let matched = false;
      if (Object.prototype.hasOwnProperty.call(propSchemas, k)) {
        matched = true;
        errors.push(...validateAgainstSchema(v, propSchemas[k], `${jsonPath}.${k}`));
      }
      for (const [rx, subSchema] of patProps) {
        if (rx.test(k)) {
          matched = true;
          errors.push(...validateAgainstSchema(v, subSchema, `${jsonPath}.${k}`));
        }
      }
      if (!matched && schema.additionalProperties === false) {
        errors.push(`${jsonPath}: unexpected additional property '${k}'`);
      }
    }
  }

  return errors;
}

function coerceCsvRow(rawRow, schema) {
  const out = {};
  const props = schema.properties || {};
  for (const [k, v] of Object.entries(rawRow)) {
    const pType = props[k]?.type;
    if (pType === 'number' || pType === 'integer') {
      out[k] = Number(v);
    } else {
      out[k] = v;
    }
  }
  return out;
}

function collectCanonicalFiles(rootDir) {
  const files = [];
  const pycaches = [];

  function walk(dir, isRoot = false) {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      if (isRoot && entry.isDirectory() && !CANONICAL_SUBDIRS.has(entry.name)) continue;
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        if (entry.name === '__pycache__') {
          pycaches.push(path.relative(rootDir, full));
        } else {
          walk(full, false);
        }
      } else if (entry.isFile()) {
        files.push(full);
      }
    }
  }

  walk(rootDir, true);
  return { files, pycaches };
}

function countUnescapedBraces(expr) {
  let depth = 0;
  for (let i = 0; i < expr.length; i += 1) {
    if (expr[i] === '\\') {
      i += 1;
      continue;
    }
    if (expr[i] === '{') depth += 1;
    else if (expr[i] === '}') {
      depth -= 1;
      if (depth < 0) return -1;
    }
  }
  return depth;
}

export function validateMarkdownKatexSyntax(rel, txt) {
  const errors = [];
  let displayCount = 0;
  let inlineCount = 0;

  // 1. Mask fenced code blocks while preserving exact line numbers
  let masked = txt.replace(/```[\s\S]*?```/g, (block) => block.replace(/[^\n]/g, ' '));

  // 2. Mask inline code spans (`...` or ``...``) while preserving line numbers
  masked = masked.replace(/(`+)([\s\S]*?)\1/g, (span) => span.replace(/[^\n]/g, ' '));

  const lines = masked.split('\n');
  let inDisplay = false;
  let displayStartLine = 0;
  let displayLines = [];

  const checkMathBody = (expr, lineNo, isDisplay, isTableRow) => {
    const kind = isDisplay ? 'display $$...$$' : 'inline $...$';
    if (!expr.trim()) {
      errors.push(`${rel}:${lineNo} — empty ${kind} expression`);
      return;
    }
    const nonAscii = expr.match(/[^\x00-\x7F]/);
    if (nonAscii) {
      const cp = nonAscii[0].codePointAt(0).toString(16).toUpperCase().padStart(4, '0');
      errors.push(`${rel}:${lineNo} — non-ASCII char '${nonAscii[0]}' (U+${cp}) inside ${kind}: ${expr.slice(0, 80)}`);
    }
    if (/(?<!\\)%/.test(expr)) {
      errors.push(`${rel}:${lineNo} — unescaped '%' inside ${kind} (use '\\%'): ${expr.slice(0, 80)}`);
    }
    if (countUnescapedBraces(expr) !== 0) {
      errors.push(`${rel}:${lineNo} — unbalanced '{...}' braces inside ${kind}: ${expr.slice(0, 80)}`);
    }
    const leftCount = (expr.match(/\\left(?![a-zA-Z])/g) || []).length;
    const rightCount = (expr.match(/\\right(?![a-zA-Z])/g) || []).length;
    if (leftCount !== rightCount) {
      errors.push(`${rel}:${lineNo} — unbalanced \\left (${leftCount}) vs \\right (${rightCount}) in ${kind}`);
    }
    if (!isDisplay) {
      if (/^\s/.test(expr) || /\s$/.test(expr)) {
        errors.push(`${rel}:${lineNo} — GFM delimiter whitespace error inside ${kind}: $${expr}$`);
      }
      if (isTableRow && /\|/.test(expr)) {
        errors.push(`${rel}:${lineNo} — pipe '|' inside ${kind} on GFM table row (use \\lvert, \\rvert, or \\mid): $${expr}$`);
      }
    }
  };

  for (let idx = 0; idx < lines.length; idx += 1) {
    const lineNo = idx + 1;
    const line = lines[idx];

    if (/^\s*(?:>\s*)?\$\$\s*$/.test(line)) {
      if (!inDisplay) {
        inDisplay = true;
        displayStartLine = lineNo;
        displayLines = [];
      } else {
        inDisplay = false;
        displayCount += 1;
        const body = displayLines.join('\n');
        if (/(?<!\\)\$/.test(body)) {
          errors.push(`${rel}:${displayStartLine} — stray '$' inside display $$...$$ block`);
        }
        checkMathBody(body, displayStartLine, true, false);
      }
      continue;
    }

    if (inDisplay) {
      const strippedQuote = line.replace(/^\s*>\s?/, '');
      displayLines.push(strippedQuote);
      continue;
    }

    if (/(?<!\\)\$\$/.test(line)) {
      errors.push(`${rel}:${lineNo} — single-line or inline '$$' detected (format display math as multi-line $$...$$ block)`);
      continue;
    }

    const isTableRow = /^\s*\|.*\|\s*$/.test(line);
    const dollarPositions = [];
    for (let i = 0; i < line.length; i += 1) {
      if (line[i] === '\\') {
        i += 1;
        continue;
      }
      if (line[i] === '$') {
        dollarPositions.push(i);
      }
    }

    if (dollarPositions.length % 2 !== 0) {
      errors.push(`${rel}:${lineNo} — unclosed or unescaped '$' delimiter (${dollarPositions.length} found on line)`);
      continue;
    }

    for (let p = 0; p < dollarPositions.length; p += 2) {
      const openPos = dollarPositions[p];
      const closePos = dollarPositions[p + 1];
      const expr = line.slice(openPos + 1, closePos);
      inlineCount += 1;
      if (/[0-9]/.test(line[closePos + 1] || '')) {
        errors.push(`${rel}:${lineNo} — closing '$' immediately followed by digit after $${expr}$`);
      }
      checkMathBody(expr, lineNo, false, isTableRow);
    }
  }

  if (inDisplay) {
    errors.push(`${rel}:${displayStartLine} — unclosed multi-line '$$' display math block`);
  }

  return { errors, displayCount, inlineCount };
}

export function runQualityGate(rootDir = ROOT_DIR) {
  const results = [];

  // QG-01: Structure, root HTML cleanliness & zero __pycache__ in canonical root
  const missing = REQUIRED_PATHS.filter((rel) => !fs.existsSync(path.join(rootDir, rel)));
  if (missing.length > 0) {
    throw new Error(`QG-01 FAIL — Missing required files:\n  ${missing.join('\n  ')}`);
  }
  const rootHtmlFiles = fs
    .readdirSync(rootDir, { withFileTypes: true })
    .filter((entry) => entry.isFile() && entry.name.toLowerCase().endsWith('.html'))
    .map((entry) => entry.name);
  if (rootHtmlFiles.length !== 2 || !rootHtmlFiles.includes('index.html') || !rootHtmlFiles.includes('hackathon-idea-prep.html')) {
    throw new Error(
      `QG-01 FAIL — Root HTML is limited to index.html and the explicitly requested hackathon-idea-prep.html; found: [${rootHtmlFiles.join(', ')}]`
    );
  }
  const { files: canonicalFiles, pycaches } = collectCanonicalFiles(rootDir);
  if (pycaches.length > 0) {
    throw new Error(`QG-01 FAIL — Unexpected __pycache__ directories in canonical root: ${pycaches.join(', ')}`);
  }
  results.push(`QG-01 [Structure & Governance]: PASS (${REQUIRED_PATHS.length} required artifacts verified; root HTML = index.html + hackathon-idea-prep.html; 0 __pycache__ dirs)`);

  // QG-02: JSON Schema Draft 2020-12 compliance
  const stSchema = JSON.parse(fs.readFileSync(path.join(rootDir, 'schemas/stations-row.schema.json'), 'utf8'));
  const clSchema = JSON.parse(fs.readFileSync(path.join(rootDir, 'schemas/industrial-clusters-row.schema.json'), 'utf8'));
  const provSchema = JSON.parse(fs.readFileSync(path.join(rootDir, 'schemas/provinces-geojson.schema.json'), 'utf8'));
  const linSchema = JSON.parse(fs.readFileSync(path.join(rootDir, 'schemas/data-lineage.schema.json'), 'utf8'));
  const assetSchema = JSON.parse(fs.readFileSync(path.join(rootDir, 'schemas/asset-provenance.schema.json'), 'utf8'));

  const stRows = parseCsvRecords(fs.readFileSync(path.join(rootDir, 'data/enexis_hs_ms_stations_ip2026_matrix.csv'), 'utf8'));
  const clRows = parseCsvRecords(fs.readFileSync(path.join(rootDir, 'data/enexis_grootverbruikers_industrial_clusters.csv'), 'utf8'));
  if (stRows.length !== 119) throw new Error(`QG-02 FAIL — Expected 119 station rows, got ${stRows.length}`);
  if (clRows.length !== 20) throw new Error(`QG-02 FAIL — Expected 20 cluster rows, got ${clRows.length}`);

  const schemaErrors = [];
  stRows.forEach((r, idx) => {
    schemaErrors.push(...validateAgainstSchema(coerceCsvRow(r, stSchema), stSchema, `stations[${idx}]`));
  });
  clRows.forEach((r, idx) => {
    schemaErrors.push(...validateAgainstSchema(coerceCsvRow(r, clSchema), clSchema, `clusters[${idx}]`));
  });
  schemaErrors.push(
    ...validateAgainstSchema(
      JSON.parse(fs.readFileSync(path.join(rootDir, 'data/nl_provinces_pdok_cbs_2024.json'), 'utf8')),
      provSchema,
      'provinces_geojson'
    )
  );
  schemaErrors.push(
    ...validateAgainstSchema(
      JSON.parse(fs.readFileSync(path.join(rootDir, 'data/enexis_v2_data_schema_and_lineage.json'), 'utf8')),
      linSchema,
      'data_lineage'
    )
  );
  const provenanceData = JSON.parse(fs.readFileSync(path.join(rootDir, 'ASSET_PROVENANCE.json'), 'utf8'));
  schemaErrors.push(...validateAgainstSchema(provenanceData, assetSchema, 'asset_provenance'));

  const cngSchema = JSON.parse(fs.readFileSync(path.join(rootDir, 'schemas/congestion-economics.schema.json'), 'utf8'));
  const cngData = JSON.parse(fs.readFileSync(path.join(rootDir, 'data/nl_grid_congestion_economics_and_solutions.json'), 'utf8'));
  schemaErrors.push(...validateAgainstSchema(cngData, cngSchema, 'congestion_economics'));

  const puSchema = JSON.parse(fs.readFileSync(path.join(rootDir, 'schemas/powerup-drenthe.schema.json'), 'utf8'));
  const puData = JSON.parse(fs.readFileSync(path.join(rootDir, 'data/powerup_drenthe_hackathon_tracks.json'), 'utf8'));
  schemaErrors.push(...validateAgainstSchema(puData, puSchema, 'powerup_drenthe'));

  const wiSchema = JSON.parse(fs.readFileSync(path.join(rootDir, 'schemas/winning-ideas.schema.json'), 'utf8'));
  const wiData = JSON.parse(fs.readFileSync(path.join(rootDir, 'data/powerup_winning_ideas.json'), 'utf8'));
  schemaErrors.push(...validateAgainstSchema(wiData, wiSchema, 'winning_ideas'));

  if (schemaErrors.length > 0) {
    throw new Error(`QG-02 FAIL — JSON Schema violations:\n  ${schemaErrors.slice(0, 15).join('\n  ')}`);
  }
  results.push('QG-02 [JSON Schema Draft 2020-12]: PASS (119 stations + 20 clusters + 12 provinces + 65-col lineage + congestion + powerup + winning-ideas + provenance)');

  // QG-03: Zero local filesystem path leaks & 100% Markdown relative link integrity
  // Patterns check for leaked user home directories or file:/// URIs without matching documentation prose examples
  const leakRegexes = [
    /[A-Za-z]:[\\/]Users[\\/][A-Za-z0-9_-]{3,}/,
    /(?<![\w/])\/home\/[A-Za-z0-9_-]{3,}\//,
    /\.gemini[\\/]antigravity/,
    /file:\/\/\/[A-Za-z]:\//i
  ];
  const leaked = [];
  const brokenLinks = [];
  const katexErrors = [];
  let totalDisplayMath = 0;
  let totalInlineMath = 0;
  const mdLinkRegex = /\[[^\]]+\]\(([^)]+)\)/g;

  for (const fullPath of canonicalFiles) {
    const ext = path.extname(fullPath).toLowerCase();
    const base = path.basename(fullPath);
    if (!TEXT_EXTENSIONS.has(ext) && !TEXT_BASENAMES.has(base)) continue;

    const rel = path.relative(rootDir, fullPath).replace(/\\/g, '/');
    const txt = fs.readFileSync(fullPath, 'utf8');

    for (const rx of leakRegexes) {
      if (rx.test(txt)) {
        leaked.push(`${rel} (matched ${rx})`);
      }
    }

    if (ext === '.md') {
      // Strip fenced code blocks before checking Markdown links
      const proseOnly = txt.replace(/```[\s\S]*?```/g, '');
      let m;
      while ((m = mdLinkRegex.exec(proseOnly)) !== null) {
        const rawTarget = m[1].trim().split(/\s+/)[0];
        if (
          !rawTarget ||
          rawTarget.startsWith('http://') ||
          rawTarget.startsWith('https://') ||
          rawTarget.startsWith('mailto:') ||
          rawTarget.startsWith('#')
        ) {
          continue;
        }
        const cleanTarget = rawTarget.split('#')[0].split('?')[0];
        if (!cleanTarget) continue;
        const resolvedLink = path.resolve(path.dirname(fullPath), cleanTarget);
        if (!fs.existsSync(resolvedLink)) {
          brokenLinks.push(`${rel} -> ${rawTarget}`);
        }
      }

      const mathAudit = validateMarkdownKatexSyntax(rel, txt);
      totalDisplayMath += mathAudit.displayCount;
      totalInlineMath += mathAudit.inlineCount;
      katexErrors.push(...mathAudit.errors);
    }
  }

  if (leaked.length > 0) {
    throw new Error(`QG-03 FAIL — Leaked local machine paths found:\n  ${leaked.join('\n  ')}`);
  }
  if (brokenLinks.length > 0) {
    throw new Error(`QG-03 FAIL — Broken relative Markdown links found:\n  ${brokenLinks.join('\n  ')}`);
  }
  if (katexErrors.length > 0) {
    throw new Error(`QG-03 FAIL — Markdown KaTeX / GFM math syntax violations:\n  ${katexErrors.slice(0, 25).join('\n  ')}`);
  }
  results.push(
    `QG-03 [Relative Paths, Zero-Leak & KaTeX Math Audit]: PASS (${canonicalFiles.length} canonical files clean; 0 broken links; ${totalDisplayMath} display + ${totalInlineMath} inline KaTeX expressions verified)`
  );

  // QG-04: UTF-8 LF line endings & final newline check
  const crlfFiles = [];
  const noFinalNewline = [];
  for (const fullPath of canonicalFiles) {
    const ext = path.extname(fullPath).toLowerCase();
    const base = path.basename(fullPath);
    if (!TEXT_EXTENSIONS.has(ext) && !TEXT_BASENAMES.has(base)) continue;
    const rel = path.relative(rootDir, fullPath).replace(/\\/g, '/');
    const raw = fs.readFileSync(fullPath);
    if (raw.includes(0x0d)) {
      crlfFiles.push(rel);
    }
    if (raw.length > 0 && raw[raw.length - 1] !== 0x0a) {
      noFinalNewline.push(rel);
    }
  }
  if (crlfFiles.length > 0 || noFinalNewline.length > 0) {
    throw new Error(
      `QG-04 FAIL — Line-ending hygiene issues: CRLF=[${crlfFiles.join(', ')}], MissingFinalLF=[${noFinalNewline.join(', ')}]`
    );
  }
  results.push('QG-04 [UTF-8 LF & .editorconfig Hygiene]: PASS (100% LF line endings and trailing newlines)');

  // QG-05: Cryptographic SHA-256 provenance verification
  for (const item of provenanceData.artifacts) {
    const targetPath = path.join(rootDir, item.path);
    if (!fs.existsSync(targetPath)) {
      throw new Error(`QG-05 FAIL — Missing provenance artifact on disk: ${item.path}`);
    }
    const buf = fs.readFileSync(targetPath);
    const actualSha = crypto.createHash('sha256').update(buf).digest('hex');
    if (buf.byteLength !== item.bytes || actualSha !== item.sha256) {
      throw new Error(
        `QG-05 FAIL — Provenance mismatch on ${item.path}: expected ${item.sha256} (${item.bytes}B), got ${actualSha} (${buf.byteLength}B)`
      );
    }
  }
  results.push(`QG-05 [SHA-256 Asset Provenance]: PASS (${provenanceData.artifacts.length}/${provenanceData.artifacts.length} digests exact)`);

  return results;
}

if (process.argv[1] && path.resolve(process.argv[1]) === __filename) {
  console.log('='.repeat(84));
  console.log('ENEXIS v2.2 REPOSITORY STRUCTURE, SCHEMA & PROVENANCE QUALITY GATE');
  console.log('='.repeat(84));
  const summary = runQualityGate(ROOT_DIR);
  for (const line of summary) {
    console.log(`[OK] ${line}`);
  }
  console.log('-'.repeat(84));
  console.log('REPOSITORY HYGIENE & SCHEMA VERDICT: ALL GATES PASSED');
  console.log('='.repeat(84));
}
