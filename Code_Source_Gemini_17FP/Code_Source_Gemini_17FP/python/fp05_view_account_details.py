import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp05")
fp05_bp = Blueprint("fp05_view_account_details", __name__)

@fp05_bp.route("/api/req1/view_account_details", methods=["POST", "GET"])
def view_account_details():
    """FP05 (Req 1) - View account details | Data Groups: User, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("View account details failed: missing required attributes (id, name, username, email, date_birth, photo)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP05", "process": "View account details", "attributes": "id, name, username, email, date_birth, photo"}
        logger.info("View account details succeeded")
        return jsonify({"message": "View account details successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in view_account_details: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
