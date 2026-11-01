"""Build the standalone preparation guide from preserved evidence and authored copy."""
from __future__ import annotations

import csv
import hashlib
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "src"))
from link_policy import NAMED_SOURCE_TITLE, restricted_link_name  # noqa: E402  (one list for every page)
PREFIX = "hackathon-idea-prep/"
PANELS = {"astra": "", "argon": "_argon", "fable": "_fable"}
LABELS = {"astra": "Astra · 3 ultra reviewers", "argon": "Argon · 4 High reviewers", "fable": "Fable · 1 High evaluator"}


def esc(value):
    return html.escape(str(value), quote=True)


def prose(value):
    return re.sub(r"\[(S\d\d|R\d\d)\]", lambda m: f'<a href="#ref-{m[1]}" data-reference="{m[1]}">[{m[1]}]</a>', esc(value))


def paragraphs(values):
    return "".join(f"<p>{prose(v)}</p>" for v in values)


def bullets(values):
    return "<ul>" + "".join(f"<li>{prose(v)}</li>" for v in values) + "</ul>"


def table(headers, rows, label, css="input-table"):
    head = ''.join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body = []
    for row in rows:
        cells = []
        for index, value in enumerate(row):
            tag = 'th' if index == 0 else 'td'
            scope = ' scope="row"' if index == 0 else ''
            cells.append(f'<{tag}{scope}>{prose(value)}</{tag}>')
        body.append('<tr>' + ''.join(cells) + '</tr>')
    return (f'<div class="table-scroll" tabindex="0" role="region" aria-label="{esc(label)}">'
            f'<table class="{css}"><caption class="sr-only">{esc(label)}</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>' + ''.join(body) + '</tbody></table></div>')


def section(slug, key, number, title, body):
    return f'<section class="content-section" id="{slug}-{key}"><div class="section-title"><span>{number}</span><h3>{title}</h3></div>{body}</section>'


def range_control(key, label, value, minimum, maximum, suffix, hint, step=1):
    return f'<div class="control"><label class="control-label" for="{key}">{label}<output id="{key}-value" for="{key}">{value}{suffix}</output></label><input type="range" id="{key}" min="{minimum}" max="{maximum}" step="{step}" value="{value}" aria-describedby="{key}-hint"><span class="hint" id="{key}-hint">{hint}</span></div>'


def workshop(slug):
    if slug == "buurtsynergie":
        body = '<div class="control-grid"><div class="control"><label for="hub-scenario" class="control-label">Company schedules</label><select id="hub-scenario"><option value="complementary">Different daily patterns</option><option value="synchronized">Synchronized peaks · counterexample</option></select></div><div class="control"><label for="hub-allocation" class="control-label">Split the group’s kW-max charge</label><select id="hub-allocation"><option value="energy">By daily energy share</option><option value="peak">By contribution at the group peak</option></select></div>'
        body += range_control("hub-cap", "Assumed group limit", 160, 40, 260, " kW", "Scenario boundary only; no transport entitlement.", 5)
        body += range_control("hub-shift", "Move the charging block", 50, 0, 100, "%", "From 10:00–14:00 to 00:00–04:00. Availability is assumed.", 5)
        body += '<div class="control control-rate"><label for="hub-rate" class="control-label">kW-max rate, € per kW per month (from the official tariff sheet)</label><input type="number" id="hub-rate" min="0" step="0.01" inputmode="decimal" placeholder="No rate entered" aria-describedby="hub-rate-hint"><span class="hint" id="hub-rate-hint">Empty by default: the guide supplies no tariff. Shares show as percentages until you enter a rate.</span></div>'
        body += '</div><div id="hub-results" class="metrics" aria-live="polite" aria-atomic="true"></div><div class="plot-wrap"><div class="legend"><span class="original">Original group load</span><span>After the shift</span><span class="cap">Assumed limit</span></div><div id="hub-chart"></div></div><p id="hub-note" class="result-message"></p>'
        body += '<div class="table-scroll" tabindex="0" role="region" aria-label="Illustrative kW-max charge allocation"><table><caption>The group’s kW-max charge · two allocation conventions</caption><thead><tr><th scope="col">Company</th><th scope="col">Daily energy</th><th scope="col">Share</th><th scope="col">Allocated charge</th></tr></thead><tbody id="hub-allocation-body"></tbody></table></div><p class="model-caption">Each profile contains 96 quarter-hour average power values. Energy = sum(kW × 0.25 h). The shift preserves each company’s daily energy. The charge is the group peak times the rate you enter, assuming this day sets the month’s peak; no tariff, saving or uniquely fair allocation is implied.</p>'
        title = "Explore a shared day"
    elif slug == "don-kompas":
        body = '<div class="control-grid">' + range_control("plan-budget", "Planning effort budget", 60, 0, 120, " h", "Authored crew effort, separate from the hackathon build time.") + range_control("plan-weight", "Societal-value emphasis", 65, 0, 100, "%", "The remaining weight goes to readiness. Scores are preferences, not measured benefits.", 5) + '</div>'
        body += '<label class="checkbox-label"><input type="checkbox" id="plan-unknown">Assume package E’s unresolved prerequisite is satisfied</label><div id="plan-results" class="portfolio-result" aria-live="polite" aria-atomic="true"></div><div class="table-scroll" tabindex="0" role="region" aria-label="Authored planning packages"><table class="packages-table"><caption>Five authored packages · scores on a 0–10 scale</caption><thead><tr><th scope="col">Package</th><th scope="col">Hours</th><th scope="col">Societal value</th><th scope="col">Readiness</th><th scope="col">Prerequisite</th><th scope="col">Result</th></tr></thead><tbody id="plan-package-body"></tbody></table></div><p id="plan-note" class="result-message"></p><p class="model-caption">Score per package = societal weight × societal-value score + remaining weight × readiness score. Portfolio scores add; ties favor fewer hours, then package ID order. This small model is exhaustive, but its assumptions are illustrative.</p>'
        title = "Make the tradeoff visible"
    else:
        body = '<div class="control"><label for="station-select" class="control-label">Explore a published planning record</label><select id="station-select"><option value="HGV">HGV · Hoogeveen</option><option value="ZLH">ZLH · Zwolle Hessenweg</option><option value="MSKZ">MSKZ · Musselkanaal</option></select></div><dl id="station-facts" class="station-facts"></dl><div id="station-context" class="station-note"></div><p class="model-caption">Planning values from the reconciled IP2026 extract [<a href="#ref-S03" data-reference="S03">S03</a>]. Demand and generation remain separate. A planned year is not proof of commissioning.</p>'
        body += '<h4>Same annual energy. Different investigation.</h4><div class="chronology"><div><span class="small-label">SYNTHETIC CASE A</span><strong>250 events × 4 hours</strong><p>At 1 MW each: 1,000 MWh. Repeated short events; recovery windows still need investigation.</p></div><div><span class="small-label">SYNTHETIC CASE B</span><strong>1 event × 1,000 hours</strong><p>At 1 MW: also 1,000 MWh. One long event; a fundamentally different operating problem.</p></div></div><p>Neither case is a reconstruction of this station. Annual totals alone cannot choose a storage duration or technology.</p><h4>What should the next investigation obtain?</h4><p class="hint">These selections are requests, not evidence already obtained.</p>'
        for key, label in [("chronology", "Event chronology, duration and recovery windows"), ("topology", "Electrical topology, flows and contingencies"), ("contracts", "Connection limits and applicable operating agreements"), ("flexibility", "Candidate-asset availability and service constraints")]:
            body += f'<label class="checkbox-label"><input type="checkbox" name="investigation" value="{key}" checked>{label}</label>'
        title = "Build an investigation passport"
    return f'<div class="workshop"><div class="workshop-head"><h4>{title}</h4><span class="tag">Interactive worked example</span></div><div class="workshop-body">{body}<button type="button" class="button" data-export="{slug}">Download this example · JSON <span aria-hidden="true">↗</span></button></div></div>'


PLAIN_NOTE = ("This text follows most ASD-STE100 rules: short sentences, simple words and one instruction in each step. "
              "Technical names and some project terms stay unchanged. It is not a certified STE text.")


def plain_summary(idea):
    """Closed-by-default simple explanation near the top of a deep dive."""
    plain = idea["plain"]
    minutes = max(1, round(len(" ".join(sum(plain.values(), [])).split()) / 200))
    blocks = [("What it is", f'<p>{prose(" ".join(plain["what"]))}</p>'),
              ("How to use the demo", '<ol>' + ''.join(f'<li>{prose(step)}</li>' for step in plain["steps"]) + '</ol>'),
              ("What the demo must show", bullets(plain["rules"])),
              ("What the demo does not do", bullets(plain["limits"])),
              ("What the reviewers said", f'<p>{prose(" ".join(plain["reviews"]))}</p>')]
    body = ''.join(f'<div class="plain-block"><h3 class="plain-heading">{title}</h3>{content}</div>' for title, content in blocks)
    return (f'<details class="plain-summary" id="{idea["slug"]}-plain"><summary><span class="small-label">Simple explanation · ASD-STE100 style</span>'
            f'<span class="plain-summary-title">Read {esc(idea["name"])} in simple technical English <span class="plain-time">· about {minutes} min</span></span></summary>'
            f'<div class="plain-summary-body">{body}<p class="plain-note">{PLAIN_NOTE}</p></div></details>')


THEMES = {"buurtsynergie": "theme-green", "don-kompas": "theme-ochre", "maatregelpaspoort": "theme-blue"}
ICON_ATTRS = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"'
ICONS = {
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M4 12h15M13 6l6 6-6 6"/>',
    "flag": '<path d="M5 21V4h11l-2 4 2 4H5"/>',
    "shield": '<path d="M12 3l7 3v5c0 5-3.5 8.5-7 10-3.5-1.5-7-5-7-10V6z"/>',
    "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    "buurtsynergie": '<path d="M3 20h18M6 20v-6M10 20V9M14 20v-8M18 20v-5"/><path d="M3 5h18" stroke-dasharray="2 3"/>',
    "don-kompas": '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 6h7M6 8.5v7M8 8l8 8"/>',
    "maatregelpaspoort": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.5"/><path d="M14 10h4M14 14h4M6.5 16h5"/>',
    "references": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h5"/>',
}
# Cover illustrations show each idea's mechanism; they carry no data values.
MOTIFS = {
    "buurtsynergie": ("four company load curves under one assumed shared limit",
                      '<line class="m-axis" x1="16" y1="168" x2="304" y2="168"/><line class="m-cap" x1="16" y1="44" x2="304" y2="44"/>'
                      '<text class="m-label" x="304" y="34" text-anchor="end">assumed limit</text>'
                      '<path class="m-line m-1" d="M16 142C60 138 80 98 112 102S170 148 200 130 260 88 304 112"/>'
                      '<path class="m-line m-2" d="M16 126C46 112 92 66 136 84S206 122 248 104 290 70 304 76"/>'
                      '<path class="m-line m-3" d="M16 152C80 152 120 134 164 114S240 140 304 138"/>'
                      '<path class="m-line m-4" d="M16 114C60 120 104 112 148 68S230 94 304 92"/>'),
    "don-kompas": ("five work packages; B needs A, D needs C, and E waits on an unresolved condition",
                   '<defs><marker id="don-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="m-arrowhead" d="M0 1L9 5 0 9z"/></marker></defs>'
                   '<line class="m-edge" x1="86" y1="56" x2="145" y2="56" marker-end="url(#don-arrow)"/><line class="m-edge" x1="86" y1="136" x2="145" y2="136" marker-end="url(#don-arrow)"/>'
                   '<circle class="m-node" cx="60" cy="56" r="24"/><text class="m-text" x="60" y="56">A</text>'
                   '<circle class="m-node" cx="172" cy="56" r="24"/><text class="m-text" x="172" y="56">B</text>'
                   '<circle class="m-node" cx="60" cy="136" r="24"/><text class="m-text" x="60" y="136">C</text>'
                   '<circle class="m-node" cx="172" cy="136" r="24"/><text class="m-text" x="172" y="136">D</text>'
                   '<rect class="m-gate" x="234" y="60" width="72" height="72" rx="16"/><circle class="m-node m-open" cx="270" cy="96" r="24"/><text class="m-text" x="270" y="96">E</text>'
                   '<text class="m-label" x="270" y="152" text-anchor="middle">unresolved gate</text><text class="m-label" x="116" y="180" text-anchor="middle">B needs A · D needs C</text>'),
    "maatregelpaspoort": ("an evidence card with sourced fields and one missing field",
                          '<rect class="m-card" x="44" y="14" width="232" height="164" rx="14"/><path class="m-head" d="M44 28a14 14 0 0 1 14-14h204a14 14 0 0 1 14 14v20H44z"/>'
                          '<circle class="m-dot" cx="68" cy="31" r="8"/><rect class="m-bar m-light" x="86" y="25" width="104" height="11" rx="5.5"/>'
                          '<rect class="m-bar" x="64" y="64" width="136" height="10" rx="5"/><path class="m-tick" d="M232 69l5 5 10-11"/>'
                          '<rect class="m-bar" x="64" y="90" width="112" height="10" rx="5"/><path class="m-tick" d="M232 95l5 5 10-11"/>'
                          '<rect class="m-bar" x="64" y="116" width="150" height="10" rx="5"/><path class="m-tick" d="M232 121l5 5 10-11"/>'
                          '<rect class="m-missing" x="60" y="138" width="200" height="26" rx="7"/><text class="m-label" x="160" y="151" text-anchor="middle" dominant-baseline="central">missing: event chronology</text>'),
}


RANK_NOTE = 'Ranks are separate panel positions out of 10, never pooled. Confidence and dissent are in each deep dive.'


def icon(name, css="icon"):
    return f'<svg class="{css}" {ICON_ATTRS}>{ICONS[name]}</svg>'


def ballot(panel, idea_id):
    return next(row for row in panel["ideas"] if row["id"] == idea_id)


def idea_cards(content, panels, link):
    """Overview cards for the three ideas; `link(slug)` returns each card's link attributes."""
    cards = ''
    for idea in content["shortlist"]:
        slug = idea["slug"]
        ranks = ''.join(f'<span class="rank-chip"><span>{LABELS[key].split(" ·")[0]}</span><b>#{ballot(panel, idea["id"])["group_rank"]}</b></span>' for key, panel in panels.items())
        first = ' is-first' if idea["number"] == "01" else ''
        cards += (f'<a class="idea-card {THEMES[slug]}{first}" {link(slug)}>'
                  f'<span class="idea-card-top">{icon(slug, "idea-icon")}<span class="tag">{esc(idea["tag"])}</span></span>'
                  f'<span class="idea-meta">{esc(idea["number"])} · {esc(idea["id"])} · {esc(idea["track"])}</span>'
                  f'<span class="idea-name">{esc(idea["name"])}</span><span class="idea-line">{esc(idea["headline"])}</span>'
                  f'<span class="rank-row">{ranks}</span><span class="idea-open">Open the deep dive {icon("arrow")}</span></a>')
    return cards


def shortlist(content, panels):
    cards = idea_cards(content, panels, lambda slug: f'href="#{slug}" data-open-tab="{slug}"')
    return (f'<section class="wrap shortlist" aria-label="The three ideas at a glance"><div class="shortlist-grid">{cards}</div>'
            f'<p class="shortlist-foot">{RANK_NOTE}</p></section>')


DRAFTS = '../hackathon-solution-draft'


def draft_cards(content):
    """One card per idea linking its runnable demo and presentation in hackathon-solution-draft/."""
    cards = ''
    for idea in content["shortlist"]:
        slug, name = idea["slug"], esc(idea["name"])
        cards += (f'<li class="draft-card {THEMES[slug]}"><div class="draft-head">'
                  f'<span class="draft-top">{icon(slug, "idea-icon")}<span class="idea-meta">{esc(idea["number"])} · {esc(idea["track"])}</span></span>'
                  f'<h3 class="draft-name">{name}</h3></div><div class="draft-actions">'
                  f'<a class="button" href="{DRAFTS}/{slug}/index.html">Open the demo<span class="sr-only">, {name}</span></a>'
                  f'<a class="button secondary" href="{DRAFTS}/{slug}/presentation.html">Presentation<span class="sr-only">, {name}</span></a></div></li>')
    return cards


def dashboard(content, panels):
    """Separate entry page linking to the guide's four sections and the three solution drafts; it needs no script."""
    guide = '../hackathon-idea-prep.html'
    cards = idea_cards(content, panels, lambda slug: f'href="{guide}#{slug}"')
    primary = sum(1 for ref in content["references"] if ref["url"])
    reviews = len(content["references"]) - primary
    cards += (f'<a class="idea-card theme-slate" href="{guide}#references">'
              f'<span class="idea-card-top">{icon("references", "idea-icon")}<span class="tag">Evidence before confidence</span></span>'
              '<span class="idea-meta">04 · Sources &amp; review trail</span><span class="idea-name">References</span>'
              '<span class="idea-line">Know what supports the story.</span>'
              f'<span class="rank-row"><span class="rank-chip"><b>{primary}</b><span>primary sources</span></span><span class="rank-chip"><b>{reviews}</b><span>panel reviews</span></span></span>'
              f'<span class="idea-open">Open the references {icon("arrow")}</span></a>')
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Dashboard for the Hackathon Idea Prep guide and the solution drafts: BuurtSynergie, DON-Kompas, MaatregelPaspoort, the references, and each idea's demo and presentation.">
  <meta name="theme-color" content="#123e35">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self' data:; base-uri 'none'; form-action 'none'">
  <title>Dashboard · Hackathon Idea Prep</title>
  <link rel="icon" href="mark.svg" type="image/svg+xml">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header class="masthead wrap">
    <a class="wordmark" href="{guide}" aria-label="Hackathon Idea Prep guide"><img src="mark.svg" alt="" width="36" height="36"><span>HACKATHON<span class="wordmark-sub">IDEA PREP / DASHBOARD</span></span></a>
    <div class="masthead-meta"><span>POWERUP DRENTHE 2026</span><span>Public data · Expert team · 30 hours</span></div>
  </header>
  <main class="wrap dashboard">
    <p class="eyebrow">MAIN DASHBOARD</p>
    <h1>Three ideas and their evidence.</h1>
    <p class="intro-copy">Each card opens its section of the preparation guide. Each idea’s demo and presentation are further down.</p>
    <nav class="dash-grid" aria-label="Guide sections">{cards}</nav>
    <p class="shortlist-foot">{RANK_NOTE}</p>
    <section class="dash-drafts" aria-labelledby="drafts-title">
      <p class="eyebrow">SOLUTION DRAFTS</p>
      <h2 id="drafts-title">A working demo and a presentation for each idea.</h2>
      <p class="dash-section-copy">The presentations compute their numbers from the same model as the demos, and everything runs offline. The drafts were prepared before the event: until the organizers confirm that prepared work may be submitted, treat them as rehearsal material.</p>
      <ul class="draft-grid">{draft_cards(content)}</ul>
      <a class="draft-all" href="{DRAFTS}/index.html">See all three drafts on one page {icon("arrow")}</a>
    </section>
  </main>
  <footer class="wrap footer"><span>HACKATHON IDEA PREP</span><p>Evidence checked 30 October 2026. Public and synthetic inputs; no operational approval implied.</p><a href="README.md">About this guide</a></footer>
</body>
</html>
'''


def cover(idea):
    slug = idea["slug"]
    title, art = MOTIFS[slug]
    chips = ''.join(f'<li>{esc(chip)}</li>' for chip in idea["glance"])
    return (f'<header class="panel-cover"><div class="cover-text"><div class="panel-topline"><span class="cover-id">{icon(slug, "cover-icon")}{esc(idea["id"])} / {esc(idea["track"])}</span><span class="tag">{esc(idea["tag"])}</span></div>'
            f'<div class="panel-heading"><h2>{esc(idea["headline"])}</h2><p class="lead">{prose(idea["summary"])}</p></div>'
            f'<ul class="glance" aria-label="At a glance">{chips}</ul>'
            f'<div class="panel-actions"><a class="button" href="#{slug}-example">Try the worked example <span aria-hidden="true">↓</span></a><button class="button secondary" type="button" data-print>Print this deep dive</button></div></div>'
            f'<figure class="cover-art"><svg class="motif" viewBox="0 0 320 190" role="img" aria-label="Illustration: {esc(title)}">{art}</svg><figcaption>Illustration, not data</figcaption></figure></header>')


def vote_cards(idea, panels):
    cards = ''
    for key, panel in panels.items():
        row = ballot(panel, idea["id"])
        v, c = row["votes"], row["confidence"]
        confidence = str(c["min"]) if c["min"] == c["max"] else f'{c["min"]}–{c["max"]}'
        marks = ''.join(f'<i class="ballot {kind}"></i>' for kind in ("support", "conditional", "oppose") for _ in range(v[kind]))
        dots = ''.join('<i class="on"></i>' if i < c["min"] else '<i class="range"></i>' if i < c["max"] else '<i></i>' for i in range(5))
        cards += (f'<div class="vote"><span class="small-label">{LABELS[key]}</span><strong class="vote-rank"><span>Rank</span> {row["group_rank"]} <span>of 10</span></strong>'
                  f'<span class="ballots" aria-hidden="true">{marks}</span><p>{v["support"]} support · {v["conditional"]} conditional · {v["oppose"]} oppose</p>'
                  f'<span class="confidence" aria-hidden="true">{dots}</span><p>Confidence {confidence}/5 in the recommendation</p></div>')
    return f'<div class="vote-strip" role="group" aria-label="Separate panel votes">{cards}</div>'


def pipe_row(stage):
    if '→' not in stage:
        return f'<li><span class="pipe-out pipe-only">{esc(stage)}</span></li>'
    source, target = (part.strip() for part in stage.split('→', 1))
    return f'<li><span class="pipe-in">{esc(source)}</span>{icon("arrow", "pipe-arrow")}<span class="sr-only">leads to</span><span class="pipe-out">{esc(target)}</span></li>'


def role_card(text):
    name, _, detail = text.partition(': ')
    return f'<li>{icon("person")}<strong>{esc(name)}</strong><span>{prose(detail[:1].upper() + detail[1:])}</span></li>'


def plan_section(idea):
    segments, phases = '', ''
    for i, (window, focus, done) in enumerate(idea["plan"], 1):
        start, end = (int(n) for n in re.findall(r"\d+", window)[:2])
        kind = f'seg-{i} reserve' if i == len(idea["plan"]) else f'seg-{i}'
        segments += f'<span class="plan-seg span-{end - start} {kind}"><b>{esc(window)}</b></span>'
        phases += f'<li class="phase {kind}"><span class="phase-window">{esc(window)}</span><strong>{esc(focus)}</strong><p>{prose(done)}</p></li>'
    label = 'Thirty-hour plan: ' + '; '.join(f'{window} {focus}' for window, focus, _ in idea["plan"])
    return ('<p>Suggested plan for 3–4 experts combining energy, grid, web and data skills. This is a team plan, not the event’s official timetable. Public data is the baseline; extra event data is a bonus.</p>'
            f'<div class="plan-bar" role="img" aria-label="{esc(label)}">{segments}</div>'
            '<div class="plan-axis" aria-hidden="true"><span>0 h</span><span>10 h</span><span>20 h</span><span>30 h</span></div>'
            f'<ol class="phase-grid">{phases}</ol><h4>Divide the responsibility</h4><ul class="role-grid">' + ''.join(role_card(r) for r in idea["roles"]) + '</ul>')


def idea_panel(idea, panels):
    slug = idea["slug"]
    keys = [("decision", "The decision"), ("workflow", "Workflow & data"), ("example", "Worked example"), ("plan", "30-hour build"), ("proof", "Proof & limits"), ("pitch", "Pitch & questions")]
    contents = '<aside class="contents" aria-label="In this deep dive"><span class="small-label">IN THIS DEEP DIVE</span>' + ''.join(f'<a href="#{slug}-{key}"><span>{i:02d}</span>{label}</a>' for i, (key, label) in enumerate(keys, 1)) + '</aside>'
    problems = ''.join(f'<div class="problem-card"><span class="problem-number">{i:02d}</span><p>{prose(text)}</p></div>' for i, text in enumerate(idea["problem"], 1))
    decision = (f'<div class="decision-card"><span class="small-label">THE USER’S DECISION</span><blockquote>{prose(idea["decision"])}</blockquote><div class="decision-meta"><div><strong>Who it serves</strong>{prose(idea["audience"])}</div><div><strong>What you deliver</strong>{prose(idea["deliverable"])}</div></div></div>'
                f'<h4>The problem behind the decision</h4><div class="problem-grid">{problems}</div><div class="why-card"><h4>Why this makes the shortlist</h4><p>{prose(idea["why"])}</p></div>')
    journey = '<ol class="journey">' + ''.join(f'<li><span class="step-number">Step {i}</span><strong>{esc(title)}</strong><p>{prose(detail)}</p></li>' for i, (title, detail) in enumerate(idea["journey"], 1)) + '</ol>'
    inputs = ''.join(f'<div class="input-card"><h5>{esc(name)}</h5><p>{prose(shape)}</p><p class="input-boundary">{icon("shield")}<span><span class="small-label">Evidence boundary</span>{prose(limit)}</span></p></div>' for name, shape, limit in idea["inputs"])
    flow = (f'{journey}<h4>A small, inspectable architecture</h4><ol class="pipeline">' + ''.join(pipe_row(stage) for stage in idea["architecture"]) + '</ol>'
            f'<h4>Inputs and their boundaries</h4><div class="input-grid">{inputs}</div>')
    proof = ('<div class="proof-grid">'
             f'<div class="proof-col proof-must"><h4>{icon("check")}Try to falsify the demo</h4><ul class="check-list">' + ''.join(f'<li>{icon("check")}<span>{prose(p)}</span></li>' for p in idea["proofs"]) + '</ul></div>'
             f'<div class="proof-col proof-limits"><h4>{icon("shield")}Keep these boundaries visible</h4><ul class="check-list">' + ''.join(f'<li>{icon("shield")}<span>{prose(l)}</span></li>' for l in idea["limits"]) + '</ul></div></div>'
             f'<div class="gate-card">{icon("flag")}<div><h4>Commit / reduce-scope checkpoint</h4><p>{prose(idea["checkpoint"])}</p></div></div>')
    pitch = (f'<figure class="pitch"><span class="pitch-mark" aria-hidden="true">“</span><span class="small-label">A PITCH YOU CAN DEFEND</span><blockquote>{prose(idea["pitch"])}</blockquote></figure>'
             '<h4>Prepare for these questions</h4><div class="questions">' + ''.join(f'<details><summary>{esc(q)}</summary><p>{prose(a)}</p></details>' for q, a in idea["questions"]) + '</div>'
             '<div class="source-links"><span class="small-label">SOURCE TRAIL</span>' + ''.join(f'<a href="#ref-{source}" data-reference="{source}">{source} ↗</a>' for source in idea["sources"]) + '</div>')
    bodies = [decision, flow, workshop(slug), plan_section(idea), proof, pitch]
    sections = ''.join(section(slug, key, f'{i:02d}', title, body) for i, ((key, title), body) in enumerate(zip(keys, bodies), 1))
    return (f'<article class="panel {THEMES[slug]}" id="panel-{slug}" role="tabpanel" aria-labelledby="tab-{slug}" tabindex="0">{cover(idea)}{plain_summary(idea)}{vote_cards(idea, panels)}'
            f'<p class="review-disclosure"><strong>What the votes do—and don’t—say.</strong> {prose(idea["dissent"])} Confidence is an ordinal judgment, not a chance of winning.</p>'
            f'<div class="reading-layout">{contents}<div>{sections}</div></div></article>')


def reference_panel(content, panels):
    names = [('WIN-03', 'BuurtSynergie'), ('WIN-01', 'DON-Kompas'), ('WIN-04', 'MaatregelPaspoort'), ('WIN-07', 'StoomHub · alternative')]
    rows = ''
    for idea_id, name in names:
        cells = ''.join(f'<td><b class="rank-cell">#{ballot(panel, idea_id)["group_rank"]}</b><span>{ballot(panel, idea_id)["votes"]["support"]} support / {ballot(panel, idea_id)["votes"]["conditional"]} conditional</span></td>' for panel in panels.values())
        rows += f'<tr><th scope="row">{esc(name)}</th>{cells}</tr>'
    rank_table = ('<div class="table-scroll" tabindex="0" role="region" aria-label="Preserved panel rankings, not a combined score"><table class="rank-table"><caption class="sr-only">Preserved panel rankings, not a combined score</caption>'
                  f'<thead><tr><th scope="col">Idea</th><th scope="col">Astra · 3 reviewers</th><th scope="col">Argon · 4 reviewers</th><th scope="col">Fable · 1 evaluator</th></tr></thead><tbody>{rows}</tbody></table></div>')
    cards = ''
    downloads = {'R01': 'astra-votes.json', 'R02': 'argon-votes.json', 'R03': 'fable-votes.json'}
    for ref in content['references']:
        url = ref['url'] or PREFIX + 'data/' + downloads[ref['id']]
        link = 'Open primary source ↗' if ref['url'] else 'Read the preserved ballots · JSON ↗'
        external = ' target="_blank" rel="noopener noreferrer"' if ref['url'] else ''
        named = restricted_link_name(ref['url'])
        action = (f'<span class="locator" title="{esc(NAMED_SOURCE_TITLE)}">Named source: {esc(named)} website, not linked under the data terms</span>'
                  if named else f'<a href="{esc(url)}"{external}>{link}</a>')
        kind = 'ref-primary' if ref['url'] else 'ref-review'
        cards += f'<article class="reference-card {kind}" id="ref-{ref["id"]}" tabindex="-1"><span class="ref-kind"><b>{ref["id"]}</b>{esc(ref["kind"])}</span><h3>{esc(ref["title"])}</h3><span class="locator">{esc(ref["locator"])}</span><p><strong>Supports.</strong> {esc(ref["supports"])}</p><p><strong>Does not establish.</strong> {esc(ref["limits"])}</p>{action}</article>'
    return f'''<article class="panel" id="panel-references" role="tabpanel" aria-labelledby="tab-references" tabindex="0">
      <div class="panel-topline"><span>04 / SOURCES &amp; REVIEW TRAIL</span><span class="tag">Evidence before confidence</span></div>
      <div class="panel-heading"><h2>Know what supports the story.</h2><p class="lead">Primary sources, preserved opinions and explicit assumptions. Follow each claim to the kind of evidence that can actually support it.</p></div>
      <div class="panel-actions"><button class="button secondary" type="button" data-print>Print the references</button><a class="button secondary" href="{PREFIX}data/provenance.json">Download source provenance · JSON</a></div>
      <section class="content-section reference-intro"><h3>One shared first choice. A considered shortlist.</h3><p>All three panels rank BuurtSynergie first. DON-Kompas is second for Astra and Fable, third for Argon. MaatregelPaspoort adds a distinct evidence-led route and ranks in Astra’s and Argon’s top three; Fable ranks it seventh and prefers StoomHub. The three deep dives are an editorial selection, not a newly pooled consensus.</p></section>
      {rank_table}
      <div class="evidence-note"><h3>How to read the confidence vote</h3><p>Votes concern the bounded demonstrations under the expert-team, public-data and 30-hour brief. The individual confidence scale is ordinal 1–5 certainty in a recommendation—including a conditional or opposing recommendation. It is not a percentage chance of winning.</p><p>Astra and Argon aggregate ranks within their own panels; Fable is a solo evaluator. Final ballots reflect cross-review. The panels share project context and are not statistically independent samples. No vote makes an external fact true.</p><p>Possible event-specific data is a bonus. Existing-work eligibility, exact deliverables and the final judging rubric still need confirmation from the organizers. Source existence does not resolve those questions.</p></div>
      <section class="content-section"><h3>Source library</h3><label for="reference-search">Find a source, topic or limitation</label><input type="search" id="reference-search" class="refs-search" placeholder="Try “contract”, “planning” or “Fable”…"><p class="hint" id="reference-count" role="status">6 references</p><div class="reference-layout">{cards}</div><p id="reference-empty" class="empty-state" hidden>No references match. Try another word or clear the search.</p></section>
      <section class="content-section reference-intro"><h3>Local data and reproducibility</h3><p>The examples run entirely from the files beside this guide. Station values come from a local extract of the reconciled repository CSV. Company profiles, package scores, crew hours and the cost-allocation example are authored fixtures, not measured customer or operator data. No tariff rate is supplied.</p><div class="source-links"><a href="{PREFIX}data/stations.json">Three-station extract · JSON ↗</a><a href="{PREFIX}data/review-snapshot.json">Panel comparison · JSON ↗</a><a href="{PREFIX}README.md">Build, formulas and checks ↗</a></div><p>The original Argon ballots contain a citation to Article 8.3 as a privacy rule. The <a href="https://zoek.officielebekendmakingen.nl/stcrt-2026-4089.html" target="_blank" rel="noopener noreferrer">published Systeemcode electricity 2026, Article 8.3</a> concerns voltage quality. That citation is preserved as review history, not adopted as technical evidence here.</p></section>
    </article>'''


def build():
    content = json.loads((HERE / 'content.json').read_text(encoding='utf-8'))
    data_dir = HERE / 'data'
    data_dir.mkdir(exist_ok=True)
    panels, sources = {}, []
    for key, suffix in PANELS.items():
        source = ROOT / f'data/hackathon_review_votes{suffix}.json'
        raw = source.read_bytes()
        panels[key] = json.loads(raw)
        (data_dir / f'{key}-votes.json').write_bytes(raw)
        sources.append({'source': source.relative_to(ROOT).as_posix(), 'snapshot': f'data/{key}-votes.json', 'sha256': hashlib.sha256(raw).hexdigest()})
    station_source = ROOT / 'data/enexis_hs_ms_stations_ip2026_matrix.csv'
    with station_source.open(encoding='utf-8', newline='') as stream:
        stations = [dict(row, id=row['bottleneck_id_afname'].removesuffix('-a')) for row in csv.DictReader(stream) if row['bottleneck_id_afname'] in {'HGV-a', 'ZLH-a', 'MSKZ-a'}]
    assert len(stations) == 3, 'The three source station rows must be present.'
    sources.append({'source': station_source.relative_to(ROOT).as_posix(), 'snapshot': 'data/stations.json', 'sha256': hashlib.sha256(station_source.read_bytes()).hexdigest(), 'method': 'Exact row subset; original field strings retained; id derived from demand bottleneck ID.'})
    snapshot = {'review_date': content['review_date'], 'selected': [i['id'] for i in content['shortlist']], 'panels': {k: {'label': LABELS[k], 'ideas': [{f: i[f] for f in ('id', 'group_rank', 'votes', 'confidence')} for i in v['ideas']]} for k, v in panels.items()}}
    for name, value in [('stations', stations), ('review-snapshot', snapshot), ('provenance', {'sources': sources, 'review_date': content['review_date'], 'runtime': 'Offline; fixtures are illustrative and do not create operational rights.'})]:
        (data_dir / f'{name}.json').write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
    (HERE / 'data.js').write_text('window.IDEA_PREP_DATA = ' + json.dumps({'stations': stations, 'review': snapshot}, ensure_ascii=False).replace('</', '<\\/') + ';\n', encoding='utf-8', newline='\n')
    template = (HERE / 'template.html').read_text(encoding='utf-8')
    result = template.replace('{{SHORTLIST}}', shortlist(content, panels)).replace('{{PANELS}}', ''.join(idea_panel(i, panels) for i in content['shortlist'])).replace('{{REFERENCES}}', reference_panel(content, panels))
    (ROOT / 'hackathon-idea-prep.html').write_text(result, encoding='utf-8', newline='\n')
    (HERE / 'dashboard.html').write_text(dashboard(content, panels), encoding='utf-8', newline='\n')
    print('Built hackathon-idea-prep.html (3 deep dives + references; separate preserved panel votes) and hackathon-idea-prep/dashboard.html.')


if __name__ == '__main__':
    build()
