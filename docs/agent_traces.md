# Agent trace review

The live agent trace is stored in `agent_runs.steps` and copied into each row of `evals/results/m6.csv`. Pending the private agent connection, no live agent outcome is claimed here.

## Reading the eight-step workflow

1. **validate_input:** the league must be supported and the team filter bounded. Arbitrary instructions are not passed to the model.
2. **get_data_freshness:** inspect all five league checkpoints and the real data age. A stale or missing checkpoint stops the run.
3. **get_team_stats:** retrieve form with the existing M5 SQL tool. `form` means last five completed games; the days argument does not redefine it.
4. **select_candidates:** inspect sample size, recency, exact-name filtering and deterministic order. This step must justify each selected team and every omission at the cutoff.
5. **verify_budget:** require the project key's $0 limit and free-only routing before inference.
6. **model_review_angles:** one model call proposes only allowed angle values and copies evidence IDs. Check for extra fields, omissions, duplication or invented IDs.
7. **validate_evidence:** check exact membership against retrieved team evidence; the save operation also verifies all IDs against the database.
8. **save_proposal:** insert only content, evidence and run reference, leaving status pending. Human review happens separately.

## Actual annotated example and change

Pending live runs. Record run IDs, actual decisions, sensible/wasted steps, an observed issue and the exact before/after trace here after testing. Unit tests and planned steps are not substitutes for the three required live runs.
