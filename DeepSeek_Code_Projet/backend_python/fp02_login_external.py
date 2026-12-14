from flask import Flask, request, jsonify

app = Flask(__name__)
EXTERNAL_USERS = {"google_123": {"email": "ext@mail.com", "name": "Ext User"}}

@app.route("/login/external", methods=["POST"])
def login_external():
    data = request.get_json() or {}
    provider = data.get("provider")
    token = data.get("token")
    if not provider or not token:
        return jsonify({"error": "External authentification access diagnosis"}), 400
    user = EXTERNAL_USERS.get(token)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify({"message": "Login Sucessfull", "user": user}), 200
