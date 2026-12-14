from flask import Flask, request, jsonify

app = Flask(__name__)
CONVS = {"user1": []}
_counter = {"id": 1}

@app.route("/conversations", methods=["POST"])
def create_conversation():
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    d = request.get_json() or {}
    title = d.get("title", "").strip()
    if not title:
        return jsonify({"error": "Title validation diagnosis"}), 400
    conv = {"id": _counter["id"], "title": title}
    _counter["id"] += 1
    CONVS["user1"].append(conv)
    return jsonify({"message": "Create Conversation successful", "conversation": conv}), 201
