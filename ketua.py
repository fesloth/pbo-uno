import random
import anggota2 as uno_user
import anggota3 as uno_kartu
import anggota4 as uno_cpu

NAMA_PEMAIN = ["Anda", "CPU 1", "CPU 2"]
WARNA = ["Merah", "Kuning", "Hijau", "Biru"]

EMOJI_WARNA = {}

# Menu utama
def main_menu():
    print("Selamat datang di game UNO!")

    aktif = True
    while aktif == True:
        print("\nDaftar Pilihan:")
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

# Logika utama permainan
def mulai_game():
    selesai = [False, False, False]

    # Input jumlah kartu
    while True:
        jumlah_kartu = input("Masukkan jumlah kartu yang ingin dimainkan: ")
        if jumlah_kartu.isdigit() and int(jumlah_kartu) > 0:
            jumlah_kartu = int(jumlah_kartu)
            break
        else:
            print("Jumlah kartu harus berupa angka lebih dari 0!")
            
    print(f"Jumlah kartu yang dimainkan: {jumlah_kartu}")

    # Bagi kartu ke pemain
    kartu_pemain = [
        uno_kartu.ambil_kartu(jumlah_kartu),
        uno_kartu.ambil_kartu(jumlah_kartu),
        uno_kartu.ambil_kartu(jumlah_kartu)
    ]

    print("\nKartu Anda:")
    tampilkan_kartu(kartu_pemain[0], True)

    # Ambil kartu awal
    while True:
        kartu_awal = uno_kartu.ambil_kartu(1)
        if not kartu_awal:
            print("Kartu sudah habis!")
            return
        kartu_awal = kartu_awal[0]
        if kartu_awal.split("|")[1].isdigit():
            break

    warna_aktif, angka_aktif = kartu_awal.split("|")
    print("\nKartu awal:")
    tampilkan_kartu([kartu_awal])

    giliran = giliran_acak()
    print(f"Giliran pertama: {NAMA_PEMAIN[giliran]}")

    # Perulangan giliran
    while True:
        print("\nKartu di meja:")
        tampilkan_kartu([warna_aktif + "|" + angka_aktif])

        if giliran == 0:
            print("Kartu Anda:")
            tampilkan_kartu(kartu_pemain[0], True)

        kartu = giliran_pemain(giliran, kartu_pemain[giliran], warna_aktif, angka_aktif)

        # Pemain tidak punya kartu cocok
        if kartu is None:
            kartu_baru = uno_kartu.ambil_kartu(1)
            if kartu_baru:
                kartu_pemain[giliran].extend(kartu_baru)
                print(f"{NAMA_PEMAIN[giliran]} mengambil 1 kartu")
            else:
                print("Kartu sudah habis!")
            giliran = pemain_berikut(selesai, giliran)
            continue

        # Mainkan kartu
        kartu_pemain[giliran].remove(kartu)
        warna, angka = kartu.split("|")
        
        print(f"{NAMA_PEMAIN[giliran]} memainkan:")
        tampilkan_kartu([kartu])

        if warna == "Bebas":
            warna_aktif = pilih_warna(giliran)
            print(f"Warna diganti menjadi {warna_aktif}")
        else:
            warna_aktif = warna
        angka_aktif = angka

        # Cek kondisi menang
        if cek_menang(kartu_pemain[giliran]):
            selesai[giliran] = True
            print(f"{NAMA_PEMAIN[giliran]} sudah menghabiskan kartu!")
            hasil = status_game(selesai)
            
            if hasil == "menang":
                print("Selamat, Anda menang!")
                return
            if hasil == "kalah":
                print("Kedua CPU sudah menang, Anda kalah.")
                return

        # Efek kartu +2 / +4
        korban, jumlah, giliran = tentukan_giliran(selesai, giliran, angka)
        if korban is not None:
            kartu_baru = uno_kartu.ambil_kartu(jumlah)
            kartu_pemain[korban].extend(kartu_baru)
            print(f"{NAMA_PEMAIN[korban]} mengambil {len(kartu_baru)} kartu dan dilewati")

        print(f"[Sisa kartu] Anda: {len(kartu_pemain[0])} | CPU 1: {len(kartu_pemain[1])} | CPU 2: {len(kartu_pemain[2])}")

# Menampilkan gambar kartu
def tampilkan_kartu(daftar, nomor=False):
    per_baris = 6
    for awal in range(0, len(daftar), per_baris):
        potongan = daftar[awal:awal + per_baris]
        baris = ["", "", "", "", ""]
        label_nomor = ""

        for i, k in enumerate(potongan):
            warna, angka = k.split("|")
            label = "W" if angka == "Ganti Warna" else angka
            emoji = EMOJI_WARNA.get(warna, "?")
            
            baris[0] += "+--------+ "
            baris[1] += f"|{label.ljust(8)}| "
            baris[2] += f"|   {emoji}   | "
            baris[3] += f"|{label.rjust(8)}| "
            baris[4] += "+--------+ "
            label_nomor += f"[{awal + i + 1}]".center(10) + " "

        for b in baris:
            print(b)
        if nomor:
            print(label_nomor)

# Menentukan pemain pertama
def giliran_acak():
    return random.randint(0, 2)

# Mencari pemain selanjutnya
def pemain_berikut(selesai, indeks):
    for i in range(1, 4):
        j = (indeks + i) % 3
        if not selesai[j]:
            return j
    return indeks

# Efek kartu +2 dan +4
def tentukan_giliran(selesai, indeks, angka_kartu):
    berikut = pemain_berikut(selesai, indeks)
    if angka_kartu == "+2" or angka_kartu == "+4":
        jumlah = 2 if angka_kartu == "+2" else 4
        korban = berikut
        berikut = pemain_berikut(selesai, berikut)
        return korban, jumlah, berikut
    return None, 0, berikut

# Cek kartu habis
def cek_menang(kartu_pemain):
    return len(kartu_pemain) == 0

# Cek status akhir game
def status_game(selesai):
    if selesai[0]:
        return "menang"
    if selesai[1] and selesai[2]:
        return "kalah"
    return "lanjut"

# Memanggil fungsi sesuai pemain
def giliran_pemain(nomor, kartu_pemain, warna_aktif, angka_aktif):
    if nomor == 0:
        return uno_user.pilih_kartu_user(kartu_pemain, warna_aktif, angka_aktif)
    elif nomor == 1:
        return uno_cpu.pilih_kartu_cpu(kartu_pemain, warna_aktif, angka_aktif)
    else:
        return uno_cpu.pilih_kartu_cpu2(kartu_pemain, warna_aktif, angka_aktif)

# Memilih warna bebas
def pilih_warna(nomor):
    if nomor != 0:
        return random.choice(WARNA)

    print("Pilih warna baru:")
    for i, w in enumerate(WARNA, 1):
        print(f"{i}. {w}")
        
    while True:
        p = input("Masukkan pilihan warna: ")
        if p in ("1", "2", "3", "4"):
            return WARNA[int(p) - 1]
        print("Pilihan tidak valid")

main_menu()