"""ChatGPT-generated implementation of fp14_regenerate_response."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def regenerate_response(user_id: str, conversation_id: str, message_id: str, prompt: str = ""):
    try:
        conv = CONVERSATIONS.get(conversation_id)
        if not conv or conv["user_id"] != user_id:
            return fail("FP14", "Conversation not found")
        index = next((i for i,m in enumerate(conv["mapping"]) if m["id"] == message_id), None)
        if index is None:
            return fail("FP14", "Message not found")
        if conv["mapping"][index].get("author") != "assistant":
            return fail("FP14", "Only assistant responses can be regenerated")
        text = prompt.strip() or conv["mapping"][index].get("content","")
        replacement = {"id":new_id(),"content":"Regenerated demo response: " + text,"author":"assistant","created_at":now()}
        conv["mapping"][index] = replacement
        conv["updated_at"] = now()
        return success("FP14", response=replacement)
    except Exception as exc:
        return unexpected("FP14", exc)

