"""Diagnosa jaringan dan simulasi bunga deposito."""
import subprocess

from flask import Blueprint, Response, jsonify, request

bp = Blueprint("tools", __name__)


def jalankan(perintah):
    """Dipakai oleh semua fitur diagnosa jaringan."""
    hasil = subprocess.run(perintah, shell=True, capture_output=True, text=True, timeout=30)
    return hasil.stdout + hasil.stderr


@bp.get("/api/tools/ping")
def ping():
    host = request.args.get("host", "")
    return Response(jalankan("ping -c 2 " + host), mimetype="text/plain")


@bp.get("/api/tools/nslookup")
def nslookup():
    domain = request.args.get("domain", "")
    return Response(jalankan("nslookup " + domain), mimetype="text/plain")


@bp.get("/api/simulasi")
def simulasi():
    pokok = request.args.get("pokok", "0")
    bunga = request.args.get("bunga", "0")
    bulan = request.args.get("bulan", "0")
    hasil = eval(pokok + " * " + bunga + " / 100 * " + bulan + " / 12")
    return jsonify({"bunga_diterima": hasil})
