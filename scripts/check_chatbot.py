"""Read-only integration check; one free inference, no grading."""
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from dotenv import load_dotenv
load_dotenv()
from app.chat_tools import run_tool
from app.chatbot import ask

for name, arguments in [
    ('get_data_freshness', {}), ('get_coverage', {}),
    ('get_matches', {'team': 'Arsenal', 'opponent': 'Liverpool'}),
    ('get_team_stats', {'metric': 'home_wins', 'team': '', 'days': 30}),
    ('get_team_stats', {'metric': 'home_away', 'team': 'Liverpool', 'days': 30}),
    ('get_team_stats', {'metric': 'form', 'team': '', 'days': 30}),
    ('get_team_stats', {'metric': 'recent_goals', 'team': '', 'days': 30}),
    ('get_monthly_goals', {'team': 'Arsenal'}),
]:
    entry = run_tool(name, arguments)
    print(name, arguments, 'rows:', entry['row_count'], 'error:', entry['error'], flush=True)
    if entry['error']:
        raise SystemExit('A database tool failed; stopping before inference.')
result = ask('What are the results and scheduled meetings between Arsenal and Liverpool in 2026/27?')
path = Path('evals/results/m5_smoke.json')
path.write_text(json.dumps(result, indent=2), encoding='utf-8')
print('Chat status:', result['status'])
print('Calls:', len(result['api_calls']), 'tokens:', result['input_tokens'], result['output_tokens'])
print('Trace saved to', path)
