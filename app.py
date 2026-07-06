from flask import Flask
from flask import redirect
from flask import url_for
from flask import render_template
from flask_login import LoginManager

from config import Config

from database.db import db

from models.user import User
from models.candidate import Candidate
from models.vote import Vote

from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.user import user_bp


app = Flask(__name__)

@app.route("/")
def home():

    candidates = Candidate.query.all()

    return render_template(
        "home.html",
        candidates=candidates
    )

app.config.from_object(Config)

db.init_app(app)

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "auth.login"


@login_manager.user_loader
def load_user(user_id):

    return User.query.get(
        int(user_id)
    )


with app.app_context():
    db.create_all()


app.register_blueprint(auth_bp)

app.register_blueprint(admin_bp)

app.register_blueprint(user_bp)




if __name__ == "__main__":
    app.run(debug=True)