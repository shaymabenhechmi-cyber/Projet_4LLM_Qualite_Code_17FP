import secrets
from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations, shared_conversations


@app.route("/conversations/<conversation_id>/share", methods=["POST"])
@jwt_required()
def share_conversation(conversation_id):
    user_id = get_jwt_identity()  #@ A=1 E:SharedConversation
    try:
        conversation = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user_id})  #@ A=2 R:Conversation
        if conversation is None:  #@ D
            logger.warning("Share conversation failed: conversation not found")  #@ A=1 D L
            return jsonify({"error": "Conversation not found"}), 404  #@ A=1 D X:E/CMessage
        link = secrets.token_urlsafe(16)  #@ A=1
        shared = {  #@ A=4
            "user_id": user_id,
            "conversation_id": conversation_id,
            "link": link,
            "acronym": link[:6],
        }
        shared_conversations.insert_one(shared)  #@ W:SharedConversation
    except PyMongoError:
        logger.exception("Unexpected error while sharing the conversation")  #@ A=1 U D L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U D X:E/CMessage
    logger.info("Conversation shared successfully")  #@ A=1 L
    return jsonify({  #@ A=3 X:E/CMessage X:SharedConversation
        "message": "Conversation shared successfully",
        "link": shared["link"],
        "acronym": shared["acronym"],
    }), 201
