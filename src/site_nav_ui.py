"""Site navigation markup and styles: one header, one "All pages" menu, one breadcrumb bar and one
"Next in the story" card, rendered from `src/site_nav.py` (the data) for every page of the project.

Everything works without JavaScript: the menu is a native <details>, the current chapter and page are
marked at build time (aria-current), and every link is relative, so the site also works under a
GitHub Pages project path. Labels carry data-i18n="sitenav.<key>" so the research pages (en / nl /
en-nl) and the solution drafts (en / nl / fa / es-MX) can switch language without a reload.

Colours come from --sitenav-* tokens. They are light by default; the class `sitenav-auto` on any
ancestor (or `scheme="auto"`) follows the visitor's colour scheme, `sitenav-dark` forces dark, and a
page with its own themes can map the tokens to its variables in one rule.
"""
from __future__ import annotations

import html
from pathlib import Path

import site_nav as nav

ARROW = ('<svg class="sitenav-arrow" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false">'
         '<path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.8" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
CHEVRON = ('<svg class="sitenav-chevron" viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false">'
           '<path d="M4 6l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" '
           'stroke-linecap="round" stroke-linejoin="round"/></svg>')
# Three connected nodes: a grid in its smallest form.
MARK = ('<svg class="sitenav-mark" viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" focusable="false">'
        '<rect width="24" height="24" rx="7" fill="currentColor"/>'
        '<path d="M7 8.5h10M7 8.5l5 8M17 8.5l-5 8" fill="none" stroke="var(--sitenav-on-accent)" '
        'stroke-width="1.6" stroke-linecap="round"/>'
        '<circle cx="7" cy="8.5" r="2.1" fill="var(--sitenav-on-accent)"/><circle cx="17" cy="8.5" r="2.1" '
        'fill="var(--sitenav-on-accent)"/><circle cx="12" cy="16.5" r="2.1" fill="var(--sitenav-on-accent)"/></svg>')

BOOK = ('<svg class="sitenav-book" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
        '<path d="M4 5.5C4 4.7 4.7 4 5.5 4H11v15H5.5A1.5 1.5 0 0 1 4 17.5zM20 5.5c0-.8-.7-1.5-1.5-1.5H13v15h5.5c.8 0 1.5-.7 1.5-1.5z" '
        'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>')

SCHEMES = {"light": "", "auto": " sitenav-auto", "dark": " sitenav-dark"}


def esc(value) -> str:
    return html.escape(str(value), quote=True)


def _code(lang: str) -> str:
    return "en" if lang == "en-nl" else lang


def ui(key: str, lang: str = "en", **values) -> str:
    text = nav.UI[key].get(_code(lang)) or nav.UI[key]["en"]
    for name, value in values.items():
        text = text.replace("{" + name + "}", str(value))
    return text


def _i18n(key: str) -> str:
    return f' data-i18n="sitenav.{key}"'


def _hint(page_id: str, title_lang: str | None) -> str:
    """A static tooltip with the label in a second language (research pages show the Dutch label)."""
    return f' title="{esc(nav.label(page_id, title_lang))}"' if title_lang else ""


def _current(page_id: str) -> dict | None:
    return next((p for p in nav.PAGES if p["id"] == page_id), None)


def _chapter_of(page_id: str) -> str | None:
    page = _current(page_id)
    if page:
        return page["chapter"]
    return "library" if page_id.startswith("library") else None


def _chapter_label(chapter_id: str, lang: str) -> str:
    return nav.chapter(chapter_id)["label"].get(_code(lang)) or nav.chapter(chapter_id)["label"]["en"]


def _brand(prefix: str, lang: str) -> str:
    return (f'<a class="sitenav__brand" href="{esc(prefix + nav.page("research.start")["href"])}">{MARK}'
            f'<span class="sitenav__brand-name"{_i18n("brand")}>{esc(nav.BRAND[_code(lang)])}</span></a>')


def _steps(page_id: str, prefix: str, lang: str, title_lang: str | None) -> str:
    """The three numbered chapters, each linking to its first page, then the Library beside them."""
    here = _chapter_of(page_id)
    items = []
    for chapter in nav.CHAPTERS:
        first = nav.pages_in(chapter["id"])[0]
        current = chapter["id"] == here
        attrs = ' class="sitenav__step is-current" aria-current="true"' if current else ' class="sitenav__step"'
        hint = f' title="{esc(_chapter_label(chapter["id"], title_lang))}"' if title_lang else ""
        number = (f'<span class="sitenav__num">{chapter["order"]}</span>' if chapter["id"] != "library"
                  else f'<span class="sitenav__num sitenav__num--library" aria-hidden="true">{BOOK}</span>')
        link = (f'<a{attrs} href="{esc(prefix + first["href"])}"{hint}>{number}'
                f'<span{_i18n("chapter." + chapter["id"])}>{esc(_chapter_label(chapter["id"], lang))}</span></a>')
        items.append(f'<li class="sitenav__item{" sitenav__item--library" if chapter["id"] == "library" else ""}">{link}</li>')
    return (f'<nav class="sitenav__steps" aria-label="{esc(ui("story", lang))}" data-i18n-attr="aria-label:sitenav.ui.story">'
            f'<ol>{"".join(items)}</ol></nav>')


def _here(page_id: str, lang: str, current_label: str | None) -> str:
    """Phone only: where the reader is, e.g. "1.4 · Grid atlas" (or a document title on reading pages)."""
    if current_label:
        return f'<span class="sitenav__here">{esc(current_label)}</span>'
    page = _current(page_id)
    if page:
        number = nav.step_number(page_id)
        name = f'<span{_i18n("short." + page_id if page.get("short") else page_id)}>{esc(nav.label(page_id, lang, short=True))}</span>'
        return f'<span class="sitenav__here">{esc(number) + " · " if number else ""}{name}</span>'
    if current_label:
        return f'<span class="sitenav__here">{esc(current_label)}</span>'
    return ""


def render_menu(page_id: str, prefix: str, lang: str = "en", inline: bool = False, title_lang: str | None = None) -> str:
    """The "All pages" menu: every chapter in story order, pages numbered, the current page marked.

    inline=True lets the list flow in place (for a drawer) instead of opening as a dropdown."""
    columns = []
    for chapter in nav.CHAPTERS:
        rows = []
        for page in nav.pages_in(chapter["id"]):
            current = ' aria-current="page"' if page["id"] == page_id else ""
            number = nav.step_number(page["id"])
            deck = ""
            if page.get("deck"):
                deck = (f'<a class="sitenav__deck" href="{esc(prefix + page["deck"])}"{_i18n("ui.pitchDeck")}>'
                        f'{esc(ui("pitchDeck", lang))}</a>')
            rows.append(f'<li><a class="sitenav__page" href="{esc(prefix + page["href"])}"{current}{_hint(page["id"], title_lang)}>'
                        f'{f"<span class=sitenav__pnum>{esc(number)}</span>" if number else ""}'
                        f'<span{_i18n(page["id"])}>{esc(nav.label(page["id"], lang))}</span></a>{deck}</li>')
        if chapter["id"] == "library":
            library = nav.page("library")["href"]
            for section in nav.LIBRARY_SECTIONS:
                text = section["label"].get(_code(lang)) or section["label"]["en"]
                rows.append(f'<li><a class="sitenav__page sitenav__page--sub" href="{esc(prefix + library)}#{esc(section["id"])}">'
                            f'<span{_i18n("library." + section["id"])}>{esc(text)}</span></a></li>')
        number = (f'<span class="sitenav__num sitenav__num--library" aria-hidden="true">{BOOK}</span>' if chapter["id"] == "library"
                  else f'<span class="sitenav__num">{chapter["order"]}</span>')
        columns.append(f'<div class="sitenav__col"><p class="sitenav__colhead">{number}'
                       f'<span{_i18n("chapter." + chapter["id"])}>{esc(_chapter_label(chapter["id"], lang))}</span></p>'
                       f'<ol>{"".join(rows)}</ol></div>')
    return (f'<details class="sitenav__menu{" sitenav__menu--inline" if inline else ""}">'
            f'<summary class="sitenav__toggle"><span class="sitenav__toggle-wide"{_i18n("ui.allPages")}>{esc(ui("allPages", lang))}</span>'
            f'<span class="sitenav__toggle-narrow"{_i18n("ui.menu")}>{esc(ui("menu", lang))}</span>{CHEVRON}</summary>'
            f'<div class="sitenav__panel"><nav aria-label="{esc(ui("allPages", lang))}" data-i18n-attr="aria-label:sitenav.ui.allPages">'
            f'<div class="sitenav__cols">{"".join(columns)}</div></nav></div></details>')


def render(page_id: str, prefix: str, lang: str = "en", variant: str = "full", *, lang_html: str = "",
           tools_html: str = "", title_lang: str | None = None, skip_target: str = "main",
           scheme: str = "light", current_label: str | None = None) -> str:
    """The global header. variant="full" is the standalone header (skip link, brand, chapters, Library,
    All pages, then the page's own language and tools slots); variant="compact" has no brand, background
    or skip link and sits inside a host bar (the 3D page's HUD)."""
    steps = _steps(page_id, prefix, lang, title_lang)
    # A page below a menu entry (a reading page) marks its chapter, not a page, as current.
    menu = render_menu("" if current_label else page_id, prefix, lang, title_lang=title_lang)
    if variant == "compact":
        return (f'<div class="sitenav sitenav--compact{SCHEMES[scheme]}" data-sitenav="{esc(page_id)}">'
                f'{steps}{_here(page_id, lang, current_label)}{menu}</div>')
    skip = (f'<a class="sitenav-skip" href="#{esc(skip_target)}"{_i18n("ui.skip")}>{esc(ui("skip", lang))}</a>')
    slots = "".join(f'<div class="sitenav__slot">{part}</div>' for part in (lang_html, tools_html) if part)
    return (f'{skip}<div class="sitenav{SCHEMES[scheme]}" data-sitenav="{esc(page_id)}"><div class="sitenav__row">'
            f'{_brand(prefix, lang)}{steps}{_here(page_id, lang, current_label)}'
            f'<div class="sitenav__end">{menu}{slots}</div></div></div>')


def render_bar(page_id: str, prefix: str, lang: str = "en", local_html: str = "", end_html: str = "",
               scheme: str = "light", current_label: str | None = None) -> str:
    """The quieter second bar: "Chapter › Page", then the page's own local navigation, then an end slot."""
    chapter_id = _chapter_of(page_id)
    crumbs = []
    if chapter_id:
        first = nav.pages_in(chapter_id)[0]
        crumbs.append(f'<li><a href="{esc(prefix + first["href"])}"{_i18n("chapter." + chapter_id)}>'
                      f'{esc(_chapter_label(chapter_id, lang))}</a></li>')
    page = _current(page_id)
    if page and page_id != "library":
        crumbs.append(f'<li aria-current="page"{_i18n(page_id)}>{esc(nav.label(page_id, lang))}</li>')
    elif current_label:
        crumbs.append(f'<li aria-current="page">{esc(current_label)}</li>')
    crumb = (f'<nav class="sitenav-bar__crumb" aria-label="{esc(ui("youAreHere", lang))}" '
             f'data-i18n-attr="aria-label:sitenav.ui.youAreHere"><ol>{"".join(crumbs)}</ol></nav>')
    local = f'<div class="sitenav-bar__local">{local_html}</div>' if local_html else ""
    end = f'<div class="sitenav-bar__end">{end_html}</div>' if end_html else ""
    return f'<div class="sitenav-bar{SCHEMES[scheme]}">{crumb}{local}{end}</div>'


def render_next(page_id: str, prefix: str, lang: str = "en", scheme: str = "light") -> str:
    """The "Next in the story" card at the end of a page, with a quiet link to the previous page."""
    page = nav.page(page_id)
    target = nav.page(page["next"])
    previous = next((p for p in nav.PAGES if p.get("next") == page_id and page_id != "research.start"), None)
    back_to_start = target["id"] == "research.start"
    kicker_key = "backToStart" if back_to_start else "next"
    number = nav.step_number(target["id"])
    crosses = target["chapter"] != page["chapter"] and target["chapter"] != "library" and not back_to_start
    cross = ""
    if crosses:
        chapter = nav.chapter(target["chapter"])
        cross = (f'<span class="sitenav-next__cross">'
                 f'{esc(ui("startsChapter", lang, n=chapter["order"], chapter=_chapter_label(chapter["id"], lang)))}</span>')
    main = (f'<a class="sitenav-next__main" href="{esc(prefix + target["href"])}">'
            f'<span class="sitenav-next__kicker"><span{_i18n("ui." + kicker_key)}>{esc(ui(kicker_key, lang))}</span>'
            f'{f" · {esc(number)}" if number else ""}</span>'
            f'<span class="sitenav-next__title"{_i18n(target["id"])}>{esc(nav.label(target["id"], lang))}</span>'
            f'<span class="sitenav-next__teaser"{_i18n("teaser." + target["id"])}>{esc(target["teaser"].get(_code(lang)) or target["teaser"]["en"])}</span>'
            f'{cross}<span class="sitenav-next__go"><span{_i18n("ui.continue")}>{esc(ui("continue", lang))}</span>{ARROW}</span></a>')
    prev = ""
    if previous:
        prev = (f'<a class="sitenav-next__prev" href="{esc(prefix + previous["href"])}">'
                f'<span class="sitenav-arrow--back">{ARROW}</span><span><span{_i18n("ui.previous")}>{esc(ui("previous", lang))}</span>: '
                f'<span{_i18n(previous["id"])}>{esc(nav.label(previous["id"], lang))}</span></span></a>')
    return (f'<nav class="sitenav-next{SCHEMES[scheme]}" aria-label="{esc(ui("next", lang))}" '
            f'data-i18n-attr="aria-label:sitenav.ui.next">{main}{prev}</nav>')


def render_footer(page_id: str, prefix: str, lang: str = "en", sources_html: str = "", scheme: str = "light") -> str:
    """The one footer: brand, the story's chapters and the Library, then this page's own sources (optional)."""
    links = []
    for chapter in nav.CHAPTERS:
        first = nav.pages_in(chapter["id"])[0]
        number = f'<span class="sitenav-foot__num">{chapter["order"]}</span>' if chapter["id"] != "library" else ""
        links.append(f'<li><a href="{esc(prefix + first["href"])}">{number}'
                     f'<span{_i18n("chapter." + chapter["id"])}>{esc(_chapter_label(chapter["id"], lang))}</span></a></li>')
    sources = f'<div class="sitenav-foot__sources">{sources_html}</div>' if sources_html else ""
    return (f'<footer class="sitenav-foot{SCHEMES[scheme]}" data-sitenav-foot="{esc(page_id)}"><div class="sitenav-foot__inner">'
            f'{_brand(prefix, lang).replace("sitenav__brand", "sitenav-foot__brand", 1)}'
            f'<nav class="sitenav-foot__story" aria-label="{esc(ui("story", lang))}" data-i18n-attr="aria-label:sitenav.ui.story">'
            f'<ol>{"".join(links)}</ol></nav>{sources}</div></footer>')


def render_back(exempt_href: str, lang: str = "en", scheme: str = "light") -> str:
    """For full-screen pages without the header (decks, the map widget): one link back into the site."""
    target = nav.page(nav.EXEMPT[exempt_href])
    return (f'<a class="sitenav-back{SCHEMES[scheme]}" href="{esc(nav.rel(exempt_href, target["href"]))}">'
            f'<span class="sitenav-arrow--back">{ARROW}</span><span{_i18n("ui.backToSite")}>{esc(ui("backToSite", lang))}</span></a>')


SITE_NAV_CSS = r"""
/* Site navigation (src/site_nav_ui.py). Tokens live on :root (light); a host overrides them on any ancestor,
   e.g. `.hud-topbar { --sitenav-fg: var(--fg); }`. sitenav-dark forces dark, sitenav-auto follows the OS. */
:root {
  --sitenav-bg: #fbfbf8; --sitenav-surface: #ffffff; --sitenav-fg: #16211f; --sitenav-muted: #56635f;
  --sitenav-line: #dde3e0; --sitenav-hover: #eef3f0; --sitenav-accent: #12614c; --sitenav-on-accent: #ffffff;
  --sitenav-soft: #e3f0ea; --sitenav-focus: #0a74b8; --sitenav-shadow: 0 18px 40px -22px rgba(14, 33, 28, .45);
  --sitenav-font: system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --sitenav-max: 1320px; --sitenav-gutter: 16px;
}
.sitenav-dark {
  --sitenav-bg: #11171a; --sitenav-surface: #172024; --sitenav-fg: #e6ece9; --sitenav-muted: #9daaa5;
  --sitenav-line: #29343a; --sitenav-hover: #1d282c; --sitenav-accent: #5cc4a4; --sitenav-on-accent: #07120e;
  --sitenav-soft: #193a30; --sitenav-focus: #6cb6ff; --sitenav-shadow: 0 18px 40px -22px rgba(0, 0, 0, .8);
}
@media (prefers-color-scheme: dark) {
  .sitenav-auto {
    --sitenav-bg: #11171a; --sitenav-surface: #172024; --sitenav-fg: #e6ece9; --sitenav-muted: #9daaa5;
    --sitenav-line: #29343a; --sitenav-hover: #1d282c; --sitenav-accent: #5cc4a4; --sitenav-on-accent: #07120e;
    --sitenav-soft: #193a30; --sitenav-focus: #6cb6ff; --sitenav-shadow: 0 18px 40px -22px rgba(0, 0, 0, .8);
  }
}

/* An explicit choice on <html> beats the OS: html.sitenav-light or html.sitenav-dark overrides sitenav-auto. */
.sitenav-light .sitenav-auto {
  --sitenav-bg: #fbfbf8; --sitenav-surface: #ffffff; --sitenav-fg: #16211f; --sitenav-muted: #56635f;
  --sitenav-line: #dde3e0; --sitenav-hover: #eef3f0; --sitenav-accent: #12614c; --sitenav-on-accent: #ffffff;
  --sitenav-soft: #e3f0ea; --sitenav-focus: #0a74b8; --sitenav-shadow: 0 18px 40px -22px rgba(14, 33, 28, .45);
}
.sitenav-dark .sitenav-auto {
  --sitenav-bg: #11171a; --sitenav-surface: #172024; --sitenav-fg: #e6ece9; --sitenav-muted: #9daaa5;
  --sitenav-line: #29343a; --sitenav-hover: #1d282c; --sitenav-accent: #5cc4a4; --sitenav-on-accent: #07120e;
  --sitenav-soft: #193a30; --sitenav-focus: #6cb6ff; --sitenav-shadow: 0 18px 40px -22px rgba(0, 0, 0, .8);
}

/* Resets: page styles for links, lists and summaries must not leak into the navigation. */
.sitenav, .sitenav-bar, .sitenav-next, .sitenav-back, .sitenav-skip { font-family: var(--sitenav-font); box-sizing: border-box; }
.sitenav *, .sitenav-bar *, .sitenav-next * { box-sizing: border-box; }
.sitenav ol, .sitenav-bar ol, .sitenav__menu ol { list-style: none; margin: 0; padding: 0; }
.sitenav li, .sitenav-bar li, .sitenav__menu li { margin: 0; padding: 0; }
.sitenav a, .sitenav-bar a, .sitenav-next a, .sitenav-back, .sitenav__menu a { text-decoration: none; }
.sitenav__menu { font-family: var(--sitenav-font); font-size: 14px; line-height: 1.3; color: var(--sitenav-fg); }
.sitenav__menu * { box-sizing: border-box; }
.sitenav__menu a:focus-visible, .sitenav__menu summary:focus-visible { outline: 3px solid var(--sitenav-focus); outline-offset: 2px; border-radius: 8px; }
.sitenav a:focus-visible, .sitenav summary:focus-visible, .sitenav-bar a:focus-visible, .sitenav-next a:focus-visible,
.sitenav-back:focus-visible, .sitenav-skip:focus-visible { outline: 3px solid var(--sitenav-focus); outline-offset: 2px; border-radius: 8px; }
.sitenav-arrow { display: inline-block; flex: none; vertical-align: -3px; }
.sitenav-arrow--back .sitenav-arrow { transform: scaleX(-1); }
[dir="rtl"] .sitenav-arrow { transform: scaleX(-1); }
[dir="rtl"] .sitenav-arrow--back .sitenav-arrow { transform: none; }

/* Skip link: first focusable element on every page. */
.sitenav-skip { position: absolute; inset-inline-start: 12px; top: -80px; z-index: 1000; padding: 10px 16px; border-radius: 10px;
  background: var(--sitenav-surface); color: var(--sitenav-fg); border: 1px solid var(--sitenav-line); font-size: 14px; font-weight: 600; }
.sitenav-skip:focus { top: 12px; }

/* Header */
.sitenav { position: sticky; top: 0; z-index: 900; background: var(--sitenav-bg); color: var(--sitenav-fg);
  border-bottom: 1px solid var(--sitenav-line); font-size: 14px; line-height: 1.3; }
.sitenav__row { display: flex; align-items: center; gap: 14px; min-height: 56px;
  padding: 6px max(var(--sitenav-gutter), calc((100% - var(--sitenav-max)) / 2 + var(--sitenav-gutter))); }
.sitenav__brand { display: inline-flex; align-items: center; gap: 10px; min-height: 44px; color: var(--sitenav-fg); font-weight: 700;
  font-size: 15px; letter-spacing: -.01em; white-space: nowrap; flex: none; }
.sitenav-mark { color: var(--sitenav-accent); flex: none; }
.sitenav__steps { flex: 1 1 auto; min-width: 0; }
.sitenav__steps ol { display: flex; align-items: center; gap: 2px; }
.sitenav__item + .sitenav__item:not(.sitenav__item--library)::before { content: "\203A"; direction: ltr; unicode-bidi: isolate;
  color: var(--sitenav-muted); padding: 0 4px; font-size: 16px; }
[dir="rtl"] .sitenav__item + .sitenav__item:not(.sitenav__item--library)::before { content: "\2039"; }
.sitenav__item--library { margin-inline-start: 14px; padding-inline-start: 14px; border-inline-start: 1px solid var(--sitenav-line); }
.sitenav__step { display: inline-flex; align-items: center; gap: 8px; min-height: 44px; padding: 6px 12px; border-radius: 10px;
  color: var(--sitenav-muted); font-weight: 600; white-space: nowrap; }
.sitenav__step:hover { background: var(--sitenav-hover); color: var(--sitenav-fg); }
.sitenav__step.is-current { color: var(--sitenav-fg); background: var(--sitenav-soft); }
.sitenav__num { display: inline-grid; place-items: center; width: 22px; height: 22px; border-radius: 50%; flex: none;
  border: 1.5px solid currentColor; font-size: 12px; font-weight: 700; font-variant-numeric: tabular-nums; }
.sitenav__step.is-current .sitenav__num { background: var(--sitenav-accent); border-color: var(--sitenav-accent); color: var(--sitenav-on-accent); }
.sitenav__num.sitenav__num--library { border: 0; border-radius: 0; background: none; color: inherit; }
.sitenav__step.is-current .sitenav__num--library { background: none; color: var(--sitenav-accent); }
.sitenav__here { display: none; min-width: 0; flex: 1 1 auto; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
  color: var(--sitenav-fg); font-weight: 600; }
.sitenav__end { display: flex; align-items: center; gap: 8px; flex: none; margin-inline-start: auto; }
.sitenav__slot { display: flex; align-items: center; }
/* A language select dropped into a slot (the drafts) gets a full-size target. */
.sitenav__slot select { min-height: 44px; border-radius: 10px; }

/* All pages menu */
.sitenav__menu { position: relative; }
.sitenav__toggle { display: inline-flex; align-items: center; gap: 8px; min-height: 44px; padding: 6px 14px; border-radius: 10px;
  border: 1px solid var(--sitenav-line); background: var(--sitenav-surface); color: var(--sitenav-fg); font-weight: 600;
  cursor: pointer; list-style: none; white-space: nowrap; user-select: none; }
.sitenav__toggle::-webkit-details-marker { display: none; }
.sitenav__toggle::marker { content: ""; }
.sitenav__toggle:hover { background: var(--sitenav-hover); }
.sitenav__menu[open] > .sitenav__toggle { border-color: var(--sitenav-accent); }
.sitenav__menu[open] > .sitenav__toggle .sitenav-chevron { transform: rotate(180deg); }
.sitenav-chevron { transition: transform .15s ease; }
.sitenav__toggle-narrow { display: none; }
.sitenav__panel { position: absolute; inset-inline-end: 0; top: calc(100% + 8px); width: min(920px, calc(100vw - 32px));
  max-height: calc(100vh - 96px); overflow: auto; padding: 18px; border-radius: 14px; background: var(--sitenav-surface);
  color: var(--sitenav-fg); border: 1px solid var(--sitenav-line); box-shadow: var(--sitenav-shadow); z-index: 950; }
.sitenav__cols { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px; }
.sitenav__colhead { display: flex; align-items: center; gap: 8px; margin: 0 0 8px; padding: 0 8px 8px; border-bottom: 1px solid var(--sitenav-line);
  font-size: 12px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: var(--sitenav-muted); }
.sitenav__colhead .sitenav__num { width: 20px; height: 20px; font-size: 11px; letter-spacing: 0; }
.sitenav__page { display: flex; align-items: center; gap: 8px; min-height: 44px; padding: 8px; border-radius: 8px;
  color: var(--sitenav-fg); font-weight: 500; }
.sitenav__page:hover { background: var(--sitenav-hover); }
.sitenav__page[aria-current="page"] { background: var(--sitenav-soft); color: var(--sitenav-fg); font-weight: 700;
  box-shadow: inset 3px 0 0 var(--sitenav-accent); }
[dir="rtl"] .sitenav__page[aria-current="page"] { box-shadow: inset -3px 0 0 var(--sitenav-accent); }
.sitenav__page--sub { color: var(--sitenav-muted); font-size: 13px; }
.sitenav__pnum { min-width: 26px; color: var(--sitenav-muted); font-size: 12px; font-variant-numeric: tabular-nums; }
.sitenav__deck { display: inline-flex; align-items: center; min-height: 44px; margin-inline-start: 34px; padding: 0 8px; border-radius: 6px;
  color: var(--sitenav-accent); font-size: 12px; font-weight: 600; }
.sitenav__deck:hover { background: var(--sitenav-hover); }
.sitenav__menu:not([open]) > .sitenav__panel { display: none; }
.sitenav__menu--inline .sitenav__panel { position: static; width: auto; max-height: none; box-shadow: none; margin-top: 8px; }
.sitenav__menu--inline .sitenav__cols { grid-template-columns: minmax(0, 1fr); }

/* Compact variant: inside a host bar, so no background, border or stickiness of its own. */
.sitenav--compact { position: static; display: flex; align-items: center; gap: 10px; min-width: 0; background: transparent; border: 0; }
/* In a host bar the menu opens across the bar: the host (positioned) is the containing block. */
.sitenav--compact .sitenav__menu { position: static; }
.sitenav--compact .sitenav__panel { inset-inline: 0; width: auto; }

/* Second bar: breadcrumb, then the page's own navigation, then an end slot. */
.sitenav-bar { display: flex; align-items: center; flex-wrap: wrap; gap: 8px 16px;
  padding: 8px max(var(--sitenav-gutter), calc((100% - var(--sitenav-max)) / 2 + var(--sitenav-gutter)));
  border-bottom: 1px solid var(--sitenav-line); background: var(--sitenav-bg); color: var(--sitenav-muted); font-size: 13px; }
.sitenav-bar__crumb ol { display: flex; align-items: center; flex-wrap: wrap; gap: 4px; }
.sitenav-bar__crumb li + li::before { content: "\203A"; direction: ltr; unicode-bidi: isolate; padding: 0 6px; color: var(--sitenav-muted); }
[dir="rtl"] .sitenav-bar__crumb li + li::before { content: "\2039"; }
.sitenav-bar__crumb a { color: var(--sitenav-muted); display: inline-flex; align-items: center; min-height: 32px; }
.sitenav-bar__crumb a:hover { color: var(--sitenav-fg); text-decoration: underline; text-underline-offset: 3px; }
.sitenav-bar__crumb [aria-current="page"] { color: var(--sitenav-fg); font-weight: 600; }
.sitenav-bar__local { flex: 1 1 auto; min-width: 0; }
.sitenav-bar__end { margin-inline-start: auto; display: flex; flex-wrap: nowrap; align-items: center; gap: 8px; min-width: 0; }

/* Next in the story */
.sitenav-next { display: grid; gap: 10px; max-width: var(--sitenav-max); margin: 48px auto 32px; padding: 0 var(--sitenav-gutter);
  box-sizing: border-box; color: var(--sitenav-fg); }
.sitenav-next__main { display: grid; gap: 6px; padding: 22px 24px; border-radius: 16px; border: 1px solid var(--sitenav-line);
  background: var(--sitenav-surface); color: var(--sitenav-fg); transition: border-color .15s ease, transform .15s ease; }
.sitenav-next__main:hover { border-color: var(--sitenav-accent); transform: translateY(-2px); }
.sitenav-next__kicker { font-size: 12px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: var(--sitenav-accent); }
.sitenav-next__title { font-size: clamp(22px, 2.4vw, 30px); font-weight: 700; letter-spacing: -.02em; line-height: 1.15; }
.sitenav-next__teaser { max-width: 70ch; color: var(--sitenav-muted); font-size: 15px; line-height: 1.5; }
.sitenav-next__cross { justify-self: start; padding: 4px 10px; border-radius: 999px; background: var(--sitenav-soft); color: var(--sitenav-fg);
  font-size: 12px; font-weight: 600; }
.sitenav-next__go { display: inline-flex; align-items: center; gap: 8px; justify-self: start; margin-top: 6px; min-height: 44px; padding: 10px 18px;
  border-radius: 10px; background: var(--sitenav-accent); color: var(--sitenav-on-accent); font-weight: 700; font-size: 15px; }
.sitenav-next__prev { display: inline-flex; align-items: center; gap: 8px; justify-self: start; min-height: 44px; padding: 8px 4px;
  color: var(--sitenav-muted); font-size: 14px; }
.sitenav-next__prev:hover { color: var(--sitenav-fg); text-decoration: underline; text-underline-offset: 3px; }

/* One footer for every page */
.sitenav-foot { margin-top: 24px; border-top: 1px solid var(--sitenav-line); background: var(--sitenav-bg); color: var(--sitenav-muted);
  font-family: var(--sitenav-font); font-size: 14px; }
.sitenav-foot__inner { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 28px; max-width: var(--sitenav-max); margin: 0 auto;
  padding: 20px var(--sitenav-gutter) 28px; box-sizing: border-box; }
.sitenav-foot__num { margin-inline-end: 6px; color: var(--sitenav-muted); font-variant-numeric: tabular-nums; }
.sitenav-foot__brand { display: inline-flex; align-items: center; gap: 10px; min-height: 44px; color: var(--sitenav-fg); font-weight: 700; text-decoration: none; }
.sitenav-foot__story ol { display: flex; flex-wrap: wrap; gap: 4px 6px; list-style: none; margin: 0; padding: 0; }
.sitenav-foot__story li { margin: 0; padding: 0; }
.sitenav-foot__story a { display: inline-flex; align-items: center; min-height: 44px; padding: 0 10px; border-radius: 8px; color: var(--sitenav-fg);
  font-weight: 600; text-decoration: none; }
.sitenav-foot__story a:hover { background: var(--sitenav-hover); }
.sitenav-foot__sources { flex: 1 1 100%; display: flex; flex-wrap: wrap; align-items: center; gap: 4px 14px; padding-top: 12px;
  border-top: 1px solid var(--sitenav-line); }
.sitenav-foot__sources a { display: inline-flex; align-items: center; min-height: 44px; color: var(--sitenav-accent); font-weight: 600; }
.sitenav-foot a:focus-visible { outline: 3px solid var(--sitenav-focus); outline-offset: 2px; border-radius: 8px; }

/* Small helpers shared by the integrations */
.sitenav-pill { display: inline-flex; align-items: center; gap: 6px; min-height: 36px; padding: 4px 12px; border-radius: 999px;
  border: 1px solid var(--sitenav-line); background: var(--sitenav-surface); color: var(--sitenav-fg); font-size: 12px; font-weight: 600;
  text-decoration: none; white-space: nowrap; }
.sitenav-pill:hover { border-color: var(--sitenav-accent); }
.sitenav-newhere { margin: 12px 0 0; padding: 0 max(var(--sitenav-gutter), calc((100% - var(--sitenav-max)) / 2 + var(--sitenav-gutter)));
  font-family: var(--sitenav-font); font-size: 14px; }
.sitenav-newhere a { display: inline-flex; align-items: center; gap: 8px; min-height: 44px; padding: 6px 14px; border-radius: 10px;
  background: var(--sitenav-soft); color: var(--sitenav-fg); font-weight: 600; text-decoration: none; }
.sitenav-newhere a:hover { box-shadow: inset 0 0 0 1px var(--sitenav-accent); }
.sitenav-note { color: var(--sitenav-muted); font-family: var(--sitenav-font); font-size: 12px; white-space: nowrap; }
.sitenav-vh { position: absolute !important; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }

/* Back link for full-screen pages */
.sitenav-back { display: inline-flex; align-items: center; gap: 8px; min-height: 44px; padding: 8px 14px; border-radius: 10px;
  border: 1px solid var(--sitenav-line); background: var(--sitenav-surface); color: var(--sitenav-fg); font-family: var(--sitenav-font);
  font-size: 14px; font-weight: 600; }

/* Narrower screens: the brand keeps its mark, then the chapters collapse into one Menu. */
@media (max-width: 1180px) {
  .sitenav__brand-name { display: none; }
  .sitenav__item--library { margin-inline-start: 6px; padding-inline-start: 6px; }
}
@media (max-width: 900px) {
  .sitenav-bar__end { flex: 1 1 100%; flex-wrap: wrap; margin-inline-start: 0; }
  .sitenav-note { white-space: normal; }
  .sitenav__slot select { max-width: 96px; text-overflow: ellipsis; }
  .sitenav__row { min-height: 52px; gap: 10px; }
  .sitenav__steps { display: none; }
  .sitenav__here { display: block; }
  .sitenav__toggle-wide { display: none; }
  .sitenav__toggle-narrow { display: inline; }
  .sitenav__toggle { padding-inline: 12px; }
  .sitenav__panel { position: fixed; inset-inline: 8px; top: 60px; width: auto; max-height: calc(100vh - 72px); }
  .sitenav__cols { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 560px) {
  .sitenav__cols { grid-template-columns: minmax(0, 1fr); }
  .sitenav-next__main { padding: 18px; }
}
@media (prefers-reduced-motion: reduce) {
  .sitenav-chevron, .sitenav-next__main { transition: none; }
  .sitenav-next__main:hover { transform: none; }
}
@media print {
  .sitenav, .sitenav-bar, .sitenav-next, .sitenav-skip, .sitenav-back, .sitenav-newhere, .sitenav-foot__story { display: none !important; }
  /* Paper is white: the drafts print light, so their footer does too, whatever the OS or a stored dark theme says. */
  html .sitenav-auto, html.sitenav-dark .sitenav-auto {
    --sitenav-bg: #ffffff; --sitenav-surface: #ffffff; --sitenav-fg: #16211f; --sitenav-muted: #56635f;
    --sitenav-line: #dde3e0; --sitenav-hover: #eef3f0; --sitenav-accent: #12614c; --sitenav-on-accent: #ffffff;
    --sitenav-soft: #e3f0ea; --sitenav-focus: #0a74b8; --sitenav-shadow: none;
  }
}
"""


def page_shell(page_id: str, prefix: str, title: str, body_html: str, *, crumb: str | None = None,
               lang_mode: str = "en-nl") -> str:
    """A complete research-style page (the Library, the reading pages); see html_readability.page_shell."""
    from html_readability import page_shell as shell
    return shell(page_id, prefix, title, body_html, crumb=crumb, lang_mode=lang_mode)


def write_static_css(destination: Path) -> Path:
    """Write the stylesheet for pages that link it as a file (the prep guide and the solution drafts)."""
    destination = Path(destination)
    destination.write_text("/* Generated from src/site_nav_ui.py. Do not edit by hand. */\n" + SITE_NAV_CSS.lstrip(),
                           encoding="utf-8", newline="\n")
    return destination
