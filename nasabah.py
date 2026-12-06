"""Pencarian data nasabah."""
from flask import Blueprint, jsonify, request

from db import get_conn

bp = Blueprint("nasabah", __name__)

# Nilai yang sah untuk setiap kolom pencarian.
NILAI_TERDAFTAR = {
    "kota": ("Bandung", "Bogor", "Bekasi", "Cirebon"),
    "cabang": ("BDG01", "BGR01", "BKS01", "CRB01"),
    "status": ("AKTIF", "DORMANT", "TUTUP"),
}


def cari_nasabah(kolom, nilai):
    """Dipakai oleh semua fitur pencarian nasabah.

    Perbaikan (Best Fix Location): nilai yang masuk ke query diambil dari daftar
    nilai terdaftar (bukan dari input), lalu dikirim sebagai bind parameter.
    """
    nilai_resmi = None
    for kandidat in NILAI_TERDAFTAR[kolom]:
        if kandidat == nilai:
            nilai_resmi = kandidat
    if nilai_resmi is None:
        return []

    sql = ("SELECT nama, no_rekening, kota, cabang, status, saldo FROM nasabah WHERE "
           + kolom + " = ?")
    with get_conn() as conn:
        rows = conn.execute(sql, (nilai_resmi,)).fetchall()
    return [dict(r) for r in rows]


@bp.get("/api/nasabah/kota")
def per_kota():
    return jsonify(cari_nasabah("kota", request.args.get("kota", "")))


@bp.get("/api/nasabah/cabang")
def per_cabang():
    return jsonify(cari_nasabah("cabang", request.args.get("cabang", "")))


@bp.get("/api/nasabah/status")
def per_status():
    return jsonify(cari_nasabah("status", request.args.get("status", "")))
