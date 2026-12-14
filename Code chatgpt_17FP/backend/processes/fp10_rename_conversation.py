"""ChatGPT-generated implementation of rename_conversation."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def rename_conversation(user_id: str, conversation_id: str, title: str):
    try:
        conv = CONVERSATIONS.get(conversation_id)
        if not conv or conv["user_id"] != user_id:
            return fail("FP10", "Conversation not found")
        if not isinstance(title,str) or not title.strip():
            return fail("FP10", "Title is required")
        conv["title"] = title.strip()
        conv["updated_at"] = now()
        return success("FP10", conversation=conv)
    except Exception as exc:
        return unexpected("FP10", exc)

