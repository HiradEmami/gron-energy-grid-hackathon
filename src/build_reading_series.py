"""
Deterministic 7-Volume Markdown & Matching 1:1 A4 Vector PDF Compiler
(`build_reading_series.py`).

Compiles:
  1. All 28 vector cartographic maps, system architectures & physics charts in `assets/figures/`.
  2. Exactly 7 Markdown research volumes in `docs/reading_series/01_...md` .. `07_...md`.
  3. Exactly 7 matching 1:1 A4 vector PDF volumes in `docs/reading_series/01_...pdf` .. `07_...pdf`
     with inline vector SVG plates, typeset equations, callouts, and smart SHA-256 build caching.
"""

from __future__ import annotations

import hashlib
import html
import http.server
import os
import re
import shutil
import subprocess
import sys
import threading
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

sys.dont_write_bytecode = True

SRC_DIR = Path(__file__).resolve().parent
ROOT_DIR = SRC_DIR.parent
READING_DIR = ROOT_DIR / "docs" / "reading_series"
FIGURES_DIR = ROOT_DIR / "assets" / "figures"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from build_visual_figures import build_all_visual_figures  # noqa: E402
from reading_series_vol1_to_4 import (  # noqa: E402
    build_volume_01,
    build_volume_02,
    build_volume_03,
    build_volume_04,
)
from reading_series_vol5_to_7 import (  # noqa: E402
    build_volume_05,
    build_volume_06,
    build_volume_07,
)

PRINT_CSS = """
@page {
  size: A4 portrait;
  margin: 12mm 12mm 14mm 12mm;
}
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body {
  margin: 0;
  padding: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  font-size: 9.6pt;
  line-height: 1.52;
  color: #0f172a;
  background: #ffffff;
}
code, .mono {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace;
  font-size: 8.4pt;
  background: #f1f5f9;
  color: #0f172a;
  padding: 1px 4px;
  border-radius: 3px;
}
.vol-cover {
  border: 1.5px solid #cbd5e1;
  border-radius: 10px;
  overflow: hidden;
  background: linear-gradient(180deg, #f8fafc 0%, #ffffff 100%);
  margin-bottom: 14px;
  break-inside: avoid;
}
.vol-ribbon {
  height: 6px;
  background: linear-gradient(90deg, #1d4ed8 0%, #0f766e 45%, #d97706 78%, #dc2626 100%);
}
.vol-cover-inner { padding: 16px 20px 14px 20px; }
.vol-kicker {
  font-size: 8pt;
  font-weight: 800;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: #1d4ed8;
  margin-bottom: 4px;
}
.vol-title {
  font-size: 17.5pt;
  font-weight: 800;
  letter-spacing: -0.02em;
  line-height: 1.18;
  color: #0f172a;
  margin: 0 0 6px 0;
}
.vol-sub {
  font-size: 9.8pt;
  color: #475569;
  margin: 0 0 12px 0;
}
.kpi-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
}
.kpi-box {
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-left: 3.5px solid #1d4ed8;
  border-radius: 6px;
  padding: 6px 9px;
}
.kpi-val {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 11pt;
  font-weight: 800;
  color: #0f172a;
}
.kpi-lbl { font-size: 7.6pt; color: #64748b; font-weight: 600; }
h2 {
  font-size: 13pt;
  font-weight: 800;
  color: #0f172a;
  border-bottom: 1.5px solid #cbd5e1;
  padding-bottom: 4px;
  margin: 18px 0 8px 0;
  break-after: avoid;
  page-break-after: avoid;
}
h3 {
  font-size: 10.6pt;
  font-weight: 700;
  color: #1e3a8a;
  margin: 13px 0 5px 0;
  break-after: avoid;
  page-break-after: avoid;
}
p { margin: 0 0 8px 0; text-align: left; }
ul, ol { margin: 0 0 9px 0; padding-left: 18px; }
li { margin-bottom: 4px; }
hr { border: none; border-top: 1px solid #e2e8f0; margin: 14px 0; }
a { color: #1d4ed8; text-decoration: none; }
.meta-quote {
  background: #f8fafc;
  border-left: 3px solid #64748b;
  padding: 7px 11px;
  border-radius: 0 6px 6px 0;
  font-size: 8.4pt;
  color: #334155;
  margin: 0 0 12px 0;
}
.callout {
  border-radius: 7px;
  padding: 9px 12px;
  margin: 10px 0 12px 0;
  font-size: 9pt;
  break-inside: avoid;
  page-break-inside: avoid;
}
.callout-title { font-weight: 800; font-size: 8.2pt; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 3px; }
.callout-important { background: #eff6ff; border: 1px solid #93c5fd; border-left: 4px solid #1d4ed8; }
.callout-important .callout-title { color: #1d4ed8; }
.callout-note { background: #f0fdfa; border: 1px solid #99f6e4; border-left: 4px solid #0f766e; }
.callout-note .callout-title { color: #0f766e; }
.callout-tip { background: #ecfdf5; border: 1px solid #6ee7b7; border-left: 4px solid #059669; }
.callout-tip .callout-title { color: #047857; }
.callout-warning { background: #fffbeb; border: 1px solid #fcd34d; border-left: 4px solid #d97706; }
.callout-warning .callout-title { color: #b45309; }
figure.plate-card {
  margin: 12px 0 14px 0;
  padding: 6px;
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  break-inside: avoid;
  page-break-inside: avoid;
}
figure.plate-card svg {
  width: 100%;
  height: auto;
  display: block;
}
figure.plate-card figcaption {
  margin-top: 5px;
  padding: 3px 6px 1px 6px;
  font-size: 8pt;
  font-weight: 600;
  color: #475569;
  border-top: 1px solid #f1f5f9;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 8px 0 13px 0;
  font-size: 8.1pt;
  line-height: 1.36;
}
thead { display: table-header-group; }
tr { break-inside: avoid; page-break-inside: avoid; }
th {
  background: #f1f5f9;
  color: #0f172a;
  font-weight: 700;
  text-align: left;
  padding: 5px 6px;
  border: 1px solid #cbd5e1;
}
td {
  padding: 4.5px 6px;
  border: 1px solid #e2e8f0;
  vertical-align: top;
  overflow-wrap: anywhere;
}
td code { white-space: normal; overflow-wrap: anywhere; }
td code.short-token { white-space: nowrap; overflow-wrap: normal; }
tbody tr:nth-child(even) td { background: #f8fafc; }
.math-display {
  margin: 10px 0;
  padding: 8px 14px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  text-align: center;
  font-family: "Cambria Math", Georgia, "Times New Roman", serif;
  font-size: 10.5pt;
  break-inside: avoid;
}
.math-inline {
  font-family: "Cambria Math", Georgia, "Times New Roman", serif;
  font-style: italic;
}
.frac {
  display: inline-block;
  vertical-align: middle;
  text-align: center;
  margin: 0 2px;
}
.frac > span { display: block; padding: 0 3px; }
.frac > span.num { border-bottom: 1px solid #0f172a; }
"""


def _latex_to_html(expr: str) -> str:
    """Converts strict KaTeX / LaTeX math expressions into clean typographic HTML for A4 PDF print."""
    s = expr.strip()
    # Normalize thousands-separator {,} and en-dash \text{--} first
    s = s.replace("{,}", ",")
    s = s.replace(r"\text{--}", "&ndash;")
    s = s.replace(r"\%", "%").replace(r"\{", "{").replace(r"\}", "}").replace(r"\&", "&amp;")

    # Strip delimiter sizing modifiers before delimiter conversion
    s = re.sub(r"\\(?:left|right|bigl|bigr|Bigl|Bigr|big|Big)(?![a-zA-Z])", "", s)

    # Punctuation / spacing / non-alpha macros
    non_alpha_replacements = [
        (r"\qquad", "&emsp;&emsp;"),
        (r"\quad", "&emsp;"),
        (r"\;", "&#8197;"),
        (r"\:", "&#8197;"),
        (r"\,", "&#8201;"),
        (r"\!", ""),
        (r"\|", "&#8214;"),
        ("''", "&prime;&prime;"),
    ]
    for src, dst in non_alpha_replacements:
        s = s.replace(src, dst)

    # The degree glyph is already raised. Consume its LaTeX superscript before
    # macro substitution so neither a literal caret nor a double-raised sign remains.
    s = re.sub(r"\^\s*(?:\\circ(?![a-zA-Z])|\{\s*\\circ\s*\})", "&deg;", s)

    # Alpha macros matched strictly with (?![a-zA-Z]) so \in never clobbers \int/\infty and \le never clobbers \leq
    alpha_macros = [
        ("Longleftrightarrow", "&hArr;"),
        ("iff", "&hArr;"),
        ("Longrightarrow", "&rArr;"),
        ("implies", "&rArr;"),
        ("Rightarrow", "&rArr;"),
        ("leftrightarrow", "&harr;"),
        ("rightarrow", "&rarr;"),
        ("leftarrow", "&larr;"),
        ("to", "&rarr;"),
        ("lvert", "|"),
        ("rvert", "|"),
        ("lVert", "&#8214;"),
        ("rVert", "&#8214;"),
        ("mid", "&#8739;"),
        ("cdot", "&middot;"),
        ("times", "&times;"),
        ("pm", "&plusmn;"),
        ("mp", "&#8723;"),
        ("leq", "&le;"),
        ("le", "&le;"),
        ("geq", "&ge;"),
        ("ge", "&ge;"),
        ("neq", "&ne;"),
        ("ne", "&ne;"),
        ("approx", "&approx;"),
        ("equiv", "&equiv;"),
        ("sim", "&sim;"),
        ("propto", "&prop;"),
        ("infty", "&infin;"),
        ("partial", "&part;"),
        ("nabla", "&nabla;"),
        ("forall", "&forall;"),
        ("exists", "&exist;"),
        ("notin", "&notin;"),
        ("subseteq", "&sube;"),
        ("subset", "&sub;"),
        ("cup", "&cup;"),
        ("cap", "&cap;"),
        ("in", "&isin;"),
        ("sum", "&sum;"),
        ("prod", "&prod;"),
        ("int", "&int;"),
        ("max", "<span style='font-style:normal;'>max</span>"),
        ("min", "<span style='font-style:normal;'>min</span>"),
        ("sup", "<span style='font-style:normal;'>sup</span>"),
        ("inf", "<span style='font-style:normal;'>inf</span>"),
        ("exp", "<span style='font-style:normal;'>exp</span>"),
        ("ln", "<span style='font-style:normal;'>ln</span>"),
        ("log", "<span style='font-style:normal;'>log</span>"),
        ("cos", "<span style='font-style:normal;'>cos</span>&#8201;"),
        ("sin", "<span style='font-style:normal;'>sin</span>&#8201;"),
        ("tan", "<span style='font-style:normal;'>tan</span>&#8201;"),
        ("Gamma", "&Gamma;"),
        ("Delta", "&Delta;"),
        ("Theta", "&Theta;"),
        ("Lambda", "&Lambda;"),
        ("Pi", "&Pi;"),
        ("Sigma", "&Sigma;"),
        ("Phi", "&Phi;"),
        ("Psi", "&Psi;"),
        ("Omega", "&Omega;"),
        ("alpha", "&alpha;"),
        ("beta", "&beta;"),
        ("gamma", "&gamma;"),
        ("delta", "&delta;"),
        ("varepsilon", "&epsilon;"),
        ("epsilon", "&epsilon;"),
        ("zeta", "&zeta;"),
        ("eta", "&eta;"),
        ("vartheta", "&theta;"),
        ("theta", "&theta;"),
        ("kappa", "&kappa;"),
        ("lambda", "&lambda;"),
        ("mu", "&mu;"),
        ("nu", "&nu;"),
        ("xi", "&xi;"),
        ("pi", "&pi;"),
        ("rho", "&rho;"),
        ("sigma", "&sigma;"),
        ("tau", "&tau;"),
        ("varphi", "&phi;"),
        ("phi", "&phi;"),
        ("chi", "&chi;"),
        ("psi", "&psi;"),
        ("omega", "&omega;"),
        ("circ", "&deg;"),
        ("ell", "&#8467;"),
    ]
    for name, dst in alpha_macros:
        s = re.sub(rf"\\{name}(?![a-zA-Z])", lambda _, d=dst: d, s)

    s = re.sub(r"\\hat\{([^{}]+)\}", r"\1&#770;", s)
    s = re.sub(r"\\bar\{([^{}]+)\}", r"\1&#772;", s)
    s = re.sub(r"\\tilde\{([^{}]+)\}", r"\1&#771;", s)
    s = re.sub(r"\\(?:mathcal|mathbf|boldsymbol)\{([^{}]+)\}", r"<b>\1</b>", s)
    for _ in range(4):
        s = re.sub(r"\\(?:text|mathrm|operatorname)\{([^{}]+)\}", r"<span style='font-style:normal;'>\1</span>", s)
    for _ in range(4):
        s = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", s)
        s = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"_([A-Za-z0-9])", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([A-Za-z0-9])", r"<sup>\1</sup>", s)
    for _ in range(2):
        s = re.sub(
            r"\\sqrt\{([^{}]+)\}",
            r"&radic;<span style='text-decoration:overline;'>\1</span>",
            s,
        )
    for _ in range(3):
        s = re.sub(
            r"\\frac\{([^{}]+)\}\{([^{}]+)\}",
            r"<span class='frac'><span class='num'>\1</span><span>\2</span></span>",
            s,
        )
    return s


def _format_inline(text: str) -> str:
    """Renders inline code, math, links, bold, and italics safely."""
    stash: List[str] = []

    def put(fragment: str) -> str:
        idx = len(stash)
        stash.append(fragment)
        return f"\x00TOK{idx}\x00"

    # 1. Inline code
    def inline_code(match: re.Match) -> str:
        value = match.group(1)
        cls = " class='short-token'" if len(value) <= 10 and not re.search(r"\s", value) else ""
        return put(f"<code{cls}>{html.escape(value)}</code>")

    text = re.sub(r"`([^`]+)`", inline_code, text)
    # 2. Inline math $...$
    text = re.sub(r"\$([^$]+)\$", lambda m: put(f"<span class='math-inline'>{_latex_to_html(m.group(1))}</span>"), text)
    # 3. Escape remaining HTML entities
    text = html.escape(text, quote=False)
    # 4. Links [label](url)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f"<a href='{html.escape(m.group(2), quote=True)}'>{m.group(1)}</a>",
        text,
    )
    # 5. Bold & italic (supports nested *italic* inside **bold** and ***bold-italic***)
    text = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(?!\s)([^*]+?)(?<!\s)\*", r"<em>\1</em>", text)

    for idx, frag in enumerate(stash):
        text = text.replace(f"\x00TOK{idx}\x00", frag)
    return text


def _split_md_row(line: str) -> List[str]:
    inner = line.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|"):
        inner = inner[:-1]
    cells = re.split(r"(?<!\\)\|", inner)
    return [c.replace(r"\|", "|").strip() for c in cells]


def markdown_to_print_html(vol_spec: Dict[str, Any]) -> str:
    """Compiles a Volume specification into a self-contained A4 HTML print master with inline SVGs."""
    lines = vol_spec["markdown"].splitlines()
    out: List[str] = []

    kpi_cards = "".join(
        f"<div class='kpi-box'><div class='kpi-val'>{html.escape(v)}</div><div class='kpi-lbl'>{html.escape(l)}</div></div>"
        for v, l in vol_spec["kpis"]
    )
    out.append(
        f"""<div class="vol-cover">
  <div class="vol-ribbon"></div>
  <div class="vol-cover-inner">
    <div class="vol-kicker">Enexis &amp; Dutch Grid Congestion • Visual Research &amp; Reading Series • Volume {vol_spec['vol']} of 07</div>
    <h1 class="vol-title">{html.escape(vol_spec['title'])}</h1>
    <div class="vol-sub">{html.escape(vol_spec['subtitle'])}</div>
    <div class="kpi-grid">{kpi_cards}</div>
  </div>
</div>"""
    )

    i = 0
    n = len(lines)
    while i < n:
        ln = lines[i]
        stripped = ln.strip()

        if not stripped:
            i += 1
            continue

        # Skip top H1 (rendered in executive cover card)
        if stripped.startswith("# "):
            i += 1
            continue

        if stripped == "---":
            out.append("<hr/>")
            i += 1
            continue

        if stripped.startswith("## "):
            out.append(f"<h2>{_format_inline(stripped[3:])}</h2>")
            i += 1
            continue

        if stripped.startswith("### "):
            out.append(f"<h3>{_format_inline(stripped[4:])}</h3>")
            i += 1
            continue

        # Display math $$...$$ (supports both multi-line $$\n...\n$$ and single-line $$...$$)
        if stripped == "$$":
            i += 1
            math_lines: List[str] = []
            while i < n and lines[i].strip() != "$$":
                m_ln = lines[i].strip()
                if m_ln and m_ln not in (r"\begin{aligned}", r"\end{aligned}"):
                    math_lines.append(m_ln)
                i += 1
            if i < n and lines[i].strip() == "$$":
                i += 1
            rendered_lines: List[str] = []
            for m_ln in math_lines:
                clean_ln = re.sub(r"\\\\\s*$", "", m_ln)
                clean_ln = re.sub(r"&\s*(=|\\le|\\ge|\\approx|\\equiv|\\to)", r"\1", clean_ln)
                rendered_lines.append(_latex_to_html(clean_ln))
            out.append(f"<div class='math-display'>{'<br/>'.join(rendered_lines)}</div>")
            continue

        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            out.append(f"<div class='math-display'>{_latex_to_html(stripped[2:-2])}</div>")
            i += 1
            continue

        # Embedded Figure ![alt](../../assets/figures/figXX.svg)
        img_m = re.match(r"^!\[([^\]]+)\]\(([^)]+)\)$", stripped)
        if img_m:
            caption, rel_path = img_m.group(1), img_m.group(2)
            svg_path = (READING_DIR / rel_path).resolve()
            svg_raw = svg_path.read_text(encoding="utf-8")
            # Scope SVG gradient/filter/marker IDs per figure to avoid multi-SVG ID collisions on the same page!
            fig_prefix = svg_path.stem[:6] + "_"
            for id_tok in ("card-shadow", "hdr-band", "sea-grad", "arr-blue", "arr-red", "arr-emerald", "arr-amber", "arr-slate", "clip-nl01", "clip-nl05", "clip-nl09", "clip-zuid", "clip-noord", "clip-don27"):
                svg_raw = svg_raw.replace(f'id="{id_tok}"', f'id="{fig_prefix}{id_tok}"')
                svg_raw = svg_raw.replace(f"url(#{id_tok})", f"url(#{fig_prefix}{id_tok})")
            out.append(
                f"<figure class='plate-card'>{svg_raw}<figcaption>{_format_inline(caption)}</figcaption></figure>"
            )
            i += 1
            continue

        # Blockquote / GitHub Alert
        if stripped.startswith(">"):
            q_lines: List[str] = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(lines[i].strip()[1:].strip())
                i += 1
            alert_m = re.match(r"^\[!(IMPORTANT|NOTE|TIP|WARNING)\]\s*(.*)$", q_lines[0])
            if alert_m:
                kind = alert_m.group(1).lower()
                rest = [alert_m.group(2)] + q_lines[1:]
                body = "<br/>".join(_format_inline(x) for x in rest if x)
                out.append(
                    f"<div class='callout callout-{kind}'><div class='callout-title'>{kind.upper()}</div><div>{body}</div></div>"
                )
            else:
                body = "<br/>".join(_format_inline(x) for x in q_lines if x)
                out.append(f"<div class='meta-quote'>{body}</div>")
            continue

        # Markdown Table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|\s*[:\-]+", lines[i + 1].strip()):
            headers = _split_md_row(lines[i])
            i += 2  # skip header + separator
            t_rows: List[List[str]] = []
            while i < n and lines[i].strip().startswith("|"):
                t_rows.append(_split_md_row(lines[i]))
                i += 1
            th_html = "".join(f"<th>{_format_inline(h)}</th>" for h in headers)
            tr_html = "".join(
                "<tr>" + "".join(f"<td>{_format_inline(c)}</td>" for c in r) + "</tr>"
                for r in t_rows
            )
            out.append(f"<table><thead><tr>{th_html}</tr></thead><tbody>{tr_html}</tbody></table>")
            continue

        # Unordered or Ordered Lists (with 2-space indented sub-bullets)
        if re.match(r"^([-*]|\d+\.)\s+", stripped):
            is_ol = bool(re.match(r"^\d+\.\s+", stripped))
            tag = "ol" if is_ol else "ul"
            items: List[str] = []
            while i < n and re.match(r"^([-*]|\d+\.)\s+", lines[i].strip()):
                if re.match(r"^\s{2,}([-*]|\d+\.)\s+", lines[i]) and items:
                    sub_items: List[str] = []
                    while i < n and re.match(r"^\s{2,}([-*]|\d+\.)\s+", lines[i]):
                        stxt = re.sub(r"^\s{2,}([-*]|\d+\.)\s+", "", lines[i]).strip()
                        sub_items.append(f"<li>{_format_inline(stxt)}</li>")
                        i += 1
                    items[-1] = items[-1][:-5] + f"<ul>{''.join(sub_items)}</ul></li>"
                    continue
                if is_ol and not re.match(r"^\d+\.\s+", lines[i].strip()):
                    break
                if (not is_ol) and re.match(r"^\d+\.\s+", lines[i].strip()):
                    break
                item_txt = re.sub(r"^\s*([-*]|\d+\.)\s+", "", lines[i]).strip()
                items.append(f"<li>{_format_inline(item_txt)}</li>")
                i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue

        # Standard paragraph
        para: List[str] = [stripped]
        i += 1
        while i < n and lines[i].strip() and not lines[i].strip().startswith(("#", ">", "|", "![", "---", "$$")) and not re.match(r"^([-*]|\d+\.)\s+", lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{_format_inline(' '.join(para))}</p>")

    body_joined = "\n".join(out)
    digest_16 = hashlib.sha256((PRINT_CSS + body_joined).encode("utf-8")).hexdigest()[:16]
    clean_ascii_title = (
        vol_spec["title"]
        .replace("\u2014", "-")
        .replace("\u2013", "-")
        .encode("ascii", "ignore")
        .decode("ascii")
    )
    doc_title = f"{clean_ascii_title} [SHA:{digest_16}]"
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(doc_title)}</title>
<style>{PRINT_CSS}</style>
</head>
<body>
{body_joined}
</body>
</html>
"""
    return full_html, digest_16


def discover_headless_browser() -> Optional[Path]:
    """Finds local Chromium/Chrome/Edge binary without hardcoding user-specific paths."""
    for cmd in ("google-chrome", "chromium-browser", "chromium", "msedge", "chrome"):
        found = shutil.which(cmd)
        if found:
            return Path(found)
    for env_key in ("PROGRAMFILES", "PROGRAMFILES(X86)"):
        base = os.environ.get(env_key)
        if not base:
            continue
        for rel in (
            ("Google", "Chrome", "Application", "chrome.exe"),
            ("Microsoft", "Edge", "Application", "msedge.exe"),
        ):
            cand = Path(base).joinpath(*rel)
            if cand.is_file():
                return cand
    return None


def normalize_pdf_dates(pdf_bytes: bytes) -> bytes:
    """Normalizes fixed-width PDF CreationDate/ModDate strings without altering xref byte offsets."""
    def _repl(m: re.Match[bytes]) -> bytes:
        orig = m.group(0)
        fixed = b"/" + m.group(1) + b" (D:20261025000000+00'00')"
        return fixed if len(fixed) == len(orig) else orig

    return re.sub(rb"/(CreationDate|ModDate)\s*\(D:\d{14}[+-]\d{2}'\d{2}'\)", _repl, pdf_bytes)


def build_reading_series(force_pdf: bool = False) -> Tuple[List[Path], List[Path]]:
    """Compiles all 25 SVG figures, 7 Markdown volumes, and 7 matching A4 vector PDFs."""
    build_all_visual_figures(FIGURES_DIR)
    READING_DIR.mkdir(parents=True, exist_ok=True)

    volumes = [
        build_volume_01(),
        build_volume_02(),
        build_volume_03(),
        build_volume_04(),
        build_volume_05(),
        build_volume_06(),
        build_volume_07(),
    ]

    md_paths: List[Path] = []
    pdf_paths: List[Path] = []
    html_payloads: Dict[str, bytes] = {}
    dirty_jobs: List[Tuple[str, Path, str]] = []

    force = force_pdf or os.environ.get("ENEXIS_FORCE_PDF_REBUILD") == "1"

    for v in volumes:
        md_path = READING_DIR / f"{v['stem']}.md"
        pdf_path = READING_DIR / f"{v['stem']}.pdf"
        md_clean = v["markdown"].replace("\r\n", "\n").rstrip() + "\n"
        md_path.write_text(md_clean, encoding="utf-8", newline="\n")
        md_paths.append(md_path)
        pdf_paths.append(pdf_path)

        print_html, sha16 = markdown_to_print_html(v)
        route_key = f"/{v['stem']}.html"
        html_payloads[route_key] = print_html.encode("utf-8")

        token_bytes = f"[SHA:{sha16}]".encode("ascii")
        if not force and pdf_path.is_file() and token_bytes in pdf_path.read_bytes():
            continue
        dirty_jobs.append((route_key, pdf_path, sha16))

    if dirty_jobs:
        browser = discover_headless_browser()
        if browser is None:
            missing_pdfs = [str(p.name) for _, p, _ in dirty_jobs if not p.is_file()]
            if missing_pdfs:
                raise RuntimeError(f"No headless Chromium/Edge found to compile missing PDFs: {missing_pdfs}")
        else:
            class _PrintServerHandler(http.server.BaseHTTPRequestHandler):
                def log_message(self, *args: Any) -> None:
                    pass

                def do_GET(self) -> None:  # noqa: N802
                    body = html_payloads.get(self.path)
                    if body is None:
                        self.send_response(404)
                        self.end_headers()
                        return
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.send_header("Content-Length", str(len(body)))
                    self.end_headers()
                    self.wfile.write(body)

            srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _PrintServerHandler)
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            port = srv.server_address[1]
            try:
                for route_key, out_pdf, _ in dirty_jobs:
                    subprocess.run(
                        [
                            str(browser),
                            "--headless=new",
                            "--disable-gpu",
                            "--no-first-run",
                            "--no-default-browser-check",
                            "--no-pdf-header-footer",
                            f"--print-to-pdf={out_pdf}",
                            f"http://127.0.0.1:{port}{route_key}",
                        ],
                        check=True,
                        capture_output=True,
                        timeout=60,
                    )
                    out_pdf.write_bytes(normalize_pdf_dates(out_pdf.read_bytes()))
            finally:
                srv.shutdown()
                srv.server_close()

    return md_paths, pdf_paths


if __name__ == "__main__":
    mds, pdfs = build_reading_series(force_pdf="--force-pdf" in sys.argv)
    print(f"Compiled {len(mds)} Markdown volumes and {len(pdfs)} matching PDF volumes in docs/reading_series/.")
