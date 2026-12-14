"""ChatGPT-generated implementation of edit_account."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def edit_account(user_id: str, changes: dict):
    try:
        user = USERS.get(user_id)
        if not user:
            return fail("FP06", "Account not found")
        allowed = ("name","username","email","date_birth","photo")
        updates = {k:v for k,v in changes.items() if k in allowed}
        if "email" in updates:
            email = str(updates["email"]).strip().lower()
            if "@" not in email:
                return fail("FP06", "Invalid email")
            if any(u["id"] != user_id and u["email"].lower() == email for u in USERS.values()):
                return fail("FP06", "Duplicate email")
            updates["email"] = email
        user.update(updates)
        return success("FP06", user={k:user.get(k) for k in ("id","name","username","email","date_birth","photo")})
    except Exception as exc:
        return unexpected("FP06", exc)

