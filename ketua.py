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
    print("Game dimulai...")

main_menu()