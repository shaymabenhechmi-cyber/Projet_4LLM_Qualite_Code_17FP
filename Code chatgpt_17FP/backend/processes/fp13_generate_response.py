"""ChatGPT-generated implementation of generate_response."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def generate_response(user_id: str, conversation_id: str, prompt: str):
    try:
        conv = CONVERSATIONS.get(conversation_id)
        if not conv or conv["user_id"] != user_id:
            return fail("FP13", "Conversation not found")
        if not isinstance(prompt,str) or not prompt.strip():
            return fail("FP13", "Text prompt is required")
        # Deterministic placeholder: replace with a real LLM provider call.
        answer = "Demo response: " + prompt.strip()
        message = {"id":new_id(),"content":answer,"author":"assistant","created_at":now()}
        conv["mapping"].append(message)
        conv["updated_at"] = now()
        return success("FP13", response=message)
    except Exception as exc:
        return unexpected("FP13", exc)

