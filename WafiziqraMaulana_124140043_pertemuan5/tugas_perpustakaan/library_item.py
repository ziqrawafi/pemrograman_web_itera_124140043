"""Modul item perpustakaan: abstract class LibraryItem beserta subclass Book dan Magazine."""
from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Kelas abstrak dasar untuk semua item di perpustakaan."""

    def __init__(self, item_id: str, judul: str, tahun: int):
        self._item_id = item_id      # protected: id item
        self._judul = judul          # protected: judul item
        self.tahun = tahun           # public: tahun terbit
        self.__dipinjam = False      # private: status peminjaman

    # ---------- Property (getter/setter) ----------
    @property
    def item_id(self) -> str:
        """Id item (read-only)."""
        return self._item_id

    @property
    def judul(self) -> str:
        """Judul item."""
        return self._judul

    @judul.setter
    def judul(self, nilai: str):
        """Mengubah judul dengan validasi tidak boleh kosong."""
        if not nilai or not nilai.strip():
            raise ValueError("Judul tidak boleh kosong!")
        self._judul = nilai.strip()

    @property
    def is_dipinjam(self) -> bool:
        """Status peminjaman item (read-only dari luar class)."""
        return self.__dipinjam

    # ---------- Method konkret ----------
    def pinjam(self) -> bool:
        """Menandai item sebagai dipinjam. Return False jika sudah dipinjam."""
        if self.__dipinjam:
            return False
        self.__dipinjam = True
        return True

    def kembalikan(self) -> bool:
        """Menandai item sebagai tersedia. Return False jika memang tidak dipinjam."""
        if not self.__dipinjam:
            return False
        self.__dipinjam = False
        return True

    def __str__(self) -> str:
        status = "Dipinjam" if self.__dipinjam else "Tersedia"
        return f"[{self._item_id}] {self.get_detail()} - {status}"

    # ---------- Method abstract ----------
    @abstractmethod
    def get_detail(self) -> str:
        """Mengembalikan deskripsi detail item (wajib di-override)."""

    @abstractmethod
    def hitung_denda(self, hari_terlambat: int) -> float:
        """Menghitung denda keterlambatan (wajib di-override)."""


class Book(LibraryItem):
    """Buku: denda Rp 1.000 per hari."""
    DENDA_PER_HARI = 1000

    def __init__(self, item_id: str, judul: str, tahun: int, penulis: str, jumlah_halaman: int):
        super().__init__(item_id, judul, tahun)
        self.penulis = penulis
        self.jumlah_halaman = jumlah_halaman

    def get_detail(self) -> str:
        return f"Buku: {self.judul} oleh {self.penulis} ({self.tahun}), {self.jumlah_halaman} hlm"

    def hitung_denda(self, hari_terlambat: int) -> float:
        return max(0, hari_terlambat) * self.DENDA_PER_HARI


class Magazine(LibraryItem):
    """Majalah: denda Rp 500 per hari."""
    DENDA_PER_HARI = 500

    def __init__(self, item_id: str, judul: str, tahun: int, edisi: str):
        super().__init__(item_id, judul, tahun)
        self.edisi = edisi

    def get_detail(self) -> str:
        return f"Majalah: {self.judul} edisi {self.edisi} ({self.tahun})"

    def hitung_denda(self, hari_terlambat: int) -> float:
        return max(0, hari_terlambat) * self.DENDA_PER_HARI
