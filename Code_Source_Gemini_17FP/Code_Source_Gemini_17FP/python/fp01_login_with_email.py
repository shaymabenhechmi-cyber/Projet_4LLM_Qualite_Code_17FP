import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp01")
fp01_bp = Blueprint("fp01_login_with_email", __name__)

@fp01_bp.route("/api/req1/login_with_email", methods=["POST", "GET"])
def login_with_email():
    """FP01 (Req 1) - Login with email | Data Groups: User, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Login with email failed: missing required attributes (id, email, password, name, username)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP01", "process": "Login with email", "attributes": "id, email, password, name, username"}
        logger.info("Login with email succeeded")
        return jsonify({"message": "Login with email successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in login_with_email: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
