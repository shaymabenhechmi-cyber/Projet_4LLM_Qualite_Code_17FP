from flask import Flask, request, jsonify

app = Flask(__name__)
RESPONSES = {1: {"answer": "Hello"}}
FEEDBACKS = []

@app.route("/responses/<int:resp_id>/feedback", methods=["POST"])
def add_feedback(resp_id):
    if request.headers.get("Authorization") != "Bearer fake-token":
        return jsonify({"error": "Authentification and authorization diagnosis"}), 401
    if resp_id not in RESPONSES:
        return jsonify({"error": "Message existence diagnosis"}), 404
    d = request.get_json() or {}
    rating = d.get("rating")
    if rating not in [1, 2, 3, 4, 5]:
        return jsonify({"error": "Rating invalid diagnosis"}), 400
    FEEDBACKS.append({"resp_id": resp_id, "rating": rating})
    return jsonify({"message": "Add feedback successful"}), 201
