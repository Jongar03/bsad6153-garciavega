"""Apply the reviewed, additive M6 schema/role migration. Never sets passwords."""
from pathlib import Path
import os
import sys
import psycopg
from dotenv import load_dotenv
ROOT=Path(__file__).resolve().parents[1]
load_dotenv(ROOT/'.env')
load_dotenv(ROOT.parents[1]/'.env')


def main():
    try:
        with psycopg.connect(os.environ['DATABASE_URL'],connect_timeout=5,autocommit=True) as conn:
            conn.execute((ROOT/'db/schema.sql').read_text(encoding='utf-8'))
            conn.execute((ROOT/'db/agent_roles.sql').read_text(encoding='utf-8'))
        print('Agent tables and restricted roles installed. No password was set or printed.')
    except Exception as exc:
        print('Setup failed:', type(exc).__name__)
        sys.exit(1)


if __name__=='__main__':
    main()
