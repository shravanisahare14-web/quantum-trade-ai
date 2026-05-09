import streamlit as st

from src.data_loader import load_stock_data

from src.indicators import apply_indicators

from src.market_signals import (
    generate_market_signal
)

from src.utils import (
    format_price,
    format_percentage
)


WATCHLIST = [

    "AAPL",

    "TSLA",

    "NVDA",

    "MSFT",

    "AMZN",

    "JPM"
]


def render_watchlist():

    st.subheader(
        "📈 Live Market Watchlist"
    )

    watchlist_data = []

    for ticker in WATCHLIST:

        try:

            df = load_stock_data(

                ticker,

                "2024-01-01",

                "2025-12-31"
            )

            df = apply_indicators(df)

            signal_data = (
                generate_market_signal(df)
            )

            latest_price = float(

                df['Close']
                .squeeze()
                .iloc[-1]
            )

            watchlist_data.append({

                "Ticker":
                    ticker,

                "Price":
                    format_price(latest_price),

                "Daily %":
                    format_percentage(
                        signal_data[
                            'daily_return'
                        ]
                    ),

                "Momentum":
                    signal_data[
                        'momentum'
                    ],

                "Signal":
                    signal_data[
                        'signal'
                    ]
            })

        except Exception:
            pass

    st.dataframe(

        watchlist_data,

        use_container_width=True,

        hide_index=True
    )