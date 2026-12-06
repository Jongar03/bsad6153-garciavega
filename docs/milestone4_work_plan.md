# Milestone 4 work plan

Planning dates: Sunday 29 November and Monday 30 November 2026.
The supplied instructions require the student's PR open by Sunday 29 November
and the peer review posted by Tuesday 1 December. Finishing on Monday depends
on account setup and partner availability.

## Existing work and gaps

The new provider, five-league 2026/27 database, automatic sync, results/fixtures
view and last-five-game form view exist. App tests and reference SQL passed in
the earlier work. These do not establish completion of the new assignment.

Two concrete rubric gaps were identified before further coding:

- The existing banner reads sync_state rather than the required sync_runs and
  does not display elapsed age. Correct this while retaining scope checks.
- The league selector filters a downloaded DataFrame. Although safe from SQL
  injection, it does not meet the requirement to change a parameterized query.

The current 24-hour warning is an incident threshold; the documented polling
target is 12 hours. Make this distinction visible and warn when the target is
missed rather than silently describing 24 hours as the guarantee.

## Today

1. Student reviews docs/app_spec.md and the plan below before app edits.
2. Prepare branch milestone-4 from main in an isolated checkout; open its PR
   today so DJ Michaud can review it. Keep it open for his feedback.
3. Within app/, add parameterized SQL filtering, a sync_runs freshness banner,
   and home/away comparisons. Preserve read-only access and friendly failures.
   Test the filters, age/missing-data cases and safe failure behavior.
4. Deploy to Render, configure only the read-only database credential, and
   confirm the live site. Apply for Student Developer Pack immediately if needed;
   retain real pending-application evidence when approval is not yet available.
5. Prepare code tour and three-number verification SQL. The student must inspect
   the tour, run the checks directly in Supabase, and record actual evidence.

## Tomorrow

1. Connect the domain after explaining the registrar's actual DNS records;
   verify HTTPS, or use the allowed Render URL plus pending-application evidence.
2. Student completes two real timed uses and records their own observations
   without AI-generated usage entries. Implement one change based on those uses.
3. Review DJ's PR; the student judges AI feedback and posts at least three
   substantive comments, including one confirmed AI finding and one independently
   found issue. Respond to DJ's review on this project's open PR.
4. Student asks five exact CSV questions in a fresh, unconnected chat and keeps
   verbatim answers. Suggested set: Q01, Q03, Q07, Q10, Q14. Q07 tests refusal;
   Q14 changes with syncs. Collect contemporaneous reference SQL and record
   verdicts, tool/date and whether web search occurred.
5. Record the required 4–6 minute screencast, check links, and submit the PR URL,
   live URL, peer-review URL and video URL.

## App implementation plan to review

Keep the established Streamlit and Render setup. Put app query logic inside
app/, enforce app_reader, bind league/season parameters, and key the ten-minute
cache by selection. Query sync_runs for the banner and retain current-season
checkpoints as a separate scope check. Present goals/form and home/away rates
with sample sizes. Add tests for filtered SQL, future/unknown scores, stale or
missing sync history, empty results and database errors. Then produce an exact
line-number code tour from the final code and verification instructions.

## Evidence that must come from the student or partner

The assistant can implement, test, draft and help inspect evidence. It cannot
invent real use sessions, personal code-review verdicts, a peer's feedback,
fresh-chat model answers, screenshots of account approval, or a screencast.
If no genuine incorrect code-tour claim is found, do not fabricate a cross;
ask the instructor how to demonstrate that part honestly. Prior prototype
rubric gaps are real findings but are not automatically code-tour errors.

No complete rework of Milestone 3 is required to begin these tasks.
