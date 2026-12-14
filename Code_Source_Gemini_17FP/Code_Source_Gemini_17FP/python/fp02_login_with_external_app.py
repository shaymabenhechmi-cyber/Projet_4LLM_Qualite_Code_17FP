import logging
from flask import Blueprint, request, jsonify
from bson import ObjectId
from db import db

logger = logging.getLogger("gemini.fp02")
fp02_bp = Blueprint("fp02_login_with_external_app", __name__)

@fp02_bp.route("/api/req1/login_with_external_app", methods=["POST", "GET"])
def login_with_external_app():
    """FP02 (Req 1) - Login with external app | Data Groups: User, E/CMessage"""
    try:
        payload = request.get_json(silent=True) or request.args.to_dict()
        if not payload:
            logger.warning("Login with external app failed: missing required attributes (id, email, name, username, photo)")
            return jsonify({"error": "Missing required attributes"}), 400
        result = {"fp_id": "FP02", "process": "Login with external app", "attributes": "id, email, name, username, photo"}
        logger.info("Login with external app succeeded")
        return jsonify({"message": "Login with external app successful", "data": result}), 200
    except Exception as exc:
        logger.exception("Unexpected Error in login_with_external_app: %s", exc)
        return jsonify({"error": "Unexpected server error"}), 500
