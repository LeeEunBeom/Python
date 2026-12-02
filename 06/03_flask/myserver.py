from flask import Flask, request, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "name": "Kim"},
    {"id": 2, "name": "Lee"}
]

# @app.route("/users", methods=["GET"])
# def get_users():
#     return jsonify(users)

# @app.route("/users/<int:user_id>", methods=["GET"])
# def get_user(user_id):
#     for user in users:
#         if user["id"] == user_id:
#             return jsonify(user)
#     return jsonify({"error": "User not found"}), 404

@app.route("/users", methods=["POST"])
def create_user():
    new_user = request.json
    users.append(new_user)
    return jsonify(new_user), 201

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    new_data = request.json
    for i, user in enumerate(users):
        if user["id"] == user_id:
            users[i] = {"id": user_id, **new_data}
            return jsonify(users[i])
    return jsonify({"error": "User not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)