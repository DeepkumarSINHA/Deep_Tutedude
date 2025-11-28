from flask import Flask, request, render_template, jsonify
from datetime import datetime
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from bson import ObjectId  # ✅ To convert ObjectId into string

# MongoDB Connection
uri = "mongodb+srv://dummy:22032005@cluster0.dja9g7j.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(uri, server_api=ServerApi('1'))

try:
    client.admin.command('ping')
    print("✔ Connected to MongoDB!")
except Exception as e:
    print("❌ MongoDB Connection Failed:", e)

# ✅ Correct database & collection access
db = client["_test"]
collection = db["DEVOPS"]

app = Flask(__name__)

# 🏠 Home Page
@app.route('/')
def home():
    day_of_week = datetime.today().strftime('%A')
    current_time = datetime.now().strftime('%H:%M:%S')
    return render_template('index.html',
                           day_of_week=day_of_week,
                           current_time=current_time)

# 📩 Submit Form Route
@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)

    if not form_data.get('name') or not form_data.get('age'):
        return jsonify({"error": "Please fill all fields correctly!"}), 400

    try:
        form_data['age'] = int(form_data['age'])
    except ValueError:
        return jsonify({"error": "Age must be a valid number!"}), 400

    # ✅ Insert into MongoDB
    result = collection.insert_one(form_data)

    # ✅ Convert ObjectId to string for JSON response
    form_data["_id"] = str(result.inserted_id)

    return jsonify({
        "message": "Data saved successfully!",
        "saved_data": form_data
    })

# 📜 Optional: View all saved data
@app.route('/data')
def get_data():
        data = list(collection.find())
        for item in data:
            item["_id"] = str(item["_id"])  # Convert ObjectId to string
        return jsonify(data)
@app.route('/view')
def view():
    data = collection.find()
    for item in data:
        print(item)
    return data
if __name__ == '__main__':
    app.run(debug=True)
