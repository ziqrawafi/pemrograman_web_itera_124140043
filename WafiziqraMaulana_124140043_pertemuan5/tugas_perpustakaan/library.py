"""Modul Library: mengelola koleksi item perpustakaan."""
from library_item import LibraryItem


class Library:
    """Menyimpan dan mengelola koleksi LibraryItem."""

    def __init__(self, nama: str):
        self.nama = nama
        self.__koleksi = {}   # private: {item_id: LibraryItem}

    def tambah_item(self, item: LibraryItem) -> bool:
        """Menambahkan item. Gagal jika id sudah terdaftar."""
        if item.item_id in self.__koleksi:
            print(f"Gagal: id '{item.item_id}' sudah ada di perpustakaan.")
            return False
        self.__koleksi[item.item_id] = item
        print(f"Berhasil menambahkan: {item.judul}")
        return True

    def tampilkan_katalog(self, hanya_tersedia: bool = True):
        """Menampilkan katalog (default: hanya item yang tersedia)."""
        print(f"\n=== KATALOG {self.nama.upper()} ===")
        ada = False
        for item in self.__koleksi.values():
            if hanya_tersedia and item.is_dipinjam:
                continue
            print(" -", item)   # polymorphism: get_detail() berbeda tiap subclass
            ada = True
        if not ada:
            print(" (kosong)")

    def cari_by_id(self, item_id: str):
        """Mencari item berdasarkan id. Return None jika tidak ada."""
        return self.__koleksi.get(item_id)

    def cari_by_judul(self, kata_kunci: str) -> list:
        """Mencari item yang judulnya mengandung kata kunci (tidak peka huruf besar/kecil)."""
        kata_kunci = kata_kunci.lower()
        return [i for i in self.__koleksi.values() if kata_kunci in i.judul.lower()]

    def pinjam_item(self, item_id: str, member) -> bool:
        item = self.cari_by_id(item_id)
        if item is None:
            print(f"Gagal: item '{item_id}' tidak ditemukan.")
            return False
        if not item.pinjam():
            print(f"Gagal: '{item.judul}' sedang dipinjam.")
            return False
        member.tambah_pinjaman(item_id)
        print(f"{member.nama} berhasil meminjam '{item.judul}'.")
        return True

    def kembalikan_item(self, item_id: str, member, hari_terlambat: int = 0) -> bool:
        item = self.cari_by_id(item_id)
        if item is None or not item.kembalikan():
            print(f"Gagal: item '{item_id}' tidak sedang dipinjam.")
            return False
        member.hapus_pinjaman(item_id)
        denda = item.hitung_denda(hari_terlambat)
        print(f"'{item.judul}' dikembalikan. Denda: Rp {denda:,.0f}")
        return True
