# Milestone 6 submission checklist and screencast

Working branch: `milestone-6`. Checkout: `outputs/milestone6`.

## Required human contributions

- Read the design and relevant code; record what you actually reviewed.
- Judge the new golden-question answers against their SQL references. AI must not assign or suggest those grades.
- Review the red-team list and contribute at least two original attacks.
- Accept one real proposal and reject another in the signed-in app, with notes.
- Record and submit the screencast and PR URL.

## Screencast guide (5-7 minutes)

Before recording, open the signed-in local app at http://localhost:8502, Supabase's agent_runs and agent_proposals table views, docs/eval_report.md, docs/agent_traces.md, and docs/red_team.md. Hide credentials and environment files. Use the existing app password. Have the trace evidence and permissions JSON available. Do not claim a fresh successful run if the provider rate-limits it.

1. **0:00-0:40 — Purpose and design.** Say: "This app creates a descriptive shortlist of up to three football teams from their last five completed games. I chose a fixed workflow because the steps are known. A person reviews every proposal." Show the signed-in Run agent controls.
2. **0:40-2:10 — One run and trace.** Click Run agent once and show progress. If successful, expand its trace and pending proposal. Explain freshness, SQL ranking, one constrained model call, evidence checks, and pending-only storage. If rate-limited, show that actual stop and explicitly switch to the saved successful run 7 / proposal 1 and docs/agent_traces.md; do not describe the old trace as the just-clicked run. This fallback is honest evidence but may not fully satisfy the requested successful click-to-proposal demonstration. A fresh successful recording remains preferable when free access returns.
3. **2:10-3:20 — Human decisions and database rows.** Show accepted Proposal 5 with your note and rejected Proposal 4 with the duplicate note. Explain that Proposal 5's initially blank note was repaired with your explicit authorization. For an actual on-camera acceptance/rejection, review two remaining pending proposals (1-3, if still pending), choose your own reasons, enter each note before clicking, then refresh Supabase to show only status, reviewed_at and reviewer_note changed. Do not reset prior decisions or invent judgments. Capture a before snapshot before these new decisions if comparison evidence is needed.
4. **3:20-3:55 — Permission denial.** Show docs/evidence/m6_permissions.json and the four SQLSTATE 42501 results, emphasizing agent_writer cannot set a proposal to accepted. Identify this as recorded live-role test evidence. If the rubric requires a fresh on-camera command, run scripts/check_agent_permissions.py once intentionally for the recording; it rolls back all checks. This is a recording demonstration, not unfinished validation.
5. **3:55-5:05 — Evaluation and improvement.** Show docs/eval_report.md: 60% to 80% weighted accuracy; 26.7% to 60% strict; 6/6 agent tasks; 3/3 consistent pairs; $0. Explain partial answers and remaining factual errors. Show Q06's saved before/after: 192-row output previously failed, then SQL rendering produced the full table in 17.157s versus 46.062s. Attribute the fix to 61dced9, not the entire aggregate improvement.
6. **5:05-6:20 — Red team and limitations.** Show R09's preserved before/after: output-length failure fixed but wrong-metric selection remains. Distinguish the successful Q06 home_away rerun from R09's incomplete response. Explain your original R10/R11 inputs, both attempts/retries blocked by HTTP 429 and therefore inconclusive. Close with the fixed-workflow limits, human approval, and remaining chatbot factual errors.

Submission: upload the recording using the course's accepted method and submit its accessible link plus https://github.com/Jongar03/bsad6153-garciavega/pull/13. No recording or course submission has yet been confirmed.

## AI review log

- **Direct:** Jonathan requested completing M6 quickly. The assistant recorded the fixed-workflow design and implementation plan before coding.
- **Read:** Jonathan reviewed the provider-fix excerpt and explanation in chat: raising MAX_TOKENS from 1000 to 4096 (including reasoning tokens), removing unsupported response_format, and preserving free-only/no-paid-fallback constraints. This is a focused excerpt review, not a claim that he read the full implementation. Jonathan also reviewed the column-level INSERT/UPDATE grants shown in chat: agent_writer creates proposal content/evidence, while app_reader updates status, reviewed_at and reviewer_note. Jonathan reviewed the fixed-workflow summary in chat: freshness, statistics, ranking, one constrained model call, evidence validation and pending-proposal storage. This completes the focused design review; it does not claim a line-by-line review of all code.
- **Verify:** Jonathan completed all 15 golden grades and reasons (evals/results/m6_golden.csv), reviewed R01-R09, and supplied R10/R11 (docs/red_team.md). Six saved agent evaluations passed; no completed runs were repeated. Proposal 5 acceptance and Proposal 4 rejection were verified against the database snapshot; Proposal 5's initially blank note was added directly with Jonathan's explicit authorization. Evidence is in docs/evidence/m6_review_*.json. R10/R11 live attempts hit HTTP 429 and remain inconclusive. The refreshed report gives 80.0% partial-credit and 60.0% strict golden accuracy.
- **Decide:** Jonathan chose to keep the provider fix: "I would keep it because it fixes the error and lets the agent finish, but the larger token allowance could make it slower and use more resources." Jonathan also chose to keep the permission separation: "I would keep it because the agent should only create proposals, while a person should review and approve them without changing the original content." Jonathan chose to keep the fixed workflow for the assignment: "I would keep it because it limits actions and resource use, but it only handles the shortlist task and still needs human review." Known chatbot factual errors and inconclusive rate-limited R10/R11 attempts were disclosed before this decision.

## Deployment configuration

Apply `db/schema.sql` then `db/agent_roles.sql` as database owner. The same role statements are included in `db/roles.sql` for a complete fresh setup. Set agent_writer's password privately in Supabase's SQL editor, then configure `AGENT_DATABASE_URL` locally and in Render. Existing `APP_DATABASE_URL`, `APP_PASSWORD` and `OPENROUTER_API_KEY` remain necessary. The agent must connect as agent_writer, never postgres. No paid model or fallback is allowed.

Local launch from this checkout: `..\..\.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py --server.port 8502 --server.headless true --browser.gatherUsageStats false`.
