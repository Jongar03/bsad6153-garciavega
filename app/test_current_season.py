"""Exercise website filters and failures without external services."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
import os
import unittest
from unittest.mock import patch

import psycopg
from streamlit.testing.v1 import AppTest
import football_queries as q
from evals.check_reference import read_questions

ROOT = Path(__file__).resolve().parents[1]


class Connection:
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def execute(self, query):
        now = datetime.now(timezone.utc)
        if query == q.COVERAGE:
            columns = ['league_id', 'league', 'season', 'matches', 'finished', 'scheduled', 'missing_final_scores']
            rows = [(identity, name, 2026, 2, 1, 1, 0) for identity, name in q.LEAGUES.items()]
        elif query == q.FIXTURES:
            columns = ['league_id', 'league', 'kickoff_utc', 'home_team', 'away_team', 'status', 'home_goals', 'away_goals']
            rows = [(-2021, 'Premier League', now-timedelta(days=1), 'Arsenal FC', 'Liverpool FC', 'FT', 1, 0),
                    (-2014, 'La Liga', now+timedelta(days=1), 'Madrid', 'Barcelona', 'NS', None, None)]
        elif query == q.FORM:
            columns = ['league', 'team_id', 'team', 'matches_counted', 'goals_scored', 'goals_conceded', 'points', 'points_per_match', 'first_match', 'last_match']
            rows = [('Premier League', -57, 'Arsenal FC', 1, 1, 0, 3, 3.0, now, now)]
        elif query == q.FRESHNESS:
            columns = ['league_id', 'last_success_at']
            rows = [(identity, now) for identity in q.LEAGUES]
        else:
            columns, rows = [], []
        return SimpleNamespace(description=[SimpleNamespace(name=c) for c in columns], fetchall=lambda: rows)


class CurrentSeasonTests(unittest.TestCase):
    def test_assignment_exports_match_shared_scope(self):
        rows = read_questions(ROOT / 'evals/golden_questions.csv')
        for row in rows:
            if row['id'] in q.QUERIES:
                self.assertEqual(row['reference_sql'], ' '.join(q.QUERIES[row['id']].split())+';')
        for identity in ('Q01', 'Q02', 'Q03', 'Q04', 'Q05'):
            self.assertIn(q.QUERIES[identity], (ROOT / 'db/queries.sql').read_text())

    @patch.dict(os.environ, {'APP_DATABASE_URL': 'test-only'})
    @patch('psycopg.connect', return_value=Connection())
    def test_results_upcoming_and_league_filters(self, connect):
        app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=20).run()
        self.assertFalse(app.exception)
        self.assertEqual(app.selectbox[0].value, 'All five leagues')
        self.assertEqual(app.dataframe[0].value['Home'].tolist(), ['Arsenal FC'])
        app.radio[0].set_value('Upcoming fixtures').run()
        self.assertFalse(app.exception)
        self.assertEqual(app.dataframe[0].value['Home'].tolist(), ['Madrid'])
        app.selectbox[0].set_value('Premier League').run()
        self.assertFalse(app.exception)
        self.assertTrue(any('No matches match' in x.value for x in app.info))

    @patch.dict(os.environ, {'APP_DATABASE_URL': 'different-test-connection'})
    @patch('psycopg.connect', side_effect=psycopg.OperationalError('secret must not be shown'))
    def test_database_failure_is_safe(self, connect):
        import streamlit as st
        st.cache_data.clear()
        app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=20).run()
        self.assertFalse(app.exception)
        self.assertTrue(any('unavailable' in x.value for x in app.warning))
        self.assertNotIn('secret must not be shown', str(app.warning))


if __name__ == '__main__':
    unittest.main()
