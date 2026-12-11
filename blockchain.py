"""
blockchain.py
Inti sistem: struktur Block dan Blockchain untuk pencatatan nilai akademik.
Metode: SHA-256 + Proof of Work (difficulty dapat diatur) + penyimpanan JSON.
"""
import hashlib
import json
import os
import time


class Block:
    def __init__(self, index, timestamp, data, previous_hash, nonce=0, hash=None):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = hash or self.compute_hash()

    def compute_hash(self):
        """Hitung SHA-256 dari seluruh isi blok (kecuali field hash itu sendiri)."""
        payload = json.dumps(
            {
                "index": self.index,
                "timestamp": self.timestamp,
                "data": self.data,
                "previous_hash": self.previous_hash,
                "nonce": self.nonce,
            },
            sort_keys=True,
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash,
        }


class Blockchain:
    DIFFICULTY = 3  # hash blok harus diawali "000"

    def __init__(self, path="chain.json", difficulty=None):
        self.path = path
        if difficulty is not None:
            self.DIFFICULTY = difficulty
        self.chain = []
        if os.path.exists(path):
            self.load()
        else:
            self.create_genesis()

    # ---------- pembuatan blok ----------
    def create_genesis(self):
        genesis = Block(0, time.time(), {"info": "Genesis Block - Sistem Nilai Akademik"}, "0")
        self.mine(genesis)
        self.chain = [genesis]
        self.save()

    def mine(self, block):
        """Proof of Work: naikkan nonce sampai hash diawali nol sebanyak DIFFICULTY."""
        prefix = "0" * self.DIFFICULTY
        block.hash = block.compute_hash()
        while not block.hash.startswith(prefix):
            block.nonce += 1
            block.hash = block.compute_hash()
        return block

    def add_block(self, data):
        last = self.chain[-1]
        block = Block(len(self.chain), time.time(), data, last.hash)
        self.mine(block)
        self.chain.append(block)
        self.save()
        return block

    # ---------- validasi & deteksi perubahan ----------
    def validate(self):
        """
        Periksa seluruh rantai.
        Return: (valid: bool, masalah: list[str], status_per_blok: dict[index -> list[str]])
        """
        problems = []
        status = {b.index: [] for b in self.chain}
        prefix = "0" * self.DIFFICULTY
        for i, b in enumerate(self.chain):
            if b.hash != b.compute_hash():
                msg = "Isi blok berubah (hash tersimpan tidak sama dengan hash hasil hitung ulang)"
                problems.append(f"Blok #{b.index}: {msg}")
                status[b.index].append(msg)
            if not b.hash.startswith(prefix):
                msg = "Proof of Work tidak valid (hash tidak diawali %s)" % prefix
                problems.append(f"Blok #{b.index}: {msg}")
                status[b.index].append(msg)
            if i > 0 and b.previous_hash != self.chain[i - 1].hash:
                msg = f"Rantai putus (previous_hash tidak cocok dengan hash blok #{i-1})"
                problems.append(f"Blok #{b.index}: {msg}")
                status[b.index].append(msg)
        return (len(problems) == 0, problems, status)

    # ---------- pencarian ----------
    def find_by_nim(self, nim):
        return [b for b in self.chain[1:] if str(b.data.get("nim", "")) == str(nim)]

    # ---------- penyimpanan ----------
    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([b.to_dict() for b in self.chain], f, indent=2, ensure_ascii=False)

    def load(self):
        with open(self.path, encoding="utf-8") as f:
            self.chain = [Block(**d) for d in json.load(f)]
