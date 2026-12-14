from flask import Flask, request, jsonify

app = Flask(__name__)
CONVS = {"user1": [{"id": 1, "title": "Conv", "messages": ["Hi", "Hello"]}]}

@app.route("/conversations/<int:conv_id>", methods=["GET"])
def get_conversation(conv_id):
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    conv = next((c for c in CONVS["user1"] if c["id"] == conv_id), None)
    if not conv:
        return jsonify({"error": "Conversation existence diagnosis"}), 404
    return jsonify({"message": "conversation accessed successfully", "conversation": conv}), 200
