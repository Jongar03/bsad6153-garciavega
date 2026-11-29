"""Read-only dashboard queries and freshness evaluation."""
from datetime import datetime, timezone
import os

import pandas as pd
import psycopg
import football_queries as queries

# Only trusted SQL constants are composed here. User selections are bound values.
FILTERED_SCOPE = queries.SCOPE.replace('m.season = 2026', 'm.season = %s') + "\n AND (%s::integer IS NULL OR m.league_id = %s)"
FIXTURES = queries.FIXTURES.replace(queries.SCOPE, FILTERED_SCOPE)
FORM = queries.FORM.replace(queries.SCOPE, FILTERED_SCOPE)
LATEST_SYNC = """SELECT max(finished_at) AS last_successful_sync FROM public.sync_runs
 WHERE status = 'success' AND NOT is_dry_run AND finished_at IS NOT NULL"""


def fetch_dashboard(league_id=None):
    if league_id is not None and (type(league_id) is not int or league_id not in queries.LEAGUES):
        raise ValueError('Unknown league selection.')
    # Never use DATABASE_URL or a provider key in the public website.
    with psycopg.connect(os.environ['APP_DATABASE_URL'], connect_timeout=10) as conn:
        conn.execute('SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY')
        conn.execute("SET LOCAL statement_timeout = '30s'")
        conn.execute("SET LOCAL TIME ZONE 'UTC'")
        if conn.execute('SELECT current_user').fetchone()[0] != 'app_reader':
            raise psycopg.OperationalError('The website requires app_reader.')
        result = {}
        params = (queries.SEASON, league_id, league_id)
        for name, query, values in (
            ('coverage', queries.COVERAGE, None),
            ('fixtures', FIXTURES, params),
            ('form', FORM, params),
            ('freshness', queries.FRESHNESS, None),
        ):
            cursor = conn.execute(query, values)
            result[name] = pd.DataFrame(cursor.fetchall(), columns=[c.name for c in cursor.description])
        result['last_sync'] = conn.execute(LATEST_SYNC).fetchone()[0]
    return result


def freshness_message(data, incident_hours=24, now=None):
    now = now or datetime.now(timezone.utc)
    finished = data['last_sync']
    if finished is None:
        return 'warning', 'No completed successful sync has been recorded yet.'
    age = (now - finished).total_seconds() / 3600
    message = f'Last successful sync: {finished:%Y-%m-%d %H:%M} UTC ({max(age, 0):.1f} hours ago). '
    message += 'Refresh target: every 12 hours. '
    if age < 0:
        return 'warning', message + 'The recorded time is in the future; freshness cannot be confirmed.'
    fresh, coverage = data['freshness'], data['coverage']
    expected = set(queries.LEAGUES)
    if (set(fresh['league_id']) != expected or set(coverage['league_id']) != expected
            or fresh['last_success_at'].isna().any()):
        return 'warning', message + '2026/27 coverage or refresh history is missing for one or more leagues.'
    oldest = min(fresh['last_success_at'])
    scope_age = (now - oldest).total_seconds() / 3600
    if (fresh['last_success_at'] > now).any():
        return 'warning', message + 'A league checkpoint is in the future; freshness cannot be confirmed.'
    if age > 12 or scope_age > 12:
        message += f'Data may be out of date. Oldest 2026/27 league refresh: {scope_age:.1f} hours ago. '
        if max(age, scope_age) > incident_hours:
            message += f'The {incident_hours:g}-hour incident threshold is exceeded.'
        return 'warning', message
    return 'success', message + f'All five 2026/27 leagues were refreshed within 12 hours; incident threshold {incident_hours:g} hours.'
