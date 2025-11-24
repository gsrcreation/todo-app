import json
import os
import streamlit as st
from datetime import date

TASK_FILE = "tasks.json"

# Load tasks
def load_tasks():
    if os.path.exists(TASK_FILE) and os.path.getsize(TASK_FILE) > 0:
        with open(TASK_FILE, "r") as f:
            return json.load(f)
    return []

# Save tasks
def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

# Streamlit UI setup
st.set_page_config(page_title="To-Do App - Glass", page_icon="📝", layout="wide")

# Glassmorphism CSS
st.markdown(
    """
    <style>
    body {
      background: radial-gradient(circle at 10% 10%, rgba(58,66,86,0.9), rgba(20,23,28,1));
      color: #e9eef8;
    }
    .glass {
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.15);
      border-radius: 14px;
      padding: 14px;
      backdrop-filter: blur(6px);
      -webkit-backdrop-filter: blur(6px);
      box-shadow: 0 6px 20px rgba(2,6,23,0.6);
      margin-bottom: 12px;
    }
    .header {
      background: linear-gradient(135deg, rgba(106,17,203,0.9), rgba(37,117,252,0.9));
      padding: 18px;
      border-radius: 12px;
      color: white;
      font-size: 26px;
      font-weight: 700;
      text-align: center;
      margin-bottom: 18px;
    }
    .badge-low { background: rgba(56,189,248,0.12); color: #38bdf8; padding:4px 8px; border-radius:8px; }
    .badge-medium { background: rgba(250,204,21,0.12); color: #facc15; padding:4px 8px; border-radius:8px; }
    .badge-high { background: rgba(239,68,68,0.12); color: #ef4444; padding:4px 8px; border-radius:8px; }
    .muted { color: rgba(233,238,248,0.6); font-size:13px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Header
st.markdown('<div class="header">🧊 To-Do List App </div>', unsafe_allow_html=True)

# Load tasks
tasks = load_tasks()
completed = sum(1 for t in tasks if t.get("done"))
total = len(tasks) if len(tasks) > 0 else 1
progress = int((completed / total) * 100)

# Sidebar
with st.sidebar:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown("### 📌 Menu")
    st.write("Simple, clean glass UI.")
    st.markdown(f"**Progress:** {completed}/{len(tasks)}")
    st.progress(progress)
    st.markdown('</div>', unsafe_allow_html=True)

# Add Task
st.markdown('<div class="glass">', unsafe_allow_html=True)
st.subheader("Add New Task")

col_a, col_b = st.columns([3, 1])
with col_a:
    new_task = st.text_input("Task name", placeholder="e.g. Finish assignment")
with col_b:
    priority = st.selectbox("Priority", ["Low", "Medium", "High"])

due_date = st.date_input("Due date", date.today())
category = st.text_input("Category", placeholder="e.g. Study, Work, Personal")

if st.button("Add Task"):
    if new_task.strip():
        tasks.append({
            "task": new_task.strip(),
            "done": False,
            "priority": priority,
            "due_date": str(due_date),
            "category": category.strip()
        })
        save_tasks(tasks)
        st.success("Task added.")
        st.rerun()
    else:
        st.warning("Enter a task name.")

st.markdown('</div>', unsafe_allow_html=True)

# Task List
st.subheader(f"Tasks — Total {len(tasks)} | Completed {completed}")

if not tasks:
    st.info("No tasks yet — add one above.")
else:
    for i, t in enumerate(tasks):
        p = t.get("priority", "Low").lower()
        badge = "<span class='badge-low'>Low</span>"
        if p == "medium": badge = "<span class='badge-medium'>Medium</span>"
        if p == "high": badge = "<span class='badge-high'>High</span>"

        status = "✔ Completed" if t.get("done") else "✘ Pending"

        st.markdown('<div class="glass">', unsafe_allow_html=True)
        st.markdown(f"**{t['task']}**  —  <span class='muted'>{t.get('category','')}</span>", unsafe_allow_html=True)
        st.markdown(f"{badge} &nbsp; <span class='muted'>| Due: {t['due_date']}</span>", unsafe_allow_html=True)
        st.markdown(f"<div style='margin-top:8px;'>{status}</div>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1,1,1])
        with col1:
            if st.button("✔ Done", key=f"done_{i}"):
                tasks[i]["done"] = True
                save_tasks(tasks)
                st.rerun()
        with col2:
            if st.button("✏️ Edit", key=f"edit_{i}"):
                new_name = st.text_input("Rename task", value=t["task"], key=f"rename_{i}")
                if st.button("Save", key=f"save_{i}"):
                    tasks[i]["task"] = new_name
                    save_tasks(tasks)
                    st.rerun()
        with col3:
            if st.button("🗑 Delete", key=f"del_{i}"):
                tasks.pop(i)
                save_tasks(tasks)
                st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

# Filters
st.markdown('<div class="glass">', unsafe_allow_html=True)
st.subheader("Filters")
filter_type = st.selectbox("Show:", ["All", "Completed", "Pending", "High Priority"])

if filter_type == "Completed":
    st.write([t for t in tasks if t.get("done")])
elif filter_type == "Pending":
    st.write([t for t in tasks if not t.get("done")])
elif filter_type == "High Priority":
    st.write([t for t in tasks if t.get("priority") == "High"])
else:
    st.write(tasks)

st.markdown('</div>', unsafe_allow_html=True)
