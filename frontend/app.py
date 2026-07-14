# app.py - Streamlit multi-page application entry point

import streamlit as st
import sys
import os

# Ensure local module directory is in the path
sys.path.insert(0, os.path.dirname(__file__))

# Import pages
import dashboard_page
import task_page
import history_page

# ── Page configuration ─────────────────────────────────────────────
st.set_page_config(
    page_title="Todo Tracker",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Navigation ──
PAGES = {
    "📊 Dashboard": dashboard_page,
    "📝 Task Page": task_page,
    "📜 History Page": history_page,
}

# Sidebar Navigation Control
with st.sidebar:
    st.image("https://images.unsplash.com/photo-1484480974693-6ca0a78fb36b?w=200&auto=format&fit=crop", width=100, caption="Task Organizer")
    st.markdown("## 📌 Todo App")
    st.markdown("---")
    
    selected_page = st.radio(
        "Navigate to:",
        list(PAGES.keys()),
        index=0
    )
    
    st.markdown("---")
    st.caption("Frontend: Streamlit  \nBackend: FastAPI + SQLAlchemy  \nDatabase: SQLite")

# Render the active page
PAGES[selected_page].render()
