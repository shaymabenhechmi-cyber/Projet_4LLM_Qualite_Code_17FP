import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp03")
fp03_bp = Blueprint("fp03_register_with_email", __name__)

@fp03_bp.route("/api/req1/register_with_email", methods=["POST", "GET"])
def register_with_email():
    """FP03 (Req 1) - Register with email | Data Groups: User, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Register with email failed: missing required attributes (id, name, username, email, password, date_birth, photo)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP03", "process": "Register with email", "attributes": "id, name, username, email, password, date_birth, photo"}
        logger.info("Register with email succeeded")
        return jsonify({"message": "Register with email successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in register_with_email: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
