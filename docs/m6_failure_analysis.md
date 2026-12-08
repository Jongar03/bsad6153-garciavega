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
