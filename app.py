import streamlit as st

st.set_page_config(
    page_title="Energy Consumption Prediction",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Energy Consumption Prediction")

st.write(
"""
Welcome!

This application predicts your household electricity bill using Machine Learning.

Use the sidebar to explore:

• Dashboard

• Prediction

• Insights
"""
)