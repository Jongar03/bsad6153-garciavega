# Default dataset for new assignments and the website

The default is football-data.org, 2026/27, all five leagues. Season is stored as
2026, not calendar-year filtering. Queries explicitly select negative provider
match IDs and league IDs -2021, -2014, -2002, -2019 and -2015. Historical positive
API-Football records stay in the database but are not used by default.

`football_queries.py` holds the common SQL. `db/queries.sql` and
`evals/golden_questions.csv` contain standalone SQL for assignments; tests verify
they match the shared definitions. Update these together when changing scope.
The presentation scope is intentionally pinned to 2026/27 for this assignment,
even though the ingestion pipeline can roll forward to a new season in July.

The website defaults to all five leagues and finished results. Users can select
a league, upcoming fixtures, or the full season. The form table uses up to five
finished matches with both scores, ranks by points per match, and displays sample
sizes and dates. It is descriptive, without opponent-strength adjustment or a
prediction. Missing scores stay unknown; postponed/live fixtures do not count as
completed form. Future kickoff times can be provisional. Reads use app_reader
and read-only transactions; the website makes no provider API calls.

Freshness uses sync_state for these five league/season pairs. Missing coverage or
checkpoints and stale refreshes display warnings. A successful historical sync
cannot make the current-season dashboard appear fresh.

Prior assignment SQL and golden questions are retained in queries_historical.sql
and golden_questions_historical.csv. Prior result JSON files remain unchanged.
The new baseline is evals/results/current_2026_27_baseline.json: 12 SQL queries
passed against the live read-only database; the three decline cases record
expectations, not chatbot testing. Verified coverage is 1,752 fixtures and 96 teams.
Arsenal/Liverpool meetings include a completed result and an upcoming fixture.
