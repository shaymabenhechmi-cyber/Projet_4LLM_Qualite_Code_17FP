import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp15")
fp15_bp = Blueprint("fp15_share_conversation", __name__)

@fp15_bp.route("/api/req3/share_conversation", methods=["POST", "GET"])
def share_conversation():
    """FP15 (Req 3) - Share conversation | Data Groups: User, Conversation, SharedConversation, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Share conversation failed: missing required attributes (id, user_id, conversation_id, link, acronym)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP15", "process": "Share conversation", "attributes": "id, user_id, conversation_id, link, acronym"}
        logger.info("Share conversation succeeded")
        return jsonify({"message": "Share conversation successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in share_conversation: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
