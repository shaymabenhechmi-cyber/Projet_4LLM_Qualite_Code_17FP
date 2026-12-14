from datetime import datetime, timezone
from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, LLMError, generate_llm_reply, build_message


@app.route("/conversations/<conversation_id>/regenerate", methods=["POST"])
@jwt_required()
def regenerate_response(conversation_id):
    user_id = get_jwt_identity()  #@ A=1
    data = request.get_json(silent=True) or {}  #@ E:Message
    message_id = data.get("message_id")  #@ A=1
    try:
        conversation = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user_id})  #@ A=2 R:Conversation
    except PyMongoError:
        logger.exception("Unexpected error while reading the conversation")  #@ A=1 U L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U X:E/CMessage
    if conversation is None:  #@ P
        logger.warning("Regenerate response failed: conversation not found")  #@ A=1 P L
        return jsonify({"error": "Conversation not found"}), 404  #@ A=1 P X:E/CMessage
    messages = conversation["mapping"]["messages"]  #@ A=1
    prompt = next((m["content"]["parts"][0] for m in reversed(messages) if m["author"]["role"] == "user"), None)  #@ A=4
    if not prompt:  #@ D
        logger.warning("Regenerate response failed: no text prompt found for %s", message_id)  #@ A=2 D L
        return jsonify({"error": "No prompt to regenerate"}), 400  #@ A=1 D X:E/CMessage
    try:
        reply = generate_llm_reply(prompt)  #@ A=1 X:Message@llm E:Message@llm
    except LLMError:
        logger.exception("Regenerate response failed: LLM service error")  #@ A=1 D L
        return jsonify({"error": "Response generation failed"}), 502  #@ A=1 D X:E/CMessage
    assistant_msg = build_message(role="assistant", parts=[reply], user_id=user_id)  #@ A=3
    try:
        conversations.update_one(  #@ A=4 W:Conversation
            {"_id": ObjectId(conversation_id), "user_id": user_id},
            {"$push": {"mapping.messages": assistant_msg}, "$set": {"updated_at": datetime.now(timezone.utc)}},
        )
    except PyMongoError:
        logger.exception("Unexpected error while saving the response")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("Response regenerated successfully")  #@ A=1 L
    return jsonify({  #@ A=4 X:Message
        "id": assistant_msg["id"],
        "content": assistant_msg["content"],
        "author": assistant_msg["author"],
        "created_at": assistant_msg["created_at"].isoformat(),
    }), 201
