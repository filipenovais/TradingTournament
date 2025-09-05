"""Sidebar navigation for Trading Tournament application."""

import streamlit as st
import pickle


def render_sidebar():
    """Render sidebar navigation"""
    with st.sidebar:
        if st.button("🏆 Home", use_container_width=True):
            st.session_state.page = 'home'
            st.rerun()
        if st.button("👤 Profile", use_container_width=True):
            st.session_state.page = 'profile'
            st.rerun()
        
        st.markdown("---")
        # User info
        st.write(f"Username: **{st.session_state.current_user}**")

        if st.session_state.current_user:
            # Save session_state to pickle
            if st.button("💾 Save Session"):
                if st.session_state.current_user:
                    try:
                        with open("session_state.pkl", "rb") as f:
                            save_state = pickle.load(f)
                            save_state['trades'][st.session_state.current_user] = st.session_state.trades[st.session_state.current_user]
                    except FileNotFoundError:
                        save_state = {'trades': {st.session_state.current_user: st.session_state.trades[st.session_state.current_user]}}
                    
                    with open("session_state.pkl", "wb") as f:
                        pickle.dump(dict(save_state), f)
                    st.success("Session state saved successfully!")
        
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.current_user = None
            st.session_state.page = 'home'
            st.rerun()