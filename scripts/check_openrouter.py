"""Check credentials and list free tool models without printing any secret."""
from pathlib import Path
import os
import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / '.env')
base = 'https://openrouter.ai/api/v1'
try:
    response = requests.get(base+'/key', headers={'Authorization': 'Bearer '+os.environ['OPENROUTER_API_KEY']}, timeout=30)
    print('Key check HTTP:', response.status_code)
    if response.ok:
        info = response.json()['data']
        print('Key spending limit:', info.get('limit'))
        print('Free tier:', info.get('is_free_tier'))
        print('Free request allowance:', info.get('free_model_daily_requests', 'See account limits'))
    models = requests.get(base+'/models', timeout=30)
    models.raise_for_status()
    for model in models.json()['data']:
        price = model.get('pricing', {})
        if (model['id'].endswith(':free') and 'tools' in model.get('supported_parameters', [])
                and all(float(price.get(k, 1)) == 0 for k in ('prompt','completion'))):
            print('Free tool model:', model['id'])
except (requests.RequestException, KeyError, ValueError):
    raise SystemExit('Connection or configuration check failed; no secrets displayed.')
