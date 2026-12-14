from datetime import datetime
from flask import request, jsonify
from pymongo.errors import PyMongoError
from app_setup import app, logger, users, verify_external_token


@app.route("/register/external", methods=["POST"])
def register_external():
    data = request.get_json(silent=True) or {}  #@ E:User
    provider_token = data.get("token")
    date_birth = data.get("date_birth")  #@ A=1
    if not date_birth:  #@ A=1 D
        logger.warning("External registration failed: date of birth is missing")  #@ A=1 D L
        return jsonify({"error": "Date of birth is required"}), 400  #@ A=1 D X:E/CMessage
    try:
        birth = datetime.strptime(date_birth, "%Y-%m-%d")  #@ A=1
    except ValueError:
        logger.warning("External registration failed: invalid date of birth format")  #@ A=1 D L
        return jsonify({"error": "Invalid date of birth"}), 400  #@ A=1 D X:E/CMessage
    if birth > datetime.now():  #@ A=1 D
        logger.warning("External registration failed: date of birth in the future")  #@ A=1 D L
        return jsonify({"error": "Invalid date of birth"}), 400  #@ A=1 D X:E/CMessage
    try:
        profile = verify_external_token(provider_token)  #@ X:User@provider E:User@provider
    except ValueError:
        logger.warning("External registration failed: invalid provider token")  #@ A=1 D L
        return jsonify({"error": "External authentication failed"}), 401  #@ A=1 D X:E/CMessage
    email = profile.get("email")  #@ A=1
    try:
        duplicate = users.find_one({"email": email})  #@ A=1 R:User
        if duplicate:  #@ D
            logger.warning("External registration failed: email already registered")  #@ A=1 D L
            return jsonify({"error": "Email already registered"}), 409  #@ A=1 D X:E/CMessage
        user = {  #@ A=5
            "name": profile.get("name"),
            "username": email.split("@")[0],
            "email": email,
            "date_birth": date_birth,
            "photo": profile.get("photo", ""),
        }
        result = users.insert_one(user)  #@ W:User
    except PyMongoError:
        logger.exception("Unexpected error during external registration")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("User registered with external provider")  #@ A=1 L
    return jsonify({  #@ A=4 X:E/CMessage X:User
        "message": "Account created successfully",
        "user": {"id": str(result.inserted_id), "name": user["name"], "username": user["username"]},
    }), 201
