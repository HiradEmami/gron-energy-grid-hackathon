# Project fact check — 30 October 2026

The audit corrected identified factual errors, reconciled the principal Enexis planning tables, and separated documented evidence from authored scenarios and unresolved claims. It does **not** certify every statement, proposed intervention or future outcome in the project.

The review covered all **76 compound evidence-ledger entries** (AUD-01–48 and CNG-01–28), plus consequential claims in the market directory, engineering models, figures, proposal catalog and reading series. Each entry contains several possible subclaims: this count is not a count of individually proven facts. Removed details and remaining source gaps are identified in the domain reports and the [machine-readable dispositions](../../data/fact_check_claims.json).

## What changed

| Subject | Finding and resolution |
| --- | --- |
| National queues | Corrected the regional H1 2026 demand count to **15,498 requests / 9,986 MW**. Withdrew the unsupported **12–16 GW net backlog**. TenneT's direct-customer and regional queues are distinct; requested capacity and simultaneous physical demand are different quantities. |
| Vehicle electrification | Corrected the grid-chargeable population to **1,218,375 passenger cars** on 1 January 2026. The former 2,023,337 total included non-plug hybrids. |
| Economics | Attributed **EUR 10–40 billion/year** to BCG's scoped 2024 potential estimate, not measured 2026 net welfare damage. Kept Ecorys' **EUR 3,500/2,500 per MWh** as study averages and **EUR 8–30 billion/year** as a separate accelerated-investment scenario. Channel shares and annual dashboard paths are illustrative. |
| Enexis planning data | Reconciled **1,900 fields** against the official PDF. Confirmed **1,252.6 MW** 2026 and **2,852.8 MW** 2035 demand-deficit sums, and **596,385 MWh** theoretical 2026 flexibility. These are planning quantities with different investment assumptions, not metered simultaneous shortage. |
| Station counting | The scarcity appendix contains **118 entries**. Local Vierverlaten 20 inherits Vierverlaten 10's scarcity status; this explains **114/118** directly sourced versus **115/119** locally derived TenneT phase-2 counts. Corrected named exceptions and bay-shortage station IDs. |
| Investment gap | Replaced the mixed-rounding EUR 514 million result with **approximately EUR 520 million** using like-for-like Table 4.1 totals. The 458/888 neighborhoods comparison spans 2026–2028. |
| Flexibility limits | Withdrew the supposed **52% physical ceiling**. It is an authored simulator cap. Annual MWh/MW ratios cannot establish continuous congestion, battery depletion or overnight recharge. Corrected the figure's mixed-year record selection. |
| Field evidence | Removed attribution of the toy ring's 112.8%→67.5% result to TNO. TNO-2026-18185 is an asset inventory. Dalen supports a bounded local 10–25% evening-peak result, not transformer temperatures or guaranteed burnout prevention. HomeWizard does not establish a 248.8 V limit. |
| Industrial estimates | Labeled the 20-cluster MW values and process-emission fractions as authored estimates. Back-calculating from these inputs does not independently validate them. CBS 83882NED is a discontinued household electricity series, not industrial contracted MW. |
| Policy and contracts | Corrected proposed tariff timing: regional large users **2028**, small users **2029**. Qualified participation duties, tariff discounts, access rights, privacy and voltage criteria. A model's 0.95 p.u. margin is not the cited statutory voltage floor. |
| Capacity announcements | Retained **up to 195 MW / about 2,500 priority applications** as planned October allocation, with regional maxima from the map. Removed unsupported station counts and delivered-connection wording. Retained **9.1 GW** as identified 2025 TDTR potential. |
| Market and proposals | Corrected company ownership and the 132 TWh production/export confusion. Fixed **2.99 GW GOTORK** to the reported **over 26 MW** pilot result. Removed blanket legal/funding guarantees and empirical winning-probability framing; scores and proposed benefits are assumptions. |

## Evidence and adversarial review

First-pass verification used Astra medium for market/policy evidence, high for economics and national claims, and xhigh for engineering and data reconciliation. Three separate **Astra ultra** agents acted as critic, skeptic and judge. The critic and skeptic formed independent assessments; the judge re-opened decisive sources and resolved disagreements. The coordinator integrated the source corrections and reviewed propagation.

- [Economics and national claims](economics.md)
- [Market, policy and pilots](market-policy.md)
- [Engineering reconciliation](engineering.md)
- [Ultra critic](critic.md)
- [Ultra skeptic](skeptic.md)
- [Ultra judge](judge.md)
- [Original ledger snapshot](claims-before.json), retained as historical assertions, **not endorsements**
- [Reconciliation evidence](evidence/), including source extraction and row-level comparisons

Later primary evidence supersedes initial access-limited findings: the critic and judge recovered support for the Ecorys accelerated-investment estimate, the 9.1 GW TDTR potential and the October allocation maxima. The final dispositions retain these with their limitations. The original claim snapshot and first-pass reports deliberately preserve the review history.

## Important evidence boundaries

The historical PC6 percentages remain **unverified snapshots**: source export retrieval failed and the original timestamped input bytes and join rules are not available. A map color is an indicative capacity classification for new/heavier large-user connections, not a count of people without electricity. Province percentages and similar preserved snapshot values are labeled accordingly.

The station table's capacity and flexibility fields have strong source reconciliation. That does not establish survey-level coordinate accuracy, a complete electrical network topology, available switch states or real-time operating data. Inherited classifications remain distinct from directly published rows.

The industrial cluster estimates, illustrative market shares, authored annual economic trajectories, model scenarios and hackathon business cases require additional evidence before being used as operational forecasts or investment calculations. Unknown or inaccessible evidence is not treated as proof that a claim is false. No universal privacy safe harbor, legal approval, grant award or engineering safety guarantee follows from these models.

The retained source limits and status notes are part of the result. Additional verification would require the specific archived datasets, facility calculations, network parameters or permissions identified in these reports.

## Verification

The canonical sources feed the eight pages, generated datasets, figures and seven reading PDFs. The evidence register is regenerated by `npm run build` and included in the provenance manifest. Software gates check consistency and selected properties; they are separate from external factual support.

Final verification on 30 October 2026:

- `npm run build` regenerated all eight pages, seven PDFs, datasets, figures and the 56-artifact provenance manifest.
- `npm run quality:gate` passed: all twelve gate categories; 24 Python tests passed and one optional live-URL sweep was skipped; all 19 Node tests passed. External fact checking used the primary-source evidence above, separately from that optional URL-reachability test.
- Four new evidence regression tests cover all 76 original IDs and their exported dispositions, 1,900 source-field comparisons, exclusion of future-year/zero-input records from equivalent-hour bands, and preservation of scenario scope in exports.
- All three browser review scripts passed: 32 page/viewport cases, 20 table cases, four theme cases, and atlas navigation across ten topics, six metrics and six viewport widths. These checks cover layout, keyboard behavior, selected contrast and runtime errors; they are not a complete accessibility certification.
- PDF text regressions passed for all seven volumes. Visual inspection covered Volume 01 page 4, Volume 03 page 14, Volume 04 page 4, and Volume 07 pages 7 and 13. Degrees and implication symbols render correctly; the inspected tables remain within page bounds. Short identifiers and voltage tokens stay together. Representative [rendered pages and browser captures](rendered/) are retained.

The completed release is an **evidence-qualified educational and scenario resource**. Identified factual errors have been corrected, specified planning tables reconciled, and unsupported outcomes removed or labeled. The unresolved datasets and assumptions listed above remain visible limitations rather than certified facts.
