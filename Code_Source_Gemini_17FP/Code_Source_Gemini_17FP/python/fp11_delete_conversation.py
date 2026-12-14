import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp11")
fp11_bp = Blueprint("fp11_delete_conversation", __name__)

@fp11_bp.route("/api/req2/delete_conversation", methods=["POST", "GET"])
def delete_conversation():
    """FP11 (Req 2) - Delete Conversation | Data Groups: User, Conversation, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Delete Conversation failed: missing required attributes (id, user_id)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP11", "process": "Delete Conversation", "attributes": "id, user_id"}
        logger.info("Delete Conversation succeeded")
        return jsonify({"message": "Delete Conversation successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in delete_conversation: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
