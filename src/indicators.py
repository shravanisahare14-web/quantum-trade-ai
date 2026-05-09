import ta


def apply_indicators(df):

    close = df['Close'].squeeze()

    # Moving averages
    df['MA20'] = close.rolling(20).mean()
    df['MA50'] = close.rolling(50).mean()

    # RSI
    rsi = ta.momentum.RSIIndicator(close)

    df['RSI'] = rsi.rsi()

    # MACD
    macd = ta.trend.MACD(close)

    df['MACD'] = macd.macd()
    df['MACD_SIGNAL'] = macd.macd_signal()

    # Bollinger Bands
    bb = ta.volatility.BollingerBands(close)

    df['BB_HIGH'] = bb.bollinger_hband()
    df['BB_LOW'] = bb.bollinger_lband()

    # Returns
    df['Daily Return'] = close.pct_change()

    return df