import flask

app = flask.Flask(__name__, static_folder="public", static_url_path="")

tasks = []
next_id = 1


@app.get("/")
def index():
    return flask.send_from_directory("public", "index.html")


# List tasks
@app.get("/api/tasks")
def list_tasks():
    return flask.jsonify(tasks)


# Add a task
@app.post("/api/tasks")
def add_task():
    global next_id
    data = flask.request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    if not title:
        return flask.jsonify({"error": "Title is required"}), 400
    task = {"id": next_id, "title": title, "done": False}
    next_id += 1
    tasks.append(task)
    return flask.jsonify(task), 201


# Toggle complete
@app.patch("/api/tasks/<int:task_id>")
def toggle_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            return flask.jsonify(task)
    return flask.jsonify({"error": "Not found"}), 404


# Delete a task
@app.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)