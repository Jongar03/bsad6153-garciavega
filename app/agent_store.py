"""Database operations with separate agent and human-review credentials."""
import os
from contextlib import contextmanager
import psycopg
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb


@contextmanager
def connection(role='agent_writer'):
    variable = 'AGENT_DATABASE_URL' if role == 'agent_writer' else 'APP_DATABASE_URL'
    with psycopg.connect(os.environ[variable], connect_timeout=5, row_factory=dict_row) as conn:
        conn.execute("SET LOCAL statement_timeout = '5s'")
        conn.execute("SET LOCAL lock_timeout = '3s'")
        if conn.execute('SELECT current_user AS role').fetchone()['role'] != role:
            raise RuntimeError('Incorrect database role')
        yield conn


def create_run(goal):
    with connection() as conn:
        return conn.execute('INSERT INTO public.agent_runs(goal) VALUES (%s) RETURNING run_id',
                            (goal,)).fetchone()['run_id']


def record_run(run_id, result, finished=False):
    with connection() as conn:
        conn.execute('''UPDATE public.agent_runs SET steps=%s, status=%s,
            tokens_in=%s, tokens_out=%s, cost_usd=%s,
            finished_at=CASE WHEN %s THEN now() ELSE NULL END WHERE run_id=%s''',
            (Jsonb(result['steps']), result['status'], result['tokens_in'],
             result['tokens_out'], result['cost_usd'], finished, run_id))


def save_proposal(run_id, content, evidence):
    ids = evidence.get('record_ids')
    if not isinstance(ids, list) or not ids or any(type(i) is not int for i in ids):
        raise ValueError('Evidence must contain integer match IDs')
    with connection() as conn:
        found = conn.execute('SELECT match_id FROM public.match WHERE match_id=ANY(%s)', (ids,)).fetchall()
        if {r['match_id'] for r in found} != set(ids):
            raise ValueError('Evidence rejected: cited match does not exist')
        return conn.execute('''INSERT INTO public.agent_proposals(run_id, content, evidence)
            VALUES (%s,%s,%s) RETURNING proposal_id''', (run_id, content, Jsonb(evidence))).fetchone()['proposal_id']


def list_proposals():
    with connection('app_reader') as conn:
        return conn.execute('''SELECT p.*, r.steps, r.status AS run_status FROM public.agent_proposals p
            JOIN public.agent_runs r USING(run_id) ORDER BY proposal_id DESC LIMIT 20''').fetchall()


def review_proposal(proposal_id, status, note):
    if status not in ('accepted', 'rejected') or not isinstance(note, str) or len(note) > 1000:
        raise ValueError('Invalid review')
    with connection('app_reader') as conn:
        return conn.execute('''UPDATE public.agent_proposals SET status=%s, reviewed_at=now(),
            reviewer_note=%s WHERE proposal_id=%s AND status='pending' RETURNING proposal_id''',
            (status, note, proposal_id)).fetchone() is not None
