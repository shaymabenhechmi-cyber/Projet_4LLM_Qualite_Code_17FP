import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp16")
fp16_bp = Blueprint("fp16_get_shared_conversation", __name__)

@fp16_bp.route("/api/req3/get_shared_conversation", methods=["POST", "GET"])
def get_shared_conversation():
    """FP16 (Req 3) - Get shared conversation | Data Groups: SharedConversation, Conversation, Mapping, Message, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Get shared conversation failed: missing required attributes (link, acronym, title, mapping, message)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP16", "process": "Get shared conversation", "attributes": "link, acronym, title, mapping, message"}
        logger.info("Get shared conversation succeeded")
        return jsonify({"message": "Get shared conversation successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in get_shared_conversation: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
