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
from app import dashboard_data as dashboard

ROOT = Path(__file__).resolve().parents[1]


class Connection:
    def __init__(self):
        self.calls = []
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def execute(self, query, params=None):
        self.calls.append((query, params))
        now = datetime.now(timezone.utc)
        if query == q.COVERAGE:
            columns = ['league_id', 'league', 'season', 'matches', 'finished', 'scheduled', 'missing_final_scores']
            rows = [(identity, name, 2026, 2, 1, 1, 0) for identity, name in q.LEAGUES.items()]
        elif query == dashboard.FIXTURES:
            columns = ['league_id', 'league', 'kickoff_utc', 'home_team', 'away_team', 'status', 'home_goals', 'away_goals']
            rows = [(-2021, 'Premier League', now-timedelta(days=1), 'Arsenal FC', 'Liverpool FC', 'FT', 1, 0),
                    (-2014, 'La Liga', now+timedelta(days=1), 'Madrid', 'Barcelona', 'NS', None, None)]
        elif query == dashboard.FORM:
            columns = ['league', 'team_id', 'team', 'matches_counted', 'goals_scored', 'goals_conceded', 'points', 'points_per_match', 'first_match', 'last_match']
            rows = [('Premier League', -57, 'Arsenal FC', 1, 1, 0, 3, 3.0, now, now)]
        elif query == q.FRESHNESS:
            columns = ['league_id', 'last_success_at']
            rows = [(identity, now) for identity in q.LEAGUES]
        else:
            columns, rows = [], []
        if query == 'SELECT current_user':
            rows = [('app_reader',)]
        elif query == dashboard.LATEST_SYNC:
            rows = [(now,)]
        elif query == dashboard.FIXTURES and params[1] is not None:
            rows = [r for r in rows if r[0] == params[1]]
        elif query == dashboard.FORM and params[1] is not None:
            rows = [r for r in rows if r[0] == q.LEAGUES[params[1]]]
        return SimpleNamespace(description=[SimpleNamespace(name=c) for c in columns],
                               fetchall=lambda: rows, fetchone=lambda: rows[0])


class CurrentSeasonTests(unittest.TestCase):
    def setUp(self):
        import streamlit as st
        st.cache_data.clear()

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
        calls = connect.return_value.calls
        self.assertIn((dashboard.FIXTURES, (2026, None, None)), calls)
        self.assertIn((dashboard.FIXTURES, (2026, -2021, -2021)), calls)
        self.assertIn((dashboard.FORM, (2026, -2021, -2021)), calls)
        self.assertTrue(any('Last successful sync:' in x.value and 'hours ago' in x.value for x in app.success))

    @patch.dict(os.environ, {'APP_DATABASE_URL': 'different-test-connection'})
    @patch('psycopg.connect', side_effect=psycopg.OperationalError('secret must not be shown'))
    def test_database_failure_is_safe(self, connect):
        import streamlit as st
        st.cache_data.clear()
        app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=20).run()
        self.assertFalse(app.exception)
        self.assertTrue(any('unavailable' in x.value for x in app.warning))
        self.assertNotIn('secret must not be shown', str(app.warning))


    @patch.dict(os.environ, {'APP_DATABASE_URL': 'test-only'})
    @patch('psycopg.connect', return_value=Connection())
    def test_freshness_scope_and_thresholds(self, connect):
        data = dashboard.fetch_dashboard()
        now = datetime.now(timezone.utc)
        self.assertEqual(dashboard.freshness_message(data, now=now)[0], 'success')
        data['last_sync'] = now - timedelta(hours=13)
        self.assertEqual(dashboard.freshness_message(data, now=now)[0], 'warning')
        data['last_sync'] = now
        data['freshness']['last_success_at'] = now - timedelta(hours=25)
        level, message = dashboard.freshness_message(data, now=now)
        self.assertEqual(level, 'warning')
        self.assertIn('incident threshold is exceeded', message)
        data['freshness'] = data['freshness'].iloc[:4]
        self.assertIn('missing', dashboard.freshness_message(data, now=now)[1])
        data['last_sync'] = None
        self.assertIn('No completed successful', dashboard.freshness_message(data, now=now)[1])

    @patch.dict(os.environ, {'APP_DATABASE_URL': 'test-only'})
    @patch('psycopg.connect', return_value=Connection())
    def test_team_and_opponent_filters(self, connect):
        app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=20).run()
        app.radio[0].set_value('All season matches').run()
        app.selectbox[1].set_value('Liverpool FC').run()
        app.selectbox[2].set_value('Arsenal FC').run()
        self.assertFalse(app.exception)
        self.assertEqual(app.dataframe[0].value['Home'].tolist(), ['Arsenal FC'])
        app.selectbox[1].set_value('Arsenal FC').run()
        app.selectbox[2].set_value('Liverpool FC').run()
        self.assertEqual(app.dataframe[0].value['Away'].tolist(), ['Liverpool FC'])
        app.radio[0].set_value('Upcoming fixtures').run()
        self.assertTrue(any('No matches match' in x.value for x in app.info))
        app.selectbox[0].set_value('La Liga').run()
        self.assertFalse(app.exception)
        self.assertEqual(app.selectbox[1].value, 'All teams')
        self.assertEqual(app.dataframe[0].value['Home'].tolist(), ['Madrid'])

    @patch.dict(os.environ, {'APP_DATABASE_URL': 'test-only'})
    def test_missing_score_warning_follows_league_selection(self):
        class MissingScoreConnection(Connection):
            def execute(self, query, params=None):
                cursor = super().execute(query, params)
                if query == q.COVERAGE:
                    rows = cursor.fetchall()
                    rows = [(*row[:-1], 1 if row[0] == -2021 else 0) for row in rows]
                    cursor.fetchall = lambda: rows
                return cursor

        with patch('psycopg.connect', return_value=MissingScoreConnection()):
            app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=20).run()
            has_notice = lambda: any('missing scores' in w.value for w in app.warning)
            self.assertFalse(app.exception)
            self.assertTrue(has_notice())
            app.selectbox[0].set_value('La Liga').run()
            self.assertFalse(app.exception)
            self.assertFalse(has_notice())
            self.assertTrue(any('All five' in x.value for x in app.success))
            app.selectbox[0].set_value('Premier League').run()
            self.assertFalse(app.exception)
            self.assertTrue(has_notice())
            app.selectbox[0].set_value('All five leagues').run()
            self.assertTrue(has_notice())

    @patch.dict(os.environ, {'APP_DATABASE_URL': 'test-only', 'APP_PASSWORD': ''})
    @patch('psycopg.connect', return_value=Connection())
    def test_unconfigured_assistant_shows_visitor_message(self, connect):
        app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=20).run()
        self.assertFalse(app.exception)
        self.assertTrue(any('Assistant coming in Week 5' in x.value for x in app.info))
        self.assertFalse(any('APP_PASSWORD' in x.value for x in app.info))
        self.assertEqual(len(app.text_input), 0)

    @patch.dict(os.environ, {'APP_DATABASE_URL': 'test-only', 'APP_PASSWORD': 'test-password-only'})
    @patch('psycopg.connect', return_value=Connection())
    def test_configured_assistant_keeps_sign_in(self, connect):
        app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=20).run()
        self.assertFalse(app.exception)
        self.assertFalse(any('Assistant coming' in x.value for x in app.info))
        self.assertEqual(app.text_input[0].label, 'Password')
        self.assertFalse(any('Your Week 5 chatbot' in x.value for x in app.markdown))

    @patch('psycopg.connect')
    def test_invalid_league_never_reaches_database(self, connect):
        with self.assertRaises(ValueError):
            dashboard.fetch_dashboard('1; DROP TABLE match')
        connect.assert_not_called()

    @patch.dict(os.environ, {'APP_DATABASE_URL': 'test-only'})
    @patch('psycopg.connect')
    def test_admin_role_is_rejected(self, connect):
        conn = connect.return_value.__enter__.return_value
        conn.execute.return_value.fetchone.return_value = ('postgres',)
        with self.assertRaises(psycopg.OperationalError):
            dashboard.fetch_dashboard()
        self.assertNotIn(dashboard.FIXTURES, [c.args[0] for c in conn.execute.call_args_list])


if __name__ == '__main__':
    unittest.main()
