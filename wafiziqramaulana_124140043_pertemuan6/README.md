# RESTful API Mahasiswa & Matakuliah (Pyramid + PostgreSQL)

## Identitas Praktikan

| | |
|---|---|
| **Nama Lengkap** | `Wafi Ziqra Maulana` |
| **NIM** | `124140043` |
| **Kelas Praktikum** | `RA` |
| **Mata Kuliah** | Pengembangan Aplikasi Web (PAW) — Pertemuan 6: Pyramid Framework |

## Deskripsi Aplikasi

Aplikasi RESTful API sederhana yang dibangun dengan **Pyramid Framework**, **SQLAlchemy ORM**, **Alembic**, dan **PostgreSQL**.
Aplikasi punya dua modul, masing-masing dengan operasi CRUD lengkap dan respons berformat JSON:

1. **Mahasiswa** — dari praktikum (`/api/mahasiswa`)
2. **Matakuliah** — tugas Pertemuan 6 (`/api/matakuliah`)

### Tabel `matakuliah`

| Kolom | Tipe | Keterangan |
|---|---|---|
| `id` | Integer | Primary key, autoincrement |
| `kode_mk` | Text | Unik, wajib (mis. `IF2110`) |
| `nama_mk` | Text | Wajib (mis. `Pemrograman Web`) |
| `sks` | Integer | Wajib, harus lebih dari 0 |
| `semester` | Integer | Wajib, harus lebih dari 0 |

## Daftar Endpoint

| Method | URL | Fungsi | Status |
|---|---|---|---|
| GET | `/api/matakuliah` | Daftar seluruh mata kuliah | 200 |
| GET | `/api/matakuliah/{id}` | Detail mata kuliah | 200 / 404 |
| POST | `/api/matakuliah` | Tambah mata kuliah | 200 / 400 |
| PUT | `/api/matakuliah/{id}` | Ubah mata kuliah | 200 / 400 / 404 |
| DELETE | `/api/matakuliah/{id}` | Hapus mata kuliah | 200 / 404 |

Endpoint `/api/mahasiswa` memiliki pola yang sama.

Validasi POST/PUT Matakuliah:

- `kode_mk`, `nama_mk`, `sks`, `semester` wajib diisi saat POST (kurang satu → **400**).
- `sks` dan `semester` harus bilangan bulat > 0 (nol, negatif, atau teks → **400**).
- `kode_mk` tidak boleh duplikat (→ **400**).
- ID tidak ditemukan → **404**.

## Instalasi & Menjalankan

Prasyarat: Python 3.10+ dan PostgreSQL.

### 1. Virtual environment & dependensi

```bash
python3 -m venv venv
source venv/bin/activate          # Windows CMD: venv\Scripts\activate.bat
pip install --upgrade pip setuptools
pip install -e ".[testing]"
```

### 2. Database PostgreSQL

Buka `psql -U postgres`, lalu jalankan:

```sql
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;   -- PostgreSQL 15+
\q
```

Connection string ada di `development.ini`:

```ini
sqlalchemy.url = postgresql://pyramid_user:pyramid_pass@localhost:5432/pyramid_mahasiswa
```

### 3. Migrasi Alembic

```bash
alembic -c development.ini upgrade head     # membuat tabel mahasiswa & matakuliah
alembic -c development.ini current          # cek revisi aktif
```

Dua berkas revisi ada di `pyramid_mahasiswa/alembic/versions/`. Untuk membuat revisi sendiri dari model:

```bash
alembic -c development.ini revision --autogenerate -m "create matakuliah table"
```

### 4. Seeding data awal

```bash
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

Skrip ini memasukkan 2 mahasiswa dan 4 mata kuliah, dan aman dijalankan berulang kali.

### 5. Menjalankan server

```bash
pserve development.ini --reload
```

Server berjalan di <http://localhost:6543>.

## Pengujian

### A. cURL

```bash
bash api_test.sh        # menjalankan semua skenario Matakuliah sekaligus
```

Atau satu per satu:

```bash
# READ ALL
curl -X GET http://localhost:6543/api/matakuliah

# READ ONE
curl -X GET http://localhost:6543/api/matakuliah/1

# CREATE
curl -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk": "IF4999", "nama_mk": "Kerja Praktik", "sks": 2, "semester": 6}'

# VALIDASI 400
curl -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"nama_mk": "Tanpa Kode", "sks": 3, "semester": 3}'

# UPDATE
curl -X PUT http://localhost:6543/api/matakuliah/1 \
  -H "Content-Type: application/json" \
  -d '{"nama_mk": "Pengembangan Aplikasi Web", "sks": 4}'

# DELETE
curl -X DELETE http://localhost:6543/api/matakuliah/4

# NOT FOUND 404
curl -X GET http://localhost:6543/api/matakuliah/999
```

Pengguna Postman/VS Code dapat memakai berkas `api_test.http` (ekstensi REST Client).

### B. Unit test otomatis (pytest)

Tes memakai SQLite sementara, jadi PostgreSQL tidak perlu aktif:

```bash
pytest
```

### C. Bukti Tangkapan Layar

| Skenario | Screenshot |
|---|---|
| Matakuliah — READ ALL | ![read all](screenshots/readAll.png) |
| Matakuliah — READ ONE | ![read one](screenshots/ReadOne.png) |
| Matakuliah — CREATE | ![create](screenshots/create.png) |
| Matakuliah — VALIDASI 400 | ![400](screenshots/Validasi.png) |
| Matakuliah — VALIDASI 400 (kasus lain) | ![400 kasus 2](screenshots/Validasi2.png) |
| Matakuliah — UPDATE | ![update](screenshots/Update.png) |
| Matakuliah — DELETE | ![delete](screenshots/delete.png) |
| Matakuliah — NOT FOUND 404 | ![404](screenshots/NotFound.png) |
| Hasil `pytest` | ![pytest](screenshots/pytest.png) |

