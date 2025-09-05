"""Configuration constants and settings for Trading Tournament application."""

from datetime import datetime, timedelta

MAX_SHARED_TRADES = 5

CUSTOM_CSS = """
<style>
    /* Mobile-responsive design */
    .main {
        max-width: 100%;
        padding: 0.5rem;
    }
    
    /* Center all content */
    .stApp {
        max-width: 768px;
        margin: 0 auto;
    }
    
    /* Responsive tables */
    .dataframe {
        font-size: 0.9em;
    }
    
    /* Mobile-friendly buttons */
    .stButton button {
        width: 100%;
        margin: 0.25rem 0;
    }
    
    /* Leaderboard styling */
    .rank-1 { 
        background-color: #FFD700; 
        font-weight: bold;
        padding: 0.5rem;
        border-radius: 5px;
        margin: 0.25rem 0;
    }
    .rank-2 { 
        background-color: #C0C0C0; 
        font-weight: bold;
        padding: 0.5rem;
        border-radius: 5px;
        margin: 0.25rem 0;
    }
    .rank-3 { 
        background-color: #CD7F32; 
        font-weight: bold;
        padding: 0.5rem;
        border-radius: 5px;
        margin: 0.25rem 0;
    }
    
    /* Mobile card layout */
    .trade-card {
        background-color: #555555;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    
    @media (max-width: 768px) {
        .dataframe {
            font-size: 0.8em;
        }
        .main {
            padding: 0.25rem;
        }
    }
</style>
"""

TRADING_SYMBOLS = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'ADAUSDT', 'SOLUSDT']
MEDALS = ["🥇", "🥈", "🥉"]

LEADERBOARD_COLORS = {
    'gold': "#B7CA10D7",
    'silver': "#946319",
    'bronze': '#CD7F32',
    'default': '#555555'
}

LEADERBOARD_FONT_SIZES = {
    0: '20px',  # First place
    1: '18px',  # Second place
    2: '16px',  # Third place
    'default': '14px'
}