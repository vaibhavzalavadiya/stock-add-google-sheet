import requests
from datetime import datetime, timedelta
import os
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

def get_live_data(symbol):
    """Get live 1-minute candles for today"""
    today = datetime.now().strftime("%Y-%m-%d")
    
    url = f"https://api.upstox.com/v2/historical-candle/{symbol}/1minute/{today}/{today}"
    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Accept": "application/json"
    }
    
    r = requests.get(url, headers=headers)
    if r.status_code != 200:
        return []
    
    try:
        return r.json()["data"]["candles"]
    except:
        return []

def get_recent_candles(symbol, minutes=100):
    """Get recent candles for signal detection"""
    candles = get_live_data(symbol)
    if not candles:
        return []
    
    # Return last N candles for analysis
    return candles[-minutes:] if len(candles) > minutes else candles