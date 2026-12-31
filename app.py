<<<<<<< HEAD
from flask import Flask, render_template


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)



=======
import os
import pymongo
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from pymongo.errors import PyMongoError

load_dotenv()

app = Flask(__name__)

MONGO_URI = os.getenv("MONGO_URI")


try:
    client = pymongo.MongoClient(MONGO_URI)
    db = client["flask_todo_app"]
    todo_collection = db["todos"]
except PyMongoError as e:
    print(f"Error connecting to MongoDB: {e}")


@app.route("/submittodoitem", methods=["POST"])

def submit_todo_item():

    try:

        data = request.get_json()

        if not data:
            return jsonify({"error": "JSON data is required"}),  400

        item_name = data.get("item_name")
        item_description  = data.get("item_description")

        if not item_name or not item_description:
            return jsonify({"error": "Item Name and Item Description are required"}), 400

        todo_item = todo_collection.insert_one({
            "item_name": item_name,
            "item_description": item_description
        })

        return jsonify({
            "message": "Todo item submitted successfully",
            "id": str(todo_item.inserted_id)
        })

    except PyMongoError as e:
        return jsonify({
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True)

>>>>>>> master_2
