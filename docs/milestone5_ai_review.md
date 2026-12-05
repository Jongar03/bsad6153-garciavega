# Milestone 5 AI review log

## Chatbot, database tools and sign-in integration

**Direct:** Jonathan requested help completing Milestone 5 using his existing
football project, without unnecessary work and without paying for API calls.
The assignment requires read-only function calling, citations, freshness warnings,
usage limits, password-protected chat and inspectable traces.

**Read:** Jonathan confirmed reading `app/chat_tools.py`, `app/chatbot.py`,
`app/chat_ui.py`, and the sign-in code in `app/streamlit_app.py`. Review guidance
covered fixed SQL, parameter binding, role checks, secrets, cost and message limits,
tool dispatch, source footers, errors and the password gate.

**Verify:** Jonathan signed into the local app, submitted the Arsenal–Liverpool
question and five manual problem inputs, and inspected the weather response's
expanded trace. The assistant ran automated safety/UI tests and live tool checks;
these are not represented as commands Jonathan personally executed. The project
key was verified as free-tier with a $0 cap. Code rejects non-free model names,
requires that cap, sets maximum token prices to zero and disables provider fallback.
The weather answer claimed no tools ran even though freshness ran; this evidence
is retained in `docs/evidence/m5_weather_trace.md` and the rules document.

**Decide (Jonathan):** I accept the chatbot for this milestone because many main
statistics match the database. Before relying on it for football decisions, I
would improve the source counts, freshness explanations, and missing details.

## Evaluation runner and results

**Direct:** Use the same chatbot function as the app, run the golden questions and
curated reference SQL, save answers/traces/tokens/cost/time, pause and retry for
rate limits, and leave all grading to Jonathan.

**Read:** Jonathan confirmed reading `evals/run_evals.py`.

**Verify:** All 15 responses were saved in two batches. Jonathan compared each
answer with the reference and trace through guided review and supplied every grade
and reason. For example, he checked Q01's leader statistics and 96-row trace and
Q13's home/away figures, sample sizes and two-row trace. The combined CSV contains
his grades; original ungraded batches are retained. Evaluation API cost was $0.

**Decide:** Jonathan retained the original failures as evaluation evidence. His
grades are 3 correct, 10 partial, 1 declined_correctly and 1 declined_wrongly.
Repeated incorrect source counts, incomplete answers and timing explanations
prevented full credit on many questions; Q06 stopped at a response-length limit.
Technical status `ok` was not treated as an accuracy grade.

## Documentation and reporting

**Direct:** Draft rules, test observations, evaluation metrics, three traced
failures and the Implementation Brief cost update from the real evidence.

**Read/Verify:** Jonathan reviewed the three failure explanations (Q01, Q08 and
Q09) and confirmed they reflect his findings. He confirmed that his chatbot use
has been assignment testing only. No routine-use frequency was invented.

**Decide:** Preserve that limitation. Report both half-credit accuracy (60.0%) and
strict accuracy (26.7%). The paid-equivalent calculation is a comparison only,
not permission to spend. A hypothetical monthly test run is explicitly separate
from an observed real-use monthly estimate.

## Remaining submission evidence

Deployment verification, screencast URL, and private instructor sign-in delivery
must be completed before the assignment is submitted. The no-card account setting
must be shown by Jonathan without showing the API key. Model/output shortcomings
are documented; this milestone does not claim that they were fixed after grading.
