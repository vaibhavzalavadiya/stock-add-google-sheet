import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import time

def push_signal_to_sheet(stock, signal_data):
    """Push signal to Google Sheets - COMPLETELY BLOCKED for today when market closed"""
    try:
        # Get signal date from timestamp
        signal_date = signal_data['timestamp'].strftime("%d/%m/%Y")
        today_date = datetime.now().strftime("%d/%m/%Y")
        
        # ABSOLUTE BLOCK: No today's sheet creation AT ALL when market is closed
        if signal_date == today_date:
            from market_calendar import should_scan_realtime
            if not should_scan_realtime():
                print(f"[ABSOLUTE BLOCK] Today's sheet creation BLOCKED for {stock} - Market closed")
                return False
            
            # Even if market is open, double-check it's really market hours
            from market_calendar import is_market_hours
            if not is_market_hours(datetime.now()):
                print(f"[ABSOLUTE BLOCK] Today's sheet creation BLOCKED for {stock} - Not market hours")
                return False
        
        scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
        
        creds = ServiceAccountCredentials.from_json_keyfile_name(
            "google_key.json", scope
        )
        client = gspread.authorize(creds)
        
        # Open the real-time signals spreadsheet
        sheet_id = "1QJ4B3pQgDVWLNKt6WLWcU32vHvmzPVKuK5uc1o9gMV0"
        workbook = client.open_by_key(sheet_id)
        
        # Create or get signal date's tab
        try:
            signal_sheet = workbook.worksheet(signal_date)
        except:
            signal_sheet = workbook.add_worksheet(signal_date, 1000, 10)
            # Add headers for new sheet
            signal_sheet.append_row([
                "Time", "Stock", "Price", "EMA5", "Stop Loss", "Target", "Signal"
            ])
        
        # Add the signal
        signal_time = signal_data['timestamp'].strftime("%H:%M")
        signal_sheet.append_row([
            signal_time,
            stock,
            round(signal_data['price'], 2),
            round(signal_data['ema5'], 2),
            round(signal_data['stop_loss'], 2),
            round(signal_data['target'], 2),
            "SELL"
        ])
        
        print(f"[SUCCESS] Added {stock} signal to {signal_date} sheet at {signal_time}")
        return True
        
    except Exception as e:
        print(f"[ERROR] Error pushing signal to sheets: {e}")
        return False