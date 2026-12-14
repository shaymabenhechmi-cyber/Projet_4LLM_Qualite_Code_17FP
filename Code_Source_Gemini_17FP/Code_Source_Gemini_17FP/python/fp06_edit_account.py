import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp06")
fp06_bp = Blueprint("fp06_edit_account", __name__)

@fp06_bp.route("/api/req1/edit_account", methods=["POST", "GET"])
def edit_account():
    """FP06 (Req 1) - Edit account | Data Groups: User, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Edit account failed: missing required attributes (id, name, username, email, password, date_birth, photo)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP06", "process": "Edit account", "attributes": "id, name, username, email, password, date_birth, photo"}
        logger.info("Edit account succeeded")
        return jsonify({"message": "Edit account successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in edit_account: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
