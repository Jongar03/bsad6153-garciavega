import copy
import unittest
from argparse import Namespace
from unittest.mock import Mock, patch

from ingest.football_data import normalize, FootballDataClient, sync_all
from ingest.sync import SyncError


def payload():
    return {'competition': {'id': 2021, 'name': 'Premier League'},
            'resultSet': {'count': 1}, 'matches': [{
                'id': 123, 'competition': {'id': 2021}, 'area': {'name': 'England'},
                'season': {'startDate': '2026-08-21'}, 'utcDate': '2026-11-28T15:00:00Z',
                'status': 'TIMED', 'homeTeam': {'id': 1, 'name': 'Home'},
                'awayTeam': {'id': 2, 'name': 'Away'},
                'score': {'fullTime': {'home': None, 'away': None}}}]}


class FootballDataTests(unittest.TestCase):
    def test_ids_null_scores_and_finished_status(self):
        data = payload()
        row = normalize(data, -2021, 2026)['response'][0]
        self.assertEqual(row['fixture']['id'], -123)
        self.assertEqual(row['teams']['home']['id'], -1)
        self.assertIsNone(row['goals']['home'])
        self.assertEqual(row['fixture']['status']['short'], 'NS')
        data['matches'][0]['status'] = 'FINISHED'
        data['matches'][0]['score']['fullTime'] = {'home': 0, 'away': 2}
        row = normalize(data, -2021, 2026)['response'][0]
        self.assertEqual(row['fixture']['status']['short'], 'FT')
        self.assertEqual(row['goals']['home'], 0)

    def test_wrong_scope_truncated_and_unknown_status_fail(self):
        for change in ('count', 'season', 'competition', 'status', 'id'):
            data = copy.deepcopy(payload())
            if change == 'count': data['resultSet']['count'] = 2
            elif change == 'season': data['matches'][0]['season']['startDate'] = '2025-08-21'
            elif change == 'competition': data['matches'][0]['competition']['id'] = 2014
            elif change == 'status': data['matches'][0]['status'] = 'UNKNOWN'
            else: data['matches'][0]['id'] = -1
            with self.subTest(change=change), self.assertRaises(SyncError):
                normalize(data, -2021, 2026)

    def test_request_uses_only_selected_provider(self):
        client = FootballDataClient('test-token')
        url, params, headers = client.request_details({'league': -2021, 'season': 2026})
        self.assertEqual(url, 'https://api.football-data.org/v4/competitions/PL/matches')
        self.assertEqual(params, {'season': 2026})
        self.assertEqual(headers, {'X-Auth-Token': 'test-token'})
        client.session.close()

    @patch('ingest.football_data.synchronize')
    def test_multi_league_failure_does_not_commit(self, synchronize):
        synchronize.side_effect = SyncError('failed')
        conn = Mock()
        with self.assertRaises(SyncError):
            sync_all(conn, Mock(), Namespace(competitions=['PL', 'PD'], seasons=[2026]), {})
        conn.commit.assert_not_called()


if __name__ == '__main__':
    unittest.main()
