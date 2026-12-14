"""ChatGPT-generated implementation of get_shared_conversation."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def get_shared_conversation(link_or_id: str):
    try:
        key = str(link_or_id).rstrip("/").split("/")[-1]
        shared = SHARED.get(key)
        if not shared:
            return fail("FP16", "Shared conversation not found")
        conv = CONVERSATIONS.get(shared["conversation_id"])
        if not conv:
            return fail("FP16", "Original conversation no longer exists")
        return success("FP16", conversation={"title":conv["title"],"mapping":conv["mapping"]})
    except Exception as exc:
        return unexpected("FP16", exc)

