# dashboard_page.py - Dashboard summary metrics page

import streamlit as st
from utils import fetch_tasks, fetch_history, format_timestamp


def render():
    st.title("📊 Todo Dashboard")
    st.write("Welcome to your Todo List Dashboard! Here is a summary of your productivity.")

    # Fetch tasks
    all_tasks = fetch_tasks()
    total_tasks = len(all_tasks)
    completed_tasks = len([t for t in all_tasks if t.get("status") == "Completed"])
    pending_tasks = total_tasks - completed_tasks

    # Calculate completion rate
    if total_tasks > 0:
        completion_rate = int((completed_tasks / total_tasks) * 100)
    else:
        completion_rate = 0

    # Layout metrics in columns
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Tasks", total_tasks)
    with col2:
        st.metric("Pending Tasks", pending_tasks)
    with col3:
        st.metric("Completed Tasks", completed_tasks)
    with col4:
        st.metric("Completion Rate", f"{completion_rate}%")

    st.markdown("### Completion Progress")
    st.progress(completion_rate / 100.0)

    st.markdown("---")

    # Display some quick insights
    col_left, col_right = st.columns(2)
    with col_left:
        st.subheader("💡 Insights")
        if total_tasks == 0:
            st.info("You don't have any tasks yet. Head over to the Task Page to create some!")
        elif completion_rate == 100:
            st.success("Outstanding! You've completed all your tasks! 🎉")
        elif completion_rate >= 70:
            st.success("Great job! You're almost done with all your tasks. Keep going! 💪")
        elif completion_rate >= 40:
            st.info("You're making steady progress. Keep ticking them off! 👍")
        else:
            st.warning("You have quite a few pending tasks. Try completing a quick task now! ⚡")

    with col_right:
        st.subheader("⏱️ Recent Activity")
        history = fetch_history()
        if not history:
            st.info("No activity recorded yet.")
        else:
            # Show up to 5 recent log items
            for entry in history[:5]:
                title = entry.get("task_title", "Unknown Task")
                action = entry.get("action", "unknown")
                time_str = format_timestamp(entry.get("timestamp"))
                
                icon = "📝"
                if action == "Created":
                    icon = "🆕"
                elif action == "Updated":
                    icon = "✏️"
                elif action == "Completed":
                    icon = "✅"
                elif action == "Deleted":
                    icon = "🗑️"
                    
                st.markdown(f"{icon} **{action}**: *{title}* <span style='float:right;color:gray;font-size:0.8em;'>{time_str}</span>", unsafe_allow_html=True)
