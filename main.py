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