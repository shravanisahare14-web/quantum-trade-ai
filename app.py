import streamlit as st

from src.data_loader import (
    load_stock_data
)

from src.indicators import (
    apply_indicators
)

from src.analytics import (
    generate_metrics
)

from src.ai_engine import (
    generate_ai_insights
)

from src.visualizations import (
    create_chart
)

from src.utils import (

    create_folders,

    save_raw_data,

    save_processed_data,

    export_analysis
)

from dashboard.sidebar import (
    render_sidebar
)

from dashboard.hero_section import (
    render_hero
)

from dashboard.kpi_cards import (
    render_kpis
)

from dashboard.watchlist import (
    render_watchlist
)

from dashboard.ai_panel import (
    render_ai_panel
)


# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(

    page_title=
        'Quantum Market Intelligence',

    page_icon='⚡',

    layout='wide'
)


# -----------------------------------
# LOAD CSS
# -----------------------------------

with open('assets/styles.css') as f:

    st.markdown(

        f'<style>{f.read()}</style>',

        unsafe_allow_html=True
    )


# -----------------------------------
# CREATE FOLDERS
# -----------------------------------

create_folders()


# -----------------------------------
# HERO SECTION
# -----------------------------------

render_hero()

st.markdown("")


# -----------------------------------
# SIDEBAR
# -----------------------------------

ticker, timeframe = (
    render_sidebar()
)


# -----------------------------------
# TIMEFRAME MAPPING
# -----------------------------------

period_map = {

    '6mo': '2024-01-01',

    '1y': '2023-01-01',

    '2y': '2022-01-01'
}

start_date = (
    period_map[timeframe]
)


# -----------------------------------
# LOAD MARKET DATA
# -----------------------------------

with st.spinner(

    'Loading institutional analytics...'
):

    df = load_stock_data(

        ticker,

        start_date,

        '2025-12-31'
    )

    # Save raw data
    save_raw_data(df, ticker)

    # Apply indicators
    df = apply_indicators(df)

    # Save processed data
    save_processed_data(df, ticker)

    # Export analysis
    export_analysis(df, ticker)


# -----------------------------------
# GENERATE METRICS
# -----------------------------------

metrics = generate_metrics(df)


# -----------------------------------
# AI INSIGHTS
# -----------------------------------

insights = (
    generate_ai_insights(df)
)


# -----------------------------------
# KPI SECTION
# -----------------------------------

render_kpis(metrics)

st.markdown("")


# -----------------------------------
# MAIN CHART
# -----------------------------------

chart = create_chart(
    df,
    ticker
)

st.plotly_chart(

    chart,

    use_container_width=True
)


# -----------------------------------
# GRID LAYOUT
# -----------------------------------

left, right = st.columns([2, 1])

with left:

    render_watchlist()

with right:

    render_ai_panel(insights)