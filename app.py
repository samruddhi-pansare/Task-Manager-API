"""
Task Manager REST API — Built with Flask
Run: pip install flask && python app.py
"""

from flask import Flask, jsonify, request, abort
from datetime import datetime
import uuid

app = Flask(__name__)

# In-memory store (replace with SQLite/PostgreSQL for production)
tasks = {}


def make_task(title, description="", priority="medium", due_date=None):
    return {
        "id": str(uuid.uuid4()),
        "title": title,
        "description": description,
        "priority": priority,       # low | medium | high
        "status": "pending",        # pending | in_progress | done
        "due_date": due_date,
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat(),
    }


# ── GET all tasks ──────────────────────────────────────────────────────────────
@app.route("/tasks", methods=["GET"])
def get_tasks():
    status_filter = request.args.get("status")
    priority_filter = request.args.get("priority")
    result = list(tasks.values())

    if status_filter:
        result = [t for t in result if t["status"] == status_filter]
    if priority_filter:
        result = [t for t in result if t["priority"] == priority_filter]

    return jsonify({"count": len(result), "tasks": result}), 200


# ── GET single task ────────────────────────────────────────────────────────────
@app.route("/tasks/<task_id>", methods=["GET"])
def get_task(task_id):
    task = tasks.get(task_id)
    if not task:
        abort(404, description="Task not found")
    return jsonify(task), 200


# ── POST create task ───────────────────────────────────────────────────────────
@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data or not data.get("title"):
        abort(400, description="'title' is required")

    task = make_task(
        title=data["title"],
        description=data.get("description", ""),
        priority=data.get("priority", "medium"),
        due_date=data.get("due_date"),
    )
    tasks[task["id"]] = task
    return jsonify(task), 201


# ── PUT update task ────────────────────────────────────────────────────────────
@app.route("/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    task = tasks.get(task_id)
    if not task:
        abort(404, description="Task not found")

    data = request.get_json() or {}
    allowed = ["title", "description", "priority", "status", "due_date"]
    for field in allowed:
        if field in data:
            task[field] = data[field]

    task["updated_at"] = datetime.utcnow().isoformat()
    return jsonify(task), 200


# ── DELETE task ────────────────────────────────────────────────────────────────
@app.route("/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = tasks.pop(task_id, None)
    if not task:
        abort(404, description="Task not found")
    return jsonify({"message": "Task deleted", "id": task_id}), 200


# ── Error handlers ─────────────────────────────────────────────────────────────
@app.errorhandler(400)
@app.errorhandler(404)
def handle_error(e):
    return jsonify({"error": str(e.description)}), e.code


if __name__ == "__main__":
    # Seed some demo data
    demo = make_task("Build GitHub portfolio", "Add 5 cool projects", "high")
    tasks[demo["id"]] = demo
    print("🚀 Task API running on http://localhost:5000")
    app.run(debug=True)
