# Real-Time Stock Signal Scanner

Scans 250 stocks in real-time and pushes signals to Google Sheets during market hours.

## Setup

1. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

2. **Configure API access:**
   - Copy `config_template.py` to `config.py`
   - Add your Upstox ACCESS_TOKEN

3. **Setup Google Sheets:**
   - Copy `google_key_template.json` to `google_key.json`
   - Add your Google Service Account credentials
   - Share your Google Sheet with the service account email

4. **Run scanner:**
   ```
   python realtime_scanner.py
   ```

## Features

- ✅ Scans 250 stocks every minute during market hours (9:15 AM - 3:30 PM)
- ✅ Detects sell signals using EMA strategy
- ✅ Pushes signals to Google Sheets with date-wise tabs
- ✅ Automatic market hours validation
- ✅ No signals generated when market is closed

## Files

- `realtime_scanner.py` - Main scanner (run this)
- `stocks.py` - 250 stocks list
- `signal_detector.py` - Signal detection logic
- `sheets_handler.py` - Google Sheets integration
- `live_data.py` - Live market data fetching
- `market_calendar.py` - Market hours validation