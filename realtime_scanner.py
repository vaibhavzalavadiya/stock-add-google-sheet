import time
from datetime import datetime
from stocks import STOCKS
from live_data import get_recent_candles
from signal_detector import convert_to_15m, scan_all_signals
from sheets_handler import push_signal_to_sheet
from market_calendar import is_trading_day, is_market_hours, filter_trading_signals, should_scan_realtime

def scan_for_signals():
    """Scan all stocks for real-time signals - only when market is actually open"""
    if not should_scan_realtime():
        current_time = datetime.now()
        if not is_trading_day(current_time):
            print(f"[INFO] Today is not a trading day")
        else:
            print(f"[INFO] Market closed. Opens at 09:15 AM. Current: {current_time.strftime('%H:%M')}")
        return
    
    current_time = datetime.now()
    print(f"[SCAN] Market is OPEN - Scanning {len(STOCKS)} stocks at {current_time.strftime('%H:%M:%S')}")
    
    signals_found = 0
    
    for stock_name, symbol in STOCKS.items():
        try:
            # Get recent data
            candles_1m = get_recent_candles(symbol)
            
            if not candles_1m:
                continue
            
            # Convert to 15m and detect signals
            df_15m = convert_to_15m(candles_1m)
            all_signals = scan_all_signals(df_15m)
            
            # For real-time, we want the latest signal if it's from today during market hours
            if all_signals:
                latest_signal = all_signals[-1]
                signal_time = latest_signal['timestamp']
                
                # Only process if signal is from today and during market hours
                if (signal_time.date() == current_time.date() and 
                    is_market_hours(signal_time)):
                    
                    print(f"[SIGNAL] FOUND: {stock_name} at {latest_signal['price']}")
                    
                    # Push to Google Sheets
                    if push_signal_to_sheet(stock_name, latest_signal):
                        signals_found += 1
                
        except Exception as e:
            print(f"[ERROR] Error scanning {stock_name}: {e}")
    
    if signals_found == 0:
        print("[INFO] No new signals found")
    else:
        print(f"[SUCCESS] Found {signals_found} new signals")

def run_realtime_scanner():
    """Run continuous real-time scanner - only active during market hours"""
    print("[START] Starting Real-Time Signal Scanner")
    print("[INFO] Will only scan when market is OPEN (9:15 AM - 3:30 PM on trading days)")
    
    while True:
        try:
            if should_scan_realtime():
                scan_for_signals()
                print(f"[WAIT] Next scan in 1 minute...")
                time.sleep(60)
            else:
                current_time = datetime.now()
                if not is_trading_day(current_time):
                    print(f"[INFO] Today is not a trading day. Waiting...")
                else:
                    print(f"[INFO] Market closed. Opens at 09:15 AM. Current: {current_time.strftime('%H:%M')}")
                time.sleep(300)  # Wait 5 minutes when market closed
                
        except KeyboardInterrupt:
            print("\n[STOP] Scanner stopped by user")
            break
        except Exception as e:
            print(f"[ERROR] Scanner error: {e}")
            time.sleep(60)

if __name__ == "__main__":
    run_realtime_scanner()