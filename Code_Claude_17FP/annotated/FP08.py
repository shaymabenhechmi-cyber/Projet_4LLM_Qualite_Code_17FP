from bson import ObjectId
from flask import jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from pymongo.errors import PyMongoError
from app_setup import app, logger, conversations


@app.route("/conversations", methods=["GET"])
@jwt_required()
def view_history():
    user_id = get_jwt_identity()  #@ A=1 E:Conversation
    try:
        cursor = conversations.find({"user_id": user_id}).sort("updated_at", -1)  #@ A=2 R:Conversation
    except PyMongoError:
        logger.exception("Unexpected error while reading the history")  #@ A=1 U L
        return jsonify({"error": "Internal server error"}), 500  #@ A=1 U X:E/CMessage
    history = []
    for conversation in cursor:  #@ 
        history.append({  #@ A=3
            "id": str(conversation["_id"]),
            "title": conversation["title"],
            "updated_at": conversation["updated_at"].isoformat(),
        })
    if not history:  #@ D
        logger.info("No conversation found in the history")  #@ A=1 D L
    logger.info("Conversation history retrieved")  #@ A=1 L
    return jsonify({"conversations": history}), 200  #@ X:Conversation
