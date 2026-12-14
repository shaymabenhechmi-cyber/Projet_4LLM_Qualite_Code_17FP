"""ChatGPT-generated implementation of delete_account."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def delete_account(user_id: str, password: str):
    try:
        user = USERS.get(user_id)
        if not user:
            return fail("FP07", "Account not found")
        if user.get("password_hash") and user["password_hash"] != digest(password or ""):
            return fail("FP07", "Password verification failed")
        del USERS[user_id]
        for cid in [cid for cid,c in CONVERSATIONS.items() if c["user_id"] == user_id]:
            del CONVERSATIONS[cid]
        return success("FP07", deleted=True)
    except Exception as exc:
        return unexpected("FP07", exc)

