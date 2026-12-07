"""Diagnosa jaringan dan simulasi bunga deposito."""
import subprocess

from flask import Blueprint, abort, jsonify, request

bp = Blueprint("tools", __name__)


def alamat_target(kode):
    """Pengguna hanya memilih kode target terdaftar; alamatnya ditentukan server."""
    if kode == "server-lokal":
        return "127.0.0.1"
    if kode == "localhost":
        return "localhost"
    abort(400)


def jalankan(argumen):
    """Dipakai oleh semua fitur diagnosa jaringan.

    Perbaikan (Best Fix Location): perintah dijalankan tanpa shell dengan argumen terpisah,
    dan yang dikembalikan hanya status berhasil/gagal (output mentah tidak diteruskan).
    """
    hasil = subprocess.run(argumen, capture_output=True, text=True, timeout=30)
    return hasil.returncode == 0


@bp.get("/api/tools/ping")
def ping():
    target = alamat_target(request.args.get("target", ""))
    return jsonify({"pemeriksaan": "ping", "terhubung": jalankan(["ping", "-c", "2", target])})


@bp.get("/api/tools/nslookup")
def nslookup():
    target = alamat_target(request.args.get("target", ""))
    return jsonify({"pemeriksaan": "nslookup", "terhubung": jalankan(["nslookup", target])})


@bp.get("/api/simulasi")
def simulasi():
    # Perbaikan: tanpa eval, input dikonversi ke angka lalu dihitung dengan rumus tetap.
    try:
        pokok = float(request.args.get("pokok", "0"))
        bunga = float(request.args.get("bunga", "0"))
        bulan = int(request.args.get("bulan", "0"))
    except ValueError:
        abort(400)
    hasil = pokok * bunga / 100 * bulan / 12
    return jsonify({"bunga_diterima": round(hasil, 2)})
