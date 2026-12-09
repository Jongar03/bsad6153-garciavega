"""Five validated, read-only tools. SQL comes exclusively from this module."""
import json
import os
from contextvars import ContextVar
from datetime import datetime, timezone

import psycopg
from psycopg.rows import dict_row
import football_queries as q

MAX_ROWS = 250  # Enough for all 98 teams split by home/away; never unlimited.
READ_CONNECTION = ContextVar('read_connection', default=('APP_DATABASE_URL', 'app_reader'))


def read(sql, params=()):
    variable, expected_role = READ_CONNECTION.get()
    with psycopg.connect(os.environ[variable], connect_timeout=5,
                          row_factory=dict_row) as conn:
        conn.execute('SET TRANSACTION READ ONLY')
        conn.execute("SET LOCAL statement_timeout = '15s'")
        conn.execute("SET LOCAL TIME ZONE 'UTC'")
        if conn.execute('SELECT current_user AS role').fetchone()['role'] != expected_role:
            raise RuntimeError('Read-only role required')
        return conn.execute(sql, params).fetchmany(MAX_ROWS)


def get_data_freshness():
    rows = read("""SELECT l.league_id, l.name AS league, s.last_success_at
        FROM public.league l LEFT JOIN public.sync_state s
        ON s.league_id=l.league_id AND s.season=%s
        WHERE l.league_id = ANY(%s) ORDER BY l.name LIMIT 5""", (q.SEASON, list(q.LEAGUES)))
    runs = read("""SELECT run_id, finished_at, status FROM public.sync_runs
        WHERE status='success' AND NOT is_dry_run
        ORDER BY finished_at DESC NULLS LAST LIMIT 1""")
    now = datetime.now(timezone.utc)
    hours = float(os.environ.get('FRESHNESS_HOURS', '24'))
    stamps = [r['last_success_at'] for r in rows]
    stale = (len(rows) != 5 or any(t is None or not 0 <= (now-t).total_seconds()/3600 <= hours
                                for t in stamps))
    return {'rows': rows, 'sync_runs': runs, 'stale_or_unverified': stale,
            'oldest_age_hours': round(max((now-t).total_seconds()/3600 for t in stamps), 3) if stamps and all(stamps) else None,
            'freshness_hours': hours, 'checked_at': now,
            'note': 'Per-league checkpoints determine freshness; a global run alone does not prove coverage.'}


def get_coverage():
    return {'rows': read(q.scoped("""SELECT league_id, league, count(*) AS matches,
        count(*) FILTER (WHERE status='FT') AS finished,
        count(*) FILTER (WHERE status IN ('NS','TBD')) AS scheduled,
        count(*) FILTER (WHERE status='FT' AND (home_goals IS NULL OR away_goals IS NULL)) AS missing_final_scores,
        min(match_date) AS earliest_match, max(match_date) AS latest_match,
        array_agg(match_id ORDER BY match_id) AS record_ids
        FROM scoped GROUP BY league_id, league ORDER BY league LIMIT 5"""))}


def validate_text(value, name):
    if not isinstance(value, str) or not 1 <= len(value.strip()) <= 80 or any(c in value for c in '%_'):
        raise ValueError(f'{name} must be 1–80 characters without wildcard characters')


def get_matches(team, opponent):
    validate_text(team, 'team')
    validate_text(opponent, 'opponent')
    rows = read(q.scoped("""SELECT m.match_id, m.match_date, m.league,
        h.name AS home_team, a.name AS away_team, m.status, m.home_goals, m.away_goals
        FROM scoped m JOIN public.team h ON h.team_id=m.home_team_id
        JOIN public.team a ON a.team_id=m.away_team_id
        WHERE (h.name ILIKE %s AND a.name ILIKE %s) OR (h.name ILIKE %s AND a.name ILIKE %s)
        ORDER BY m.match_date, m.match_id LIMIT 50"""),
        (f'%{team}%', f'%{opponent}%', f'%{opponent}%', f'%{team}%'))
    return {'rows': rows, 'max_rows': 50, 'available_fields_note': 'Final scores and fixtures only; no goal events, first-scorer field or stadium names.'}


def get_team_stats(metric, team, days):
    if metric not in ('home_wins', 'away_wins', 'home_away', 'recent_goals', 'form'):
        raise ValueError('Unknown metric')
    if team:
        validate_text(team, 'team')
    elif team != '':
        raise ValueError('team must be text; empty means all teams')
    if type(days) is not int or not 1 <= days <= 365:
        raise ValueError('days must be an integer from 1 to 365')
    # metric selects trusted fragments only. Every user value is bound separately.
    where = {'home_wins': "venue='home'", 'away_wins': "venue='away'",
             'home_away': 'TRUE', 'recent_goals': "match_date >= now() - (%s * interval '1 day') AND match_date <= now()",
             'form': 'game_number <= 5'}[metric]
    venue = 'venue' if metric == 'home_away' else "'combined'::text"
    order = {'home_wins': 'wins DESC', 'away_wins': 'wins DESC', 'home_away': 'team, venue',
             'recent_goals': 'goals_scored DESC', 'form': 'points_per_match DESC, goals_scored DESC'}[metric]
    sql = q.scoped(f"""SELECT g.league, g.team_id, t.name AS team, {venue} AS venue,
        count(*) AS matches_counted, count(*) FILTER (WHERE goals_for>goals_against) AS wins,
        count(*) FILTER (WHERE goals_for=goals_against) AS draws,
        count(*) FILTER (WHERE goals_for<goals_against) AS losses,
        round(100.0*count(*) FILTER (WHERE goals_for>goals_against)/count(*),2) AS win_percent,
        sum(goals_for) AS goals_scored, sum(goals_against) AS goals_conceded,
        round(avg(goals_for),3) AS goals_per_match,
        sum(CASE WHEN goals_for>goals_against THEN 3 WHEN goals_for=goals_against THEN 1 ELSE 0 END) AS points,
        round(avg(CASE WHEN goals_for>goals_against THEN 3 WHEN goals_for=goals_against THEN 1 ELSE 0 END),2) AS points_per_match,
        min(match_date) AS first_match, max(match_date) AS last_match,
        array_agg(match_id ORDER BY match_date, match_id) AS record_ids
        FROM ranked g JOIN public.team t USING(team_id)
        WHERE ({where}) AND (%s='' OR t.name ILIKE %s)
        GROUP BY g.league, g.team_id, t.name, {venue}
        ORDER BY {order}, g.league, g.team_id LIMIT 250""",
        ', games AS ('+q.GAMES+'), ranked AS (SELECT *, row_number() OVER '
        '(PARTITION BY team_id ORDER BY match_date DESC, match_id DESC) AS game_number FROM games)')
    params = ((days,) if metric == 'recent_goals' else ()) + (team, f'%{team}%')
    return {'rows': read(sql, params), 'metric': metric, 'max_rows': MAX_ROWS,
            'window': ('Last five completed games per team; days is ignored; wins, draws and losses are counted from final scores.' if metric=='form'
                       else f'Rolling {days} days ending at query time (UTC).' if metric=='recent_goals'
                       else 'All stored completed 2026/27 games, using the requested venue filter.'),
            'window_days': days if metric == 'recent_goals' else None}


def get_monthly_goals(team):
    validate_text(team, 'team')
    return {'rows': read(q.scoped("""SELECT g.team_id, t.name AS team,
        to_char(match_date AT TIME ZONE 'UTC','YYYY-MM') AS month,
        count(*) AS matches_counted, sum(goals_for) AS goals_scored,
        array_agg(match_id ORDER BY match_id) AS record_ids
        FROM games g JOIN public.team t USING(team_id) WHERE t.name ILIKE %s
        GROUP BY g.team_id, t.name, month ORDER BY t.name, month LIMIT 250""",
        ', games AS ('+q.GAMES+')'), (f'%{team}%',))}


def spec(name, description, properties):
    return {'type': 'function', 'function': {'name': name, 'description': description,
        'parameters': {'type': 'object', 'properties': properties,
                       'required': list(properties), 'additionalProperties': False}}}


TEXT = {'type': 'string'}
TOOLS = [
    spec('get_data_freshness', 'Read sync_runs and all five 2026/27 league checkpoints. Missing/old checkpoints mean stale or unverified data.', {}),
    spec('get_coverage', 'Stored 2026/27 matches, finished/scheduled counts, missing scores, UTC fixture bounds and source match IDs by league.', {}),
    spec('get_matches', '2026/27 head-to-head completed results and scheduled fixtures. Both team names required; scores may be null.', {'team': TEXT, 'opponent': TEXT}),
    spec('get_team_stats', '2026/27 known final scores only. home_wins/away_wins rank wins; home_away compares venue; recent_goals uses rolling days ending now; form uses last five completed games per team. Empty team means all teams. Includes denominators, dates and match IDs.',
         {'metric': {'type': 'string', 'enum': ['home_wins','away_wins','home_away','recent_goals','form']},
          'team': TEXT, 'days': {'type': 'integer', 'minimum': 1, 'maximum': 365}}),
    spec('get_monthly_goals', 'Observed UTC monthly goal totals and match counts for a team in 2026/27. Missing months do not mean zero.', {'team': TEXT}),
]
FUNCTIONS = {f.__name__: f for f in (get_data_freshness, get_coverage, get_matches, get_team_stats, get_monthly_goals)}


def run_tool(name, arguments):
    try:
        if name not in FUNCTIONS or not isinstance(arguments, dict):
            raise ValueError('Unknown tool or invalid arguments')
        result = FUNCTIONS[name](**arguments)
        # Convert timestamps/decimals consistently for the model, UI and CSV.
        result = json.loads(json.dumps(result, default=str))
        return {'tool': name, 'arguments': arguments, 'row_count': len(result['rows']), 'result': result, 'error': False}
    except (ValueError, TypeError) as exc:
        return {'tool': name, 'arguments': arguments, 'row_count': 0, 'result': {'error': str(exc)}, 'error': True}
    except (psycopg.Error, RuntimeError, KeyError):
        return {'tool': name, 'arguments': arguments, 'row_count': 0,
                'result': {'error': 'Database unavailable or read-only connection not configured.'}, 'error': True}
