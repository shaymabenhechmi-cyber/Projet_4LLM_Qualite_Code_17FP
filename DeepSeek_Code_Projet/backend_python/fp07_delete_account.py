from flask import Flask, request, jsonify

app = Flask(__name__)
ACCOUNTS = {"user1": {"name": "Ali", "password": "hashed"}}

@app.route("/account/<user_id>", methods=["DELETE"])
def delete_account(user_id):
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    if user_id not in ACCOUNTS:
        return jsonify({"error": "Account existence diagnosis"}), 404
    d = request.get_json() or {}
    if d.get("password") != "pass123":
        return jsonify({"error": "Password verification diagnosis"}), 401
    del ACCOUNTS[user_id]
    return jsonify({"message": "Delete account successful"}), 200
