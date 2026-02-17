## backend/routes/auth.py

python
from flask import Blueprint, request, jsonify
from models import db, User

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/test')
def test():
    return jsonify({"message": "Auth route working"})


@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json

    user = User(
        username=data.get('username'),
        password=data.get('password'),
        skills_offered=data.get('skills_offered'),
        skills_needed=data.get('skills_needed')
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User registered"})