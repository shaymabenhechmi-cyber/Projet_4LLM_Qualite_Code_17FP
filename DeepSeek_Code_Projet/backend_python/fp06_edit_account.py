from flask import Flask, request, jsonify

app = Flask(__name__)
ACCOUNTS = {"user1": {"name": "Ali", "email": "ali@mail.com"}}

@app.route("/account/<user_id>", methods=["PUT"])
def edit_account(user_id):
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    if user_id not in ACCOUNTS:
        return jsonify({"error": "Account existence diagnosis"}), 404
    d = request.get_json() or {}
    if "email" in d and "@" not in d["email"]:
        return jsonify({"error": "Invalid email diagnosis"}), 400
    ACCOUNTS[user_id].update(d)
    return jsonify({"message": "Edit account successful", "account": ACCOUNTS[user_id]}), 200
