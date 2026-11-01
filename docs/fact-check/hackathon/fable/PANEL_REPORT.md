# Fable panel: separate solo confidence vote on the ten bounded hackathon MVPs

Reviewed 30 October 2026. **Fable panel: 1 reviewer** (Claude Fable 5.1, `claude-fable-5-1`, Claude Code, high reasoning effort, solo, no subagents). It is published beside, and never pooled with, the **Astra panel: 3 reviewers** (GPT-6 Astra ultra critic, skeptic and judge) whose [final report](../FINAL_REPORT.md) and aggregate are unchanged.

**Fable recommendation: build the bounded BuurtSynergie demonstration (WIN-03), with DON-Kompas (WIN-01) as the close alternative.** Both receive support at confidence 4 of 5. Confidence is certainty in the recommendation, including opposition; it is not a winning probability.

The ballot uses the common [review brief](../REVIEW_BRIEF.md) and the final expert-team assumptions: three or four experts combining energy/grid and web/data skills, 30 hours, public or explicitly synthetic data, hackathon-specific data as a possible bonus only, no privileged telemetry, hardware deployment or guaranteed pilot, and unverified existing-work eligibility and submission rules. Votes concern the bounded demonstrations, not the original claims.

## Fable vote

S = support; C = conditional; O = oppose. The number after a vote is confidence on the ordinal 1–5 scale. Evidence readiness and 30-hour build feasibility use the brief's 1–5 anchors. The Astra columns are shown for comparison only.

| Fable rank | Bounded idea | Fable vote · confidence | Evidence | 30h feasibility | Fable initial vote · rank | Astra group rank | Astra S / C / O |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | WIN-03 BuurtSynergie: four-profile energy-hub simulation | S · 4 | 4 | 5 | S · 2 | 1 | 3 / 0 / 0 |
| 2 | WIN-01 DON-Kompas: explainable work-package selection | S · 4 | 3 | 4 | S · 1 | 2 | 3 / 0 / 0 |
| 3 | WIN-07 StoomHub: heat/storage/backup dispatch example | S · 3 | 3 | 4 | S · 3 | 4 | 3 / 0 / 0 |
| 4 | WIN-02 NatuurSpoor: corridor evidence checklist | S · 3 | 3 | 4 | S · 5 | 7 | 0 / 3 / 0 |
| 5 | WIN-10 WinterSchild: equal-service heating comparison | S · 3 | 4 | 4 | S · 4 | 8 | 1 / 2 / 0 |
| 6 | WIN-09 MeeBouw: visual alternatives and consultation record | S · 3 | 3 | 4 | C · 7 | 5 | 3 / 0 / 0 |
| 7 | WIN-04 MaatregelPaspoort: source-linked planning evidence | C · 3 | 5 | 5 | C · 6 | 3 | 3 / 0 / 0 |
| 8 | WIN-08 SpookSlot: synthetic application-readiness workflow | O · 3 | 3 | 5 | O · 8 | 9 | 0 / 2 / 1 |
| 9 | WIN-06 WijkVersneller: synthetic measurement triage | O · 3 | 3 | 5 | O · 9 | 6 | 3 / 0 / 0 |
| 10 | WIN-05 CellGrid: small educational control simulation | O · 4 | 3 | 4 | O · 10 | 10 | 0 / 2 / 1 |

Aggregation uses the same predeclared rule as the Astra panel, applied within the Fable panel only: sum of unique ranks, lowest first; ties by support count, then ID; no confidence weighting. With one reviewer the sum equals that reviewer's rank. The seven ballots across both panels are never pooled into a new overall winner. Reproduction: [`src/hackathon_review.py`](../../../../src/hackathon_review.py) writes [`data/hackathon_review_votes_fable.json`](../../../../data/hackathon_review_votes_fable.json) with the SHA-256 of the [frozen initial ballot](evaluator-initial.json) and of the [final ballot](evaluator-final.json).

## Where Fable agrees and disagrees with Astra

**Agreement.** Both panels place WIN-03 first and WIN-01 second, both support WIN-07 near the top, and both put WIN-05 last with WIN-08 just above it. Both panels require the WIN-03 demo to include a synchronized-peak case with no manufactured diversity benefit and an allocation that sums to the modelled total, and both keep WIN-01 strictly separate from statutory connection prioritisation.

**Substantive disagreements**, preserved rather than averaged:

- **WIN-04 MaatregelPaspoort.** Astra: three support votes, group rank 3; the critic's first choice. Fable: conditional, rank 7. Verified planning records make it the lowest-risk build, but evidence cards plus follow-up questions are a component for WIN-01, not a 30-hour project, and the critic concedes no observed benefit for the investigation-brief task.
- **WIN-06 WijkVersneller.** Astra: three support votes after the expert-team update, group rank 6. Fable: oppose, rank 9. Expert checkability of per-phase examples is accepted; a synthetic worksheet still yields a training aid rather than something a jury or partner can use.
- **WIN-02 NatuurSpoor.** Astra: three conditional votes, group rank 7, on layer version and legal status. Fable: support, rank 4. The status issue is real (NNN 2026 consultation ran to 28 October per the gazette; adoption not established) but labelling versioned public layers is routine work for a GIS-capable expert team.
- **WIN-10 WinterSchild.** Astra: one support, two conditional, group rank 8. Fable: support, rank 5. Public KNMI weather and RVO example dwellings make inputs reproducible; the Astra objection that a generic calculator needs one specific equal-service decision is adopted as a scoping requirement, not as a reason to withdraw support.
- **WIN-08 and WIN-05.** Astra: two conditional votes and one oppose each. Fable: oppose on both, for opportunity cost; expertise does not supply a public data path for WIN-08 or a control question that matters to Drenthe for WIN-05.

The one vote Fable changed after cross-review in Astra's direction, WIN-09 from conditional to support, rests on a verified fact (the participation-reporting duty under article 7.4 of the Omgevingsregeling), not on the vote count. Full reasoning and the source table are in [evaluator.md](evaluator.md).

## What to build, in Fable's view

Build WIN-03 exactly as bounded: four openly synthetic quarter-hour profiles, an adjustable collective cap, limited shiftable demand, visible unmet or deferred demand, and one auditable cost-allocation convention labelled as a convention. Show the synchronized-peak case where sharing gives nothing. State that a shared distribution station, compliant metering, a legal entity and participant agreements remain separate conditions for a real group transport agreement. Choose WIN-01 instead if the team's track is Track 5 and mentors accept the published execution-capacity framing from IP2026 chapter 4 as context; keep the hour and benefit inputs visibly authored.

## Provenance and model configuration

- Initial ballot: [evaluator-initial.json](evaluator-initial.json), stage `independent_initial_frozen`, written before any Astra score or ballot was opened; two incidental exposures are disclosed in the file.
- Final ballot: [evaluator-final.json](evaluator-final.json), stage `final_after_cross_review_of_astra_and_argon_ballots_amended_after_self_check`, with per-idea change status, change rationale, initial vote and initial rank, a verification table with sources, and the SHA-256 of the initial ballot.
- Self-check amendment (30 October 2026, at the user's request): all ten votes and ranks confirmed; wording corrected where it overstated a source (the Brabant hub scheme requires a per-park feasibility study and does not mention simulation; the IP2026 totals are electricity and gas combined; the RVO spreadsheet was not located); three grades adjusted for internal consistency (WIN-05 confidence 3 to 4, WIN-08 distinctiveness 3 to 2, WIN-10 problem fit 4 to 3). Details in [evaluator.md](evaluator.md) and in the ballot's `self_check_amendment` record.
- Aggregate: [`data/hackathon_review_votes_fable.json`](../../../../data/hackathon_review_votes_fable.json), reproduced by the build; it records source paths and hashes for both ballots and a per-idea comparison with the Astra group ranks.
- Model: Claude Fable 5.1 (`claude-fable-5-1`), Claude Code, high reasoning effort, one instance, no subagents. Model instances are not independent human experts; final ballots follow cross-review and are not blind.
- The Argon folder (`docs/fact-check/hackathon/argon/`) belongs to a separate, concurrent Argon session (Antigravity Argon). When this review started it held only the coordinator's initial ballot, which was the only Argon file read during cross-review; the remaining Argon ballots and reports appeared while this review ran. They are preserved untouched, were not integrated here and are not part of the Fable aggregate; after the Fable final ballot was issued, the head of the Argon coordinator's report was seen while checking for file collisions, and nothing here was changed in response.

## Interface and validation

The [ideas page](../../../../pages/hackathon_winning_ideas.html) shows the Astra and Fable panels as two separate tables with separate recommendation pills; the Astra recommendation, support count, confidence and preference index are unchanged. Idea cards, the blueprint inspector, the omnibox, power copy and the CSV, Markdown, HTML and JSON exports carry both panel results with explicit panel labels and reviewer counts.

### Validation record (30 October 2026)

- `npm run build` (`python -B scripts/build.py`): passed; `pages/hackathon_winning_ideas.html`, `data/powerup_winning_ideas.json`, `data/hackathon_review_votes_fable.json` and `ASSET_PROVENANCE.json` regenerated.
- `npm run quality:gate`: passed with exit code 0. QG-01 through QG-05 reported PASS (118 required artifacts; schema validation including the extended winning-ideas schema; 235 canonical files with 0 broken relative links; 100% LF; 67 of 67 provenance digests exact). Python: 29 tests passed, 1 optional live-URL check skipped. Node: 19 tests passed, including QG-12a/12b server contracts.
- Rerun after the self-check amendment, over a checkout that by then also held the separate Argon panel integration: build passed; `npm run quality:gate` exit code 0 with QG-01 through QG-05 PASS (240 canonical files, 0 broken links, 100% LF, 77 of 77 provenance digests exact), Python 30 passed with 1 optional check skipped, Node 19 passed. The Astra aggregate and the Argon aggregate were byte-identical before and after the rebuild; the Fable aggregate and `ASSET_PROVENANCE.json` reference the amended final ballot's SHA-256.
- Astra aggregate `data/hackathon_review_votes.json`: SHA-256 `d28db5367735ab5ac0a3caeab445e1c42d65da3bb1eb85db35aebdb813eac95c` before and after this addition (byte-identical). The Astra `review` and `scores` fields of every idea are unchanged.
- Rendering (built-in browser against the local dev server): both panel tables render ten rows each at desktop and at 375 px; the fixed Astra and Fable rows, pills and top-pick KPI are unchanged across all six presets and zero weights; document `scrollWidth` equals the viewport width at 375 px; both tables sit in the same horizontal scroll frames with pan controls as before; JSON, CSV, Markdown and HTML exports carry both panels with explicit reviewer counts and no `NaN`/`undefined` values; zero runtime page errors.
- `tests/ui_hackathon_fact_check.js` was extended for the Fable rows, pills, exports and CSV columns, but `playwright-cli` is not installed in this environment, so that script was not executed; the equivalent assertions were run by hand in the browser as described above.
