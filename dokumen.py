"""Unduh dan lihat dokumen nasabah."""
import os

from flask import Blueprint, abort, request, send_file

from config import DOC_DIR

bp = Blueprint("dokumen", __name__)


def lokasi_dokumen(nama_file):
    """Dipakai oleh fitur unduh dan lihat dokumen.

    Perbaikan (Best Fix Location): path tidak lagi dibentuk dari input. Server mencari
    dokumen di daftar isi folder dan memakai nama file dari daftar tersebut.
    """
    for terdaftar in os.listdir(DOC_DIR):
        if terdaftar == nama_file:
            return os.path.join(DOC_DIR, terdaftar)
    abort(404)


@bp.get("/api/dokumen/unduh")
def unduh():
    return send_file(lokasi_dokumen(request.args.get("file", "")), as_attachment=True)


@bp.get("/api/dokumen/lihat")
def lihat():
    return send_file(lokasi_dokumen(request.args.get("file", "")), mimetype="text/plain")
