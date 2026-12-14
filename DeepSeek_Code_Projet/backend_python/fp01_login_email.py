from flask import Flask, request, jsonify
import hashlib

app = Flask(__name__)
USERS_DB = {"test@mail.com": hashlib.sha256(b"pass123").hexdigest()}

@app.route("/login/email", methods=["POST"])
def login_email():
    data = request.get_json() or {}
    email = data.get("email", "").strip()
    password = data.get("password", "")
    if not email:
        return jsonify({"error": "Email missing"}), 400
    if not password:
        return jsonify({"error": "Password missing"}), 400
    if "@" not in email:
        return jsonify({"error": "Email invalid"}), 400
    if email not in USERS_DB:
        return jsonify({"error": "User not found"}), 404
    if hashlib.sha256(password.encode()).hexdigest() != USERS_DB[email]:
        return jsonify({"error": "Incorrect password"}), 401
    return jsonify({"message": "User Login Successed", "token": "fake-jwt-token"}), 200
