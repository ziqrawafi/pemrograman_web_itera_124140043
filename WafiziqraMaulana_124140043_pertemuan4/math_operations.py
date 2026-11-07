"""Modul math_operations: geometri dan konversi suhu."""

PI = 3.14159


# ---------- Persegi ----------
def luas_persegi(sisi: float) -> float:
    return sisi * sisi


def keliling_persegi(sisi: float) -> float:
    return 4 * sisi


# ---------- Persegi panjang ----------
def luas_persegi_panjang(panjang: float, lebar: float) -> float:
    return panjang * lebar


def keliling_persegi_panjang(panjang: float, lebar: float) -> float:
    return 2 * (panjang + lebar)


# ---------- Lingkaran ----------
def luas_lingkaran(jari_jari: float) -> float:
    return PI * jari_jari * jari_jari


def keliling_lingkaran(jari_jari: float) -> float:
    return 2 * PI * jari_jari


# ---------- Konversi suhu ----------
def celsius_ke_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def celsius_ke_kelvin(celsius: float) -> float:
    return celsius + 273.15


if __name__ == "__main__":
    print("[TEST MODUL] luas lingkaran r=7 :", luas_lingkaran(7))
    print("[TEST MODUL] 100 C ke F        :", celsius_ke_fahrenheit(100))
