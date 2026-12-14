from datetime import datetime, timezone
from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, message_feedbacks


@app.route("/conversations/<conversation_id>/messages/<message_id>/feedback", methods=["POST"])
@jwt_required()
def add_feedback(conversation_id, message_id):
    user_id = get_jwt_identity()
    data = request.get_json(silent=True) or {}
    rating = data.get("rating")
    if rating not in ("like", "dislike"):
        logger.warning("Add feedback failed: invalid rating")
        return jsonify({"error": "Rating must be like or dislike"}), 400
    try:
        conversation = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user_id})
        if conversation is None:
            logger.warning("Add feedback failed: conversation not found")
            return jsonify({"error": "Conversation not found"}), 404
        if not any(m["id"] == message_id for m in conversation["mapping"]["messages"]):
            logger.warning("Add feedback failed: message not found")
            return jsonify({"error": "Message not found"}), 404
        now = datetime.now(timezone.utc)
        feedback = {
            "user_id": user_id,
            "conversation_id": conversation_id,
            "message_id": message_id,
            "rating": rating,
            "created_at": now,
            "updated_at": now,
        }
        message_feedbacks.insert_one(feedback)
    except PyMongoError:
        logger.exception("Unexpected error while saving the feedback")
        return jsonify({"error": "Internal server error"}), 500
    logger.info("Feedback added successfully")
    return jsonify({"message": "Feedback added successfully"}), 201
