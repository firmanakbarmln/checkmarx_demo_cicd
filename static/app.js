// Menampilkan info dan pesan yang dibawa oleh tautan, mis. /?info=Sistem+normal#Halo
// Perbaikan: memakai textContent sehingga input selalu tampil sebagai teks, bukan HTML.
(function () {
    var params = new URLSearchParams(window.location.search);
    var info = params.get("info");
    if (info) {
        document.getElementById("info").textContent = "Info: " + info;
    }

    var pesan = decodeURIComponent(window.location.hash.substring(1));
    if (pesan) {
        document.getElementById("pesan").textContent = pesan;
    }
})();
