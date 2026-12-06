# Milestone 4 app verification

## Three displayed numbers checked on 29 November 2026

Website: https://bsad6153-garciavega.onrender.com/

Jonathan ran the SQL below directly in the Supabase SQL Editor and supplied a
screenshot of the results. The preceding website screenshots show the same
three values. This records a student-run comparison, not an assistant-run query.

| Number | Website | Supabase SQL | Result |
| --- | ---: | ---: | --- |
| All five leagues, season matches | 1,752 | 1,752 | Match |
| La Liga, season matches | 380 | 380 | Match |
| La Liga, finished matches | 130 | 130 | Match |

```sql
SELECT
  COUNT(*) AS all_five_leagues_matches,
  COUNT(*) FILTER (WHERE league_id = -2014) AS la_liga_matches,
  COUNT(*) FILTER (
    WHERE league_id = -2014 AND status = 'FT'
  ) AS la_liga_finished
FROM public.match
WHERE season = 2026
  AND match_id < 0
  AND league_id IN (-2021, -2014, -2002, -2019, -2015);
```

Scope: football-data.org, 2026/27 (stored season 2026). Negative IDs distinguish
this provider from the historical API-Football records. La Liga has local ID
-2014. The finished metric counts FT status, rather than all scheduled fixtures.
The website totals describe the selected league's full season even when the
table is set to Upcoming fixtures. No date boundary or extra join is involved
in this count comparison.

No mismatch was observed. The screenshots do not provide exact capture times;
this is a matching observation during the guided session, not a simultaneous
database snapshot. Future finished totals can change after syncs; the app caches
reads for ten minutes. No discrepancy or student experience has been invented.

### Student-provided evidence

![All five leagues showing 1752 matches](evidence/milestone4/all_leagues.png)

![La Liga showing 380 matches and 130 finished](evidence/milestone4/la_liga.png)

![Supabase result showing 1752, 380 and 130](evidence/milestone4/supabase_number_check.png)

## Read-only access verification

Jonathan ran `scripts/check_app_read_only.py` locally and supplied the screenshot
below. It read APP_DATABASE_URL from the local environment, connected as
app_reader, successfully selected match data, and received SQLSTATE 42501
(permission denied) for an UPDATE. The statement used WHERE FALSE and the
transaction was rolled back; no records changed. The test did not impose a
read-only transaction, so the denial tests database permissions.

This is the local credential Jonathan was instructed to copy into Render.
Render's stored secret was not independently retrieved or compared. The live
website separately demonstrated successful reads. This test establishes denied
UPDATE on public.match, not an exhaustive audit of every possible write privilege.

![Student-run read-only check showing all four PASS messages](evidence/milestone4/read_only_check.png)

## Milestone 4 fixes verified on the development branch

On 29 November 2026, the assistant ran read-only requests through the updated
app data layer. All-league selection returned 1,752 fixtures and 96 form teams;
La Liga returned 380 fixtures and 20 form teams, with only league -2014 present.
The banner read sync_runs and displayed the successful finish time plus elapsed
hours. These checks validate the branch code, not a redeployment of the live site.
Offline checks cover bound league parameters, UI filtering, stale/missing scope
history, database failures, invalid league input and rejection of an admin role.
The student screenshots above remain the separately observed live-site evidence.

## Usage-driven team filter — 29 November 2026

The student reported spending eight minutes finding Arsenal–Liverpool meetings
and requested a faster lookup. Added Team and optional Opponent selectors to
the match table, matching either home/away order. Select All season matches
to see completed and scheduled meetings together. These controls leave league
metrics and form unchanged, as explained in the UI. This documents the change,
not a claim that a follow-up timed student session has occurred.

Validation: 28 offline tests passed, including both team-selection directions,
no upcoming meeting, and changing leagues without retaining an invalid team.

## Final student-run public website and SQL comparison — 30 November 2026

Jonathan supplied the three screenshots below after the title correction was
deployed. The public address shown is https://jongar-footbal.me (one final l in
footbal). The Supabase SQL result records capture time **2026-11-30 16:17:30.67276
UTC**. The website screenshots were separate captures, not an atomic snapshot;
their exact capture times are not shown. Their banners display **08:46 UTC**
with ages of 7.4 and 7.5 hours respectively, consistent with the SQL successful
sync timestamp **2026-11-30 08:46:09.705586 UTC** at the displayed minute precision.

| Selection and metric | Website | Student-run SQL | Result |
| --- | ---: | ---: | --- |
| All five leagues: season matches | 1752 | 1752 | Match |
| All five leagues: finished matches | 593 | 593 | Match |
| Premier League: season matches | 380 | 380 | Match |
| Premier League: finished matches | 120 | 120 | Match |

Query: [final_number_check.sql](evidence/milestone4/final_number_check.sql).
These are point-in-time observations; later syncs can change finished totals.
They verify displayed counts and the banner timestamp, not hosted database write
permissions. The earlier assistant-run JSON is separate from this student-run SQL.

![Public all-five-league totals and freshness banner](evidence/milestone4/final_all_leagues.png)

![Public Premier League totals and freshness banner](evidence/milestone4/final_premier_league.png)

![Student-run Supabase SQL totals and UTC timestamps](evidence/milestone4/final_supabase_numbers.png)
