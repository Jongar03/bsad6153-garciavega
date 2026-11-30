"""Your public website. Run it locally from the project folder:

    streamlit run app/streamlit_app.py

This starter works before anything is configured, so you can test it during Week 1 Setup.
You'll extend it with your AI agent: data views in Week 4, the chatbot in Week 5,
and the agent in Week 6. Read every change before you accept it.

Two rules this file follows, and yours must keep following:
  * It connects ONLY as the read-only role (APP_DATABASE_URL), never as the owner.
  * Anything that spends money (the chatbot) or acts (the agent) sits behind the sign-in.
"""

import hmac
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import football_queries as queries
from app.dashboard_data import fetch_dashboard, freshness_message
from datetime import datetime, timezone

import psycopg
import streamlit as st
from dotenv import load_dotenv

# Locally, secrets come from .env. On Render they come from the service's environment settings.
load_dotenv()

# Incident threshold; the separate 12-hour polling target triggers an earlier warning.
FRESHNESS_HOURS = float(os.environ.get("FRESHNESS_HOURS", "24"))

st.set_page_config(page_title="Football 2026/27", page_icon=":soccer:", layout="wide")


@st.cache_data(ttl=600)
def load_dashboard(league_id=None):
    # The selection is a cache key and a bound SQL parameter in the data layer.
    return fetch_dashboard(league_id)


def show_data():
    if not os.environ.get("APP_DATABASE_URL"):
        st.info("The data connection is not configured yet.")
        return
    banner = st.empty()
    choice = st.selectbox("League", ["All five leagues", *queries.LEAGUES.values()])
    selected = next((k for k, v in queries.LEAGUES.items() if v == choice), None)
    try:
        data = load_dashboard(selected)
    except (psycopg.Error, ValueError):
        banner.warning("The data is unavailable right now. Please try again shortly.")
        return
    level, message = freshness_message(data, FRESHNESS_HOURS)
    getattr(banner, level)(message)
    coverage = data["coverage"]
    if coverage.empty:
        st.info("No 2026/27 matches have been loaded yet.")
        return
    fixtures = data["fixtures"]
    form = data["form"]
    left, right = st.columns(2)
    left.metric("Season matches", len(fixtures))
    right.metric("Finished matches", int((fixtures.status == 'FT').sum()))
    st.subheader("Results and fixtures")
    view = st.radio("Match view", ["Results", "Upcoming fixtures", "All season matches"], horizontal=True)
    shown = fixtures.copy()
    teams = sorted(set(fixtures.home_team.dropna()) | set(fixtures.away_team.dropna()))
    team = st.selectbox("Team", ["All teams", *teams], key=f"team_{selected}")
    if team != "All teams":
        shown = shown[(shown.home_team == team) | (shown.away_team == team)]
        opponents = sorted((set(shown.home_team) | set(shown.away_team)) - {team})
        opponent = st.selectbox("Opponent", ["All opponents", *opponents], key=f"opponent_{selected}_{team}")
        if opponent != "All opponents":
            shown = shown[(shown.home_team == opponent) | (shown.away_team == opponent)]
    st.caption("Team and opponent filter this match table only, in either home/away order. "
               "Choose All season matches to include both results and scheduled meetings. "
               "Season totals and form below remain for the selected league.")
    if view == "Results":
        shown = shown[shown.status == 'FT'].sort_values('kickoff_utc', ascending=False)
    elif view == "Upcoming fixtures":
        shown = shown[shown.status.isin(['NS', 'TBD']) & (shown.kickoff_utc >= datetime.now(timezone.utc))]
    if shown.empty:
        st.info("No matches match this selection.")
    else:
        shown = shown.drop(columns=['league_id']).rename(columns={'kickoff_utc': 'Kickoff (UTC)',
            'league': 'League', 'home_team': 'Home', 'away_team': 'Away', 'status': 'Status',
            'home_goals': 'Home goals', 'away_goals': 'Away goals'})
        shown['Status'] = shown['Status'].replace({'FT': 'Finished', 'NS': 'Scheduled', 'TBD': 'Time to be confirmed'})
        st.dataframe(shown, hide_index=True, width='stretch')
    st.caption("Unknown scores are blank. Some future kickoff times are provisional.")
    st.subheader("Form over the last five completed matches")
    st.caption("Ranked by points per match (win 3, draw 1, loss 0). Only games with both final scores count. "
               "Teams may have fewer than five games and different date windows; this is descriptive form, not a prediction.")
    if form.empty:
        st.info("No completed matches with known scores are available for this selection.")
    else:
        st.dataframe(form.drop(columns=['team_id']), hide_index=True, width='stretch')
    notice_coverage = coverage if selected is None else coverage[coverage.league_id == selected]
    if int(notice_coverage.missing_final_scores.sum()):
        st.warning("Some finished matches have missing scores and are excluded from form calculations.")


def signed_in():
    """Simple password sign-in for the parts of the site that spend money or take actions.

    The password lives in the APP_PASSWORD environment variable, never in code. Share it
    with the instructors privately. An alternative is Streamlit's built-in st.login(),
    which signs people in with an identity provider such as Google; it needs extra setup.
    """
    if st.session_state.get("signed_in"):
        return True
    expected = os.environ.get("APP_PASSWORD", "")
    if not expected:
        st.info("Sign-in isn't set up yet. Add APP_PASSWORD to your environment (Week 5).")
        return False
    with st.form("sign_in"):
        attempt = st.text_input("Password", type="password")
        if st.form_submit_button("Sign in"):
            # compare_digest avoids leaking information through timing differences.
            if hmac.compare_digest(attempt.encode(), expected.encode()):
                st.session_state["signed_in"] = True
                st.rerun()
            else:
                st.error("That password is incorrect.")
    return False


st.title("European football Â· 2026/27")
st.caption("Compare results, upcoming fixtures and recent form across Europeâ€™s five major leagues.")
st.caption("Data provided by [football-data.org](https://www.football-data.org). Scores may be delayed.")

show_data()

st.header("Assistant")
if signed_in():
    st.write("Your Week 5 chatbot goes here, and your Week 6 agent after it.")
    if st.button("Sign out"):
        st.session_state["signed_in"] = False
        st.rerun()

with st.expander("About this site"):
    st.write(
        "A student project for BSAD 6153 AI Implementations at Newman University. "
        "Default coverage: football-data.org, 2026/27, all five leagues. Historical records are excluded. "
        "On Render's free tier the site sleeps when idle, "
        "so the first visit can take about a minute."
    )
