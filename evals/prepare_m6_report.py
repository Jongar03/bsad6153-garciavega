"""Combine measured reruns, preserve student grades, and prepare readable review evidence."""
import csv
import json
from pathlib import Path
import statistics
ROOT=Path(__file__).resolve().parents[1]
RESULTS=ROOT/'evals/results'


def read(name):
    path=RESULTS/name
    return list(csv.DictReader(path.open(encoding='utf-8'))) if path.exists() else []


def write_csv(path,rows):
    with path.open('w',encoding='utf-8',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)


def metrics(rows):
    graded=[r for r in rows if r.get('grade')]
    if len(graded)==len(rows) and rows:
        points={'correct':1,'declined_correctly':1,'partial':.5}
        accuracy=f"{100*sum(points.get(r['grade'],0) for r in rows)/len(rows):.1f}%"
        strict=f"{100*sum(r['grade'] in ('correct','declined_correctly') for r in rows)/len(rows):.1f}%"
        decline=f"{sum(r['id'] in ('Q07','Q08','Q09') and r['grade']=='declined_correctly' for r in rows)}/3"
    else:
        accuracy=strict=decline=f'Pending student grades ({len(graded)}/{len(rows)})'
    times=[float(r['response_seconds']) for r in rows]
    return dict(accuracy=accuracy,strict=strict,decline=decline,
                mean_cost=f"${statistics.mean(float(r['cost_usd']) for r in rows):.6f}" if rows else 'Pending',
                median=f'{statistics.median(times):.3f}s' if times else 'Pending',
                maximum=f'{max(times):.3f}s' if times else 'Pending')


def main():
    initial=read('m6_golden_initial.csv')
    if len(initial)!=15:
        raise RuntimeError('Initial golden run is not complete')
    fixed={r['id']:r for r in read('m6_golden_fixed.csv')}
    previous={r['id']:r for r in read('m6_golden.csv')}
    rows=[]
    directory=ROOT/'evals/review_m6'; directory.mkdir(exist_ok=True)
    for row in initial:
        row=fixed.get(row['id'],row)
        old=previous.get(row['id'])
        if old and old['answer']==row['answer']:
            row['grade'],row['reason']=old['grade'],old['reason']
        rows.append(row)
        text=f"# {row['id']}: student review\n\n{row['question']}\n\n## Expected behavior\n\n{row['correct_behavior']}\n\n## Actual answer\n\n{row['answer']}\n\n## Reference SQL result\n\n```json\n{json.dumps(json.loads(row['reference_result']),indent=2,ensure_ascii=False)}\n```\n\n## Actual tool trace\n\n```json\n{json.dumps(json.loads(row['tool_calls']),indent=2,ensure_ascii=False)}\n```\n\n## Jonathan's judgment\n\nGrade: {row['grade'] or 'pending'}\n\nReason: {row['reason'] or 'pending'}\n"
        (directory/(row['id']+'.md')).write_text(text,encoding='utf-8')
    write_csv(RESULTS/'m6_golden.csv',rows)
    old,new=metrics(read('m5.csv')),metrics(rows)
    tasks=read('m6.csv')
    if len(tasks)==6:
        success=f"{sum(r['success']=='True' for r in tasks)}/6"
        outcomes={}
        for r in tasks:
            outcomes.setdefault(r['id'],[]).append((r['status'],r['success']))
        consistency=f"{sum(len(v)==2 and v[0]==v[1] for v in outcomes.values())}/3 task pairs"
        agent_cost=f"${statistics.mean(float(r['cost_usd']) for r in tasks):.6f}"
        times=[float(r['response_seconds']) for r in tasks]
        agent_times=f'{statistics.median(times):.3f}s / {max(times):.3f}s'
    else:
        success=consistency=agent_cost=agent_times='Pending live agent runs'
    lines=['# Whole-system evaluation: Milestone 5 versus Milestone 6',
           '## Measured comparison',
           '| Measure | Milestone 5 | Milestone 6 |','|---|---|---|',
           f"| Golden accuracy (partial = half credit) | {old['accuracy']} | {new['accuracy']} |",
           f"| Strict golden accuracy | {old['strict']} | {new['strict']} |",
           f"| Should-decline handling | {old['decline']} | {new['decline']} |",
           f'| Agent task success | Not implemented | {success} |',
           f'| Agent outcome consistency | Not implemented | {consistency} |',
           f"| Average cost per question | {old['mean_cost']} | {new['mean_cost']} |",
           f'| Average cost per agent run | Not implemented | {agent_cost} |',
           f"| Question median / maximum time | {old['median']} / {old['maximum']} | {new['median']} / {new['maximum']} |",
           f'| Agent median / maximum time | Not implemented | {agent_times} |',
           '## Method and limits',
           'Golden questions are the same 15 used in M5. Initial M6 answers are preserved in `evals/results/m6_golden_initial.csv`; affected reruns are in `m6_golden_fixed.csv`. `m6_golden.csv` takes the rerun where available and otherwise retains the initial answer, without changing its timestamp. This is a targeted-retest snapshot, not a claim that every retained answer ran on the final revision. Grades and reasons are exclusively Jonathan\'s. Never interpret HTTP success as answer correctness.',
           'Timing uses total evaluation-runner time for questions in both milestones (SQL reference, model calls and retries; excludes pauses between questions), and workflow time for agent runs. Agent consistency means the same terminal status and objective pass/fail outcome in both runs, not identical wording or review-angle choice. All costs are actual reported API costs. The free-only provider and $0 key cap remain in place.',
           'The database refreshed between M5 and M6. Changed football statistics are not themselves a regression; each answer is compared with its contemporaneous SQL reference. There is no controlled claim that prompt changes alone caused an accuracy difference.',
           '## Changes and failure analysis',
           'See `docs/m6_failure_analysis.md` for concrete discrepancies, their categories, the fixing commit, and before/after checks. The fixed shortlist workflow was introduced in commit `88c25a7`. All 15 student grades and six live task results are recorded. The measured rendering improvement is tied to 61dced9; the provider compatibility/token fix is documented with actual before/after traces in docs/agent_traces.md. Database changes and retained initial answers prevent attributing the full accuracy or latency change to a single commit.',
           'Should-decline handling counts only declined_correctly grades. Q07 and Q09 received partial credit despite refusing the principal unsupported claim, because of a missing follow-up and an incorrect outcome inference respectively. Thus 1/3 is full-credit handling, not the raw refusal rate.',
           '## Review files',
           'Read `evals/review_m6/Q01.md` through `Q15.md`. Allowed grades: correct, partial, wrong, declined_correctly, should_have_declined, declined_wrongly. Give one short reason based on the answer and reference. No grade is assigned by this script.']
    table_end=next(i for i,s in enumerate(lines) if i>2 and s.startswith('## '))
    (ROOT/'docs/eval_report.md').write_text('\n\n'.join(lines[:2])+'\n\n'+'\n'.join(lines[2:table_end])+'\n\n'+'\n\n'.join(lines[table_end:]),encoding='utf-8')
    print('Prepared 15 review files and comparison report; no grades inferred.')


if __name__=='__main__':
    main()
