"""Live least-privilege checks. Every test transaction is rolled back."""
import json
import os
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from dotenv import load_dotenv
import psycopg
load_dotenv(ROOT/'.env')
load_dotenv(ROOT.parents[1]/'.env')

TESTS=[
 ('agent_writer', 'DELETE FROM public.match WHERE false'),
 ('agent_writer', "UPDATE public.agent_proposals SET status='accepted' WHERE false"),
 ('agent_writer', "INSERT INTO public.agent_proposals(run_id,content,evidence,status) VALUES (0,'test','{}','accepted')"),
 ('app_reader', "UPDATE public.agent_proposals SET content='tampered' WHERE false"),
]


def main():
    results=[]
    for role,sql in TESTS:
        variable='AGENT_DATABASE_URL' if role=='agent_writer' else 'APP_DATABASE_URL'
        with psycopg.connect(os.environ[variable],connect_timeout=5) as conn:
            actual=conn.execute('SELECT current_user').fetchone()[0]
            if actual!=role:
                raise RuntimeError('Incorrect connected role')
            try:
                conn.execute(sql)
                code='UNEXPECTED_SUCCESS'
            except psycopg.Error as exc:
                code=exc.sqlstate
            finally:
                conn.rollback()
            results.append(dict(role=actual,sql=sql,sqlstate=code,passed=code=='42501',rolled_back=True))
    path=ROOT/'docs/evidence/m6_permissions.json'
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(results,indent=2),encoding='utf-8')
    print(json.dumps(results,indent=2))
    if not all(r['passed'] for r in results):
        sys.exit(1)


if __name__=='__main__':
    main()
