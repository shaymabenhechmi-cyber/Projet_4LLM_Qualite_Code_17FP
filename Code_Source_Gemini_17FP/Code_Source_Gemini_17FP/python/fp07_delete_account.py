import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp07")
fp07_bp = Blueprint("fp07_delete_account", __name__)

@fp07_bp.route("/api/req1/delete_account", methods=["POST", "GET"])
def delete_account():
    """FP07 (Req 1) - Delete account | Data Groups: User, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Delete account failed: missing required attributes (id, password)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP07", "process": "Delete account", "attributes": "id, password"}
        logger.info("Delete account succeeded")
        return jsonify({"message": "Delete account successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in delete_account: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
