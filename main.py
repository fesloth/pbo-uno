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