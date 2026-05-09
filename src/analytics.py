import numpy as np

from src.utils import (

    format_price,

    format_percentage,

    format_volume
)


def generate_metrics(df):

    # Proper Series conversion
    close = df['Close'].squeeze()

    volume = df['Volume'].squeeze()

    # Latest prices
    latest_price = float(
        close.iloc[-1]
    )

    previous_price = float(
        close.iloc[-2]
    )

    # Daily change
    daily_change = (

        (latest_price - previous_price)

        / previous_price

    ) * 100

    # Volatility
    volatility = (

        close.pct_change().std()

        * np.sqrt(252)
    )

    # Average volume
    avg_volume = float(
        volume.mean()
    )

    return {

        "latest_price":
            format_price(latest_price),

        "daily_change":
            format_percentage(daily_change),

        "volatility":
            f"{volatility:.4f}",

        "avg_volume":
            format_volume(avg_volume)
    }