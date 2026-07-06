from database.db import db
from flask_login import UserMixin


class User(UserMixin, db.Model):
    """
    Model User

    Digunakan untuk:
    - Login
    - Hak akses Admin/User
    - Status voting
    """

    __tablename__ = "users"

    # ID user
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # NIM user
    nim = db.Column(
        db.String(20),
        unique=True,
        nullable=False
    )

    # Nama user
    nama = db.Column(
        db.String(100),
        nullable=False
    )

    # Password user
    password = db.Column(
        db.String(255),
        nullable=False
    )

    # Role:
    # ADMIN atau USER
    role = db.Column(
        db.String(20),
        default="USER"
    )

    # Status voting
    # False = belum voting
    # True = sudah voting
    has_voted = db.Column(
        db.Boolean,
        default=False
    )

    def __repr__(self):
        return f"<User {self.nama}>"