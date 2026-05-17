# ✅ Task Manager REST API

A fully functional REST API built with Python & Flask. Supports full CRUD with filtering by status and priority.

## 🚀 Features

- ✅ Create, Read, Update, Delete tasks
- 🔍 Filter tasks by `status` or `priority`
- 🆔 UUID-based task IDs
- ⏱️ Auto timestamps (`created_at`, `updated_at`)
- 🛡️ Error handling with descriptive JSON responses

## 🛠️ Tech Stack

- Python 3.8+
- Flask

## 📦 Setup

```bash
git clone https://github.com/YOUR_USERNAME/task-manager-api.git
cd task-manager-api
pip install flask
python app.py
```

API runs at `http://localhost:5000`

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | List all tasks |
| GET | `/tasks?status=pending` | Filter by status |
| GET | `/tasks?priority=high` | Filter by priority |
| GET | `/tasks/:id` | Get single task |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/:id` | Update a task |
| DELETE | `/tasks/:id` | Delete a task |

## 📝 Example Request

```bash
# Create a task
curl -X POST http://localhost:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Flask", "priority": "high"}'

# Get all pending tasks
curl http://localhost:5000/tasks?status=pending
```

## 📁 Project Structure

```
task-manager-api/
├── app.py          # Main Flask application
└── README.md
```

## 🔮 Extend It

- Add SQLite with SQLAlchemy
- Add JWT authentication
- Deploy to Railway or Render

## 📄 License

MIT
