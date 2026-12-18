import os
import sqlite3
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB_PATH = os.path.join("data", "site.db")


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    conn = get_db_connection()
    toplam = conn.execute("SELECT COUNT(*) FROM icerik").fetchone()[0]
    conn.close()
    return render_template("index.html", toplam=toplam)


@app.route("/icerikler")
def icerikler():
    return render_template("icerikler.html")


@app.route("/ekle")
def ekle():
    return render_template("ekle.html")


@app.route("/hakkinda")
def hakkinda():
    return render_template("hakkinda.html")


@app.route("/api/icerikler", methods=["GET"])
def api_icerikleri_getir():
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT id, baslik, aciklama, bilgi, olusturma FROM icerik ORDER BY id DESC"
    ).fetchall()
    conn.close()
    veriler = [dict(row) for row in rows]
    return jsonify(veriler)


@app.route("/api/icerikler", methods=["POST"])
def api_icerik_ekle():
    data = request.get_json(silent=True) or {}
    baslik = (data.get("baslik") or "").strip()
    aciklama = (data.get("aciklama") or "").strip()
    bilgi = (data.get("bilgi") or "").strip()

    if not baslik:
        return jsonify({"hata": "Başlık alanı boş bırakılamaz."}), 400
    if not aciklama:
        return jsonify({"hata": "Açıklama alanı boş bırakılamaz."}), 400

    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
        (baslik, aciklama, bilgi),
    )
    yeni_id = cursor.lastrowid
    conn.commit()
    yeni_kayit = conn.execute(
        "SELECT id, baslik, aciklama, bilgi, olusturma FROM icerik WHERE id = ?",
        (yeni_id,),
    ).fetchone()
    conn.close()

    return jsonify(dict(yeni_kayit)), 201


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)