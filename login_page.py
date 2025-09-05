"""Login and registration page for Trading Tournament application."""

import streamlit as st
from datetime import datetime
from dummy_data import hash_password


def authenticate_user(username: str, password: str) -> bool:
    """Authenticate user credentials"""
    if username in st.session_state.users:
        return st.session_state.users[username]['password'] == hash_password(password)
    return False


def register_user(username: str, password: str) -> bool:
    """Register new user"""
    if username not in st.session_state.users:
        st.session_state.users[username] = {
            'password': hash_password(password),
            'profit': 0.0,
            'invested_capital': 0.0,
            'last_update': datetime.now(),
            'binance_api_key': '',
            'binance_api_secret': ''
        }
        st.session_state.trades[username] = []
        return True
    return False


def render_login_page():
    """Render login/registration page"""
    st.title("🏆 Trading Tournament")
    
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        st.subheader("Login to Your Account")
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)
            
            if submitted:
                if authenticate_user(username, password):
                    st.session_state.current_user = username
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid credentials")
    
    with tab2:
        st.subheader("Create New Account")
        with st.form("register_form"):
            new_username = st.text_input("Choose Username")
            new_password = st.text_input("Choose Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            submitted = st.form_submit_button("Register", use_container_width=True)
            
            if submitted:
                if new_password != confirm_password:
                    st.error("Passwords don't match")
                elif len(new_username) < 3:
                    st.error("Username must be at least 3 characters")
                elif register_user(new_username, new_password):
                    st.success("Registration successful! Please login.")
                else:
                    st.error("Username already exists")