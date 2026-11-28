"""football-data.org v4 adapter. Negative IDs reserve a separate provider namespace."""
from datetime import date

from ingest.sync import FixtureClient, SyncError, synchronize, TABLES

COMPETITIONS = {'PL': 2021, 'PD': 2014, 'BL1': 2002, 'SA': 2019, 'FL1': 2015}
STATUSES = {'SCHEDULED': 'TBD', 'TIMED': 'NS', 'IN_PLAY': 'LIVE',
            'PAUSED': 'HT', 'FINISHED': 'FT', 'SUSPENDED': 'SUSP',
            'POSTPONED': 'PST', 'CANCELLED': 'CANC', 'AWARDED': 'AWD'}


def source_id(value):
    if type(value) is not int or not 0 < value <= 2147483647:
        raise ValueError('Invalid provider ID')
    return -value


def normalize(payload, league, season):
    try:
        matches = payload['matches']
        competition = payload['competition']
        if (not isinstance(matches, list) or payload.get('message')
                or payload['resultSet']['count'] != len(matches)
                or source_id(competition['id']) != league):
            raise ValueError('Incomplete response')
        rows = []
        for match in matches:
            if (source_id(match['competition']['id']) != league
                    or date.fromisoformat(match['season']['startDate']).year != season):
                raise ValueError('Wrong scope')
            home, away = match['homeTeam'], match['awayTeam']
            score = match['score']['fullTime']
            rows.append({
                'fixture': {'id': source_id(match['id']), 'date': match['utcDate'],
                            'status': {'short': STATUSES[match['status']]}},
                'league': {'id': league, 'name': competition['name'],
                           'country': match['area']['name'], 'season': season},
                'teams': {'home': {'id': source_id(home['id']), 'name': home['name']},
                          'away': {'id': source_id(away['id']), 'name': away['name']}},
                'goals': {'home': score['home'], 'away': score['away']}})
        return {'response': rows, 'results': len(rows), 'paging': {'current': 1, 'total': 1}, 'errors': []}
    except (KeyError, TypeError, ValueError, AttributeError):
        raise SyncError('Invalid football-data response or unexpected league/season; nothing committed.') from None


class FootballDataClient(FixtureClient):
    def request_details(self, params):
        code = next(code for code, identity in COMPETITIONS.items() if -identity == params['league'])
        return (f'https://api.football-data.org/v4/competitions/{code}/matches',
                {'season': params['season']}, {'X-Auth-Token': self.key})

    def get(self, params):
        return normalize(super().get(params), params['league'], params['season'])


def sync_all(conn, client, args, progress):
    # Each call shares the outer logged_sync transaction: a failure rolls back all leagues.
    result = {'records_fetched': 0, 'records_inserted': 0, 'records_updated': 0,
              'tables': {table: {'inserted': 0, 'updated': 0} for table in TABLES}}
    for code in dict.fromkeys(args.competitions):
        partial = {}
        try:
            batch = synchronize(conn, client, -COMPETITIONS[code],
                                list(dict.fromkeys(args.seasons)), True, partial)
        finally:
            progress['records_fetched'] = result['records_fetched'] + partial.get('records_fetched', 0)
        for field in ('records_fetched', 'records_inserted', 'records_updated'):
            result[field] += batch[field]
        for table in TABLES:
            for field in ('inserted', 'updated'):
                result['tables'][table][field] += batch['tables'][table][field]
    return result
