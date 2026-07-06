from database.db import db
from datetime import datetime


class Vote(db.Model):
    __tablename__ = "votes"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    candidate_id = db.Column(
        db.Integer,
        db.ForeignKey("candidates.id"),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # ==========================
    # RELATIONSHIP
    # ==========================
    user = db.relationship(
        "User",
        backref="votes"
    )

    candidate = db.relationship(
        "Candidate",
        backref="votes"
    )