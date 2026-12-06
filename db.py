"""Database SQLite berisi data nasabah fiktif."""
import os
import sqlite3

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bank.db")

NASABAH = [
    ("Asep Saepudin", "0012345601", "Bandung", "BDG01", "AKTIF", 12500000),
    ("Siti Nurhaliza", "0012345602", "Bandung", "BDG01", "AKTIF", 87350000),
    ("Rina Marlina", "0012345603", "Bogor", "BGR01", "AKTIF", 156000000),
    ("Budi Santoso", "0012345604", "Bekasi", "BKS01", "DORMANT", 23750000),
    ("Neneng Hasanah", "0012345605", "Cirebon", "CRB01", "AKTIF", 45600000),
    ("Ujang Hermawan", "0012345606", "Bogor", "BGR01", "TUTUP", 0),
]


def get_conn():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.execute("DROP TABLE IF EXISTS nasabah")
        conn.execute(
            "CREATE TABLE nasabah (nama TEXT, no_rekening TEXT, kota TEXT, "
            "cabang TEXT, status TEXT, saldo INTEGER)"
        )
        conn.executemany("INSERT INTO nasabah VALUES (?, ?, ?, ?, ?, ?)", NASABAH)
