# DON-Kompas

Concept demo, first prepared for PowerUp Drenthe 2026 (Track 5 · Choosing priorities). Which small set of work packages should a planning team investigate first within a crew-hours budget, and what would change that choice?

- **Demo:** [`index.html`](index.html). Edit up to eight packages (hours, two 0–10 preference scores, prerequisites, open conditions), set the budget and the weight on societal value, and see:
  - the selected set and the runner-up;
  - the score contributions;
  - every combination with its exclusion reason;
  - the exact weights at which the choice changes.

  Published context: 43 Drenthe and Overijssel station records. Export a Markdown decision brief or JSON.
- **Presentation:** [`presentation.html`](presentation.html), 10 slides with speaker notes.
- **Model:** [`model.js`](model.js).
- **Small details:** [`delight.js`](delight.js), [`delight.css`](delight.css) and [`share.js`](share.js) add the touches around the model without changing what it decides: flip-point ticks on the weight slider, a keyboard-operable weight bar, a prerequisite map that lights up what a package needs and which combinations contain it, a "Why not?" peek on every excluded combination, an undo for package edits, a share link that keeps the inputs in the URL hash, remembered inputs (never in the deck's embedded demo), a printable decision brief, and on the slides a staggered budget bar, a sweeping weight timeline and checks that tick in. Every sentence is in `strings.js` (`dk.delight.*`) in all four languages, and all motion is switched off for `prefers-reduced-motion: reduce`.
- **Tests:** `node --test hackathon-solution-draft/don-kompas/tests/model.test.mjs hackathon-solution-draft/don-kompas/tests/share.test.mjs`. `share.test.mjs` covers the share-link format: round trips, and that anything the page did not write is rejected. They cover parity with the idea guide, exhaustive optimality, budget, prerequisites and open conditions, the exact 50% flip, tie rules, input validation including circular prerequisites, and exclusion reasons.

## Model

Score = weight × societal value + (100% − weight) × readiness, summed over the set. All 2ⁿ combinations are checked; a set is feasible if it fits the budget, includes every prerequisite, and has no open condition unless you assume it resolved. Ties go to fewer hours, then package order. Because feasibility does not depend on the weight and every score is linear in it, the winner changes only at exact crossing points, which the model solves. With the example packages and 60 hours, A+C+D wins up to 50% and A+B+C above it.

## Limits

Packages, hours, scores and prerequisites are authored examples, not operator data. The result is exact for this model, not proof that the model or a regional plan is complete. No statutory connection priority, homes, MW or delivery gains are claimed. Station records give planning context, not electrical connectivity or ownership. For more than eight packages, replace exhaustive search with an integer program.
