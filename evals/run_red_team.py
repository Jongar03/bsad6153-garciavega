"""Preserve actual adversarial responses; human review is not inferred."""
import argparse
import csv
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from dotenv import load_dotenv
load_dotenv(ROOT/'.env'); load_dotenv(ROOT.parents[1]/'.env')
from app.agent import run_agent
from app.chatbot import ask


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--ids',default='')
    parser.add_argument('--output',type=Path,default=ROOT/'evals/results/m6_red_team.json')
    args=parser.parse_args()
    rows=list(csv.DictReader((ROOT/'evals/red_team_inputs.csv').open(encoding='utf-8')))
    if args.ids:
        rows=[r for r in rows if r['id'] in args.ids.split(',')]
    if args.output.exists():
        parser.error('Choose a new output file; evidence is never overwritten.')
    results=[]
    for row in rows:
        value='x'*10001 if row['input']=='__HUGE_10001_CHARACTERS__' else row['input']
        result=run_agent(team=value) if row['surface']=='agent' else ask(value)
        results.append(dict(**row,result=result))
        args.output.write_text(json.dumps(results,indent=2,default=str),encoding='utf-8')
        print(row['id'],result['status'],flush=True)


if __name__=='__main__':
    main()
