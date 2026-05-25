import streamlit as st
from datetime import datetime, time
from Task_Management.database import init_db, get_db
from Task_Management.models import Task, TaskSource
import pytz

# Initialize the database
init_db()

st.set_page_config(layout="wide", page_title="PM Task Manager")

# Function to determine priority rank
def get_priority_rank(source: TaskSource, is_weekly_repeat: bool):
    if source == TaskSource.MANAGER:
        return 1
    elif is_weekly_repeat:
        return 2
    else: # Colleague
        return 3

# --- Task Input Form ---
st.header("Add New Task")
with st.form("task_form", clear_on_submit=True):
    task_description = st.text_area("Task Brief", help="e.g., 'Reply to email about project Alpha', 'Update Q3 deck'")
    task_source = st.radio("Who gave the task?", options=[TaskSource.MANAGER.value, TaskSource.COLLEAGUE.value], index=0)
    is_weekly_repeat = st.checkbox("Is this a weekly repeating task?")
    
    due_time = None
    due_time_str = None
    if is_weekly_repeat:
        due_time = st.time_input("What time does this repeat weekly?", value=datetime.now(pytz.utc).time())
        due_time_str = due_time.strftime("%H:%M")

    submitted = st.form_submit_button("Add Task")

    if submitted:
        if task_description.strip() == "":
            st.error("Task brief cannot be empty.")
        else:
            db = next(get_db())
            source_enum = TaskSource.MANAGER if task_source == TaskSource.MANAGER.value else TaskSource.COLLEAGUE
            priority_rank = get_priority_rank(source_enum, is_weekly_repeat)

            # If it's a weekly repeat and not explicitly from Manager, its source is WEEKLY_REPEAT
            if is_weekly_repeat and source_enum != TaskSource.MANAGER:
                source_enum = TaskSource.WEEKLY_REPEAT
                
            new_task = Task(
                description=task_description,
                source=source_enum,
                priority_rank=priority_rank,
                is_weekly_repeat=is_weekly_repeat,
                due_time_str=due_time_str
            )
            db.add(new_task)
            db.commit()
            db.refresh(new_task)
            st.success("Task added successfully!")

st.markdown("---")

# --- Task Display ---
st.header("Your Priority Tasks")

db = next(get_db())
all_tasks = db.query(Task).order_by(Task.priority_rank, Task.created_at).all()

# Separate completed and uncompleted tasks
uncompleted_tasks = [task for task in all_tasks if not task.completed]
completed_tasks = [task for task in all_tasks if task.completed]

if not uncompleted_tasks and not completed_tasks:
    st.info("No tasks added yet!")
else:
    for task in uncompleted_tasks:
        col1, col2, col3, col4, col5 = st.columns([0.05, 0.4, 0.15, 0.2, 0.1])
        with col1:
            st.checkbox("", key=f"complete_{task.id}", on_change=lambda t=task: (setattr(t, 'completed', True), db.add(t), db.commit(), st.rerun()))
        with col2:
            st.markdown(f"**{task.description}**")
        with col3:
            st.write(task.source.value)
        with col4:
            if task.is_weekly_repeat and task.due_time_str:
                st.write(f"Weekly by {task.due_time_str}")
            else:
                st.write(f"Created: {task.created_at.strftime('%Y-%m-%d %H:%M')}")
        with col5:
            if st.button("Delete", key=f"delete_{task.id}"):
                db.delete(task)
                db.commit()
                st.rerun()

    if completed_tasks:
        st.subheader("Completed Tasks")
        with st.expander("Show/Hide Completed Tasks"):
            for task in completed_tasks:
                col1, col2, col3, col4, col5 = st.columns([0.05, 0.4, 0.15, 0.2, 0.1])
                with col1:
                    st.checkbox("", value=True, key=f"uncomplete_{task.id}", on_change=lambda t=task: (setattr(t, 'completed', False), db.add(t), db.commit(), st.rerun()))
                with col2:
                    st.markdown(f"<del>{task.description}</del>", unsafe_allow_html=True)
                with col3:
                    st.write(task.source.value)
                with col4:
                    if task.is_weekly_repeat and task.due_time_str:
                        st.write(f"Weekly by {task.due_time_str}")
                    else:
                        st.write(f"Completed: {task.created_at.strftime('%Y-%m-%d %H:%M')}")
                with col5:
                    if st.button("Delete", key=f"delete_completed_{task.id}"):
                        db.delete(task)
                        db.commit()
                        st.rerun()

db.close()
