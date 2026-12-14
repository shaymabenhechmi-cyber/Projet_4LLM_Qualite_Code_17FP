"""ChatGPT-generated implementation of get_conversation."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def get_conversation(user_id: str, conversation_id: str):
    try:
        conv = CONVERSATIONS.get(conversation_id)
        if not conv or conv["user_id"] != user_id:
            return fail("FP12", "Conversation not found")
        return success("FP12", conversation=conv)
    except Exception as exc:
        return unexpected("FP12", exc)

