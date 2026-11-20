# import uno_kartu
# import uno_pemain
# import uno_cpu

# Pemain = (uno_pemain.Pemain("Pemain 1"),
#           uno_cpu.CPU("CPU 1"),
#           uno_cpu.CPU("CPU 2"))

print("Selamat datang di game UNO!")
print()
print("Daftar Pilihan:")
print("1. Bermain")
print("2. Keluar")

aktif = True

while aktif == True:
    inputan = input("Masukkan Pilihan: ")

    if inputan == "1":
        print("Anda memilih bermain")
    elif inputan == "2":
        print("Anda memilih keluar")
        aktif = False
        print("Terima kasih telah bermain!")
    else:
        print("Tidak ada pilihan lainnya")

