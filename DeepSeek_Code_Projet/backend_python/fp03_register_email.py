from flask import Flask, request, jsonify
import hashlib, re

app = Flask(__name__)
USERS_DB = {}

@app.route("/register/email", methods=["POST"])
def register_email():
    d = request.get_json() or {}
    required = ["email","password","date_birth","name","username","photo"]
    for field in required:
        if not d.get(field):
            return jsonify({"error": f"{field} missing diagnosis"}), 400
    if not re.match(r"^[^@]+@[^@]+\.[^@]+$", d["email"]):
        return jsonify({"error": "Invalid email diagnosis"}), 400
    if d["email"] in USERS_DB:
        return jsonify({"error": "Duplicate email diagnosis"}), 409
    if len(d["password"]) < 8:
        return jsonify({"error": "Weak password diagnosis"}), 400
    if d["password"] != d.get("confirm_password", d["password"]):
        return jsonify({"error": "Invalid confirmation password"}), 400
    USERS_DB[d["email"]] = hashlib.sha256(d["password"].encode()).hexdigest()
    return jsonify({"message": "Register Successful"}), 201
