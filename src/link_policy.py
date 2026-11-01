"""Which external sites the published pages may link to.

The Energiegebiedsprofielen data terms (Partners in Energie portal) do not allow linking to the portal or to the
grid operators' websites without permission. Because the site publishes that data, pages name those sources
instead of linking them; every other source keeps its link. RESTRICTED_LINK_HOSTS is the single list:
source_link_html() applies it in Python, and SOURCE_LINK_JS gives page scripts the same rule as sourceLink().
"""
from __future__ import annotations

import html
import json
from urllib.parse import urlparse

# Host suffix -> the name shown instead of a link. Covers the Dutch grid operators (electricity, gas and hydrogen),
# their joint bodies and the portal; an operator with several domains lists each one.
RESTRICTED_LINK_NAMES = {
    "enexis.nl": "Enexis",
    "enexisgroep.nl": "Enexis",
    "liander.nl": "Liander",
    "alliander.com": "Alliander",
    "stedin.net": "Stedin",
    "stedin.nl": "Stedin",
    "tennet.eu": "TenneT",
    "tennet.org": "TenneT",
    "westlandinfra.nl": "Westland Infra",
    "rendo.nl": "Rendo",
    "rendonetwerken.nl": "Rendo",
    "coteq.nl": "Coteq",
    "coteqnetbeheer.nl": "Coteq",
    "enduris.nl": "Enduris",
    "gasunie.nl": "Gasunie",
    "gasunietransportservices.nl": "Gasunie Transport Services",
    "hynetwork.nl": "Hynetwork Services",
    "edsn.nl": "EDSN",
    "mffbas.nl": "MFFBAS",
    "gopacs.eu": "GOPACS",
    "netbeheernederland.nl": "Netbeheer Nederland",
    "partnersinenergie.nl": "Partners in Energie",
}
RESTRICTED_LINK_HOSTS = tuple(RESTRICTED_LINK_NAMES)
NAMED_SOURCE_TITLE = "Named, not linked: the data terms do not allow links to grid operators or the data portal."
NAMED_SOURCE_STYLE = "cursor:help;border-bottom:1px dotted currentColor;"


def restricted_link_name(url: str | None) -> str | None:
    """The organisation to name instead of linking, or None when the URL may be linked."""
    host = (urlparse(url or "").hostname or "").lower()
    for suffix in RESTRICTED_LINK_HOSTS:
        if host == suffix or host.endswith("." + suffix):
            return RESTRICTED_LINK_NAMES[suffix]
    return None


def is_restricted_link(url: str | None) -> bool:
    return restricted_link_name(url) is not None


def source_link_html(url: str, label_html: str, attrs: str = "", named_html: str | None = None) -> str:
    """An external link, or for a restricted host a named source without a link."""
    name = restricted_link_name(url)
    if name:
        return (f'<span class="source-named" title="{html.escape(NAMED_SOURCE_TITLE)}" style="{NAMED_SOURCE_STYLE}">'
                f'{named_html or html.escape(name)}</span>')
    extra = f" {attrs}" if attrs else ""
    return f'<a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener noreferrer"{extra}>{label_html} &nearr;</a>'


# The same rule for page scripts. Function and var declarations, so a page that includes it twice still runs.
SOURCE_LINK_JS = """
  // Named, not linked: the data terms do not allow links to grid operators or the data portal (src/link_policy.py).
  var RESTRICTED_LINK_NAMES = %s;
  function restrictedLinkName(url) {
    var host = '';
    try { host = new URL(String(url || ''), location.href).hostname.toLowerCase(); } catch (e) { return null; }
    for (var suffix in RESTRICTED_LINK_NAMES) {
      if (host === suffix || host.slice(-(suffix.length + 1)) === '.' + suffix) return RESTRICTED_LINK_NAMES[suffix];
    }
    return null;
  }
  function sourceLinkEsc(value) {
    return String(value).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; });
  }
  // labelHtml and namedHtml are trusted markup; url is escaped here.
  function sourceLink(url, labelHtml, attrs, namedHtml) {
    if (!url) return namedHtml || labelHtml;
    var name = restrictedLinkName(url);
    if (name) {
      var nl = /^nl/i.test(document.documentElement.lang || '');
      var tip = nl ? 'Genoemd, niet gelinkt: de datavoorwaarden staan geen links naar netbeheerders of het dataportaal toe.' : %s;
      return '<span class="source-named" title="' + sourceLinkEsc(tip) + '" style="%s">' + (namedHtml || sourceLinkEsc(name)) + '</span>';
    }
    return '<a href="' + sourceLinkEsc(url) + '" target="_blank" rel="noopener noreferrer"' + (attrs ? ' ' + attrs : '') + '>' + labelHtml + ' &nearr;</a>';
  }
""" % (json.dumps(RESTRICTED_LINK_NAMES, ensure_ascii=False), json.dumps(NAMED_SOURCE_TITLE), NAMED_SOURCE_STYLE)
