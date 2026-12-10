"""Human review controls, displayed only behind the existing sign-in gate."""
import os
import time
import streamlit as st
from app.agent import LEAGUE_NAMES, run_agent
from app.agent_store import list_proposals, review_proposal


def show_agent():
    st.subheader('Weekly football review shortlist')
    st.caption('Review up to three teams using their last five completed games. '
               'Proposals need your approval. This does not predict results or recommend bets.')
    if not os.environ.get('AGENT_DATABASE_URL'):
        st.info('The agent database connection has not been configured yet.')
        return
    league = st.selectbox('League for the shortlist', LEAGUE_NAMES)
    team = st.text_input('Exact team name (optional)', max_chars=80,
                         help='Use the full team name shown in the dashboard. Leave blank for a ranked shortlist.')
    if st.button('Run agent', type='primary'):
        if time.time()-st.session_state.get('last_agent_at', 0) < 30:
            st.warning('Please wait 30 seconds between runs.')
        elif st.session_state.get('agent_run_count', 0) >= 10:
            st.warning('This session has reached its ten-run limit.')
        else:
            st.session_state['last_agent_at'] = time.time()
            st.session_state['agent_run_count'] = st.session_state.get('agent_run_count', 0)+1
            try:
                with st.status('Checking freshness, selecting teams, and preparing your proposal…', expanded=True) as status:
                    st.write('One model call at most; the run stops within two minutes.')
                    result = run_agent(league, team)
                    st.session_state['last_agent_result'] = result
                    for step in result['steps']:
                        st.write(f"{step['step']}. {step['decision']}")
                    status.update(label=result['message'], state='complete' if result['status']=='completed' else 'error')
            except Exception:
                st.error('The agent database is unavailable or its role is not configured.')
    if st.session_state.get('last_agent_result'):
        with st.expander('Last run: full trace and outcome'):
            st.json(st.session_state['last_agent_result'])
    try:
        proposals = list_proposals()
    except Exception:
        st.warning('Could not load proposals. Check the database tables and app_reader permissions.')
        return
    for proposal in proposals:
        pid = proposal['proposal_id']
        with st.expander(f"Proposal {pid} — {proposal['status']}", expanded=proposal['status']=='pending'):
            st.text(proposal['content'])
            st.json(proposal['evidence'], expanded=False)
            with st.expander('Run trace'):
                st.json(proposal['steps'])
            if proposal['status'] == 'pending':
                with st.form(f'review_{pid}'):
                    note = st.text_area('Review note', max_chars=1000)
                    accept = st.form_submit_button('Accept')
                    reject = st.form_submit_button('Reject')
                    if accept or reject:
                        try:
                            changed = review_proposal(pid, 'accepted' if accept else 'rejected', note)
                            if changed:
                                st.rerun()
                            st.warning('This proposal was already reviewed. Refresh to see its status.')
                        except Exception:
                            st.error('The review could not be saved.')
            else:
                st.write('Reviewed:', proposal['reviewed_at'], 'Note:', proposal['reviewer_note'] or '(none)')
