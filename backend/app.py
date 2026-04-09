from flask import Flask, request, jsonify, send_from_directory
from connection import get_connection
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, '..', 'frontend')

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')

@app.route('/', methods=['GET'])
def serve_index():
    return send_from_directory(FRONTEND_DIR, 'index.html')

# ➤ Add Task
@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    title = data['title']
    status = data.get('status', 'pending')

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO tasks (title, status) VALUES (%s, %s)", (title, status))
    conn.commit()

    return jsonify({"message": "Task added"})

# ➤ View Tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    return jsonify(tasks)

# ➤ Update Task
@app.route('/tasks/<int:id>', methods=['PUT'])
def update_task(id):
    data = request.json
    title = data['title']
    status = data['status']

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("UPDATE tasks SET title=%s, status=%s WHERE id=%s", (title, status, id))
    conn.commit()

    return jsonify({"message": "Task updated"})

# ➤ Delete Task
@app.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id=%s", (id,))
    conn.commit()

    return jsonify({"message": "Task deleted"})


if __name__ == '__main__':
    app.run(debug=True)