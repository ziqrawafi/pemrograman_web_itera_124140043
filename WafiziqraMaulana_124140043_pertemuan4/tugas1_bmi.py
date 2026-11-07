"""Tugas 1: Program Penghitung BMI (Body Mass Index) sederhana."""


def hitung_bmi(berat: float, tinggi: float) -> float:
    return berat / (tinggi * tinggi)


def kategori_bmi(bmi: float) -> str:
    
    if bmi < 18.5:
        return "Berat badan kurang"
    elif bmi < 25:
        return "Berat badan normal"
    elif bmi < 30:
        return "Berat badan berlebih"
    else:
        return "Obesitas"


def main():
    print("=== PENGHITUNG BMI ===")
    berat = float(input("Masukkan berat badan (kg) : "))
    tinggi = float(input("Masukkan tinggi badan (m) : "))

    if berat <= 0 or tinggi <= 0:
        print("Error: berat dan tinggi harus lebih dari 0!")
        return

    bmi = hitung_bmi(berat, tinggi)
    kategori = kategori_bmi(bmi)

    print("\n--- HASIL ---")
    print(f"Nilai BMI : {bmi:.2f}")
    print(f"Kategori  : {kategori}")


if __name__ == "__main__":
    main()
