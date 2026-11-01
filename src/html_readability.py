"""Shared reading layout, embedded in each standalone page at build time."""

from pathlib import Path
import json
import re

import site_nav
import site_nav_ui


def bilingual(en: str, nl: str) -> str:
    return f'<span class="ui-en">{en}</span><span class="ui-nl">{nl}</span>'


# The research pages' studio themes drive the navigation's surfaces; the brand accent stays the same site-wide.
RESEARCH_NAV_CSS = """
.readable-ui { --sitenav-bg: var(--card); --sitenav-surface: var(--card-elev, var(--card)); --sitenav-fg: var(--fg);
  --sitenav-muted: var(--muted); --sitenav-line: var(--border-strong); --sitenav-hover: var(--row-hover);
  --sitenav-max: 1320px; --sitenav-gutter: 32px; }
.readable-ui:has(.atlas-shell) { --sitenav-max: 1520px; }
[data-studio-theme="control-dark"] .readable-ui, [data-studio-theme="midnight-oled"] .readable-ui,
[data-studio-theme="nordic-slate"] .readable-ui {
  --sitenav-accent: #5cc4a4; --sitenav-on-accent: #07120e; --sitenav-soft: rgba(92, 196, 164, .16);
  --sitenav-focus: #6cb6ff; --sitenav-shadow: 0 18px 40px -22px rgba(0, 0, 0, .8);
}
.readable-ui .sitenav-bar .omnibox-wrap { flex: 0 1 300px; min-width: 160px; }
.sitenav-lang { display: inline-flex; align-items: center; gap: 8px; }
.sitenav-lang__label { flex: none; white-space: nowrap; font-size: 12px; font-weight: 600; color: var(--sitenav-muted); }
.sitenav .workspace-menu > summary.sitenav__toggle { gap: 8px; padding: 6px 12px; border: 1px solid var(--sitenav-line);
  border-radius: 10px; background: var(--sitenav-surface); color: var(--sitenav-fg); font-size: 14px; }
.sitenav .workspace-menu > summary.sitenav__toggle::after { content: none; }
.sitenav .workspace-menu-panel { top: calc(100% + 8px); }
@media (max-width: 900px) {
  .readable-ui { --sitenav-gutter: 16px; }
  .readable-ui .sitenav-bar .sitenav-pill { display: none; }
  .sitenav .sitenav-tools__label { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
  .readable-ui .sitenav-bar__end { flex: 1 1 100%; flex-wrap: wrap; margin-inline-start: 0; }
  .readable-ui .sitenav-bar .omnibox-wrap { order: 3; flex: 1 0 100%; max-width: none !important; }
  .sitenav .workspace-menu-panel { position: fixed; top: 60px; left: 8px; right: 8px; width: auto; }
}
"""

TOOLS_ICON = ('<svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" '
              'stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M4 6h12M4 14h12"/>'
              '<circle cx="8" cy="6" r="2" fill="currentColor"/><circle cx="12" cy="14" r="2" fill="currentColor"/></svg>')
SOURCE_LABELS = {'review': ('Evidence review and limitations', 'Broncontrole en beperkingen'),
                 '.md': ('Read the report', 'Lees het rapport'), '.pdf': ('Read the report (PDF)', 'Lees het rapport (PDF)'),
                 '.json': ('Download the data (JSON)', 'Download de data (JSON)'), '.csv': ('Download the data (CSV)', 'Download de data (CSV)')}


def _search_markup(html: str, pattern: str, last: bool = False) -> re.Match | None:
    """Find a pattern in the page's markup only: scripts and styles often contain export templates with
    '<main>', '<footer>' or '</body>' in strings, and those must never be touched."""
    found = None
    for block in re.finditer(r'<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>|(?:(?!<script\b|<style\b).)+',
                             html, flags=re.S | re.I):
        if block.group(0)[:7].lower() in ('<script', '<style>', '<style '):
            continue
        for match in re.finditer(pattern, html[block.start():block.end()], flags=re.S):
            found = re.compile(pattern, re.S).match(html, block.start() + match.start())
            if not last:
                return found
    return found


def _insert_before_body_end(html: str, fragment: str) -> str:
    before, after = html.rsplit('</body>', 1)
    return before + fragment + '\n</body>' + after


def _cut(html: str, class_name: str) -> tuple[str, str]:
    """Remove a div group by class and return (remaining html, the group)."""
    span = _group_span(html, class_name)
    if span is None:
        return html, ''
    start, end = span
    return html[:start] + html[end:], html[start:end]


def _sitenav_i18n_script() -> str:
    """Navigation labels follow the page's language switch (html[data-lang-mode]) without a reload."""
    tables = {'en': site_nav.i18n_table('en'), 'nl': site_nav.i18n_table('nl')}
    return ("<script>(function () {\n  var T = " + json.dumps(tables, ensure_ascii=False) + ";\n"
            "  function apply() {\n"
            "    var t = T[document.documentElement.getAttribute('data-lang-mode') === 'nl' ? 'nl' : 'en'];\n"
            "    document.querySelectorAll('[data-i18n^=\"sitenav.\"]').forEach(function (el) {\n"
            "      var k = el.getAttribute('data-i18n'); if (t[k] !== undefined) el.textContent = t[k]; });\n"
            "    document.querySelectorAll('[data-i18n-attr*=\"sitenav.\"]').forEach(function (el) {\n"
            "      el.getAttribute('data-i18n-attr').split(';').forEach(function (pair) {\n"
            "        var p = pair.split(':'), k = (p[1] || '').trim(); if (t[k] !== undefined) el.setAttribute(p[0].trim(), t[k]); }); });\n"
            "  }\n"
            "  try {\n"
            "    if (typeof MutationObserver === 'function') new MutationObserver(apply).observe(document.documentElement,\n"
            "      { attributes: true, attributeFilter: ['data-lang-mode'] });\n"
            "    apply();\n"
            "  } catch (error) { /* labels stay in the language they were built in */ }\n"
            "})();</script>")


def _site_navigation(html: str, page_id: str, crumb: str | None = None, prefix: str | None = None) -> str:
    """Replace a research page's own top bar, link rows and footer with the site's one header, bar, Next card and footer.

    The page keeps its search, language buttons and tools (same ids and handlers): tools go into the header's Tools
    menu (still `.workspace-menu`), language and search into the second bar."""
    if page_id not in {p['id'] for p in site_nav.PAGES}:
        page_id = 'library'  # a reading page below the Library
    page = site_nav.page(page_id)
    if prefix is None:
        prefix = site_nav.prefix_for(page['href'])
    main = _search_markup(html, r'<main\b[^>]*>')
    main_id = 'main'
    if main:
        found = re.search(r'\bid="([^"]+)"', main.group(0))
        if found:
            main_id = found.group(1)
        else:
            html = html[:main.start()] + main.group(0)[:-1] + ' id="main">' + html[main.end():]
    span = _group_span(html, 'topbar-shell')
    search = lang = tools_inner = ''
    if span is not None:
        start, end = span
        block = html[start:end]
        block, search = _cut(block, 'omnibox-wrap')
        block, lang = _cut(block, 'lang-switch-group')
        block, actions = _cut(block, 'utility-actions')
        if actions:
            tools_inner = actions[actions.index('>') + 1:actions.rindex('</div>')]
            for group in ('workspace-navigation', 'workspace-links', 'start-nav-links', 'hud-nav-links'):
                tools_inner, _ = _cut(tools_inner, group)
            # Cross-page link chips and the atlas's duplicate topic shortcuts give way to the site navigation.
            tools_inner = re.sub(r'<a\b[^>]*>.*?</a>', '', tools_inner, flags=re.S)
            tools_inner = re.sub(r'<button\b[^>]*id="(?:glossary|market|congestion)-quick-btn".*?</button>', '',
                                 tools_inner, flags=re.S)
        html = html[:start] + '<!--site-nav-->' + html[end:]
    else:
        html = re.sub(r'(<body\b[^>]*>)', r'\1<!--site-nav-->', html, count=1)
    tools = ''
    if tools_inner.strip():
        tools = ('<details class="workspace-menu sitenav-tools"><summary class="sitenav__toggle">' + TOOLS_ICON
                 + '<span class="sitenav-tools__label" data-i18n="sitenav.ui.tools">'
                 + site_nav_ui.ui('tools') + '</span></summary><div class="workspace-menu-panel"><div class="utility-actions">'
                 + tools_inner + '</div></div></details>')
    lang_html = ('<div class="sitenav-lang"><span class="sitenav-lang__label" data-i18n="sitenav.ui.language">'
                 + site_nav_ui.ui('language') + '</span>' + lang + '</div>') if lang else (
        '<span class="sitenav-note" data-i18n="sitenav.ui.englishOnly">' + site_nav_ui.ui('englishOnly') + '</span>')
    pill = ('<a class="sitenav-pill" href="' + site_nav.doc_href('docs/fact-check/FINAL_REPORT.md', prefix) + '">'
            + bilingual('Evidence review · 30 Oct 2026', 'Broncontrole · 30 okt 2026') + '</a>')
    header = site_nav_ui.render(page_id, prefix, 'en', tools_html=tools, title_lang='nl', skip_target=main_id,
                                current_label=crumb)
    bar = site_nav_ui.render_bar(page_id, prefix, 'en', end_html=lang_html + search + pill, current_label=crumb)
    if page_id == 'research.atlas':
        start_page = site_nav.page('research.start')
        bar += ('<p class="sitenav-newhere"><a href="' + prefix + start_page['href'] + '"><span data-i18n="sitenav.ui.newHere">'
                + site_nav_ui.ui('newHere') + '</span>' + site_nav_ui.ARROW + '</a></p>')
    html = html.replace('<!--site-nav-->', header + bar, 1)
    # One footer: keep this page's own reports and data downloads, drop its private list of other pages.
    footer = _search_markup(html, r'<footer\b[^>]*>.*?</footer>')
    sources = []
    if footer:
        for href in re.findall(r'href="([^"]+)"', footer.group(0)):
            path = re.sub(r'^(\.\./)+', '', href)
            ext = Path(path).suffix.lower()
            if re.match(r'(docs|data)/', path) and ext in SOURCE_LABELS and path not in [s[0] for s in sources]:
                sources.append((path, ext))
        html = html[:footer.start()] + html[footer.end():]
    sources.append(('docs/fact-check/FINAL_REPORT.md', 'review'))
    sources_html = ''.join('<a href="' + (site_nav.doc_href(path, prefix) if ext in ('.md', 'review') else prefix + path) + '">'
                           + bilingual(*SOURCE_LABELS[ext]) + '</a>' for path, ext in sources)
    # A reading page sits below the Library: it gets the footer, and the way back is its breadcrumb.
    ending = ('' if crumb else site_nav_ui.render_next(page_id, prefix, 'en')) + site_nav_ui.render_footer(
        page_id, prefix, 'en', sources_html)
    main_end = _search_markup(html, r'</main>', last=True)
    if main_end:
        html = html[:main_end.end()] + ending + html[main_end.end():]
    else:
        html = _insert_before_body_end(html, ending)
    title = crumb or site_nav.label(page_id)
    html = re.sub(r'<title>.*?</title>', lambda m: '<title>' + site_nav_ui.esc(title) + ' · ' + site_nav.BRAND['en'] + '</title>',
                  html, count=1, flags=re.S)
    return _insert_before_body_end(html, _sitenav_i18n_script())


def _group_span(html: str, class_name: str) -> tuple[int, int] | None:
    """Locate a navigation div including its nested divs."""
    start = re.search(r'<div class="[^\"]*\b' + re.escape(class_name) + r'\b[^\"]*"[^>]*>', html)
    if start is None:
        return None
    depth = 1
    for tag in re.finditer(r'<div\b[^>]*>|</div>', html[start.end():]):
        depth += -1 if tag.group() == '</div>' else 1
        if depth == 0:
            end = start.end() + tag.end()
            return start.start(), end
    raise ValueError(f'Unclosed navigation group: {class_name}')


def _disclose_group(html: str, class_name: str, label: str) -> str:
    """Keep existing controls and hooks intact inside a native disclosure."""
    span = _group_span(html, class_name)
    if span is None:
        return html
    start, end = span
    return (html[:start] + '<details class="workspace-menu"><summary>'
            + label + '</summary><div class="workspace-menu-panel">'
            + html[start:end] + '</div></details>' + html[end:])


def _polish_tables(html: str) -> str:
    """Give real document tables a bounded, keyboard-operable reading surface."""
    # Script strings contain export templates. Never modify those documents.
    parts = re.split(r'(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)', html, flags=re.S | re.I)
    def wrap(match: re.Match) -> str:
        outer, table = match.groups()
        kinds = ('station', 'cluster', 'schema', 'glossary', 'market')
        kind = next((name for name in kinds if f'id="{name}-table-body"' in table), 'reference')
        columns = len(re.findall(r'<th(?:\s|>)', table))
        table_class = f'readable-table table-{kind} table-cols-{columns}'
        table = re.sub(r'<table\b[^>]*>', lambda m: m[0].replace('class="', f'class="{table_class} ', 1)
                       if 'class="' in m[0] else m[0][:-1] + f' class="{table_class}">', table, count=1)
        table = re.sub(r'<th\b[^>]*>', lambda m: m[0] if 'scope=' in m[0]
                       else m[0][:-1] + ' scope="col">', table)
        outer = outer.replace('class="', 'class="table-frame ', 1) if 'class="' in outer else outer[:-1] + ' class="table-frame">'
        controls = ('<div class="table-scroll-tools"><span>'
                    + bilingual('More columns · scroll or use the arrows', 'Meer kolommen · scroll of gebruik de pijlen')
                    + '</span><div class="table-scroll-actions">'
                    + '<button type="button" class="table-scroll-button" data-table-pan="-1" aria-label="Previous columns / Vorige kolommen">&larr;</button>'
                    + '<button type="button" class="table-scroll-button" data-table-pan="1" aria-label="Next columns / Volgende kolommen">&rarr;</button>'
                    + '</div></div>')
        return (outer + controls + '<div class="table-scroll" tabindex="0" role="region" '
                + 'aria-label="Data table · scroll for more columns / Gegevenstabel · scroll voor meer kolommen">'
                + table + '</div>')
    for index in range(0, len(parts), 2):
        parts[index] = re.sub(r'(<div\b[^>]*>)\s*(<table\b[^>]*>.*?</table>)', wrap, parts[index], flags=re.S)
    return ''.join(parts)


def readable_page(html: str, page_id: str | None = None, nav: str = "full", crumb: str | None = None,
                  prefix: str | None = None) -> str:
    """Apply the same final CSS cascade and the site navigation to every builder.

    page_id names the page in src/site_nav.py. nav="full" gives it the site header, bar, Next card and footer;
    nav="none" keeps the page's own chrome (the 3D page, whose HUD hosts the compact header)."""
    css = (Path(__file__).resolve().parent.parent / 'assets' / 'readability.css').read_text(encoding='utf-8')
    css += site_nav_ui.SITE_NAV_CSS + RESEARCH_NAV_CSS
    html = html.replace('</head>', '<style id="readability-styles">\n' + css + '</style>\n</head>', 1)
    html = re.sub(r'<body\b[^>]*>', lambda m: m[0].replace('class="', 'class="readable-ui ', 1)
                  if 'class="' in m[0] else m[0][:-1] + ' class="readable-ui">', html, count=1)
    html = _polish_tables(html)
    site_header = page_id is not None and nav == "full"
    if site_header:
        html = _site_navigation(html, page_id, crumb, prefix)
    # Keep the scope of factual review visible next to the content it qualifies (with the site header it is a pill
    # in the second bar). The 3D viewport has its own persistent scenario caption.
    if not site_header and 'id="viewport-shell"' not in html:
        prefix = '' if 'id="main-content"' in html else '../'
        notice = ('<aside class="evidence-review-note" aria-label="Evidence review">'
                  '<strong>' + bilingual('Evidence review · 30 October 2026', 'Broncontrole · 30 oktober 2026')
                  + '</strong><p>' + bilingual(
                      'Source claims, assumptions and unverified data are labeled throughout.',
                      'Bronclaims, aannames en ongeverifieerde gegevens zijn afzonderlijk aangeduid.')
                  + '</p><a href="' + prefix + 'docs/fact-check/FINAL_REPORT.md">'
                  + bilingual('Read findings and limitations', 'Lees bevindingen en beperkingen') + '</a></aside>')
        html = re.sub(r'(<main\b[^>]*>)', lambda m: m[0] + notice, html, count=1)
    # Standalone reference pages put brand and cross-page links in one flex row.
    # Separate the brand before placing these links alongside the other tools.
    pattern = (r'<div class="flex flex-wrap items-center gap-2">\s*'
               r'(<a\b[^>]*class="topbar-brand"[^>]*>.*?</a>)(.*?)</div>'
               r'(\s*<div class="omnibox-wrap")')
    html = re.sub(pattern, r'\1<div class="workspace-links">\2</div>\3', html, count=1, flags=re.S)
    navigation = ''
    for group in ('workspace-links', 'start-nav-links', 'hud-nav-links'):
        span = None if site_header else _group_span(html, group)
        if span is not None:
            start, end = span
            navigation += html[start:end]
            html = html[:start].rstrip(' \t') + html[end:]
    for group in ('utility-actions', 'hud-topbar-actions'):
        if site_header:
            break
        span = _group_span(html, group)
        if span is not None and navigation:
            position = html.index('>', span[0]) + 1
            html = (html[:position] + '<div class="workspace-navigation">' + navigation
                    + '</div>' + html[position:])
            navigation = ''
        html = _disclose_group(html, group, bilingual('Menu &amp; tools', 'Menu &amp; opties'))
    # Native details supplies keyboard activation and the expanded state. Escape
    # and outside clicks dismiss menus without changing existing action handlers.
    runtime = r"""<script>
document.querySelectorAll('.table-frame').forEach(function (frame) {
  const viewport = frame.querySelector('.table-scroll');
  const table = viewport.querySelector('table');
  const previous = frame.querySelector('[data-table-pan="-1"]');
  const next = frame.querySelector('[data-table-pan="1"]');
  function syncTableScroll() {
    const remaining = viewport.scrollWidth - viewport.clientWidth;
    frame.dataset.scrollable = remaining > 2 ? 'true' : 'false';
    previous.disabled = viewport.scrollLeft <= 1;
    next.disabled = viewport.scrollLeft >= remaining - 1;
  }
  frame.querySelectorAll('[data-table-pan]').forEach(function (button) {
    button.addEventListener('click', function () {
      viewport.scrollBy({ left: Number(button.dataset.tablePan) * viewport.clientWidth * .75,
        behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
  });
  viewport.addEventListener('scroll', syncTableScroll, { passive: true });
  if (typeof ResizeObserver !== 'undefined') {
    const observer = new ResizeObserver(syncTableScroll);
    observer.observe(viewport);
    observer.observe(table);
  }
  window.addEventListener('resize', syncTableScroll);
  syncTableScroll();
});
const topicPicker = document.getElementById('atlas-topic-picker');
if (topicPicker) {
  const compactTopics = window.matchMedia('(max-width: 900px)');
  const syncTopicLayout = function () {
    const summary = topicPicker.querySelector('summary');
    const summaryFocused = document.activeElement === summary;
    if (compactTopics.matches && topicPicker.contains(document.activeElement)) topicPicker.querySelector('summary').focus();
    topicPicker.open = !compactTopics.matches;
    if (!compactTopics.matches && summaryFocused) topicPicker.querySelector('.tab-btn[aria-selected="true"]').focus();
  };
  syncTopicLayout();
  compactTopics.addEventListener('change', syncTopicLayout);
  if (typeof syncTopicNavigation === 'function') syncTopicNavigation();
}
document.addEventListener('keydown', function (event) {
  if (event.key !== 'Escape' || event.defaultPrevented ||
      document.querySelector('.modal-backdrop:not(.hidden), .omnibox-popover:not(.hidden)')) return;
  const openMenus = Array.from(document.querySelectorAll('.workspace-menu[open], .sitenav__menu[open], .topic-picker[open]'))
    .filter(function (menu) { return menu !== topicPicker || window.matchMedia('(max-width: 900px)').matches; });
  const menu = openMenus.find(function (item) { return item.contains(document.activeElement); }) || openMenus[0];
  if (menu) {
    menu.open = false;
    menu.querySelector('summary').focus();
    event.preventDefault();
    event.stopImmediatePropagation();
  }
}, true);
document.addEventListener('click', function (event) {
  if (event.target.closest('.modal-backdrop')) return;
  document.querySelectorAll('.workspace-menu[open], .sitenav__menu[open]').forEach(function (menu) {
    if (!menu.contains(event.target)) menu.open = false;
  });
});
</script>"""
    before, after = html.rsplit('</body>', 1)
    return before + runtime + '\n</body>' + after

# The Library and reading pages: research-page chrome around documents rendered from Markdown.
READING_CSS = """
.lib-page .lib-main { max-width: var(--sitenav-max); margin: 0 auto; padding: 32px var(--sitenav-gutter) 24px; box-sizing: border-box; }
.lib-page h1 { margin: 8px 0 12px; color: var(--fg); font-size: clamp(30px, 3.6vw, 44px); line-height: 1.1; letter-spacing: -.02em; }
.lib-intro, .lib-lead { max-width: 72ch; color: var(--muted); font-size: 17px; line-height: 1.6; }
.lib-jump { display: flex; flex-wrap: wrap; gap: 8px; margin: 18px 0 8px; }
.lib-jump a { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 14px; border-radius: 999px;
  border: 1px solid var(--border-strong); background: var(--card); color: var(--fg); font-size: 14px; font-weight: 600; text-decoration: none; }
.lib-jump a:hover { border-color: var(--sitenav-accent); }
.lib-section { margin-top: 48px; padding-top: 24px; border-top: 1px solid var(--border); scroll-margin-top: 72px; }
.lib-section h2 { margin: 0 0 6px; color: var(--fg); font-size: 24px; letter-spacing: -.01em; }
.lib-sub { margin: 28px 0 10px; color: var(--fg); font-size: 15px; font-weight: 700; }
.lib-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 14px; margin-top: 16px; }
.lib-card { display: flex; flex-direction: column; gap: 8px; padding: 18px; border: 1px solid var(--border-strong); border-radius: 14px;
  background: var(--card); }
.lib-card h3 { margin: 0; color: var(--fg); font-size: 17px; line-height: 1.3; }
.lib-meta { color: var(--muted); font-size: 13px; line-height: 1.5; }
.lib-actions { display: flex; flex-wrap: wrap; gap: 8px; margin-top: auto; padding-top: 6px; }
.lib-actions a { display: inline-flex; align-items: center; min-height: 44px; padding: 6px 12px; border-radius: 9px;
  border: 1px solid var(--border-strong); background: var(--card-elev, var(--card)); color: var(--fg); font-size: 13px; font-weight: 600;
  text-decoration: none; }
.lib-actions a:first-child { border-color: var(--sitenav-accent); background: var(--sitenav-accent); color: var(--sitenav-on-accent); }
.lib-actions a:hover { box-shadow: 0 0 0 2px var(--sitenav-soft); }
.lib-data, .lib-more { margin-top: 16px; color: var(--muted); font-size: 14px; }
.badge-history { display: inline-block; padding: 2px 8px; border-radius: 999px; background: var(--track, rgba(0, 0, 0, .06));
  color: var(--muted); font-size: 11px; font-weight: 700; vertical-align: middle; }
.lib-figures { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 16px; margin-top: 16px; }
.lib-figures figure { margin: 0; padding: 10px; border: 1px solid var(--border); border-radius: 12px; background: var(--card); }
.lib-figures img { display: block; width: 100%; height: auto; border-radius: 8px; background: #fff; }
.lib-figures figcaption { margin-top: 8px; color: var(--muted); font-size: 13px; line-height: 1.45; }
.read-doc { max-width: 78ch; margin: 0 auto; color: var(--fg); font-size: 17px; line-height: 1.72; }
.read-doc h2 { margin: 48px 0 12px; padding-top: 20px; border-top: 1px solid var(--border); font-size: 26px; line-height: 1.2;
  scroll-margin-top: 72px; }
.read-doc h3 { margin: 32px 0 8px; font-size: 20px; line-height: 1.3; scroll-margin-top: 72px; }
.read-doc h4 { margin: 24px 0 6px; font-size: 17px; }
.read-doc ul, .read-doc ol { padding-inline-start: 24px; }
.read-doc a { color: var(--link); text-underline-offset: 3px; }
.read-meta { margin: 0 0 20px; color: var(--muted); font-size: 14px; }
.read-toc { margin: 24px 0 32px; padding: 14px 20px; border: 1px solid var(--border-strong); border-radius: 14px; background: var(--card);
  font-size: 15px; }
.lib-page .read-toc h2 { margin: 0 0 4px; padding: 0; border: 0; color: var(--muted); font-size: 12px; font-weight: 700; letter-spacing: .06em;
  text-transform: uppercase; }
.read-toc :is(ol, ul) { margin: 4px 0 0; padding: 0; list-style: none; columns: 2 260px; column-gap: 32px; }
.read-toc li { break-inside: avoid; }
.read-toc a { display: block; min-height: 44px; padding-block: 10px; color: var(--fg); line-height: 1.45; text-decoration: none; }
.read-toc a:hover { color: var(--link); text-decoration: underline; }
.read-fig { margin: 28px 0; }
.read-fig img { display: block; max-width: 100%; height: auto; margin: 0 auto; border-radius: 10px; background: #fff; }
.read-fig figcaption { margin-top: 8px; color: var(--muted); font-size: 14px; text-align: center; }
.callout { margin: 20px 0; padding: 14px 18px; border: 1px solid var(--border-strong); border-inline-start: 4px solid var(--link);
  border-radius: 12px; background: var(--card); }
.callout-important { border-inline-start-color: var(--red-text, #991b1b); }
.callout-tip { border-inline-start-color: var(--emerald-text, #065f46); }
.callout-warning { border-inline-start-color: var(--amber-text, #92400e); }
.callout-title { margin-bottom: 4px; font-weight: 700; }
.math-display { margin: 16px 0; padding: 12px 16px; overflow-x: auto; border-radius: 10px; background: var(--card); }
.math-inline, .math-display { font-family: "Cambria Math", "STIX Two Math", "Latin Modern Math", serif; }
.read-doc code { padding: 1px 5px; border-radius: 5px; background: var(--kbd-bg, rgba(0, 0, 0, .06));
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: .9em; }
.read-doc pre { overflow: auto; padding: 14px 16px; border: 1px solid var(--border); border-radius: 12px; background: var(--card); }
.read-doc pre code { padding: 0; background: none; }
.read-nav { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 10px 16px; margin: 48px 0 0; padding-top: 20px;
  border-top: 1px solid var(--border); }
.read-nav a { display: inline-flex; align-items: center; min-height: 44px; padding: 8px 14px; border: 1px solid var(--border-strong);
  border-radius: 10px; color: var(--fg); font-weight: 600; text-decoration: none; }
.read-nav a:hover { border-color: var(--sitenav-accent); }
@media (max-width: 900px) {
  .read-doc { font-size: 16px; }
  .read-toc :is(ol, ul) { columns: 1; }
}
"""


def page_shell(page_id: str, prefix: str, title: str, body_html: str, *, crumb: str | None = None,
               lang_mode: str = "en-nl") -> str:
    """A complete page with the research pages' theme, language bootstrap, reading CSS and site navigation.

    The Library calls it with page_id="library"; each reading page passes its document title as crumb, which
    becomes the last breadcrumb item and the page title (reading pages get no Next card)."""
    from html_delight_css import build_head_delight_tags
    from html_demo_assets import INLINE_CSS
    from html_standalone_delight_runtime import STANDALONE_EXTRA_DELIGHT_CSS
    document = f"""<!DOCTYPE html>
<html lang="en" data-lang-mode="{lang_mode}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{site_nav_ui.esc(title)}</title>
  {build_head_delight_tags(prefix)}
  <style>{INLINE_CSS}\n{STANDALONE_EXTRA_DELIGHT_CSS}\n{READING_CSS}</style>
</head>
<body class="lib-page">
<main id="main" class="lib-main">
{body_html}
</main>
</body>
</html>
"""
    return readable_page(document, page_id=page_id, crumb=crumb, prefix=prefix)

