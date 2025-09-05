import streamlit as st
from config import CUSTOM_CSS, MAX_SHARED_TRADES
from login_page import render_login_page
from home_page import render_home
from profile_page import render_profile
from sidebar import render_sidebar
from dummy_data import get_dummy_users, get_dummy_trades
from utils import get_shared_trades
import datetime 


# Page config - MUST be first Streamlit command
st.set_page_config(
    page_title="Trading Tournament",
    page_icon="🏆",
    layout="centered",  # Mobile-friendly centered layout
    initial_sidebar_state="expanded"
)

# Custom CSS for mobile responsiveness
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

def init_session_state():
    """Initialize all session state variables"""
    if 'users' not in st.session_state:
        st.session_state.users = get_dummy_users()    
    if 'trades' not in st.session_state:
        st.session_state.trades = get_dummy_trades()
    if 'shared_trades' not in st.session_state:
        st.session_state.shared_trades = get_shared_trades(MAX_SHARED_TRADES)
    if 'current_user' not in st.session_state:
        st.session_state.current_user = "maxtrader"  # use None after debugging
    if 'tournament_start' not in st.session_state:
        st.session_state.tournament_start = datetime.date(2025, 9, 1)    
    if 'page' not in st.session_state:
        st.session_state.page = 'home'

def main():
    """Main application logic"""
    init_session_state()
    
    # Check if user is logged in
    if st.session_state.current_user is None:
        render_login_page()
    else:
        # Sidebar navigation
        render_sidebar()
        
        # Render selected page
        if st.session_state.page == 'home':
            render_home()
        elif st.session_state.page == 'profile':
            render_profile()

if __name__ == "__main__":
    main()