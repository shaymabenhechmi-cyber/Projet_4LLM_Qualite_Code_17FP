from flask import Flask, request, jsonify

app = Flask(__name__)
CONVS = {"user1": [{"id": 1, "title": "Conv 1"}, {"id": 2, "title": "Conv 2"}]}

@app.route("/conversations", methods=["GET"])
def view_conversations():
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    convs = CONVS.get("user1", [])
    if not convs:
        return jsonify({"error": "Conversations history existence diagnosis"}), 404
    return jsonify({"message": "access to conversations history successsful", "conversations": convs}), 200
