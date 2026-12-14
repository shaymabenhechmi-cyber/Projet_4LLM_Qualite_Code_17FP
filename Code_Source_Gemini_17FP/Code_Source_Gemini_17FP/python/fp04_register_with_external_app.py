import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp04")
fp04_bp = Blueprint("fp04_register_with_external_app", __name__)

@fp04_bp.route("/api/req1/register_with_external_app", methods=["POST", "GET"])
def register_with_external_app():
    """FP04 (Req 1) - Register with external app | Data Groups: User, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Register with external app failed: missing required attributes (id, name, username, email, date_birth, photo)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP04", "process": "Register with external app", "attributes": "id, name, username, email, date_birth, photo"}
        logger.info("Register with external app succeeded")
        return jsonify({"message": "Register with external app successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in register_with_external_app: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
