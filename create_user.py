from app import app
from database.db import db
from models.user import User
from werkzeug.security import generate_password_hash

with app.app_context():

    user = User(
        nama="Bambang",
        nim="250514024",
        password=generate_password_hash("admin123"),
        role="USER"
    )

    db.session.add(user)
    db.session.commit()

    print("User berhasil dibuat!") 

