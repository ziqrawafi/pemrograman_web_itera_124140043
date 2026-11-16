# Tugas Praktikum Pertemuan 5 - Python OOP

## Identitas Mahasiswa
- Nama Lengkap : Wafiziqra Maulana
- NIM          : 124140043
- Kelas        : RA

## Deskripsi Program
Sistem manajemen perpustakaan sederhana. Item (buku/majalah) dapat ditambahkan, dicari
berdasarkan judul atau id, dipinjam, dan dikembalikan beserta perhitungan denda.

Struktur berkas (`tugas_perpustakaan/`):
- `library_item.py` : abstract class `LibraryItem`, subclass `Book` dan `Magazine`
- `member.py`       : class `Member` (anggota)
- `library.py`      : class `Library` (pengelola koleksi)
- `main.py`         : skrip pengujian

## Penerapan Konsep OOP
- **Class & Object**: `Book`, `Magazine`, `Member`, `Library` dibuat menjadi objek di `main.py`.
- **Inheritance**: `Book` dan `Magazine` mewarisi `LibraryItem`, memakai `super().__init__()`.
- **Encapsulation**: `__dipinjam` (private) di `LibraryItem`, `__koleksi` (private) di `Library`,
  `_item_id` / `_judul` (protected). Data hanya diubah lewat method.
- **Polymorphism**: `get_detail()` dan `hitung_denda()` dioverride berbeda di tiap subclass;
  `Library.tampilkan_katalog()` memanggilnya tanpa peduli tipe item.
- **Abstraction**: `LibraryItem(ABC)` dengan `@abstractmethod`, tidak bisa diinstansiasi langsung.
- **Property**: `is_dipinjam` (getter) dan `judul` (getter + setter dengan validasi).

## Cara Menjalankan
```bash
cd tugas_perpustakaan
python main.py
```

## Screenshot Output
![Screenshot hasil](galeri/Hasil.png)
