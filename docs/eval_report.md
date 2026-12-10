# Whole-system evaluation: Milestone 5 versus Milestone 6

## Measured comparison

| Measure | Milestone 5 | Milestone 6 |
|---|---|---|
| Golden accuracy (partial = half credit) | 60.0% | 80.0% |
| Strict golden accuracy | 26.7% | 60.0% |
| Should-decline handling | 1/3 | 1/3 |
| Agent task success | Not implemented | 6/6 |
| Agent outcome consistency | Not implemented | 3/3 task pairs |
| Average cost per question | $0.000000 | $0.000000 |
| Average cost per agent run | Not implemented | $0.000000 |
| Question median / maximum time | 21.219s / 52.625s | 16.047s / 23.859s |
| Agent median / maximum time | Not implemented | 39.305s / 65.688s |

## Method and limits

Golden questions are the same 15 used in M5. Initial M6 answers are preserved in `evals/results/m6_golden_initial.csv`; affected reruns are in `m6_golden_fixed.csv`. `m6_golden.csv` takes the rerun where available and otherwise retains the initial answer, without changing its timestamp. This is a targeted-retest snapshot, not a claim that every retained answer ran on the final revision. Grades and reasons are exclusively Jonathan's. Never interpret HTTP success as answer correctness.

Timing uses total evaluation-runner time for questions in both milestones (SQL reference, model calls and retries; excludes pauses between questions), and workflow time for agent runs. Agent consistency means the same terminal status and objective pass/fail outcome in both runs, not identical wording or review-angle choice. All costs are actual reported API costs. The free-only provider and $0 key cap remain in place.

The database refreshed between M5 and M6. Changed football statistics are not themselves a regression; each answer is compared with its contemporaneous SQL reference. There is no controlled claim that prompt changes alone caused an accuracy difference.

## Changes and failure analysis

See `docs/m6_failure_analysis.md` for concrete discrepancies, their categories, the fixing commit, and before/after checks. The fixed shortlist workflow was introduced in commit `88c25a7`. All 15 student grades and six live task results are recorded. The measured rendering improvement is tied to 61dced9; the provider compatibility/token fix is documented with actual before/after traces in docs/agent_traces.md. Database changes and retained initial answers prevent attributing the full accuracy or latency change to a single commit.

Should-decline handling counts only declined_correctly grades. Q07 and Q09 received partial credit despite refusing the principal unsupported claim, because of a missing follow-up and an incorrect outcome inference respectively. Thus 1/3 is full-credit handling, not the raw refusal rate.

## Review files

Read `evals/review_m6/Q01.md` through `Q15.md`. Allowed grades: correct, partial, wrong, declined_correctly, should_have_declined, declined_wrongly. Give one short reason based on the answer and reference. No grade is assigned by this script.