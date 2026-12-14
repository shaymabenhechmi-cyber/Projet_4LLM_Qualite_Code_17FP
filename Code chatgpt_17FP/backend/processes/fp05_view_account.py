"""ChatGPT-generated implementation of view_account."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def view_account(user_id: str):
    try:
        user = USERS.get(user_id)
        if not user:
            return fail("FP05", "Account not found")
        return success("FP05", user={k:user.get(k) for k in ("id","name","username","email","date_birth","photo")})
    except Exception as exc:
        return unexpected("FP05", exc)

