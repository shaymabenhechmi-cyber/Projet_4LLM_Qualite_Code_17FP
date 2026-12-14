"""ChatGPT-generated implementation of view_history."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def view_history(user_id: str):
    try:
        if user_id not in USERS:
            return fail("FP08", "Account not found")
        items = [{"id":c["id"],"user_id":c["user_id"],"title":c["title"],"created_at":c["created_at"],"updated_at":c["updated_at"]}
                 for c in CONVERSATIONS.values() if c["user_id"] == user_id]
        return success("FP08", conversations=items)
    except Exception as exc:
        return unexpected("FP08", exc)

