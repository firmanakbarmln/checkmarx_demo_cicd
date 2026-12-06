"""Demo Bank Lite: aplikasi demo untuk uji pemindaian keamanan (SAST)."""
from flask import Flask

import db
import dokumen
import laporan
import nasabah
import tampilan
import tools

app = Flask(__name__, static_folder="static", static_url_path="")

for modul in (nasabah, tools, tampilan, dokumen, laporan):
    app.register_blueprint(modul.bp)


@app.after_request
def security_headers(response):
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


@app.get("/")
def index():
    return app.send_static_file("index.html")


db.init_db()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050)
