-- Default assignment queries: football-data.org, all five leagues, 2026/27.
-- Historical submission SQL is preserved in queries_historical.sql.
-- Completed-match metrics exclude missing scores. No zero-imputation.

-- Which teams have the most home wins across the five leagues in 2026/27?
WITH scoped AS (SELECT m.*, l.name AS league
FROM public.match m JOIN public.league l USING (league_id)
WHERE m.season = 2026 AND m.match_id < 0
  AND m.league_id IN (-2021, -2014, -2002, -2019, -2015)), games AS (SELECT match_id, league_id, league, match_date, home_team_id AS team_id,
 'home' AS venue, home_goals AS goals_for, away_goals AS goals_against FROM scoped
 WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL
 UNION ALL
 SELECT match_id, league_id, league, match_date, away_team_id, 'away', away_goals, home_goals
 FROM scoped WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL)
SELECT g.league, t.name AS team, count(*) AS matches_counted,
 count(*) FILTER (WHERE goals_for > goals_against) AS home_wins,
 round(100.0 * count(*) FILTER (WHERE goals_for > goals_against) / count(*), 2) AS win_percent
 FROM games g JOIN public.team t USING (team_id) WHERE venue = 'home'
 GROUP BY g.league, t.team_id, t.name ORDER BY home_wins DESC, g.league, t.name, t.team_id;

-- Which teams have the most away wins across the five leagues in 2026/27?
WITH scoped AS (SELECT m.*, l.name AS league
FROM public.match m JOIN public.league l USING (league_id)
WHERE m.season = 2026 AND m.match_id < 0
  AND m.league_id IN (-2021, -2014, -2002, -2019, -2015)), games AS (SELECT match_id, league_id, league, match_date, home_team_id AS team_id,
 'home' AS venue, home_goals AS goals_for, away_goals AS goals_against FROM scoped
 WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL
 UNION ALL
 SELECT match_id, league_id, league, match_date, away_team_id, 'away', away_goals, home_goals
 FROM scoped WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL)
SELECT g.league, t.name AS team, count(*) AS matches_counted,
 count(*) FILTER (WHERE goals_for > goals_against) AS away_wins,
 round(100.0 * count(*) FILTER (WHERE goals_for > goals_against) / count(*), 2) AS win_percent
 FROM games g JOIN public.team t USING (team_id) WHERE venue = 'away'
 GROUP BY g.league, t.team_id, t.name ORDER BY away_wins DESC, g.league, t.name, t.team_id;

-- What are the results and scheduled meetings between Arsenal and Liverpool in 2026/27?
WITH scoped AS (SELECT m.*, l.name AS league
FROM public.match m JOIN public.league l USING (league_id)
WHERE m.season = 2026 AND m.match_id < 0
  AND m.league_id IN (-2021, -2014, -2002, -2019, -2015))
SELECT m.match_date, h.name AS home_team, a.name AS away_team,
 m.status, m.home_goals, m.away_goals FROM scoped m
 JOIN public.team h ON h.team_id=m.home_team_id JOIN public.team a ON a.team_id=m.away_team_id
 WHERE m.league_id=-2021 AND ((m.home_team_id=-57 AND m.away_team_id=-64)
 OR (m.home_team_id=-64 AND m.away_team_id=-57)) ORDER BY m.match_date, m.match_id;

-- How many goals did each team score in its last five completed 2026/27 matches?
WITH scoped AS (SELECT m.*, l.name AS league
FROM public.match m JOIN public.league l USING (league_id)
WHERE m.season = 2026 AND m.match_id < 0
  AND m.league_id IN (-2021, -2014, -2002, -2019, -2015)), games AS (SELECT match_id, league_id, league, match_date, home_team_id AS team_id,
 'home' AS venue, home_goals AS goals_for, away_goals AS goals_against FROM scoped
 WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL
 UNION ALL
 SELECT match_id, league_id, league, match_date, away_team_id, 'away', away_goals, home_goals
 FROM scoped WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL), ranked AS (SELECT *, row_number() OVER (PARTITION BY team_id ORDER BY match_date DESC, match_id DESC) AS game_number FROM games)
SELECT g.league, g.team_id, t.name AS team, count(*) AS matches_counted,
 sum(goals_for) AS goals_scored, sum(goals_against) AS goals_conceded,
 sum(CASE WHEN goals_for > goals_against THEN 3 WHEN goals_for = goals_against THEN 1 ELSE 0 END) AS points,
 round(avg(CASE WHEN goals_for > goals_against THEN 3 WHEN goals_for = goals_against THEN 1 ELSE 0 END), 2) AS points_per_match,
 min(match_date) AS first_match, max(match_date) AS last_match
 FROM ranked g JOIN public.team t USING (team_id) WHERE game_number <= 5
 GROUP BY g.league, g.team_id, t.name
 ORDER BY points_per_match DESC, goals_scored DESC, g.league, t.name, g.team_id;

-- Which teams scored the most in the last 30 days of the stored 2026/27 season?
WITH scoped AS (SELECT m.*, l.name AS league
FROM public.match m JOIN public.league l USING (league_id)
WHERE m.season = 2026 AND m.match_id < 0
  AND m.league_id IN (-2021, -2014, -2002, -2019, -2015)), games AS (SELECT match_id, league_id, league, match_date, home_team_id AS team_id,
 'home' AS venue, home_goals AS goals_for, away_goals AS goals_against FROM scoped
 WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL
 UNION ALL
 SELECT match_id, league_id, league, match_date, away_team_id, 'away', away_goals, home_goals
 FROM scoped WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL)
SELECT g.league, t.name AS team, count(*) AS matches_counted,
 sum(goals_for) AS goals_scored FROM games g JOIN public.team t USING (team_id)
 WHERE match_date >= now() - interval '30 days' AND match_date <= now()
 GROUP BY g.league, t.team_id, t.name ORDER BY goals_scored DESC, g.league, t.name, t.team_id;