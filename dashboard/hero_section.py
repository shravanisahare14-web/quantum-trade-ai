import streamlit as st


def render_hero():

    hero_container = st.container()

    with hero_container:

        st.title("⚡ Quantum Trade AI")

        st.write(
            """
            AI-powered institutional market analytics,
            volatility monitoring, technical indicators,
            momentum tracking, and real-time trading intelligence.
            """
        )