"""Halaman sapaan nasabah."""
import html as html_lib

from flask import Blueprint, make_response, request

bp = Blueprint("tampilan", __name__)


@bp.get("/halo")
def halo():
    # Perbaikan: input di-encode sebelum disisipkan ke HTML.
    nama = html_lib.escape(request.args.get("nama", ""))
    html = ("<!doctype html><html lang=\"id\"><head><meta charset=\"utf-8\">"
            "<title>Selamat Datang</title><link rel=\"stylesheet\" href=\"/style.css\"></head>"
            "<body><main><h1>Selamat datang, " + nama + "</h1>"
            "<p><a href=\"/\">Kembali</a></p></main></body></html>")
    return make_response(html)
