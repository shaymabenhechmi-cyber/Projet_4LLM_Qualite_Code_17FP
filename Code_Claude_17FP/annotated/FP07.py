from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.security import check_password_hash
from pymongo.errors import PyMongoError
from app_setup import app, logger, users, conversations


@app.route("/account", methods=["DELETE"])
@jwt_required()
def delete_account():
    user_id = get_jwt_identity()  #@ A=1
    data = request.get_json(silent=True) or {}  #@ E:User
    password = data.get("password")  #@ A=1
    try:
        user = users.find_one({"_id": ObjectId(user_id)})  #@ A=1 R:User
        if user is None:  #@ D
            logger.warning("Delete account failed: account not found")  #@ A=1 D L
            return jsonify({"error": "Account not found"}), 404  #@ A=1 D X:E/CMessage
        if not password or not check_password_hash(user["password"], password):  #@ A=1 D
            logger.warning("Delete account failed: incorrect password")  #@ A=1 D L
            return jsonify({"error": "Incorrect password"}), 403  #@ A=1 D X:E/CMessage
        users.delete_one({"_id": ObjectId(user_id)})  #@ A=1 W:User
        conversations.delete_many({"user_id": user_id})  #@ A=1 W:Conversation
    except PyMongoError:
        logger.exception("Unexpected error while deleting the account")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("Account deleted successfully")  #@ A=1 L
    return jsonify({"message": "Account deleted successfully"}), 200  #@ A=1 X:E/CMessage
