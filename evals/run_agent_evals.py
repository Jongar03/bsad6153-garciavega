"""Run each task twice and check objective criteria against independent SQL."""
import argparse
import csv
import json
from pathlib import Path
import sys
import time
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from dotenv import load_dotenv
load_dotenv(ROOT/'.env')
load_dotenv(ROOT.parents[1]/'.env')
from app.agent import run_agent, DATABASE_LEAGUE_NAMES
from app.agent_store import connection


def check(result, task):
    checks={'expected_status':result['status']==task['expected'], 'bounded_steps':len(result['steps'])<=8,
            'bounded_time':result['response_seconds']<=120, 'zero_cost':result['cost_usd']==0}
    if task['expected']=='declined':
        checks.update(no_proposal=result['proposal_id'] is None,
                      no_model=not any(s['tool']=='model_review_angles' for s in result['steps']))
        return checks
    if not result['proposal_id']:
        checks['proposal_exists']=False
        return checks
    with connection('app_reader') as conn:
        proposal=conn.execute('SELECT * FROM public.agent_proposals WHERE proposal_id=%s',
                              (result['proposal_id'],)).fetchone()
        checks['pending']=proposal['status']=='pending'
        teams=proposal['evidence']['teams']
        checks['team_count']=1<=len(teams)<=3
        checks['league_filter']=all(task['league']=='All five leagues' or r['league']==DATABASE_LEAGUE_NAMES.get(task['league'],task['league']) for r in teams)
        for i,row in enumerate(teams):
            # Independent aggregation over the five latest source match rows, not tool output.
            reference=conn.execute('''WITH last_five AS (
                SELECT match_id, match_date,
                CASE WHEN home_team_id=%s THEN home_goals ELSE away_goals END AS gf,
                CASE WHEN home_team_id=%s THEN away_goals ELSE home_goals END AS ga
                FROM public.match WHERE (home_team_id=%s OR away_team_id=%s)
                AND season=2026 AND match_id<0 AND status='FT'
                AND home_goals IS NOT NULL AND away_goals IS NOT NULL
                ORDER BY match_date DESC, match_id DESC LIMIT 5)
                SELECT count(*) AS games, sum(gf) AS gf, sum(ga) AS ga,
                sum(CASE WHEN gf>ga THEN 3 WHEN gf=ga THEN 1 ELSE 0 END) AS points,
                array_agg(match_id) AS ids,
                max(match_date) BETWEEN now()-interval '30 days' AND now() AS recent
                FROM last_five''', (row['team_id'],)*4).fetchone()
            checks[f'team_{i+1}_sql']=bool(reference['games']==5 and reference['recent'] and
                reference['gf']==row['goals_scored'] and reference['ga']==row['goals_conceded'] and
                reference['points']==row['points'] and set(reference['ids'])==set(row['record_ids']))
    return checks


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=ROOT/'evals/results/m6.csv')
    parser.add_argument('--resume',action='store_true',help='Append only missing task/repeat pairs; preserve existing results.')
    args=parser.parse_args()
    args.output.parent.mkdir(exist_ok=True,parents=True)
    tasks=list(csv.DictReader((ROOT/'evals/agent_tasks.csv').open(encoding='utf-8')))
    finished=set()
    if args.resume and args.output.exists():
        existing=list(csv.DictReader(args.output.open(encoding='utf-8')))
        valid={(task['id'],str(repeat)) for task in tasks for repeat in (1,2)}
        finished={(r['id'],r['repeat']) for r in existing}
        if len(finished)!=len(existing) or not finished<=valid:
            parser.error('Existing results contain duplicate or unknown task/repeat pairs')
    with args.output.open('a' if args.resume else 'x',encoding='utf-8',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=['id','repeat','run_id','status','success','checks','cost_usd','response_seconds','proposal_id','trace'])
        if file.tell() == 0:
            writer.writeheader()
        for task in tasks:
            for repeat in (1,2):
                if (task['id'],str(repeat)) in finished:
                    continue
                result=run_agent(task['league'],task['team'])
                checks=check(result,task)
                writer.writerow(dict(id=task['id'],repeat=repeat,run_id=result['run_id'],status=result['status'],
                    success=all(checks.values()),checks=json.dumps(checks),cost_usd=result['cost_usd'],
                    response_seconds=result['response_seconds'],proposal_id=result['proposal_id'],trace=json.dumps(result)))
                file.flush()
                print(task['id'],repeat,result['status'],checks,flush=True)
                time.sleep(2)


if __name__=='__main__':
    main()
