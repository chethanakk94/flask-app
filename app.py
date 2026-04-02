from flask import Flask, render_template, request, jsonify
import datetime
import platform

app = Flask(__name__)

tasks = []
task_id_counter = 1


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/info")
def system_info():
    return jsonify({
        "python_version": platform.python_version(),
        "platform": platform.system(),
        "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "app": "Flask Docker Demo"
    })


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


@app.route("/api/tasks", methods=["POST"])
def add_task():
    global task_id_counter
    data = request.get_json()
    if not data or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400
    task = {
        "id": task_id_counter,
        "title": data["title"],
        "done": False,
        "created_at": datetime.datetime.now().strftime("%H:%M:%S")
    }
    tasks.append(task)
    task_id_counter += 1
    return jsonify(task), 201


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return jsonify({"message": "Deleted"})


@app.route("/api/tasks/<int:task_id>/toggle", methods=["PATCH"])
def toggle_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            return jsonify(task)
    return jsonify({"error": "Not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
