# Hackathon Idea Prep

Open [the root guide](../hackathon-idea-prep.html) directly, or use either existing development server. [`dashboard.html`](dashboard.html) is a separate entry page with one card per section (the three ideas and the references); it is generated with the guide and links into it. A second row links each idea's demo and presentation in [`hackathon-solution-draft/`](../hackathon-solution-draft/README.md). All preparation-specific files are here; the root HTML is generated. Runtime has no remote libraries, fonts, fetches or tracking. External references need an internet connection when followed.

The four tabs contain BuurtSynergie (WIN-03), DON-Kompas (WIN-01), MaatregelPaspoort (WIN-04), and references. Each idea tab opens with a closed "Simple explanation" written in the ASD-STE100 style (the `plain` field in `content.json`); it restates the deep dive and adds no claims. This is a selected shortlist, not unanimous panel agreement on third place. All panels rank BuurtSynergie first; Fable prefers StoomHub over MaatregelPaspoort. Three Astra reviewers, four Argon reviewers and the solo Fable evaluator remain separate. Confidence is ordinal 1–5 certainty in a recommendation, never winning probability.

## Editing and regeneration

- `content.json`: written deep dives and reference descriptions.
- `template.html`, `styles.css`, `app.js`: structure, design and accessible interactions.
- `models.js`: authored numerical examples shared with the regression tests.
- `build.py`: creates the root HTML, local evidence snapshots and `data.js`.
- `data/`: copies of preserved panel records, selected station rows and source hashes.
- `tests/`, `qa/`: model/evidence checks, browser review and screenshots.

From the repository root:

```sh
python -B hackathon-idea-prep/build.py
npm run build
npm run quality:gate
```

The first command rebuilds only the guide. The full build regenerates the canonical project and hashes. The quality gate includes the new tests. Generation copies existing evidence; it does not rerun or invent reviewer votes. To transport this page, copy the root HTML and this complete folder together.

## Example boundaries and equations

**BuurtSynergie.** Four authored winter-weekday demand profiles, each with 96 quarter-hour average kW values. They peak at midday, like the measured large-consumer demand in Drenthe municipalities summarised in [kit/](kit/README.md); they are not measurements of any company. The depot's 92 kW charging block can move from 10:00–14:00 to 00:00–04:00, with availability assumed. Moving all of it relocates the group peak to midnight rather than removing it. Daily energy is `sum(kW × 0.25 h)`; a pure shift preserves it separately for each company. Cap excess remains in the chart and is also reported as kW, hours and kWh. Original peak diversity is the sum of original individual maxima minus the original aggregate maximum. Synchronized profiles make it zero. It does not establish new grid capacity. The cost is the group's kW-max charge: the group peak times a rate the user enters in euros per kW per month, assuming this day sets the month's peak. Under an Enexis GTO the group pays jointly for contracted kW and kW max. No rate is supplied, and without one only shares are shown. Allocation divides the charge by daily energy or coincident-peak contribution, floors to cents, then assigns remainder cents in participant order. Neither rule is claimed uniquely fair; there is no real tariff or measured saving.

**DON-Kompas.** Enumerate the 32 subsets of five authored packages. Require the budget and all prerequisites; an unresolved gate excludes package E unless explicitly assumed resolved. Score is the sum of weighted societal-value and readiness preferences, each on a 0–10 scale. Ties prefer fewer hours, then package ID order. At 60 hours, 25% societal emphasis selects A+C+D; 65% selects A+B+C. These are planning crew hours, not hackathon development time. No statutory priority, operational benefit or capacity gain is inferred.

**MaatregelPaspoort.** Exact source-row strings for HGV, ZLH and MSKZ are retained in the station extract. First-year and 2035 deficits have different bases; annual flexibility MWh are not event chronology. A source value of 0 for an unmapped commissioning year stays 0 in the export and is explained in the display. The invented chronology cases each sum to 1,000 MWh at 1 MW: 250 four-hour events versus one 1,000-hour event. Neither describes the selected station. Checklist items are requests for evidence, not data already obtained. A technology choice requires the missing operational information.

## Evidence and limitations

The References tab links the public event, Enexis GTO conditions and final IP2026, with source locators and limits. Local provenance hashes tie snapshots to the reconciled repository sources. Raw reviewer records remain downloadable, including dissent and historical reasoning. The incorrect use of Systeemcode Article 8.3 as a privacy citation in Argon reasoning is disclosed, not adopted.

The team assumption is 3–4 experts combining energy/grid and web/data skills, with public and synthetic data. Possible event-specific data is a bonus. The 30-hour plan reserves ten hours for rest, event obligations and integration; it is not an official event timetable. Existing-work eligibility, exact deliverables and judging requirements need organizer confirmation.

Keyboard: left/right arrows or Home/End move between tabs. Section links and source links support URL fragments and browser history. Search filters the six source cards. Scenario downloads preserve assumptions, selected inputs and results. Print shows the selected tab. Without JavaScript, all written panels remain readable; worked examples require scripting.
