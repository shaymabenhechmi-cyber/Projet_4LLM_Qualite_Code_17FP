import secrets
from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, shared_conversations


@app.route("/conversations/<conversation_id>/share", methods=["POST"])
@jwt_required()
def share_conversation(conversation_id):
    user_id = get_jwt_identity()
    try:
        conversation = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user_id})
        if conversation is None:
            logger.warning("Share conversation failed: conversation not found")
            return jsonify({"error": "Conversation not found"}), 404
        link = secrets.token_urlsafe(16)
        shared = {
            "user_id": user_id,
            "conversation_id": conversation_id,
            "link": link,
            "acronym": link[:6],
        }
        shared_conversations.insert_one(shared)
    except PyMongoError:
        logger.exception("Unexpected error while sharing the conversation")
        return jsonify({"error": "Internal server error"}), 500
    logger.info("Conversation shared successfully")
    return jsonify({
        "message": "Conversation shared successfully",
        "link": shared["link"],
        "acronym": shared["acronym"],
    }), 201
