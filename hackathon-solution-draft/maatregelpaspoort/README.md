# MaatregelPaspoort

Concept demo, first prepared for PowerUp Drenthe 2026 (Track 2 · The right regional choice). An evidence passport for each Enexis HS/MS station: what the public investment plan says, what it cannot tell you, and the information to request before recommending a measure.

- **Demo:** [`index.html`](index.html). Choose any of the 119 stations and read its evidence card. Every value is shown as published, with its unit, status and source locator, and field definitions can be switched on. Read the generated warnings, then run the chronology counterexample, optionally with the station's own numbers. Build an investigation brief that keeps requested, in-hand and not-needed evidence apart, and export it as Markdown or JSON.
- **Presentation:** [`presentation.html`](presentation.html), 12 slides with speaker notes.
- **Model:** [`model.js`](model.js).
- **Tests:** `node --test hackathon-solution-draft/maatregelpaspoort/tests/model.test.mjs`. They check that:
  - all 119 rows equal a fresh parse of the source CSV, and `data.js` is not stale;
  - card values are exact strings with units and locators;
  - missing values, “n.v.t.” and published zeros stay distinct;
  - Zwolle Hessenweg shows its real fields;
  - the counterexample arithmetic is right;
  - the brief separates evidence and carries the source hash.

## Small touches

Details that make the pages kinder to use; none changes a published value, a model result or an export. Code in [`delight.js`](delight.js) (pure helpers, tested in `tests/delight.test.mjs`) and [`delight.css`](delight.css); phrases under `mp.dx.` in [`strings.js`](strings.js).

- **Finding a station:** search forgives case, accents, IDs, provinces, partial words and word order, with arrow-key results (`/` jumps to the field), a "maybe one of these" hint for typos, recently viewed stations and the last station remembered in this browser only.
- **Reading the card:** status chips with four shapes (not only colour), click a value to copy it exactly as published, a tooltip per field with its definition and source locator, a slim station bar when the picker has scrolled away.
- **Warnings:** each opens from a short headline, the first says "read me first", and an acknowledgement appears only once every warning has been opened.
- **The brief:** a progress bar that counts your marks (never data), Enter to add an item, Undo for a removed one, copy the Markdown, a share link with the station and marks (never notes), a clean print view.
- **Counterexample:** says where its numbers came from and why "use this station's numbers" is unavailable, with a way back to the examples. The presentation builds the equation step by step, sweeps the year in and prints the energy per event on the chart; all motion stops under `prefers-reduced-motion`.

## Statuses

| Status | Meaning |
|---|---|
| Published value | A value in the source table |
| Published as 0 | A 0 in the source; kept, not treated as missing |
| n.v.t. | No deficit through 2040 in the central scenario |
| Not in the source | Empty in the source table |

## Limits

Enexis HS/MS assessment records only, not the whole network. Planning values, not telemetry, a measured time series or permission to connect. No postcode-level sensitivity, best technology, legal approval, grant eligibility or guaranteed capacity is inferred. Coordinates are mapped, not surveyed.
