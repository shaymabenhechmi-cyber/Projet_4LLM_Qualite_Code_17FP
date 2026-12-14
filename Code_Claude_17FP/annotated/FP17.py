from datetime import datetime, timezone
from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, message_feedbacks


@app.route("/conversations/<conversation_id>/messages/<message_id>/feedback", methods=["POST"])
@jwt_required()
def add_feedback(conversation_id, message_id):
    user_id = get_jwt_identity()  #@ A=1
    data = request.get_json(silent=True) or {}  #@ E:MessageFeedback
    rating = data.get("rating")  #@ A=1
    if rating not in ("like", "dislike"):  #@ A=1 D
        logger.warning("Add feedback failed: invalid rating")  #@ A=1 D L
        return jsonify({"error": "Rating must be like or dislike"}), 400  #@ A=1 D X:E/CMessage
    try:
        conversation = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user_id})  #@ A=2 R:Conversation
        if conversation is None:  #@ D
            logger.warning("Add feedback failed: conversation not found")  #@ A=1 D L
            return jsonify({"error": "Conversation not found"}), 404  #@ A=1 D X:E/CMessage
        if not any(m["id"] == message_id for m in conversation["mapping"]["messages"]):  #@ A=2 D
            logger.warning("Add feedback failed: message not found")  #@ A=1 D L
            return jsonify({"error": "Message not found"}), 404  #@ A=1 D X:E/CMessage
        now = datetime.now(timezone.utc)
        feedback = {  #@ A=7
            "user_id": user_id,
            "conversation_id": conversation_id,
            "message_id": message_id,
            "rating": rating,
            "created_at": now,
            "updated_at": now,
        }
        message_feedbacks.insert_one(feedback)  #@ W:MessageFeedback
    except PyMongoError:
        logger.exception("Unexpected error while saving the feedback")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("Feedback added successfully")  #@ A=1 L
    return jsonify({"message": "Feedback added successfully"}), 201  #@ A=1 X:E/CMessage
