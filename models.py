from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# -----------------------------
# User Model
# -----------------------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    skills_offered = db.Column(db.String(300))
    skills_needed = db.Column(db.String(300))

    credits = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"<User {self.username}>"


# -----------------------------
# Exchange Model
# -----------------------------
class Exchange(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    requester_id = db.Column(db.Integer)
    provider_id = db.Column(db.Integer)
    skill_name = db.Column(db.String(100))
    status = db.Column(db.String(20), default="pending")


# -----------------------------
# Skill Model (Optional)
# -----------------------------
class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    skill_name = db.Column(db.String(100))
    user_id = db.Column(db.Integer)



