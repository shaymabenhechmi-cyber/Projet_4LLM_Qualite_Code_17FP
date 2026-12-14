"""ChatGPT-generated implementation of add_feedback."""
from ..store import USERS, CONVERSATIONS, SHARED, FEEDBACK, new_id, now, log_event, fail, success, unexpected, digest

def add_feedback(user_id: str, conversation_id: str, message_id: str, rating: int):
    try:
        conv = CONVERSATIONS.get(conversation_id)
        if user_id not in USERS or not conv or conv["user_id"] != user_id:
            return fail("FP17", "Authentication or conversation check failed")
        message = next((m for m in conv["mapping"] if m["id"] == message_id), None)
        if message is None:
            return fail("FP17", "Message not found")
        if isinstance(rating,bool) or rating not in (1,2,3,4,5):
            return fail("FP17", "Rating must be between 1 and 5")
        feedback_id = new_id()
        FEEDBACK[feedback_id] = {"id":feedback_id,"user_id":user_id,"conversation_id":conversation_id,
                                 "message_id":message_id,"rating":rating}
        return success("FP17", feedback=FEEDBACK[feedback_id])
    except Exception as exc:
        return unexpected("FP17", exc)

