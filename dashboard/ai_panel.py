import streamlit as st


def render_ai_panel(insights):

    st.subheader("🤖 AI Intelligence")

    for insight in insights:

        st.success(insight)