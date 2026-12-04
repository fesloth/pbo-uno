import platform

import random
import user as uno_user
import kartu as uno_kartu
import cpu as uno_cpu

# Bagian Syahla: menentukan jumlah kartu player
def input_jumlah_kartu():
    while True:
        jumlah_kartu = input("Masukkan jumlah kartu yang ingin dimainkan (1-20): ")
        if jumlah_kartu.isdigit() and 1 <= int(jumlah_kartu) <= 20:
            return int(jumlah_kartu)
        else:
            print("ERROR: Jumlah kartu harus berupa angka 1-20!")

# Bagian Syahla: membuat deck kartu
def buat_deck():
    deck = []
    warna = ["Merah", "Kuning", "Hijau", "Biru"]
    for w in warna:
        deck.append([w, "0"])
        for angka in range(1, 10):
            deck.append([w, str(angka)])
            deck.append([w, str(angka)])
        for i in range(2):
            deck.append([w, "+2"])
    for i in range(4):
        deck.append(["Bebas", "Warna"])
        deck.append(["Bebas", "+4"])
    random.shuffle(deck)
    return deck

# Bagian Syahla: membagikan kartu ke setiap pemain
jumlah_kartu = input_jumlah_kartu()
deck = buat_deck()

kartu_player = []
kartu_cpu1 = []
kartu_cpu2 = []

for i in range(jumlah_kartu):
    kartu_player.append(deck.pop())
    kartu_cpu1.append(deck.pop())
    kartu_cpu2.append(deck.pop())
print("\nJumlah kartu yang dimainkan:", jumlah_kartu)
print("\nKartu Anda:")
for kartu in kartu_player:
    print(kartu[0], kartu[1])
print("\nKartu CPU 1:")
for kartu in kartu_cpu1:
    print(kartu[0], kartu[1])
print("\nKartu CPU 2:")
for kartu in kartu_cpu2:
    print(kartu[0], kartu[1])

# Mengambil kartu aktif
kartu_aktif = deck.pop()
while kartu_aktif[0] == "Bebas":
    deck.append(kartu_aktif)
    random.shuffle(deck)
    kartu_aktif = deck.pop()
warna_aktif = kartu_aktif[0]
angka_aktif = kartu_aktif[1]
print("\nKartu aktif:", warna_aktif, angka_aktif)

# Bagian Syahla: validasi kartu
kartu_bisa = []
for kartu in kartu_player:
    if kartu[0] == warna_aktif or kartu[1] == angka_aktif or kartu[0] == "Bebas":
        kartu_bisa.append(kartu)
print("\nKartu yang bisa dimainkan:")
for i in range(len(kartu_player)):
    if kartu_player[i] in kartu_bisa:
        print(i + 1, ".", kartu_player[i][0], kartu_player[i][1])

# Memilih kartu
pilihan = input("\nMasukkan nomor kartu yang ingin dimainkan: ")
if pilihan.isdigit():
    pilihan = int(pilihan)
    if 1 <= pilihan <= len(kartu_player):
        kartu_dipilih = kartu_player[pilihan - 1]
        if kartu_dipilih in kartu_bisa:
            print("Kartu berhasil dimainkan:", kartu_dipilih[0], kartu_dipilih[1])
            kartu_player.remove(kartu_dipilih)
        else:
            print("ERROR: Kartu tidak sesuai warna atau angka!")
    else:
        print("ERROR: Nomor kartu tidak tersedia!")
else:
    print("ERROR: Input harus berupa angka!")

print("\nSisa kartu Anda:")

# menampilkan kartu player satu per satu
for kartu in kartu_player:
    print(kartu[0], kartu[1])
