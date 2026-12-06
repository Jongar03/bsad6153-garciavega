# BSAD 6153 Project: Football 2026/27

## Milestone 5 chatbot

Signed-out visitors retain the data views. The Assistant requires `APP_PASSWORD`.
Set `OPENROUTER_API_KEY` and `APP_PASSWORD` in local `.env` and privately in Render's
environment settings. Never commit their values. Use an OpenRouter project key
with a **$0 credit limit**, no purchased credits and no payment card. The default
model is `nvidia/nemotron-3.5-lightning:free`; optional `OPENROUTER_MODEL` must name
a `:free` model. Free providers may log public inputs; do not enter personal data.

Run the app with `python -m streamlit run app/streamlit_app.py`. Chat uses five
fixed-query tools as `app_reader`, automatic per-league freshness checks, bounded
output and session length, a code-generated source footer, and expandable traces.
It does not place bets or modify data. Evaluations show inaccuracies in generated
source claims and explanations; inspect the trace and do not rely on it for decisions.

`python evals/run_evals.py` calls the same chatbot and saves references and traces.
The completed graded file is `evals/results/m5.csv`; **do not overwrite it**.
For a new experiment use `--output evals/results/m5_new.csv`; this consumes free
request quota. The runner leaves new grades blank for human judgment.

- [Chatbot rules and five manual tests](docs/chatbot_rules.md)
- [Evaluation report and limitations](docs/eval_m5.md)
- [AI review log](docs/milestone5_ai_review.md)
- [Readable question reviews](evals/review/Q01.md)

Validation: `python -m unittest app.test_chatbot app.test_current_season
evals.test_check_reference ingest.test_sync ingest.test_football_fetch
ingest.test_football_data` (one command); `python evals/check_reference.py --validate-only`.

## Milestone 4 website

Public website: https://bsad6153-garciavega.onrender.com/

The milestone-4 PR adds a banner based on completed, successful, non-dry-run
sync_runs records and passes the league selector to SQL as a bound parameter.
The Milestone 5 branch includes these existing production dashboard improvements.
The banner warns after the 12-hour refresh target; FRESHNESS_HOURS=24 is the
separate incident threshold. Current-season checkpoints guard against a recent
historical-provider run masking stale data.

Reads use st.cache_data with a **600-second TTL**, keyed by league selection.
Ten minutes is shorter than the 12-hour sync interval: a longer TTL could hide
new results, while a very short TTL would send unnecessary requests to Supabase.
Numbers can lag the database by up to this cache period, in addition to provider
and polling delays. Render Free may take about a minute to wake after inactivity.
The website uses only APP_DATABASE_URL with app_reader and read-only transactions.

Local run: `.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py`.
Verification: `docs/app_verification.md`; student-review draft: `docs/code_tour.md`.

## Default website and assignment data

The website and `db/queries.sql` / `evals/golden_questions.csv` now use only
football-data.org matches from **2026/27**, across all five leagues. The shared
SQL scope is in `football_queries.py`; season 2026 is the season starting year.
The website provides results, upcoming fixtures, league filters and last-five-game
form. Freshness uses each current league's checkpoint, not historical sync runs.
Finished-match metrics exclude missing scores and show sample sizes.

Earlier work is preserved in `db/queries_historical.sql` and
`evals/golden_questions_historical.csv`. Old evaluation results are historical
evidence; use `evals/results/current_2026_27_baseline.json` for the new questions.
See `docs/current_season_defaults.md` for scope and validation.

## Current sync: five leagues from football-data.org

The workflow `.github/workflows/sync.yml` runs every 12 hours at **00:23 and
12:23 UTC** and also supports **Run workflow** (`workflow_dispatch`). The updated
pipeline uses football-data.org for Premier League, La Liga, Bundesliga,
Serie A and Ligue 1. It reconciles the full season each run: five requests,
approximately ten/day without retries, paced at least 6.1 seconds apart.
The default season is the starting year, rolling over in July; use
`--seasons 2026` to pin 2026/27. Free-tier scores are delayed, not live.
Historical API-Football data is retained. See `docs/football_data_sync.md`.
Minute 23 avoids
the top-of-hour rush, though GitHub may still delay or skip a scheduled run.

Store **DATABASE_URL** (the owner Session pooler connection) and
**FOOTBALL_DATA_API_KEY** as GitHub repository Actions secrets. The workflow passes
them only to the sync step through environment variables. No values belong in
YAML or Git. The job has read-only repository access, serializes sync runs, and
fails visibly if tests, dependency installation, or sync fail. Review GitHub
Actions notification preferences to receive failure email; YAML cannot guarantee
delivery. The schedule runs only after this workflow reaches the default branch.

Local commands (from the project folder):

```powershell
.\.venv\Scripts\python.exe ingest/sync.py --trigger manual
.\.venv\Scripts\python.exe scripts/status.py
```

The second command reads history as app_reader. Scheduled/manual triggers are
recorded separately; manual tests never count toward the required three
successful scheduled runs spanning at least 48 hours. At a 12-hour cadence,
three consecutive runs span only 24 hours; wait at least 48 hours from the first
successful scheduled run. Five consecutive successful runs would span 48 hours.

Setup and submission checklist: `docs/milestone3_sync_setup.md`.

References: [GitHub workflow events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows),
[API-Football fixture filters](https://www.api-football.com/documentation_v3).

**Student:** Jonathangarcia
**My decision:** Which team should I bet on before kickoff, based on historical statistics and available bookmaker odds?
**Website:** &lt;your domain, from Week 4&gt;

**Data source:** football-data.org, covering the Premier League, La Liga, Bundesliga, Serie A, and Ligue 1 for 2026/27. The key is stored locally in `.env` and excluded from Git.
**Week 1 status:** Python 3.12 virtual environment created, requirements installed, and `scripts/check_setup.py` passes. API-Football authentication and the five-league catalogue returned HTTP 200. Season access, match statistics, and odds need separate validation. No database has been created yet.

This repository is one complete AI system, built over eight weeks: a real API, synced on a schedule into a
PostgreSQL database, shown on a public website, with a chatbot and an agent that answer and act from your
own data. You build it with an AI coding agent, and you read and verify everything it writes.

---

## Setting up your computer (Week 1 Setup)

You need a **Windows 10/11 or macOS computer where you can install software**, Git, Python 3.12, and your AI
coding agent (Claude Code, Codex, Antigravity, or Copilot). Let your agent help with the installs, but read
every command before you approve it, and keep auto-approve off.

1. **Clone this repository** into a short folder path that isn't synced by OneDrive or Dropbox, for example
   `C:\dev\bsad6153` on Windows or `~/dev/bsad6153` on macOS.
2. **Create and activate a virtual environment** from the project folder:

   | | Windows (PowerShell) | macOS (Terminal) |
   |---|---|---|
   | Create | `py -3.12 -m venv .venv` | `python3.12 -m venv .venv` |
   | Activate | `.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |

   You'll see `(.venv)` at the start of your prompt when it's active. Activate it every time you open a new terminal.
3. **Install the packages:** `pip install -r requirements.txt`
4. **Create your secrets file:** copy `.env.example` to `.env`, and put a fake value on the `TEST_SECRET=` line.
5. **Check everything:** `python scripts/check_setup.py` should end with `Setup OK`.
6. **Try the website:** `streamlit run app/streamlit_app.py` opens it in your browser. Press Ctrl+C to stop it.

### Working with your AI agent

- **You approve every command.** Read it first, and if you don't understand it, ask the agent what it does.
- **Ask for a plan before code:** "Before writing anything, tell me your plan."
- **Never paste a real key into the chat,** and never ask the agent to print your `.env` file.
- **The agent never gets the owner database password or deploy tokens.** That's how agents delete databases.
- **Record what you directed, read, verified, and decided** in each pull request's AI review log.

---

## Project layout

| Folder | What goes there | When |
|---|---|---|
| `ingest/` | Fetch, load, and sync code | Weeks 1&ndash;3 |
| `db/` | `schema.sql`, `roles.sql`, `queries.sql` | Weeks 2&ndash;6 |
| `docs/` | Data dictionary, logs, reports (see `docs/README.md`) | Every week |
| `evals/` | Golden questions and evaluation runs | Weeks 3&ndash;7 |
| `app/` | Your website (Streamlit) | Weeks 4&ndash;6 |
| `examples/` | A reference tool-using chatbot loop | Week 5 |
| `scripts/` | Setup and database checks | Weeks 0&ndash;2 |
| `data/sample/` | A small sample of raw API data (large downloads go in `data/raw/`, which Git ignores) | Week 1 |

## Secrets: where each one lives

| Secret | On your computer | On Render (website) | In GitHub Actions (sync) |
|---|---|---|---|
| `DATABASE_URL` (owner) | `.env` | **never** | Actions secret |
| `APP_DATABASE_URL` (read-only) | `.env` | environment setting | if your checks need it |
| `AGENT_DATABASE_URL` | `.env` | environment setting | no |
| LLM key, `APP_PASSWORD` | `.env` | environment setting | no |
| Data API key | `.env` | no | Actions secret |

`.env.example` lists the names only. If a secret ever leaks, revoke or rotate it first, then tell the instructor.

---

## Deploying on Render (Week 4)

1. Claim your free domain through the GitHub Student Developer Pack.
2. In Render, choose **New &gt; Blueprint**, pick this repository, and enter each secret when asked.
   (`render.yaml` describes the service.) Or create a **Web Service** by hand with:
   - Build command: `pip install -r requirements.txt`
   - Start command: `streamlit run app/streamlit_app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`
   - Environment variables: `PYTHON_VERSION=3.12.4`, `APP_DATABASE_URL`, and later your LLM key and `APP_PASSWORD`
3. Under **Settings &gt; Custom Domains**, add your domain, then add the DNS records Render shows you at your
   registrar. Ask your agent to explain each record before you add it. HTTPS turns on automatically.
4. Free services sleep when idle and take about a minute to wake. Say so on your site.

---

## Troubleshooting

- **`pip install` fails with "No such file or directory" on Windows:** the folder path is too long. Move the
  project to a short path such as `C:\dev\bsad6153` and recreate `.venv`.
- **PowerShell says running scripts is disabled when you activate:** use Command Prompt instead and run
  `.venv\Scripts\activate.bat`, or ask the instructor. Don't change system security settings without asking.
- **`python` opens the Microsoft Store or isn't found:** use `py -3.12` on Windows or `python3.12` on macOS.
- **The database check can't connect:** use Supabase's Session pooler string, check the password, and check
  that your Supabase project isn't paused.

---

## Historical project proposal (Week 1; current scope is above)

This project will analyze pre-match home, draw, and away outcomes across England's Premier League, Spain's La Liga, Germany's Bundesliga, Italy's Serie A, and France's Ligue 1. The decision is whether a match outcome offers potential value at the available bookmaker odds, including a no-bet option when the evidence is insufficient.

The primary source is API-Football. The account and league-catalogue connection test succeeded. That test does not establish access to current-season fixtures, detailed statistics, injuries, lineups, expected goals, or odds. Each required resource and its league/season coverage must be checked before promising it in the application. The free plan advertises 100 requests per day with limited available seasons, so downloads will need caching and a request budget.

The planned database will relate leagues, seasons, teams, fixtures, available match statistics, and timestamped odds snapshots. It has not been created. Candidate features include home/away performance, opponent strength, goals and shots, rest days, and pre-match lineup or injury information where accessible. Features must use only information available at the chosen prediction time; post-match statistics cannot be used to predict that same match.

An initial model will estimate home/draw/away probabilities and compare them with odds. Evaluation will use chronological training and test windows, probability calibration, and comparisons with simple baselines. Historical odds and their timestamps must be validated before claiming any betting-return backtest. If historical snapshots are unavailable, the project can collect prospective snapshots and evaluate predictions separately. Profits are not guaranteed.

A future AI assistant could explain model outputs with supporting database records and flag missing or stale information. Instructor approval for this new soccer scope has not yet been confirmed. Previous export-specific work is not part of the soccer setup pull request.

### Current API documentation

- [football-data.org competition and match endpoints](https://docs.football-data.org/general/v4/competition.html)
- [Plans and delayed free scores](https://www.football-data.org/pricing)

Authentication uses `X-Auth-Token`. Keep the token in `.env` or GitHub secrets.

## How to run this project

Set `APP_DATABASE_URL` for the read-only website and assignment queries. The
sync separately uses `FOOTBALL_DATA_API_KEY` and `DATABASE_URL`.

```powershell
.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py
.venv\Scripts\python.exe evals/check_reference.py
```

Both default to the new provider's 2026/27 data. The sync already runs twice daily.

## Credits

Current data provided by [football-data.org](https://www.football-data.org/). Historical 2023/24 and 2024/25 records came from API-Football. This project's calculated probabilities and interpretations will be distinguished from provider data.

## Project Proposal

**Data source.** My current source is football-data.org for all five leagues in 2026/27. API-Football supplied the preserved historical dataset; it is excluded from default website and assignment queries.

**Decision and workflow.** The decision I chose is "Which match do I analyze?" across Europe's five major football leagues. Today I make it by checking ESPN and OneFootball separately and comparing statistics by hand. In my first logged entry this took 12 minutes with a confidence of 3 out of 5, and much of the time went to switching between apps to find the same kind of information. My system should bring the statistics I care about into one place, so I can decide faster and with more confidence, based on real statistics rather than recent winning streaks.

**Agent idea (first draft).** By Week 6, an agent could run weekly on its own: fetch the upcoming fixtures for the five leagues, pull each team's recent goals, home and away form, and head-to-head history, and produce a short ranked list of matches worth analyzing, with the numbers behind each ranking. It would only read data and write the list. It would never place bets or spend money, and it would ask before doing anything else.

**Risks.**
- Rate limits: the APIs cap requests, so the agent must wait between calls, back off and retry after a 429 error, and avoid repeating requests.
- Key expiry: keys can expire or be revoked, so the agent should fail with a clear message, and the key stays in .env, never in Git.
- Data volume: five leagues over several seasons is a lot of data, so raw files stay out of Git and the agent fetches only what is new.
- Terms of service: my data dictionary shows that storage and commercial-use terms are partly unclear, so I will use the data only for personal study and re-check the terms before expanding.

### Assistant sign-in setup (Week 5)

Until sign-in is configured, visitors see "Assistant coming in Week 5."
When implementing the assistant, set APP_PASSWORD privately in the local .env
and the Render service environment settings. Never commit the password.
Public football views do not require sign-in. Configuring the password enables
the existing sign-in form; it does not implement the chatbot itself.
