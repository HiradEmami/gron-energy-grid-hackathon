"""One site navigation: the data in src/site_nav.py is complete and consistent, and its stamped copies match it."""
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import site_nav  # noqa: E402
import stamp_site_nav  # noqa: E402


class SiteNavDataTests(unittest.TestCase):
    def test_the_story_chain_visits_every_page_once_and_returns_to_start(self):
        chain = site_nav.story_chain()
        self.assertEqual(sorted(chain), sorted(p['id'] for p in site_nav.PAGES))
        self.assertEqual(chain[0], 'research.start')
        self.assertEqual(chain[-1], 'library')
        self.assertEqual(site_nav.page('library')['next'], 'research.start')
        # The chain walks the chapters in order: Research, then Prep, then Solutions, then the Library.
        orders = [site_nav.chapter(site_nav.page(i)['chapter'])['order'] for i in chain]
        self.assertEqual(orders, sorted(orders))

    def test_every_page_exists_and_has_every_label(self):
        ids = [p['id'] for p in site_nav.PAGES]
        self.assertEqual(len(ids), len(set(ids)))
        for p in site_nav.PAGES:
            if p['id'] != 'library':  # built by src/build_library.py
                self.assertTrue((ROOT / p['href']).exists(), p['href'])
            for field in ('label', 'teaser'):
                self.assertEqual(set(p[field]), set(site_nav.LANGS), f"{p['id']} {field}")
                self.assertTrue(all(v.strip() for v in p[field].values()), f"{p['id']} {field}")
            if p.get('deck'):
                self.assertTrue((ROOT / p['deck']).exists(), p['deck'])
        for href in site_nav.EXEMPT:
            self.assertTrue((ROOT / href).exists(), href)

    def test_numbering_and_relative_prefixes(self):
        self.assertEqual([site_nav.step_number(i) for i in site_nav.story_chain()],
                         ['1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '2.1', '2.2', '2.3', '3.1', '3.2', '3.3', '3.4', ''])
        self.assertEqual(site_nav.prefix_for('index.html'), '')
        self.assertEqual(site_nav.prefix_for('pages/start.html'), '../')
        self.assertEqual(site_nav.prefix_for('hackathon-solution-draft/don-kompas/index.html'), '../../')
        self.assertEqual(site_nav.rel('pages/start.html', 'index.html'), '../index.html')

    def test_phrase_tables_are_complete_in_every_language_mode(self):
        keys = None
        for lang in ('en', 'nl', 'en-nl', 'fa', 'es-MX'):
            table = site_nav.i18n_table(lang)
            self.assertTrue(all(isinstance(v, str) and v.strip() for v in table.values()), lang)
            keys = keys or set(table)
            self.assertEqual(set(table), keys, lang)
        self.assertEqual(site_nav.i18n_table('en-nl'), site_nav.i18n_table('en'))
        with self.assertRaises(ValueError):
            site_nav.i18n_table('de')

    def test_read_docs_exist_and_documents_link_to_their_web_versions(self):
        slugs = [d['slug'] for d in site_nav.READ_DOCS]
        self.assertEqual(len(slugs), len(set(slugs)))
        sections = {s['id'] for s in site_nav.LIBRARY_SECTIONS}
        for doc in site_nav.READ_DOCS:
            self.assertTrue((ROOT / doc['source']).exists(), doc['source'])
            self.assertIn(doc['section'], sections)
        self.assertEqual(site_nav.doc_href('docs/fact-check/FINAL_REPORT.md', '../'), '../pages/read/fact-check.html')
        self.assertEqual(site_nav.doc_href('docs/unknown.md', '../'), '../docs/unknown.md')

    def test_the_drafts_carry_the_current_phrases(self):
        """The four-language sitenav block stamped into the drafts' i18n.js matches src/site_nav.py."""
        text = (ROOT / stamp_site_nav.I18N_JS).read_text(encoding='utf-8')
        start, end = stamp_site_nav.JS_MARKERS
        block = text[text.index(start):text.index(end) + len(end)]
        self.assertEqual(block, stamp_site_nav.i18n_block(), 'run `python -B src/stamp_site_nav.py --phrases-only` or npm run build')
        tables = json.loads(re.search(r'add\((\{.*\})\);', block, re.S).group(1))
        self.assertEqual(set(tables), set(site_nav.LANGS))


def _anchors(html):
    """(attributes, href) for every <a> in a page."""
    return [(m.group(0), re.search(r'href="([^"]*)"', m.group(0)).group(1))
            for m in re.finditer(r'<a\b[^>]*\bhref="[^"]*"[^>]*>', html)]


def _resolve(page_href, href):
    """Repo-relative target of a relative link on a page (query and fragment dropped)."""
    import posixpath
    return posixpath.normpath(posixpath.join(posixpath.dirname(page_href), href.split('#')[0].split('?')[0]))


# Pages that exist outside the story chain on purpose. The prep dashboard waits on the user's keep-or-retire decision.
ASIDES = set()


class SiteNavPageTests(unittest.TestCase):
    """Every page carries the same navigation, marks where the reader is, and leads on to the next page."""

    def test_every_page_carries_its_header_and_marks_itself(self):
        for p in site_nav.PAGES:
            html = (ROOT / p['href']).read_text(encoding='utf-8')
            self.assertIn(f'data-sitenav="{p["id"]}"', html, f'{p["href"]} has no site header')
            current = [href for attrs, href in _anchors(html) if 'aria-current="page"' in attrs]
            self.assertIn(p['href'], [_resolve(p['href'], h) for h in current], f'{p["href"]} is not marked current in its menu')

    def test_every_page_ends_with_the_next_page_in_the_story(self):
        for p in site_nav.PAGES:
            html = (ROOT / p['href']).read_text(encoding='utf-8')
            card = re.search(r'<nav class="sitenav-next.*?</nav>', html, re.S)
            self.assertIsNotNone(card, f'{p["href"]} has no Next card')
            target = site_nav.page(p['next'])['href']
            links = [_resolve(p['href'], h) for _, h in _anchors(card.group(0))]
            self.assertIn(target, links, f'{p["href"]} does not lead on to {target}')

    def test_the_root_page_reaches_every_page_in_one_click(self):
        html = (ROOT / 'index.html').read_text(encoding='utf-8')
        reachable = {_resolve('index.html', h) for _, h in _anchors(html)}
        missing = [p['href'] for p in site_nav.PAGES if p['href'] not in reachable]
        self.assertEqual(missing, [])

    def test_the_drafts_carry_a_fresh_render_of_the_navigation(self):
        for page_id in stamp_site_nav.DRAFT_PAGES:
            rel = site_nav.page(page_id)['href']
            html = (ROOT / rel).read_text(encoding='utf-8')
            for part, block in stamp_site_nav.page_blocks(page_id).items():
                self.assertIn(block, html, f'{rel}: stamped {part} has drifted; run npm run build')

    def test_every_published_page_belongs_to_the_navigation(self):
        known = {p['href'] for p in site_nav.PAGES} | set(site_nav.EXEMPT) | ASIDES
        known |= {f'pages/read/{d["slug"]}.html' for d in site_nav.READ_DOCS}
        published = [ROOT / 'index.html', ROOT / 'hackathon-idea-prep.html']
        published += list((ROOT / 'pages').rglob('*.html')) + list((ROOT / 'hackathon-solution-draft').rglob('*.html'))
        published += list((ROOT / 'assets').glob('*.html')) + list((ROOT / 'hackathon-idea-prep').glob('*.html'))
        stray = sorted(p.relative_to(ROOT).as_posix() for p in published if p.relative_to(ROOT).as_posix() not in known
                       and p.name != 'template.html')
        self.assertEqual(stray, [], 'add these pages to src/site_nav.py, EXEMPT or ASIDES')

    def test_library_and_reading_pages_link_only_to_files_that_exist(self):
        pages = ['pages/library.html'] + [f'pages/read/{d["slug"]}.html' for d in site_nav.READ_DOCS]
        broken = []
        for rel in pages:
            html = (ROOT / rel).read_text(encoding='utf-8')
            for _, href in _anchors(html):
                if href.startswith(('#', 'http://', 'https://', 'mailto:')):
                    continue
                target = _resolve(rel, href)
                if not (ROOT / target).exists():
                    broken.append(f'{rel}: {href}')
        self.assertEqual(broken[:10], [], f'{len(broken)} broken links')


if __name__ == '__main__':
    unittest.main()
