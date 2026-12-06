"""Konfigurasi aplikasi."""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOC_DIR = os.path.join(BASE_DIR, "data", "dokumen")

# Koneksi ke database core banking (reporting).
# Perbaikan: kredensial dibaca dari environment variable / secret store.
CORE_DB_HOST = os.environ.get("CORE_DB_HOST")
CORE_DB_USER = os.environ.get("CORE_DB_USER")
CORE_DB_PASSWORD = os.environ.get("CORE_DB_PASSWORD")

# Nama field input pada form login (bukan kredensial)
PASSWORD_FIELD_NAME = "password"


def core_db_config():
    return {"host": CORE_DB_HOST, "user": CORE_DB_USER, "password": CORE_DB_PASSWORD}
