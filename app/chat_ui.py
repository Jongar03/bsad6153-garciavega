"""Signed-in chat UI; called only after the existing password gate."""
import streamlit as st
from app.chatbot import ask, MAX_MESSAGES, MAX_QUESTION_LENGTH


def show_chat():
    history = st.session_state.setdefault('chat_history', [])
    st.caption('Ask about stored 2026/27 football results. Each question stands alone. '
               '10 questions per session. Do not enter personal information.')
    st.caption('Free-model providers may log questions and results to improve their services. '
               'Use public football information only.')
    for item in history:
        with st.chat_message('user'):
            st.write(item['question'])
        with st.chat_message('assistant'):
            st.write(item['answer'])
            with st.expander('Trace: sources, tokens, cost and timing'):
                st.json(item)
    if len(history)*2 >= MAX_MESSAGES:
        st.info('This session has reached its 20-message limit.')
        return
    question = st.chat_input('Ask a football data question', max_chars=MAX_QUESTION_LENGTH)
    if question:
        with st.spinner('Checking the stored data…'):
            item = ask(question, message_count=len(history)*2)
        history.append(item)
        st.rerun()
