from datetime import datetime
from flask import request, jsonify
from pymongo.errors import PyMongoError
from app_setup import app, logger, users, verify_external_token


@app.route("/register/external", methods=["POST"])
def register_external():
    data = request.get_json(silent=True) or {}
    provider_token = data.get("token")
    date_birth = data.get("date_birth")
    if not date_birth:
        logger.warning("External registration failed: date of birth is missing")
        return jsonify({"error": "Date of birth is required"}), 400
    try:
        birth = datetime.strptime(date_birth, "%Y-%m-%d")
    except ValueError:
        logger.warning("External registration failed: invalid date of birth format")
        return jsonify({"error": "Invalid date of birth"}), 400
    if birth > datetime.now():
        logger.warning("External registration failed: date of birth in the future")
        return jsonify({"error": "Invalid date of birth"}), 400
    try:
        profile = verify_external_token(provider_token)
    except ValueError:
        logger.warning("External registration failed: invalid provider token")
        return jsonify({"error": "External authentication failed"}), 401
    email = profile.get("email")
    try:
        duplicate = users.find_one({"email": email})
        if duplicate:
            logger.warning("External registration failed: email already registered")
            return jsonify({"error": "Email already registered"}), 409
        user = {
            "name": profile.get("name"),
            "username": email.split("@")[0],
            "email": email,
            "date_birth": date_birth,
            "photo": profile.get("photo", ""),
        }
        result = users.insert_one(user)
    except PyMongoError:
        logger.exception("Unexpected error during external registration")
        return jsonify({"error": "Internal server error"}), 500
    logger.info("User registered with external provider")
    return jsonify({
        "message": "Account created successfully",
        "user": {"id": str(result.inserted_id), "name": user["name"], "username": user["username"]},
    }), 201
