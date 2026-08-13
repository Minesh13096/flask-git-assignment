from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory store for demo purposes (resets on restart)
items = [
    {"id": 1, "name": "Notebook"},
    {"id": 2, "name": "Pen"},
]
next_id = 3


@app.route("/")
def home():
    """Landing page - basic welcome route."""
    return "Welcome to the Flask Versioning Demo App! Visit /about to learn more."


@app.route("/about")
def about():
    """Static info page about this project."""
    return (
        "This is a small Flask application built to demonstrate REST API "
        "endpoints and a Git branching workflow, evolving from Version 1 to Version 2."
    )


@app.route("/api/greet/<name>")
def greet(name):
    """Dynamic route - returns a personalized greeting."""
    return jsonify({"message": f"Hello, {name}! Welcome to our Flask API."})


@app.route("/api/data")
def get_data():
    """Returns a sample JSON payload, simulating a REST API data response."""
    return jsonify({
        "app": "Flask Versioning Demo",
        "version": "2.0",
        "status": "ok",
        "features": ["home", "about", "greet", "data", "items"]
    })


@app.route("/api/items", methods=["GET"])
def get_items():
    """Returns the full list of items."""
    return jsonify(items)


@app.route("/api/items", methods=["POST"])
def create_item():
    """Creates a new item from JSON body: {"name": "..."}"""
    global next_id
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    if not name:
        return jsonify({"error": "'name' field is required"}), 400
    item = {"id": next_id, "name": name}
    items.append(item)
    next_id += 1
    return jsonify(item), 201


@app.route("/api/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    """Deletes an item by id."""
    global items
    before = len(items)
    items = [i for i in items if i["id"] != item_id]
    if len(items) == before:
        return jsonify({"error": "item not found"}), 404
    return jsonify({"message": f"item {item_id} deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True)
