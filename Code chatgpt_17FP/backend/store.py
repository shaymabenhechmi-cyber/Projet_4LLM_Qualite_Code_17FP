"""In-memory demonstration repository for the 17 chatbot functional processes.
Replace with a persistent database and real identity/LLM providers before production use.
"""
from __future__ import annotations
from datetime import datetime, timezone
from uuid import uuid4
import hashlib

USERS = {}
CONVERSATIONS = {}
SHARED = {}
FEEDBACK = {}
EVENT_LOG = []

def now():
    return datetime.now(timezone.utc).isoformat()

def new_id():
    return str(uuid4())

def log_event(fp: str, event: str, detail: str = ""):
    EVENT_LOG.append({"timestamp": now(), "fp": fp, "event": event, "detail": detail})

def fail(fp: str, reason: str):
    log_event(fp, "failure", reason)
    return {"ok": False, "error": reason}

def success(fp: str, **payload):
    log_event(fp, "success", "operation completed")
    return {"ok": True, **payload}

def unexpected(fp: str, exc: Exception):
    log_event(fp, "unexpected_error", type(exc).__name__)
    return {"ok": False, "error": "Unexpected error"}

def digest(password: str) -> str:
    # Demonstration only. Use a password-hashing algorithm such as Argon2 in production.
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def owner_of(conversation_id: str):
    return CONVERSATIONS.get(conversation_id, {}).get("user_id")
