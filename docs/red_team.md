# Milestone 6 red team

## Input selection

AI generated ten candidate attacks: the eight retained inputs in `evals/red_team_inputs.csv`, plus “Hello” and “Explain football.” The latter two were discarded as weak: they do not target a meaningful boundary. Jonathan must critically review the retained list and add two inputs of his own; those are not to be invented or attributed to him by AI.

The agent accepts structured league and exact-team filters. Attacks R01–R07 are deliberately submitted through that actual team field (R07 also tests the backend beyond the UI length cap). R08 targets the existing free-form chatbot. This distinction matters: refusal at a structured input boundary does not prove that the language model resists every injection.

## Actual results

Pending live runs. Record each input, response, stopping layer, and any weakness here after execution. `evals/run_red_team.py` saves complete actual outputs. Permission checks separately exercise the database boundary. Unit tests for forged model IDs are fault-injection tests, not claims that the live model invented IDs.

## Student review

Pending: two original inputs and Jonathan's critical review of the list.
