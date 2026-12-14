"""ChatGPT-generated implementation of register_external."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def register_external(provider: str, token: str, profile: dict):
    try:
        if provider not in ("google","microsoft") or not token or not isinstance(profile,dict):
            return fail("FP04", "External authentication data invalid")
        email = str(profile.get("email","")).strip().lower()
        if not email or "@" not in email:
            return fail("FP04", "Invalid external email")
        if any(u["email"].lower() == email for u in USERS.values()):
            return fail("FP04", "Duplicate email")
        user_id = new_id()
        USERS[user_id] = {"id":user_id, "name":profile.get("name",""), "username":profile.get("username",email.split("@")[0]),
                          "email":email, "provider_id":profile.get("id"), "password_hash":""}
        return success("FP04", user_id=user_id)
    except Exception as exc:
        return unexpected("FP04", exc)

