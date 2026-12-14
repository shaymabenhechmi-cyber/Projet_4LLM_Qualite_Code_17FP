import re
from datetime import datetime
from flask import request, jsonify
from werkzeug.security import generate_password_hash
from pymongo.errors import PyMongoError
from app_setup import app, logger, users

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
NAME_RE = re.compile(r"^[A-Za-z' -]{2,50}$")
USERNAME_RE = re.compile(r"^[A-Za-z0-9_.-]{3,30}$")


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    email = data.get("email")
    password = data.get("password")
    date_birth = data.get("date_birth")
    name = data.get("name")
    username = data.get("username")
    photo = data.get("photo")
    if not email:
        logger.warning("Registration failed: email is missing")
        return jsonify({"error": "Email is required"}), 400
    if not password:
        logger.warning("Registration failed: password is missing")
        return jsonify({"error": "Password is required"}), 400
    if not date_birth:
        logger.warning("Registration failed: date of birth is missing")
        return jsonify({"error": "Date of birth is required"}), 400
    if not name:
        logger.warning("Registration failed: name is missing")
        return jsonify({"error": "Name is required"}), 400
    if not username:
        logger.warning("Registration failed: username is missing")
        return jsonify({"error": "Username is required"}), 400
    if not photo:
        logger.warning("Registration failed: photo is missing")
        return jsonify({"error": "Photo is required"}), 400
    if not EMAIL_RE.match(email):
        logger.warning("Registration failed: invalid email format")
        return jsonify({"error": "Invalid email format"}), 400
    if len(password) < 8:
        logger.warning("Registration failed: weak password")
        return jsonify({"error": "Password must contain at least 8 characters"}), 400
    try:
        birth = datetime.strptime(date_birth, "%Y-%m-%d")
    except ValueError:
        logger.warning("Registration failed: invalid date of birth format")
        return jsonify({"error": "Invalid date of birth"}), 400
    if birth > datetime.now():
        logger.warning("Registration failed: date of birth in the future")
        return jsonify({"error": "Invalid date of birth"}), 400
    if not NAME_RE.match(name):
        logger.warning("Registration failed: invalid name")
        return jsonify({"error": "Invalid name"}), 400
    if not USERNAME_RE.match(username):
        logger.warning("Registration failed: invalid username")
        return jsonify({"error": "Invalid username"}), 400
    try:
        duplicate = users.find_one({"email": email})
        if duplicate:
            logger.warning("Registration failed: email already registered")
            return jsonify({"error": "Email already registered"}), 409
        user = {
            "name": name,
            "username": username,
            "email": email,
            "password": generate_password_hash(password),
            "date_birth": date_birth,
            "photo": photo,
        }
        result = users.insert_one(user)
    except PyMongoError:
        logger.exception("Unexpected error during registration")
        return jsonify({"error": "Internal server error"}), 500
    logger.info("User registered successfully")
    return jsonify({
        "message": "Account created successfully",
        "user": {"id": str(result.inserted_id), "name": name, "username": username},
    }), 201
