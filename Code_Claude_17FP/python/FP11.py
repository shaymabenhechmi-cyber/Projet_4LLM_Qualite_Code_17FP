from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, shared_conversations


@app.route("/conversations/<conversation_id>", methods=["DELETE"])
@jwt_required()
def delete_conversation(conversation_id):
    user_id = get_jwt_identity()
    try:
        result = conversations.delete_one({"_id": ObjectId(conversation_id), "user_id": user_id})
        if result.deleted_count == 0:
            logger.warning("Delete conversation failed: conversation not found")
            return jsonify({"error": "Conversation not found"}), 404
        shared_conversations.delete_many({"conversation_id": conversation_id})
    except PyMongoError:
        logger.exception("Unexpected error while deleting the conversation")
        return jsonify({"error": "Internal server error"}), 500
    logger.info("Conversation deleted successfully")
    return jsonify({"message": "Conversation deleted successfully"}), 200
