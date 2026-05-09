import streamlit as st


def render_sidebar():

    # =================================
    # BRANDING
    # =================================

    st.sidebar.markdown(
        "# ⚡ QuantumAI"
    )

    st.sidebar.markdown(
        """
        AI-powered market intelligence
        and institutional analytics.
        """
    )

    st.sidebar.markdown("---")

    # =================================
    # STOCK SELECTOR
    # =================================

    ticker = st.sidebar.selectbox(

        "Select Stock",

        [
            "AAPL",
            "TSLA",
            "NVDA",
            "MSFT",
            "AMZN",
            "JPM"
        ]
    )

    # =================================
    # TIMEFRAME
    # =================================

    timeframe = st.sidebar.selectbox(

        "Timeframe",

        [
            "6mo",
            "1y",
            "2y"
        ]
    )

    # =================================
    # MARKET STATUS
    # =================================

    st.sidebar.markdown("---")

    st.sidebar.success(
        "🟢 Market Intelligence Active"
    )

    return ticker, timeframe