# NIM : 22615026
# Nama: Alfhair Palbian J


def rekap_nilai(data: list[tuple[str, float | int, float | int]]) -> None:
    total = 0.0
    print(f"{'Nama':<10} {'Tugas':>8} {'Kuis':>8} {'Nilai Akhir':>12}")
    print("-" * 42)

    for nama, tugas, kuis in data:
        akhir = 0.60 * tugas + 0.40 * kuis
        total = total + akhir
        print(f"{nama:<10} {tugas:>8.2f} {kuis:>8.2f} {akhir:>12.2f}")

    rata = total / len(data)
    print("-" * 42)
    print(f"{'Rata-rata Kelas':<28} {rata:>12.2f}")


if __name__ == "__main__":
    # Data Uji A
    print("=== Uji A ===")
    data_a = [("Ayu", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)]
    rekap_nilai(data_a)

    # Data Uji B
    print("\n=== Uji B ===")
    data_b = [("Dinda", 100, 90), ("Eko", 60, 70), ("Fani", 85, 75)]
    rekap_nilai(data_b)