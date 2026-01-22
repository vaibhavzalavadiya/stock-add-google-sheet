import pandas as pd
from datetime import datetime

def convert_to_15m(candles_1m):
    """Convert 1-minute candles to 15-minute"""
    if not candles_1m:
        return pd.DataFrame()
    
    df = pd.DataFrame(candles_1m, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume', 'oi'])
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df.set_index('timestamp', inplace=True)
    
    # Resample to 15-minute
    df_15m = df.resample('15min').agg({
        'open': 'first',
        'high': 'max', 
        'low': 'min',
        'close': 'last',
        'volume': 'sum'
    }).dropna()
    
    return df_15m

def scan_all_signals(df_15m):
    """Scan through all candles to find sell signals (same as backtest)"""
    if len(df_15m) < 5:
        return []

    df = df_15m.copy()
    df["ema5"] = df["close"].ewm(span=5, adjust=False).mean()
    
    signals = []
    
    # Scan from 5th candle onwards
    for i in range(4, len(df)):
        A = df.iloc[i-4]
        B = df.iloc[i-3] 
        C = df.iloc[i-2]
        D = df.iloc[i-1]
        E = df.iloc[i]
        
        # Check sell signal conditions
        if (A.close > A.open and B.close > B.open and  # A & B green
            C.close > C.ema5 and C.low > C.ema5 and      # C above EMA
            D.close < C.close and E.close < C.close):    # D & E below C
            
            signals.append({
                "timestamp": df.index[i],
                "price": E.close,
                "ema5": E.ema5,
                "stop_loss": E.close * 0.992,  # 0.8% SL
                "target": E.close * 1.04       # 4% Target
            })
    
    return signals