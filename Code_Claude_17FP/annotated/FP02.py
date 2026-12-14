from flask import request, jsonify
from flask_jwt_extended import create_access_token
from pymongo.errors import PyMongoError
from app_setup import app, logger, users, verify_external_token


@app.route("/login/external", methods=["POST"])
def login_external():
    data = request.get_json(silent=True) or {}  #@ E:User
    provider_token = data.get("token")
    try:
        profile = verify_external_token(provider_token)  #@ X:User@provider E:User@provider
    except ValueError:
        logger.warning("External login failed: invalid provider token")  #@ A=1 D L
        return jsonify({"error": "External authentication failed"}), 401  #@ A=1 D X:E/CMessage
    email = profile.get("email")  #@ A=1
    try:
        user = users.find_one({"email": email})  #@ A=1 R:User
    except PyMongoError:
        logger.exception("Unexpected error during external login")  #@ A=1 U L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U X:E/CMessage
    if user is None:  #@ D
        logger.warning("External login failed: account not registered")  #@ A=1 D L
        return jsonify({"error": "User not found"}), 404  #@ A=1 D X:E/CMessage
    token = create_access_token(identity=str(user["_id"]))  #@ A=1
    logger.info("User logged in with external provider")  #@ A=1 L
    return jsonify({  #@ A=3 X:User
        "token": token,
        "user": {"id": str(user["_id"]), "name": user["name"], "username": user["username"]},
    }), 200
