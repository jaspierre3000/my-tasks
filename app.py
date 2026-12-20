import os
import uuid

from azure.cosmos import CosmosClient, PartitionKey
from azure.cosmos.exceptions import CosmosResourceNotFoundError
from dotenv import load_dotenv
from flask import Flask, jsonify, request, send_from_directory

load_dotenv()  # reads .env locally; on Azure the app settings are used

client = CosmosClient(os.environ["COSMOS_ENDPOINT"], credential=os.environ["COSMOS_KEY"])
database = client.create_database_if_not_exists("tasksdb")
container = database.create_container_if_not_exists(
    id="tasks", partition_key=PartitionKey(path="/id")
)

app = Flask(__name__, static_folder="public", static_url_path="")


def clean(item):
    """Return only the fields the front end needs."""
    return {"id": item["id"], "title": item["title"], "done": item["done"]}


@app.get("/")
def index():
    return send_from_directory("public", "index.html")


# List tasks
@app.get("/api/tasks")
def list_tasks():
    items = container.query_items(
        query="SELECT * FROM c ORDER BY c._ts",
        enable_cross_partition_query=True,
    )
    return jsonify([clean(i) for i in items])


# Add a task
@app.post("/api/tasks")
def add_task():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400
    task = {"id": str(uuid.uuid4()), "title": title, "done": False}
    container.create_item(task)
    return jsonify(clean(task)), 201


# Toggle complete
@app.patch("/api/tasks/<task_id>")
def toggle_task(task_id):
    try:
        task = container.read_item(item=task_id, partition_key=task_id)
    except CosmosResourceNotFoundError:
        return jsonify({"error": "Not found"}), 404
    task["done"] = not task["done"]
    container.replace_item(item=task_id, body=task)
    return jsonify(clean(task))


# Delete a task
@app.delete("/api/tasks/<task_id>")
def delete_task(task_id):
    try:
        container.delete_item(item=task_id, partition_key=task_id)
    except CosmosResourceNotFoundError:
        pass
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)