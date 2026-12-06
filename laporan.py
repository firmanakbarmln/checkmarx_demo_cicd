"""Laporan nasabah dan pengecekan format nomor rekening."""
import re

from flask import Blueprint, abort, jsonify, make_response, request

from db import get_conn

bp = Blueprint("laporan", __name__)

KOLOM_URUT = ("nama", "kota", "saldo")


@bp.get("/api/laporan/nasabah")
def laporan_nasabah():
    urut = request.args.get("urut", "nama")
    # Nama kolom ORDER BY tidak bisa di-bind sebagai parameter, jadi divalidasi dengan allowlist.
    if urut not in KOLOM_URUT:
        abort(400)
    sql = "SELECT nama, kota, saldo FROM nasabah ORDER BY " + urut
    with get_conn() as conn:
        rows = conn.execute(sql).fetchall()
    return jsonify([dict(r) for r in rows])


@bp.get("/rekening/cek")
def cek_rekening():
    no_rekening = request.args.get("no", "")
    # Nomor rekening wajib tepat 10 digit angka.
    if not re.fullmatch(r"[0-9]{10}", no_rekening):
        abort(400)
    html = ("<!doctype html><html lang=\"id\"><head><meta charset=\"utf-8\">"
            "<title>Cek Rekening</title><link rel=\"stylesheet\" href=\"/style.css\"></head>"
            "<body><main><p>Format nomor rekening <b>" + no_rekening + "</b> valid.</p>"
            "<p><a href=\"/\">Kembali</a></p></main></body></html>")
    return make_response(html)
