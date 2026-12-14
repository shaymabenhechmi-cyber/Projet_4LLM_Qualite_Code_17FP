"""ChatGPT-generated implementation of create_conversation."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def create_conversation(user_id: str, title: str = "New conversation"):
    try:
        if user_id not in USERS:
            return fail("FP09", "Account not found")
        if not isinstance(title,str) or not title.strip():
            return fail("FP09", "Title is required")
        cid = new_id()
        timestamp = now()
        CONVERSATIONS[cid] = {"id":cid,"user_id":user_id,"title":title.strip(),"created_at":timestamp,
                              "updated_at":timestamp,"mapping":[]}
        return success("FP09", conversation_id=cid)
    except Exception as exc:
        return unexpected("FP09", exc)

