"""Dummy data generation for Trading Tournament application."""

from datetime import datetime, timedelta
from typing import Dict
import random
from config import TRADING_SYMBOLS


def hash_password(password: str) -> str:
    """Hash password for security"""
    import hashlib
    return hashlib.sha256(password.encode()).hexdigest()


def get_dummy_users() -> Dict:
    """Generate dummy user data for testing"""
    users = {
        'maxtrader': {
            'password': hash_password('pass123'),
            'profit': 1.50,
            'invested_capital': 10.0,
            'last_update': datetime.now() - timedelta(hours=2),
            'binance_api_key': '123',
            'binance_api_secret': '456'
        },
        'whalemaster': {
            'password': hash_password('pass123'),
            'profit': 3.75,
            'invested_capital': 20.0,
            'last_update': datetime.now() - timedelta(hours=1),
            'binance_api_key': '',
            'binance_api_secret': ''
        },
        'cryptoknight': {
            'password': hash_password('pass123'),
            'profit': 7.30,
            'invested_capital': 10.0,
            'last_update': datetime.now() - timedelta(hours=5),
            'binance_api_key': '',
            'binance_api_secret': ''
        },
        'moonshot': {
            'password': hash_password('pass123'),
            'profit': -2.00,
            'invested_capital': 10.0,
            'last_update': datetime.now() - timedelta(minutes=30),
            'binance_api_key': '',
            'binance_api_secret': ''
        },
        'bearslayer': {
            'password': hash_password('pass123'),
            'profit': -7,
            'invested_capital': 10.0,
            'last_update': datetime.now() - timedelta(hours=3),
            'binance_api_key': '',
            'binance_api_secret': ''
        }
    }
    return users


def get_dummy_trades() -> Dict:
    """Generate dummy trade data for testing"""
    trades = {}
    
    for username in ['maxtrader', 'whalemaster', 'cryptoknight', 'moonshot', 'bearslayer']:
        user_trades = []
        num_trades = random.randint(5, 15)
        
        for i in range(num_trades):
            entry_price = round(random.uniform(20000, 50000), 2)
            exit_price = round(entry_price * random.uniform(0.85, 1.15), 2)
            pnl_amount = round(random.uniform(-500, 1000), 2)
            
            # Calculate ROI percentage based on entry price
            roi_pct = ((exit_price - entry_price) / entry_price) * 100
            
            trade = {
                'id': f"{username}_trade_{i}",
                'symbol': random.choice(TRADING_SYMBOLS),
                'side': random.choice(['BUY', 'SELL']),
                'entry_price': entry_price,
                'exit_price': exit_price,
                'quantity': round(random.uniform(0.01, 2.0), 4),
                'pnl': pnl_amount,
                'roi_pct': roi_pct,
                'timestamp': datetime.now() - timedelta(days=random.randint(0, 6), 
                                                       hours=random.randint(0, 23)),
                'close_time': datetime.now() - timedelta(days=random.randint(0, 6), 
                                                        hours=random.randint(0, 23)),
                'shared': random.choice([True, False])
            }
            user_trades.append(trade)
        
        trades[username] = sorted(user_trades, key=lambda x: x['timestamp'], reverse=True)
    
    return trades



