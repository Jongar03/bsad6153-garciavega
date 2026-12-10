"""Render statistical tables and form answers without model transcription."""


def render_all_team_stats(entry):
    args = entry.get('arguments', {})
    if entry.get('error') or entry.get('tool') != 'get_team_stats':
        return None
    if args.get('team') != '' and args.get('metric') != 'form':
        return None
    rows = entry['result'].get('rows', [])
    if not rows:
        return 'No completed 2026/27 games match this query. Missing data is not zero.'
    metric = args['metric']
    windows = {
        'form': 'Last five completed games per team (fewer where the stored sample is smaller).',
        'recent_goals': f"Rolling {args['days']}-day window ending at query time (UTC).",
        'home_wins': 'All stored completed home games in 2026/27.',
        'away_wins': 'All stored completed away games in 2026/27.',
        'home_away': 'All stored completed games in 2026/27, split by venue.',
    }
    if metric not in windows:
        return None
    columns = [('team', 'Team'), ('league', 'League')]
    if metric == 'home_away':
        columns += [('venue', 'Venue')]
    columns += [('matches_counted', 'Games'), ('wins', 'Wins'), ('win_percent', 'Win %'),
                ('goals_scored', 'Goals scored'), ('goals_conceded', 'Goals conceded'),
                ('points', 'Points'), ('points_per_match', 'Points/game'),
                ('first_match', 'First game UTC'), ('last_match', 'Last game UTC')]
    if metric == 'form':
        columns[4:4] = [('draws', 'Draws'), ('losses', 'Losses')]
    text = ['**Stored 2026/27 football statistics**', windows[metric],
            f"All {len(rows)} returned rows are shown below. Numbers are rendered directly from SQL results.",
            'Only known final scores are counted. Sample sizes differ; cross-league strength is not adjusted. '
            'Historical form cannot guarantee a win or predict the next match. '
            'Equal metric values are ties, even when displayed on separate rows. '
            'Match IDs and full tool arguments are available in the trace.',
            '| '+' | '.join(label for _,label in columns)+' |',
            '| '+' | '.join('---' for _ in columns)+' |']
    def cell(value):
        return str(value).replace('|', '\\|').replace('\n', ' ').replace('\r', ' ')
    for row in rows:
        text.append('| '+' | '.join(cell(row.get(key, '')) for key,_ in columns)+' |')
    return '\n\n'.join(text[:4])+'\n\n'+'\n'.join(text[4:])
