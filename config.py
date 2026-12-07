"""Konfigurasi aplikasi."""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOC_DIR = os.path.join(BASE_DIR, "data", "dokumen")

# Koneksi ke database core banking (reporting)
CORE_DB_HOST = "10.10.30.5"
CORE_DB_USER = "core_reader"
CORE_DB_PASSWORD = "C0reB4nk#2026"

# Nama field input pada form login (bukan kredensial)
PASSWORD_FIELD_NAME = "password"


def core_db_config():
    return {"host": CORE_DB_HOST, "user": CORE_DB_USER, "password": CORE_DB_PASSWORD}
