#  VoteNow

VoteNow adalah aplikasi **E-Voting berbasis web** yang dikembangkan menggunakan **Python Flask** sebagai proyek Mata Kuliah **Struktur Data** di Institut Digital Ekonomi LPKIA.

## Fitur

- Login Admin & User
- Dashboard Admin
- Dashboard User
- Kelola Kandidat
- Voting
- Ranking Kandidat
- Grafik Hasil Voting
- Log Voting
- Export Hasil Voting ke Excel
- Export Log Voting ke Excel

## Struktur Data

- **Max Heap** → Menampilkan ranking kandidat berdasarkan jumlah suara.
- **Hash Table** → Mencegah pengguna melakukan *double voting*.
- **Linked List** → Menyimpan log aktivitas voting.

## Teknologi

- Python
- Flask
- SQLAlchemy
- MySQL
- Bootstrap 5
- Chart.js
- OpenPyXL

## Cara Menjalankan

1. Clone repository.
2. Install dependency.

```bash
pip install -r requirements.txt
```

3. Import database `votenow.sql`.
4. Jalankan aplikasi.

```bash
python app.py
```

5. Buka browser.

```
http://127.0.0.1:5000
```

#
