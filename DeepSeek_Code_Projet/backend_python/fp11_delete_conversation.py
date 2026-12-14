from flask import Flask, request, jsonify

app = Flask(__name__)
CONVS = {"user1": [{"id": 1, "title": "Conv to delete"}]}

@app.route("/conversations/<int:conv_id>", methods=["DELETE"])
def delete_conversation(conv_id):
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    conv = next((c for c in CONVS["user1"] if c["id"] == conv_id), None)
    if not conv:
        return jsonify({"error": "Conversation existence diagnosis"}), 404
    CONVS["user1"].remove(conv)
    return jsonify({"message": "Delete Conversation successful"}), 200
