# BuurtSynergie

Concept demo, first prepared for PowerUp Drenthe 2026 (Track 3 · Growth within limits). Companies on one business park share an assumed grid limit: see when their combined demand fits, what moving one flexible load does, and who pays the group's kW-max charge.

- **Demo:** [`index.html`](index.html). Set the group, move one flexible load, compare two allocation rules side by side, and check the measured context for any of 12 Drenthe municipalities. Upload your own 96-quarter-hour profiles as CSV (2–8 companies; the template button exports the format). Export JSON or CSV.
- **Presentation:** [`presentation.html`](presentation.html), 11 slides with speaker notes.
- **Model:** [`model.js`](model.js), pure functions shared by demo, slides and tests.
- **Tests:** `node --test hackathon-solution-draft/buurtsynergie/tests/model.test.mjs`. They cover energy conservation, the rebound peak, zero diversity for synchronized peaks, no clipping, cent-exact splits, no euros without a rate, flexible-window validation and CSV import.

- **Small touches:** [`delight.js`](delight.js) and [`delight.css`](delight.css) (crosshair, shareable link, shortcuts, print layout, slide dots). Optional: `app.js` and the deck work without them. The inputs live in the address bar as `#cap=160&rate=4.25&share=50…`; uploaded profiles are never put in a link. Tests: `node --test hackathon-solution-draft/buurtsynergie/tests/delight.test.mjs`.

## Model

- 96 quarter-hour average kW values per company. Energy is the sum of kW × 0.25 h; moving load preserves each company's energy, and the moved power is capped at the lowest load in the source window.
- Diversity before moving load is the sum of the companies' own peaks minus the group peak; with synchronized profiles it is zero.
- The cost is the group's kW-max charge: the group peak × a rate in € per kW per month that you enter from the official tariff sheet. It assumes this day sets the month's peak. It is split by daily energy or by contribution at the group peak; leftover cents go to the largest remainders.
- The default example matches the idea guide: a 188 kW peak at 10:00 and 112 kWh over a 160 kW limit. Moving all charging lowers the peak to 152 kW, but at midnight.

## Limits

The example profiles are authored, shaped like measured midday peaks, and are not company measurements. The limit is assumed. No capacity, contract, tariff or saving is claimed, and other group-contract costs are not modelled. The Enexis group transport agreement has its own conditions: connections above 3 × 80 A at the same voltage level and transport station, a legal entity, telemetry metering and a written agreement.
