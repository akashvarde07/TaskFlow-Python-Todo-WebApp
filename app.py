from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4)

@app.route("/")
def index():
    tasks = load_tasks()
    total = len(tasks)
    completed = sum(1 for t in tasks if t.get("completed"))
    pending = total - completed
    return render_template("index.html", tasks=tasks, total=total,
                           completed=completed, pending=pending)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    priority = request.form.get("priority", "Medium")
    due_date = request.form.get("due_date", "")
    category = request.form.get("category", "General")

    if title:
        tasks = load_tasks()
        new_id = max([t.get("id", 0) for t in tasks], default=0) + 1
        tasks.append({
            "id": new_id,
            "title": title,
            "priority": priority,
            "due_date": due_date,
            "category": category,
            "completed": False,
            "created_at": datetime.now().strftime("%d %b %Y, %I:%M %p")
        })
        save_tasks(tasks)
    return redirect(url_for("index"))

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task.get("id") == task_id:
            task["completed"] = not task.get("completed", False)
            break
    save_tasks(tasks)
    return jsonify({"success": True})

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    tasks = [t for t in load_tasks() if t.get("id") != task_id]
    save_tasks(tasks)
    return jsonify({"success": True})

@app.route("/clear-completed", methods=["POST"])
def clear_completed():
    tasks = [t for t in load_tasks() if not t.get("completed", False)]
    save_tasks(tasks)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
