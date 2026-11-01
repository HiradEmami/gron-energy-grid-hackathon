"""Shared reading layout, embedded in each standalone page at build time."""

from pathlib import Path
import re


def bilingual(en: str, nl: str) -> str:
    return f'<span class="ui-en">{en}</span><span class="ui-nl">{nl}</span>'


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


def readable_page(html: str) -> str:
    """Apply the same final CSS cascade and compact navigation to every builder."""
    css = (Path(__file__).resolve().parent.parent / 'assets' / 'readability.css').read_text(encoding='utf-8')
    html = html.replace('</head>', '<style id="readability-styles">\n' + css + '</style>\n</head>', 1)
    html = re.sub(r'<body\b[^>]*>', lambda m: m[0].replace('class="', 'class="readable-ui ', 1)
                  if 'class="' in m[0] else m[0][:-1] + ' class="readable-ui">', html, count=1)
    html = _polish_tables(html)
    # Keep the scope of factual review visible next to the content it qualifies.
    # The 3D viewport has its own persistent scenario caption.
    if 'id="viewport-shell"' not in html:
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
        span = _group_span(html, group)
        if span is not None:
            start, end = span
            navigation += html[start:end]
            html = html[:start].rstrip(' \t') + html[end:]
    for group in ('utility-actions', 'hud-topbar-actions'):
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
  const openMenus = Array.from(document.querySelectorAll('.workspace-menu[open], .topic-picker[open]'))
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
  document.querySelectorAll('.workspace-menu[open]').forEach(function (menu) {
    if (!menu.contains(event.target)) menu.open = false;
  });
});
</script>"""
    before, after = html.rsplit('</body>', 1)
    return before + runtime + '\n</body>' + after
