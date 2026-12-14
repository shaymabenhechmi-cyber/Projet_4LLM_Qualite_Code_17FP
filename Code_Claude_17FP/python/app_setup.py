"""Shared infrastructure (not part of the measured functional processes)."""
import logging
from datetime import datetime, timezone
from bson import ObjectId
from flask import Flask
from flask_jwt_extended import JWTManager
from pymongo import MongoClient

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "change-me"
JWTManager(app)
logger = logging.getLogger("chatbot")
db = MongoClient("mongodb://localhost:27017")["chatbot"]
users = db.users
conversations = db.conversations
shared_conversations = db.shared_conversations
message_feedbacks = db.message_feedbacks


class LLMError(Exception):
    """Raised when the external LLM service fails."""


def verify_external_token(token):
    """Validate an OAuth token with the provider and return its profile."""
    raise ValueError("not implemented: %s" % token)


def generate_llm_reply(prompt):
    """Call the external LLM service."""
    raise LLMError("not implemented: %s" % prompt)


def build_message(role, parts, user_id):
    """Build a Message document (author, content, dates)."""
    now = datetime.now(timezone.utc)
    return {"id": str(ObjectId()), "user_id": user_id,
            "author": {"role": role, "name": role},
            "content": {"content_type": "text", "parts": parts},
            "created_at": now, "updated_at": now}
