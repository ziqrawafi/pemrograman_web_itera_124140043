"""Modul anggota perpustakaan."""


class Member:
    """Anggota perpustakaan yang dapat meminjam item."""

    def __init__(self, nama: str, nim: str):
        self.nama = nama
        self._nim = nim              # protected
        self.__pinjaman = []         # private: daftar id item yang dipinjam

    @property
    def nim(self) -> str:
        return self._nim

    @property
    def pinjaman(self) -> list:
        """Salinan daftar pinjaman (agar list asli tidak bisa diubah dari luar)."""
        return list(self.__pinjaman)

    def tambah_pinjaman(self, item_id: str):
        self.__pinjaman.append(item_id)

    def hapus_pinjaman(self, item_id: str):
        if item_id in self.__pinjaman:
            self.__pinjaman.remove(item_id)

    def __str__(self) -> str:
        return f"{self.nama} ({self._nim}) - pinjaman: {self.__pinjaman or 'tidak ada'}"
