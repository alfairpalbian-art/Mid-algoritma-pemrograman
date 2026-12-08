# NIM : 22615026
# Nama: Alfhair Palbian J


def buat_kartu_peserta(nama: str, nim: str, kelas: str) -> None:
    nim_bersih = nim.strip()
    if len(nim_bersih) < 3 or " " in nim_bersih:
        raise ValueError("NIM harus minimal 3 karakter dan tidak boleh mengandung spasi.")

    nama_bersih = nama.strip().title()
    kelas_bersih = kelas.strip().upper()
    kode = f"{kelas_bersih}-{nim_bersih[-3:]}"

    print(f"{'Nama':<12}: {nama_bersih}")
    print(f"{'NIM':<12}: {nim_bersih}")
    print(f"{'Kelas':<12}: {kelas_bersih}")
    print(f"{'Kode Peserta':<12}: {kode}")


if __name__ == "__main__":
    # Data Uji A
    print("=== Uji A ===")
    buat_kartu_peserta("  ayu putri ", "024005", "sti-a")

    # Data Uji B
    print("\n=== Uji B ===")
    buat_kartu_peserta(" bUDI santoso ", "024012", "sti-b")