from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations


@app.route("/conversations/<conversation_id>", methods=["GET"])
@jwt_required()
def get_conversation(conversation_id):
    user_id = get_jwt_identity()  #@ A=1 E:Conversation
    try:
        conversation = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user_id})  #@ A=2 R:Conversation
    except PyMongoError:
        logger.exception("Unexpected error while reading the conversation")  #@ A=1 U L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U X:E/CMessage
    if conversation is None:  #@ D
        logger.warning("Get conversation failed: conversation not found")  #@ A=1 D L
        return jsonify({"error": "Conversation not found"}), 404  #@ A=1 D X:E/CMessage
    logger.info("Conversation retrieved successfully")  #@ A=1 L
    return jsonify({  #@ A=5 X:Conversation
        "id": str(conversation["_id"]),
        "title": conversation["title"],
        "created_at": conversation["created_at"].isoformat(),
        "updated_at": conversation["updated_at"].isoformat(),
        "mapping": conversation["mapping"],
    }), 200
