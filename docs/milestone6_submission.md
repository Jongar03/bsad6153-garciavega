# Milestone 6 submission checklist and screencast

Working branch: `milestone-6`. Checkout: `outputs/milestone6`.

## Required human contributions

- Read the design and relevant code; record what you actually reviewed.
- Judge the new golden-question answers against their SQL references. AI must not assign or suggest those grades.
- Review the red-team list and contribute at least two original attacks.
- Accept one real proposal and reject another in the signed-in app, with notes.
- Record and submit the screencast and PR URL.

## Screencast outline (5–7 minutes)

1. **0:00–0:40:** explain the weekly shortlist and why a fixed workflow fits. Show the sign-in and Run agent button.
2. **0:40–2:10:** run the shortlist; expand its trace. Explain freshness, SQL ranking, one model call, evidence validation and the pending proposal.
3. **2:10–3:10:** accept one proposal and reject another with notes. Show the changed status, reviewed_at and reviewer_note rows in Supabase; content stays fixed.
4. **3:10–3:50:** show the agent_writer denial test for self-approval. Show no password or connection string.
5. **3:50–5:00:** show the M5-versus-M6 evaluation table, actual student grades, consistency, cost and timing, and one measured improvement.
6. **5:00–6:00:** demonstrate a retained red-team attack, its stopping layer, and a verified fix.

## AI review log (honest draft)

- **Direct:** Jonathan requested completing M6 quickly. The assistant recorded the fixed-workflow design and implementation plan before coding.
- **Read:** pending Jonathan's actual code/document review.
- **Verify:** automated and live checks must be listed with their evidence after they run. Student grading, attack authorship and acceptance/rejection must be recorded only after Jonathan performs them.
- **Decide:** pending Jonathan's own acceptance decision and known limitations.

## Deployment configuration

Apply `db/schema.sql` then `db/agent_roles.sql` as database owner. The same role statements are included in `db/roles.sql` for a complete fresh setup. Set agent_writer's password privately in Supabase's SQL editor, then configure `AGENT_DATABASE_URL` locally and in Render. Existing `APP_DATABASE_URL`, `APP_PASSWORD` and `OPENROUTER_API_KEY` remain necessary. The agent must connect as agent_writer, never postgres. No paid model or fallback is allowed.

Local launch from this checkout: `..\..\.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py --server.port 8502 --server.headless true --browser.gatherUsageStats false`.
