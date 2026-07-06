from flask import Blueprint
from flask import render_template
from flask import redirect
from flask import url_for
from flask import flash

from flask_login import login_required
from flask_login import current_user
from utils.voting_cache import voted_users

from datetime import datetime

from models.candidate import Candidate
from models.vote import Vote

from database.db import db

from utils.voting_log import voting_logs


user_bp = Blueprint(
    "user",
    __name__
)


# =====================================
# DASHBOARD USER
# =====================================
@user_bp.route("/dashboard")
@login_required
def dashboard():

    candidates = Candidate.query.all()

    return render_template(
        "user/dashboard.html",
        user=current_user,
        candidates=candidates
    )


# =====================================
# VOTING
# =====================================
@user_bp.route("/vote/<int:candidate_id>")
@login_required
def vote(candidate_id):

    # Cegah double voting
    if current_user.has_voted:

        flash(
            "Anda sudah melakukan voting!",
            "warning"
        )

        return redirect(
            url_for("user.dashboard")
        )

    # Cari kandidat
    candidate = Candidate.query.get(candidate_id)

    if not candidate:

        flash(
            "Kandidat tidak ditemukan!",
            "danger"
        )

        return redirect(
            url_for("user.dashboard")
        )

    # Simpan vote ke database
    new_vote = Vote(
        user_id=current_user.id,
        candidate_id=candidate.id
    )

    db.session.add(new_vote)

    # Tambah jumlah suara kandidat
    candidate.vote_count += 1

    # Tandai user sudah voting
    current_user.has_voted = True

    #simpen ke hash table
    voted_users.insert(
        current_user.id,
        True
    )

    # =====================================
    # LINKED LIST LOG VOTING
    # =====================================
    voting_logs.append(
        datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        ),
        current_user.nama,
        candidate.nama
    )

    # Simpan perubahan ke database
    db.session.commit()

    # Notifikasi sukses
    flash(
        "Voting berhasil dilakukan!",
        "success"
    )

    return redirect(
        url_for("user.dashboard")
    )