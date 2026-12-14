"""ChatGPT-generated implementation of delete_conversation."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def delete_conversation(user_id: str, conversation_id: str):
    try:
        conv = CONVERSATIONS.get(conversation_id)
        if not conv or conv["user_id"] != user_id:
            return fail("FP11", "Conversation not found")
        del CONVERSATIONS[conversation_id]
        return success("FP11", deleted=True)
    except Exception as exc:
        return unexpected("FP11", exc)

