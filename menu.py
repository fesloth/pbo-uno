from random import randint
import user as uno_user
import kartu as uno_kartu
import cpu as uno_cpu

NAMA_PEMAIN = ("Anda", "CPU1", "CPU2")
JUMLAH_KARTU = 7

# Bagian Ami: Menu utama
def main_menu():
    # Menu utama: bermain atau keluar
    print("Selamat datang di game UNO!")

    aktif = True
    while aktif == True:
        print()
        print("Daftar Pilihan:")
        print("1. Bermain")
        print("2. Keluar")
        inputan = input("Masukkan Pilihan: ")

        match inputan:
            case "1":
                mulai_game()
                print()
                print("Terima kasih telah bermain!")
                aktif = False
            case "2":
                print("Anda memilih keluar")
                print("Terima kasih telah bermain!")
                aktif = False
            case _:
                print("Tidak ada pilihan lainnya")


# Bagian Ami: Memulai permainan UNO
def mulai_game():
    # Menjalankan satu permainan UNO sampai ada pemain yang kartunya habis
    print("\nPermainan UNO dimulai")
    print("Pemain : Anda, CPU1, CPU2 (masing-masing", JUMLAH_KARTU, "kartu)")

    kartu_pemain = [uno_kartu.ambil_kartu(JUMLAH_KARTU),
                    uno_kartu.ambil_kartu(JUMLAH_KARTU),
                    uno_kartu.ambil_kartu(JUMLAH_KARTU)]
    kartu_teratas = uno_kartu.kartu_awal()
    warna_aktif, angka_aktif = uno_kartu.pisah_kartu(kartu_teratas)

    giliran = randint(0, 2)
    pemenang = -1    # -1 artinya belum ada yang menang

    # Ulangi giliran sampai ada pemenang
    while pemenang == -1:
        nama = NAMA_PEMAIN[giliran]
        tangan = kartu_pemain[giliran]
        print()
        print("============ Giliran " + nama + " ============")
        print("Kartu teratas : " + uno_kartu.teks_kartu(kartu_teratas) +
              "   (warna aktif : " + uno_kartu.teks_warna(warna_aktif) + ")")

        # Pemain memilih kartu (giliran 0 = Anda, selain itu = CPU)
        if giliran == 0:
            print("Sisa kartu CPU1 :", len(kartu_pemain[1]),
                  "| Sisa kartu CPU2 :", len(kartu_pemain[2]))
            kartu = uno_user.pilih_kartu_user(tangan, warna_aktif, angka_aktif)
        else:
            kartu = uno_cpu.pilih_kartu_cpu(tangan, warna_aktif, angka_aktif)

        # Tidak ada kartu yang dimainkan: pemain mengambil 1 kartu
        if kartu == None:
            if uno_kartu.ada_kartu_cocok(tangan, warna_aktif, angka_aktif):
                print(nama, "memilih mengambil 1 kartu")
            else:
                print(nama, "tidak bisa jalan dan mengambil 1 kartu")
            uno_kartu.tambah_kartu(tangan, 1, giliran)
            giliran = (giliran + 1) % 3

        # Ada kartu yang dimainkan: buang dari tangan, jadikan kartu teratas
        else:
            tangan.remove(kartu)
            kartu_teratas = kartu
            warna_aktif, angka_aktif = uno_kartu.pisah_kartu(kartu)
            print(nama, "memainkan", uno_kartu.teks_kartu(kartu))

            # Kartu Bebas: pemain memilih warna baru (angka_aktif tidak diubah)
            if warna_aktif == "Bebas":
                if giliran == 0:
                    warna_aktif = uno_user.pilih_warna_user()
                else:
                    warna_aktif = uno_cpu.pilih_warna_cpu()
                print("Warna diganti menjadi", uno_kartu.teks_warna(warna_aktif))
            print("Sisa kartu", nama, ":", len(tangan))

            # Kartu habis: pemain ini menang
            if len(tangan) == 0:
                pemenang = giliran
            else:
                # efek +2 / +4: pemain berikutnya ambil kartu lalu dilewati
                giliran = (giliran + 1) % 3
                jumlah = uno_kartu.jumlah_tambahan(angka_aktif)
                if jumlah > 0:
                    print(NAMA_PEMAIN[giliran], "harus mengambil", jumlah,
                          "kartu dan giliran dilewati")
                    uno_kartu.tambah_kartu(kartu_pemain[giliran], jumlah, giliran)
                    giliran = (giliran + 1) % 3

    print()
    print("=========Hasil Permainan UNO=========")
    if pemenang == 0:
        print(uno_kartu.teks_hasil("menang", "Kartu Anda habis. Anda Menang !"))
    else:
        print(uno_kartu.teks_hasil("kalah", "Kartu " + NAMA_PEMAIN[pemenang] + " habis. Anda Kalah !"))


main_menu()