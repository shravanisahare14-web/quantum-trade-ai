def generate_market_signal(df):

    latest_close = float(
        df['Close'].squeeze().iloc[-1]
    )

    ma20 = float(
        df['MA20'].iloc[-1]
    )

    latest_rsi = float(
        df['RSI'].iloc[-1]
    )

    daily_return = float(
        df['Daily Return'].iloc[-1] * 100
    )

    # Momentum
    if latest_close > ma20:
        momentum = "Bullish"

    else:
        momentum = "Bearish"

    # Signal
    if latest_rsi > 70:
        signal = "Overbought"

    elif latest_rsi < 30:
        signal = "Oversold"

    elif daily_return > 3:
        signal = "Momentum Breakout"

    elif daily_return < -3:
        signal = "Sell Pressure"

    else:
        signal = "Stable"

    return {
        "daily_return": daily_return,
        "momentum": momentum,
        "signal": signal
    }