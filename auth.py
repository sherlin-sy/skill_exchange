from flask import Blueprint, request, jsonify
from models import db, User, Skill, Exchange

auth_bp = Blueprint("auth", __name__)

# ✅ Test route
@auth_bp.route("/test", methods=["GET"])
def test():
    return jsonify({"message": "Auth route working"})


# ✅ Register user
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    new_user = User(
        username=data["username"],
        password=data["password"],
        skills_offered=data.get("skills_offered"),
        skills_needed=data.get("skills_needed")
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User registered successfully"}), 201


# ✅ Login user
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    user = User.query.filter_by(
        username=data["username"],
        password=data["password"]
    ).first()

    if user:
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Invalid credentials"}), 401


# ✅ Get all users
@auth_bp.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()

    user_list = []
    for user in users:
        user_list.append({
            "id": user.id,
            "username": user.username,
            "skills_offered": user.skills_offered,
            "skills_needed": user.skills_needed,
            "credits": user.credits
        })

    return jsonify(user_list)


# ✅ Create Skill Request
@auth_bp.route("/request-skill", methods=["POST"])
def request_skill():
    data = request.json

    new_request = Exchange(
        requester_id=data["requester_id"],
        provider_id=data["provider_id"],
        skill_name=data["skill_name"]
    )

    db.session.add(new_request)
    db.session.commit()

    return jsonify({"message": "Skill request saved"})


# ✅ Update Request (Accept / Reject + Credits)
@auth_bp.route("/update-request/<int:id>", methods=["PUT"])
def update_request(id):
    data = request.json

    request_obj = Exchange.query.get(id)

    if not request_obj:
        return jsonify({"message": "Request not found"}), 404

    request_obj.status = data["status"]

    if data["status"] == "accepted":
        requester = User.query.get(request_obj.requester_id)
        provider = User.query.get(request_obj.provider_id)

        if requester and provider:
            if requester.credits > 0:
                requester.credits -= 1
            provider.credits += 1

    db.session.commit()

    return jsonify({"message": "Request updated successfully"})


# ✅ View all requests
@auth_bp.route("/requests", methods=["GET"])
def get_requests():
    requests = Exchange.query.all()

    result = []
    for r in requests:
        result.append({
            "id": r.id,
            "requester_id": r.requester_id,
            "provider_id": r.provider_id,
            "skill_name": r.skill_name,
            "status": r.status
        })

    return jsonify(result)
