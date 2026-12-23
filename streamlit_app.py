
import streamlit as st
import streamlit.components.v1 as components
import requests

st.set_page_config(
    page_title="CivicAI",
    page_icon="🏙️",
    layout="wide"
)

FLASK_URL = "http://127.0.0.1:5000"

st.title("🏙️ CivicAI – Smart Civic Issue Management")

try:
    response = requests.get(FLASK_URL, timeout=15)

    if response.status_code == 200:
        st.success("CivicAI Flask server connected!")

        html = response.text

        # Convert relative links into absolute links
        html = html.replace(
            'href="/static/',
            'href="http://127.0.0.1:5000/static/'
        )
        html = html.replace(
            'src="/static/',
            'src="http://127.0.0.1:5000/static/'
        )

        components.html(
            html,
            height=1000,
            scrolling=True
        )
    else:
        st.error(f"Flask returned: {response.status_code}")

except Exception as e:
    st.error(f"Connection failed: {e}")
