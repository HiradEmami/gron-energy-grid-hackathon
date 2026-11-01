# Hackathon fact check and group confidence vote

Reviewed 30 October 2026. **Recommendation: build the bounded BuurtSynergie demonstration (WIN-03), with DON-Kompas (WIN-01) as a close alternative.** Both receive three support votes and 4/5 recommendation confidence from every reviewer. BuurtSynergie ranks first under the declared rank-sum method, 5 versus 6; that small difference is a subjective preference, not a measured performance advantage or winning probability.

The recommendation reflects the user's expert-team clarification: assume three or four people combining energy/grid and web/data skills, 30 hours, and public or explicitly synthetic data. Team size and precise specialisms are assumptions. Any hackathon-specific dataset is a possible bonus until inspected. No hardware deployment, privileged telemetry, guaranteed contract or pilot is required by the MVP. Eligibility of pre-existing work remains unresolved.

## Group vote

S = support; C = conditional; O = oppose. The number after each vote is confidence in that recommendation on an ordinal 1–5 scale: 1 tentative, 3 moderate, 4 high, 5 very high. A confident opposition vote is not positive confidence in an idea. Evidence and feasibility are median assessments on separate 1–5 scales defined in the [review brief](REVIEW_BRIEF.md).

| Group rank | Bounded idea | Critic | Skeptic | Judge | S / C / O | Evidence | 30h feasibility |
|---|---|---|---|---|---|---|---|
| 1 | WIN-03 BuurtSynergie: four-profile energy-hub simulation | S · 4 | S · 4 | S · 4 | 3 / 0 / 0 | 4 | 5 |
| 2 | WIN-01 DON-Kompas: explainable work-package selection | S · 4 | S · 4 | S · 4 | 3 / 0 / 0 | 4 | 5 |
| 3 | WIN-04 MaatregelPaspoort: source-linked planning evidence | S · 4 | S · 4 | S · 4 | 3 / 0 / 0 | 4 | 5 |
| 4 | WIN-07 StoomHub: heat/storage/backup dispatch example | S · 3 | S · 4 | S · 4 | 3 / 0 / 0 | 4 | 5 |
| 5 | WIN-09 MeeBouw: visual alternatives and consultation record | S · 3 | S · 3 | S · 3 | 3 / 0 / 0 | 4 | 5 |
| 6 | WIN-06 WijkVersneller: synthetic measurement triage | S · 3 | S · 4 | S · 4 | 3 / 0 / 0 | 3 | 5 |
| 7 | WIN-02 NatuurSpoor: corridor evidence checklist | C · 3 | C · 4 | C · 3 | 0 / 3 / 0 | 3 | 4 |
| 8 | WIN-10 WinterSchild: equal-service heating comparison | S · 3 | C · 4 | C · 3 | 1 / 2 / 0 | 4 | 5 |
| 9 | WIN-08 SpookSlot: synthetic application-readiness workflow | C · 3 | C · 4 | O · 4 | 0 / 2 / 1 | 3 | 5 |
| 10 | WIN-05 CellGrid: small educational control simulation | C · 3 | C · 3 | O · 3 | 0 / 2 / 1 | 3 | 4 |

Group rank uses the sum of each reviewer's unique ranks, lowest first; ties use more support votes, then ID. Confidence never weights a vote. There were no rank-sum ties. The individual first choices remain **critic: WIN-04; skeptic: WIN-01; judge: WIN-03**. Six supportable ideas do not imply that six projects should be attempted: choose one.

These are three separately prompted Astra ultra model reviewers, not independent human experts, an empirical trial or an official jury. Initial ballots were blind under the original general web/data-team assumption. Final ballots followed cross-challenge and the user's expert-team clarification, so they are not independent blind votes. Expertise improved the technical candidates' feasibility; it did not create new evidence or access rights. The [initial and final records](../../../data/hackathon_review_votes.json) preserve disagreements, reasons, blockers, revision notes and final-source hashes.

## What to build

**BuurtSynergie:** use exactly four openly authored company profiles, an assumed collective cap, visible deferred/unserved demand and an auditable cost allocation. Show both complementary profiles and fully synchronized profiles; the latter must not manufacture a diversity benefit. Make energy balance, cap violations and allocation totals inspectable. Cost allocation is a chosen convention, not uniquely fair. Do not claim live GTO eligibility, certified control, free energy, housing heat service or physical MW unlocked.

Suggested 30-hour allocation: 2 hours confirming the challenge and inputs; 6 hours building and checking the numerical core; 7 hours building the comparison interface; 3 hours of adversarial cases; 2 hours preparing the demonstration and evidence export; 10 hours reserved for breaks, required event moments, integration and contingency. These are proposed team working windows, not official event times or 30 continuous working hours per person.

**Early acceptance test:** synchronized demand shows no diversity advantage; complementary demand produces only the benefit justified by the profiles; a restrictive cap exposes unmet/deferred service; allocated cost sums to the modeled total. If the team cannot explain those cases, reduce scope before adding features. These are proposed tests for the future MVP, not claims that the current catalog already implements it.

**Alternative:** choose DON-Kompas if the actual brief emphasizes investment sequencing. Limit it to three to five illustrative packages; exhaustively enumerate feasible subsets, expose unknown dependencies, and explain ranking reversals under changed assumptions. MaatregelPaspoort is the lowest modeling-risk fallback, but needs a clear user decision beyond displaying an existing dataset. StoomHub becomes attractive with heat/process expertise and a concrete industrial demand question. None requires unannounced event data to work.

## Event facts and unresolved requirements

The public organizer pages support **12–13 November 2026**, a **30-hour online event**, five broad tracks and **EUR 3,250** in advertised cash prizes. Existing teams register with 3–5 people. The province describes one challenge per team and expert mentoring. Detailed challenges arrive at kickoff. [Official event](https://www.powerup-drenthe.nl/), [registration](https://www.powerup-drenthe.nl/aanmelden), [province announcement](https://www.provincie.drenthe.nl/drenthedichtbij/@156715/slimme-denkers-gezocht-strijd-vol/).

The claimed HackPack v0.8 could not be inspected. Exact clock deadlines, mandatory MP4/1080p/120-second format, top-two-per-track qualification, Golden Ticket, four-minute Teams defense, per-track ownership, formal jury weights, guaranteed pilot, AI-use rules and pre-existing-code eligibility are **unverified**, not proven false. Team IP retention does not establish permission to submit an existing repository. The application now shows the supported broad phases and directs participants to confirm the details. Full source locators and retrieval limits: [requirements](requirements.md).

## Main factual corrections

- **Unsupported precision removed:** numerical benefit/cost ratios, 90–99-style invented scores, competitor statistics and prize odds. Optional comparison scores now derive from the median reviewers' ordinal assessments, transformed by ×20 and clearly separated from the fixed group vote. They are not official jury scores.
- **Planning context corrected:** 43 Drenthe/Overijssel records are provincial context; 21 are an authored DON selection. HGV's reconciled first-year demand deficit is 4.8 MW and its 2035 value 34.3 MW. ZLH's corresponding values are 17.5 and 31.3 MW; it is not a zero-MW bay-only example. These quantities have differing planning bases, not a measured homogeneous growth series. Wijster and Riegmeer have distinct operator/project roles. [Enexis IP2026, appendices and response 111 on printed p213](https://edge-www.enexis.nl/v1/media/edge/images/project/enexisnl/enexisnl/over-ons-pdf/enexis-netbeheer-investeringsplan-2026-definitief.pdf), [engineering reconciliation](../engineering.md).
- **Environmental claims narrowed:** public map overlap does not certify nitrogen deposition, excavation safety or a permit. Draft and adopted boundaries must be distinguished. The formal Drenthe notice states consultation through 28 October and expected map decisions in December; a province webpage says 29 October. Neither proves adoption on the review date. [Official notice](https://zoek.officielebekendmakingen.nl/prb-2026-15950.html), [reviewed source disagreement](judge.md).
- **Contract and funding assumptions removed:** a synthetic collective limit is not a granted GTO; broader Enexis rollout was described as expected from 2027. TDTR scope and availability do not guarantee charging energy or uninterrupted industrial heat. The 2026 Flex-e measures round closed on 15 October, so no November award is assumed. [Enexis GTO](https://www.enexis.nl/zakelijk/netcapaciteit/flexibiliteitsoplossingen/groepstransportovereenkomst), [RVO contracts](https://www.rvo.nl/onderwerpen/netcongestie/flexibel-contract), [RVO Flex-e](https://www.rvo.nl/subsidies-financiering/flex-e/flexibiliteitsmaatregelen).
- **Engineering and impact promises removed:** annual MWh/MW does not reveal chronological congestion or real PTDFs. Software demonstrations do not certify protection, retrofit compatibility, transformer safety, acoustic performance or deployment savings. The 430 neighborhood figure is a planning gap over 2026–2028, not observed deferred streets. Synthetic request flags cannot revoke rights or establish physical headroom. All ten specific dispositions and primary references appear in [claims.md](claims.md).

Corrections cover the source catalog, event page, idea page, exports, schemas, Figure 27 and the corresponding Volume 03 discussion. Historical snapshots and initial ballots remain explicitly labeled as historical evidence. This is a focused review of the hackathon material, not renewed certification of every claim in the wider repository.

## Audit trail and validation

- Critic: [initial](critic-initial.json), [final](critic-final.json), [reasoning](critic.md).
- Skeptic: [initial](skeptic-initial.json), [final](skeptic-final.json), [reasoning](skeptic.md).
- Judge: [initial](judge-initial.json), [independent assessment addendum](judge-assessments.json), [final](judge-final.json), [adjudication](judge.md).
- [Original catalog snapshot](ideas-before.json), [common scope and vote anchors](REVIEW_BRIEF.md), [reproducible aggregation](../../../src/hackathon_review.py), [reviewed interface](../../../pages/hackathon_winning_ideas.html).

Integrated verification completed:

- `npm run build`: passed; canonical pages, data, reading series and provenance regenerated.
- `npm run quality:gate`: passed, covering QG-01 through QG-12. Python: 27 passed, one optional live-URL check skipped. Node: 19 passed. All 64 recorded provenance hashes matched; no broken relative links or LF/portability violations.
- [Focused real-browser checks](../../../tests/ui_hackathon_fact_check.js): passed at 1440, 768, 390 and 320 pixels. All ten ideas, four blueprint tabs, six presets, fixed group-vote behavior, zero-weight behavior, exports, table scrolling and public-program filters were exercised without runtime errors.
- Visual inspection: [desktop votes](rendered/votes-desktop.png), [mobile votes](rendered/votes-mobile.png), [comparison chart](rendered/preference-comparison.png), and regenerated Volume 03 pages [5](rendered/volume03-05.png), [6](rendered/volume03-06.png), [7](rendered/volume03-07.png), [8](rendered/volume03-08.png).

Software checks validate rendering, data consistency and regressions; they do not establish external facts or the success of an unbuilt MVP. Primary-source verification is documented separately in the reviewers' reports.
