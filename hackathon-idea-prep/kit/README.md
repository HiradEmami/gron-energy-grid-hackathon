# PowerUp Drenthe data kit

Prepared 31 October 2026 for the BuurtSynergie build, with DON-Kompas as the Track 5 fallback. It uses public sources only. Everything here is input for exploration, not operational, contractual or tariff evidence.

The data portal's terms of use forbid offering links to the portal or to grid operators' own websites without written permission, so this kit names its external sources instead of linking them. Repository files are linked normally.

## 1. Large-consumer demand per municipality (measured, aggregated)

- **Dataset:** *Energiegebiedsprofielen Grootverbruik (GV)*, electricity file `GV_ELK_GEMEENTE.csv`, on the Partners in Energie open data portal. EDSN manages it on behalf of the regional grid operators. Published 1 June 2026; last updated 15 October 2026.
- **Contents:** quarter-hour consumption (`Verbruik afname (KWH)`) and feed-in (`Verbruik invoeding (KWH)`) in kWh, summed over the telemetry-metered large-consumer connections in each municipality, from 1 May 2025 00:00 to 30 April 2026 23:45. Average power in kW is the quarter-hour kWh value times 4.
- **Format:** semicolon-separated, sorted by municipality and then time, about 634 MB for all municipalities. Columns: `Datumtijd`, `Gemeente`, `Verbruik afname (KWH)`, `Verbruik invoeding (KWH)`, `Aantal aansluitingen => 10 afname`, `Aantal aansluitingen => 10 invoeding`, `SJV Afname outlier`, `SJV Invoeding outlier`. The column meanings beyond the names have not been checked against publisher documentation.
- **Publisher's limits:** an indicative first insight per municipality, not a basis for individual or operational decisions. Only connections with telemetry are included; some connection types and privacy- or security-sensitive areas are excluded; connections that cannot be linked to a municipality are left out.
- **What it can show:** when a municipality's large consumers draw power, by season, weekday and time of day, including last winter.
- **What it cannot show:** individual companies, business parks, stations or feeders. It cannot validate the four company profiles, a group's eligibility or any physical headroom.
- **Required attribution** (portal terms of use, last changed 17 April 2025): "gezamenlijke netbeheerders, 2026 — de gezamenlijke regionale netbeheerders behouden hun intellectuele eigendomsrechten (zoals het databankenrecht)".

### Drenthe extract (31 October 2026)

- [`extract_gv_drenthe.py`](extract_gv_drenthe.py) downloads only the 12 Drenthe municipalities, 22.0 MB of the 634 MB file, using HTTP range requests. It writes [`gv_drenthe_summary.json`](gv_drenthe_summary.json). For each municipality, the summary holds annual totals, annual and monthly demand peaks, the annual feed-in peak, and mean weekday and weekend profiles for winter (December–February) and summer (June–August). It also holds the 96 quarter-hours of the peak demand day. The raw slice stays outside the repository; rerun the script to recreate it.
- Each municipality has 35,040 quarter-hours. 26 October 2025 has 100 and 29 March 2026 has 92, so the timestamps are Dutch clock time.
- **First observations** (aggregates of many connections, not companies):
  - **Midday peaks:** large-consumer demand peaks on weekday mornings and middays, not in the evening. In Emmen, the winter weekday mean rises from about 20 MW at night to about 34 MW at 11:00. Weekends stay between about 17 and 22 MW.
  - **Winter months:** monthly demand peaks are highest in January and February. Emmen reached 40.6 MW on 28 January 2026 at 12:15, against about 32–35 MW in June–August.
  - **Feed-in direction:** feed-in from large connections far exceeds their demand in several municipalities. Borger-Odoorn peaks at 169 MW of feed-in against 5 MW of demand; Coevorden at 79 MW against 25 MW. Part of Drenthe's constraint is in the generation direction.
  - **Noordenveld:** its feed-in column is 0 on every row, and every row has a `SJV Invoeding outlier` flag other than 1. Treat its feed-in as unavailable.
- **For BuurtSynergie:** test company schedules against a weekday midday peak and a winter month, not only an evening peak. Decide early whether the demo covers feed-in as well as demand.

## 2. Group transport agreement (GTO) — Enexis conditions

Source: the Enexis business page *Groepstransportovereenkomst*, under network capacity and flexibility solutions, read 31 October 2026. This is a paraphrase, not the official text.

- **What it is:** a group of businesses shares one jointly contracted transport capacity. Each business keeps its own connection.
- **Conditions:**
  - large-business connections only, above 3 × 80 A;
  - the same connection category (voltage level) for all participants;
  - all participants on the same transport distribution station;
  - a legal entity that manages the group capacity and the agreements with Enexis;
  - a telemetry large-consumer meter on each connection;
  - an individual connection agreement for each participant;
  - a joint energy profile (an energy-hub design);
  - a written internal agreement, including liability;
  - a feasibility study first, in consultation with Enexis.
- **Participants without their own capacity** can join only if the group allows it, and they keep their place on the waiting list.
- **Costs:** the group pays jointly for the total contracted transport capacity (kW) and the maximum measured power (kW max), and divides these costs internally. Connection costs and kWh transport invoices stay individual. The 2026 GTO tariff sheet on the same page is a copy-protected PDF; its rates are not reproduced here.
- **Status:** being developed with 10 business parks; Enexis expects a broader offer from 2027. An optional transition period of up to 3 years allows a return to individual transport rights.
- **Operation:** an energy management system is needed to keep the group within its capacity.

**Implication for BuurtSynergie:** the cost to divide is the group's kW-contract and kW-max charge, which the group's peak drives. Keep the euro-per-kW rates as user inputs, filled in from the official tariff sheet, and say so on screen.

## 3. Standard load profiles — not suitable for GTO participants

Search results indicate that code changes (Staatscourant 2019, 51888) replaced the business profile categories E3A–E3D with one E3 category from 2020, and that an ACM case (ACM/15/022654) concerns phasing out the E3 segment. These documents were not re-read for this kit. Connections above 3 × 80 A, the only ones eligible for a GTO, are telemetry-metered, as both the GTO conditions and the GV dataset show. Standard profiles therefore do not describe GTO participants.

## 4. Station data already in this repository

- [Station matrix](../../data/enexis_hs_ms_stations_ip2026_matrix.csv): 119 reconciled Enexis IP2026 planning records with approximate map anchors.
- [Three-station extract](../data/stations.json): the exact rows for HGV, ZLH and MSKZ used by the prep guide.
- [PowerUp Drenthe dataset](../../data/powerup_drenthe_hackathon_tracks.json): 43 Drenthe/Overijssel records as provincial context; its 21-record DON selection is authored.

These are planning quantities, not live loads, switch states or a network model.

## 5. Solution drafts

The runnable drafts built on this kit live in [`hackathon-solution-draft/`](../../hackathon-solution-draft/README.md). BuurtSynergie uses `gv_drenthe_summary.json` for its measured context.
