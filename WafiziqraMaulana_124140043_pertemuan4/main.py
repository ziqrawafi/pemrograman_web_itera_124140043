"""Program utama: menguji seluruh fungsi pada modul math_operations."""

# Cara impor 1: seluruh modul (dipanggil dengan awalan nama modul)
import math_operations

# Cara impor 2: fungsi spesifik langsung
from math_operations import celsius_ke_fahrenheit, celsius_ke_kelvin

# Cara impor 3 (bonus): dengan alias
import math_operations as mo


def main():
    print("=" * 45)
    print("   PENGUJIAN MODUL math_operations")
    print("=" * 45)
    print(f"Konstanta PI = {math_operations.PI}")

    print("\n--- 1. PERSEGI ---")
    for sisi in (4, 7.5):
        print(f"Sisi {sisi:<4} -> Luas: {math_operations.luas_persegi(sisi):.2f}"
              f" | Keliling: {math_operations.keliling_persegi(sisi):.2f}")

    print("\n--- 2. PERSEGI PANJANG ---")
    for p, l in ((10, 5), (8.5, 3.2)):
        print(f"{p} x {l:<4} -> Luas: "
              f"{math_operations.luas_persegi_panjang(p, l):.2f}"
              f" | Keliling: {math_operations.keliling_persegi_panjang(p, l):.2f}")

    print("\n--- 3. LINGKARAN ---")
    for r in (7, 10.5):
        print(f"Jari-jari {r:<5} -> Luas: {mo.luas_lingkaran(r):.2f}"
              f" | Keliling: {mo.keliling_lingkaran(r):.2f}")

    print("\n--- 4. KONVERSI SUHU ---")
    print(f"{'Celsius':<10}{'Fahrenheit':>12}{'Kelvin':>10}")
    for c in (0, 25, 37, 100):
        print(f"{c:<10}{celsius_ke_fahrenheit(c):>12.2f}"
              f"{celsius_ke_kelvin(c):>10.2f}")


if __name__ == "__main__":
    main()
