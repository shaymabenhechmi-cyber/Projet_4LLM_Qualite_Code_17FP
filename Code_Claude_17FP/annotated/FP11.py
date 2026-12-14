from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, shared_conversations


@app.route("/conversations/<conversation_id>", methods=["DELETE"])
@jwt_required()
def delete_conversation(conversation_id):
    user_id = get_jwt_identity()  #@ A=1 E:Conversation
    try:
        result = conversations.delete_one({"_id": ObjectId(conversation_id), "user_id": user_id})  #@ A=2 W:Conversation
        if result.deleted_count == 0:  #@ D
            logger.warning("Delete conversation failed: conversation not found")  #@ A=1 D L
            return jsonify({"error": "Conversation not found"}), 404  #@ A=1 D X:E/CMessage
        shared_conversations.delete_many({"conversation_id": conversation_id})  #@ A=1 W:SharedConversation
    except PyMongoError:
        logger.exception("Unexpected error while deleting the conversation")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("Conversation deleted successfully")  #@ A=1 L
    return jsonify({"message": "Conversation deleted successfully"}), 200  #@ A=1 X:E/CMessage
