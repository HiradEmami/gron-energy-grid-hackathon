# PowerUp Drenthe requirements: independent evidence pass

Reviewed 2026-10-30. First-pass fact check of event requirements, not certification of the proposed solutions. Source publication dates are distinguished from this retrieval date. No source or generated application files were changed by this review.

## Primary evidence

**S1 — [Official homepage](https://www.powerup-drenthe.nl/)**, undated, retrieved 2026-10-30. Locators: Tracks, Programma, FAQ, Prijzen, Aanmelden. Supported: 12–13 November 2026; 30 hours online; EUR 3,250 total, split overall/student EUR 1,000 each, design/impact EUR 500 each, audience EUR 250. Teams retain their solution IP. Attendance is required at some moments, not continuously. Presentations are Dutch; experts speak English. Registration confirmation does not guarantee a place. Detailed challenges arrive at kickoff: “de details krijg je bij de kick-off”. Public track questions, **paraphrased**, are:

| Track | Public scope |
|---|---|
| 1 | Prepare future infrastructure for Dutch energy needs. |
| 2 | Identify regional choices with greatest effect. |
| 3 | Enable economic development within constrained energy supply. |
| 4 | Accelerate infrastructure while considering people and nature. |
| 5 | Decide which measures deserve attention first. |

Track 5's exact public question is “Hoe bepaal je welke maatregelen als eerste aandacht verdienen?” The page supplies no per-track owner allocation, weighted scoring rubric, precise clock timetable, or detailed submission specification. Prize descriptions are not a formal scoring matrix.

**S2 — [Official registration page](https://www.powerup-drenthe.nl/aanmelden)**, undated, retrieved 2026-10-30. Locator: Hoe wil je je aanmelden? Individual entrants are matched to a team; existing teams comprise 3–5 people. The retrieved page does not establish age, residency, fee, student-prize composition rules, application closing date, pre-existing-code permission, or AI-use rules. No registration was submitted.

**S3 — [Province: Slimme denkers gezocht voor strijd tegen vol stroomnet](https://www.provincie.drenthe.nl/drenthedichtbij/%40156715/slimme-denkers-gezocht-strijd-vol/)**, published 2026-09-22, retrieved 2026-10-30. Locators: opening, Vijf uitdagingen, Samenwerken met experts, final event bullets. Province organizes with Netbeheer Nederland, TenneT, Enexis and RENDO; confirms dates and 30-hour duration. Each team tackles one challenge, seeking a practical solution. Mixed backgrounds welcome; energy expertise unnecessary. Experts mentor teams, finalists present to a professional jury. Public viewing via YouTube is explicitly supported. This does not establish a particular channel URL, production studio, producer, mandatory Discord account, or Teams finale.

**S4 — [RENDO announcement](https://www.rendonetwerken.nl/consument/slimme-denkers-gezocht-voor-strijd-tegen-vol-stroomnet/)**, publication date not established from the retrieved passage, retrieved 2026-10-30. Opening and Vijf uitdagingen corroborate dates, organizer group, 30-hour duration, and one challenge per team. This is substantially shared announcement wording, not independent evidence for the detailed track-owner mapping.

## Participant pack retrieval and evidential limits

The repository cites [participant hub](https://www.powerup-drenthe.nl/deelnemers) and [deelnemers.pdf](https://www.powerup-drenthe.nl/deelnemers/deelnemers.pdf). Both returned an accessibility error in the web retrieval tool on 2026-10-30. Searches for the domain plus HackPack/v0.8, participant path, exact event name plus clock times, and producer did not locate an inspectable pack. No matching local participant PDF was found in the filename scan. This is **access-limited/unverified**, not proof that the document does not exist or is false. Its claimed version, 12-page length and page-specific quotations remain unverified.

No inspected primary source establishes whether this existing repository may be reused in a competition submission. Team IP retention does not establish eligibility of pre-event work, third-party license compliance, organizer publicity licenses, or permission to submit an already-built prototype. Treat these as separate unresolved questions; do not invent either a prohibition or permission.

## Canonical discrepancies and correction targets

| Location | Finding and disposition |
|---|---|
| `src/powerup_drenthe_assets.py`, `CHALLENGE_TRACKS` | Detailed prompts are not exact public prompts. Clean-sheet HV/MV redesign, specific greenfield/brownfield park requirements, Natura 2000 scenario, DON municipality model, MKBA and 2027–2035 roadmap are unverified as organizer requirements. They may be authored interpretations; label them accordingly. No evidence found for owner mapping NBNL/TenneT/Province/Province/RENDO+Enexis. |
| Same file, `EVENT_METADATA` | Date/duration/prize values supported. Start 10:00, deadline Friday 16:00, finale 18:00 remain unverified even though 10:00 to 16:00 next day arithmetically equals 30 hours. Cite homepage FAQ for IP rather than an unread HackPack. What The Hackathon producer, specific Discord invite and YouTube handle remain unverified. |
| Same file, `JURY_CRITERIA` | Three named pillars and engineering/legal subrequirements are authored or unverified, not established official rubric. Prize-category prose does not validate equal weighting or these dimensions. |
| Same file, `TIMETABLE_SLOTS` / localized section titles | Exact workshops, mandatory pre-pitch, quiz, hard upload deadline, four-member jury, four-minute Q&A and 20:00–21:00 awards are unverified. Existing evidence-note qualifiers do not neutralize titles asserting official/mandatory rules. |
| `src/hackathon_ideas_assets.py`, `SUBMISSION_CHECKLIST` CHK-01/03/04/05/07 | Station named in first 15 seconds, specific legal/compliance proof, required hard impact metrics, at least 35 seconds of working demo, 90-day pilot and 12-province proof are not verified organizer requirements. Present as optional preparation advice, with no promise of legal compliance. |
| Same, CHK-02/06/08 | Thursday 14:00 feedback, 120-second MP4/1080p, top-two-per-track, four-minute Teams defense remain unverified. Automatic copyright-music disqualification/blocking is not established by event evidence. |
| Same, localized checklist headings and module docstring | Still assert eight mandatory HackPack rules and three official jury criteria despite provisional detail prefixes. Correct the visible headings and categorical assertions, not just metadata. |
| Same, `PARTNER_PILOT` prize targets | Potential implementation opportunities are not a guaranteed pilot award, cash prize, or commitment to deploy. Distinguish proposal ambition from an official prize. |

## Confidence recommendation to final reviewers

- **High confidence:** event dates, online 30-hour format, named five public partners, published cash-prize categories, team IP retention, 3–5 existing-team registration, individual matching, one challenge per team, and public YouTube viewing.
- **High confidence in insufficiency of inspected evidence:** current public materials do not prove exact detailed prompts/owners, formal rubric, clocks, video format, finalist mechanics, or pre-existing-work permission.
- **No falsehood verdict:** missing pack prevents adjudicating whether its alleged contents are correct. Do not convert failed retrieval into contradiction.
- **Material wording conflict:** repository detailed prompts presented as official/exact differ from the currently visible broad public track questions. Public questions are confirmed; expanded scope needs a participant-pack citation or explicit authored-interpretation label.

Root reviewer owns the combined build and mandatory `npm run quality:gate` verification after integrating findings. This evidence-only pass does not claim those gates passed.
