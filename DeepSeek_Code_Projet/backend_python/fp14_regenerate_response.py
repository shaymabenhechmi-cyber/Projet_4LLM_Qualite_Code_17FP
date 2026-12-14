from flask import Flask, request, jsonify

app = Flask(__name__)
RESPONSES = [{"id": 1, "answer": "Old answer"}]

def fake_llm_call(prompt):
    return f"Regenerated: {prompt[:50]}..."

@app.route("/responses/<int:resp_id>/regenerate", methods=["POST"])
def regenerate_response(resp_id):
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    resp = next((r for r in RESPONSES if r["id"] == resp_id), None)
    if not resp:
        return jsonify({"error": "Response generation diagnosis"}), 404
    d = request.get_json() or {}
    resp["answer"] = fake_llm_call(d.get("prompt", "same prompt"))
    return jsonify({"message": "Response Regeneration succeeded", "response": resp}), 200
