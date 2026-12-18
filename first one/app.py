
from flask import Flask, request, jsonify, send_from_directory
import sqlite3

app = Flask(__name__)

DATABASE = "tasks.db"


# Create database and table
def create_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Connect to the database
def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Open the website
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


# Serve CSS and JavaScript
@app.route("/<path:filename>")
def files(filename):
    if filename in ["style.css", "script.js"]:
        return send_from_directory(".", filename)
    return "Not found", 404


# Get all tasks
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    connection = get_connection()

    tasks = connection.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return jsonify([dict(task) for task in tasks])


# Add a task
@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json()

    title = data.get("title", "").strip()

    if not title:
        return jsonify({"error": "Task cannot be empty"}), 400

    connection = get_connection()

    cursor = connection.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (title,)
    )

    connection.commit()
    task_id = cursor.lastrowid
    connection.close()

    return jsonify({"id": task_id, "title": title}), 201


# Delete a task
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()
    deleted = cursor.rowcount
    connection.close()

    if deleted == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task deleted"})


if __name__ == "__main__":
    create_database()
    app.run(host="127.0.0.1", port=5000, debug=False)
