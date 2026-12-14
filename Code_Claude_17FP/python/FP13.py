from datetime import datetime, timezone
from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, LLMError, generate_llm_reply, build_message


@app.route("/conversations/<conversation_id>/generate", methods=["POST"])
@jwt_required()
def generate_response(conversation_id):
    user_id = get_jwt_identity()
    data = request.get_json(silent=True) or {}
    content = data.get("content")
    if not isinstance(content, str) or not content.strip():
        logger.warning("Generate response failed: empty text prompt")
        return jsonify({"error": "Prompt is required"}), 400
    try:
        conversation = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user_id})
    except PyMongoError:
        logger.exception("Unexpected error while reading the conversation")
        return jsonify({"error": "Internal server error"}), 500
    if conversation is None:
        logger.warning("Generate response failed: conversation not found")
        return jsonify({"error": "Conversation not found"}), 404
    try:
        reply = generate_llm_reply(content.strip())
    except LLMError:
        logger.exception("Generate response failed: LLM service error")
        return jsonify({"error": "Response generation failed"}), 502
    user_msg = build_message(role="user", parts=[content.strip()], user_id=user_id)
    assistant_msg = build_message(role="assistant", parts=[reply], user_id=user_id)
    try:
        conversations.update_one(
            {"_id": ObjectId(conversation_id), "user_id": user_id},
            {"$push": {"mapping.messages": {"$each": [user_msg, assistant_msg]}},
             "$set": {"updated_at": datetime.now(timezone.utc)}},
        )
    except PyMongoError:
        logger.exception("Unexpected error while saving the response")
        return jsonify({"error": "Internal server error"}), 500
    logger.info("Response generated successfully")
    return jsonify({
        "id": assistant_msg["id"],
        "content": assistant_msg["content"],
        "author": assistant_msg["author"],
        "created_at": assistant_msg["created_at"].isoformat(),
    }), 201
