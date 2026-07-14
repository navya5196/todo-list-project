# task_page.py - Task Management Page with Tabular Display & Search/Filter capabilities

import streamlit as st
import pandas as pd
from utils import (
    fetch_tasks,
    create_task,
    update_task,
    complete_task,
    delete_task,
    format_timestamp,
)


def render():
    st.title("📝 Task Management")

    # ------------------------------------------------------------------
    # 1. Create Task form (Expander at the top)
    # ------------------------------------------------------------------
    with st.expander("➕ Add New Task", expanded=False):
        with st.form("new_task_form", clear_on_submit=True):
            new_title = st.text_input("Task Title *", placeholder="Enter task title")
            new_desc = st.text_area("Task Description", placeholder="Enter task description (optional)")
            submitted = st.form_submit_button("Create Task", use_container_width=True)
            
            if submitted:
                if not new_title.strip():
                    st.error("Task title cannot be empty.")
                else:
                    res = create_task(new_title.strip(), new_desc.strip())
                    if "error" in res:
                        st.error(f"Error creating task: {res['error']}")
                    else:
                        st.success(f"Task '{new_title}' successfully created!")
                        st.rerun()

    st.markdown("---")

    # ------------------------------------------------------------------
    # 2. Search & Filter Controls
    # ------------------------------------------------------------------
    col_search, col_status = st.columns([2, 1])
    
    with col_search:
        search_query = st.text_input("🔍 Search Tasks", placeholder="Search by title or description...")
        
    with col_status:
        status_filter = st.selectbox("🎯 Filter by Status", ["All", "Pending", "Completed"])

    # Fetch tasks based on filter/search parameters
    tasks = fetch_tasks(status=status_filter, search=search_query)

    # ------------------------------------------------------------------
    # 3. Display Task List in a Table
    # ------------------------------------------------------------------
    st.subheader("📋 Task List")
    if not tasks:
        st.info("No tasks match the filter criteria.")
    else:
        # Build pandas DataFrame for tabular presentation
        task_data = []
        for t in tasks:
            task_data.append({
                "ID": t.get("id"),
                "Title": t.get("title"),
                "Description": t.get("description", ""),
                "Status": "✅ Completed" if t.get("status") == "Completed" else "⏳ Pending",
                "Created At": format_timestamp(t.get("created_at")),
                "Updated At": format_timestamp(t.get("updated_at")),
            })
            
        df = pd.DataFrame(task_data)
        
        # Display the table cleanly
        st.dataframe(
            df, 
            column_config={
                "ID": st.column_config.NumberColumn("ID", format="%d", width="small"),
                "Title": st.column_config.TextColumn("Title", width="medium"),
                "Description": st.column_config.TextColumn("Description", width="large"),
                "Status": st.column_config.TextColumn("Status", width="medium"),
                "Created At": st.column_config.TextColumn("Created At", width="medium"),
                "Updated At": st.column_config.TextColumn("Updated At", width="medium"),
            },
            use_container_width=True,
            hide_index=True
        )

    st.markdown("---")

    # ------------------------------------------------------------------
    # 4. Action Panel (Complete, Edit, Delete)
    # ------------------------------------------------------------------
    st.subheader("⚙️ Task Actions")
    if not tasks:
        st.caption("No tasks available to perform actions on.")
    else:
        # Create action tasks dictionary
        task_dict = {f"ID {t['id']} - {t['title']}": t for t in tasks}
        selected_task_label = st.selectbox("Select a task to modify", list(task_dict.keys()))
        selected_task = task_dict[selected_task_label]
        
        col_complete, col_edit, col_delete = st.columns([1, 1, 1])
        
        # 4a. Complete Action
        with col_complete:
            if selected_task.get("status") == "Completed":
                st.button("✔ Completed", disabled=True, use_container_width=True)
            else:
                if st.button("✔ Complete Task", use_container_width=True, type="primary"):
                    res = complete_task(selected_task["id"])
                    if "error" in res:
                        st.error(f"Error: {res['error']}")
                    else:
                        st.success(f"Task '{selected_task['title']}' completed!")
                        st.rerun()
                        
        # 4b. Delete Action
        with col_delete:
            if st.button("🗑 Delete Task", use_container_width=True):
                success = delete_task(selected_task["id"])
                if success:
                    st.success(f"Task '{selected_task['title']}' deleted successfully!")
                    st.rerun()
                else:
                    st.error("Failed to delete task.")

        # 4c. Edit Action Form (displayed when selecting Edit or as an expander below)
        with col_edit:
            show_edit_form = st.checkbox("✏️ Edit Details", value=False)
            
        if show_edit_form:
            st.markdown(f"**Editing Task #{selected_task['id']}**")
            with st.form("edit_task_form"):
                edit_title = st.text_input("Title", value=selected_task.get("title", ""))
                edit_desc = st.text_area("Description", value=selected_task.get("description", ""))
                edit_status = st.selectbox("Status", ["Pending", "Completed"], index=0 if selected_task.get("status") == "Pending" else 1)
                
                edit_submitted = st.form_submit_button("Save Changes")
                if edit_submitted:
                    if not edit_title.strip():
                        st.error("Title cannot be empty.")
                    else:
                        res = update_task(
                            selected_task["id"], 
                            title=edit_title.strip(), 
                            description=edit_desc.strip(),
                            status=edit_status
                        )
                        if "error" in res:
                            st.error(f"Error: {res['error']}")
                        else:
                            st.success("Changes saved successfully!")
                            st.rerun()
