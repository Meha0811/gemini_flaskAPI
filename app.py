from flask import Flask, jsonify, request
from database.db import db, init_db
from sqlalchemy import text
from chatbot import process_user_request

app = Flask(__name__)

# Initialize DB from config
init_db(app)

@app.route("/ping")
def ping():
    return jsonify({"message": "Task API is running! 🚀"})

@app.route("/test-db")
def test_db():
    try:
        result = db.session.execute(text("SELECT 1")).scalar()
        return jsonify({"db_status": "connected", "result": result})
    except Exception as e:
        return jsonify({"db_status": "error", "error": str(e)}), 500

# Example: Add a simple Task route
@app.route("/tasks", methods=["GET"])
def get_tasks():
    try:
        result = db.session.execute(text("SELECT * FROM task")).mappings().all()
        return jsonify([dict(row) for row in result])
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    result = process_user_request(user_input)
    return jsonify(result)
    
if __name__ == "__main__":
    app.run(debug=True)
