import random
import anggota4 as uno_cpu

# main menu
def main_menu():
    print("Selamat datang di game UNO!")

    aktif = True
    while aktif == True:
        print()
        print("Daftar Pilihan:")
        print("1. Bermain")
        print("2. Keluar")
        inputan = input("Masukkan Pilihan: ")

        if inputan == "1":
            main_lagi = True
            while main_lagi == True:
                mulai_game()

                print("\n=== GAME SELESAI ===")
                print("1. Bermain lagi")
                print("2. Keluar")
                pilih = input("Masukkan Pilihan: ")
                if pilih == "1":
                    main_lagi = True
                else:
                    main_lagi = False
                    aktif = False
                    print("Terima kasih telah bermain!")
        elif inputan == "2":
            print("Anda memilih keluar")
            aktif = False
            print("Terima kasih telah bermain!")
        else:
            print("Tidak ada pilihan lainnya")


def mulai_game():
    print("Game dimulai...")def mulai_game():
    print("Game dimulai...")
    input("Tekan Enter untuk mengakhiri game (sementara)...")

def giliran_acak():
    return random.randint(0, 2)

def pemain_berikut(selesai, indeks):
    "Pemain yang akan bermain: "
    for i in range(1, 4):
        j = (indeks + i) % 3
        if not selesai[j]:
            return j
    return indeks

def tentukan_giliran(selesai, indeks, angka_kartu):
    "+2 / +4: pemain berikutnya ambil kartu lalu dilewati"
    berikut = pemain_berikut(selesai, indeks)
    if angka_kartu == "+2" or angka_kartu == "+4":
        jumlah = 2 if angka_kartu == "+2" else 4
        korban = berikut
        berikut = pemain_berikut(selesai, berikut)
        return korban, jumlah, berikut
    return None, 0, berikut

def cek_menang(kartu_pemain):
    return len(kartu_pemain) == 0


def status_game(selesai):
    if selesai[0]:
        return "menang"
    if selesai[1] and selesai[2]:
        return "kalah"
    return "lanjut"

main_menu()