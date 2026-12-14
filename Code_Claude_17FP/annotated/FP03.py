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
    data = request.get_json(silent=True) or {}  #@ E:User
    email = data.get("email")  #@ A=1
    password = data.get("password")  #@ A=1
    date_birth = data.get("date_birth")  #@ A=1
    name = data.get("name")  #@ A=1
    username = data.get("username")  #@ A=1
    photo = data.get("photo")  #@ A=1
    if not email:  #@ A=1 D
        logger.warning("Registration failed: email is missing")  #@ A=1 D L
        return jsonify({"error": "Email is required"}), 400  #@ A=1 D X:E/CMessage
    if not password:  #@ A=1 D
        logger.warning("Registration failed: password is missing")  #@ A=1 D L
        return jsonify({"error": "Password is required"}), 400  #@ A=1 D X:E/CMessage
    if not date_birth:  #@ A=1 D
        logger.warning("Registration failed: date of birth is missing")  #@ A=1 D L
        return jsonify({"error": "Date of birth is required"}), 400  #@ A=1 D X:E/CMessage
    if not name:  #@ A=1 D
        logger.warning("Registration failed: name is missing")  #@ A=1 D L
        return jsonify({"error": "Name is required"}), 400  #@ A=1 D X:E/CMessage
    if not username:  #@ A=1 D
        logger.warning("Registration failed: username is missing")  #@ A=1 D L
        return jsonify({"error": "Username is required"}), 400  #@ A=1 D X:E/CMessage
    if not photo:  #@ A=1 D
        logger.warning("Registration failed: photo is missing")  #@ A=1 D L
        return jsonify({"error": "Photo is required"}), 400  #@ A=1 D X:E/CMessage
    if not EMAIL_RE.match(email):  #@ A=1 D
        logger.warning("Registration failed: invalid email format")  #@ A=1 D L
        return jsonify({"error": "Invalid email format"}), 400  #@ A=1 D X:E/CMessage
    if len(password) < 8:  #@ A=1 D
        logger.warning("Registration failed: weak password")  #@ A=1 D L
        return jsonify({"error": "Password must contain at least 8 characters"}), 400  #@ A=1 D X:E/CMessage
    try:
        birth = datetime.strptime(date_birth, "%Y-%m-%d")  #@ A=1
    except ValueError:
        logger.warning("Registration failed: invalid date of birth format")  #@ A=1 D L
        return jsonify({"error": "Invalid date of birth"}), 400  #@ A=1 D X:E/CMessage
    if birth > datetime.now():  #@ A=1 D
        logger.warning("Registration failed: date of birth in the future")  #@ A=1 D L
        return jsonify({"error": "Invalid date of birth"}), 400  #@ A=1 D X:E/CMessage
    if not NAME_RE.match(name):  #@ A=1 D
        logger.warning("Registration failed: invalid name")  #@ A=1 D L
        return jsonify({"error": "Invalid name"}), 400  #@ A=1 D X:E/CMessage
    if not USERNAME_RE.match(username):  #@ A=1 D
        logger.warning("Registration failed: invalid username")  #@ A=1 D L
        return jsonify({"error": "Invalid username"}), 400  #@ A=1 D X:E/CMessage
    try:
        duplicate = users.find_one({"email": email})  #@ A=1 R:User
        if duplicate:  #@ D
            logger.warning("Registration failed: email already registered")  #@ A=1 D L
            return jsonify({"error": "Email already registered"}), 409  #@ A=1 D X:E/CMessage
        user = {  #@ A=6
            "name": name,
            "username": username,
            "email": email,
            "password": generate_password_hash(password),
            "date_birth": date_birth,
            "photo": photo,
        }
        result = users.insert_one(user)  #@ W:User
    except PyMongoError:
        logger.exception("Unexpected error during registration")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("User registered successfully")  #@ A=1 L
    return jsonify({  #@ A=4 X:E/CMessage X:User
        "message": "Account created successfully",
        "user": {"id": str(result.inserted_id), "name": name, "username": username},
    }), 201
