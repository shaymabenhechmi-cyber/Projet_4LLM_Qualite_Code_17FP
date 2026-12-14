"""ChatGPT-generated implementation of login_email."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def login_email(email: str, password: str):
    try:
        if not email or not password:
            return fail("FP01", "Email or password missing")
        user = next((u for u in USERS.values() if u["email"].lower() == email.lower()), None)
        if user is None:
            return fail("FP01", "User not found")
        if user["password_hash"] != digest(password):
            return fail("FP01", "Incorrect password")
        return success("FP01", user={k: user.get(k) for k in ("id","name","username","email")})
    except Exception as exc:
        return unexpected("FP01", exc)

