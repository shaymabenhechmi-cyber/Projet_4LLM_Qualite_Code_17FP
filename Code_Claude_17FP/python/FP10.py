from datetime import datetime, timezone
from bson import ObjectId
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations


@app.route("/conversations/<conversation_id>", methods=["PUT"])
@jwt_required()
def rename_conversation(conversation_id):
    user_id = get_jwt_identity()
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        logger.warning("Rename conversation failed: invalid title")
        return jsonify({"error": "Title is required"}), 400
    try:
        result = conversations.update_one(
            {"_id": ObjectId(conversation_id), "user_id": user_id},
            {"$set": {"title": title.strip(), "updated_at": datetime.now(timezone.utc)}},
        )
    except PyMongoError:
        logger.exception("Unexpected error while renaming the conversation")
        return jsonify({"error": "Internal server error"}), 500
    if result.matched_count == 0:
        logger.warning("Rename conversation failed: conversation not found")
        return jsonify({"error": "Conversation not found"}), 404
    logger.info("Conversation renamed successfully")
    return jsonify({
        "message": "Conversation renamed successfully",
        "title": title.strip(),
    }), 200
