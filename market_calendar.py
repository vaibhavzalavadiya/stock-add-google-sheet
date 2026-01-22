from datetime import datetime, timedelta

# Indian market holidays for 2026 (add more as needed)
MARKET_HOLIDAYS_2026 = [
    "2026-01-26",  # Republic Day
    "2026-03-14",  # Holi
    "2026-04-14",  # Ram Navami
    "2026-04-18",  # Good Friday
    "2026-05-01",  # Labour Day
    "2026-08-15",  # Independence Day
    "2026-10-02",  # Gandhi Jayanti
    "2026-11-04",  # Diwali
]

def is_trading_day(date):
    """Check if a given date is a trading day"""
    # Convert to datetime if string
    if isinstance(date, str):
        date = datetime.strptime(date, "%Y-%m-%d")
    
    # Check if weekend (Saturday=5, Sunday=6)
    if date.weekday() >= 5:
        return False
    
    # Check if holiday
    date_str = date.strftime("%Y-%m-%d")
    if date_str in MARKET_HOLIDAYS_2026:
        return False
    
    return True

def is_market_hours(timestamp):
    """Check if timestamp is within market hours (9:15 AM to 3:30 PM)"""
    if isinstance(timestamp, str):
        timestamp = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
    
    hour = timestamp.hour
    minute = timestamp.minute
    
    # Market hours: 9:15 AM to 3:30 PM
    start_time = 9 * 60 + 15  # 9:15 AM in minutes
    end_time = 15 * 60 + 30   # 3:30 PM in minutes
    current_time = hour * 60 + minute
    
    return start_time <= current_time <= end_time

def get_last_n_trading_days(n=5):
    """Get last N trading days (excluding weekends and holidays)"""
    trading_days = []
    current_date = datetime.now()
    
    while len(trading_days) < n:
        current_date -= timedelta(days=1)
        if is_trading_day(current_date):
            trading_days.append(current_date)
    
    return trading_days

def filter_trading_signals(signals):
    """Filter signals to only include those from past trading days with market hours"""
    filtered_signals = []
    now = datetime.now()
    
    for signal in signals:
        timestamp = signal['timestamp']
        signal_date = timestamp.date()
        
        # Only allow signals from past dates (not today or future)
        if signal_date >= now.date():
            continue
        
        # Check if signal is from a trading day
        if not is_trading_day(signal_date):
            continue
        
        # Check if signal is from market hours
        if not is_market_hours(timestamp):
            continue
        
        filtered_signals.append(signal)
    
    return filtered_signals

def should_scan_realtime():
    """Check if real-time scanning should be active"""
    now = datetime.now()
    return is_trading_day(now) and is_market_hours(now)

if __name__ == "__main__":
    # Test the functions
    print("Last 5 trading days:")
    trading_days = get_last_n_trading_days(5)
    for day in trading_days:
        print(f"  {day.strftime('%Y-%m-%d (%A)')}")
    
    print(f"\nIs today a trading day? {is_trading_day(datetime.now())}")
    print(f"Current time in market hours? {is_market_hours(datetime.now())}")