import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp17")
fp17_bp = Blueprint("fp17_add_feedback_to_response", __name__)

@fp17_bp.route("/api/req4/add_feedback_to_response", methods=["POST", "GET"])
def add_feedback_to_response():
    """FP17 (Req 4) - Add feedback to response | Data Groups: User, Conversation, Message, MessageFeedback, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Add feedback to response failed: missing required attributes (id, user_id, conversation_id, message_id, rating, created_at)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP17", "process": "Add feedback to response", "attributes": "id, user_id, conversation_id, message_id, rating, created_at"}
        logger.info("Add feedback to response succeeded")
        return jsonify({"message": "Add feedback to response successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in add_feedback_to_response: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
