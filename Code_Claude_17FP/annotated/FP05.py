from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, users


@app.route("/account", methods=["GET"])
@jwt_required()
def view_account():
    user_id = get_jwt_identity()  #@ A=1 E:User
    try:
        user = users.find_one({"_id": ObjectId(user_id)})  #@ A=1 R:User
    except PyMongoError:
        logger.exception("Unexpected error while reading the account")  #@ A=1 U L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U X:E/CMessage
    if user is None:  #@ D
        logger.warning("View account failed: account not found")  #@ A=1 D L
        return jsonify({"error": "Account not found"}), 404  #@ A=1 D X:E/CMessage
    logger.info("Account details retrieved")  #@ A=1 L
    return jsonify({  #@ A=6 X:User
        "id": str(user["_id"]),
        "name": user["name"],
        "username": user["username"],
        "email": user["email"],
        "date_birth": user["date_birth"],
        "photo": user["photo"],
    }), 200
