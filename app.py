"""
app.py
Aplikasi web Flask untuk pencatatan dan verifikasi nilai akademik berbasis blockchain.
Jalankan: python app.py  -> buka http://127.0.0.1:5000
"""
import os
import re
from flask import Flask, jsonify, redirect, render_template, request, url_for

from blockchain import Blockchain

app = Flask(__name__)
CHAIN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chain.json")
bc = Blockchain(CHAIN_FILE)

NILAI_VALID = ["A", "AB", "B", "BC", "C", "D", "E"]


def render(result=None, message=None, found=None, query=None):
    status = result[2] if result else {}
    return render_template(
        "index.html",
        chain=bc.chain,
        result=result,
        status=status,
        message=message,
        found=found,
        query=query,
        difficulty=bc.DIFFICULTY,
    )


@app.route("/")
def index():
    return render()


@app.route("/add", methods=["POST"])
def add():
    nim = request.form["nim"].strip().upper()
    if not re.fullmatch(r"H1D0\d{5}", nim):
        return render(message="Format NIM tidak sesuai. Gunakan H1D0 diikuti 5 digit, contoh H1D024066.")
    nilai = request.form["nilai"].strip().upper()
    if nilai not in NILAI_VALID:
        return render(message=f"Nilai '{nilai}' tidak valid. Gunakan: {', '.join(NILAI_VALID)}")
    data = {
        "nim": nim,
        "nama": request.form["nama"].strip(),
        "matkul": request.form["matkul"].strip(),
        "nilai": nilai,
    }
    block = bc.add_block(data)
    return render(message=f"Blok {block.index} ditambahkan (nonce {block.nonce}).")


@app.route("/validate")
def validate():
    return render(result=bc.validate())


@app.route("/verify", methods=["POST"])
def verify():
    nim = request.form["nim"].strip()
    valid, problems, status = bc.validate()
    found = []
    for b in bc.find_by_nim(nim):
        found.append({"block": b, "ok": len(status[b.index]) == 0, "issues": status[b.index]})
    return render(result=(valid, problems, status), found=found, query=nim)


@app.route("/tamper", methods=["POST"])
def tamper():
    """
    Uji manipulasi data (hanya untuk demonstrasi).
    mode=simple : ubah isi data saja (hash tidak dihitung ulang)
    mode=rehash : ubah isi data lalu hitung ulang hash blok tsb (penyerang pintar)
    """
    idx = int(request.form["index"])
    nilai = request.form["nilai"].strip().upper()
    mode = request.form["mode"]
    if idx < 1 or idx >= len(bc.chain):
        return render(message="Nomor blok tidak ditemukan (gunakan blok >= 1).")
    block = bc.chain[idx]
    block.data["nilai"] = nilai
    if mode == "rehash":
        block.hash = block.compute_hash()
    bc.save()
    return render(result=bc.validate(),
                  message=f"Blok {idx} diubah langsung di chain.json (cara: {mode}).")


@app.route("/reset")
def reset():
    global bc
    if os.path.exists(CHAIN_FILE):
        os.remove(CHAIN_FILE)
    bc = Blockchain(CHAIN_FILE)
    return redirect(url_for("index"))


@app.route("/api/chain")
def api_chain():
    valid, problems, _ = bc.validate()
    return jsonify({"valid": valid, "problems": problems,
                    "length": len(bc.chain), "chain": [b.to_dict() for b in bc.chain]})


if __name__ == "__main__":
    app.run(debug=False)
