from bson import ObjectId
from flask import jsonify
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, shared_conversations


@app.route("/shared/<link>", methods=["GET"])
def get_shared_conversation(link):
    try:  #@ E:SharedConversation
        shared = shared_conversations.find_one({"link": link})  #@ A=1 R:SharedConversation
        conversation = conversations.find_one({"_id": ObjectId(shared["conversation_id"])}) if shared else None  #@ A=2 R:Conversation
    except PyMongoError:
        logger.exception("Unexpected error while reading the shared conversation")  #@ A=1 U L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U X:E/CMessage
    if conversation is None:  #@ D
        logger.warning("Get shared conversation failed: conversation not found")  #@ A=1 D L
        return jsonify({"error": "Conversation not found"}), 404  #@ A=1 D X:E/CMessage
    logger.info("Shared conversation retrieved successfully")  #@ A=1 L
    return jsonify({  #@ A=3 X:Conversation
        "id": str(conversation["_id"]),
        "title": conversation["title"],
        "mapping": conversation["mapping"],
    }), 200
