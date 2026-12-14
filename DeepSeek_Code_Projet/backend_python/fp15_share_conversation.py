from flask import Flask, request, jsonify
import uuid

app = Flask(__name__)
CONVS = {"user1": [{"id": 1, "title": "Conv"}]}
SHARES = {}

@app.route("/conversations/<int:conv_id>/share", methods=["POST"])
def share_conversation(conv_id):
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    conv = next((c for c in CONVS["user1"] if c["id"] == conv_id), None)
    if not conv:
        return jsonify({"error": "Conversation existence diagnosis"}), 404
    token = str(uuid.uuid4())
    SHARES[token] = conv
    return jsonify({"message": "Share conversation succeeded", "share_token": token}), 201
