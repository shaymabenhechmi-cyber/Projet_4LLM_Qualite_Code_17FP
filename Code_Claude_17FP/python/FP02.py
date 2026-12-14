from flask import request, jsonify
from flask_jwt_extended import create_access_token
from pymongo.errors import PyMongoError
from app_setup import app, logger, users, verify_external_token


@app.route("/login/external", methods=["POST"])
def login_external():
    data = request.get_json(silent=True) or {}
    provider_token = data.get("token")
    try:
        profile = verify_external_token(provider_token)
    except ValueError:
        logger.warning("External login failed: invalid provider token")
        return jsonify({"error": "External authentication failed"}), 401
    email = profile.get("email")
    try:
        user = users.find_one({"email": email})
    except PyMongoError:
        logger.exception("Unexpected error during external login")
        return jsonify({"error": "Internal server error"}), 500
    if user is None:
        logger.warning("External login failed: account not registered")
        return jsonify({"error": "User not found"}), 404
    token = create_access_token(identity=str(user["_id"]))
    logger.info("User logged in with external provider")
    return jsonify({
        "token": token,
        "user": {"id": str(user["_id"]), "name": user["name"], "username": user["username"]},
    }), 200
