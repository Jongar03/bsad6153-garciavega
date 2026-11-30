-- Run in Supabase SQL Editor. Read-only; no credentials belong in screenshots.
SELECT
  CURRENT_TIMESTAMP AT TIME ZONE 'UTC' AS captured_at_utc,
  (SELECT max(finished_at) AT TIME ZONE 'UTC'
   FROM public.sync_runs
   WHERE status = 'success' AND NOT is_dry_run AND finished_at IS NOT NULL
  ) AS last_successful_sync_utc,
  count(*) AS all_five_matches,
  count(*) FILTER (WHERE status = 'FT') AS all_five_finished,
  count(*) FILTER (WHERE league_id = -2021) AS premier_league_matches,
  count(*) FILTER (WHERE league_id = -2021 AND status = 'FT') AS premier_league_finished
FROM public.match
WHERE season = 2026 AND match_id < 0
  AND league_id IN (-2021, -2014, -2002, -2019, -2015);
