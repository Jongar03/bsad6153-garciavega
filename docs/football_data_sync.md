# Current-season football sync

The default provider is football-data.org v4. Current-season access was verified
on 28 November 2026 for PL (2021), PD (2014), BL1 (2002), SA (2019), FL1 (2015).
Season 2026 means 2026/27. The default changes in July; use --seasons to override.
If next-season data is not available yet, an empty response fails visibly.

## Run locally

Set FOOTBALL_DATA_API_KEY and DATABASE_URL in the ignored .env file.

```powershell
.\.venv\Scripts\python.exe ingest/sync.py --seasons 2026 --dry-run
.\.venv\Scripts\python.exe ingest/sync.py --seasons 2026
```

Use --competitions PL PD to narrow scope. The legacy provider remains available:
`python ingest/sync.py --provider api-football --league 39 --seasons 2023 2024`.

## Mapping and provenance

All football-data.org league, team and match IDs are stored as negative source
IDs, avoiding collisions with existing positive API-Football IDs. Recover the
original source ID with abs(id). This is a local namespace convention, not a
provider-issued crosswalk. Existing historical rows are preserved. The same real
team or league across providers is not automatically merged. Do not ingest an
overlapping historical season from both sources without deduplication planning.

| Stored field | football-data.org field |
| --- | --- |
| league_id | -competition.id |
| league name/country | competition.name / match.area.name |
| team_id and name | -homeTeam.id or -awayTeam.id; corresponding name |
| match_id | -match.id |
| season | start year of match.season.startDate, checked against requested season |
| match_date | utcDate, validated as a timestamp with time zone |
| home_goals / away_goals | score.fullTime.home / away; NULL stays NULL |
| status | FINISHED→FT, TIMED→NS, SCHEDULED→TBD, IN_PLAY→LIVE, PAUSED→HT, SUSPENDED→SUSP, POSTPONED→PST, CANCELLED→CANC, AWARDED→AWD |

SCHEDULED dates can have provisional times. Only completed matches should be
used for completed-match statistics. Unknown statuses fail for review.
Local audit timestamps describe stored-field changes, not source update times.

## Refresh and failure behavior

Each run fetches the full season for every selected league (five requests by
default). This catches corrections and changes to future fixtures without date
filter assumptions. Requests are spaced at least 6.1 seconds apart; existing
bounded retries and Retry-After handling remain. Free scores are delayed.
All leagues share one transaction and advisory lock. Any failure rolls back
every league's data and checkpoints, with a separate safe failure log.
Upserts change only modified rows; rerunning unchanged data produces zero changes.
Missing source rows are retained. The preview rolls back data/checkpoints but
retains a dry-run log. The 12-hour schedule is a polling target, not a guarantee
through provider/scheduler outages. No live-score or advanced-statistics promise.

## Scheduled deployment

The workflow reads FOOTBALL_DATA_API_KEY and DATABASE_URL from GitHub Actions
repository secrets. Both secrets are configured. The schedule is 00:23 and
12:23 UTC and uses the workflow on the default branch. GitHub may delay runs.
A local load does not deploy GitHub Actions. Never commit .env or put tokens in YAML.
The application must display attribution: Data provided by football-data.org.

Official reference: https://docs.football-data.org/general/v4/competition.html

## Validation evidence — 28 November 2026

- 15 offline checks passed, including namespace conversion, status/NULL handling,
  wrong-season rejection, result-count checks and HTTP retry behavior.
- Temporary-database tests passed for batched inserts, unchanged reruns,
  corrections, audit timestamps, logging and transaction rollback. A simulated
  second-league failure rolled back the first league's write and preserved
  aggregate fetched counts in the failure log.
- Preview `1ccf355d-35d9-4c70-8790-1dc48b69ddb5`: 1,752 matches fetched;
  proposed five leagues, 96 teams and 1,752 matches inserted; all data rolled back.
- Committed run `3f54ca87-7e58-4ac7-96f5-5b4f276abd76`: 1,853 total inserts
  (five leagues, 96 teams, 1,752 matches), zero updates.
- Rerun `e636715b-bd35-4d9c-bc33-c5fc194db49e`: zero inserts and three match
  updates, all in La Liga. This was not an unchanged-source zero-update result;
  conditional upserts detected differences in stored source fields. Before/after
  raw snapshots were not retained, so exact field differences are not recorded.
- Verified through APP_DATABASE_URL: PL 380, PD 380, BL1 306, SA 380, FL1 306
  for season 2026. Historical API-Football seasons 2023 and 2024 remain at 380
  matches each: 2,512 matches total. The latest run completed successfully.
- The FOOTBALL_DATA_API_KEY repository secret was configured and the hosted
  workflow passed all steps, including the database sync, in
  [release verification run](https://github.com/Jongar03/bsad6153-garciavega/actions/runs/46183894789).
  Publication is tracked in [PR #9](https://github.com/Jongar03/bsad6153-garciavega/pull/9);
  the default-branch workflow takes effect when that PR is merged.
