import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp08")
fp08_bp = Blueprint("fp08_view_conversations_history", __name__)

@fp08_bp.route("/api/req2/view_conversations_history", methods=["POST", "GET"])
def view_conversations_history():
    """FP08 (Req 2) - View conversations history | Data Groups: User, Conversation, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("View conversations history failed: missing required attributes (id, user_id, title, created_at, updated_at)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP08", "process": "View conversations history", "attributes": "id, user_id, title, created_at, updated_at"}
        logger.info("View conversations history succeeded")
        return jsonify({"message": "View conversations history successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in view_conversations_history: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
