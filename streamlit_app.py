import streamlit as st

st.set_page_config(
    page_title="CivicAI",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ CivicAI – Smart Civic Issue Management")

st.success("CivicAI Frontend is Working!")

st.components.v1.iframe(
    "https://civic-1-naq6.onrender.com/",
    height=1200,
    scrolling=True
)