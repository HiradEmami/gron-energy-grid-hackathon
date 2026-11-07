"""Site navigation data: chapters, pages, story order and labels for every page of the project.

This is the single source of truth for what the site contains and in which order a reader meets it.
`src/site_nav_ui.py` renders the header, the "All pages" menu and the "Next in the story" card from it;
the research builders, the idea guide build and the static solution drafts all use the same data, so a
page is named the same way everywhere. Labels exist in English, Dutch, Farsi and Mexican Spanish:
research pages use en / nl / en-nl, the idea guide is English only, and the solution drafts use all four.
"""
from __future__ import annotations

import posixpath

LANGS = ("en", "nl", "fa", "es-MX")

BRAND = {"en": "Grid Congestion NL", "nl": "Netcongestie NL", "fa": "تراکم شبکهٔ هلند", "es-MX": "Congestión de la red NL"}

# Three numbered chapters tell the story; the Library sits beside them and is where readers check sources.
CHAPTERS = (
    {"id": "research", "order": 1, "label": {"en": "Research", "nl": "Onderzoek", "fa": "پژوهش", "es-MX": "Investigación"}},
    {"id": "prep", "order": 2, "label": {"en": "Ideas", "nl": "Ideeën", "fa": "ایده‌ها", "es-MX": "Ideas"}},
    {"id": "solutions", "order": 3, "label": {"en": "Solutions", "nl": "Oplossingen", "fa": "راه‌حل‌ها", "es-MX": "Soluciones"}},
    {"id": "library", "order": 4, "label": {"en": "Library", "nl": "Bibliotheek", "fa": "کتابخانه", "es-MX": "Biblioteca"}},
)

# Pages in story order. `next` defines the "Next in the story" chain; the Library closes it and points back to Start.
PAGES = (
    {"id": "research.start", "chapter": "research", "href": "pages/start.html", "next": "research.3d",
     "label": {"en": "Start here", "nl": "Begin hier", "fa": "از اینجا شروع کنید", "es-MX": "Empieza aquí"},
     "teaser": {"en": "The Dutch grid in three minutes: why it is full and what this site covers.",
                "nl": "Het Nederlandse net in drie minuten: waarom het vol is en wat deze site behandelt.",
                "fa": "شبکهٔ برق هلند در سه دقیقه: چرا پر است و این سایت به چه می‌پردازد.",
                "es-MX": "La red neerlandesa en tres minutos: por qué está llena y qué cubre este sitio."}},
    {"id": "research.3d", "chapter": "research", "href": "pages/grid_congestion_3d.html", "next": "research.scale",
     "label": {"en": "3D grid model", "nl": "3D-netmodel", "fa": "مدل سه‌بعدی شبکه", "es-MX": "Modelo 3D de la red"},
     "teaser": {"en": "See how congestion happens, step by step, in an illustrative 3D model.",
                "nl": "Zie stap voor stap hoe congestie ontstaat, in een illustratief 3D-model.",
                "fa": "ببینید تراکم شبکه چگونه گام‌به‌گام رخ می‌دهد، در یک مدل سه‌بعدی نمایشی.",
                "es-MX": "Mira paso a paso cómo se produce la congestión, en un modelo 3D ilustrativo."}},
    {"id": "research.scale", "chapter": "research", "href": "pages/congestion_scale_dashboard.html", "next": "research.atlas",
     "label": {"en": "Cost & scale", "nl": "Kosten & schaal", "fa": "هزینه و ابعاد", "es-MX": "Costo y escala"},
     "teaser": {"en": "How big is the problem? Costs, queues and capacity, each with its source.",
                "nl": "Hoe groot is het probleem? Kosten, wachtrijen en capaciteit, elk met bron.",
                "fa": "مشکل چقدر بزرگ است؟ هزینه‌ها، صف‌های انتظار و ظرفیت، هر کدام با منبع.",
                "es-MX": "¿Qué tan grande es el problema? Costos, filas de espera y capacidad, cada uno con su fuente."}},
    {"id": "research.atlas", "chapter": "research", "href": "index.html", "next": "research.market",
     "label": {"en": "Grid atlas", "nl": "Netatlas", "fa": "اطلس شبکه", "es-MX": "Atlas de la red"},
     "teaser": {"en": "The evidence, station by station: 119 Enexis substations on the map.",
                "nl": "Het bewijs, station voor station: 119 Enexis-stations op de kaart.",
                "fa": "شواهد، پست به پست: ۱۱۹ پست Enexis روی نقشه.",
                "es-MX": "La evidencia, subestación por subestación: 119 subestaciones de Enexis en el mapa."}},
    {"id": "research.market", "chapter": "research", "href": "pages/energy_market_nl.html", "next": "research.top5",
     "label": {"en": "Energy market", "nl": "Energiemarkt", "fa": "بازار انرژی", "es-MX": "Mercado de energía"},
     "teaser": {"en": "Who runs the system: grid operators, suppliers, EDSN and how market data flows.",
                "nl": "Wie het systeem draait: netbeheerders, leveranciers, EDSN en hoe marktdata stroomt.",
                "fa": "چه کسی سیستم را اداره می‌کند: اپراتورهای شبکه، تأمین‌کنندگان، EDSN و جریان داده‌های بازار.",
                "es-MX": "Quién opera el sistema: operadores de red, suministradores, EDSN y cómo fluyen los datos del mercado."}},
    {"id": "research.top5", "chapter": "research", "href": "pages/grid_congestion_nl.html", "next": "prep.powerup",
     "label": {"en": "Costs & top-5 solutions", "nl": "Kosten & top-5 oplossingen", "fa": "هزینه‌ها و ۵ راه‌حل برتر", "es-MX": "Costos y 5 mejores soluciones"},
     "short": {"en": "Top-5 solutions", "nl": "Top-5 oplossingen", "fa": "۵ راه‌حل برتر", "es-MX": "5 mejores soluciones"},
     "teaser": {"en": "What can be done: what congestion costs, and five directions that ease it.",
                "nl": "Wat er kan: wat congestie kost, en vijf richtingen die haar verlichten.",
                "fa": "چه می‌توان کرد: هزینهٔ تراکم شبکه و پنج مسیری که آن را کاهش می‌دهند.",
                "es-MX": "Qué se puede hacer: cuánto cuesta la congestión y cinco líneas que la alivian."}},
    {"id": "prep.powerup", "chapter": "prep", "href": "pages/powerup_drenthe.html", "next": "prep.ideas",
     "label": {"en": "PowerUp Drenthe 2026", "nl": "PowerUp Drenthe 2026", "fa": "PowerUp Drenthe 2026", "es-MX": "PowerUp Drenthe 2026"},
     "teaser": {"en": "Where the questions came from: the PowerUp Drenthe 2026 hackathon's five tracks and the regional context.",
                "nl": "Waar de vragen vandaan komen: de vijf tracks van de PowerUp Drenthe 2026-hackathon en de regionale context.",
                "fa": "سرچشمهٔ پرسش‌ها: پنج مسیر هکاتون PowerUp Drenthe 2026 و زمینهٔ منطقه‌ای.",
                "es-MX": "De dónde salieron las preguntas: los cinco tracks del hackatón PowerUp Drenthe 2026 y el contexto regional."}},
    {"id": "prep.ideas", "chapter": "prep", "href": "pages/hackathon_winning_ideas.html", "next": "prep.guide",
     "label": {"en": "Ideas compared", "nl": "Ideeën vergeleken", "fa": "مقایسهٔ ایده‌ها", "es-MX": "Ideas comparadas"},
     "teaser": {"en": "Ten ideas, weighed by three separate review panels whose votes are never pooled.",
                "nl": "Tien ideeën, gewogen door drie afzonderlijke reviewpanels waarvan de stemmen nooit worden samengevoegd.",
                "fa": "ده ایده، سنجیده‌شده توسط سه هیئت بررسی جداگانه که آرایشان هرگز با هم جمع نمی‌شود.",
                "es-MX": "Diez ideas, evaluadas por tres paneles de revisión independientes cuyos votos nunca se suman."}},
    {"id": "prep.guide", "chapter": "prep", "href": "hackathon-idea-prep.html", "next": "solutions.overview",
     "label": {"en": "Idea guide", "nl": "Ideeëngids", "fa": "راهنمای ایده‌ها", "es-MX": "Guía de ideas"},
     "langs": ("en",),
     "teaser": {"en": "The shortlisted three in depth: data, demo plan, pitch and open questions.",
                "nl": "De drie ideeën van de shortlist in detail: data, demoplan, pitch en open vragen.",
                "fa": "سه ایدهٔ برگزیده به‌تفصیل: داده، طرح دمو، ارائه و پرسش‌های باز.",
                "es-MX": "Las tres ideas finalistas a fondo: datos, plan de demo, pitch y preguntas abiertas."}},
    {"id": "solutions.overview", "chapter": "solutions", "href": "hackathon-solution-draft/index.html", "next": "solutions.buurtsynergie",
     "label": {"en": "Our solutions", "nl": "Onze oplossingen", "fa": "راه‌حل‌های ما", "es-MX": "Nuestras soluciones"},
     "teaser": {"en": "Three working demos, each with its own pitch deck.",
                "nl": "Drie werkende demo's, elk met een eigen pitchdeck.",
                "fa": "سه دموی کارا، هر کدام با ارائهٔ خودش.",
                "es-MX": "Tres demos funcionales, cada una con su propio pitch."}},
    {"id": "solutions.buurtsynergie", "chapter": "solutions", "href": "hackathon-solution-draft/buurtsynergie/index.html",
     "deck": "hackathon-solution-draft/buurtsynergie/presentation.html", "next": "solutions.donkompas",
     "label": {"en": "BuurtSynergie", "nl": "BuurtSynergie", "fa": "BuurtSynergie", "es-MX": "BuurtSynergie"},
     "teaser": {"en": "Share one grid limit as a business park, and see who pays the shared peak.",
                "nl": "Deel als bedrijventerrein één netgrens en zie wie de gedeelde piek betaalt.",
                "fa": "یک سقف شبکه را در شهرک صنعتی با هم تقسیم کنید و ببینید چه کسی هزینهٔ پیک مشترک را می‌دهد.",
                "es-MX": "Comparte un límite de red como parque industrial y mira quién paga el pico compartido."}},
    {"id": "solutions.donkompas", "chapter": "solutions", "href": "hackathon-solution-draft/don-kompas/index.html",
     "deck": "hackathon-solution-draft/don-kompas/presentation.html", "next": "solutions.maatregelpaspoort",
     "label": {"en": "DON-Kompas", "nl": "DON-Kompas", "fa": "DON-Kompas", "es-MX": "DON-Kompas"},
     "teaser": {"en": "Choose which work packages to investigate first, and see exactly what would change the answer.",
                "nl": "Kies welke werkpakketten je eerst onderzoekt, en zie precies wat het antwoord zou veranderen.",
                "fa": "انتخاب کنید کدام بسته‌های کاری اول بررسی شوند و دقیقاً ببینید چه چیزی پاسخ را تغییر می‌دهد.",
                "es-MX": "Elige qué paquetes de trabajo investigar primero y mira exactamente qué cambiaría la respuesta."}},
    {"id": "solutions.maatregelpaspoort", "chapter": "solutions", "href": "hackathon-solution-draft/maatregelpaspoort/index.html",
     "deck": "hackathon-solution-draft/maatregelpaspoort/presentation.html", "next": "library",
     "label": {"en": "MaatregelPaspoort", "nl": "MaatregelPaspoort", "fa": "MaatregelPaspoort", "es-MX": "MaatregelPaspoort"},
     "teaser": {"en": "Turn a station's planning record into the next good question for the grid operator.",
                "nl": "Maak van het planningsrecord van een station de volgende goede vraag aan de netbeheerder.",
                "fa": "سابقهٔ برنامه‌ریزی یک پست را به پرسش خوب بعدی برای اپراتور شبکه تبدیل کنید.",
                "es-MX": "Convierte el registro de planeación de una subestación en la siguiente buena pregunta para el operador de red."}},
    {"id": "library", "chapter": "library", "href": "pages/library.html", "next": "research.start",
     "label": {"en": "Library", "nl": "Bibliotheek", "fa": "کتابخانه", "es-MX": "Biblioteca"},
     "teaser": {"en": "Every document, dataset and figure behind the numbers.",
                "nl": "Elk document, elke dataset en elke figuur achter de cijfers.",
                "fa": "همهٔ اسناد، داده‌ها و تصاویر پشت این اعداد.",
                "es-MX": "Cada documento, conjunto de datos y figura detrás de los números."}},
)

# Pages that keep their own full-screen chrome and only carry a "Back to the site" link.
EXEMPT = {
    "hackathon-solution-draft/buurtsynergie/presentation.html": "solutions.buurtsynergie",
    "hackathon-solution-draft/don-kompas/presentation.html": "solutions.donkompas",
    "hackathon-solution-draft/maatregelpaspoort/presentation.html": "solutions.maatregelpaspoort",
    "assets/enexis_congestion_map_inline_widget.html": "research.atlas",
}

# Fixed interface words used by the header, the menu and the Next card.
UI = {
    "skip": {"en": "Skip to content", "nl": "Naar de inhoud", "fa": "پرش به محتوا", "es-MX": "Saltar al contenido"},
    "allPages": {"en": "All pages", "nl": "Alle pagina's", "fa": "همهٔ صفحه‌ها", "es-MX": "Todas las páginas"},
    "menu": {"en": "Menu", "nl": "Menu", "fa": "منو", "es-MX": "Menú"},
    "story": {"en": "The story", "nl": "Het verhaal", "fa": "داستان", "es-MX": "La historia"},
    "youAreHere": {"en": "You are here", "nl": "Je bent hier", "fa": "شما اینجا هستید", "es-MX": "Estás aquí"},
    "next": {"en": "Next in the story", "nl": "Volgende in het verhaal", "fa": "بعدی در داستان", "es-MX": "Siguiente en la historia"},
    "continue": {"en": "Continue", "nl": "Verder", "fa": "ادامه", "es-MX": "Continuar"},
    "previous": {"en": "Previous", "nl": "Vorige", "fa": "قبلی", "es-MX": "Anterior"},
    "startsChapter": {"en": "Starts chapter {n}: {chapter}", "nl": "Begint hoofdstuk {n}: {chapter}",
                      "fa": "آغاز فصل {n}: {chapter}", "es-MX": "Comienza el capítulo {n}: {chapter}"},
    "backToStart": {"en": "Back to the start", "nl": "Terug naar het begin", "fa": "بازگشت به آغاز", "es-MX": "Volver al inicio"},
    "backToSite": {"en": "Back to the site", "nl": "Terug naar de site", "fa": "بازگشت به سایت", "es-MX": "Volver al sitio"},
    "englishOnly": {"en": "English only", "nl": "Alleen Engels", "fa": "فقط انگلیسی", "es-MX": "Solo en inglés"},
    "demo": {"en": "Demo", "nl": "Demo", "fa": "دمو", "es-MX": "Demo"},
    "pitchDeck": {"en": "Pitch deck", "nl": "Pitchdeck", "fa": "ارائه", "es-MX": "Pitch"},
    "nextIdea": {"en": "Next: {name}", "nl": "Volgende: {name}", "fa": "بعدی: {name}", "es-MX": "Siguiente: {name}"},
    "tools": {"en": "Tools", "nl": "Tools", "fa": "ابزارها", "es-MX": "Herramientas"},
    "language": {"en": "Language", "nl": "Taal", "fa": "زبان", "es-MX": "Idioma"},
    "chapterOf": {"en": "Chapter {n} of 3", "nl": "Hoofdstuk {n} van 3", "fa": "فصل {n} از ۳", "es-MX": "Capítulo {n} de 3"},
    "newHere": {"en": "New here? Start with the story (3 min)", "nl": "Nieuw hier? Begin bij het verhaal (3 min)",
                "fa": "تازه آمده‌اید؟ از داستان شروع کنید (۳ دقیقه)", "es-MX": "¿Eres nuevo? Empieza por la historia (3 min)"},
}

# Documents that get a rendered web version (pages/read/<slug>.html), grouped by Library section.
# Raw Markdown is not rendered on GitHub Pages, so pages link these instead of the .md file.
READ_DOCS = (
    {"slug": "vol-01-problem", "source": "docs/reading_series/01_Problem_Description_and_National_Grid_Scarcity.md", "section": "series"},
    {"slug": "vol-02-market", "source": "docs/reading_series/02_Dutch_Energy_Market_EDSN_and_Sector_Architecture.md", "section": "series"},
    {"slug": "vol-03-atlas", "source": "docs/reading_series/03_Regional_GIS_Congestion_Atlas_5_Provinces_119_Stations.md", "section": "series"},
    {"slug": "vol-04-root-causes", "source": "docs/reading_series/04_Root_Causes_Industrial_Electrification_and_Dunkelflaute.md", "section": "series"},
    {"slug": "vol-05-network", "source": "docs/reading_series/05_Network_Topology_AC_DistFlow_and_Power_Electronics.md", "section": "series"},
    {"slug": "vol-06-solutions", "source": "docs/reading_series/06_Solutions_Compendium_Contracts_Energy_Hubs_and_GOPACS.md", "section": "series"},
    {"slug": "vol-07-data-governance", "source": "docs/reading_series/07_Data_Governance_65_Column_Schema_Audit_and_Glossary.md", "section": "series"},
    {"slug": "technical-report", "source": "docs/Enexis_Grid_Congestion_Technical_Report.md", "section": "reports"},
    {"slug": "economics-and-top5", "source": "docs/Dutch_Grid_Congestion_Economics_and_Top5_Solutions.md", "section": "reports"},
    {"slug": "energy-market-structure", "source": "docs/Dutch_Energy_Industry_and_Market_Structure.md", "section": "reports"},
    {"slug": "data-schema-and-lineage", "source": "docs/Data_Schema_Lineage_and_Solutions_Leads.md", "section": "reports"},
    {"slug": "fact-check", "source": "docs/fact-check/FINAL_REPORT.md", "section": "evidence"},
    {"slug": "fact-check-economics", "source": "docs/fact-check/economics.md", "section": "evidence"},
    {"slug": "fact-check-engineering", "source": "docs/fact-check/engineering.md", "section": "evidence"},
    {"slug": "fact-check-market-policy", "source": "docs/fact-check/market-policy.md", "section": "evidence"},
    {"slug": "fact-check-evidence", "source": "docs/fact-check/evidence/README.md", "section": "evidence"},
    {"slug": "audit-log", "source": "docs/Adversarial_Audit_and_Revision_Log.md", "section": "evidence", "history": True},
    {"slug": "panel-astra", "source": "docs/fact-check/hackathon/FINAL_REPORT.md", "section": "panels"},
    {"slug": "panel-argon", "source": "docs/fact-check/hackathon/argon/FINAL_REPORT.md", "section": "panels"},
    {"slug": "panel-fable", "source": "docs/fact-check/hackathon/fable/PANEL_REPORT.md", "section": "panels"},
    {"slug": "panel-brief", "source": "docs/fact-check/hackathon/REVIEW_BRIEF.md", "section": "panels"},
    {"slug": "panel-claims", "source": "docs/fact-check/hackathon/claims.md", "section": "panels"},
    {"slug": "event-requirements", "source": "docs/fact-check/hackathon/requirements.md", "section": "panels"},
    {"slug": "data-kit", "source": "hackathon-idea-prep/kit/README.md", "section": "data"},
    {"slug": "about-the-project", "source": "README.md", "section": "about"},
    {"slug": "architecture", "source": "ARCHITECTURE.md", "section": "about"},
)

LIBRARY_SECTIONS = (
    {"id": "series", "label": {"en": "Reading series", "nl": "Leesreeks", "fa": "مجموعهٔ خواندنی", "es-MX": "Serie de lectura"}},
    {"id": "reports", "label": {"en": "Reports", "nl": "Rapporten", "fa": "گزارش‌ها", "es-MX": "Informes"}},
    {"id": "evidence", "label": {"en": "Evidence & fact check", "nl": "Bewijs & factcheck", "fa": "شواهد و راستی‌آزمایی", "es-MX": "Evidencia y verificación"}},
    {"id": "panels", "label": {"en": "Hackathon review panels", "nl": "Reviewpanels hackathon", "fa": "هیئت‌های بررسی هکاتون", "es-MX": "Paneles de revisión del hackatón"}},
    {"id": "data", "label": {"en": "Data, schemas & figures", "nl": "Data, schema's & figuren", "fa": "داده‌ها، طرح‌واره‌ها و تصاویر", "es-MX": "Datos, esquemas y figuras"}},
    {"id": "about", "label": {"en": "About the project", "nl": "Over het project", "fa": "دربارهٔ پروژه", "es-MX": "Sobre el proyecto"}},
)

_BY_ID = {p["id"]: p for p in PAGES}
_CHAPTER = {c["id"]: c for c in CHAPTERS}
_READ_BY_SOURCE = {d["source"]: d for d in READ_DOCS}


def page(page_id: str) -> dict:
    return _BY_ID[page_id]


def chapter(chapter_id: str) -> dict:
    return _CHAPTER[chapter_id]


def pages_in(chapter_id: str) -> list[dict]:
    return [p for p in PAGES if p["chapter"] == chapter_id]


def page_for_href(href: str) -> dict | None:
    """The page record for a repo-relative href (e.g. 'pages/start.html'), or None."""
    return next((p for p in PAGES if p["href"] == href), None)


def step_number(page_id: str) -> str:
    """Story numbering shown in the menu, e.g. '1.4'; the Library is unnumbered."""
    p = page(page_id)
    c = chapter(p["chapter"])
    if c["id"] == "library":
        return ""
    return f"{c['order']}.{pages_in(c['id']).index(p) + 1}"


def prefix_for(href: str) -> str:
    """Relative prefix from a page at `href` back to the repository root ('', '../', '../../')."""
    depth = posixpath.dirname(href).count("/") + (1 if posixpath.dirname(href) else 0)
    return "../" * depth


def rel(from_href: str, to_href: str) -> str:
    """Relative link from one repo-relative page to another, as published (works under a project subpath)."""
    return prefix_for(from_href) + to_href


def label(page_id: str, lang: str = "en", short: bool = False) -> str:
    p = page(page_id)
    lang = "en" if lang == "en-nl" else lang
    table = p.get("short") if short and p.get("short") else p["label"]
    return table.get(lang) or table["en"]


def i18n_table(lang: str) -> dict[str, str]:
    """Phrase table for runtime language switches: sitenav.<page>, sitenav.chapter.<id>, sitenav.teaser.<page>, sitenav.ui.<word>.

    `lang` may be en, nl, en-nl (English labels), fa or es-MX.
    """
    code = "en" if lang == "en-nl" else lang
    if code not in LANGS:
        raise ValueError(f"unknown language {lang!r}")
    table = {"sitenav.brand": BRAND[code]}
    for c in CHAPTERS:
        table[f"sitenav.chapter.{c['id']}"] = c["label"][code]
    for p in PAGES:
        table[f"sitenav.{p['id']}"] = p["label"][code]
        if p.get("short"):
            table[f"sitenav.short.{p['id']}"] = p["short"][code]
        table[f"sitenav.teaser.{p['id']}"] = p["teaser"][code]
    for key, words in UI.items():
        table[f"sitenav.ui.{key}"] = words[code]
    for section in LIBRARY_SECTIONS:
        table[f"sitenav.library.{section['id']}"] = section["label"][code]
    return table


def doc_href(md_path: str, prefix: str = "") -> str:
    """Where a page should link a Markdown document: its rendered web version when one exists, else the file."""
    doc = _READ_BY_SOURCE.get(md_path)
    return f"{prefix}pages/read/{doc['slug']}.html" if doc else f"{prefix}{md_path}"


def story_chain() -> list[str]:
    """Page ids in story order, following `next` from Start until it loops back."""
    order, current = [], "research.start"
    while current not in order:
        order.append(current)
        current = page(current)["next"]
    return order
