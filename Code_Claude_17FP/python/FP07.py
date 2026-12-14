from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.security import check_password_hash
from pymongo.errors import PyMongoError
from app_setup import app, logger, users, conversations


@app.route("/account", methods=["DELETE"])
@jwt_required()
def delete_account():
    user_id = get_jwt_identity()
    data = request.get_json(silent=True) or {}
    password = data.get("password")
    try:
        user = users.find_one({"_id": ObjectId(user_id)})
        if user is None:
            logger.warning("Delete account failed: account not found")
            return jsonify({"error": "Account not found"}), 404
        if not password or not check_password_hash(user["password"], password):
            logger.warning("Delete account failed: incorrect password")
            return jsonify({"error": "Incorrect password"}), 403
        users.delete_one({"_id": ObjectId(user_id)})
        conversations.delete_many({"user_id": user_id})
    except PyMongoError:
        logger.exception("Unexpected error while deleting the account")
        return jsonify({"error": "Internal server error"}), 500
    logger.info("Account deleted successfully")
    return jsonify({"message": "Account deleted successfully"}), 200
