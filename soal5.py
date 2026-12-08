# NIM : 22615026
# Nama: Alfhair Palbian J

NAMA_FILE = "peserta_praktikum.txt"


def proses_arsip(peserta_awal: list[str], peserta_baru: str) -> None:
    teks_awal = "\n".join(peserta_awal) + "\n"
    with open(NAMA_FILE, mode="w", encoding="utf-8") as file:
        file.write(teks_awal)

    with open(NAMA_FILE, mode="a", encoding="utf-8") as file:
        file.write(peserta_baru + "\n")

    with open(NAMA_FILE, mode="r", encoding="utf-8") as file:
        isi_file = file.read()

    print(isi_file, end="")


if __name__ == "__main__":
    # Data Uji A
    print("=== Uji A ===")
    proses_arsip(["Ayu", "Budi", "Citra"], "Dinda")

    # Data Uji B
    print("\n=== Uji B ===")
    proses_arsip(["Eko", "Fani", "Gilang"], "Hana")