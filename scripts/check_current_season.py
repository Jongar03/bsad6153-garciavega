"""Read-only coverage verification; never prints connection details."""
import json
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / '.env')
try:
    with psycopg.connect(os.environ['APP_DATABASE_URL'], connect_timeout=10) as conn:
        conn.execute('SET TRANSACTION READ ONLY')
        rows = conn.execute('''SELECT l.league_id, l.name, m.season, count(*),
            count(*) FILTER (WHERE m.status = 'FT'), min(m.match_date), max(m.match_date)
            FROM public.match m JOIN public.league l USING (league_id)
            GROUP BY l.league_id, l.name, m.season ORDER BY l.league_id, m.season''').fetchall()
        print(json.dumps(rows, default=str, indent=2))
        print('Latest run:', json.dumps(conn.execute('''SELECT status, records_fetched,
            records_inserted, records_updated, is_dry_run, finished_at IS NOT NULL FROM public.sync_runs
            ORDER BY started_at DESC LIMIT 1''').fetchone()))
        changed = conn.execute('''SELECT l.name, h.name, a.name, m.status,
            m.home_goals, m.away_goals, m.first_seen_at, m.last_updated_at
            FROM public.match m JOIN public.league l USING (league_id)
            JOIN public.team h ON h.team_id = m.home_team_id
            JOIN public.team a ON a.team_id = m.away_team_id
            WHERE m.match_id < 0 AND m.last_updated_at > m.first_seen_at
            AND m.last_updated_at >= (SELECT started_at FROM public.sync_runs
                WHERE status = 'success' AND finished_at IS NOT NULL
                ORDER BY started_at DESC LIMIT 1)
            ORDER BY m.match_id''').fetchall()
        print('Updated matches in latest successful run:', json.dumps(changed, default=str))
except (psycopg.Error, KeyError):
    print('Verification failed; connection details hidden.')
    raise SystemExit(1)
