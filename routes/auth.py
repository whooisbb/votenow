from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import flash

from flask_login import login_user
from flask_login import logout_user
from werkzeug.security import check_password_hash

from models.user import User

auth_bp = Blueprint(
    "auth",
    __name__
)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        nim = request.form["nim"]
        password = request.form["password"]

        user = User.query.filter_by(
            nim=nim
        ).first()

        if user and (
    user.password == password
    or check_password_hash(
        user.password,
        password
    )
):

            login_user(user)

            if user.role == "ADMIN":
                return redirect(
                    url_for("admin.dashboard")
                )

            return redirect(
                url_for("user.dashboard")
            )

        flash("Login gagal")

    return render_template(
        "login.html"
    )


@auth_bp.route("/logout")
def logout():

    logout_user()

    return redirect(
        url_for("auth.login")
    )