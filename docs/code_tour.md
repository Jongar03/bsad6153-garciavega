# Milestone 4 code tour

AI-authored draft for Jonathan's independent review, 29 November 2026.
Line numbers refer to the milestone-4 branch. Check the linked code yourself,
then replace each Pending verdict with a check or cross and your explanation.
No student verdicts or deliberate errors have been fabricated.

|File and purpose|Claim to verify|Student verdict|
|-|-|-|
|app/streamlit\_app.py: UI and cached reads|Line 29 loads local environment values; line 44 checks for APP\_DATABASE\_URL. It does not open the connection here.|Checked|
|app/streamlit\_app.py|Lines 37–40 cache fetch\_dashboard by league selection for 600 seconds. Lines 48–51 map the league choice and pass it to that loader.|Checked|
|app/streamlit\_app.py|Lines 52–54 handle database/selection errors with a plain message; they do not display the exception text.|Checked|
|app/streamlit\_app.py|Line 114 reads APP\_PASSWORD for the existing future assistant sign-in section. The public data views do not require that password.|Checked|
|app/dashboard\_data.py: SQL reads and freshness decisions|Line 21 reads APP\_DATABASE\_URL and opens the only production database connection in app/. Lines 22–25 set a read-only transaction and verify app\_reader.|Checked|
|app/dashboard\_data.py|Lines 10–12 compose trusted SQL constants with placeholders, not user values. Line 28 builds the bound values. Line 35 executes coverage, fixtures, form and checkpoint queries; only fixtures and form receive league/season values.|Checked|
|app/dashboard\_data.py|Lines 13–14 define the sync\_runs query; line 37 executes it. It excludes failed, unfinished and dry-run records.|Checked|
|app/dashboard\_data.py|Line 41 starts freshness evaluation. Missing coverage/checkpoints or overdue current-season checkpoints prevent an unrelated recent run from giving a green banner. This function opens no connection.|Checked|
|app/test\_current\_season.py: offline regression tests|Line 23 is a fake database execute method. Connection calls are patched in the app tests, for example lines 66–67 and 85–86; fake errors verify safe UI handling. These tests do not establish real database permissions.|Checked|

Shared query definitions remain in football\_queries.py at the repository root.
The app data layer adapts their fixed scope to bound parameters; assignment SQL
and the historical evidence are unchanged by these two fixes.

## Real findings to distinguish from code-tour errors

The earlier prototype filtered a DataFrame after loading, so it did not satisfy
the parameterized-interaction requirement. Its banner used sync\_state rather
than the required sync\_runs table. Those are real implementation gaps corrected
in this PR. They are not invented incorrect statements in this tour.

If you find an incorrect claim here, retain the original claim, mark it with a
cross, and record the correction and actual lines. If you find none, ask the
professor how to demonstrate the requested cross honestly in your screencast.



## Team filter added after the initial review

Student verdict: Checked. In app/streamlit\_app.py, lines 69–79 add Team and
Opponent selectors to the results/fixtures table. Both home/away orders match.
Changing league resets the team selection for that league; the season metrics
and form table retain their league scope. The team filters operate on the
already-loaded fixtures; the existing league filter remains parameterized SQL.
The APP\_PASSWORD reference moved from line 102 to line 114; its behavior is unchanged.

## Peer-review correction — 30 November 2026

Student verdict: Checked. app/streamlit\_app.py lines 100–102 limit the
missing-score notice to the selected league. Global coverage remains unchanged
for the freshness banner. APP\_PASSWORD now appears at line 114.
