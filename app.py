from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


APP_DIR = Path(__file__).parent
SOURCE_HTML = APP_DIR / "dso_ai_workflow_opportunities.html"
WORKBOOK = APP_DIR / "dso_ai_workflow_prioritization.xlsx"

st.set_page_config(
    page_title="Moative DSO — AI Workflow Opportunities",
    page_icon="🦷",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      #MainMenu, header, footer, [data-testid="stToolbar"],
      [data-testid="stDecoration"], [data-testid="stStatusWidget"] {
        display: none !important;
      }
      .stApp, [data-testid="stAppViewContainer"],
      [data-testid="stMain"], .main {
        background: #ffffff;
      }
      .block-container {
        padding: 0 !important;
        max-width: 100% !important;
      }
      iframe {
        display: block;
        border: 0 !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

if not SOURCE_HTML.exists():
    st.error("The DSO presentation file is missing from this deployment.")
    st.stop()

if not WORKBOOK.exists():
    st.error("The DSO prioritization workbook is missing from this deployment.")
    st.stop()

app_html = SOURCE_HTML.read_text(encoding="utf-8")
components.html(app_html, height=2400, scrolling=True)

