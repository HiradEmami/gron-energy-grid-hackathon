"""Build the Library (pages/library.html) and the web versions of key documents (pages/read/<slug>.html).

GitHub Pages serves Markdown as raw text, so the documents readers need get a rendered page here. Content is
generated from the Markdown sources listed in site_nav.READ_DOCS; the page shell (theme, header, breadcrumb,
"Next in the story" card) comes from site_nav_ui.page_shell, so these pages look and navigate like the rest of
the site. Links between documents point at their web versions; links to grid operators and the data portal are
named, not linked (link_policy); every page offers the raw Markdown it was built from.
"""
from __future__ import annotations

import html
import posixpath
import re
from pathlib import Path

import site_nav
from build_reading_series import _format_inline, _latex_to_html, _split_md_row
from link_policy import NAMED_SOURCE_TITLE, restricted_link_name

ROOT = Path(__file__).resolve().parents[1]
READ_DIR = ROOT / "pages" / "read"
LIBRARY = ROOT / "pages" / "library.html"
READ_PREFIX = "../../"  # from pages/read/<slug>.html back to the repository root

# One line per document: what it is and when to read it.
BLURBS = {
    "vol-01-problem": "Why the grid is full: scarcity, what it costs and who is affected.",
    "vol-02-market": "How the market is organised: unbundling, EDSN, MFFBAS and the actors.",
    "vol-03-atlas": "The regional atlas: 119 Enexis stations in five provinces, and the DON-Regio map.",
    "vol-04-root-causes": "Root causes: industrial electrification, Dunkelflaute and the end of net metering.",
    "vol-05-network": "Network physics: topology, AC DistFlow and power electronics.",
    "vol-06-solutions": "The solutions compendium: contracts, energy hubs, GOPACS, benchmarks and the top-5 ranking.",
    "vol-07-data-governance": "Data governance: the 65-column schema, the claim ledger and the glossary.",
    "technical-report": "The short technical report with the reconciled quantities. Read this if you read one document.",
    "economics-and-top5": "Monograph on what congestion costs and the top-5 solutions; overlaps volumes 01 and 06.",
    "energy-market-structure": "Monograph on the Dutch energy industry and market structure; overlaps volume 02.",
    "data-schema-and-lineage": "Generated dossier of every field, its lineage and the solution leads. Long; for reuse.",
    "fact-check": "What the fact check found, what changed and what is still unverified. Start here.",
    "fact-check-economics": "Domain report: costs, prices and economic claims.",
    "fact-check-engineering": "Domain report: the station table reconciled with the investment plan.",
    "fact-check-market-policy": "Domain report: market rules and policy claims.",
    "fact-check-evidence": "How the reconciliation was built, and how to recreate the source copies it used.",
    "audit-log": "The earlier adversarial audit and revision log, kept for the record.",
    "panel-astra": "Astra panel, three reviewers: rankings and reasoning.",
    "panel-argon": "Argon panel, four reviewers: rankings and reasoning.",
    "panel-fable": "Fable panel, one evaluator: rankings and reasoning.",
    "panel-brief": "The common brief every panel received.",
    "panel-claims": "Claims audit of the ten ideas.",
    "event-requirements": "What the event asks for, taken from the public brief.",
    "data-kit": "The Drenthe data kit: large-consumer demand profiles and how they were extracted.",
    "about-the-project": "What the project contains and how to run it locally.",
    "architecture": "How the site and its data pipeline are built.",
}

SECTION_LEADS = {
    "series": "Seven illustrated volumes that tell the research story in order. Read them on the web, or as print-ready PDFs.",
    "reports": "Longer reports. The technical report is the short version; the monographs and the dossier go deeper.",
    "evidence": "How the numbers were checked. The fact-check report comes first; the domain reports and the reconciliation back it up.",
    "panels": "How the ten hackathon ideas were weighed. Three panels voted separately, and their votes are never pooled.",
    "data": "The datasets behind the pages, their schemas, the figures and the data kit.",
    "about": "How the project is built and governed.",
}

# Dataset → schema (data/<file> → schemas/<file>); files without one say so.
SCHEMAS = {
    "enexis_hs_ms_stations_ip2026_matrix.csv": "stations-row.schema.json",
    "enexis_grootverbruikers_industrial_clusters.csv": "industrial-clusters-row.schema.json",
    "nl_provinces_pdok_cbs_2024.json": "provinces-geojson.schema.json",
    "enexis_v2_data_schema_and_lineage.json": "data-lineage.schema.json",
    "nl_grid_congestion_economics_and_solutions.json": "congestion-economics.schema.json",
    "powerup_drenthe_hackathon_tracks.json": "powerup-drenthe.schema.json",
    "powerup_winning_ideas.json": "winning-ideas.schema.json",
}
DATA_BLURBS = {
    "enexis_hs_ms_stations_ip2026_matrix.csv": "The core table: 119 Enexis HS/MS stations with deficits, scarcity status and flexibility needs.",
    "enexis_grootverbruikers_industrial_clusters.csv": "20 industrial clusters (authored), with demand and electrification estimates.",
    "nl_provinces_pdok_cbs_2024.json": "The 12 province outlines used by the maps.",
    "enexis_v2_data_schema_and_lineage.json": "The 65-column data dictionary and where each value comes from.",
    "nl_grid_congestion_economics_and_solutions.json": "Congestion costs, benchmarks and the solution catalogue.",
    "nl_energy_market_and_edsn.json": "Market actors, roles and market-share data.",
    "powerup_drenthe_hackathon_tracks.json": "The PowerUp Drenthe tracks, schedule and regional context.",
    "powerup_winning_ideas.json": "The ten hackathon ideas and their scoring inputs.",
    "fact_check_claims.json": "The 76-entry claim register from the fact check.",
    "hackathon_review_votes.json": "Astra panel votes (three reviewers).",
    "hackathon_review_votes_argon.json": "Argon panel votes (four reviewers).",
    "hackathon_review_votes_fable.json": "Fable panel votes (one evaluator).",
}
ABOUT_FILES = (
    ("QUALITY-GATES.md", "The twelve quality gates every change passes."),
    ("ACCESSIBILITY.md", "Accessibility commitments."),
    ("PRIVACY.md", "What the pages store, and what they never send."),
    ("SECURITY.md", "How to report a security issue."),
    ("THIRD_PARTY_NOTICES.md", "Third-party notices and licences."),
    ("CHANGELOG.md", "What changed, release by release."),
    ("ASSET_PROVENANCE.json", "SHA-256 provenance of every generated asset."),
    ("LICENSE", "The licence."),
)


def _size(path: Path) -> str:
    n = path.stat().st_size
    return f"{n / 1048576:.1f} MB" if n >= 1048576 else f"{max(1, round(n / 1024))} KB"


def _slugify(text: str) -> str:
    """GitHub-style heading anchors, so in-document links keep working."""
    text = re.sub(r"<[^>]+>", "", html.unescape(text)).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return re.sub(r" ", "-", text)


# What the published site contains (mirrors scripts/build_pages_site.mjs and scripts/dev_server.mjs; the site
# builder's link check catches any drift). Links to anything else (code, tests, folders) become plain text.
PUBLIC_DIRS = {"assets", "data", "docs", "pages", "schemas", "hackathon-idea-prep", "hackathon-solution-draft"}
UNPUBLISHED = ("docs/ui-review/", "docs/fact-check/rendered/", "hackathon-idea-prep/qa/", "hackathon-idea-prep/template.html")
NOT_PUBLIC_ROOT = {"AGENTS.md", "server.py", "package.json", "package-lock.json", "pyproject.toml"}
GIT_IGNORED = ("docs/fact-check/evidence/ip2026.pdf", "docs/fact-check/evidence/ip2026.txt", "docs/fact-check/evidence/ip2026-p127.png")


def _published(target: str) -> bool:
    """Whether a repo-relative path is a file a reader can open on the published site."""
    parts = target.split("/")
    if not (ROOT / target).is_file() or any(p.startswith(".") or p in ("tests", "node_modules") for p in parts):
        return False
    if target.endswith((".py", ".mjs")) or target.startswith(UNPUBLISHED) or target in GIT_IGNORED:
        return False
    return target not in NOT_PUBLIC_ROOT if len(parts) == 1 else parts[0] in PUBLIC_DIRS


def _link_target(href: str, source: str) -> str | None:
    """Where a relative link in `source` points, as a repo-relative path (None if it leaves the repo)."""
    path = posixpath.normpath(posixpath.join(posixpath.dirname(source), href))
    return None if path.startswith("..") else path


def _rewrite_links(body: str, source: str) -> str:
    """Point Markdown links at web versions, resolve relative files, and name restricted hosts."""
    def anchor(match: re.Match) -> str:
        href, label = html.unescape(match.group(1)), match.group(2)
        if href.startswith(("http://", "https://")):
            name = restricted_link_name(href)
            if name:
                # Say whose document it is: "September bulletin (GOPACS)"; a bare URL becomes just the name.
                plain = re.sub(r"<[^>]+>", "", label)
                if plain.startswith(("http://", "https://", "www.")):
                    label = html.escape(name)
                elif name.lower() not in plain.lower():
                    label = f"{label} ({html.escape(name)})"
                return (f'<span class="source-named" title="{html.escape(NAMED_SOURCE_TITLE)}">{label}</span>')
            return f'<a href="{html.escape(href, quote=True)}" rel="noopener" target="_blank">{label}</a>'
        if href.startswith(("#", "mailto:")):
            return f'<a href="{html.escape(href, quote=True)}">{label}</a>'
        path, _, frag = href.partition("#")
        target = _link_target(path, source)
        if target is None:
            return label
        frag = f"#{frag}" if frag else ""
        doc = next((d for d in site_nav.READ_DOCS if d["source"] == target), None)
        if doc:
            return f'<a href="{doc["slug"]}.html{frag}">{label}</a>'
        if not _published(target):
            return label
        return f'<a href="{READ_PREFIX}{html.escape(target, quote=True)}{frag}">{label}</a>'
    return re.sub(r"<a href='([^']*)'>(.*?)</a>", anchor, body)


def markdown_to_html(md: str, source: str) -> tuple[str, str, list[tuple[str, str]]]:
    """(title, body HTML, [(anchor, h2 text)]) for one Markdown document."""
    lines = md.splitlines()
    out: list[str] = []
    toc: list[tuple[str, str]] = []
    title = posixpath.basename(source)
    used: dict[str, int] = {}
    i, n = 0, len(lines)

    def heading(level: int, text: str) -> None:
        nonlocal title
        inner = _format_inline(text)
        slug = _slugify(inner) or f"section-{len(used) + 1}"
        if slug in used:
            used[slug] += 1
            slug = f"{slug}-{used[slug]}"
        else:
            used[slug] = 0
        if level == 1 and title == posixpath.basename(source):
            title = re.sub(r"<[^>]+>", "", html.unescape(inner)).strip()
        if level == 2:
            toc.append((slug, inner))
        out.append(f'<h{level} id="{slug}">{inner}</h{level}>')

    while i < n:
        stripped = lines[i].strip()
        if not stripped or stripped.startswith("<!--"):
            i += 1
            continue
        if stripped.startswith("```"):
            i += 1
            code: list[str] = []
            while i < n and not lines[i].strip().startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            out.append(f"<pre><code>{html.escape(chr(10).join(code))}</code></pre>")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            heading(len(m.group(1)), m.group(2).strip())
            i += 1
            continue
        if re.fullmatch(r"-{3,}|\*{3,}", stripped):
            out.append("<hr>")
            i += 1
            continue
        if stripped == "$$":
            i += 1
            math: list[str] = []
            while i < n and lines[i].strip() != "$$":
                ln = lines[i].strip()
                if ln and ln not in (r"\begin{aligned}", r"\end{aligned}"):
                    ln = re.sub(r"\\\\\s*$", "", ln)
                    math.append(_latex_to_html(re.sub(r"&\s*(=|\\le|\\ge|\\approx|\\equiv|\\to)", r"\1", ln)))
                i += 1
            i += 1
            out.append(f'<div class="math-display">{"<br>".join(math)}</div>')
            continue
        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            out.append(f'<div class="math-display">{_latex_to_html(stripped[2:-2])}</div>')
            i += 1
            continue
        img = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", stripped)
        if img:
            target = _link_target(img.group(2), source)
            if target and (ROOT / target).exists():
                out.append(f'<figure class="read-fig"><img src="{READ_PREFIX}{html.escape(target, quote=True)}" alt="{html.escape(img.group(1), quote=True)}" loading="lazy">'
                           f"<figcaption>{_format_inline(img.group(1))}</figcaption></figure>")
            i += 1
            continue
        if stripped.startswith(">"):
            quote: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip())
                i += 1
            alert = re.match(r"^\[!(IMPORTANT|NOTE|TIP|WARNING|CAUTION)\]\s*(.*)$", quote[0])
            if alert:
                kind = alert.group(1).lower()
                body = "<br>".join(_format_inline(x) for x in [alert.group(2)] + quote[1:] if x)
                out.append(f'<div class="callout callout-{kind}"><p class="callout-title">{kind.title()}</p><p>{body}</p></div>')
            else:
                out.append(f"<blockquote><p>{'<br>'.join(_format_inline(x) for x in quote if x)}</p></blockquote>")
            continue
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            head = _split_md_row(lines[i])
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(_split_md_row(lines[i]))
                i += 1
            th = "".join(f'<th scope="col">{_format_inline(h)}</th>' for h in head)
            trs = "".join("<tr>" + "".join(f"<td>{_format_inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="table-scroll" tabindex="0" role="region" aria-label="Table"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
            continue
        if re.match(r"^([-*+]|\d+\.)\s+", stripped):
            ordered = bool(re.match(r"^\d+\.\s+", stripped))
            items: list[str] = []
            while i < n and re.match(r"^\s*([-*+]|\d+\.)\s+", lines[i]):
                if re.match(r"^\s{2,}([-*+]|\d+\.)\s+", lines[i]) and items:
                    sub = []
                    while i < n and re.match(r"^\s{2,}([-*+]|\d+\.)\s+", lines[i]):
                        sub.append(f"<li>{_format_inline(re.sub(r'^\s*([-*+]|\d+\.)\s+', '', lines[i]).strip())}</li>")
                        i += 1
                    items[-1] = items[-1][:-5] + f"<ul>{''.join(sub)}</ul></li>"
                    continue
                if bool(re.match(r"^\s*\d+\.\s+", lines[i])) != ordered:
                    break
                items.append(f"<li>{_format_inline(re.sub(r'^\s*([-*+]|\d+\.)\s+', '', lines[i]).strip())}</li>")
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue
        para = [stripped]
        i += 1
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4}\s|>|\||!\[|```|\$\$|-{3,}$|\s*([-*+]|\d+\.)\s+)", lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{_format_inline(' '.join(para))}</p>")

    return title, _rewrite_links("\n".join(out), source), toc


# Reading styles on the navigation's colour tokens, so these pages follow the visitor's light or dark scheme.
READ_CSS = """
body.lib-page { margin: 0; background: var(--sitenav-bg); color: var(--sitenav-fg); font: 16px/1.65 var(--sitenav-font); }
.lib-main { max-width: 1120px; margin: 0 auto; padding: 24px 20px 64px; }
.lib-main a { color: var(--sitenav-accent); text-underline-offset: 3px; }
.lib-main :is(h1, h2, h3) { line-height: 1.25; text-wrap: pretty; }
.lib-intro h1 { font-size: clamp(30px, 4vw, 42px); margin: 8px 0 10px; }
.lib-intro p { max-width: 70ch; color: var(--sitenav-muted); font-size: 17px; }
.lib-jump { display: flex; flex-wrap: wrap; gap: 0 22px; margin: 14px 0 8px; }
.lib-jump a, .lib-actions a, .read-nav a { display: inline-flex; align-items: center; min-height: 44px; }
.lib-section { margin-top: 44px; scroll-margin-top: 88px; }
.lib-section h2 { font-size: 24px; margin: 0 0 6px; }
.lib-lead { color: var(--sitenav-muted); max-width: 72ch; margin: 0 0 16px; }
.lib-grid { display: grid; gap: 14px; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); }
.lib-card { background: var(--sitenav-surface); border: 1px solid var(--sitenav-line); border-radius: 14px; padding: 16px 18px; }
.lib-card h3 { font-size: 17px; margin: 0 0 6px; }
.lib-meta { color: var(--sitenav-muted); margin: 0 0 6px; font-size: 15px; }
.lib-actions { margin: 0; display: flex; flex-wrap: wrap; column-gap: 18px; }
.lib-sub { margin: 28px 0 12px; font-size: 19px; }
.lib-more { margin: 12px 0; } .lib-more summary { cursor: pointer; min-height: 44px; display: flex; align-items: center; color: var(--sitenav-accent); }
.lib-figures { display: grid; gap: 14px; grid-template-columns: repeat(auto-fill, minmax(min(100%, 240px), 1fr)); }
.lib-figures figure { margin: 0; background: var(--sitenav-surface); border: 1px solid var(--sitenav-line); border-radius: 12px; padding: 10px; }
.lib-figures img { width: 100%; height: 150px; object-fit: contain; background: #fff; border-radius: 8px; }
.lib-figures figcaption { font-size: 13px; color: var(--sitenav-muted); margin-top: 8px; }
.badge-history { display: inline-block; font-size: 12px; font-weight: 600; padding: 1px 8px; border-radius: 999px; background: var(--sitenav-hover); color: var(--sitenav-muted); vertical-align: middle; }
.table-scroll { overflow-x: auto; margin: 16px 0; }
.lib-main table { border-collapse: collapse; width: 100%; font-size: 15px; }
.lib-main :is(th, td) { border-bottom: 1px solid var(--sitenav-line); padding: 8px 10px; text-align: start; vertical-align: top; }
.lib-main thead th { color: var(--sitenav-muted); font-weight: 600; }
.read-doc { max-width: 76ch; margin: 0 auto; }
.read-doc h1 { font-size: clamp(28px, 3.6vw, 38px); margin: 16px 0 12px; }
.read-doc h2 { font-size: 23px; margin: 40px 0 10px; scroll-margin-top: 88px; }
.read-doc h3 { font-size: 19px; margin: 28px 0 8px; scroll-margin-top: 88px; }
.read-doc .table-scroll { max-width: none; }
.read-meta { color: var(--sitenav-muted); font-size: 15px; border-bottom: 1px solid var(--sitenav-line); padding-bottom: 12px; }
.read-toc { background: var(--sitenav-surface); border: 1px solid var(--sitenav-line); border-radius: 12px; padding: 4px 18px 10px; margin: 18px 0 8px; }
.read-toc h2 { font-size: 15px; margin: 12px 0 4px; text-transform: uppercase; letter-spacing: .06em; color: var(--sitenav-muted); }
.read-toc ul { margin: 0; padding: 0; list-style: none; } .read-toc li { margin: 4px 0; }
.read-doc code { font-size: .92em; background: var(--sitenav-hover); padding: 1px 5px; border-radius: 5px; overflow-wrap: anywhere; }
.read-doc pre { background: var(--sitenav-surface); border: 1px solid var(--sitenav-line); border-radius: 10px; padding: 12px 14px; overflow-x: auto; }
.read-doc pre code { background: none; padding: 0; }
.read-doc blockquote { margin: 16px 0; padding: 4px 16px; border-inline-start: 3px solid var(--sitenav-line); color: var(--sitenav-muted); }
.read-doc .callout { margin: 16px 0; padding: 10px 16px; border-radius: 10px; border-inline-start: 4px solid var(--sitenav-accent); background: var(--sitenav-soft); }
.read-doc .callout-warning, .read-doc .callout-caution { border-inline-start-color: #b45309; }
.read-doc .callout-title { margin: 0; font-weight: 700; font-size: 14px; }
.read-doc .math-display { overflow-x: auto; padding: 8px 0; text-align: center; }
.read-fig { margin: 22px 0; } .read-fig img { width: 100%; height: auto; background: #fff; border-radius: 10px; border: 1px solid var(--sitenav-line); }
.read-fig figcaption { font-size: 14px; color: var(--sitenav-muted); margin-top: 6px; }
.source-named { cursor: help; border-bottom: 1px dotted currentColor; }
.read-nav { max-width: 76ch; margin: 40px auto 0; display: flex; flex-wrap: wrap; gap: 4px 22px; border-top: 1px solid var(--sitenav-line); padding-top: 14px; }
.read-nav a { color: var(--sitenav-accent); }
@media print { .lib-jump, .read-nav, .read-toc { display: none; } body.lib-page { background: #fff; color: #000; } }
"""


def _shell(page_id: str, title: str, body: str, prefix: str, crumb: str | None) -> str:
    """A complete page: the UI session's page_shell when it provides one, else header, bar, body and Next card."""
    import site_nav_ui  # the UI session's renderer
    if hasattr(site_nav_ui, "page_shell"):
        return site_nav_ui.page_shell(page_id, prefix, title, body, crumb=crumb)
    header = site_nav_ui.render(page_id, prefix, "en", "full", title_lang="nl", scheme="auto", current_label=crumb)
    bar = site_nav_ui.render_bar(page_id, prefix, "en", scheme="auto", current_label=crumb)
    nxt = site_nav_ui.render_next("library", prefix, "en", scheme="auto") if crumb is None else ""
    head = (f'<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{html.escape(title)} · Grid Congestion NL</title>\n<style>{site_nav_ui.SITE_NAV_CSS}{READ_CSS}</style>')
    return (f'<!DOCTYPE html>\n<html lang="en" class="sitenav-auto">\n<head>\n{head}\n</head>\n<body class="lib-page">\n'
            f'{header}\n{bar}\n<main id="main" class="lib-main">\n{body}\n{nxt}\n</main>\n</body>\n</html>\n')


def build_read_page(doc: dict, siblings: list[dict]) -> tuple[str, str]:
    source = doc["source"]
    title, body, toc = markdown_to_html((ROOT / source).read_text(encoding="utf-8"), source)
    history = '<span class="badge-history">History</span> ' if doc.get("history") else ""
    meta = (f'<p class="read-meta">{history}{html.escape(BLURBS.get(doc["slug"], ""))} '
            f'<a href="{READ_PREFIX}{html.escape(source, quote=True)}">Raw Markdown</a></p>')
    contents = ""
    if len(toc) >= 4:
        contents = ('<nav class="read-toc" aria-label="Contents"><h2>Contents</h2><ul>'
                    + "".join(f'<li><a href="#{slug}">{text}</a></li>' for slug, text in toc) + "</ul></nav>")
    # The title comes first; the description and contents follow it.
    first = re.match(r"\s*(<h1\b[^>]*>.*?</h1>)", body, re.S)
    heading, body = (first.group(1), body[first.end():]) if first else (f"<h1>{html.escape(title)}</h1>", body)
    at = siblings.index(doc)
    prev_doc = siblings[at - 1] if at > 0 else None
    next_doc = siblings[at + 1] if at + 1 < len(siblings) else None
    nav_items = ['<a class="read-nav-back" href="../library.html">Back to the Library</a>']
    if prev_doc:
        nav_items.append(f'<a rel="prev" href="{prev_doc["slug"]}.html">Previous: {html.escape(_doc_title(prev_doc))}</a>')
    if next_doc:
        nav_items.append(f'<a rel="next" href="{next_doc["slug"]}.html">Next: {html.escape(_doc_title(next_doc))}</a>')
    article = (f'<article class="read-doc">{heading}{meta}{contents}{body}</article>'
               f'<nav class="read-nav" aria-label="Continue reading">{"".join(nav_items)}</nav>')
    # A document page sits in the Library chapter; the crumb (its title) tells the shell it is not the Library itself.
    return title, _shell("library", title, article, READ_PREFIX, crumb=title)


_TITLES: dict[str, str] = {}


def _doc_title(doc: dict) -> str:
    if doc["slug"] not in _TITLES:
        for line in (ROOT / doc["source"]).read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                _TITLES[doc["slug"]] = re.sub(r"[`*]", "", line[2:]).strip()
                break
        else:
            _TITLES[doc["slug"]] = posixpath.basename(doc["source"])
    return _TITLES[doc["slug"]]


def _figures() -> list[tuple[str, str, str]]:
    """(svg path, caption, volume slug) for every figure embedded in the reading series."""
    figs = []
    for doc in (d for d in site_nav.READ_DOCS if d["section"] == "series"):
        text = (ROOT / doc["source"]).read_text(encoding="utf-8")
        for caption, rel in re.findall(r"!\[([^\]]+)\]\(([^)\s]+\.svg)\)", text):
            target = _link_target(rel, doc["source"])
            if target and (ROOT / target).exists():
                figs.append((target, caption, doc["slug"]))
    return sorted(figs)


def _card(title: str, blurb: str, actions: list[str], extra: str = "") -> str:
    return (f'<article class="lib-card"><h3>{title}</h3><p class="lib-meta">{blurb}</p>{extra}'
            f'<p class="lib-actions">{"".join(actions)}</p></article>')


def build_library_page() -> str:
    p = "../"
    sections = []
    for section in site_nav.LIBRARY_SECTIONS:
        sid = section["id"]
        docs = [d for d in site_nav.READ_DOCS if d["section"] == sid]
        cards = []
        for doc in docs:
            actions = [f'<a href="read/{doc["slug"]}.html">Read (web)</a>']
            pdf = (ROOT / doc["source"]).with_suffix(".pdf")
            if pdf.exists():
                rel_pdf = pdf.relative_to(ROOT).as_posix()
                actions.append(f'<a href="{p}{rel_pdf}">Read (PDF, {_size(pdf)})</a>')
            actions.append(f'<a href="{p}{doc["source"]}">Raw Markdown</a>')
            history = '<span class="badge-history">History</span> ' if doc.get("history") else ""
            cards.append(_card(f"{history}{html.escape(_doc_title(doc))}", html.escape(BLURBS.get(doc["slug"], "")), actions))
        extra = ""
        if sid == "evidence":
            claims = ROOT / "data/fact_check_claims.json"
            cards.append(_card("Claim register", "All 76 checked claims with their disposition and evidence.",
                               [f'<a href="{p}data/fact_check_claims.json">Data (JSON, {_size(claims)})</a>']))
        if sid == "panels":
            ballots = sorted((ROOT / "docs/fact-check/hackathon").rglob("*.json"))
            links = [f'<a href="{p}{b.relative_to(ROOT).as_posix()}">{html.escape(b.relative_to(ROOT / "docs/fact-check/hackathon").as_posix())}</a>' for b in ballots]
            extra = (f'<details class="lib-more"><summary>Raw ballots and assessments ({len(links)} JSON files)</summary>'
                     f'<p class="lib-actions">{"".join(links)}</p></details>')
        if sid == "data":
            rows = []
            for f in sorted((ROOT / "data").iterdir()):
                if f.suffix not in (".csv", ".json"):
                    continue
                schema = SCHEMAS.get(f.name)
                schema_link = f'<a href="{p}schemas/{schema}">Schema (JSON)</a>' if schema else "No schema"
                fmt = "CSV" if f.suffix == ".csv" else "JSON"
                rows.append(f'<tr><th scope="row"><a href="{p}data/{f.name}">{html.escape(f.name)}</a></th>'
                            f'<td>{html.escape(DATA_BLURBS.get(f.name, ""))}</td><td>{fmt}, {_size(f)}</td><td>{schema_link}</td></tr>')
            kit = ROOT / "hackathon-idea-prep/kit/gv_drenthe_summary.json"
            rows.append(f'<tr><th scope="row"><a href="{p}hackathon-idea-prep/kit/gv_drenthe_summary.json">gv_drenthe_summary.json</a></th>'
                        f'<td>Drenthe large-consumer demand summary (data kit).</td><td>JSON, {_size(kit)}</td><td>No schema</td></tr>')
            extra += ('<div class="table-scroll" tabindex="0" role="region" aria-label="Datasets"><table class="lib-data"><thead><tr>'
                      '<th scope="col">File</th><th scope="col">What it holds</th><th scope="col">Format</th><th scope="col">Schema</th>'
                      f'</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')
            figs = "".join(
                f'<figure><a href="{p}{svg}"><img src="{p}{svg}" alt="" loading="lazy"></a>'
                f'<figcaption>{html.escape(caption)} <a href="read/{vol}.html">In the volume</a></figcaption></figure>'
                for svg, caption, vol in _figures())
            extra += f'<h3 class="lib-sub">Figures</h3><div class="lib-figures">{figs}</div>'
            extra += ('<p class="lib-actions"><a href="../assets/enexis_congestion_map_inline_widget.html">Map widget (embeddable)</a></p>')
        if sid == "about":
            for name, blurb in ABOUT_FILES:
                path = ROOT / name
                if path.exists():
                    kind = "Raw Markdown" if name.endswith(".md") else ("Data (JSON)" if name.endswith(".json") else "Text")
                    cards.append(_card(html.escape(name), html.escape(blurb), [f'<a href="{p}{name}">{kind}</a>']))
        heading = html.escape(section["label"]["en"])
        sections.append(
            f'<section class="lib-section" id="{sid}" aria-labelledby="lib-{sid}"><h2 id="lib-{sid}">{heading}</h2>'
            f'<p class="lib-lead">{html.escape(SECTION_LEADS[sid])}</p>{extra if sid != "data" else ""}'
            f'<div class="lib-grid">{"".join(cards)}</div>{extra if sid == "data" else ""}</section>')
    jump = "".join(f'<a href="#{s["id"]}">{html.escape(s["label"]["en"])}</a>' for s in site_nav.LIBRARY_SECTIONS)
    body = ('<header class="lib-intro"><h1>Library</h1>'
            '<p>Every document, dataset and figure behind the numbers on this site. '
            '"Read (web)" opens a document here; the PDFs are for print; "Raw Markdown" is the source each page is built from.</p>'
            f'<nav class="lib-jump" aria-label="Library sections">{jump}</nav></header>' + "".join(sections))
    return _shell("library", "Library", body, p, crumb=None)


def build_library() -> list[Path]:
    """Write pages/library.html and pages/read/*.html; returns the files written."""
    READ_DIR.mkdir(parents=True, exist_ok=True)
    written = []
    for doc in site_nav.READ_DOCS:
        siblings = [d for d in site_nav.READ_DOCS if d["section"] == doc["section"]]
        _, page = build_read_page(doc, siblings)
        out = READ_DIR / f"{doc['slug']}.html"
        out.write_bytes(page.encode("utf-8"))
        written.append(out)
    expected = {f"{d['slug']}.html" for d in site_nav.READ_DOCS}
    for stale in READ_DIR.glob("*.html"):
        if stale.name not in expected:
            stale.unlink()
    LIBRARY.write_bytes(build_library_page().encode("utf-8"))
    written.append(LIBRARY)
    return written


if __name__ == "__main__":
    for path in build_library():
        print(path.relative_to(ROOT).as_posix())
