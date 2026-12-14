from bson import ObjectId
from flask import jsonify
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, shared_conversations


@app.route("/shared/<link>", methods=["GET"])
def get_shared_conversation(link):
    try:
        shared = shared_conversations.find_one({"link": link})
        conversation = conversations.find_one({"_id": ObjectId(shared["conversation_id"])}) if shared else None
    except PyMongoError:
        logger.exception("Unexpected error while reading the shared conversation")
        return jsonify({"error": "Internal server error"}), 500
    if conversation is None:
        logger.warning("Get shared conversation failed: conversation not found")
        return jsonify({"error": "Conversation not found"}), 404
    logger.info("Shared conversation retrieved successfully")
    return jsonify({
        "id": str(conversation["_id"]),
        "title": conversation["title"],
        "mapping": conversation["mapping"],
    }), 200
