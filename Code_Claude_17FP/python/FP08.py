from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations


@app.route("/conversations", methods=["GET"])
@jwt_required()
def view_history():
    user_id = get_jwt_identity()
    try:
        cursor = conversations.find({"user_id": user_id}).sort("updated_at", -1)
    except PyMongoError:
        logger.exception("Unexpected error while reading the history")
        return jsonify({"error": "Internal server error"}), 500
    history = []
    for conversation in cursor:
        history.append({
            "id": str(conversation["_id"]),
            "title": conversation["title"],
            "updated_at": conversation["updated_at"].isoformat(),
        })
    if not history:
        logger.info("No conversation found in the history")
    logger.info("Conversation history retrieved")
    return jsonify({"conversations": history}), 200
