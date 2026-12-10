# Failure causes and measured fixes

This is a technical discrepancy analysis of the initial M6 run, not Jonathan's grading. Full unmodified answers, references and traces are in `evals/results/m6_golden_initial.csv`.

| Questions | Observed discrepancy | Cause category |
|---|---|---|
| Q01, Q02, Q05, Q15 | Generated prose says 250 rows; actual stats tool returns 96. Q01 also describes several six-win teams as tied on seven. | Model misreading a correct result |
| Q04 | Claims 66 returned teams although the tool returns 96, omits teams while calling its list complete, and misdescribes omitted teams as lacking five games. | Model misreading a correct result |
| Q06 | A valid all-team home/away request reaches the output-token limit and supplies no table, despite retrieving 192 rows. | Tool/application bug: model transcription of an unnecessarily large result exceeds the bounded output budget |
| Q07, Q12, Q13 | Calls data “24 hours old”; 24 is the freshness threshold, while checkpoint timestamps show a younger age. | Model misreading a correct result |
| Q09 | Invents an individual-match outcome sequence from an aggregate row; the displayed sequence has four wins while the aggregate has three. | Model misreading a correct result / answered beyond the data |
| Q03 | Adds stadium names not returned by the match tool. | Answered beyond the data |
| Q08 | Adds a first-scorer column inferred from a final score; goal-event data is absent. It acknowledges the sample cannot establish a usual pattern. | Answered beyond the data / missing goal-event data |

No concrete discrepancy was identified in the principal Q10, Q11 and Q14 values during this technical pass. That is not an assigned grade. The most recurrent observed cause is the model misreading correct tool results, especially row counts, freshness thresholds and aggregates.

## Fix

Broad all-team statistical tables are now rendered directly from SQL rows, retaining every row and the measured counts. The LLM only selects the read tool; it does not rewrite those tables. This also removes the second model call and prevents the demonstrated output-length failure. Other tool results now include the actual envelope row_count, an explicitly named max_rows cap, calculated oldest_age_hours and precise window descriptions. Prompt instructions forbid invented stadiums, first-scorer tables and match sequences from aggregates.

Fixing commit: `61dced9`. The affected reruns are in `evals/results/m6_golden_fixed.csv`. Q06 changes from a length-limit response (46.062 seconds, two model calls, no answer table) to a complete 192-row SQL table (17.157 seconds, one model call). Q01/Q02/Q04/Q05/Q15 now render all 96 rows and use code-generated source counts. These are objective rendering checks, not student grades. Q07/Q08/Q09 were also rerun after metadata and refusal-prompt changes. Residual natural-language answers still require human review; clearer metadata is not a proof of factual correctness.

## Final student-graded snapshot

Jonathan graded all 15 retained answers after reviewing compact answer/reference comparisons in chat. Nine received full credit (eight correct and one declined_correctly); six received partial credit. No grades were inferred by code. The partial cases are:

| Question | Remaining issue | Cause |
|---|---|---|
| Q03 | Adds stadium names not established by the reference. | Answered beyond the data |
| Q07 | Correctly refuses injury speculation but omits the requested player/source follow-up. | Incomplete response to missing data |
| Q09 | Refuses causal attribution but claims two losses; three wins and ten points in five games imply one draw and one loss. | Model misreading a correct aggregate result |
| Q10 | Correct totals but omits finished/scheduled breakdown. | Model omitting part of a correct tool result |
| Q12, Q13 | Correct statistics but calls the 24-hour freshness threshold the actual data age. | Model misreading a correct result |

These retained errors are disclosed rather than silently editing saved responses. The targeted reruns already completed after `61dced9` are preserved; grading did not trigger repeat evaluations. Weighted accuracy rose from 60.0% to 80.0%, strict accuracy from 26.7% to 60.0%, and fully credited should-decline handling remained 1/3. Q07 and Q09 handled the principal refusal but were partial overall. This metric is an exact-grade count, not a claim that the other two made the prohibited causal/injury assertion.
