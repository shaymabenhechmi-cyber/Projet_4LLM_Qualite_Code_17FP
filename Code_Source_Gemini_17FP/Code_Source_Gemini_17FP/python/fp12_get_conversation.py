import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp12")
fp12_bp = Blueprint("fp12_get_conversation", __name__)

@fp12_bp.route("/api/req2/get_conversation", methods=["POST", "GET"])
def get_conversation():
    """FP12 (Req 2) - Get conversation | Data Groups: User, Conversation, Mapping, Message, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Get conversation failed: missing required attributes (id, user_id, title, mapping, message)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP12", "process": "Get conversation", "attributes": "id, user_id, title, mapping, message"}
        logger.info("Get conversation succeeded")
        return jsonify({"message": "Get conversation successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in get_conversation: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
