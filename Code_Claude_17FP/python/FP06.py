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
    user_id = get_jwt_identity()
    data = request.get_json(silent=True) or {}
    email = data.get("email")
    name = data.get("name")
    username = data.get("username")
    date_birth = data.get("date_birth")
    password = data.get("password")
    photo = data.get("photo")
    if not email:
        logger.warning("Edit account failed: email is missing")
        return jsonify({"error": "Email is required"}), 400
    if not name:
        logger.warning("Edit account failed: name is missing")
        return jsonify({"error": "Name is required"}), 400
    if not username:
        logger.warning("Edit account failed: username is missing")
        return jsonify({"error": "Username is required"}), 400
    if not date_birth:
        logger.warning("Edit account failed: date of birth is missing")
        return jsonify({"error": "Date of birth is required"}), 400
    if not EMAIL_RE.match(email):
        logger.warning("Edit account failed: invalid email format")
        return jsonify({"error": "Invalid email format"}), 400
    if not NAME_RE.match(name):
        logger.warning("Edit account failed: invalid name")
        return jsonify({"error": "Invalid name"}), 400
    if not USERNAME_RE.match(username):
        logger.warning("Edit account failed: invalid username")
        return jsonify({"error": "Invalid username"}), 400
    if password and len(password) < 8:
        logger.warning("Edit account failed: weak password")
        return jsonify({"error": "Password must contain at least 8 characters"}), 400
    try:
        birth = datetime.strptime(date_birth, "%Y-%m-%d")
    except ValueError:
        logger.warning("Edit account failed: invalid date of birth format")
        return jsonify({"error": "Invalid date of birth"}), 400
    if birth > datetime.now():
        logger.warning("Edit account failed: date of birth in the future")
        return jsonify({"error": "Invalid date of birth"}), 400
    try:
        user = users.find_one({"_id": ObjectId(user_id)})
        if user is None:
            logger.warning("Edit account failed: account not found")
            return jsonify({"error": "Account not found"}), 404
        duplicate = users.find_one({"email": email, "_id": {"$ne": ObjectId(user_id)}})
        if duplicate:
            logger.warning("Edit account failed: email already used")
            return jsonify({"error": "Email already registered"}), 409
        changes = {
            "email": email,
            "name": name,
            "username": username,
            "date_birth": date_birth,
            "photo": photo or user["photo"],
        }
        if password:
            changes["password"] = generate_password_hash(password)
        users.update_one({"_id": ObjectId(user_id)}, {"$set": changes})
    except PyMongoError:
        logger.exception("Unexpected error while updating the account")
        return jsonify({"error": "Internal server error"}), 500
    logger.info("Account updated successfully")
    return jsonify({"message": "Account updated successfully"}), 200
