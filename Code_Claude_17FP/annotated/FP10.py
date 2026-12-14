from datetime import datetime, timezone
from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations


@app.route("/conversations/<conversation_id>", methods=["PUT"])
@jwt_required()
def rename_conversation(conversation_id):
    user_id = get_jwt_identity()  #@ A=1
    data = request.get_json(silent=True) or {}  #@ E:Conversation
    title = data.get("title")  #@ A=1
    if not isinstance(title, str) or not title.strip():  #@ A=1 D
        logger.warning("Rename conversation failed: invalid title")  #@ A=1 D L
        return jsonify({"error": "Title is required"}), 400  #@ A=1 D X:E/CMessage
    try:
        result = conversations.update_one(  #@ A=4 W:Conversation
            {"_id": ObjectId(conversation_id), "user_id": user_id},
            {"$set": {"title": title.strip(), "updated_at": datetime.now(timezone.utc)}},
        )
    except PyMongoError:
        logger.exception("Unexpected error while renaming the conversation")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    if result.matched_count == 0:  #@ D
        logger.warning("Rename conversation failed: conversation not found")  #@ A=1 D L
        return jsonify({"error": "Conversation not found"}), 404  #@ A=1 D X:E/CMessage
    logger.info("Conversation renamed successfully")  #@ A=1 L
    return jsonify({  #@ A=2 X:E/CMessage X:Conversation
        "message": "Conversation renamed successfully",
        "title": title.strip(),
    }), 200
