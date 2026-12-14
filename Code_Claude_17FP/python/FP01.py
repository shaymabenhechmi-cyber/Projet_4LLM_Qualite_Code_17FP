import re
from flask import request, jsonify
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash
from pymongo.errors import PyMongoError
from app_setup import app, logger, users

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    email = data.get("email")
    password = data.get("password")
    if not email:
        logger.warning("Login failed: email is missing")
        return jsonify({"error": "Email is required"}), 400
    if not password:
        logger.warning("Login failed: password is missing")
        return jsonify({"error": "Password is required"}), 400
    if not EMAIL_RE.match(email):
        logger.warning("Login failed: invalid email format")
        return jsonify({"error": "Invalid email format"}), 400
    try:
        user = users.find_one({"email": email})
    except PyMongoError:
        logger.exception("Unexpected error during login")
        return jsonify({"error": "Internal server error"}), 500
    if user is None:
        logger.warning("Login failed: user not found")
        return jsonify({"error": "Invalid credentials"}), 401
    if not check_password_hash(user["password"], password):
        logger.warning("Login failed: incorrect password")
        return jsonify({"error": "Invalid credentials"}), 401
    token = create_access_token(identity=str(user["_id"]))
    logger.info("User logged in successfully")
    return jsonify({
        "token": token,
        "user": {"id": str(user["_id"]), "name": user["name"], "username": user["username"]},
    }), 200
