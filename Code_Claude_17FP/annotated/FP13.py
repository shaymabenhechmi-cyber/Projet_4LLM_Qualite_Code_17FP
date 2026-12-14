from datetime import datetime, timezone
from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, LLMError, generate_llm_reply, build_message


@app.route("/conversations/<conversation_id>/generate", methods=["POST"])
@jwt_required()
def generate_response(conversation_id):
    user_id = get_jwt_identity()  #@ A=1
    data = request.get_json(silent=True) or {}  #@ E:Message
    content = data.get("content")  #@ A=1
    if not isinstance(content, str) or not content.strip():  #@ A=1 D
        logger.warning("Generate response failed: empty text prompt")  #@ A=1 D L
        return jsonify({"error": "Prompt is required"}), 400  #@ A=1 D X:E/CMessage
    try:
        conversation = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user_id})  #@ A=2 R:Conversation
    except PyMongoError:
        logger.exception("Unexpected error while reading the conversation")  #@ A=1 U L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U X:E/CMessage
    if conversation is None:  #@ P
        logger.warning("Generate response failed: conversation not found")  #@ A=1 P L
        return jsonify({"error": "Conversation not found"}), 404  #@ A=1 P X:E/CMessage
    try:
        reply = generate_llm_reply(content.strip())  #@ A=1 X:Message@llm E:Message@llm
    except LLMError:
        logger.exception("Generate response failed: LLM service error")  #@ A=1 D L
        return jsonify({"error": "Response generation failed"}), 502  #@ A=1 D X:E/CMessage
    user_msg = build_message(role="user", parts=[content.strip()], user_id=user_id)  #@ A=3
    assistant_msg = build_message(role="assistant", parts=[reply], user_id=user_id)  #@ A=3
    try:
        conversations.update_one(  #@ A=4 W:Conversation
            {"_id": ObjectId(conversation_id), "user_id": user_id},
            {"$push": {"mapping.messages": {"$each": [user_msg, assistant_msg]}},
             "$set": {"updated_at": datetime.now(timezone.utc)}},
        )
    except PyMongoError:
        logger.exception("Unexpected error while saving the response")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("Response generated successfully")  #@ A=1 L
    return jsonify({  #@ A=4 X:Message
        "id": assistant_msg["id"],
        "content": assistant_msg["content"],
        "author": assistant_msg["author"],
        "created_at": assistant_msg["created_at"].isoformat(),
    }), 201
