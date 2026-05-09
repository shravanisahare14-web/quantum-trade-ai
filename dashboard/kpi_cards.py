import streamlit as st


def render_kpis(metrics):

    st.markdown("## 📊 Market Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            label="Live Price",
            value=metrics['latest_price']
        )

    with col2:

        st.metric(
            label="Daily Change",
            value=metrics['daily_change']
        )

    with col3:

        st.metric(
            label="Volatility",
            value=metrics['volatility']
        )

    with col4:

        st.metric(
            label="Avg Volume",
            value=metrics['avg_volume']
        )