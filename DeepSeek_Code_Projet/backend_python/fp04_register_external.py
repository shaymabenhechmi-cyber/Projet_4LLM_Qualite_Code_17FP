from flask import Flask, request, jsonify

app = Flask(__name__)
USERS_DB = {}

@app.route("/register/external", methods=["POST"])
def register_external():
    d = request.get_json() or {}
    if not d.get("provider_token"):
        return jsonify({"error": "External authentification access diagnosis"}), 400
    if d.get("email") in USERS_DB:
        return jsonify({"error": "Duplicate email diagnosis"}), 409
    if not d.get("date_birth") or not d.get("photo"):
        return jsonify({"error": "Date birth missing diagnosis"}), 400
    USERS_DB[d["email"]] = {"name": d.get("name"), "photo": d.get("photo")}
    return jsonify({"message": "Register Successful"}), 201
