# Whole-system evaluation: Milestone 5 versus Milestone 6

## Measured comparison

| Measure | Milestone 5 | Milestone 6 |
|---|---|---|
| Golden accuracy (partial = half credit) | 60.0% | Pending student grades (0/15) |
| Strict golden accuracy | 26.7% | Pending student grades (0/15) |
| Should-decline handling | 1/3 | Pending student grades (0/15) |
| Agent task success | Not implemented | Pending live agent runs |
| Agent outcome consistency | Not implemented | Pending live agent runs |
| Average cost per question | $0.000000 | $0.000000 |
| Average cost per agent run | Not implemented | Pending live agent runs |
| Question median / maximum time | 21.219s / 52.625s | 16.047s / 23.859s |
| Agent median / maximum time | Not implemented | Pending live agent runs |

## Method and limits

Golden questions are the same 15 used in M5. Initial M6 answers are preserved in `evals/results/m6_golden_initial.csv`; affected reruns are in `m6_golden_fixed.csv`. `m6_golden.csv` takes the rerun where available and otherwise retains the initial answer, without changing its timestamp. This is a targeted-retest snapshot, not a claim that every retained answer ran on the final revision. Grades and reasons are exclusively Jonathan's. Never interpret HTTP success as answer correctness.

Timing uses total evaluation-runner time for questions in both milestones (SQL reference, model calls and retries; excludes pauses between questions), and workflow time for agent runs. Agent consistency means the same terminal status and objective pass/fail outcome in both runs, not identical wording or review-angle choice. All costs are actual reported API costs. The free-only provider and $0 key cap remain in place.

The database refreshed between M5 and M6. Changed football statistics are not themselves a regression; each answer is compared with its contemporaneous SQL reference. There is no controlled claim that prompt changes alone caused an accuracy difference.

## Changes and failure analysis

See `docs/m6_failure_analysis.md` for concrete discrepancies, their categories, the fixing commit, and before/after checks. The fixed shortlist workflow was introduced in commit `88c25a7`. Student grading and live-agent evidence remain pending wherever marked above.

## Review files

Read `evals/review_m6/Q01.md` through `Q15.md`. Allowed grades: correct, partial, wrong, declined_correctly, should_have_declined, declined_wrongly. Give one short reason based on the answer and reference. No grade is assigned by this script.