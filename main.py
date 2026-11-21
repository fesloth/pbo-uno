import random

# bagian syahla: menentukan jumlah kartu player
while True:
    jumlah_kartu = input("Masukkan jumlah kartu yang ingin dimainkan: ")

    if jumlah_kartu.isdigit() and int(jumlah_kartu) > 0:
        jumlah_kartu = int(jumlah_kartu)
        break
    else:
        print("Jumlah kartu harus berupa angka lebih dari 0!")

print("Jumlah kartu yang dimainkan:", jumlah_kartu)

# bagian syahla: membagikan kartu ke setiap pemain
deck = []

kartu_player = []
kartu_cpu1 = []
kartu_cpu2 = []

for i in range(jumlah_kartu):
    kartu_player.append(deck.pop())
    kartu_cpu1.append(deck.pop())
    kartu_cpu2.append(deck.pop())

print("\nKartu Anda:", kartu_player)
print("Kartu CPU 1:", kartu_cpu1)
print("Kartu CPU 2:", kartu_cpu2)

# Mengambil kartu pertama (coding sementara untuk terter validasi kartu)
kartu_aktif = deck.pop()

warna_aktif = kartu_aktif.split("|")[0]
angka_aktif = kartu_aktif.split("|")[1]

print("\nKartu aktif:", warna_aktif, angka_aktif)

# bagian syahla: validasi kartu
kartu_bisa = []

for kartu in kartu_player:
    data = kartu.split("|")

    if data[0] == warna_aktif or data[1] == angka_aktif or data[0] == "Bebas":
        kartu_bisa.append(kartu)

pilihan = input("\nMasukkan nomor kartu yang ingin dimainkan: ")

if pilihan.isdigit():
    pilihan = int(pilihan)

    if 1 <= pilihan <= len(kartu_player):
        kartu_dipilih = kartu_player[pilihan - 1]

        if kartu_dipilih in kartu_bisa:
            print("Kartu berhasil dimainkan:", kartu_dipilih.replace("|", " "))
            kartu_player.remove(kartu_dipilih)
        else:
            print("ERROR: Kartu tidak sesuai warna atau angka!")
    else:
        print("ERROR: Nomor kartu tidak tersedia!")
else:
    print("ERROR: Input harus berupa angka!")