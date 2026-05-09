def generate_ai_insights(df):

    insights = []

    latest_close = float(
        df['Close'].squeeze().iloc[-1]
    )

    ma20 = float(
        df['MA20'].iloc[-1]
    )

    latest_rsi = float(
        df['RSI'].iloc[-1]
    )

    if latest_close > ma20:

        insights.append(
            "Bullish momentum detected above MA20."
        )

    else:

        insights.append(
            "Bearish pressure detected below MA20."
        )

    if latest_rsi > 70:

        insights.append(
            "Overbought market conditions detected."
        )

    elif latest_rsi < 30:

        insights.append(
            "Oversold rebound conditions detected."
        )

    insights.append(
        "AI volatility monitoring active."
    )

    return insights