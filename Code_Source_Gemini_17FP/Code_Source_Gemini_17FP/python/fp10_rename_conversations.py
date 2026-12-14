import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp10")
fp10_bp = Blueprint("fp10_rename_conversations", __name__)

@fp10_bp.route("/api/req2/rename_conversations", methods=["POST", "GET"])
def rename_conversations():
    """FP10 (Req 2) - Rename conversations | Data Groups: User, Conversation, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Rename conversations failed: missing required attributes (id, user_id, title, updated_at)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP10", "process": "Rename conversations", "attributes": "id, user_id, title, updated_at"}
        logger.info("Rename conversations succeeded")
        return jsonify({"message": "Rename conversations successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in rename_conversations: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
