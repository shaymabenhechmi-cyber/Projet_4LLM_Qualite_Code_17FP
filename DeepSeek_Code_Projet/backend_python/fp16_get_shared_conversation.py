from flask import Flask, jsonify

app = Flask(__name__)
SHARES = {"abc123": {"id": 1, "title": "Shared conv", "messages": ["Hi"]}}

@app.route("/shared/<token>", methods=["GET"])
def get_shared(token):
    conv = SHARES.get(token)
    if not conv:
        return jsonify({"error": "Conversation existence diagnosis"}), 404
    return jsonify({"message": "shared conversation accessed successfully", "conversation": conv}), 200
