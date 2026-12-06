"""Unduh dan lihat dokumen nasabah."""
import os

from flask import Blueprint, request, send_file

from config import DOC_DIR

bp = Blueprint("dokumen", __name__)


def lokasi_dokumen(nama_file):
    """Dipakai oleh fitur unduh dan lihat dokumen."""
    return os.path.join(DOC_DIR, nama_file)


@bp.get("/api/dokumen/unduh")
def unduh():
    return send_file(lokasi_dokumen(request.args.get("file", "")), as_attachment=True)


@bp.get("/api/dokumen/lihat")
def lihat():
    return send_file(lokasi_dokumen(request.args.get("file", "")), mimetype="text/plain")
