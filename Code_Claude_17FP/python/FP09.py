from datetime import datetime, timezone
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations


@app.route("/conversations", methods=["POST"])
@jwt_required()
def create_conversation():
    user_id = get_jwt_identity()
    data = request.get_json(silent=True) or {}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        logger.warning("Create conversation failed: invalid title")
        return jsonify({"error": "Title is required"}), 400
    now = datetime.now(timezone.utc)
    conversation = {
        "user_id": user_id,
        "title": title.strip(),
        "created_at": now,
        "updated_at": now,
        "mapping": {"messages": []},
    }
    try:
        result = conversations.insert_one(conversation)
    except PyMongoError:
        logger.exception("Unexpected error while creating the conversation")
        return jsonify({"error": "Internal server error"}), 500
    logger.info("Conversation created successfully")
    return jsonify({
        "message": "Conversation created successfully",
        "conversation": {"id": str(result.inserted_id), "title": conversation["title"]},
    }), 201
