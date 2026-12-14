"""Small Flask API exposing the 17 generated functional processes."""
from flask import Flask, request, jsonify
from backend.processes import *
from backend.store import EVENT_LOG

app = Flask(__name__)

def response(result):
    return jsonify(result), (200 if result.get("ok") else 400)

@app.post("/fp01/login-email")
def fp01():
    d=request.get_json(silent=True) or {}; return response(login_email(d.get("email",""), d.get("password","")))
@app.post("/fp02/login-external")
def fp02():
    d=request.get_json(silent=True) or {}; return response(login_external(d.get("provider",""), d.get("token",""), d.get("profile",{})))
@app.post("/fp03/register-email")
def fp03():
    return response(register_email(request.get_json(silent=True) or {}))
@app.post("/fp04/register-external")
def fp04():
    d=request.get_json(silent=True) or {}; return response(register_external(d.get("provider",""), d.get("token",""), d.get("profile",{})))
@app.get("/fp05/account/<user_id>")
def fp05(user_id): return response(view_account(user_id))
@app.patch("/fp06/account/<user_id>")
def fp06(user_id): return response(edit_account(user_id, request.get_json(silent=True) or {}))
@app.delete("/fp07/account/<user_id>")
def fp07(user_id):
    d=request.get_json(silent=True) or {}; return response(delete_account(user_id,d.get("password","")))
@app.get("/fp08/users/<user_id>/conversations")
def fp08(user_id): return response(view_history(user_id))
@app.post("/fp09/users/<user_id>/conversations")
def fp09(user_id):
    d=request.get_json(silent=True) or {}; return response(create_conversation(user_id,d.get("title","New conversation")))
@app.patch("/fp10/users/<user_id>/conversations/<conversation_id>")
def fp10(user_id,conversation_id):
    d=request.get_json(silent=True) or {}; return response(rename_conversation(user_id,conversation_id,d.get("title","")))
@app.delete("/fp11/users/<user_id>/conversations/<conversation_id>")
def fp11(user_id,conversation_id): return response(delete_conversation(user_id,conversation_id))
@app.get("/fp12/users/<user_id>/conversations/<conversation_id>")
def fp12(user_id,conversation_id): return response(get_conversation(user_id,conversation_id))
@app.post("/fp13/users/<user_id>/conversations/<conversation_id>/responses")
def fp13(user_id,conversation_id):
    d=request.get_json(silent=True) or {}; return response(generate_response(user_id,conversation_id,d.get("prompt","")))
@app.post("/fp14/users/<user_id>/conversations/<conversation_id>/responses/<message_id>/regenerate")
def fp14(user_id,conversation_id,message_id):
    d=request.get_json(silent=True) or {}; return response(regenerate_response(user_id,conversation_id,message_id,d.get("prompt","")))
@app.post("/fp15/users/<user_id>/conversations/<conversation_id>/share")
def fp15(user_id,conversation_id): return response(share_conversation(user_id,conversation_id))
@app.get("/fp16/shared/<path:link_or_id>")
def fp16(link_or_id): return response(get_shared_conversation(link_or_id))
@app.post("/fp17/feedback")
def fp17():
    d=request.get_json(silent=True) or {}
    return response(add_feedback(d.get("user_id",""),d.get("conversation_id",""),d.get("message_id",""),d.get("rating")))
@app.get("/events")
def events(): return jsonify(EVENT_LOG)

if __name__ == "__main__":
    app.run(debug=True)
