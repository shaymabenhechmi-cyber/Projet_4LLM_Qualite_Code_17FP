from flask import Flask, request, jsonify

app = Flask(__name__)
CONVS = {"user1": [{"id": 1, "title": "Old title"}]}

@app.route("/conversations/<int:conv_id>", methods=["PATCH"])
def rename_conversation(conv_id):
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    conv = next((c for c in CONVS["user1"] if c["id"] == conv_id), None)
    if not conv:
        return jsonify({"error": "Conversation existence diagnosis"}), 404
    d = request.get_json() or {}
    new_title = d.get("title", "").strip()
    if not new_title:
        return jsonify({"error": "Title validation diagnosis"}), 400
    conv["title"] = new_title
    return jsonify({"message": "Rename Conversation successful", "conversation": conv}), 200
