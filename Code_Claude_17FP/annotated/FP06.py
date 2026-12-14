import re
from datetime import datetime
from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash
from pymongo.errors import PyMongoError
from app_setup import app, logger, users

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
NAME_RE = re.compile(r"^[A-Za-z' -]{2,50}$")
USERNAME_RE = re.compile(r"^[A-Za-z0-9_.-]{3,30}$")


@app.route("/account", methods=["PUT"])
@jwt_required()
def edit_account():
    user_id = get_jwt_identity()  #@ A=1
    data = request.get_json(silent=True) or {}  #@ E:User
    email = data.get("email")  #@ A=1
    name = data.get("name")  #@ A=1
    username = data.get("username")  #@ A=1
    date_birth = data.get("date_birth")  #@ A=1
    password = data.get("password")  #@ A=1
    photo = data.get("photo")  #@ A=1
    if not email:  #@ A=1 D
        logger.warning("Edit account failed: email is missing")  #@ A=1 D L
        return jsonify({"error": "Email is required"}), 400  #@ A=1 D X:E/CMessage
    if not name:  #@ A=1 D
        logger.warning("Edit account failed: name is missing")  #@ A=1 D L
        return jsonify({"error": "Name is required"}), 400  #@ A=1 D X:E/CMessage
    if not username:  #@ A=1 D
        logger.warning("Edit account failed: username is missing")  #@ A=1 D L
        return jsonify({"error": "Username is required"}), 400  #@ A=1 D X:E/CMessage
    if not date_birth:  #@ A=1 D
        logger.warning("Edit account failed: date of birth is missing")  #@ A=1 D L
        return jsonify({"error": "Date of birth is required"}), 400  #@ A=1 D X:E/CMessage
    if not EMAIL_RE.match(email):  #@ A=1 D
        logger.warning("Edit account failed: invalid email format")  #@ A=1 D L
        return jsonify({"error": "Invalid email format"}), 400  #@ A=1 D X:E/CMessage
    if not NAME_RE.match(name):  #@ A=1 D
        logger.warning("Edit account failed: invalid name")  #@ A=1 D L
        return jsonify({"error": "Invalid name"}), 400  #@ A=1 D X:E/CMessage
    if not USERNAME_RE.match(username):  #@ A=1 D
        logger.warning("Edit account failed: invalid username")  #@ A=1 D L
        return jsonify({"error": "Invalid username"}), 400  #@ A=1 D X:E/CMessage
    if password and len(password) < 8:  #@ A=1 D
        logger.warning("Edit account failed: weak password")  #@ A=1 D L
        return jsonify({"error": "Password must contain at least 8 characters"}), 400  #@ A=1 D X:E/CMessage
    try:
        birth = datetime.strptime(date_birth, "%Y-%m-%d")  #@ A=1
    except ValueError:
        logger.warning("Edit account failed: invalid date of birth format")  #@ A=1 D L
        return jsonify({"error": "Invalid date of birth"}), 400  #@ A=1 D X:E/CMessage
    if birth > datetime.now():  #@ A=1 D
        logger.warning("Edit account failed: date of birth in the future")  #@ A=1 D L
        return jsonify({"error": "Invalid date of birth"}), 400  #@ A=1 D X:E/CMessage
    try:
        user = users.find_one({"_id": ObjectId(user_id)})  #@ A=1 R:User
        if user is None:  #@ D
            logger.warning("Edit account failed: account not found")  #@ A=1 D L
            return jsonify({"error": "Account not found"}), 404  #@ A=1 D X:E/CMessage
        duplicate = users.find_one({"email": email, "_id": {"$ne": ObjectId(user_id)}})  #@ A=2
        if duplicate:  #@ D
            logger.warning("Edit account failed: email already used")  #@ A=1 D L
            return jsonify({"error": "Email already registered"}), 409  #@ A=1 D X:E/CMessage
        changes = {  #@ A=5
            "email": email,
            "name": name,
            "username": username,
            "date_birth": date_birth,
            "photo": photo or user["photo"],
        }
        if password:  #@ A=1
            changes["password"] = generate_password_hash(password)  #@ A=1
        users.update_one({"_id": ObjectId(user_id)}, {"$set": changes})  #@ A=1 W:User
    except PyMongoError:
        logger.exception("Unexpected error while updating the account")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("Account updated successfully")  #@ A=1 L
    return jsonify({"message": "Account updated successfully"}), 200  #@ A=1 X:E/CMessage
