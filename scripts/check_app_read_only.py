"""Verify app_reader SELECT access and denied UPDATE without changing records."""
import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv


def main():
    load_dotenv(Path(__file__).resolve().parents[1] / '.env')
    url = os.getenv('APP_DATABASE_URL')
    if not url:
        print('[FAIL] APP_DATABASE_URL is missing.')
        return 1
    try:
        with psycopg.connect(url, connect_timeout=10) as conn:
            conn.execute("SET LOCAL statement_timeout = '10s'")
            user = conn.execute('SELECT current_user').fetchone()[0]
            if user != 'app_reader':
                print('[FAIL] Expected app_reader; write test skipped.')
                conn.rollback()
                return 1
            print('[PASS] Connected as app_reader using APP_DATABASE_URL.')
            conn.execute('SELECT match_id FROM public.match LIMIT 1').fetchall()
            print('[PASS] Reading match data is allowed.')
            # Test role permissions, not a read-only transaction restriction.
            # FALSE matches no rows even if UPDATE is unexpectedly allowed.
            try:
                conn.execute('UPDATE public.match SET home_goals = home_goals WHERE FALSE')
            except psycopg.errors.InsufficientPrivilege:
                conn.rollback()
                print('[PASS] UPDATE rejected: permission denied (SQLSTATE 42501).')
                print('[PASS] Transaction rolled back. No records changed.')
                return 0
            conn.rollback()
            print('[FAIL] UPDATE was allowed. Review app_reader permissions.')
            print('No rows matched; transaction rolled back. No records changed.')
            return 1
    except psycopg.Error:
        print('[FAIL] Database check could not finish; sensitive error details hidden.')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
