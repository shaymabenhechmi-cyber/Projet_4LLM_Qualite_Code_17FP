"""ChatGPT-generated implementation of register_email."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def register_email(data: dict):
    try:
        required = ("name","username","email","password","date_birth")
        missing = [key for key in required if not data.get(key)]
        if missing:
            return fail("FP03", "Missing fields: " + ", ".join(missing))
        email = str(data["email"]).strip().lower()
        if "@" not in email:
            return fail("FP03", "Invalid email")
        if any(u["email"].lower() == email for u in USERS.values()):
            return fail("FP03", "Duplicate email")
        if len(str(data["password"])) < 8:
            return fail("FP03", "Password must contain at least 8 characters")
        user_id = new_id()
        user = {"id":user_id, "name":str(data["name"]).strip(), "username":str(data["username"]).strip(),
                "email":email, "password_hash":digest(str(data["password"])),
                "date_birth":data["date_birth"], "photo":data.get("photo")}
        USERS[user_id] = user
        return success("FP03", user_id=user_id)
    except Exception as exc:
        return unexpected("FP03", exc)

