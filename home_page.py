"""Home page for Trading Tournament application."""

import streamlit as st
from utils import get_leaderboard, render_trade_display
from utils import get_shared_trades
from config import MEDALS, LEADERBOARD_COLORS, LEADERBOARD_FONT_SIZES, MAX_SHARED_TRADES


def render_leaderboard():
    """Render the leaderboard table with custom styling"""
    leaderboard = get_leaderboard()
    
    if not leaderboard.empty:
        # Start building the HTML table
        html_table = """
        <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
            <thead>
                <tr style="background-color: #f0f2f6; font-weight: bold;">
        """
        bg_color = LEADERBOARD_COLORS['default']
        # Add header row
        for col in leaderboard.columns:
            html_table += f"<th style='background-color: {bg_color}; padding: 10px; text-align: center; border: 1px solid #ddd;'>{col}</th>"
        html_table += "</tr></thead><tbody>"
        
        # Add data rows with different font sizes
        for i, (_, row) in enumerate(leaderboard.iterrows()):
            # Determine font size and background color
            if i == 0:  # First place
                font_size = LEADERBOARD_FONT_SIZES[0]
                bg_color = LEADERBOARD_COLORS['gold']
                trader_name = f"{MEDALS[0]} {row['Trader']}"
            elif i == 1:  # Second place
                font_size = LEADERBOARD_FONT_SIZES[1]
                bg_color = LEADERBOARD_COLORS['silver']
                trader_name = f"{MEDALS[1]} {row['Trader']}"
            elif i == 2:  # Third place
                font_size = LEADERBOARD_FONT_SIZES[2]
                bg_color = LEADERBOARD_COLORS['bronze']
                trader_name = f"{MEDALS[2]} {row['Trader']}"
            else:  # Other participants
                font_size = LEADERBOARD_FONT_SIZES['default']
                bg_color = LEADERBOARD_COLORS['default']
                trader_name = row['Trader']
            
            # Create the row
            html_table += f"<tr style='background-color: {bg_color}; font-size: {font_size}; font-weight: {'bold' if i < 3 else 'normal'};'>"
            
            # Add each cell
            for col in leaderboard.columns:
                if col == 'Trader':
                    value = trader_name
                else:
                    value = row[col]
                html_table += f"<td style='padding: 10px; text-align: center; border: 1px solid #ddd;'>{value}</td>"
            
            html_table += "</tr>"
        
        html_table += "</tbody></table>"
        
        # Display the HTML table
        st.markdown(html_table, unsafe_allow_html=True)


def render_shared_trades_section():
    """Render the shared trades section"""
    st.subheader("📢 Community Shared Trades")
    shared_trades = get_shared_trades(MAX_SHARED_TRADES)
    
    if shared_trades:
        render_trade_display(shared_trades, show_username=True)
    else:
        st.info("No shared trades yet. Be the first to share!")


def render_tournament_info():
    """Render tournament information section"""
    with st.expander("Tournament info"):
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Tournament Start", st.session_state.tournament_start.strftime('%Y-%m-%d'))
        with col2:
            st.metric("Total Participants", len(st.session_state.users))


def render_home():
    """Render main home with leaderboard and shared trades"""
    st.title("🏆 XXX Tournament")
        
    # Leaderboard Section
    render_leaderboard()
    st.markdown("---")

    # Shared Trades Section
    render_shared_trades_section()
    st.markdown("---")

    # Tournament info
    render_tournament_info()