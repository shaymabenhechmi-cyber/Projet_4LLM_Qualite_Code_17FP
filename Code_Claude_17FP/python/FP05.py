from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, users


@app.route("/account", methods=["GET"])
@jwt_required()
def view_account():
    user_id = get_jwt_identity()
    try:
        user = users.find_one({"_id": ObjectId(user_id)})
    except PyMongoError:
        logger.exception("Unexpected error while reading the account")
        return jsonify({"error": "Internal server error"}), 500
    if user is None:
        logger.warning("View account failed: account not found")
        return jsonify({"error": "Account not found"}), 404
    logger.info("Account details retrieved")
    return jsonify({
        "id": str(user["_id"]),
        "name": user["name"],
        "username": user["username"],
        "email": user["email"],
        "date_birth": user["date_birth"],
        "photo": user["photo"],
    }), 200
