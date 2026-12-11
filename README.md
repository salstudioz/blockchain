# Pencatatan Nilai Akademik Berbasis Blockchain

Sistem pencatatan nilai akademik berbasis blockchain menggunakan **Python** dan **Flask**, dilengkapi dengan hashing **SHA-256**, konsensus **Proof of Work** (difficulty 3), serta penyimpanan data pada `chain.json`.

## Fitur Utama

- **Pencatatan Nilai ke Blockchain**: Menambahkan data nilai akademik ke dalam blok baru melalui proses *mining* Proof of Work.
- **Validasi Rantai (Chain Validation)**: Memeriksa integritas hash setiap blok, validitas Proof of Work, dan keterhubungan antar blok (`previous_hash`).
- **Simulasi Manipulasi Data**: Menguji ketahanan blockchain terhadap perubahan data ilegal (ubah data saja vs ubah data beserta hitung ulang hash blok).
- **Unit Testing & Benchmark**: Pengujian unit (`test_blockchain.py`) dan pengukuran waktu *mining* untuk difficulty 1–5 (`benchmark.py`).

## Struktur Proyek

```text
.
├── app.py               # Aplikasi web Flask
├── blockchain.py        # Implementasi logika Blockchain & Proof of Work
├── benchmark.py         # Benchmark waktu penambangan (difficulty 1-5)
├── test_blockchain.py   # 5 pengujian unit blockchain
├── chain.json           # Penyimpanan data rantai blok
├── requirements.txt     # Daftar dependensi Python
├── static/              # Aset statis (CSS/JS)
└── templates/           # Template HTML antarmuka web
```

## Instalasi & Cara Menjalankan

1. **Install dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Jalankan pengujian unit (5 test):**
   ```bash
   python test_blockchain.py
   ```

3. **Jalankan benchmark penambangan (difficulty 1–5):**
   ```bash
   python benchmark.py
   ```

4. **Jalankan aplikasi web:**
   ```bash
   python app.py
   ```
   Akses aplikasi melalui browser di `http://127.0.0.1:5000`.

## Skenario Demo

1. Tambah 4 data nilai akademik, lalu klik **Validasi** (status: **valid**).
2. Pada bagian simulasi manipulasi (bagian 4): pilih **blok 1**, ubah nilai menjadi **A**, klik **"Ubah data saja"**, lalu klik **Validasi** (hasil: **blok 1 BERUBAH**).
3. **Reset** rantai dan isi ulang data, lalu pilih **blok 2**, ubah nilai menjadi **E**, klik **"Ubah data dan hitung ulang hash blok"** (hasil: **PoW blok 2 tidak valid + rantai putus di blok 3**).
