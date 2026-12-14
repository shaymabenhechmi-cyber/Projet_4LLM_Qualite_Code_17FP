from datetime import datetime, timezone
from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations


@app.route("/conversations", methods=["POST"])
@jwt_required()
def create_conversation():
    user_id = get_jwt_identity()  #@ A=1
    data = request.get_json(silent=True) or {}  #@ E:Conversation
    title = data.get("title")  #@ A=1
    if not isinstance(title, str) or not title.strip():  #@ A=1 D
        logger.warning("Create conversation failed: invalid title")  #@ A=1 D L
        return jsonify({"error": "Title is required"}), 400  #@ A=1 D X:E/CMessage
    now = datetime.now(timezone.utc)
    conversation = {  #@ A=5
        "user_id": user_id,
        "title": title.strip(),
        "created_at": now,
        "updated_at": now,
        "mapping": {"messages": []},
    }
    try:
        result = conversations.insert_one(conversation)  #@ W:Conversation
    except PyMongoError:
        logger.exception("Unexpected error while creating the conversation")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("Conversation created successfully")  #@ A=1 L
    return jsonify({  #@ A=3 X:E/CMessage X:Conversation
        "message": "Conversation created successfully",
        "conversation": {"id": str(result.inserted_id), "title": conversation["title"]},
    }), 201
