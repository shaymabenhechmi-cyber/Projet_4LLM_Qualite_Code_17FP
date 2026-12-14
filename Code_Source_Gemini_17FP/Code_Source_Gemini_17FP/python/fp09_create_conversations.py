import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp09")
fp09_bp = Blueprint("fp09_create_conversations", __name__)

@fp09_bp.route("/api/req2/create_conversations", methods=["POST", "GET"])
def create_conversations():
    """FP09 (Req 2) - Create conversations | Data Groups: User, Conversation, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Create conversations failed: missing required attributes (id, user_id, title, created_at, updated_at, mapping)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP09", "process": "Create conversations", "attributes": "id, user_id, title, created_at, updated_at, mapping"}
        logger.info("Create conversations succeeded")
        return jsonify({"message": "Create conversations successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in create_conversations: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
