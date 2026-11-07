"""Tugas 2: Program Pengelolaan Data Nilai Mahasiswa."""

BOBOT_UTS = 0.30
BOBOT_UAS = 0.40
BOBOT_TUGAS = 0.30

daftar_mahasiswa = [
    {"nama": "Siti Aminah", "nim": "121140001",
     "nilai_uts": 85, "nilai_uas": 90, "nilai_tugas": 88},
    {"nama": "Andi Pratama", "nim": "121140002",
     "nilai_uts": 70, "nilai_uas": 75, "nilai_tugas": 80},
    {"nama": "Budi Santoso", "nim": "121140003",
     "nilai_uts": 60, "nilai_uas": 65, "nilai_tugas": 70},
    {"nama": "Dewi Lestari", "nim": "121140004",
     "nilai_uts": 55, "nilai_uas": 50, "nilai_tugas": 60},
    {"nama": "Rian Hidayat", "nim": "121140005",
     "nilai_uts": 40, "nilai_uas": 45, "nilai_tugas": 50},
    {"nama": "Eko Wijaya", "nim": "121140006",
     "nilai_uts": 78, "nilai_uas": 82, "nilai_tugas": 75},
]


def hitung_nilai_akhir(uts: float, uas: float, tugas: float) -> float:
    return BOBOT_UTS * uts + BOBOT_UAS * uas + BOBOT_TUGAS * tugas


def tentukan_grade(nilai_akhir: float) -> str:
    if nilai_akhir >= 80:
        return "A"
    elif nilai_akhir >= 70:
        return "B"
    elif nilai_akhir >= 60:
        return "C"
    elif nilai_akhir >= 50:
        return "D"
    else:
        return "E"


def proses_data(data: list) -> None:
    for mhs in data:
        mhs["nilai_akhir"] = hitung_nilai_akhir(
            mhs["nilai_uts"], mhs["nilai_uas"], mhs["nilai_tugas"]
        )
        mhs["grade"] = tentukan_grade(mhs["nilai_akhir"])


def cetak_tabel(data: list) -> None:
    garis = "=" * 56
    print(garis)
    print(f"{'No':<4}{'Nama':<18}{'NIM':<12}{'Nilai Akhir':>12}{'Grade':>8}")
    print(garis)
    for no, mhs in enumerate(data, start=1):
        print(f"{no:<4}{mhs['nama']:<18}{mhs['nim']:<12}"
              f"{mhs['nilai_akhir']:>12.2f}{mhs['grade']:>8}")
    print(garis)


def cetak_info(judul: str, mhs: dict) -> None:
    print(f"{judul}")
    print(f"  Nama        : {mhs['nama']}")
    print(f"  NIM         : {mhs['nim']}")
    print(f"  Nilai Akhir : {mhs['nilai_akhir']:.2f}")
    print(f"  Grade       : {mhs['grade']}")


def main():
    proses_data(daftar_mahasiswa)

    print("DATA NILAI MAHASISWA")
    cetak_tabel(daftar_mahasiswa)

    tertinggi = max(daftar_mahasiswa, key=lambda m: m["nilai_akhir"])
    terendah = min(daftar_mahasiswa, key=lambda m: m["nilai_akhir"])

    print()
    cetak_info("Mahasiswa dengan nilai akhir TERTINGGI:", tertinggi)
    print()
    cetak_info("Mahasiswa dengan nilai akhir TERENDAH:", terendah)


if __name__ == "__main__":
    main()
