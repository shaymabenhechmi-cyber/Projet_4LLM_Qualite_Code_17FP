from flask import Flask, request, jsonify

app = Flask(__name__)
ACCOUNTS = {"user1": {"name": "Ali", "email": "ali@mail.com"}}

def check_auth(req):
    return req.headers.get("Authorization") == "Bearer fake-token"

@app.route("/account/<user_id>", methods=["GET"])
def view_account(user_id):
    if not check_auth(request):
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    if user_id not in ACCOUNTS:
        return jsonify({"error": "Account existence diagnosis"}), 404
    return jsonify({"message": "access to account details successsful", "account": ACCOUNTS[user_id]}), 200
