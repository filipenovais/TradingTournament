"""Utility functions for Trading Tournament application."""

import streamlit as st
import pandas as pd
from datetime import datetime
import random


def get_leaderboard() -> pd.DataFrame:
    """Generate leaderboard from user profits with ROI percentage"""
    leaderboard_data = []
    
    for username, data in st.session_state.users.items():
        invested_capital = data.get('invested_capital', 0.0)
        roi_pct = (data['profit'] / invested_capital) * 100 if invested_capital > 0 else 0
        
        leaderboard_data.append({
            'Rank': 0,
            'Trader': username,
            'ROI %': f"{roi_pct:+.2f}%",
            'Last Update': data['last_update'].strftime('%Y-%m-%d %H:%M')
        })
    
    # Sort by ROI percentage for ranking
    leaderboard_data.sort(key=lambda x: float(x['ROI %'].replace('%', '').replace('+', '')), reverse=True)
    
    # Assign ranks
    for i, entry in enumerate(leaderboard_data):
        entry['Rank'] = i + 1
    
    return pd.DataFrame(leaderboard_data)


def update_user_profit(username: str) -> float:
    """Simulate profit update from Binance API"""
    # In production, this would fetch real P&L from Binance
    # For demo, simulate a random change
    current_invested_capital = st.session_state.users[username]['invested_capital']
    total_profit = random.uniform(-500, 1000)
    new_profit = total_profit / current_invested_capital * 100
    
    st.session_state.users[username]['profit'] = new_profit
    st.session_state.users[username]['last_update'] = datetime.now()
    
    return new_profit


def get_shared_trades(k):
    """Get trades marked as shared from all users"""
    shared = []
    if 'trades' in st.session_state:
        for username, user_trades in st.session_state.trades.items():
            for trade in user_trades:
                if trade.get('shared', False):
                    trade_copy = trade.copy()
                    trade_copy['username'] = username
                    shared.append(trade_copy)
    return sorted(shared, key=lambda x: x['timestamp'], reverse=True)[:k]



def render_trade_display(trades, show_username=False, show_sharing_controls=False, current_user=None):
    """
    Render trade display with consistent formatting
    
    Args:
        trades: List of trade dictionaries
        show_username: Whether to show username in trade display
        show_sharing_controls: Whether to show sharing checkboxes
        current_user: Current username (needed for sharing controls)
    """
    if not trades:
        return
    
    for i, trade in enumerate(trades):
        # Prepare trade info
        trade_info = f"{trade['side']} - {trade['symbol']}"
        roi_color = "green" if trade['roi_pct'] > 0 else "red"
        roi_sign = '+' if trade['roi_pct'] > 0 else ''
        
        if show_sharing_controls and current_user:
            # Profile page layout with sharing controls
            col1, col2, col3 = st.columns([2, 1, 1])
            
            with col1:
                if show_username and trade.get('username'):
                    st.markdown(f"""
                        <div style='margin-bottom: 4px;'><strong style='color: #CCCCCC;'>{trade.get('username')}</strong></div>
                        <div style='margin-bottom: 4px;'><strong>{trade_info}</strong></div>
                        <div style='margin-bottom: 4px; color: #AAAAAA;'>{trade['entry_price']:,.2f} → {trade['exit_price']:,.2f}</div>
                        <div style='font-size: 12px; color: #999999;'>{trade['timestamp'].strftime('%Y-%m-%d %H:%M')}</div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                        <div style='margin-bottom: 4px;'><strong>{trade_info}</strong></div>
                        <div style='margin-bottom: 4px; color: #AAAAAA;'>{trade['entry_price']:,.2f} → {trade['exit_price']:,.2f}</div>
                        <div style='font-size: 12px; color: #999999;'>{trade['timestamp'].strftime('%Y-%m-%d %H:%M')}</div>
                    """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                    <div style='text-align: right; margin-top: 10px;'>
                        <span style='font-size: 12px; color: #CCCCCC;'>ROI%</span><br>
                        <span style='color: {roi_color}; font-weight: bold; font-size: 20px;'>
                        {roi_sign}{trade['roi_pct']:.2f}%</span>
                    </div>
                """, unsafe_allow_html=True)
            
            with col3:
                shared = st.checkbox("Share", 
                                   value=trade.get('shared', False),
                                   key=f"share_{trade['id']}")
                # Update shared status in session state
                if current_user in st.session_state.trades:
                    for j, user_trade in enumerate(st.session_state.trades[current_user]):
                        if user_trade['id'] == trade['id']:
                            st.session_state.trades[current_user][j]['shared'] = shared
                            break
        else:
            # Home page layout (simple display)
            col1, col2 = st.columns([3, 1])
            
            with col1:
                if show_username and trade.get('username'):
                    st.markdown(f"""
                        <div style='margin-bottom: 4px;'><strong style='color: #CCCCCC;'>{trade.get('username')}</strong></div>
                        <div style='margin-bottom: 4px;'><strong>{trade_info}</strong></div>
                        <div style='margin-bottom: 4px; color: #AAAAAA;'>{trade['entry_price']:,.2f} → {trade['exit_price']:,.2f}</div>
                        <div style='font-size: 12px; color: #999999;'>{trade['timestamp'].strftime('%Y-%m-%d %H:%M')}</div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                        <div style='margin-bottom: 4px;'><strong>{trade_info}</strong></div>
                        <div style='margin-bottom: 4px; color: #AAAAAA;'>{trade['entry_price']:,.2f} → {trade['exit_price']:,.2f}</div>
                        <div style='font-size: 12px; color: #999999;'>{trade['timestamp'].strftime('%Y-%m-%d %H:%M')}</div>
                    """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                    <div style='text-align: right; margin-top: 10px;'>
                        <span style='font-size: 12px; color: #CCCCCC;'>ROI%</span><br>
                        <span style='color: {roi_color}; font-weight: bold; font-size: 20px;'>
                        {roi_sign}{trade['roi_pct']:.2f}%</span>
                    </div>
                """, unsafe_allow_html=True)
        
        # Add divider line between trades (except for the last one)
        if i < len(trades) - 1:
            st.markdown("<hr style='margin: 15px 0; border: 1px solid #333;'>", unsafe_allow_html=True)