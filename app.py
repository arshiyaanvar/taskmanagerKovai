import streamlit as st
import json
import os

# -------------------------------
# FILE HANDLING
# -------------------------------
TASK_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    with open(TASK_FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# -------------------------------
# SESSION STATE INIT
# -------------------------------
if "user" not in st.session_state:
    st.session_state.user = None

if "task_title" not in st.session_state:
    st.session_state.task_title = ""

if "priority" not in st.session_state:
    st.session_state.priority = "High"

if "clear_form" not in st.session_state:
    st.session_state.clear_form = False

if "message" not in st.session_state:
    st.session_state.message = None

if "active_tab" not in st.session_state:
    st.session_state.active_tab = "create"

# -------------------------------
# LOGIN
# -------------------------------
def login():
    st.title("🔐 TaskManager Kovai")

    st.write("Sign in using your Google account")

    email = st.text_input("Google Email")

    if st.button("Continue with Google"):
        if email and "@gmail.com" in email:
            st.session_state.user = email
            st.session_state.message = f"✅ Logged in as {email}"
            st.rerun()
        else:
            st.error("Enter a valid Gmail address")

# -------------------------------
# MAIN APP
# -------------------------------
def main_app():
    st.title("📝 TaskManagerKovai")

    # SHOW MESSAGE
    if st.session_state.message:
        st.success(st.session_state.message)
        st.session_state.message = None

    # Logout
    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()

    st.write(f"Logged in as: {st.session_state.user}")

    tasks = load_tasks()

    # -------------------------------
    # TAB SELECTOR (FIXED UX)
    # -------------------------------
    selected_tab = st.radio(
        "Navigation",
        ["➕ Create Task", "📋 View Tasks"],
        horizontal=True,
        index=0 if st.session_state.active_tab == "create" else 1
    )

    # -------------------------------
    # CREATE TASK
    # -------------------------------
    if selected_tab == "➕ Create Task":
        st.session_state.active_tab = "create"

        st.subheader("Create a New Task")

        # CLEAR FORM BEFORE RENDER
        if st.session_state.clear_form:
            st.session_state.task_title = ""
            st.session_state.priority = "High"
            st.session_state.clear_form = False

        task_title = st.text_input("Task Title", key="task_title")

        priority = st.selectbox(
            "Priority",
            ["High", "Medium", "Low"],
            key="priority"
        )

        if st.button("Add Task"):
            if task_title:
                new_task = {
                    "user": st.session_state.user,
                    "title": task_title,
                    "status": "Planned",
                    "priority": priority
                }
                tasks.append(new_task)
                save_tasks(tasks)

                st.session_state.message = "✅ Task added successfully!"
                st.session_state.clear_form = True
                st.session_state.active_tab = "create"
                st.rerun()
            else:
                st.warning("Please enter task title")

    # -------------------------------
    # VIEW TASKS
    # -------------------------------
    elif selected_tab == "📋 View Tasks":
        st.session_state.active_tab = "view"

        st.subheader("Your Tasks")

        # SORT BY PRIORITY
        priority_order = {"High": 1, "Medium": 2, "Low": 3}

        user_tasks = sorted(
            [t for t in tasks if t["user"] == st.session_state.user],
            key=lambda x: priority_order.get(x.get("priority", "Low"), 3)
        )

        if not user_tasks:
            st.info("No tasks yet")
        else:
            for i, task in enumerate(user_tasks):

                # COLORS
                if task.get("priority") == "High":
                    color = "#ff0000"
                elif task.get("priority") == "Medium":
                    color = "#ff8c00"
                else:
                    color = "#ffd700"

                # DISPLAY
                if task["status"] == "Complete":
                    task_display = f"<s style='color:green'>{task['title']}</s>"
                else:
                    task_display = f"<span style='color:{color}; font-weight:bold'>{task['title']}</span>"

                st.markdown(task_display, unsafe_allow_html=True)

                st.write(f"Priority: {task.get('priority', 'N/A')}")
                st.write(f"Status: {task['status']}")

                new_status = st.selectbox(
                    "Update Status",
                    ["Planned", "In Progress", "Complete"],
                    index=["Planned", "In Progress", "Complete"].index(task["status"]),
                    key=f"status_{i}"
                )

                col1, col2 = st.columns(2)

                # UPDATE
                with col1:
                    if st.button("Update", key=f"update_{i}"):
                        for t in tasks:
                            if (
                                t["user"] == task["user"]
                                and t["title"] == task["title"]
                                and t["status"] == task["status"]
                            ):
                                t["status"] = new_status

                        save_tasks(tasks)
                        st.session_state.message = "✅ Status updated!"
                        st.session_state.active_tab = "view"
                        st.rerun()

                # DELETE
                with col2:
                    if st.button("Delete", key=f"delete_{i}"):
                        st.session_state[f"confirm_delete_{i}"] = True

                # CONFIRM DELETE
                if st.session_state.get(f"confirm_delete_{i}", False):
                    st.warning("Are you sure you want to delete this task?")

                    col_yes, col_no = st.columns(2)

                    with col_yes:
                        if st.button("Yes, Delete", key=f"yes_{i}"):
                            tasks = [
                                t for t in tasks
                                if not (
                                    t["user"] == task["user"]
                                    and t["title"] == task["title"]
                                    and t["status"] == task["status"]
                                )
                            ]
                            save_tasks(tasks)
                            st.session_state.message = "🗑️ Task deleted successfully!"
                            st.session_state.active_tab = "view"
                            st.rerun()

                    with col_no:
                        if st.button("Cancel", key=f"no_{i}"):
                            st.session_state[f"confirm_delete_{i}"] = False
                            st.session_state.active_tab = "view"
                            st.rerun()

                st.write("---")

# -------------------------------
# ROUTING
# -------------------------------
if st.session_state.user is None:
    login()
else:
    main_app()