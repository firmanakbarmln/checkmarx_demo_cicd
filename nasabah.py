"""Pencarian data nasabah."""
from flask import Blueprint, jsonify, request

from db import get_conn

bp = Blueprint("nasabah", __name__)


def cari_nasabah(kolom, nilai):
    """Dipakai oleh semua fitur pencarian nasabah."""
    sql = ("SELECT nama, no_rekening, kota, cabang, status, saldo FROM nasabah WHERE "
           + kolom + " = '" + nilai + "'")
    with get_conn() as conn:
        rows = conn.execute(sql).fetchall()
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
