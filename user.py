user revisi

# anggota2.py - Logika USER / PLAYER
# Materi : Bab 1 (input, percabangan, while), Bab 2 (fungsi, modul),
#          Bab 3 (list, tuple, set, try-except)
import anggota3 as uno_kartu


def tampilkan_tangan(tangan, warna_aktif, angka_aktif):
    # Menampilkan kartu user beserta tanda kartu yang bisa dimainkan
    print("\nKartu yang kamu miliki:")
    warna_unik = {tangan[0][0]}    # set: warna berbeda yang dimiliki user (diawali warna kartu pertama)
    for i in range(len(tangan)):
        tanda = ""
        if uno_kartu.kartu_cocok(tangan[i], warna_aktif, angka_aktif):
            tanda = "   <- bisa dimainkan"
        print(f"{i + 1}. {uno_kartu.teks_kartu(tangan[i])}{tanda}")
        warna_unik.add(tangan[i][0])

    print("Warna di tanganmu :", end=" ")
    for warna in uno_kartu.WARNA:
        if warna in warna_unik:
            print(warna, end=" ")
    print()


def pilih_kartu_user(kartu_user, warna_aktif, angka_aktif):
    # Mengembalikan kartu yang dimainkan, atau None jika user mengambil kartu
    tampilkan_tangan(kartu_user, warna_aktif, angka_aktif)

    if uno_kartu.ada_kartu_cocok(kartu_user, warna_aktif, angka_aktif) == False:
        input("\nTidak ada kartu yang bisa dimainkan. Tekan Enter untuk mengambil kartu...")
        return None

    kartu_dipilih = None
    selesai = False
    while selesai == False:
        try:
            pilihan = int(input("\nPilih nomor kartu (0 untuk mengambil kartu): "))
            if pilihan == 0:
                selesai = True
            elif pilihan >= 1 and pilihan <= len(kartu_user):
                kartu = kartu_user[pilihan - 1]
                if uno_kartu.kartu_cocok(kartu, warna_aktif, angka_aktif):
                    kartu_dipilih = kartu
                    selesai = True
                else:
                    print("Kartu tidak sesuai warna atau angka! Pilih kartu lain.")
            else:
                print("Nomor kartu tidak tersedia!")
        except ValueError:
            print("Masukkan angka yang benar!")
    return kartu_dipilih


def pilih_warna_user():
    # Dipanggil main setelah user memainkan kartu Bebas
    print("\nPilih warna baru:")
    for i in range(len(uno_kartu.WARNA)):
        print(f"{i + 1}. {uno_kartu.WARNA[i]}")

    menu_sah = ("1", "2", "3", "4")    # tuple: pilihan yang sah
    warna_baru = ""
    while warna_baru == "":
        pilihan = input("Masukkan nomor warna: ")
        if pilihan in menu_sah:
            warna_baru = uno_kartu.WARNA[int(pilihan) - 1]
        else:
            print("Pilihan warna tidak valid!")
    return warna_baru