# history_page.py - History Page for viewing task change events

import streamlit as st
import pandas as pd
from utils import fetch_history, format_timestamp


def render():
    st.title("📜 Audit History Log")
    st.write("Below is the record of all actions performed on your tasks.")

    col1, col2 = st.columns([4, 1])
    with col2:
        if st.button("🔄 Refresh Log", use_container_width=True):
            st.rerun()

    # Fetch history entries from backend
    history_entries = fetch_history()

    if not history_entries:
        st.info("No history log entries found.")
        return

    # Prepare data for table display
    table_data = []
    for entry in history_entries:
        action = entry.get("action", "unknown")
        
        # Color badge depending on action
        action_str = action
        if action == "Created":
            action_str = "🆕 Created"
        elif action == "Updated":
            action_str = "✏️ Updated"
        elif action == "Completed":
            action_str = "✅ Completed"
        elif action == "Deleted":
            action_str = "🗑️ Deleted"

        table_data.append({
            "Log ID": entry.get("id"),
            "Task Name": entry.get("task_title", "Unknown"),
            "Action": action_str,
            "Date & Time": format_timestamp(entry.get("timestamp")),
        })

    # Render history using a clean DataFrame table
    df = pd.DataFrame(table_data)
    
    st.dataframe(
        df,
        column_config={
            "Log ID": st.column_config.NumberColumn("Log ID", format="%d", width="small"),
            "Task Name": st.column_config.TextColumn("Task Name", width="large"),
            "Action": st.column_config.TextColumn("Action", width="medium"),
            "Date & Time": st.column_config.TextColumn("Date & Time", width="medium"),
        },
        use_container_width=True,
        hide_index=True
    )
