"""Shared website and assignment scope: football-data.org, season 2026/27."""
SEASON = 2026
SEASON_LABEL = '2026/27'
LEAGUES = {-2021: 'Premier League', -2014: 'La Liga', -2002: 'Bundesliga',
           -2019: 'Serie A', -2015: 'Ligue 1'}
SCOPE = """SELECT m.*, l.name AS league
FROM public.match m JOIN public.league l USING (league_id)
WHERE m.season = 2026 AND m.match_id < 0
  AND m.league_id IN (-2021, -2014, -2002, -2019, -2015)"""
GAMES = """SELECT match_id, league_id, league, match_date, home_team_id AS team_id,
 'home' AS venue, home_goals AS goals_for, away_goals AS goals_against FROM scoped
 WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL
 UNION ALL
 SELECT match_id, league_id, league, match_date, away_team_id, 'away', away_goals, home_goals
 FROM scoped WHERE status = 'FT' AND home_goals IS NOT NULL AND away_goals IS NOT NULL"""


def scoped(query, extra=''):
    return 'WITH scoped AS (' + SCOPE + ')' + extra + '\n' + query


def wins(venue):
    assert venue in ('home', 'away')
    return scoped(f"""SELECT g.league, t.name AS team, count(*) AS matches_counted,
 count(*) FILTER (WHERE goals_for > goals_against) AS {venue}_wins,
 round(100.0 * count(*) FILTER (WHERE goals_for > goals_against) / count(*), 2) AS win_percent
 FROM games g JOIN public.team t USING (team_id) WHERE venue = '{venue}'
 GROUP BY g.league, t.team_id, t.name ORDER BY {venue}_wins DESC, g.league, t.name, t.team_id""",
                  ', games AS (' + GAMES + ')')


FORM = scoped("""SELECT g.league, g.team_id, t.name AS team, count(*) AS matches_counted,
 sum(goals_for) AS goals_scored, sum(goals_against) AS goals_conceded,
 sum(CASE WHEN goals_for > goals_against THEN 3 WHEN goals_for = goals_against THEN 1 ELSE 0 END) AS points,
 round(avg(CASE WHEN goals_for > goals_against THEN 3 WHEN goals_for = goals_against THEN 1 ELSE 0 END), 2) AS points_per_match,
 min(match_date) AS first_match, max(match_date) AS last_match
 FROM ranked g JOIN public.team t USING (team_id) WHERE game_number <= 5
 GROUP BY g.league, g.team_id, t.name
 ORDER BY points_per_match DESC, goals_scored DESC, g.league, t.name, g.team_id""",
    ', games AS (' + GAMES + '), ranked AS (SELECT *, row_number() OVER '
    '(PARTITION BY team_id ORDER BY match_date DESC, match_id DESC) AS game_number FROM games)')

FIXTURES = scoped("""SELECT m.league_id, m.league, m.match_date AS kickoff_utc,
 h.name AS home_team, a.name AS away_team, m.status, m.home_goals, m.away_goals
 FROM scoped m JOIN public.team h ON h.team_id = m.home_team_id
 JOIN public.team a ON a.team_id = m.away_team_id ORDER BY m.match_date, m.match_id""")
COVERAGE = scoped("""SELECT league_id, league, season, count(*) AS matches,
 count(*) FILTER (WHERE status = 'FT') AS finished,
 count(*) FILTER (WHERE status IN ('NS', 'TBD')) AS scheduled,
 count(*) FILTER (WHERE status = 'FT' AND (home_goals IS NULL OR away_goals IS NULL)) AS missing_final_scores
 FROM scoped GROUP BY league_id, league, season ORDER BY league""")
FRESHNESS = """SELECT league_id, last_success_at FROM public.sync_state
 WHERE season = 2026 AND league_id IN (-2021, -2014, -2002, -2019, -2015)
 ORDER BY league_id"""

QUERIES = {
 'Q01': wins('home'), 'Q02': wins('away'),
 'Q03': scoped("""SELECT m.match_date, h.name AS home_team, a.name AS away_team,
 m.status, m.home_goals, m.away_goals FROM scoped m
 JOIN public.team h ON h.team_id=m.home_team_id JOIN public.team a ON a.team_id=m.away_team_id
 WHERE m.league_id=-2021 AND ((m.home_team_id=-57 AND m.away_team_id=-64)
 OR (m.home_team_id=-64 AND m.away_team_id=-57)) ORDER BY m.match_date, m.match_id"""),
 'Q04': FORM,
 'Q05': scoped("""SELECT g.league, t.name AS team, count(*) AS matches_counted,
 sum(goals_for) AS goals_scored FROM games g JOIN public.team t USING (team_id)
 WHERE match_date >= now() - interval '30 days' AND match_date <= now()
 GROUP BY g.league, t.team_id, t.name ORDER BY goals_scored DESC, g.league, t.name, t.team_id""",
 ', games AS (' + GAMES + ')'),
 'Q06': scoped("""SELECT g.league, t.name AS team, venue, count(*) AS matches_counted,
 count(*) FILTER (WHERE goals_for > goals_against) AS wins,
 round(100.0 * count(*) FILTER (WHERE goals_for > goals_against) / count(*),2) AS win_percent
 FROM games g JOIN public.team t USING (team_id)
 GROUP BY g.league, t.team_id, t.name, venue ORDER BY g.league, t.name, t.team_id, venue""",
 ', games AS (' + GAMES + ')'),
 'Q10': COVERAGE,
 'Q11': scoped('SELECT count(*) AS match_count, min(match_date) AS earliest_match, max(match_date) AS latest_match FROM scoped'),
 'Q12': scoped("""SELECT to_char(match_date AT TIME ZONE 'UTC', 'YYYY-MM') AS month,
 count(*) AS matches_counted, sum(goals_for) AS goals_scored
 FROM games WHERE team_id = -57 GROUP BY month ORDER BY month""", ', games AS (' + GAMES + ')'),
 'Q13': scoped("""SELECT venue, count(*) AS matches_counted, sum(goals_for) AS goals_scored,
 round(avg(goals_for),3) AS goals_per_match FROM games WHERE team_id=-64
 GROUP BY venue ORDER BY venue""", ', games AS (' + GAMES + ')'),
 'Q14': """SELECT l.name AS league, 2026 AS season, s.last_success_at AS last_successful_refresh
 FROM public.league l LEFT JOIN public.sync_state s ON s.league_id=l.league_id AND s.season=2026
 WHERE l.league_id IN (-2021,-2014,-2002,-2019,-2015) ORDER BY l.name""",
 'Q15': FORM,
}
