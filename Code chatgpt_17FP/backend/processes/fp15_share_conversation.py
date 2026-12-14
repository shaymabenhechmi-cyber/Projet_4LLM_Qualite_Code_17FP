"""ChatGPT-generated implementation of share_conversation."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def share_conversation(user_id: str, conversation_id: str):
    try:
        conv = CONVERSATIONS.get(conversation_id)
        if not conv or conv["user_id"] != user_id:
            return fail("FP15", "Conversation not found")
        share_id = new_id()
        link = "https://example.invalid/share/" + share_id
        SHARED[share_id] = {"id":share_id,"user_id":user_id,"conversation_id":conversation_id,"link":link,"acronym":share_id[:8]}
        return success("FP15", shared=SHARED[share_id])
    except Exception as exc:
        return unexpected("FP15", exc)

