# NIM : 22615026
# Nama: Alfhair Palbian J


def kelola_antrean(antrean: list[str], nama_baru: str, nama_prioritas: str) -> None:
    antrean.append(nama_baru)
    antrean.insert(0, nama_prioritas)
    dilayani = antrean.pop(0)

    print("Dilayani          :", dilayani)
    print("Sisa antrean      :", antrean)
    print("Jumlah tersisa    :", len(antrean))
    print("Dua nama terdepan :", antrean[:2])


if __name__ == "__main__":
    # Data Uji A
    print("=== Uji A ===")
    kelola_antrean(["Andi", "Budi", "Citra"], "Dinda", "Eko")

    # Data Uji B
    print("\n=== Uji B ===")
    kelola_antrean(["Fani", "Gilang", "Hana"], "Indra", "Joko")