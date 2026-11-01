# MaatregelPaspoort

Track 2 · The right regional choice. An evidence passport for each Enexis HS/MS station: what the public investment plan says, what it cannot tell you, and the information to request before recommending a measure.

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

## Statuses

| Status | Meaning |
|---|---|
| Published value | A value in the source table |
| Published as 0 | A 0 in the source; kept, not treated as missing |
| n.v.t. | No deficit through 2040 in the central scenario |
| Not in the source | Empty in the source table |

## Limits

Enexis HS/MS assessment records only, not the whole network. Planning values, not telemetry, a measured time series or permission to connect. No postcode-level sensitivity, best technology, legal approval, grant eligibility or guaranteed capacity is inferred. Coordinates are mapped, not surveyed.
