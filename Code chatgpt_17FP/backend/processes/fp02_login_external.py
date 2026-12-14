"""ChatGPT-generated implementation of login_external."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def login_external(provider: str, token: str, profile: dict):
    try:
        if provider not in ("google", "microsoft") or not token or not isinstance(profile, dict):
            return fail("FP02", "External authentication data invalid")
        email = str(profile.get("email", "")).strip().lower()
        if not email:
            return fail("FP02", "External profile has no email")
        user = next((u for u in USERS.values() if u["email"].lower() == email), None)
        if user is None:
            user_id = new_id()
            user = {"id": user_id, "name": profile.get("name",""), "username": profile.get("username",email.split("@")[0]),
                    "email": email, "provider_id": profile.get("id"), "password_hash": ""}
            USERS[user_id] = user
        return success("FP02", user={k:user.get(k) for k in ("id","name","username","email")})
    except Exception as exc:
        return unexpected("FP02", exc)

