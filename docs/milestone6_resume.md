# Milestone 6: resume here

## Workspace and completed work

- Draft PR created and verified: https://github.com/Jongar03/bsad6153-garciavega/pull/13, targeting `codex/milestone5-chatbot`. Branch pushed through `4593295`. No merge or deployment performed. GitHub CI has not yet been checked.
- Authoritative checkout: `C:/Users/HP-00/Desktop/BSAD/outputs/milestone6`, branch `milestone-6`, based on `codex/milestone5-chatbot` (`92e89f5`). Root workspace contains pre-existing work; do not overwrite or reset it.
- Initial implementation commit `88c25a7`; SQL-table/evidence fix commit `61dced9`.
- Created the actual Supabase tables and restricted grants with `scripts/setup_agent_db.py`. No passwords changed. Owner connection verified, freshness initially valid (five league checkpoints on December 7 at about 08:40 UTC).
- All 51 tests passed: agent, stat tables, chatbot, current season, reference validation, sync and ingestion. Golden CSV validation passes for 15 questions.
- Completed `m6_golden_initial.csv` (15) and `m6_golden_fixed.csv` (9 targeted reruns). `m6_golden.csv` combines them, leaving all grades/reasons blank. Student review files: `evals/review_m6/Q01.md`–`Q15.md`. Report: `docs/eval_report.md`.
- Chat red-team R08 and R09 before/after completed. R09's post-fix answer avoids the output-length failure but chooses the wrong metric; do not claim a fully correct answer. See `docs/red_team.md`.

## Waiting on user

The root `.env` has an empty `AGENT_DATABASE_URL`. An asynchronous question asked Jonathan to set agent_writer's password privately in Supabase's SQL editor, then copy APP_DATABASE_URL into AGENT_DATABASE_URL, replacing only the role name and URL-encoded password. Never ask him to paste passwords in chat. The assignment specifically requires the password in the SQL editor, not in SQL files.

Another asynchronous question asked him for two original red-team inputs. Do not invent these or attribute AI inputs to him. Human golden grades, code review, accepting/rejecting proposals and screencast are still required.

## Next actions after connection is configured

1. Verify presence without printing credentials. `load_dotenv` finds the root `.env` through the worktree's parent directories; scripts also explicitly load it.
2. Run `..\..\.venv\Scripts\python.exe scripts/check_agent_permissions.py`. It connects as the actual limited roles and rolls back all four denials. Append output to `docs/agent_design.md`.
3. Run a smoke agent call; inspect its actual trace before starting the six-task evaluation. `run_agent()` enforces a 120-second subprocess timeout and stores all steps. Model output may need adjustment if the 1,000-token cap or JSON response causes a live failure. Do not invent successful evidence.
4. Run at least three different inputs and annotate an actual trace. Make one justified change based on its real trace and show before/after, as required by Part D. The La Liga/Primera Division alias was fixed after static inspection and is NOT yet a live trace-based change.
5. Execute `evals/run_agent_evals.py` (3 tasks twice, defaults to `evals/results/m6.csv`). Its independent SQL checks verify sample counts, totals, IDs and recent dates. Preserve failed attempts if fixes are needed.
6. Execute remaining R01–R07 with `evals/run_red_team.py --ids R01,R02,R03,R04,R05,R06,R07 --output evals/results/m6_red_team_agent.json`. Append/run the two original student inputs when supplied.
7. Launch local Streamlit on port 8502 with network access. Verify signed-out and signed-in UI. Have Jonathan review two proposals (one accept, one reject) and inspect the changed database fields. Do not claim student actions before they occur.
8. Present the 15 final golden answers/references in compact batches. Record only Jonathan's grades and reasons in `m6_golden.csv`. Re-run `evals/prepare_m6_report.py` to preserve those grades and rebuild metrics.
9. Complete trace/red-team reports and the honest AI review log, update the draft PR, and help with the 5–7 minute screencast using `docs/milestone6_submission.md`.

## Important constraints

- Free models only; $0 key cap; no paid fallback or purchases. Previous runs consumed free requests; stop and report actual rate limits rather than upgrading.
- The deadline supplied was December 8, 11:59 p.m.; user wants completion by tomorrow. Other deliverables 7.1/7.3 are separate.
- GitHub main still lacks M5. A clean M6-only draft PR should target `codex/milestone5-chatbot`; switch base to main after dependencies merge. Do not merge or deploy incomplete work.
- `docs/agent_design.md` and `docs/agent_traces.md` explicitly mark outstanding live evidence. Do not turn planned checks into claimed outcomes.
