from flask import Flask, request, jsonify

app = Flask(__name__)
RESPONSES = []
_counter = {"id": 1}

def fake_llm_call(prompt):
    return f"Echo: {prompt[:50]}..."

@app.route("/responses/generate", methods=["POST"])
def generate_response():
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    d = request.get_json() or {}
    if not d.get("prompt") and not d.get("file"):
        return jsonify({"error": "File prompt diagnosis"}), 400
    text = d.get("prompt") or "file content"
    answer = fake_llm_call(text)
    resp = {"id": _counter["id"], "answer": answer}
    _counter["id"] += 1
    RESPONSES.append(resp)
    return jsonify({"message": "Response Generation succeeded", "response": resp}), 201
