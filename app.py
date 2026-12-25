from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv
import json
import os

load_dotenv()

app = Flask(__name__)

client = MongoClient(
    os.environ["MONGO_URI"],
    serverSelectionTimeoutMS=5000
)

db = client["tutedude_db"]
collection = db["students"]


# JSON API
@app.route("/api")
def get_data():
    with open("data.json", "r") as file:
        data = json.load(file)

    return jsonify(data)


# Student registration
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        course = request.form.get("course", "").strip()

        if not name or not email or not course:
            return render_template(
                "index.html",
                error="All fields are required."
            )

        try:
            collection.insert_one({
                "name": name,
                "email": email,
                "course": course
            })

            return redirect(url_for("success"))

        except PyMongoError:
            return render_template(
                "index.html",
                error="Database submission failed. Please try again."
            )

    return render_template("index.html")


# To-Do frontend
@app.route("/todo")
def todo():
    return render_template("todo.html")


# To-Do backend
@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():

    item_name = request.form.get("itemName", "").strip()
    item_description = request.form.get("itemDescription", "").strip()

    if not item_name or not item_description:
        return jsonify({"error": "All fields are required"}), 400

    try:
        db["todo_items"].insert_one({
            "itemName": item_name,
            "itemDescription": item_description
        })

        return redirect(url_for("success"))

    except PyMongoError:
        return jsonify({"error": "Database insertion failed"}), 500


# Success page
@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)
