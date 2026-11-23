#  logika cpu1
import random

warna_tertentu = ["Merah", "Kuning", "Hijau", "Biru"]
kartu_angka = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "+2"]
kartu_ganti_warna = ["Ganti Warna", "+4"]

def pilih_kartu_cpu(kartu_cpu, warna_aktif, angka_aktif):
    print("\n--- giliran CPU 1 ---")
    # Mencari kartu yang bisa dimainkan
    kartu_bisa_dimainkan = []
    for kartu in kartu_cpu:
        warna_kartu, angka_kartu = kartu.split("|")
        if warna_kartu == warna_aktif or angka_kartu == angka_aktif or warna_kartu == "Bebas":
            kartu_bisa_dimainkan.append(kartu)
            

    # Jika ada kartu yang bisa dimainkan, pilih salah satu secara acak
    if kartu_bisa_dimainkan:
        return random.choice(kartu_bisa_dimainkan)
    else:
        return None  # Tidak ada kartu yang bisa dimainkan

    # Logika CPU 2

def pilih_kartu_cpu2(kartu_cpu2, warna_aktif, angka_aktif):
    print("\n--- giliran CPU 2 ---")
    # Mencari kartu yang bisa dimainkan
    kartu_bisa_dimainkan = []
    for kartu in kartu_cpu2:
        warna_kartu, angka_kartu = kartu.split("|")
        if warna_kartu == warna_aktif or angka_kartu == angka_aktif or warna_kartu == "Bebas":
            kartu_bisa_dimainkan.append(kartu)

    # Jika ada kartu yang bisa dimainkan, pilih salah satu secara acak
    if kartu_bisa_dimainkan:
        return random.choice(kartu_bisa_dimainkan)
    else:
        return None  # Tidak ada kartu yang bisa dimainkan

   