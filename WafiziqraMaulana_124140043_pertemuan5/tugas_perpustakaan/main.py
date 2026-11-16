"""Skrip uji sistem perpustakaan."""
from library_item import Book, Magazine, LibraryItem
from library import Library
from member import Member

perpus = Library("Perpustakaan ITERA")

print("--- 1. Menambah item ---")
perpus.tambah_item(Book("B001", "Pemrograman Python", 2022, "Budi Santoso", 350))
perpus.tambah_item(Book("B002", "Basis Data Lanjut", 2021, "Siti Rahma", 420))
perpus.tambah_item(Magazine("M001", "Tech Today", 2026, "Nov 2026"))
perpus.tambah_item(Magazine("M002", "Sains Populer", 2025, "Mar 2025"))
perpus.tambah_item(Book("B001", "Duplikat", 2020, "-", 1))   # id ganda -> gagal

print("\n--- 2. Katalog ---")
perpus.tampilkan_katalog()

print("\n--- 3. Pencarian ---")
print("Cari judul 'python':", [str(i) for i in perpus.cari_by_judul("python")])
print("Cari id 'M001'     :", perpus.cari_by_id("M001"))
print("Cari id 'X999'     :", perpus.cari_by_id("X999"))

print("\n--- 4. Peminjaman & status ---")
andi = Member("Andi", "123140001")
perpus.pinjam_item("B001", andi)
perpus.pinjam_item("B001", andi)   # sudah dipinjam -> gagal
print("Status B001 dipinjam?", perpus.cari_by_id("B001").is_dipinjam)
perpus.tampilkan_katalog()
print(andi)

print("\n--- 5. Pengembalian & denda ---")
perpus.kembalikan_item("B001", andi, hari_terlambat=3)
perpus.tampilkan_katalog()

print("\n--- 6. Bukti abstract class & encapsulation ---")
try:
    LibraryItem("X", "Abstrak", 2026)
except TypeError as err:
    print("Penolakan abstract class:", err)
try:
    perpus.cari_by_id("B002").judul = "   "
except ValueError as err:
    print("Validasi setter:", err)
