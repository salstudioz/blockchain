"""Pengujian otomatis logika blockchain (jalankan: python test_blockchain.py)"""
import os, tempfile
from blockchain import Blockchain

def fresh():
    return Blockchain(os.path.join(tempfile.mkdtemp(), "t.json"))

def test_genesis():
    bc = fresh(); assert len(bc.chain) == 1 and bc.chain[0].hash.startswith("000")

def test_add_and_valid():
    bc = fresh()
    for i in range(3): bc.add_block({"nim": str(i), "nama": "X", "matkul": "BD", "nilai": "B"})
    assert bc.validate()[0] and len(bc.chain) == 4

def test_tamper_data():
    bc = fresh()
    for i in range(3): bc.add_block({"nim": str(i), "nama": "X", "matkul": "BD", "nilai": "C"})
    bc.chain[1].data["nilai"] = "A"
    ok, problems, _ = bc.validate()
    assert not ok and any("Blok #1" in p for p in problems)

def test_tamper_rehash_breaks_link():
    bc = fresh()
    for i in range(3): bc.add_block({"nim": str(i), "nama": "X", "matkul": "BD", "nilai": "C"})
    b = bc.chain[1]; b.data["nilai"] = "A"; b.hash = b.compute_hash()
    ok, problems, _ = bc.validate()
    assert not ok and any("Blok #2" in p and "Rantai putus" in p for p in problems)

def test_persistence():
    bc = fresh(); bc.add_block({"nim": "1", "nama": "A", "matkul": "BD", "nilai": "A"})
    bc2 = Blockchain(bc.path); assert len(bc2.chain) == 2 and bc2.validate()[0]

if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"): f(); print("LULUS:", n)
