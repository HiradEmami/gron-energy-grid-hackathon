# Concept demos: three solution concepts

The three shortlisted ideas, first prepared for the PowerUp Drenthe 2026 hackathon, each built as a working demo with its own HTML presentation:

| Idea | PowerUp Drenthe track | Demo | Presentation |
|---|---|---|---|
| BuurtSynergie | 3 · Growth within limits | [`buurtsynergie/index.html`](buurtsynergie/index.html) | [`buurtsynergie/presentation.html`](buurtsynergie/presentation.html) |
| DON-Kompas | 5 · Choosing priorities | [`don-kompas/index.html`](don-kompas/index.html) | [`don-kompas/presentation.html`](don-kompas/presentation.html) |
| MaatregelPaspoort | 2 · The right regional choice | [`maatregelpaspoort/index.html`](maatregelpaspoort/index.html) | [`maatregelpaspoort/presentation.html`](maatregelpaspoort/presentation.html) |

Start at [`index.html`](index.html).

**Concept status.** These concept demos run on public and illustrative data and show how each idea would work. They are not validated planning tools.

## Open and present

- Open any `index.html` or `presentation.html` directly in a browser. There are no dependencies, no build step and no network requests; the scripts are classic scripts, so `file://` works.
- Presentations: arrow keys, Page Up/Down or the buttons to move; **N** shows speaker notes; **F** toggles full screen; **P** switches to the 5-minute cut with a timer that **T** resets; the URL keeps the slide number. Print to PDF for one slide per page.
- Every number on a slide is computed from the same model and data as the demo, so slides and demo cannot disagree.
- The site header, the "Next in the story" card and `shared/site-nav.css` are stamped in by `npm run build` from `src/site_nav.py` (between `site-nav` marker comments); edit the data there, not the stamped copies. Decks link to all solutions and to the next idea.
- Small touches (`delight.js`, `delight.css`), a simulation layer (`sim-delight.js`, `sim-delight.css`) and a second set of details (`sim-delight-2.js`, `sim-delight-2.css`) add readouts, share links, remembered inputs, keyboard shortcuts, print views and gentle animation. They only present what the model computes, respect reduced motion, and keep every page working without them.

## Languages

Every page, including the speaker notes, is available in English, Dutch, Farsi and Mexican Spanish. Pick the language in the switcher at the top of a page (in a presentation, in the bottom bar), or open a page with `?lang=en`, `?lang=nl`, `?lang=fa` or `?lang=es-MX`. Links between the pages keep the choice. Without a choice, the browser's language decides, then English.

- Farsi lays the pages out right to left and writes Persian digits. Charts keep time running left to right.
- Values shown as published (station records, the Dutch attribution text, source titles) stay exactly as published in every language. JSON and CSV exports keep English keys and plain digits so they stay machine-readable.
- `shared/i18n.js` holds the language layer and the phrases all pages share; each folder's `strings.js` holds its own phrases. `tests/i18n.test.mjs` fails if a phrase is missing in any language, loses a placeholder or markup, or if a page uses an undefined key.
- The Dutch, Farsi and Spanish text was drafted for the hackathon and has not been reviewed by native speakers. Have one read the pitch deck before presenting in that language.

## Layout

```text
hackathon-solution-draft/
├── index.html            # landing page; strings.js holds its phrases
├── build_data.py         # regenerates each demo's data.js from repository sources, with SHA-256 hashes
├── shared/               # base.css, chart.js (SVG step charts), deck.css and deck.js (slide engine), i18n.js (languages), icon.svg
├── tests/                # servers.test.mjs (both local servers serve the demos, withhold their code); i18n.test.mjs (phrases)
├── buurtsynergie/        # model.js, app.js, index.html, presentation.html/.js, strings.js, data.js, tests/,
│                         # delight.js/.css (small touches), sim-delight.js/.css (simulation layer)
│                         # and sim-delight-2.js/.css (a second set of small details)
├── don-kompas/           # same structure
└── maatregelpaspoort/    # same structure
```

## Tests and data

```sh
node --test hackathon-solution-draft/*/tests/*.test.mjs hackathon-solution-draft/tests/servers.test.mjs hackathon-solution-draft/tests/i18n.test.mjs
python -B hackathon-solution-draft/build_data.py
```

The tests are also part of `npm test` and `npm run quality:gate`. `tests/servers.test.mjs` checks that both local servers (`npm start` and `npm run start:python`) serve every demo, presentation and shared file with the right content type, and still refuse `build_data.py` and the test files. The MaatregelPaspoort tests re-read the station CSV and fail if `data.js` is stale; rerun `build_data.py` after the source tables change.

| Data | Source | Used by |
|---|---|---|
| 119 station records and field definitions | `data/enexis_hs_ms_stations_ip2026_matrix.csv` and `data/enexis_v2_data_schema_and_lineage.json` (Enexis final investment plan 2026–2035, reconciled) | MaatregelPaspoort; DON-Kompas (43 Drenthe and Overijssel records) |
| Measured large-consumer profiles for 12 Drenthe municipalities | `hackathon-idea-prep/kit/gv_drenthe_summary.json` (Energiegebiedsprofielen Grootverbruik) | BuurtSynergie |
| Company profiles, work packages, crew hours, scores, checklist | Authored examples, labelled as such | all three |

Attribution for the municipal profiles, as the data portal's terms require: “gezamenlijke netbeheerders, 2026 — de gezamenlijke regionale netbeheerders behouden hun intellectuele eigendomsrechten (zoals het databankenrecht)”. The same terms forbid linking to the portal or to grid operators' websites without permission, so external sources are named, not linked.

## What none of the demos claims

No grid capacity, transport right, contract, tariff, saving, legal priority, technology choice, grant or delivery gain. Each demo lists its own assumptions and limits on the page and runs its checks every time it recalculates.
