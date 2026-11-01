"""The published pages name grid operators and the data portal instead of linking them (src/link_policy.py)."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from link_policy import (  # noqa: E402
    RESTRICTED_LINK_HOSTS, SOURCE_LINK_JS, is_restricted_link, restricted_link_name, source_link_html,
)

RESTRICTED_HREF = re.compile(
    r'href="https?://[^"/]*?(?:^|[./])(' + '|'.join(re.escape(h) for h in RESTRICTED_LINK_HOSTS) + r')[/"]', re.I)
# A page builder that turns a source URL into a link without sourceLink(): href="' + x.url, href="${{x.url}}, etc.
RAW_SOURCE_HREF = re.compile(r'''href=\\?"(?:'\s*\+\s*(?:escapeHtml\()?|\$\{\{?)\s*[\w.]*\b(?:url|source_url)\b''')


def published_pages():
    pages = [ROOT / 'index.html', ROOT / 'hackathon-idea-prep.html']
    pages += sorted((ROOT / 'pages').rglob('*.html'))  # includes pages/read/
    pages += sorted((ROOT / 'hackathon-solution-draft').rglob('*.html'))
    return [p for p in pages if p.exists()]


class LinkPolicyTests(unittest.TestCase):
    def test_hosts_and_subdomains_are_matched_exactly(self):
        self.assertEqual(restricted_link_name('https://www.enexis.nl/zakelijk'), 'Enexis')
        self.assertEqual(restricted_link_name('https://edge-www.enexis.nl/v1/media/plan.pdf'), 'Enexis')
        self.assertEqual(restricted_link_name('https://capaciteitskaart.netbeheernederland.nl/info'), 'Netbeheer Nederland')
        self.assertEqual(restricted_link_name('https://www.edsn.nl/'), 'EDSN')
        # Operators publish under more than one domain, and their joint platforms count too.
        self.assertEqual(restricted_link_name('https://www.enexisgroep.nl/nieuws/x'), 'Enexis')
        self.assertEqual(restricted_link_name('https://www.rendonetwerken.nl/'), 'Rendo')
        self.assertEqual(restricted_link_name('https://www.gopacs.eu/nieuws/'), 'GOPACS')
        self.assertIsNone(restricted_link_name('https://notenexis.nl/'))
        self.assertIsNone(restricted_link_name('https://www.acm.nl/'))
        self.assertIsNone(restricted_link_name(''))
        self.assertFalse(is_restricted_link(None))

    def test_python_helper_names_restricted_sources_and_links_the_rest(self):
        named = source_link_html('https://www.mffbas.nl/', 'mffbas.nl', 'class="btn-chip"')
        self.assertNotIn('href', named)
        self.assertIn('>MFFBAS</span>', named)
        linked = source_link_html('https://www.acm.nl/?a=1&b="2"', 'ACM')
        self.assertIn('href="https://www.acm.nl/?a=1&amp;b=&quot;2&quot;"', linked)

    def test_published_pages_have_no_operator_links(self):
        offenders = []
        for page in published_pages():
            for match in RESTRICTED_HREF.finditer(page.read_text(encoding='utf-8')):
                offenders.append(f'{page.relative_to(ROOT).as_posix()}: {match.group(0)}')
        self.assertEqual(offenders, [])

    def test_page_builders_link_sources_only_through_the_policy(self):
        builders = sorted((ROOT / 'src').glob('*.py')) + [ROOT / 'hackathon-idea-prep' / 'build.py']
        offenders = []
        for path in builders:
            for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
                if RAW_SOURCE_HREF.search(line):
                    offenders.append(f'{path.relative_to(ROOT).as_posix()}:{number}')
        self.assertEqual(offenders, [], 'render source links with sourceLink() or source_link_html()')

    @unittest.skipUnless(shutil.which('node'), 'Node.js not available')
    def test_browser_helper_applies_the_same_rule(self):
        cases = ['https://www.enexis.nl/x', 'https://sub.stedin.net/y', 'https://www.cbs.nl/z', 'https://notenexis.nl/']
        script = (
            "globalThis.location = { href: 'https://example.org/' };"
            "globalThis.document = { documentElement: { lang: 'en' } };"
            + SOURCE_LINK_JS
            + f"console.log(JSON.stringify({json.dumps(cases)}.map(u => sourceLink(u, 'label'))));"
        )
        out = json.loads(subprocess.run(['node', '-e', script], capture_output=True, text=True, check=True).stdout)
        for url, html in zip(cases, out):
            self.assertEqual('href=' not in html, is_restricted_link(url), url)


if __name__ == '__main__':
    unittest.main()
