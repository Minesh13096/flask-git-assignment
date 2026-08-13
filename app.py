from flask import Flask, jsonify

app = Flask(__name__)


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


if __name__ == "__main__":
    app.run(debug=True)
