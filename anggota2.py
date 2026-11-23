# logika USER / PLAYER

def pilih_kartu_user(kartu_user, warna_aktif, angka_aktif):
    print("\n--- giliran USER / PLAYER ---")
    
    # Menampilkan kartu yang dimiliki user
    print("\nKartu yang kamu miliki:")
    for i, kartu in enumerate(kartu_user):
        print(f"{i + 1}. {kartu}")

    # Mencari kartu yang bisa dimainkan
    kartu_bisa_dimainkan = []
    for kartu in kartu_user:
        warna_kartu, angka_kartu = kartu.split("|")
        if warna_kartu == warna_aktif or angka_kartu == angka_aktif or warna_kartu == "Bebas":
            kartu_bisa_dimainkan.append(kartu)

    # Memeriksa apakah ada kartu yang bisa dimainkan
    if kartu_bisa_dimainkan:
        print("\nKartu yang bisa dimainkan:")
        for kartu in kartu_bisa_dimainkan:
            print(kartu)

        while True:
            pilihan = input("\nPilih nomor kartu yang ingin dimainkan (0 untuk mengambil kartu): ")

            if pilihan.isdigit():
                pilihan = int(pilihan)

                if pilihan == 0:
                    return None

                if 1 <= pilihan <= len(kartu_user):
                    kartu_dipilih = kartu_user[pilihan - 1]

                    if kartu_dipilih in kartu_bisa_dimainkan:
                        return kartu_dipilih
                    else:
                        print("Kartu tidak bisa dimainkan! Pilih kartu lain.")
                else:
                    print("Nomor kartu tidak tersedia!")
            else:
                print("Masukkan angka yang benar!")

    else:
        print("Tidak ada kartu yang bisa dimainkan.")
        return None