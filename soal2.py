# NIM : 22615026
# Nama: Alfhair Palbian J


def cetak_nota(produk: tuple[str, float | int], jumlah: int) -> None:
    nama_paket, harga = produk
    if harga < 0 or jumlah <= 0:
        raise ValueError("Harga tidak boleh negatif dan jumlah harus positif.")

    subtotal = harga * jumlah
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0.0

    bayar = subtotal - diskon

    print(f"{'Paket':<15} : {nama_paket}")
    print(f"{'Jumlah':<15} : {jumlah:>12}")
    print(f"{'Harga':<15} : {harga:>12.2f}")
    print(f"{'Subtotal':<15} : {subtotal:>12.2f}")
    print(f"{'Diskon':<15} : {diskon:>12.2f}")
    print(f"{'Total Bayar':<15} : {bayar:>12.2f}")


if __name__ == "__main__":
    # Data Uji A
    print("=== Uji A ===")
    cetak_nota(("Paket Kabel", 25000), 5)

    # Data Uji B
    print("\n=== Uji B ===")
    cetak_nota(("Paket Kabel", 25000), 6)

    # Data Uji C
    print("\n=== Uji C ===")
    cetak_nota(("Paket Sensor", 37500.50), 4)