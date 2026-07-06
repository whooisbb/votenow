from database.db import db


class Candidate(db.Model):
    __tablename__ = "candidates"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nama = db.Column(
        db.String(100),
        nullable=False
    )

    foto = db.Column(
        db.String(255)
    )

    visi = db.Column(
        db.Text
    )

    misi = db.Column(
        db.Text
    )

    vote_count = db.Column(
        db.Integer,
        default=0
    )