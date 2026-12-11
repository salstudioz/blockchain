"""Eksperimen waktu mining terhadap difficulty (jalankan: python benchmark.py)"""
import os, tempfile, time, statistics
from blockchain import Blockchain

print("difficulty | rata-rata waktu (detik) | rata-rata nonce")
for d in [1, 2, 3, 4, 5]:
    bc = Blockchain(os.path.join(tempfile.mkdtemp(), "b.json"), difficulty=d)
    waktu, nonce = [], []
    for i in range(10):
        t = time.time()
        b = bc.add_block({"nim": str(i), "nama": "Uji", "matkul": "BD", "nilai": "A"})
        waktu.append(time.time() - t); nonce.append(b.nonce)
    print(f"{d:^10} | {statistics.mean(waktu):^23.4f} | {statistics.mean(nonce):^.0f}")
