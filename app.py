import json
import os
from dotenv import load_dotenv
from flask import Flask, jsonify, redirect, render_template, request, url_for
from pymongo import MongoClient

load_dotenv()

app = Flask(__name__)

MONGO_URI = os.environ.get("MONGO_URI")
if not MONGO_URI:
    raise ValueError("MONGO_URI is not set in the .env file!")

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
db = client["sample_to_delete"]
collection = db["users"]


@app.route("/api")
def api():
    with open("data.json") as file:
        data = json.load(file)
    return jsonify(data)


@app.route("/", methods=["GET", "POST"])
def home():
    error = None

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not email:
            error = "Name and email are required."
        else:
            try:
                collection.insert_one({"name": name, "email": email})
                return redirect(url_for("success"))
            except Exception as e:
                error = f"Failed to save data: {e}"

    names = []
    try:
        users = list(collection.find({}, {"_id": 0, "name": 1}))
        names = [u["name"] for u in users if "name" in u]
    except Exception as e:
        if not error:
            error = f"Failed to load names: {e}"

    return render_template("index.html", error=error, names=names)


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)