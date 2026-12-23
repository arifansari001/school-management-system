import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="EduCore SMS — School Management System",
    page_icon="🎓",
    layout="wide",
)

# Remove default Streamlit padding so the custom UI fills the screen cleanly
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 0.5rem;
            padding-bottom: 0rem;
            padding-left: 0.5rem;
            padding-right: 0.5rem;
        }
        header[data-testid="stHeader"] { display: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Load the generated HTML UI
html_path = Path(__file__).parent / "educore_sms.html"
html_code = html_path.read_text(encoding="utf-8")

# Render inside Streamlit
components.html(html_code, height=920, scrolling=True)
