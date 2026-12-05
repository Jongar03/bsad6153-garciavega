"""Run the same chatbot as Streamlit; leave every grade/reason for the student."""
import argparse
import csv
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from dotenv import load_dotenv
load_dotenv(ROOT / '.env')
from app.chatbot import ask
from app.chat_tools import read
from evals.check_reference import read_questions

FIELDS = ['id','question','category','correct_behavior','reference_result','answer','status',
          'tool_calls','api_calls','input_tokens','output_tokens','cost_usd','response_seconds',
          'timestamp_utc','model','attempts','grade','reason']


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--ids', help='Optional comma-separated question IDs')
    parser.add_argument('--output', type=Path, default=ROOT/'evals/results/m5.csv')
    parser.add_argument('--pause', type=float, default=10)
    args = parser.parse_args()
    if args.pause < 0:
        parser.error('Pause cannot be negative')
    if args.output.exists():
        parser.error('Output already exists. Choose another --output to preserve answers and your grades.')
    questions = read_questions(ROOT/'evals/golden_questions.csv')
    if args.ids:
        ids = set(args.ids.split(','))
        if ids - {q['id'] for q in questions}:
            parser.error('Unknown question ID')
        questions = [q for q in questions if q['id'] in ids]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('x', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for i, question in enumerate(questions):
            started = time.monotonic()
            # SQL is instructor/student-curated, never model-written. The same role and
            # read-only transaction constraints as tools apply. Current references <=250 rows.
            reference = read(question['reference_sql']) if question['reference_sql'] else None
            attempts = []
            for attempt in range(3):
                result = ask(question['question'])
                attempts.append(result)
                if result['status'] != 'rate_limited' or attempt == 2:
                    break
                delay = result['retry_after'] or 60
                print(f"{question['id']}: rate limited, waiting {delay:g}s", flush=True)
                time.sleep(delay)
            row = {k: result[k] for k in FIELDS if k in result}
            row.update({k: question[k] for k in ('id','question','category','correct_behavior')})
            row.update(reference_result=json.dumps(reference, default=str), grade='', reason='',
                       input_tokens=sum(r['input_tokens'] for r in attempts),
                       output_tokens=sum(r['output_tokens'] for r in attempts),
                       cost_usd=sum(r['cost_usd'] for r in attempts),
                       response_seconds=round(time.monotonic()-started, 3),
                       tool_calls=json.dumps(result['tool_calls']), api_calls=json.dumps(result['api_calls']),
                       attempts=json.dumps(attempts))
            writer.writerow(row)
            handle.flush()
            print(f"{question['id']}: {result['status']}; {row['input_tokens']}/{row['output_tokens']} tokens; $0", flush=True)
            if i+1 < len(questions):
                time.sleep(args.pause)
    print('Saved '+str(args.output)+'. Grades and reasons are intentionally blank.')


if __name__ == '__main__':
    main()
