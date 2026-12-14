import re
from flask import request, jsonify
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash
from pymongo.errors import PyMongoError
from app_setup import app, logger, users

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}  #@ E:User
    email = data.get("email")  #@ A=1
    password = data.get("password")  #@ A=1
    if not email:  #@ A=1 D
        logger.warning("Login failed: email is missing")  #@ A=1 D L
        return jsonify({"error": "Email is required"}), 400  #@ A=1 D X:E/CMessage
    if not password:  #@ A=1 D
        logger.warning("Login failed: password is missing")  #@ A=1 D L
        return jsonify({"error": "Password is required"}), 400  #@ A=1 D X:E/CMessage
    if not EMAIL_RE.match(email):  #@ A=1 D
        logger.warning("Login failed: invalid email format")  #@ A=1 D L
        return jsonify({"error": "Invalid email format"}), 400  #@ A=1 D X:E/CMessage
    try:
        user = users.find_one({"email": email})  #@ A=1 R:User
    except PyMongoError:
        logger.exception("Unexpected error during login")  #@ A=1 U L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U X:E/CMessage
    if user is None:  #@ D
        logger.warning("Login failed: user not found")  #@ A=1 D L
        return jsonify({"error": "Invalid credentials"}), 401  #@ A=1 D X:E/CMessage
    if not check_password_hash(user["password"], password):  #@ A=1 D
        logger.warning("Login failed: incorrect password")  #@ A=1 D L
        return jsonify({"error": "Invalid credentials"}), 401  #@ A=1 D X:E/CMessage
    token = create_access_token(identity=str(user["_id"]))  #@ A=1
    logger.info("User logged in successfully")  #@ A=1 L
    return jsonify({  #@ A=3 X:User
        "token": token,
        "user": {"id": str(user["_id"]), "name": user["name"], "username": user["username"]},
    }), 200
