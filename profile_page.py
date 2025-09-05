"""Profile page for Trading Tournament application."""

import streamlit as st
from utils import get_leaderboard, update_user_profit, render_trade_display
from utils import get_shared_trades
from config import MAX_SHARED_TRADES


def render_profile():
    """Render user profile page"""
    username = st.session_state.current_user
    user_data = st.session_state.users[username]
    
    st.title(f"👤 {username}")
    
    # Profile stats
    col1, col2 = st.columns(2)
    with col1:
        leaderboard = get_leaderboard()
        rank = leaderboard[leaderboard['Trader'] == username]['Rank'].values[0]
        st.metric("Rank", f"#{rank}")
    with col2:
        invested_capital = user_data.get('invested_capital', 0.0)
        roi_pct = (user_data['profit'] / invested_capital) * 100 if invested_capital > 0 else 0
        st.metric("ROI %", f"{roi_pct:+.2f}%")
    
    st.markdown("---")
    
    # Invested Capital Configuration
    with st.expander("🔄 Update"):
        col1, col2 = st.columns([2, 1])
        with col1:
            new_capital = st.number_input(
                "",
                min_value=0.0,
                value=user_data.get('invested_capital', 0.0),
                step=1.0
            )
        with col2:
            st.write("")  # Add some vertical space
            if st.button("💰 Update Invested Capital", use_container_width=True):
                st.session_state.users[username]['invested_capital'] = new_capital
                st.success(f"Invested capital updated to ${new_capital:,.2f}")
                st.rerun()
        
        # Manual Profit Update
        col1, col2 = st.columns([2, 1])
        with col1:
            st.info(f"Last updated: {user_data['last_update'].strftime('%Y-%m-%d %H:%M:%S')}")
        with col2:
            if st.button("🏅 Update Leaderboard", use_container_width=True):
                new_profit = update_user_profit(username)
                invested_capital = user_data.get('invested_capital', 0.0)
                new_roi = (new_profit / invested_capital) * 100 if invested_capital > 0 else 0
                st.success(f"ROI updated to {new_roi:+.2f}%")
                st.rerun()
    
    # Binance API Configuration
    with st.expander("⚙️ Binance API Settings", expanded=False):
        st.info("Connect your Binance Futures account to sync trades automatically")
        
        api_key = st.text_input("API Key", 
                                value=user_data.get('binance_api_key', ''),
                                type="password",
                                placeholder="Enter your Binance API Key")
        api_secret = st.text_input("API Secret", 
                                   value=user_data.get('binance_api_secret', ''),
                                   type="password",
                                   placeholder="Enter your Binance API Secret")
        
        if st.button("Save API Credentials", use_container_width=True):
            st.session_state.users[username]['binance_api_key'] = api_key
            st.session_state.users[username]['binance_api_secret'] = api_secret
            st.success("API credentials saved successfully!")

    st.markdown("---")
    
    # Trade History
    st.subheader("📜 Trade History")
    user_trades = st.session_state.trades.get(username, [])
    
    if user_trades:
        # Add sharing controls
        st.write("**Manage Trade Visibility:**")
        
        render_trade_display(user_trades, show_sharing_controls=True, current_user=username)
        
        # Update shared trades list when sharing status changes
        new_shared_trades = get_shared_trades(MAX_SHARED_TRADES)
        st.session_state.shared_trades = new_shared_trades
    else:
        st.info("No trades recorded yet. Connect your Binance account or wait for trades to sync.")