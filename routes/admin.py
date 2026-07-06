from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import send_file

from flask_login import login_required

from utils.decorators import admin_required

from models.user import User
from models.vote import Vote
from models.candidate import Candidate

from database.db import db

from structures.max_heap import MaxHeap
from structures.linked_list import LinkedList

import os
import pandas as pd
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash


# =====================================
# VALIDASI FILE GAMBAR
# =====================================
ALLOWED_EXTENSIONS = {
    "png",
    "jpg",
    "jpeg"
}


def allowed_file(filename):
    """
    Mengecek apakah file yang diupload
    memiliki ekstensi yang diizinkan.
    """

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


# =====================================
# BLUEPRINT ADMIN
# =====================================
admin_bp = Blueprint(
    "admin",
    __name__
)


# =====================================
# DASHBOARD ADMIN
# =====================================
@admin_bp.route("/admin/dashboard")
@login_required
@admin_required
def dashboard():

    total_users = User.query.count()

    total_candidates = Candidate.query.count()

    total_votes = Vote.query.count()
    top_candidate = Candidate.query.order_by(
    Candidate.vote_count.desc()
    ).first()

    voted_users = User.query.filter_by(
        has_voted=True
    ).count()

    not_voted_users = User.query.filter_by(
        has_voted=False
    ).count()

    participation = 0

    if total_users > 0:

        participation = round(
            (voted_users / total_users) * 100,
            1
        )

    return render_template(
    "admin/dashboard.html",
    total_users=total_users,
    total_candidates=total_candidates,
    total_votes=total_votes,
    voted_users=voted_users,
    not_voted_users=not_voted_users,
    participation=participation,
    top_candidate=top_candidate
)


# =====================================
# KELOLA KANDIDAT
# =====================================
@admin_bp.route(
    "/admin/candidates",
    methods=["GET", "POST"]
)
@login_required
@admin_required
def candidates():

    if request.method == "POST":

        nama = request.form["nama"]
        visi = request.form["visi"]
        misi = request.form["misi"]

        foto = request.files["foto"]

        filename = None

        if foto and allowed_file(foto.filename):

            filename = secure_filename(
                foto.filename
            )

            foto.save(
                os.path.join(
                    "static/uploads",
                    filename
                )
            )

        else:

            return (
                "File harus berupa gambar "
                "(.jpg, .jpeg, .png)"
            )

        candidate = Candidate(
            nama=nama,
            visi=visi,
            misi=misi,
            foto=filename
        )

        db.session.add(candidate)

        db.session.commit()

        return redirect(
            url_for("admin.candidates")
        )

    candidates = Candidate.query.all()

    return render_template(
        "admin/candidates.html",
        candidates=candidates
    )

# =====================================
# EDIT KANDIDAT
# =====================================
@admin_bp.route(
    "/admin/edit-candidate/<int:id>",
    methods=["GET", "POST"]
)
@login_required
@admin_required
def edit_candidate(id):

    candidate = Candidate.query.get_or_404(id)

    if request.method == "POST":

        candidate.nama = request.form["nama"]
        candidate.visi = request.form["visi"]
        candidate.misi = request.form["misi"]

        foto = request.files.get("foto")

        if foto and foto.filename != "":

            if allowed_file(foto.filename):

                filename = secure_filename(
                    foto.filename
                )

                foto.save(
                    os.path.join(
                        "static/uploads",
                        filename
                    )
                )

                candidate.foto = filename

        db.session.commit()

        return redirect(
            url_for("admin.candidates")
        )

    return render_template(
        "admin/edit_candidate.html",
        candidate=candidate
    )
# =====================================
# HAPUS KANDIDAT
# =====================================
@admin_bp.route(
    "/admin/delete-candidate/<int:id>"
)
@login_required
@admin_required
def delete_candidate(id):

    candidate = Candidate.query.get_or_404(id)

    db.session.delete(candidate)

    db.session.commit()

    return redirect(
        url_for("admin.candidates")
    )

# =====================================
# HASIL VOTING (MAX HEAP)
# =====================================
@admin_bp.route("/admin/results")
@login_required
@admin_required
def results():

    candidates = Candidate.query.all()

    heap = MaxHeap()

    for candidate in candidates:

        heap.insert(
            candidate.id,
            candidate.nama,
            candidate.vote_count
        )

    ranking = heap.get_ranking()

    total_votes = 0

    for candidate in candidates:
        total_votes += candidate.vote_count

    return render_template(
        "admin/results.html",
        ranking=ranking,
        total_votes=total_votes,
        candidates=candidates
    )


# =====================================
# LOG VOTING (LINKED LIST)
# =====================================
@admin_bp.route("/admin/logs")
@login_required
@admin_required
def logs():

    votes = Vote.query.order_by(
        Vote.created_at.desc()
    ).all()

    linked_logs = LinkedList()

    for vote in votes:

        linked_logs.append(
            vote.created_at.strftime(
                "%d-%m-%Y %H:%M:%S"
            ),
            vote.user.nama,
            vote.candidate.nama
        )

    logs_data = linked_logs.to_list()

    return render_template(
        "admin/logs.html",
        logs=logs_data
    )

@admin_bp.route("/admin/export-logs")
@login_required
@admin_required
def export_logs():

    votes = Vote.query.order_by(
        Vote.created_at.desc()
    ).all()

    data = []

    for vote in votes:

        data.append({

            "Waktu":
            vote.created_at.strftime(
                "%d-%m-%Y %H:%M:%S"
            ),

            "Pemilih":
            vote.user.nama,

            "Kandidat":
            vote.candidate.nama

        })

    df = pd.DataFrame(data)

    filename = "log_voting.xlsx"

    df.to_excel(
        filename,
        index=False
    )

    return send_file(
        filename,
        as_attachment=True
    )

# =====================================
# KELOLA USER
# =====================================
@admin_bp.route("/admin/users")
@login_required
@admin_required
def users():

    keyword = request.args.get(
        "keyword",
        ""
    ).strip()

    if keyword:

        users = User.query.filter(
            User.nim.like(f"%{keyword}%")
        ).all()

    else:

        users = User.query.order_by(
            User.nama.asc()
        ).all()

    return render_template(
        "admin/users.html",
        users=users,
        keyword=keyword
    )
# =====================================
# HAPUS USER
# =====================================
@admin_bp.route(
    "/admin/delete-user/<int:id>"
)
@login_required
@admin_required
def delete_user(id):

    user = User.query.get_or_404(id)

    if user.role == "ADMIN":

        return (
            "User ADMIN tidak dapat dihapus!"
        )

    db.session.delete(user)

    db.session.commit()

    return redirect(
        url_for("admin.users")
    )
# =====================================
# EXPORT EXCEL
# =====================================
@admin_bp.route("/admin/export-excel")
@login_required
@admin_required
def export_excel():

    candidates = Candidate.query.all()

    data = []

    for candidate in candidates:

        data.append({

            "Nama Kandidat":
            candidate.nama,

            "Jumlah Suara":
            candidate.vote_count

        })

    df = pd.DataFrame(data)

    filename = "hasil_voting.xlsx"

    df.to_excel(
        filename,
        index=False
    )

    return send_file(
        filename,
        as_attachment=True
    )