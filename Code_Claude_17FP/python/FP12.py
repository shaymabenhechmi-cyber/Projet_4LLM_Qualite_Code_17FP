from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations


@app.route("/conversations/<conversation_id>", methods=["GET"])
@jwt_required()
def get_conversation(conversation_id):
    user_id = get_jwt_identity()
    try:
        conversation = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user_id})
    except PyMongoError:
        logger.exception("Unexpected error while reading the conversation")
        return jsonify({"error": "Internal server error"}), 500
    if conversation is None:
        logger.warning("Get conversation failed: conversation not found")
        return jsonify({"error": "Conversation not found"}), 404
    logger.info("Conversation retrieved successfully")
    return jsonify({
        "id": str(conversation["_id"]),
        "title": conversation["title"],
        "created_at": conversation["created_at"].isoformat(),
        "updated_at": conversation["updated_at"].isoformat(),
        "mapping": conversation["mapping"],
    }), 200
