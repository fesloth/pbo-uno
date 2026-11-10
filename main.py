import random

print("======================================")
print("           GAME UNO PYTHON")
print("======================================")
print("Pemain: Anda, CPU 1, CPU 2")
print("======================================")

# Memilih jumlah kartu awal
while True:
    pilihan_kartu = input("\nMasukkan jumlah kartu awal setiap pemain: ")

    if pilihan_kartu.isdigit():
        jumlah_kartu = int(pilihan_kartu)

        if 1 <= jumlah_kartu <= 20:
            break
        else:
            print("ERROR: Masukkan angka 1 sampai 20!")
    else:
        print("ERROR: Input harus berupa angka!")

# Daftar warna dan angka kartu
warna = ["Merah", "Kuning", "Hijau", "Biru"]
angka = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "+2"]

# Membuat kumpulan kartu
deck = []

for w in warna:
    for a in angka:
        deck.append(w + "|" + a)
        if a != "0":
            deck.append(w + "|" + a)

# Menambahkan kartu +4
for i in range(4):
    deck.append("Bebas|+4")

# Mengacak kartu
random.shuffle(deck)

# Daftar pemain dan kartu masing-masing
pemain = ["Anda", "CPU 1", "CPU 2"]
kartu_pemain = [[], [], []]

# Membagikan kartu sesuai jumlah pilihan
if jumlah_kartu * 3 + 1 > len(deck):
    print("ERROR: Jumlah kartu terlalu banyak!")
    exit()

for i in range(jumlah_kartu):
    for j in range(3):
        kartu_pemain[j].append(deck.pop())

# Mengambil kartu awal
kartu_aktif = deck.pop()

while kartu_aktif.split("|")[1] in ["+2", "+4"]:
    deck.append(kartu_aktif)
    random.shuffle(deck)
    kartu_aktif = deck.pop()

warna_aktif = kartu_aktif.split("|")[0]
angka_aktif = kartu_aktif.split("|")[1]

print("\nKartu pertama:", warna_aktif, angka_aktif)

# Menentukan giliran pemain
giliran = 0

# Permainan dimulai
while True:
    print("\n======================================")
    print("Kartu aktif:", warna_aktif, angka_aktif)
    print("Giliran:", pemain[giliran])
    print("======================================")

    # Menampilkan kartu pemain
    if giliran == 0:
        print("\nKartu Anda:")

        for i in range(len(kartu_pemain[0])):
            print(str(i + 1) + ". " + kartu_pemain[0][i].replace("|", " "))
    else:
        print("Jumlah kartu", pemain[giliran], ":", len(kartu_pemain[giliran]))

    # Memeriksa kartu yang bisa dimainkan
    kartu_bisa = []

    for k in kartu_pemain[giliran]:
        data = k.split("|")

        if data[0] == warna_aktif or data[1] == angka_aktif or data[0] == "Bebas":
            kartu_bisa.append(k)

    # Jika tidak ada kartu yang bisa dimainkan
    if len(kartu_bisa) == 0:
        print("\n", pemain[giliran], "tidak memiliki kartu yang cocok.")

        if len(deck) > 0:
            kartu_baru = deck.pop()
            kartu_pemain[giliran].append(kartu_baru)
            print(pemain[giliran], "mengambil satu kartu.")
        else:
            print("Kartu di deck sudah habis.")

        giliran = (giliran + 1) % 3
        continue

    # Jika ada kartu yang bisa dimainkan
    else:

        # Giliran pemain utama
        if giliran == 0:
            print("\nPilih nomor kartu yang ingin dimainkan.")
            print("Masukkan 0 untuk mengambil kartu.")

            pilihan = input("Pilihan: ")

            if pilihan.isdigit():
                pilihan = int(pilihan)

                if pilihan == 0:
                    if len(deck) > 0:
                        kartu_baru = deck.pop()
                        kartu_pemain[0].append(kartu_baru)
                        print("Anda mengambil kartu:", kartu_baru.replace("|", " "))
                    else:
                        print("ERROR: Deck sudah habis!")

                    giliran = (giliran + 1) % 3
                    continue

                elif 1 <= pilihan <= len(kartu_pemain[0]):
                    kartu_dipilih = kartu_pemain[0][pilihan - 1]

                    if kartu_dipilih in kartu_bisa:
                        kartu_pemain[0].remove(kartu_dipilih)
                    else:
                        print("\nERROR: Kartu tidak sesuai!")
                        print("Kartu harus memiliki warna atau angka yang sama.")
                        print("Silakan pilih kartu lain.")
                        continue
                else:
                    print("\nERROR: Nomor kartu tidak tersedia!")
                    print("Silakan masukkan nomor kartu yang benar.")
                    continue
            else:
                print("\nERROR: Input harus berupa angka!")
                print("Silakan masukkan nomor kartu.")
                continue

        # Giliran CPU
        else:
            kartu_dipilih = random.choice(kartu_bisa)
            kartu_pemain[giliran].remove(kartu_dipilih)

            print(pemain[giliran], "memainkan:", kartu_dipilih.replace("|", " "))

    # Memperbarui kartu aktif
    data_kartu = kartu_dipilih.split("|")
    warna_aktif = data_kartu[0]
    angka_aktif = data_kartu[1]

    print("\nKartu yang dimainkan:", kartu_dipilih.replace("|", " "))

    # Efek kartu +4
    if angka_aktif == "+4":
        print("\nKARTU +4!")

        # Menentukan warna baru
        if giliran == 0:
            print("Pilih warna baru:")

            for i in range(len(warna)):
                print(str(i + 1) + ". " + warna[i])

            while True:
                pilihan_warna = input("Pilihan warna: ")

                if pilihan_warna.isdigit():
                    pilihan_warna = int(pilihan_warna)

                    if 1 <= pilihan_warna <= 4:
                        warna_aktif = warna[pilihan_warna - 1]
                        break
                    else:
                        print("ERROR: Pilihan warna tidak tersedia!")
                else:
                    print("ERROR: Masukkan angka 1 sampai 4!")
        else:
            warna_aktif = random.choice(warna)

        print("Warna berubah menjadi:", warna_aktif)

        # Pemain berikutnya mengambil 4 kartu
        pemain_berikutnya = (giliran + 1) % 3
        print(pemain[pemain_berikutnya], "mengambil 4 kartu!")

        for i in range(4):
            if len(deck) > 0:
                kartu_pemain[pemain_berikutnya].append(deck.pop())

        # Melewati giliran pemain berikutnya
        giliran = (giliran + 2) % 3

    # Efek kartu +2
    elif angka_aktif == "+2":
        print("\nKARTU +2!")

        pemain_berikutnya = (giliran + 1) % 3
        print(pemain[pemain_berikutnya], "mengambil 2 kartu!")

        for i in range(2):
            if len(deck) > 0:
                kartu_pemain[pemain_berikutnya].append(deck.pop())

        # Melewati giliran pemain berikutnya
        giliran = (giliran + 2) % 3

    # Kartu biasa
    else:
        giliran = (giliran + 1) % 3

    # Memeriksa pemenang
    pemain_terakhir = (giliran - 1) % 3

    if len(kartu_pemain[pemain_terakhir]) == 0:
        print(pemain[pemain_terakhir], "MENANG!")
        break
