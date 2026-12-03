import os

from segitiga_siku.core import hitung_keliling_segitiga_sku, hitung_sisi_miring,hitung_luas_segitiga_sku


def tampilkan_submenu() -> None:
    while True:
        print("Kalkulator Segitiga Siku-Siku")
        print("--------------------")
        print("1. Hitung Keliling")
        print("2. Hitung Luas")
        print("3. Hitung Sisi Miring")
        print("0. Kembali")

        pilihan: int = int(input("Masukkan opsi: "))

        if pilihan == 0:
            os.system("cls" if os.name == "nt" else "clear")
            break

        if pilihan in (1, 2, 3):
            alas = float(input("Masukkan nilai alas: "))
            tinggi = float(input("Masukkan nilai tinggi: "))
            if pilihan == 1:
                print(f"hasil hitung {hitung_keliling_segitiga_sku(alas, tinggi)}")
            elif pilihan == 2:
                print(f"hasil hitung {hitung_luas_segitiga_sku(alas, tinggi)}")
            else:
                print(f"hasil hitung {hitung_sisi_miring(alas, tinggi)}")
        else:
            print("Pilihan tidak sesuai. Silakan ulangi lagi.")