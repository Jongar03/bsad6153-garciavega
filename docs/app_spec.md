# Milestone 4 app specification

Jonathan Garcia Vega · Draft for student review · 29 November 2026

This specification guides the next changes to the existing Streamlit prototype.
The prototype predates receipt of the complete Milestone 4 instructions; this
document is not evidence that a specification existed before that earlier code.

## Audience and questions

The site helps me decide which football match deserves closer analysis. Public
visitors should understand the source, season, sample sizes, freshness and limits
of the comparisons. Default coverage is football-data.org, 2026/27, all five
major European leagues; historical API-Football records are excluded.

The site must answer three questions grounded in my baseline log, db/queries.sql
and golden questions Q03, Q04, Q06 and Q15:

1. What are the completed results and upcoming fixtures in the selected league?
2. How do teams compare over their last five completed matches, including goals,
   points per match, matches counted and date windows?
3. How do home and away win rates compare, with denominators visible?

## Connection and safety

The app connects only as app_reader through APP_DATABASE_URL, using read-only
transactions. It never falls back to DATABASE_URL, writes data, or calls an API
to change source records. League/season filter values are bound SQL parameters,
not interpolated strings. No secrets, raw error traces, referee details, player
personal records or other private fields are displayed. Public fields are limited
to permitted basic competition/team names, fixtures and results, with required
football-data.org attribution. Confirm provider display terms before public release.

## Behavior and completion criteria

- A top banner reads the latest completed successful non-dry-run sync from
  sync_runs, shows its UTC finish time and age, and warns when overdue. Expected
  polling is 12 hours; label that target and the existing 24-hour incident threshold
  separately. Retain current-season checkpoint/coverage checks so a historical
  refresh cannot conceal missing current-season data.
- At least two useful views show results/fixtures and recent form; home/away
  comparisons provide the third question. A league selector changes the SQL
  request using parameters. Finished-only statistics exclude unknown scores;
  future fixtures are not treated as completed results.
- Empty selections, missing configuration and database failures have plain
  messages. Cache reads with st.cache_data for 600 seconds, shorter than the
  12-hour sync interval; explain freshness versus database load in README.
- Deploy from main to Render Free, with APP_DATABASE_URL only for database
  access. Show a student-project About section, source, refresh frequency,
  delayed-score notice and possible cold start. Add the public URL and local
  commands to README. Use a student domain or the permitted pending-Pack fallback.
- Verify three displayed numbers with direct Supabase SQL and demonstrate a
  denied write with the deployed read-only credentials. Document code locations,
  the student's code-tour verdicts, peer review, two genuine timed uses and one
  resulting improvement. Preserve an ungrounded five-question baseline and
  submit the required 4–6 minute screencast.

Implementation changes stay inside app/. Required documentation, evaluation
evidence and README updates are separate deliverables. The student reviews this
specification and the implementation plan before further app code is changed.
