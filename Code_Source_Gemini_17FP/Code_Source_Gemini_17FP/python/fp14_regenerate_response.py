import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp14")
fp14_bp = Blueprint("fp14_regenerate_response", __name__)

@fp14_bp.route("/api/req2/regenerate_response", methods=["POST", "GET"])
def regenerate_response():
    """FP14 (Req 2) - Regenerate response | Data Groups: User, Conversation, Mapping, Message, Author, Content, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Regenerate response failed: missing required attributes (id, user_id, conversation_id, message_id, content, parts)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP14", "process": "Regenerate response", "attributes": "id, user_id, conversation_id, message_id, content, parts"}
        logger.info("Regenerate response succeeded")
        return jsonify({"message": "Regenerate response successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in regenerate_response: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
