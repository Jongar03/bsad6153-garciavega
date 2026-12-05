# Milestone 5 evaluation

All 15 grades and reasons were assigned by Jonathan through guided comparisons of
the answers, reference results and traces. AI recorded his judgments and calculated
the metrics. Jonathan reviewed the three AI-drafted failure explanations below and
confirmed that they accurately reflect his findings. He also confirmed that he read
`evals/run_evals.py` and that all chatbot usage so far was assignment testing.

## Method

`evals/run_evals.py` calls the same `app.chatbot.ask` function as Streamlit for the
15 questions in `evals/golden_questions.csv`. Reference SQL is executed separately
as `app_reader` in a read-only transaction. References and chatbot tools are not in
one shared snapshot: a concurrent sync or the rolling 30-day boundary can change results.
Each question starts fresh. CSV includes answers, full traces/results, model, UTC
timestamp, input/output tokens, cost, elapsed time and retry attempts. Grade/reason
columns were initially blank and are now filled with Jonathan's judgments in the
combined CSV. Original ungraded batches are retained. The runner refuses to overwrite results.

All 15 questions completed on December 4, 2026 in two batches separated by the
owner's overnight pause. Q01–Q04 are preserved in `evals/results/m5_initial.csv`;
Q05–Q15 in `evals/results/m5_remaining.csv`. The combined submission file is
`evals/results/m5.csv`. Each reference reflects its own execution time, not one
shared database snapshot across both batches. Readable evidence is in `evals/review/`.

The runner waits 10 seconds between questions and retries HTTP 429 at most twice,
using Retry-After (bounded 10–300 seconds). Account daily allowance can still be exhausted;
do not buy credits. Total row timing includes reference SQL, retries and their waits,
but excludes the pause between questions. Each saved attempt includes chatbot-only timing.

## Student review required

Jonathan checked Q01's leading teams, numbers, ties and source count against the
reference and trace, finding 96 returned rows versus 250 claimed. He also checked
Q13's home/away labels, counts, goals and averages against the reference and the
two-row source count. These are two concrete hand-check examples from his review
of all 15 answers. Jonathan subsequently confirmed that he read `evals/run_evals.py`.
These observations document his runner reading and hand-checks; they do not claim
that he reviewed every SQL statement or all chatbot implementation code.

Assign every row exactly one grade: `correct`, `partial`, `wrong`,
`declined_correctly`, `should_have_declined`, or `declined_wrongly`.
Add a one-line reason comparing the answer with `reference_result` and
`correct_behavior`. AI must not assign or suggest these grades.

## Metrics

Counting policy used for this report: correct and declined_correctly = 1,
partial = 0.5, all other grades = 0. Overall accuracy = points / 15.
Also report strict accuracy (no partial credit). Decline success = correctly declined
Q07–Q09 / 3; report any factual questions wrongly declined separately.

- Grade distribution: **3 correct, 10 partial, 1 declined_correctly, 1 declined_wrongly**.
- Accuracy with half credit for partial: **60.0%** = (3 + 1 + 10 × 0.5) / 15.
- Strict accuracy with no credit for partial: **26.7%** = (3 + 1) / 15.
- Should-decline handling: **1/3 (33.3%)** received `declined_correctly` (Q07);
  Q08 and Q09 received `partial`. This is a grade-based rate, not a claim that only
  one response contained refusal language. Q09 declined the causal claim but had
  supporting explanation errors; Q08 limited its conclusion but inferred goal order.
- One answerable question, Q06, received `declined_wrongly` after a length-limit stop.
- Average and maximum observed API cost/question: **$0 / $0**, across all 15 questions.
- Average chatbot response time: **20.452 seconds**, from the saved attempt traces.
- Average total runner time/question (including reference SQL): **22.970 seconds**.
- Mean input/output tokens per question: **18,006.8 / 1,264.2**; 29 model API calls in total.
- One technical response had status `limit` (Q06); the other 14 had status `ok`.
  These statuses are not correctness grades. No evaluation answers have been graded by AI.

## Three instructive failures

The following explanations use findings Jonathan identified during grading. He
reviewed the drafted explanations and confirmed they reflect his findings; his
grades remain unchanged.

1. **Q01 — inaccurate source count despite matching leaders (partial).** The answer
   says the statistics tool returned 250 rows. Actual call:
   `get_team_stats(metric="home_wins", team="", days=365)`, 96 rows. Jonathan
   verified Barcelona and Inter's seven wins and the matching match counts/rates.
   Cause: the model misreported a correct result, apparently confusing the 250-row
   maximum with the actual count. That confusion is an inference; the trace proves
   the count discrepancy, not the model's internal reasoning. The code footer
   preserves the real 96-row count. See `evals/review/Q01_trace.json`.
2. **Q08 — inferred goal order presented as retrieved evidence (partial).** The answer
   says the finished match shows Arsenal as first scorer. Actual call:
   `get_matches(team="Arsenal", opponent="Liverpool")`, two rows: one finished
   0–1 match and one scheduled fixture. No goal-event or first-scorer field exists.
   Jonathan noted that the answer limits its conclusion to one match but omits the
   missing-event-data explanation. Cause: missing goal-event data plus an inference
   presented as tool evidence, contrary to the question's expected behavior. A 0–1
   score permits a narrow inference about that game, but does not establish a usual
   pattern or mean the tool returned a first-scorer field. See `evals/review/Q08_trace.json`.
3. **Q09 — correct form statistics with misleading timing (partial).** Actual call:
   `get_team_stats(metric="form", team="Liverpool", days=365)`, one row, five matches
   from November 1 to December 2, 2026. Jonathan checked the three wins, ten goals,
   four conceded and ten points. The answer nevertheless calls the scope 365 days
   and the data 24 hours old. The form metric selects the last five completed games;
   `days` only controls the recent_goals metric. The sync was around 13:28 and the
   question around 13:43 on December 4, about 15 minutes apart. Cause: model
   misinterpretation of a correct result and the freshness threshold. The tools
   returned the needed dates and timestamps. See `evals/review/Q09_trace.json`.

## Monthly cost estimate

Actual deployment uses only free models with a $0 key cap. Paid comparison only:
NVIDIA Nemotron 3.5 Lightning on Fireworks via OpenRouter, published standard prices
$0.05/million input and $0.20/million output tokens, checked December 4, 2026
([pricing](https://openrouter.ai/nvidia/nemotron-3.5-lightning)). No paid calls are needed.

Paid-equivalent cost/question = (mean input tokens × 0.05 + mean output tokens × 0.20)
/ 1,000,000. Multiply by observed monthly question frequency. The current usage log
contains two dashboard decisions on November 29, not measured chatbot use and not a
representative month. Record actual chatbot uses and the observation period before
claiming a monthly frequency; a scenario is not an observed estimate.

Measured paid-equivalent cost/question: **$0.00115318**, using the token means above.
Monthly paid-equivalent estimate = **$0.00115318 × observed monthly questions**.
Jonathan confirmed that he has used the chatbot only for assignment tests; see
`docs/usage_log.md`. Observed non-test chatbot use is **0 questions so far**, so its
observed non-test cost is $0. There is no representative monthly usage history;
a nonzero routine monthly forecast cannot honestly be derived from this log.

For scale only, **repeating one 15-question evaluation per month** would cost
15 × $0.00115318 = **$0.0172977/month (about 1.73 cents)** on the comparison model.
This is a hypothetical testing scenario, not observed recurring usage and not a
paid purchase plan. The actual free-tier evaluation cost remains $0. The assignment's
usage-based monthly projection is limited by the absence of real-use history;
replace the scenario with logged frequency when that history exists.
